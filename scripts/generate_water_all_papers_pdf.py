#!/usr/bin/env python3
"""
scripts/generate_water_all_papers_pdf.py
Perspective-crops, straightens, enhances readability (removing shadows, desk
margins, fingers, and blank paper halves), and combines all Water & Wastewater
Treatment Technologies (CE 31703) PYQ question paper images in chronological
descending order (2026 -> 2025 -> 2024 -> 2023 -> 2022 -> 2019) into a zero-wasted-space
image-only PDF.
"""

import io
import math
from pathlib import Path

import pymupdf
from PIL import Image, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = REPO_ROOT / "subjects" / "water" / "papers"
OUT_PDF = REPO_ROOT / "public" / "downloads" / "Water_All_PYQ_Papers.pdf"
OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

# Order: 2026 -> 2025 -> 2024 -> 2023 -> 2022 -> 2019
# Quads are (TL, TR, BR, BL) in source image pixel coordinates.
PAGES = [
    {
        "file": "2026_p1.jpg",
        "year": "2026",
        "exam": "April 2026 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(148, 32), (768, 32), (770, 965), (130, 995)],
        "white_cut": 186,
        "black_cut": 78,
        "dark_mult": 0.30,
        "gamma": 1.15,
        "max_k": 11,
        "blur_r": 2,
    },
    {
        "file": "2026_p2.jpg",
        "year": "2026",
        "exam": "April 2026 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(84, 38), (770, 14), (770, 882), (96, 922)],
        "white_cut": 186,
        "black_cut": 78,
        "dark_mult": 0.30,
        "gamma": 1.15,
        "max_k": 11,
        "blur_r": 2,
    },
    {
        "file": "2025_p1.jpg",
        "year": "2025",
        "exam": "April 2025 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(18, 52), (578, 12), (606, 1008), (32, 1008)],
        "white_cut": 186,
        "black_cut": 64,
        "dark_mult": 0.28,
        "gamma": 1.05,
        "max_k": 15,
        "blur_r": 4,
    },
    {
        "file": "2025_p2.jpg",
        "year": "2025",
        "exam": "April 2025 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(80, 32), (650, 52), (640, 574), (64, 564)],
        "white_cut": 186,
        "black_cut": 64,
        "dark_mult": 0.28,
        "gamma": 1.05,
        "max_k": 15,
        "blur_r": 4,
    },
    {
        "file": "2024_p1.png",
        "year": "2024",
        "exam": "April 2024 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(40, 75), (1925, 95), (1855, 2765), (0, 2725)],
        "white_cut": 202,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2024_p2.png",
        "year": "2024",
        "exam": "April 2024 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(335, 65), (1510, 15), (1522, 1805), (285, 1805)],
        "white_cut": 202,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2023_p1.png",
        "year": "2023",
        "exam": "April 2023 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(112, 155), (1305, 165), (1305, 1975), (82, 1965)],
        "white_cut": 200,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2023_p2.png",
        "year": "2023",
        "exam": "April 2023 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(400, 10), (1580, 0), (1580, 1235), (395, 1260)],
        "white_cut": 200,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2022_p1.png",
        "year": "2022",
        "exam": "April 2022 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(258, 125), (1505, 130), (1515, 2035), (258, 2045)],
        "white_cut": 200,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2022_p2.png",
        "year": "2022",
        "exam": "April 2022 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(175, 62), (1398, 95), (1405, 1075), (155, 1055)],
        "white_cut": 200,
        "black_cut": 72,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2019_p1.png",
        "year": "2019",
        "exam": "April 2019 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(18, 240), (1205, 230), (1235, 1870), (26, 1890)],
        "white_cut": 200,
        "black_cut": 74,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
    {
        "file": "2019_p2.png",
        "year": "2019",
        "exam": "April 2019 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(205, 85), (1400, 85), (1385, 1640), (195, 1640)],
        "white_cut": 200,
        "black_cut": 74,
        "dark_mult": 0.32,
        "gamma": 1.12,
    },
]


def find_perspective_coeffs(
    dst_pts: list[tuple[float, float]], src_pts: list[tuple[float, float]]
) -> tuple[float, ...]:
    """Solve 8-DOF perspective transformation coefficients mapping dst -> src."""
    matrix = []
    for (x, y), (sx, sy) in zip(dst_pts, src_pts):
        matrix.append([x, y, 1, 0, 0, 0, -sx * x, -sx * y])
        matrix.append([0, 0, 0, x, y, 1, -sy * x, -sy * y])
    n = 8
    rhs = [coord for pt in src_pts for coord in pt]
    aug = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(aug[r][i]))
        aug[i], aug[piv] = aug[piv], aug[i]
        div = aug[i][i]
        for j in range(i, n + 1):
            aug[i][j] /= div
        for r in range(n):
            if r != i:
                factor = aug[r][i]
                for j in range(i, n + 1):
                    aug[r][j] -= factor * aug[i][j]
    return tuple(aug[i][n] for i in range(n))


