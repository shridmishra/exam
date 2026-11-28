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
        # Deskew slight upward right-edge tilt (~1.45 deg) on 2024_p1 scan
        if name == "2024_p1":
            im = im.rotate(-1.45, resample=Image.Resampling.BICUBIC, fillcolor=(255, 255, 255))
        _IMG_CACHE[name] = im
    return _IMG_CACHE[name]

def enhance_doc_crop(im: Image.Image, low_res: bool = False, watermark_clean: bool = False) -> Image.Image:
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
    if watermark_clean:
        white_cut = 182
        black_cut = 105
    elif low_res:
        white_cut = 236
        black_cut = 30
    else:
        white_cut = 204
        black_cut = 90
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
    return enhance_doc_crop(cropped, low_res=False, watermark_clean=paper_name.startswith("2024"))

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
    "2026-Q1b": [("2026_p1", (0.095, 0.245, 0.995, 0.278)), ("2026_p2", (0.560, 0.265, 0.970, 0.395))],
    "2026-Q1c_OR": [("2026_p1", (0.095, 0.285, 0.995, 0.340)), ("2026_p2", (0.350, 0.255, 0.580, 0.450))],
    "2026-Q2a": [("2026_p1", (0.095, 0.335, 0.995, 0.388)), ("2026_p2", (0.560, 0.400, 0.970, 0.515))],
    "2026-Q2b": [("2026_p1", (0.095, 0.382, 0.995, 0.418)), ("2026_p2", (0.110, 0.245, 0.350, 0.445))],
    "2026-Q2c_OR": [("2026_p1", (0.095, 0.425, 0.995, 0.478))],
    "2026-Q3a": [("2026_p1", (0.095, 0.476, 0.995, 0.509)), ("2026_p2", (0.550, 0.530, 0.970, 0.655))],
    "2026-Q3b_OR": [("2026_p1", (0.095, 0.515, 0.995, 0.560)), ("2026_p2", (0.500, 0.665, 0.985, 0.790))],
    "2026-Q4a": [("2026_p1", (0.095, 0.556, 0.995, 0.620))],
    "2026-Q4b": [("2026_p1", (0.095, 0.616, 0.995, 0.652)), ("2026_p2", (0.060, 0.468, 0.520, 0.688))],
    "2026-Q4c_OR": [("2026_p1", (0.095, 0.660, 0.995, 0.728)), ("2026_p2", (0.580, 0.815, 0.920, 0.975))],
    "2026-Q5a": [("2026_p1", (0.095, 0.730, 0.995, 0.779))],
    "2026-Q5b": [("2026_p1", (0.095, 0.781, 0.995, 0.811)), ("2026_p2", (0.040, 0.692, 0.490, 0.942))],
    "2026-Q5c_OR": [("2026_p1", (0.095, 0.818, 0.995, 0.928))],

    # ================= 2025 =================
    "2025-Q1a": [("2025_p1", (0.060, 0.220, 0.985, 0.264)), ("2025_p1", (0.200, 0.263, 0.890, 0.364))],
    "2025-Q1b": [("2025_p1", (0.120, 0.366, 0.985, 0.435))],
    "2025-Q2a": [("2025_p1", (0.060, 0.432, 0.985, 0.470)), ("2025_p1", (0.160, 0.520, 0.450, 0.642))],
    "2025-Q2b": [("2025_p1", (0.120, 0.472, 0.985, 0.522)), ("2025_p1", (0.580, 0.550, 0.900, 0.642))],
    "2025-Q3a": [("2025_p1", (0.060, 0.645, 0.985, 0.665))],
    "2025-Q3b": [("2025_p1", (0.120, 0.665, 0.985, 0.818))],
    "2025-Q4a": [("2025_p1", (0.060, 0.818, 0.985, 0.865)), ("2025_p2", (0.370, 0.100, 0.650, 0.205))],
    "2025-Q4b": [("2025_p1", (0.120, 0.862, 0.985, 0.955))],
    "2025-Q5a": [("2025_p2", (0.060, 0.208, 0.950, 0.326))],
    "2025-Q5b": [("2025_p2", (0.100, 0.328, 0.950, 0.382))],
    "2025-Q6a": [("2025_p2", (0.040, 0.540, 0.950, 0.594))],
    "2025-Q6b": [("2025_p2", (0.100, 0.590, 0.950, 0.652))],
    "2025-Q7a": [("2025_p2", (0.040, 0.662, 0.950, 0.685))],
    "2025-Q7b": [("2025_p2", (0.100, 0.680, 0.950, 0.752))],
    "2025-Q8a": [("2025_p2", (0.040, 0.760, 0.950, 0.865))],
    "2025-Q8b": [("2025_p2", (0.080, 0.862, 0.950, 0.950))],

    # ================= 2024 =================
    "2024-Q1a": [("2024_p1", (0.050, 0.121, 0.895, 0.148)), ("2024_p2", (0.140, 0.032, 0.770, 0.184))],
    "2024-Q1b": [("2024_p1", (0.105, 0.148, 0.895, 0.184)), ("2024_p2", (0.065, 0.225, 0.415, 0.386))],
    "2024-Q1b_OR": [("2024_p1", (0.110, 0.197, 0.895, 0.226)), ("2024_p2", (0.505, 0.260, 0.900, 0.376))],
    "2024-Q2": [("2024_p1", (0.050, 0.226, 0.895, 0.278)), ("2024_p2", (0.115, 0.422, 0.815, 0.545))],
    "2024-Q2_OR_a": [("2024_p1", (0.105, 0.295, 0.895, 0.312))],
    "2024-Q2_OR_b": [("2024_p1", (0.105, 0.312, 0.895, 0.360)), ("2024_p2", (0.115, 0.422, 0.815, 0.545))],
    "2024-Q3a": [("2024_p1", (0.100, 0.376, 0.895, 0.453))],
    "2024-Q3b": [("2024_p1", (0.100, 0.453, 0.895, 0.499)), ("2024_p2", (0.215, 0.596, 0.700, 0.696))],
    "2024-Q3c": [("2024_p1", (0.095, 0.501, 0.895, 0.568)), ("2024_p2", (0.005, 0.745, 0.980, 0.930))],
    "2024-Q4a": [("2024_p1", (0.030, 0.574, 0.895, 0.623))],
    "2024-Q4b": [("2024_p1", (0.075, 0.623, 0.905, 0.733))],
    "2024-Q5a": [("2024_p1", (0.015, 0.736, 0.905, 0.758))],
    "2024-Q5b": [("2024_p1", (0.065, 0.758, 0.905, 0.834))],
    "2024-Q5b_OR": [("2024_p1", (0.092, 0.850, 0.925, 0.946))],

    # ================= 2023 =================
    "2023-Q1a": [("2023_p1", (0.115, 0.280, 0.810, 0.305)), ("2023_p1", (0.265, 0.520, 0.650, 0.628))],
    "2023-Q1b": [("2023_p1", (0.155, 0.310, 0.810, 0.354)), ("2023_p1", (0.180, 0.642, 0.495, 0.745))],
    "2023-Q1c_OR": [("2023_p1", (0.155, 0.361, 0.810, 0.402)), ("2023_p1", (0.580, 0.630, 0.795, 0.745))],
    "2023-Q2a": [("2023_p1", (0.115, 0.404, 0.810, 0.432))],
    "2023-Q2b": [("2023_p1", (0.155, 0.430, 0.810, 0.470)), ("2023_p1", (0.160, 0.750, 0.495, 0.848))],
    "2023-Q2c_OR": [("2023_p1", (0.155, 0.476, 0.810, 0.506)), ("2023_p1", (0.585, 0.748, 0.785, 0.842))],
    "2023-Q3a": [("2023_p2", (0.160, 0.145, 0.940, 0.205)), ("2023_p2", (0.340, 0.740, 0.680, 0.868))],
    "2023-Q3b": [("2023_p2", (0.160, 0.202, 0.940, 0.254))],
    "2023-Q3c": [("2023_p2", (0.160, 0.252, 0.940, 0.316))],
    "2023-Q4a": [("2023_p2", (0.110, 0.325, 0.940, 0.350))],
    "2023-Q4b": [("2023_p2", (0.160, 0.346, 0.940, 0.445))],
    "2023-Q5a": [("2023_p2", (0.110, 0.468, 0.940, 0.502))],
    "2023-Q5b": [("2023_p2", (0.160, 0.500, 0.940, 0.610))],
    "2023-Q5c_OR": [("2023_p2", (0.160, 0.618, 0.940, 0.702))],

    # ================= 2022 =================
    "2022-Q1a": [("2022_p1", (0.055, 0.362, 0.940, 0.395)), ("2022_p2", (0.270, 0.150, 0.865, 0.260))],
    "2022-Q1b": [("2022_p1", (0.095, 0.394, 0.940, 0.458))],
    "2022-Q2": [("2022_p1", (0.055, 0.459, 0.940, 0.498)), ("2022_p2", (0.232, 0.325, 0.530, 0.482))],
    "2022-Q3": [("2022_p1", (0.055, 0.499, 0.940, 0.536)), ("2022_p2", (0.540, 0.335, 0.895, 0.478))],
    "2022-Q4a": [("2022_p1", (0.055, 0.537, 0.940, 0.582))],
    "2022-Q4b": [("2022_p1", (0.095, 0.585, 0.940, 0.632)), ("2022_p2", (0.370, 0.548, 0.755, 0.612))],
    "2022-Q5": [("2022_p1", (0.055, 0.627, 0.940, 0.691)), ("2022_p2", (0.200, 0.675, 0.915, 0.812))],
    "2022-Q6a": [("2022_p1", (0.055, 0.692, 0.940, 0.713))],
    "2022-Q6b": [("2022_p1", (0.095, 0.711, 0.940, 0.747))],
    "2022-Q7": [("2022_p1", (0.055, 0.748, 0.940, 0.793))],
    "2022-Q8": [("2022_p1", (0.055, 0.794, 0.940, 0.878))],
}

def main():
    for qid, parts in SNIPPETS.items():
        img = build_snippet(parts)
        img.save(OUT_DIR / f"{qid}.png", optimize=True)
    print(f"✓ Generated {len(SNIPPETS)} SA-1 question snippets in {OUT_DIR}")

if __name__ == "__main__":
    main()
