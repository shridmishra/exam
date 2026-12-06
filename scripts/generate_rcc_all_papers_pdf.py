#!/usr/bin/env python3
"""
scripts/generate_rcc_all_papers_pdf.py
Extracts the high-resolution RCC (Design of Advanced RCC Structures, CE-41001)
PYQ paper scans from subjects/rcc/papers/rcc.pdf, perspective-crops out dead
margins, enhances contrast/readability, and arranges all papers in exact
chronological order (2025 -> 2024 -> 2023 -> 2022 -> 2019) into a compact,
zero-wasted-space PDF on the Desktop.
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
SRC_PDF = REPO_ROOT / "subjects" / "rcc" / "papers" / "rcc.pdf"
OUT_DESKTOP = Path(
    "/Users/shrid/Desktop/Design_of_Advanced_RCC_Structures_All_PYQ_Papers.pdf"
)

PAGES = [
    {
        "src_page": 0,
        "year": "2025",
        "exam": "Dec. 2025 Examination",
        "page_label": "Page 1 of 2",
        # (TL, TR, BR, BL) in source image pixel coordinates
        "quad": [(0, 235), (1758, 290), (1758, 2810), (0, 2750)],
        "black_cut": 62,
        "white_cut": 216,
        "dark_mult": 0.35,
    },
    {
        "src_page": 1,
        "year": "2025",
        "exam": "Dec. 2025 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(0, 385), (1840, 405), (1840, 3210), (0, 3190)],
        "black_cut": 62,
        "white_cut": 216,
        "dark_mult": 0.35,
    },
    {
        "src_page": 2,
        "year": "2024",
        "exam": "Nov.–Dec. 2024 Examination",
        "page_label": "Page 1 of 1",
        "quad": [(0, 145), (1736, 185), (1736, 2740), (0, 2700)],
        "black_cut": 62,
        "white_cut": 216,
        "dark_mult": 0.35,
    },
    {
        "src_page": 3,
        "year": "2023",
        "exam": "Nov.–Dec. 2023 Examination",
        "page_label": "Page 1 of 1",
        "quad": [(20, 100), (1760, 45), (1785, 2605), (50, 2540)],
        "black_cut": 62,
        "white_cut": 216,
        "dark_mult": 0.35,
    },
    {
        "src_page": 4,
        "year": "2022",
        "exam": "Nov.–Dec. 2022 Examination",
        "page_label": "Page 1 of 2",
        "quad": [(0, 200), (1743, 195), (1743, 2595), (0, 2610)],
        "black_cut": 62,
        "white_cut": 216,
        "dark_mult": 0.35,
    },
    {
        "src_page": 5,
        "year": "2022",
        "exam": "Nov.–Dec. 2022 Examination",
        "page_label": "Page 2 of 2",
        "quad": [(0, 260), (1819, 210), (1819, 1995), (0, 1985)],
        "black_cut": 76,
        "white_cut": 214,
        "dark_mult": 0.28,
    },
    {
        "src_page": 6,
        "year": "2019",
        "exam": "Nov.–Dec. 2019 Examination",
        "page_label": "Page 1 of 1",
        "quad": [(0, 190), (1808, 190), (1808, 2315), (0, 2315)],
        "black_cut": 64,
        "white_cut": 216,
        "dark_mult": 0.34,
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


def crop_and_enhance_image(
    raw_bytes: bytes,
    quad: list[tuple[int, int]],
    black_cut: int,
    white_cut: int,
    dark_mult: float,
) -> Image.Image:
    """Perspective-crop the paper region cleanly and enhance contrast/readability."""
    with Image.open(io.BytesIO(raw_bytes)) as raw:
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
            t = t**1.1
            val = int(dark_floor + t * (255 - dark_floor))
        out[i] = max(0, min(255, val))

    res = Image.frombytes("L", (out_w, out_h), bytes(out))
    res = res.filter(ImageFilter.UnsharpMask(radius=1.0, percent=100, threshold=3))
    return res.convert("RGB")


def year_colors(year: str) -> tuple[str, str, str]:
    return {
        "2025": ("#ecfdf5", "#a7f3d0", "#065f46"),
        "2024": ("#e0f2fe", "#bae6fd", "#0369a1"),
        "2023": ("#ede9fe", "#ddd6fe", "#5b21b6"),
        "2022": ("#fef3c7", "#fde68a", "#b45309"),
        "2019": ("#ffe4e6", "#fecdd3", "#9f1239"),
    }.get(year, ("#f1f5f9", "#cbd5e1", "#475569"))


def image_to_data_uri(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=92, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def render_single_page_html(
    spec: dict,
    data_uri: str,
    idx: int,
    total_pages: int,
    page_w_mm: float,
    page_h_mm: float,
    img_w_mm: float,
    img_h_mm: float,
) -> str:
    bg, border, fg = year_colors(spec["year"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  @page {{
    size: {page_w_mm:.2f}mm {page_h_mm:.2f}mm;
    margin: 3mm 3.5mm 3mm 3.5mm;
  }}
  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}
  html, body {{
    margin: 0;
    padding: 0;
    width: {img_w_mm:.2f}mm;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    background: #ffffff;
    color: #0f172a;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1px 4px 3px 4px;
    border-bottom: 1px solid #e2e8f0;
    margin-bottom: 3px;
  }}
  .top-left {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .year-pill {{
    font-size: 9.5px;
    font-weight: 700;
    padding: 1px 7px;
    border-radius: 8px;
  }}
  .exam-title {{
    font-size: 10px;
    font-weight: 700;
    color: #0f172a;
  }}
  .page-tag {{
    font-size: 9.5px;
    font-weight: 600;
    color: #475569;
  }}
  .paper-img {{
    width: {img_w_mm:.2f}mm;
    height: {img_h_mm:.2f}mm;
    display: block;
  }}
</style>
</head>
<body>
  <div class="top-bar">
    <div class="top-left">
      <span class="year-pill" style="background: {bg}; border: 1px solid {border}; color: {fg};">{spec['year']} Paper</span>
      <span class="exam-title">Design of Advanced RCC Structures (CE-41001) • {spec['exam']}</span>
    </div>
    <span class="page-tag">{spec['page_label']} • ({idx}/{total_pages})</span>
  </div>
  <img class="paper-img" src="{data_uri}" alt="{spec['year']} {spec['page_label']}" />
</body>
</html>
"""


