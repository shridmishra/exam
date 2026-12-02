import { NextResponse } from "next/server";
import fs from "fs/promises";
import path from "path";

export const dynamic = "force-dynamic";

const DEFAULT_KV_KEY = "exam:page_views";
const DEFAULT_ABACUS_NAMESPACE = "exam.shridmishra.com";
const DEFAULT_ABACUS_KEY = "page-views";
const LOCAL_VIEWS_PATH = path.join(process.cwd(), "local", "page_views.json");

let memoryFallbackCount = 0;

/**
 * Queries or increments Upstash / Vercel KV over its REST API when configured.
 */
async function handleKvStore(increment: boolean): Promise<number | null> {
  const kvUrl =
    process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const kvToken =
    process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;

  if (!kvUrl || !kvToken) {
    return null;
  }

  const key = encodeURIComponent(process.env.VIEWS_KV_KEY || DEFAULT_KV_KEY);
  const command = increment ? "incr" : "get";
  const baseUrl = kvUrl.replace(/\/+$/, "");

  const res = await fetch(`${baseUrl}/${command}/${key}`, {
    method: increment ? "POST" : "GET",
    headers: {
      Authorization: `Bearer ${kvToken}`,
    },
    cache: "no-store",
    signal: AbortSignal.timeout(4000),
  });

  if (!res.ok) {
    throw new Error(`KV request failed with HTTP ${res.status}`);
  }

  const data = (await res.json()) as { result?: number | string | null };
  if (data.result === null || data.result === undefined) {
    return 0;
  }

  const parsed = Number(data.result);
  return Number.isFinite(parsed) && parsed >= 0 ? parsed : 0;
}

/**
 * Queries or increments the zero-config Abacus counter backend for production deployments.
 */
async function handleAbacusStore(increment: boolean): Promise<number> {
  const namespace = encodeURIComponent(
    process.env.VIEWS_NAMESPACE || DEFAULT_ABACUS_NAMESPACE
  );
  const key = encodeURIComponent(process.env.VIEWS_KEY || DEFAULT_ABACUS_KEY);
  const action = increment ? "hit" : "get";

  const res = await fetch(
    `https://abacus.jasoncameron.dev/${action}/${namespace}/${key}`,
    {
      method: "GET",
      cache: "no-store",
      signal: AbortSignal.timeout(4000),
    }
  );

  // Abacus returns 404 {"error":"Key not found"} before the first hit
  if (res.status === 404 && !increment) {
    return 0;
  }

  const data = (await res.json()) as { value?: number; error?: string };
  if (data.error === "Key not found" && !increment) {
    return 0;
  }

  if (!res.ok || typeof data.value !== "number") {
    throw new Error(data.error || `Abacus HTTP ${res.status}`);
  }

  return data.value;
}

/**
 * Persists page views in a gitignored local JSON file for local dev or offline fallback.
 */
async function handleLocalFileStore(increment: boolean): Promise<number> {
  try {
    let current = memoryFallbackCount;
    try {
      const raw = await fs.readFile(LOCAL_VIEWS_PATH, "utf8");
      const parsed = JSON.parse(raw) as { count?: number };
      if (typeof parsed.count === "number" && Number.isFinite(parsed.count)) {
        current = parsed.count;
      }
    } catch {
      // File does not exist yet; start from current in-memory value
    }

    const next = increment ? current + 1 : current;
    memoryFallbackCount = next;

    if (increment) {
      await fs.mkdir(path.dirname(LOCAL_VIEWS_PATH), { recursive: true });
      await fs.writeFile(
        LOCAL_VIEWS_PATH,
        JSON.stringify({ count: next, updatedAt: new Date().toISOString() }, null, 2),
        "utf8"
      );
    }

    return next;
  } catch {
    // Read-only filesystem fallback
    if (increment) {
      memoryFallbackCount += 1;
    }
    return memoryFallbackCount;
  }
}

async function resolveViewsCount(
  increment: boolean
): Promise<{ count: number; source: string }> {
  try {
    const kvCount = await handleKvStore(increment);
    if (kvCount !== null) {
      return { count: kvCount, source: "kv" };
    }
  } catch (err) {
    console.warn("[VIEWS_KV_ERROR]", err);
  }

  const isProduction =
    process.env.VERCEL === "1" || process.env.NODE_ENV === "production";

  if (isProduction) {
    try {
      const abacusCount = await handleAbacusStore(increment);
      return { count: abacusCount, source: "abacus" };
    } catch (err) {
      console.warn("[VIEWS_ABACUS_ERROR]", err);
    }
  }

  const localCount = await handleLocalFileStore(increment);
  return { count: localCount, source: "local" };
}

export async function GET() {
  const { count, source } = await resolveViewsCount(false);
  return NextResponse.json(
    { count, source },
    { headers: { "Cache-Control": "no-store" } }
  );
}

export async function POST() {
  const { count, source } = await resolveViewsCount(true);
  return NextResponse.json(
    { count, source },
    { headers: { "Cache-Control": "no-store" } }
  );
}
