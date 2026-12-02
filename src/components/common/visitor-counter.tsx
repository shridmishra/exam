"use client";

import React, { useEffect, useState } from "react";
import { ViewIcon } from "@/components/ui/icons";
import { Skeleton } from "@/components/ui/skeleton";
import { STORAGE_KEYS } from "@/lib/constants";

let inflightViewsRequest: Promise<number | null> | null = null;

function readCachedCount(): number | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEYS.PAGE_VIEWS_CACHE);
    if (!raw) return null;
    const parsed = Number(raw);
    return Number.isFinite(parsed) && parsed >= 0 ? parsed : null;
  } catch {
    return null;
  }
}

function writeCachedCount(count: number): void {
  try {
    localStorage.setItem(STORAGE_KEYS.PAGE_VIEWS_CACHE, String(count));
  } catch {
    // Ignore storage quota / privacy mode errors
  }
}

async function fetchOrIncrementViews(): Promise<number | null> {
  if (inflightViewsRequest) {
    return inflightViewsRequest;
  }

  inflightViewsRequest = (async () => {
    try {
      let alreadyCounted = false;
      try {
        alreadyCounted =
          sessionStorage.getItem(STORAGE_KEYS.PAGE_VIEW_COUNTED) === "1";
      } catch {
        // Fallback if sessionStorage is unavailable
      }

      const res = await fetch("/api/views", {
        method: alreadyCounted ? "GET" : "POST",
        cache: "no-store",
      });

      if (!res.ok) {
        return readCachedCount();
      }

      const data = (await res.json()) as { count?: number };
      if (typeof data.count === "number" && Number.isFinite(data.count)) {
        if (!alreadyCounted) {
          try {
            sessionStorage.setItem(STORAGE_KEYS.PAGE_VIEW_COUNTED, "1");
          } catch {
            // Ignore sessionStorage errors
          }
        }
        writeCachedCount(data.count);
        return data.count;
      }

      return readCachedCount();
    } catch {
      return readCachedCount();
    } finally {
      inflightViewsRequest = null;
    }
  })();

  return inflightViewsRequest;
}

/**
 * Displays a session-deduplicated site page-view counter in the footer.
 */
export function VisitorCounter() {
  const [count, setCount] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    let active = true;

    const cached = readCachedCount();
    if (cached !== null) {
      setCount(cached);
    }

    fetchOrIncrementViews().then((resolved) => {
      if (!active) return;
      if (resolved !== null) {
        setCount(resolved);
      }
      setIsLoading(false);
    });

    return () => {
      active = false;
    };
  }, []);

  if (!isLoading && count === null) {
    return null;
  }

  const formattedCount =
    count !== null ? new Intl.NumberFormat("en-US").format(count) : null;

  return (
    <>
      <span className="text-muted-foreground/40 select-none" aria-hidden="true">
        &bull;
      </span>
      <div className="inline-flex items-center gap-1.5 rounded-full bg-secondary/80 px-2.5 py-0.5 text-[11px] font-medium text-muted-foreground tabular-nums badge-sheen">
        <ViewIcon className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />
        {formattedCount !== null ? (
          <span>
            <span className="text-foreground">{formattedCount}</span>{" "}
            {count === 1 ? "view" : "views"}
          </span>
        ) : (
          <Skeleton className="h-3 w-10 rounded-full" aria-hidden="true" />
        )}
      </div>
    </>
  );
}