def main() -> None:
    if not SRC_PDF.exists():
        raise FileNotFoundError(f"Missing source PDF: {SRC_PDF}")

    src_doc = pymupdf.open(SRC_PDF)
    total_pages = len(PAGES)
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

    page_w_mm = 210.0
    usable_w_mm = page_w_mm - 7.0  # 3.5mm left + 3.5mm right margin
    header_plus_margins_mm = 13.5  # 3mm top + ~6.5mm top-bar + 3mm bottom + 1mm buffer

    merged_doc = pymupdf.open()

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for idx, spec in enumerate(PAGES, 1):
            src_page = src_doc[spec["src_page"]]
            xref = src_page.get_images(full=True)[0][0]
            raw_bytes = src_doc.extract_image(xref)["image"]

            enhanced = crop_and_enhance_image(
                raw_bytes,
                spec["quad"],
                spec["black_cut"],
                spec["white_cut"],
                spec["dark_mult"],
            )
            img_h_mm = usable_w_mm * (enhanced.height / enhanced.width)
            page_h_mm = header_plus_margins_mm + img_h_mm

            html_str = render_single_page_html(
                spec=spec,
                data_uri=image_to_data_uri(enhanced),
                idx=idx,
                total_pages=total_pages,
                page_w_mm=page_w_mm,
                page_h_mm=page_h_mm,
                img_w_mm=usable_w_mm,
                img_h_mm=img_h_mm,
            )

            html_path = tmp / f"page_{idx}.html"
            pdf_path = tmp / f"page_{idx}.pdf"
            html_path.write_text(html_str, encoding="utf-8")

            subprocess.run(
                [
                    chrome,
                    "--headless",
                    "--disable-gpu",
                    "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}",
                    str(html_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            single_doc = pymupdf.open(pdf_path)
            # Keep exact single page (guard against any accidental trailing overflow)
            merged_doc.insert_pdf(single_doc, from_page=0, to_page=0)
            single_doc.close()
            print(
                f"Processed page {idx}/{total_pages}: {spec['year']} {spec['page_label']} "
                f"-> {enhanced.width}x{enhanced.height} ({page_w_mm:.0f}x{page_h_mm:.1f}mm)"
            )

    src_doc.close()

    merged_doc.set_metadata(
        {
            "title": "Design of Advanced RCC Structures (CE-41001) - All PYQ Papers (2025, 2024, 2023, 2022, 2019)",
            "subject": "CE-41001 Design of Advanced RCC Structures Previous Year Question Papers",
        }
    )
    toc = []
    seen_years = set()
    for idx, spec in enumerate(PAGES, 1):
        if spec["year"] not in seen_years:
            seen_years.add(spec["year"])
            toc.append([1, f"{spec['year']} — {spec['exam']}", idx])
        toc.append([2, f"{spec['year']} {spec['page_label']}", idx])
    merged_doc.set_toc(toc)
    merged_doc.save(OUT_DESKTOP, garbage=4, deflate=True)
    merged_doc.close()

    print(
        f"✓ Compiled {total_pages}-page PDF to Desktop: {OUT_DESKTOP} "
        f"({OUT_DESKTOP.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
