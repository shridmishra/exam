#!/usr/bin/env python3
"""
scripts/generate_sa1_all_papers_pdf.py
Combines all full SA-1 PYQ question paper pages in chronological order
(2026 -> 2025 -> 2024 -> 2023 -> 2022) into a single clean, readability-enhanced PDF
(no topic splitting, full papers in sequence).
"""

import base64
import subprocess
from pathlib import Path
from PIL import Image, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = REPO_ROOT / "subjects" / "sa-1" / "papers"
WORK_DIR = Path("/tmp/sa1_all_papers")
WORK_DIR.mkdir(parents=True, exist_ok=True)

OUT_DESKTOP = Path("/Users/shrid/Desktop/Structural_Analysis_1_All_PYQ_Papers.pdf")
OUT_DESKTOP_SA = Path("/Users/shrid/Desktop/sa/Structural_Analysis_1_All_PYQ_Papers.pdf")
OUT_PUBLIC = REPO_ROOT / "public" / "downloads" / "Structural_Analysis_1_All_PYQ_Papers.pdf"
OUT_PUBLIC.parent.mkdir(parents=True, exist_ok=True)

PAGES = [
    {
        "file": "2026_p1.jpg",
        "year": "2026",
        "exam": "April 2026 Examination",
        "page_label": "Page 1 of 2 (Questions)",
        "crop": (0.04, 0.00, 1.00, 0.99),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2026_p2.jpg",
        "year": "2026",
        "exam": "April 2026 Examination",
        "page_label": "Page 2 of 2 (Figures)",
        "crop": (0.00, 0.02, 0.98, 0.99),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2025_p1.jpg",
        "year": "2025",
        "exam": "December 2025 Examination",
        "page_label": "Page 1 of 2",
        "crop": (0.02, 0.00, 0.99, 0.99),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2025_p2.jpg",
        "year": "2025",
        "exam": "December 2025 Examination",
        "page_label": "Page 2 of 2",
        "crop": (0.02, 0.05, 0.98, 0.99),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2024_p1.jpg",
        "year": "2024",
        "exam": "November 2024 Examination",
        "page_label": "Page 1 of 2 (Questions)",
        "crop": (0.01, 0.00, 0.98, 0.99),
        "low_res": False,
        "watermark_clean": True,
    },
    {
        "file": "2024_p2.jpg",
        "year": "2024",
        "exam": "November 2024 Examination",
        "page_label": "Page 2 of 2 (Figures)",
        "crop": (0.00, 0.00, 0.99, 0.98),
        "low_res": False,
        "watermark_clean": True,
    },
    {
        "file": "2023_p1.jpg",
        "year": "2023",
        "exam": "November 2023 Examination",
        "page_label": "Page 1 of 2",
        "crop": (0.01, 0.01, 0.99, 0.98),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2023_p2.jpg",
        "year": "2023",
        "exam": "November 2023 Examination",
        "page_label": "Page 2 of 2",
        "crop": (0.02, 0.02, 0.98, 0.98),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2022_p1.jpg",
        "year": "2022",
        "exam": "December 2022 Examination",
        "page_label": "Page 1 of 2 (Questions)",
        "crop": (0.00, 0.01, 0.99, 0.98),
        "low_res": False,
        "watermark_clean": False,
    },
    {
        "file": "2022_p2.jpg",
        "year": "2022",
        "exam": "December 2022 Examination",
        "page_label": "Page 2 of 2 (Figures)",
        "crop": (0.02, 0.02, 0.99, 0.98),
        "low_res": False,
        "watermark_clean": False,
    },
]