def crop_and_enhance_page(spec: dict) -> Image.Image:
    """Perspective-crop the paper region cleanly and enhance contrast/readability."""
    img_path = PAPERS_DIR / spec["file"]
    with Image.open(img_path) as raw:
        im = raw.convert("L")

    tl, tr, br, bl = spec["quad"]
    w_top = math.hypot(tr[0] - tl[0], tr[1] - tl[1])
    w_bot = math.hypot(br[0] - bl[0], br[1] - bl[1])
    h_left = math.hypot(bl[0] - tl[0], bl[1] - tl[1])
    h_right = math.hypot(br[0] - tr[0], br[1] - tr[1])
    out_w = int(round(max(w_top, w_bot)))
    out_h = int(round(max(h_left, h_right)))

    dst = [(0, 0), (out_w, 0), (out_w, out_h), (0, out_h)]
    coeffs = find_perspective_coeffs(dst, [tl, tr, br, bl])
    warped = im.transform(
        (out_w, out_h),
        Image.Transform.PERSPECTIVE,
        coeffs,
        Image.Resampling.BICUBIC,
    )

    # Upscale low-res phone photos slightly before enhancement for sharper print output
    if out_w < 1000:
        scale = 2
        out_w *= scale
        out_h *= scale
        warped = warped.resize((out_w, out_h), Image.Resampling.BICUBIC)

    # Local illumination normalization proportional to image width
    half = warped.resize(
        (max(1, out_w // 2), max(1, out_h // 2)), Image.Resampling.BILINEAR
    )
    max_k = spec.get("max_k", max(15, (out_w // 50) | 1))
    blur_r = spec.get("blur_r", max(4, max_k // 4))
    bg_half = half.filter(ImageFilter.MaxFilter(max_k)).filter(
        ImageFilter.GaussianBlur(blur_r)
    )
    bg = bg_half.resize((out_w, out_h), Image.Resampling.BILINEAR)

    g_bytes = warped.tobytes()
    b_bytes = bg.tobytes()
    out = bytearray(len(g_bytes))

    white_cut = spec["white_cut"]
    black_cut = spec["black_cut"]
    dark_mult = spec["dark_mult"]
    gamma = spec["gamma"]
    dark_floor = int(black_cut * dark_mult)

    for i in range(len(g_bytes)):
        b = max(35, b_bytes[i])
        val = (g_bytes[i] * 255) // b
        if val >= white_cut:
            val = 255
        elif val <= black_cut:
            val = int(val * dark_mult)
        else:
            t = (val - black_cut) / (white_cut - black_cut)
            t = t**gamma
            val = int(dark_floor + t * (255 - dark_floor))
        out[i] = max(0, min(255, val))

    res = Image.frombytes("L", (out_w, out_h), bytes(out))
    res = res.filter(ImageFilter.UnsharpMask(radius=1.0, percent=105, threshold=3))
    return res.convert("RGB")


def main() -> None:
    doc = pymupdf.open()
    page_w_pt = 595.0  # A4 width in points
    margin_pt = 4.0  # ~1.4mm ultra-tight breathing room
    usable_w_pt = page_w_pt - 2 * margin_pt

    toc = []
    seen_years = set()

    for idx, spec in enumerate(PAGES, 1):
        src = PAPERS_DIR / spec["file"]
        if not src.exists():
            raise FileNotFoundError(f"Missing image: {src}")

        enhanced = crop_and_enhance_page(spec)
        img_h_pt = usable_w_pt * (enhanced.height / enhanced.width)
        page_h_pt = img_h_pt + 2 * margin_pt

        buf = io.BytesIO()
        enhanced.save(buf, format="JPEG", quality=92, optimize=True)

        page = doc.new_page(width=page_w_pt, height=page_h_pt)
        rect = pymupdf.Rect(margin_pt, margin_pt, page_w_pt - margin_pt, page_h_pt - margin_pt)
        page.insert_image(rect, stream=buf.getvalue())

        if spec["year"] not in seen_years:
            seen_years.add(spec["year"])
            toc.append([1, f"{spec['year']} — {spec['exam']}", idx])
        toc.append([2, f"{spec['year']} {spec['page_label']}", idx])

        print(
            f"Page {idx}/{len(PAGES)}: {spec['file']} -> {enhanced.width}x{enhanced.height} "
            f"({page_w_pt:.0f}x{page_h_pt:.0f} pt)"
        )

    doc.set_metadata(
        {
            "title": "Water & Wastewater Treatment Technologies (CE 31703) - All PYQ Papers (2026, 2025, 2024, 2023, 2022, 2019)",
            "subject": "CE 31703 Water & Wastewater Treatment Technologies Previous Year Question Papers",
        }
    )
    doc.set_toc(toc)
    doc.save(OUT_PDF, garbage=4, deflate=True)
    doc.close()

    print(
        f"✓ Saved {len(PAGES)}-page PDF: {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
