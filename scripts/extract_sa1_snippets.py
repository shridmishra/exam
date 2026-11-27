#!/usr/bin/env python3
"""
Extracts full question snippets (question text + figure when applicable)
for all 55 verified questions in Structural Analysis - I (SA-1)
and saves them to public/images/sa-1/snippets/<qid>.png.
"""

from pathlib import Path
from PIL import Image, ImageFilter, ImageOps

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = REPO_ROOT / "subjects" / "sa-1" / "papers"
OUT_DIR = REPO_ROOT / "public" / "images" / "sa-1" / "snippets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

_IMG_CACHE = {}

def get_paper(name: str) -> Image.Image:
    if name not in _IMG_CACHE:
        im = Image.open(PAPERS_DIR / f"{name}.jpg").convert("RGB")
        # Upscale lower-res 2022/2023 scans 2x for crisp display
        if im.width < 700:
            im = im.resize((im.width * 2, im.height * 2), Image.Resampling.LANCZOS)
        _IMG_CACHE[name] = im
    return _IMG_CACHE[name]

def enhance_doc_crop(im: Image.Image, low_res: bool = False) -> Image.Image:
    """Clean uneven lighting, shadows, and creases so text & diagrams read crisply on white."""
    gray = im.convert("L")
    orig_w, orig_h = gray.size
    if orig_w < 1000:
        scale = min(2.0, 1100 / orig_w)
        gray = gray.resize((int(orig_w * scale), int(orig_h * scale)), Image.Resampling.LANCZOS)

    w, h = gray.size
    # Local paper-background estimation via morphological closing (MaxFilter) + small blur
    half = gray.resize((max(1, w // 2), max(1, h // 2)), Image.Resampling.BILINEAR)
    bg_half = half.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(3))
    bg = bg_half.resize((w, h), Image.Resampling.BILINEAR)

    g_bytes = gray.tobytes()
    b_bytes = bg.tobytes()
    out = bytearray(len(g_bytes))
    white_cut = 236 if low_res else 204
    black_cut = 30 if low_res else 90
    for i in range(len(g_bytes)):
        b = b_bytes[i]
        p = g_bytes[i]
        val = (p * 255) // (b if b > 25 else 25)
        if val >= white_cut:
            val = 255
        elif val <= black_cut:
            val = int(val * (0.40 if low_res else 0.35))
        else:
            dark_floor = int(black_cut * (0.40 if low_res else 0.35))
            val = int(dark_floor + (val - black_cut) * (255 - dark_floor) / (white_cut - black_cut))
        out[i] = val

    res = Image.frombytes("L", (w, h), bytes(out))
    if low_res:
        res = res.filter(ImageFilter.UnsharpMask(radius=0.8, percent=55, threshold=4))
    else:
        res = res.filter(ImageFilter.UnsharpMask(radius=1.1, percent=125, threshold=3))
    return res.convert("RGB")

def crop_norm(paper_name: str, box: tuple[float, float, float, float]) -> Image.Image:
    im = get_paper(paper_name)
    w, h = im.size
    x1, y1, x2, y2 = box
    cropped = im.crop((int(w * x1), int(h * y1), int(w * x2), int(h * y2)))
    return enhance_doc_crop(cropped, low_res=paper_name.startswith(("2022", "2023")))

def build_snippet(parts: list[tuple[str, tuple[float, float, float, float]]]) -> Image.Image:
    crops = [crop_norm(p, b) for p, b in parts]
    if len(crops) == 1:
        return ImageOps.expand(crops[0], border=10, fill=(255, 255, 255))

    target_w = max(c.width for c in crops)
    processed = []
    for idx, c in enumerate(crops):
        if idx > 0 and c.width < target_w * 0.65:
            scale = min(1.35, (target_w * 0.85) / c.width)
            c = c.resize((int(c.width * scale), int(c.height * scale)), Image.Resampling.LANCZOS)
        processed.append(c)

    gap = 14
    pad = 10
    total_h = sum(c.height for c in processed) + gap * (len(processed) - 1) + 2 * pad
    canvas = Image.new("RGB", (target_w + 2 * pad, total_h), (255, 255, 255))
    y = pad
    for c in processed:
        x = pad + (target_w - c.width) // 2
        canvas.paste(c, (x, y))
        y += c.height + gap
    return canvas

# Mapping of qid -> list of (paper_name, (x1, y1, x2, y2))
SNIPPETS: dict[str, list[tuple[str, tuple[float, float, float, float]]]] = {
    # ================= 2026 =================
    "2026-Q1a": [("2026_p1", (0.095, 0.221, 0.995, 0.249)), ("2026_p2", (0.140, 0.085, 0.920, 0.235))],
    "2026-Q1b": [("2026_p1", (0.095, 0.240, 0.995, 0.278)), ("2026_p2", (0.560, 0.265, 0.970, 0.395))],
    "2026-Q1c_OR": [("2026_p1", (0.095, 0.285, 0.995, 0.340)), ("2026_p2", (0.350, 0.255, 0.580, 0.450))],
    "2026-Q2a": [("2026_p1", (0.095, 0.335, 0.995, 0.388)), ("2026_p2", (0.560, 0.400, 0.970, 0.515))],
    "2026-Q2b": [("2026_p1", (0.095, 0.382, 0.995, 0.418)), ("2026_p2", (0.110, 0.245, 0.350, 0.445))],
    "2026-Q2c_OR": [("2026_p1", (0.095, 0.425, 0.995, 0.478))],
    "2026-Q3a": [("2026_p1", (0.095, 0.473, 0.995, 0.509)), ("2026_p2", (0.550, 0.530, 0.970, 0.655))],
    "2026-Q3b_OR": [("2026_p1", (0.095, 0.515, 0.995, 0.560)), ("2026_p2", (0.500, 0.665, 0.985, 0.790))],
    "2026-Q4a": [("2026_p1", (0.095, 0.556, 0.995, 0.620))],
    "2026-Q4b": [("2026_p1", (0.095, 0.616, 0.995, 0.652)), ("2026_p2", (0.060, 0.468, 0.520, 0.688))],
    "2026-Q4c_OR": [("2026_p1", (0.095, 0.660, 0.995, 0.735)), ("2026_p2", (0.580, 0.815, 0.920, 0.975))],
    "2026-Q5a": [("2026_p1", (0.095, 0.730, 0.995, 0.785))],
    "2026-Q5b": [("2026_p1", (0.095, 0.777, 0.995, 0.811)), ("2026_p2", (0.040, 0.692, 0.490, 0.942))],
    "2026-Q5c_OR": [("2026_p1", (0.095, 0.818, 0.995, 0.928))],

    # ================= 2025 =================
    "2025-Q1a": [("2025_p1", (0.060, 0.220, 0.985, 0.264)), ("2025_p1", (0.200, 0.263, 0.890, 0.368))],
    "2025-Q1b": [("2025_p1", (0.120, 0.362, 0.985, 0.435))],
    "2025-Q2a": [("2025_p1", (0.060, 0.432, 0.985, 0.470)), ("2025_p1", (0.160, 0.520, 0.450, 0.642))],
    "2025-Q2b": [("2025_p1", (0.120, 0.468, 0.985, 0.522)), ("2025_p1", (0.580, 0.550, 0.900, 0.642))],
    "2025-Q3a": [("2025_p1", (0.060, 0.645, 0.985, 0.670))],
    "2025-Q3b": [("2025_p1", (0.120, 0.665, 0.985, 0.818))],
    "2025-Q4a": [("2025_p1", (0.060, 0.818, 0.985, 0.865)), ("2025_p2", (0.370, 0.100, 0.650, 0.205))],
    "2025-Q4b": [("2025_p1", (0.120, 0.862, 0.985, 0.955))],
    "2025-Q5a": [("2025_p2", (0.060, 0.208, 0.950, 0.326))],
    "2025-Q5b": [("2025_p2", (0.100, 0.322, 0.950, 0.382))],
    "2025-Q6a": [("2025_p2", (0.040, 0.540, 0.950, 0.594))],
    "2025-Q6b": [("2025_p2", (0.100, 0.590, 0.950, 0.652))],
    "2025-Q7a": [("2025_p2", (0.040, 0.662, 0.950, 0.685))],
    "2025-Q7b": [("2025_p2", (0.100, 0.680, 0.950, 0.752))],
    "2025-Q8a": [("2025_p2", (0.040, 0.760, 0.950, 0.865))],
    "2025-Q8b": [("2025_p2", (0.080, 0.862, 0.950, 0.950))],

    # ================= 2023 =================
    "2023-Q1a": [("2023_p1", (0.160, 0.305, 0.780, 0.330)), ("2023_p1", (0.280, 0.525, 0.650, 0.625))],
    "2023-Q1b": [("2023_p1", (0.190, 0.326, 0.780, 0.366)), ("2023_p1", (0.210, 0.642, 0.510, 0.730))],
    "2023-Q1c_OR": [("2023_p1", (0.190, 0.373, 0.780, 0.413)), ("2023_p1", (0.570, 0.625, 0.780, 0.730))],
    "2023-Q2a": [("2023_p1", (0.160, 0.414, 0.780, 0.440))],
    "2023-Q2b": [("2023_p1", (0.190, 0.436, 0.780, 0.480)), ("2023_p1", (0.190, 0.734, 0.500, 0.822))],
    "2023-Q2c_OR": [("2023_p1", (0.190, 0.484, 0.780, 0.514)), ("2023_p1", (0.570, 0.738, 0.760, 0.820))],
    "2023-Q3a": [("2023_p2", (0.190, 0.192, 0.900, 0.243)), ("2023_p2", (0.350, 0.720, 0.670, 0.830))],
    "2023-Q3b": [("2023_p2", (0.190, 0.240, 0.900, 0.292))],
    "2023-Q3c": [("2023_p2", (0.190, 0.288, 0.900, 0.344))],
    "2023-Q4a": [("2023_p2", (0.140, 0.350, 0.900, 0.374))],
    "2023-Q4b": [("2023_p2", (0.190, 0.369, 0.900, 0.454))],
    "2023-Q5a": [("2023_p2", (0.140, 0.476, 0.900, 0.508))],
    "2023-Q5b": [("2023_p2", (0.190, 0.503, 0.900, 0.602))],
    "2023-Q5c_OR": [("2023_p2", (0.190, 0.608, 0.900, 0.684))],

    # ================= 2022 =================
    "2022-Q1a": [("2022_p1", (0.110, 0.373, 0.880, 0.405)), ("2022_p2", (0.280, 0.180, 0.850, 0.275))],
    "2022-Q1b": [("2022_p1", (0.150, 0.402, 0.880, 0.466))],
    "2022-Q2": [("2022_p1", (0.110, 0.468, 0.880, 0.504)), ("2022_p2", (0.260, 0.340, 0.530, 0.488))],
    "2022-Q3": [("2022_p1", (0.110, 0.504, 0.880, 0.540)), ("2022_p2", (0.530, 0.348, 0.850, 0.484))],
    "2022-Q4a": [("2022_p1", (0.110, 0.540, 0.880, 0.586))],
    "2022-Q4b": [("2022_p1", (0.150, 0.582, 0.880, 0.625)), ("2022_p2", (0.380, 0.550, 0.730, 0.610))],
    "2022-Q5": [("2022_p1", (0.110, 0.625, 0.880, 0.682)), ("2022_p2", (0.230, 0.665, 0.880, 0.790))],
    "2022-Q6a": [("2022_p1", (0.110, 0.682, 0.880, 0.703))],
    "2022-Q6b": [("2022_p1", (0.150, 0.700, 0.880, 0.734))],
    "2022-Q7": [("2022_p1", (0.110, 0.734, 0.880, 0.775))],
    "2022-Q8": [("2022_p1", (0.110, 0.775, 0.880, 0.855))],
}

def main():
    for qid, parts in SNIPPETS.items():
        img = build_snippet(parts)
        img.save(OUT_DIR / f"{qid}.png", optimize=True)
    print(f"✓ Generated {len(SNIPPETS)} SA-1 question snippets in {OUT_DIR}")

if __name__ == "__main__":
    main()