def enhance_full_page(
    im: Image.Image,
    crop_box: tuple[float, float, float, float],
    low_res: bool,
    watermark_clean: bool = False,
) -> Image.Image:
    w0, h0 = im.size
    x1, y1, x2, y2 = crop_box
    cropped = im.crop((int(w0 * x1), int(h0 * y1), int(w0 * x2), int(h0 * y2))).convert("L")

    target_w = 1400
    scale = target_w / cropped.width
    gray = cropped.resize((target_w, int(cropped.height * scale)), Image.Resampling.LANCZOS)

    w, h = gray.size
    half = gray.resize((max(1, w // 2), max(1, h // 2)), Image.Resampling.BILINEAR)
    bg_half = half.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(4))
    bg = bg_half.resize((w, h), Image.Resampling.BILINEAR)

    g_bytes = gray.tobytes()
    b_bytes = bg.tobytes()
    out = bytearray(len(g_bytes))

    if watermark_clean:
        white_cut = 182
        black_cut = 105
        dark_mult = 0.30
    elif low_res:
        white_cut = 234
        black_cut = 34
        dark_mult = 0.42
    else:
        white_cut = 204
        black_cut = 88
        dark_mult = 0.32
    dark_floor = int(black_cut * dark_mult)

    for i in range(len(g_bytes)):
        b = b_bytes[i]
        p = g_bytes[i]
        val = (p * 255) // (b if b > 25 else 25)
        if val >= white_cut:
            val = 255
        elif val <= black_cut:
            val = int(val * dark_mult)
        else:
            val = int(dark_floor + (val - black_cut) * (255 - dark_floor) / (white_cut - black_cut))
        out[i] = val

    res = Image.frombytes("L", (w, h), bytes(out))
    if low_res:
        res = res.filter(ImageFilter.UnsharpMask(radius=0.9, percent=65, threshold=4))
    else:
        res = res.filter(ImageFilter.UnsharpMask(radius=1.1, percent=125, threshold=3))
    return res.convert("RGB")

def year_colors(year: str) -> tuple[str, str, str]:
    return {
        "2026": ("#eaf4ed", "#bbf7d0", "#15803d"),
        "2025": ("#ecfdf5", "#a7f3d0", "#065f46"),
        "2024": ("#e0f2fe", "#bae6fd", "#0369a1"),
        "2023": ("#ede9fe", "#ddd6fe", "#5b21b6"),
        "2022": ("#fef3c7", "#fde68a", "#b45309"),
    }.get(year, ("#f1f5f9", "#cbd5e1", "#475569"))

def main():
    page_items = []
    for idx, spec in enumerate(PAGES, 1):
        src = PAPERS_DIR / spec["file"]
        im = Image.open(src)
        enh = enhance_full_page(im, spec["crop"], spec["low_res"], spec["watermark_clean"])
        out_img = WORK_DIR / f"page_{idx}_{spec['file'].replace('.jpg', '.png')}"
        enh.save(out_img, optimize=True)
        b64 = base64.b64encode(out_img.read_bytes()).decode("ascii")
        page_items.append((spec, f"data:image/png;base64,{b64}"))
        print(f"✓ Enhanced {spec['file']} -> {out_img.name} ({enh.width}x{enh.height})")

    total_pages = len(page_items)
    html_parts = [f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Structural Analysis - I • All PYQ Papers (2026, 2025, 2024, 2023, 2022)</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 6mm 7mm 6mm 7mm;
  }}
  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}
  body {{
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    background: #ffffff;
    color: #0f172a;
  }}
  .pdf-page {{
    width: 100%;
    height: 285mm;
    min-height: 285mm;
    max-height: 285mm;
    page-break-after: always;
    page-break-inside: avoid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  .pdf-page:last-child {{
    page-break-after: auto;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 3px 6px 4px 6px;
    border-bottom: 1.5px solid #e2e8f0;
    margin-bottom: 4px;
    flex-shrink: 0;
  }}
  .top-left {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .year-pill {{
    font-size: 10px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 10px;
  }}
  .exam-title {{
    font-size: 11px;
    font-weight: 700;
    color: #0f172a;
  }}
  .page-tag {{
    font-size: 10px;
    font-weight: 600;
    color: #475569;
  }}
  .img-wrap {{
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 0;
    overflow: hidden;
    width: 100%;
  }}
  .paper-img {{
    max-width: 100%;
    max-height: 100%;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
  }}
  .bottom-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid #e2e8f0;
    padding-top: 3px;
    margin-top: 3px;
    font-size: 8.5px;
    color: #64748b;
    flex-shrink: 0;
  }}
</style>
</head>
<body>
"""]

    for idx, (spec, data_uri) in enumerate(page_items, 1):
        bg, border, fg = year_colors(spec["year"])
        html_parts.append(f"""
<div class="pdf-page">
  <div class="top-bar">
    <div class="top-left">
      <span class="year-pill" style="background: {bg}; border: 1px solid {border}; color: {fg};">{spec['year']} Paper</span>
      <span class="exam-title">Structural Analysis - I (CE31007) • {spec['exam']}</span>
    </div>
    <span class="page-tag">{spec['page_label']}</span>
  </div>
  <div class="img-wrap">
    <img class="paper-img" src="{data_uri}" alt="{spec['year']} {spec['page_label']}" />
  </div>
  <div class="bottom-bar">
    <span>Structural Analysis - I • Complete Chronological PYQ Papers (2026, 2025, 2024, 2023, 2022)</span>
    <span>Page {idx} of {total_pages}</span>
  </div>
</div>
""")

    html_parts.append("</body>\n</html>\n")
    html_path = WORK_DIR / "sa1_all_papers.html"
    html_path.write_text("".join(html_parts), encoding="utf-8")

    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    subprocess.run(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_DESKTOP}",
            str(html_path),
        ],
        check=True,
    )
    pdf_bytes = OUT_DESKTOP.read_bytes()
    OUT_PUBLIC.write_bytes(pdf_bytes)
    if OUT_DESKTOP_SA.parent.exists():
        OUT_DESKTOP_SA.write_bytes(pdf_bytes)
    print(f"✓ Compiled {total_pages}-page PDF to:")
    print(f"  - {OUT_DESKTOP} ({len(pdf_bytes):,} bytes)")
    print(f"  - {OUT_DESKTOP_SA} ({len(pdf_bytes):,} bytes)")
    print(f"  - {OUT_PUBLIC} ({len(pdf_bytes):,} bytes)")

if __name__ == "__main__":
    main()
