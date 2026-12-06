#!/usr/bin/env python3
"""
scripts/generate_dhs_all_papers_pdf.py
Crops, perspective-straightens, enhances readability, and combines all DHS
(Design of Hydraulic Structures, CE-41006) PYQ question paper images in exact
chronological order (2025 -> 2024 -> 2023 -> 2022) into a tight, space-efficient
A4 PDF on the Desktop.
"""

import base64
import io
import math
import subprocess
import tempfile
from pathlib import Path

import pymupdf
from PIL import Image, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = REPO_ROOT / "subjects" / "dhs" / "papers"
OUT_DESKTOP = Path("/Users/shrid/Desktop/Design_of_Hydraulic_Structures_All_PYQ_Papers.pdf")
OLD_PUBLIC = (
    REPO_ROOT
    / "public"
    / "downloads"
    / "Design_of_Hydraulic_Structures_All_PYQ_Papers.pdf"
)

PAGES = [
    {
        "file": "2025_p1.png",
        "year": "2025",
        "exam": "Nov.–Dec. 2025 Examination",
        "page_label": "Page 1 of 2",
        # (TL, TR, BR, BL) in pixel coordinates of the 2480x3505 source
        "quad": [(375, 680), (1965, 600), (2075, 3055), (405, 3140)],
    },
    {
        "file": "2025_p2.png",
        "year": "2025",
        "exam": "Nov.–Dec. 2025 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(445, 450), (2055, 405), (2155, 3085), (425, 3145)],
    },
    {
        "file": "2024_p1.png",
        "year": "2024",
        "exam": "Nov.–Dec. 2024 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(345, 550), (2200, 580), (2145, 3145), (330, 3115)],
    },
    {
        "file": "2024_p2.png",
        "year": "2024",
        "exam": "Nov.–Dec. 2024 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(460, 530), (2015, 540), (2060, 3140), (415, 3090)],
    },
    {
        "file": "2023_p1.png",
        "year": "2023",
        "exam": "Nov.–Dec. 2023 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(380, 420), (2175, 520), (2140, 2930), (320, 2840)],
    },
    {
        "file": "2023_p2.png",
        "year": "2023",
        "exam": "Nov.–Dec. 2023 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(450, 415), (2055, 385), (2130, 3045), (380, 3085)],
    },
    {
        "file": "2022_p1.png",
        "year": "2022",
        "exam": "Nov.–Dec. 2022 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(465, 560), (2060, 600), (1995, 2935), (375, 2860)],
    },
    {
        "file": "2022_p2.png",
        "year": "2022",
        "exam": "Nov.–Dec. 2022 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(475, 685), (1995, 720), (1940, 3075), (455, 2995)],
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


def crop_and_enhance_page(img_path: Path, quad: list[tuple[int, int]]) -> Image.Image:
    """Perspective-crop the paper region cleanly and enhance contrast/readability."""
    with Image.open(img_path) as raw:
        im = raw.convert("L")

    tl, tr, br, bl = quad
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

    # Local illumination normalization to eliminate uneven spine/lighting shadows
    half = warped.resize(
        (max(1, out_w // 2), max(1, out_h // 2)), Image.Resampling.BILINEAR
    )
    bg_half = half.filter(ImageFilter.MaxFilter(25)).filter(
        ImageFilter.GaussianBlur(6)
    )
    bg = bg_half.resize((out_w, out_h), Image.Resampling.BILINEAR)

    g_bytes = warped.tobytes()
    b_bytes = bg.tobytes()
    out = bytearray(len(g_bytes))

    white_cut = 212
    black_cut = 72
    dark_mult = 0.30
    dark_floor = int(black_cut * dark_mult)

    for i in range(len(g_bytes)):
        b = b_bytes[i]
        if b < 35:
            b = 35
        val = (g_bytes[i] * 255) // b
        if val >= white_cut:
            val = 255
        elif val <= black_cut:
            val = int(val * dark_mult)
        else:
            t = (val - black_cut) / (white_cut - black_cut)
            t = t**1.15
            val = int(dark_floor + t * (255 - dark_floor))
        out[i] = max(0, min(255, val))

    res = Image.frombytes("L", (out_w, out_h), bytes(out))
    res = res.filter(ImageFilter.UnsharpMask(radius=1.0, percent=105, threshold=3))
    return res.convert("RGB")


def year_colors(year: str) -> tuple[str, str, str]:
    return {
        "2025": ("#ecfdf5", "#a7f3d0", "#065f46"),
        "2024": ("#e0f2fe", "#bae6fd", "#0369a1"),
        "2023": ("#ede9fe", "#ddd6fe", "#5b21b6"),
        "2022": ("#fef3c7", "#fde68a", "#b45309"),
    }.get(year, ("#f1f5f9", "#cbd5e1", "#475569"))


def image_to_data_uri(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=92, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def main() -> None:
    page_items = []
    for spec in PAGES:
        src = PAPERS_DIR / spec["file"]
        if not src.exists():
            raise FileNotFoundError(f"Missing image: {src}")
        enhanced = crop_and_enhance_page(src, spec["quad"])
        data_uri = image_to_data_uri(enhanced)
        page_items.append((spec, data_uri))
        print(f"Processed {spec['file']} -> {enhanced.width}x{enhanced.height}")

    total_pages = len(page_items)
    html_parts = [
        """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Design of Hydraulic Structures (DHS) • All PYQ Papers (2025, 2024, 2023, 2022)</title>
<style>
  @page {
    size: A4 portrait;
    margin: 3mm 3.5mm 3mm 3.5mm;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }
  body {
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    background: #ffffff;
    color: #0f172a;
  }
  .pdf-page {
    width: 100%;
    height: 291mm;
    min-height: 291mm;
    max-height: 291mm;
    page-break-after: always;
    page-break-inside: avoid;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }
  .pdf-page:last-child {
    page-break-after: auto;
  }
  .top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1px 4px 2px 4px;
    border-bottom: 1px solid #e2e8f0;
    margin-bottom: 2px;
    flex-shrink: 0;
  }
  .top-left {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .year-pill {
    font-size: 9.5px;
    font-weight: 700;
    padding: 1px 7px;
    border-radius: 8px;
  }
  .exam-title {
    font-size: 10px;
    font-weight: 700;
    color: #0f172a;
  }
  .page-tag {
    font-size: 9.5px;
    font-weight: 600;
    color: #475569;
  }
  .img-wrap {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 0;
    overflow: hidden;
    width: 100%;
  }
  .paper-img {
    width: 100%;
    height: 100%;
    object-fit: contain;
    display: block;
  }
</style>
</head>
<body>
"""
    ]

    for idx, (spec, data_uri) in enumerate(page_items, 1):
        bg, border, fg = year_colors(spec["year"])
        html_parts.append(
            f"""
<div class="pdf-page">
  <div class="top-bar">
    <div class="top-left">
      <span class="year-pill" style="background: {bg}; border: 1px solid {border}; color: {fg};">{spec['year']} Paper</span>
      <span class="exam-title">Design of Hydraulic Structures (CE-41006) • {spec['exam']}</span>
    </div>
    <span class="page-tag">{spec['page_label']} • ({idx}/{total_pages})</span>
  </div>
  <div class="img-wrap">
    <img class="paper-img" src="{data_uri}" alt="{spec['year']} {spec['page_label']}" />
  </div>
</div>
"""
        )

    html_parts.append("</body>\n</html>\n")

    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        html_path = tmp / "dhs_all_papers.html"
        raw_pdf_path = tmp / "dhs_raw.pdf"
        html_path.write_text("".join(html_parts), encoding="utf-8")

        subprocess.run(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={raw_pdf_path}",
                str(html_path),
            ],
            check=True,
        )

        doc = pymupdf.open(raw_pdf_path)
        doc.set_metadata(
            {
                "title": "Design of Hydraulic Structures (DHS) - All PYQ Papers (2025, 2024, 2023, 2022)",
                "subject": "CE-41006 Design of Hydraulic Structures Previous Year Question Papers",
            }
        )
        toc = []
        for idx, spec in enumerate(PAGES, 1):
            if spec["page_label"].startswith("Page 1"):
                toc.append([1, f"{spec['year']} — {spec['exam']}", idx])
            toc.append([2, f"{spec['year']} {spec['page_label']}", idx])
        doc.set_toc(toc)
        doc.save(OUT_DESKTOP, garbage=4, deflate=True)
        doc.close()

    if OLD_PUBLIC.exists():
        OLD_PUBLIC.unlink()
        print(f"Removed old file: {OLD_PUBLIC}")

    print(
        f"✓ Compiled {total_pages}-page PDF to Desktop: {OUT_DESKTOP} ({OUT_DESKTOP.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
