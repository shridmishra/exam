#!/usr/bin/env python3
"""
Generate high-precision, publication-grade engineering SVG diagrams for
Water & Wastewater Treatment Technologies (CE 31703) PYQs in public/images/water/.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "public" / "images" / "water"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def svg_wrap(w: int, h: int, title: str, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" font-family="Inter, Arial, Helvetica, sans-serif">\n'
        f'  <defs>\n'
        f'    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#0f172a" />\n'
        f'    </marker>\n'
        f'    <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#0284c7" />\n'
        f'    </marker>\n'
        f'    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#0f766e" />\n'
        f'    </marker>\n'
        f'    <marker id="arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#b45309" />\n'
        f'    </marker>\n'
        f'    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#be123c" />\n'
        f'    </marker>\n'
        f'{defs}'
        f'  </defs>\n'
        f'  <rect width="{w}" height="{h}" fill="#ffffff" />\n'
        f'  <text x="{w // 2}" y="30" text-anchor="middle" font-size="17" font-weight="700" fill="#0f172a">{title}</text>\n'
        f'  <line x1="28" y1="44" x2="{w - 28}" y2="44" stroke="#e2e8f0" stroke-width="1.2" />\n'
        f'{body}\n'
        f'</svg>\n'
    )


def save_svg(filename: str, content: str) -> None:
    ET.fromstring(content)  # Strict XML validation
    path = OUT_DIR / filename
    path.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# UNIT 1 DIAGRAMS
# ---------------------------------------------------------------------------

def build_horizontal_sedimentation_tank() -> str:
    body = """
  <!-- TOP: PLAN VIEW -->
  <text x="420" y="64" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Plan View (Rectangular Basin, L : B = 3 to 5)</text>
  <rect x="115" y="76" width="600" height="118" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <!-- Inlet & Outlet Zones -->
  <line x1="185" y1="76" x2="185" y2="194" stroke="#334155" stroke-width="1.6" stroke-dasharray="6 4" />
  <line x1="650" y1="76" x2="650" y2="194" stroke="#334155" stroke-width="1.6" stroke-dasharray="6 4" />
  <!-- Influent & Effluent pipes -->
  <rect x="52" y="125" width="63" height="20" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <line x1="62" y1="135" x2="106" y2="135" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="80" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Influent Q</text>

  <rect x="715" y="125" width="63" height="20" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.6" />
  <line x1="722" y1="135" x2="768" y2="135" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="748" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Effluent</text>

  <!-- Effluent Weir Launder -->
  <rect x="676" y="76" width="39" height="118" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.4" />
  <text x="695" y="139" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e" transform="rotate(-90 695 139)">Effluent Launder</text>

  <!-- Plan Flow Arrows -->
  <line x1="220" y1="106" x2="610" y2="106" stroke="#0284c7" stroke-width="1.7" marker-end="url(#arr-blue)" />
  <line x1="220" y1="135" x2="610" y2="135" stroke="#0284c7" stroke-width="1.7" marker-end="url(#arr-blue)" />
  <line x1="220" y1="164" x2="610" y2="164" stroke="#0284c7" stroke-width="1.7" marker-end="url(#arr-blue)" />
  <text x="150" y="139" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Inlet</text>
  <text x="415" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">Uniform Horizontal Flow (vh ≤ 0.3 m/min)</text>
  <!-- Width B -->
  <line x1="88" y1="76" x2="88" y2="194" stroke="#0f172a" stroke-width="1.3" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="76" y="140" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">B</text>

  <!-- BOTTOM: LONGITUDINAL SECTION -->
  <text x="420" y="226" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(b) Longitudinal Section Showing Four Functional Zones &amp; Ideal Particle Trajectory</text>

  <!-- Concrete Outer Walls & Hopper Bottom -->
  <path d="M 115 246 L 115 398 L 165 444 L 225 444 L 245 398 L 715 380 L 715 246" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <!-- Freeboard Space -->
  <rect x="116" y="246" width="598" height="22" fill="#ffffff" />
  <!-- Water Surface -->
  <line x1="115" y1="268" x2="715" y2="268" stroke="#0284c7" stroke-width="2.2" />
  <text x="440" y="261" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Freeboard (0.5 m)</text>

  <!-- Zone Separators -->
  <line x1="185" y1="268" x2="185" y2="398" stroke="#334155" stroke-width="1.6" stroke-dasharray="5 4" />
  <line x1="650" y1="268" x2="650" y2="383" stroke="#334155" stroke-width="1.6" stroke-dasharray="5 4" />
  <line x1="185" y1="362" x2="650" y2="362" stroke="#92400e" stroke-width="1.5" stroke-dasharray="6 4" />

  <!-- Perforated Inlet Baffle -->
  <g stroke="#0f172a" stroke-width="3">
    <line x1="168" y1="274" x2="168" y2="296" />
    <line x1="168" y1="306" x2="168" y2="328" />
    <line x1="168" y1="338" x2="168" y2="360" />
  </g>
  <text x="150" y="392" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Inlet</text>
  <text x="150" y="405" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Baffle</text>

  <!-- Sludge Hopper Fill & Withdrawal Pipe -->
  <polygon points="140,398 165,444 225,444 245,398 650,382 650,362 185,362" fill="#fde68a" fill-opacity="0.72" />
  <path d="M 195 444 L 195 468 L 118 468" fill="none" stroke="#78350f" stroke-width="3" marker-end="url(#arr-amber)" />
  <text x="208" y="468" font-size="11" font-weight="700" fill="#78350f">Sludge Drain Pipe (1%–2% floor slope)</text>

  <!-- Scum Baffle & V-notch Weir -->
  <line x1="658" y1="260" x2="658" y2="305" stroke="#0f172a" stroke-width="2.4" />
  <rect x="676" y="268" width="39" height="34" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <path d="M 664 268 L 676 268" stroke="#0f766e" stroke-width="2" />
  <rect x="715" y="282" width="60" height="16" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.5" />
  <line x1="720" y1="290" x2="768" y2="290" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />
  <text x="745" y="276" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Effluent</text>

  <!-- Influent Pipe Section -->
  <rect x="52" y="280" width="63" height="18" fill="#bae6fd" stroke="#0f172a" stroke-width="1.5" />
  <line x1="62" y1="289" x2="108" y2="289" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />

  <!-- Ideal Particle Settling Trajectories (Camp-Hazen) -->
  <line x1="185" y1="270" x2="650" y2="362" stroke="#be123c" stroke-width="2.2" marker-end="url(#arr-red)" />
  <line x1="185" y1="312" x2="435" y2="362" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arr-teal)" />
  <text x="415" y="294" text-anchor="middle" font-size="12" font-weight="700" fill="#be123c">Critical Trajectory (vs = v0 = Q/As)</text>
  <rect x="255" y="341" width="120" height="15" rx="3" fill="#e0f2fe" />
  <text x="315" y="352" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Removed at depth y</text>
  <text x="440" y="378" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">4. Sludge Zone (No Resuspension)</text>

  <!-- Dimension Lines: L and H -->
  <line x1="185" y1="414" x2="650" y2="414" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="335" y="405" width="165" height="18" fill="#ffffff" />
  <text x="418" y="418" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Settling Length L = vh · td</text>

  <line x1="742" y1="268" x2="742" y2="362" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="750" y="320" font-size="11.5" font-weight="700" fill="#0f172a">SWD (H)</text>
  <text x="750" y="335" font-size="10.5" fill="#475569">3.0–4.5 m</text>
"""
    return svg_wrap(840, 488, "Horizontal Rectangular Sedimentation Tank — Plan &amp; Longitudinal Section", body)


def build_circular_water_clarifier() -> str:
    body = """
  <!-- LEFT: SECTIONAL ELEVATION -->
  <text x="275" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Sectional Elevation (Central Feed, Radial Flow)</text>

  <!-- Outer Tank Profile -->
  <path d="M 45 112 L 45 278 L 245 316 L 260 348 L 290 348 L 305 316 L 505 278 L 505 112" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <rect x="46" y="112" width="458" height="22" fill="#ffffff" />
  <line x1="45" y1="134" x2="505" y2="134" stroke="#0284c7" stroke-width="2.2" />

  <!-- Peripheral Effluent Launder -->
  <rect x="45" y="134" width="26" height="24" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <rect x="479" y="134" width="26" height="24" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <text x="48" y="102" font-size="10.5" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="455" y="102" font-size="10.5" font-weight="700" fill="#0f766e">Launder</text>

  <!-- Central Feedwell Drum & Vertical Influent Pipe -->
  <rect x="266" y="145" width="18" height="175" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <path d="M 275 348 L 275 390 L 120 390" fill="none" stroke="#0284c7" stroke-width="4" />
  <line x1="145" y1="390" x2="215" y2="390" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="120" y="380" font-size="11" font-weight="700" fill="#0369a1">Influent Q</text>

  <!-- Feedwell Baffle Drum -->
  <rect x="225" y="126" width="100" height="86" fill="none" stroke="#0f172a" stroke-width="2.2" />
  <text x="275" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Central Feedwell (0.2D)</text>

  <!-- Radial Flow Arrows -->
  <path d="M 255 170 Q 230 220 185 205 L 82 146" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />
  <path d="M 295 170 Q 320 220 365 205 L 468 146" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

  <!-- Mechanical Sludge Scraper Arms & Hopper -->
  <polygon points="245,316 260,348 290,348 305,316" fill="#fde68a" stroke="#92400e" stroke-width="1.5" />
  <line x1="90" y1="274" x2="255" y2="312" stroke="#78350f" stroke-width="2.2" />
  <line x1="460" y1="274" x2="295" y2="312" stroke="#78350f" stroke-width="2.2" />
  <text x="145" y="264" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Rotating Scraper Truss</text>
  <text x="410" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">1:12 Floor Slope</text>

  <!-- Sludge Withdrawal -->
  <path d="M 275 348 L 275 415 L 415 415" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="420" y="419" font-size="11" font-weight="700" fill="#78350f">Sludge Out</text>

  <!-- Dimensions H & D -->
  <line x1="45" y1="90" x2="505" y2="90" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="218" y="80" width="114" height="18" fill="#ffffff" />
  <text x="275" y="93" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Diameter D = √(4As/π)</text>

  <line x1="28" y1="134" x2="28" y2="278" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="22" y="210" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">H</text>

  <!-- RIGHT: PLAN VIEW -->
  <line x1="540" y1="58" x2="540" y2="415" stroke="#e2e8f0" stroke-width="1.2" />
  <text x="690" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(b) Plan View</text>

  <circle cx="690" cy="222" r="118" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <circle cx="690" cy="222" r="104" fill="none" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="4 3" />
  <circle cx="690" cy="222" r="24" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8" />
  <line x1="690" y1="222" x2="808" y2="222" stroke="#78350f" stroke-width="3" />
  <text x="748" y="213" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Scraper Bridge</text>

  <!-- Radial flow arrows -->
  <line x1="690" y1="194" x2="690" y2="128" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="690" y1="250" x2="690" y2="316" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="662" y1="222" x2="596" y2="222" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <text x="690" y="366" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">V = Q·td/24 | As = πD²/4</text>
  <text x="690" y="384" text-anchor="middle" font-size="11" fill="#475569">Plain Water SOR = 12–18 m³/m²/d</text>
"""
    return svg_wrap(840, 440, "Circular Water Sedimentation Tank — Plan &amp; Cross-Section", body)


def build_rapid_mixing_devices() -> str:
    body = """
  <!-- LEFT PANEL: Mechanical Flash Mixer -->
  <text x="215" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">1. Mechanical Impeller Flash Mixer (G = 300–700 s⁻¹)</text>

  <!-- Section -->
  <rect x="115" y="136" width="160" height="132" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="116" y="136" width="158" height="18" fill="#ffffff" />
  <line x1="115" y1="154" x2="275" y2="154" stroke="#0284c7" stroke-width="2" />
  <!-- Motor & Shaft -->
  <rect x="172" y="88" width="46" height="32" rx="4" fill="#334155" stroke="#0f172a" stroke-width="1.6" />
  <text x="195" y="108" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Motor</text>
  <line x1="195" y1="120" x2="195" y2="230" stroke="#0f172a" stroke-width="3" />
  <!-- Turbine Blades -->
  <rect x="163" y="220" width="64" height="10" rx="2" fill="#1e293b" />
  <!-- Wall Baffles -->
  <rect x="117" y="160" width="12" height="96" fill="#94a3b8" stroke="#0f172a" stroke-width="1.2" />
  <rect x="261" y="160" width="12" height="96" fill="#94a3b8" stroke="#0f172a" stroke-width="1.2" />
  <!-- Coagulant Feed -->
  <path d="M 152 115 L 152 162" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="148" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#be123c">Alum Dose</text>
  <!-- Raw In & Mixed Out -->
  <line x1="65" y1="182" x2="110" y2="182" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="86" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Raw Q</text>
  <line x1="275" y1="182" x2="322" y2="182" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="302" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">To Flocc.</text>

  <!-- Plan Inset -->
  <circle cx="195" cy="342" r="52" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8" />
  <circle cx="195" cy="342" r="20" fill="none" stroke="#0f172a" stroke-width="2" />
  <line x1="175" y1="342" x2="215" y2="342" stroke="#0f172a" stroke-width="2.2" />
  <line x1="195" y1="322" x2="195" y2="362" stroke="#0f172a" stroke-width="2.2" />
  <!-- 4 Baffles -->
  <rect x="192" y="290" width="6" height="11" fill="#475569" />
  <rect x="192" y="383" width="6" height="11" fill="#475569" />
  <rect x="143" y="339" width="11" height="6" fill="#475569" />
  <rect x="236" y="339" width="11" height="6" fill="#475569" />
  <text x="195" y="414" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Plan: 4 Wall Baffles (0.1D), td = 30–60 s</text>

  <!-- Divider -->
  <line x1="415" y1="54" x2="415" y2="424" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT PANEL: Hydraulic Jump & Baffled Channel -->
  <text x="625" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">2. Hydraulic Mixers (No Moving Parts)</text>

  <!-- 2a: Hydraulic Jump -->
  <text x="625" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">(a) Hydraulic Jump / Standing Wave Weir</text>
  <path d="M 455 182 L 545 182 L 580 206 L 785 206 L 785 224 L 455 224 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 455 128 L 535 128 Q 565 134 585 186 Q 605 152 630 156 L 785 156 L 785 206 L 580 206 L 545 182 L 455 182 Z" fill="#bae6fd" fill-opacity="0.7" />
  <path d="M 455 128 L 535 128 Q 565 134 585 186 Q 605 152 630 156 L 785 156" fill="none" stroke="#0284c7" stroke-width="2" />
  <path d="M 588 118 L 588 164" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="588" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Alum Injection at Jump</text>
  <text x="630" y="192" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Turbulent Hydraulic Jump Roller</text>

  <!-- 2b: Over-and-Under Baffled Channel -->
  <text x="625" y="258" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">(b) Around-the-End / Over-Under Baffled Channel</text>
  <rect x="455" y="272" width="330" height="118" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8" />
  <line x1="520" y1="272" x2="520" y2="358" stroke="#334155" stroke-width="4" />
  <line x1="585" y1="304" x2="585" y2="390" stroke="#334155" stroke-width="4" />
  <line x1="650" y1="272" x2="650" y2="358" stroke="#334155" stroke-width="4" />
  <line x1="715" y1="304" x2="715" y2="390" stroke="#334155" stroke-width="4" />
  <path d="M 465 300 L 495 300 L 495 372 L 552 372 L 552 290 L 618 290 L 618 372 L 682 372 L 682 290 L 755 290" fill="none" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="620" y="414" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">180° Eddy Turbulence | P = G²·μ·V = γw·Q·hL</text>
"""
    return svg_wrap(840, 440, "Rapid Mixing (Flash Mix) Devices — Mechanical &amp; Hydraulic Types", body)


def build_wtp_flowchart_conventional() -> str:
    body = """
  <!-- Row 1: Raw Water -> Cascade Aerator -> Flash Mixer -> Clariflocculator -->
  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <rect x="28" y="80" width="142" height="72" rx="8" fill="#f1f5f9" stroke="#334155" stroke-width="1.8" />
    <text x="99" y="107" fill="#0f172a">Raw River Intake</text>
    <text x="99" y="125" font-size="10.5" font-weight="500" fill="#475569">+ Coarse/Fine Screens</text>
    <text x="99" y="141" font-size="10.5" fill="#0369a1">Q = 27.5 MLD</text>

    <line x1="170" y1="116" x2="212" y2="116" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />

    <rect x="218" y="80" width="160" height="72" rx="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
    <text x="298" y="107" fill="#0369a1">Cascade Aerator</text>
    <text x="298" y="125" font-size="10.5" font-weight="500" fill="#334155">4–5 Steps, D ≈ 6.5 m</text>
    <text x="298" y="141" font-size="10" fill="#475569">Strips CO₂/H₂S, adds DO</text>

    <line x1="378" y1="116" x2="420" y2="116" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />

    <rect x="426" y="80" width="166" height="72" rx="8" fill="#fee2e2" stroke="#be123c" stroke-width="1.8" />
    <text x="509" y="107" fill="#9f1239">Flash Mixer (Alum)</text>
    <text x="509" y="125" font-size="10.5" font-weight="500" fill="#334155">td = 45 s, G = 500 s⁻¹</text>
    <text x="509" y="141" font-size="10" fill="#475569">V = 14.3 m³ (D=2.4 m)</text>

    <line x1="592" y1="116" x2="634" y2="116" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />

    <rect x="640" y="80" width="172" height="72" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.8" />
    <text x="726" y="107" fill="#92400e">Clariflocculator (2 Nos.)</text>
    <text x="726" y="125" font-size="9.5" font-weight="600" fill="#334155">Flocc 30 min | Settling 2.5 hr</text>
    <text x="726" y="141" font-size="10" fill="#475569">Df = 9 m, Dc = 25 m</text>
  </g>

  <!-- Connector down from Clariflocculator to Row 2 -->
  <path d="M 726 152 L 726 220" fill="none" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />

  <!-- Row 2 (Right to Left flow): Rapid Sand Filters -> Post-Chlorination -> CWR -> Distribution -->
  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <rect x="640" y="226" width="172" height="74" rx="8" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.8" />
    <text x="726" y="253" fill="#6b21a8">Rapid Sand Filters</text>
    <text x="726" y="271" font-size="10.5" font-weight="500" fill="#334155">6 Beds + 1 Standby</text>
    <text x="726" y="287" font-size="10" fill="#475569">7.5 m × 5.5 m (rf=5 m/h)</text>

    <line x1="640" y1="263" x2="598" y2="263" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />

    <rect x="426" y="226" width="166" height="74" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8" />
    <text x="509" y="253" fill="#0f766e">Post-Chlorination</text>
    <text x="509" y="271" font-size="10.5" font-weight="500" fill="#334155">Contact Time = 30 min</text>
    <text x="509" y="287" font-size="10" fill="#475569">Free Residual ≥ 0.2 mg/L</text>

    <line x1="426" y1="263" x2="384" y2="263" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />

    <rect x="218" y="226" width="160" height="74" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
    <text x="298" y="253" fill="#166534">Clear Water Reservoir</text>
    <text x="298" y="271" font-size="10.5" font-weight="500" fill="#334155">8-hr Storage (9200 m³)</text>
    <text x="298" y="287" font-size="10" fill="#475569">55 m × 42 m × 4.0 m</text>

    <line x1="218" y1="263" x2="176" y2="263" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />

    <rect x="28" y="226" width="142" height="74" rx="8" fill="#f0fdf4" stroke="#166534" stroke-width="1.8" />
    <text x="99" y="257" fill="#166534">Supply Pumps &amp;</text>
    <text x="99" y="275" fill="#166534">City Distribution</text>
  </g>

  <!-- Sludge & Backwash Loop (routed cleanly outside Rapid Sand Filter box) -->
  <rect x="218" y="334" width="374" height="44" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.4" stroke-dasharray="5 3" />
  <text x="405" y="360" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">Sludge &amp; Backwash: Clarifier Sludge → Thickener → Drying Beds | Wash Recycled</text>
  <path d="M 812 128 L 826 128 L 826 364 L 598 364" fill="none" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-amber)" />
  <path d="M 726 300 L 726 348 L 598 348" fill="none" stroke="#7e22ce" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr)" />
"""
    return svg_wrap(840, 396, "Conventional Water Treatment Plant Flowchart (27.5 MLD Ujjain WTP)", body)


def build_desalination_irrigation_flowcharts() -> str:
    body = """
  <!-- SECTION (i) SEAWATER DESALINATION -->
  <rect x="24" y="56" width="792" height="162" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="40" y="78" font-size="13" font-weight="700" fill="#0369a1">(i) Seawater Desalination for Potable Supply (Raw TDS ≈ 35,000 mg/L → Treated TDS ≤ 500 mg/L)</text>

  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <!-- Alt 1: SWRO -->
    <text x="82" y="114" fill="#0f172a" text-anchor="start">Alt 1 (SWRO):</text>
    <rect x="165" y="94" width="96" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="213" y="115" fill="#0369a1">Intake + Screen</text>
    <line x1="261" y1="111" x2="281" y2="111" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="286" y="94" width="112" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="342" y="115" fill="#0369a1">DMF / UF + 5μm</text>
    <line x1="398" y1="111" x2="418" y2="111" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="423" y="94" width="106" height="34" rx="5" fill="#fee2e2" stroke="#be123c" stroke-width="1.5" />
    <text x="476" y="115" fill="#9f1239">HP Pump (60 bar)</text>
    <line x1="529" y1="111" x2="549" y2="111" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="554" y="94" width="116" height="34" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="612" y="115" fill="#6b21a8">SWRO Membranes</text>
    <line x1="670" y1="111" x2="690" y2="111" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="695" y="94" width="108" height="34" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="749" y="115" fill="#0f766e">Remineralize + Cl₂</text>

    <!-- Alt 2: MSF -->
    <text x="82" y="176" fill="#0f172a" text-anchor="start">Alt 2 (MSF):</text>
    <rect x="165" y="156" width="96" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="213" y="177" fill="#0369a1">Intake + Deaerator</text>
    <line x1="261" y1="173" x2="281" y2="173" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="286" y="156" width="112" height="34" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="342" y="177" fill="#92400e">Brine Heater (110°C)</text>
    <line x1="398" y1="173" x2="418" y2="173" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />

    <rect x="423" y="156" width="128" height="34" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="487" y="177" fill="#92400e">Multi-Stage Flash (25×)</text>
    <line x1="551" y1="173" x2="571" y2="173" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="576" y="156" width="104" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="628" y="177" fill="#0369a1">Distillate Condenser</text>
    <line x1="680" y1="173" x2="700" y2="173" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="705" y="156" width="98" height="34" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="754" y="177" fill="#0f766e">CaCO₃ + Potable</text>
  </g>

  <!-- SECTION (ii) GROUNDWATER FOR IRRIGATION -->
  <rect x="24" y="232" width="792" height="162" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="40" y="254" font-size="13" font-weight="700" fill="#166534">(ii) Brackish Groundwater for Irrigation (Target EC &lt; 2250 μS/cm, SAR &lt; 10, Boron &lt; 1 mg/L)</text>

  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <!-- Alt 1: Gypsum + Blending -->
    <text x="40" y="292" fill="#0f172a" text-anchor="start">Alt 1 (Gypsum):</text>
    <rect x="165" y="272" width="106" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="218" y="293" fill="#0369a1">Tube Well Pump</text>
    <line x1="271" y1="289" x2="293" y2="289" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="298" y="272" width="114" height="34" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="355" y="293" fill="#92400e">Sand Separator</text>
    <line x1="412" y1="289" x2="434" y2="289" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="439" y="272" width="124" height="34" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="501" y="293" fill="#166534">Gypsum Bed (Ca²⁺)</text>
    <line x1="563" y1="289" x2="585" y2="289" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="590" y="272" width="112" height="34" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="646" y="293" fill="#0f766e">Canal Water Blend</text>
    <line x1="702" y1="289" x2="720" y2="289" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="725" y="272" width="78" height="34" rx="5" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5" />
    <text x="764" y="293" fill="#166534">Irrigation</text>

    <!-- Alt 2: BWRO -->
    <text x="40" y="354" fill="#0f172a" text-anchor="start">Alt 2 (BWRO):</text>
    <rect x="165" y="334" width="106" height="34" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="218" y="355" fill="#0369a1">Tube Well + MMF</text>
    <line x1="271" y1="351" x2="293" y2="351" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="298" y="334" width="114" height="34" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="355" y="355" fill="#6b21a8">Antiscalant + 5μm</text>
    <line x1="412" y1="351" x2="434" y2="351" stroke="#7e22ce" stroke-width="1.8" marker-end="url(#arr)" />

    <rect x="439" y="334" width="124" height="34" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="501" y="355" fill="#6b21a8">LP BWRO (15 bar)</text>
    <line x1="563" y1="351" x2="585" y2="351" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="590" y="334" width="112" height="34" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="646" y="355" fill="#0f766e">Permeate Blend</text>
    <line x1="702" y1="351" x2="720" y2="351" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="725" y="334" width="78" height="34" rx="5" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5" />
    <text x="764" y="355" fill="#166534">Drip Filter</text>
  </g>
"""
    return svg_wrap(840, 412, "Water Treatment Process Flow Diagrams — Seawater Desalination &amp; Irrigation Supply", body)


# ---------------------------------------------------------------------------
# UNIT 2 DIAGRAMS
# ---------------------------------------------------------------------------

def build_clariflocculator_section() -> str:
    body = """
  <!-- Outer Clarifier Concrete Basin -->
  <path d="M 60 118 L 60 288 L 385 338 L 402 368 L 438 368 L 455 338 L 780 288 L 780 118" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <rect x="61" y="118" width="718" height="24" fill="#ffffff" />
  <line x1="60" y1="142" x2="780" y2="142" stroke="#0284c7" stroke-width="2.2" />

  <!-- Inner Concentric Flocculation Chamber Wall (Df) -->
  <rect x="285" y="136" width="270" height="150" fill="#fef3c7" fill-opacity="0.35" stroke="#0f172a" stroke-width="2.4" />
  <!-- Gap at bottom of flocculator wall for flocculated water exit -->
  <line x1="285" y1="266" x2="285" y2="286" stroke="#e0f2fe" stroke-width="4" />
  <line x1="555" y1="266" x2="555" y2="286" stroke="#e0f2fe" stroke-width="4" />

  <!-- Central Feed Pier & Motor Bridge -->
  <rect x="380" y="76" width="80" height="26" rx="4" fill="#334155" stroke="#0f172a" stroke-width="1.5" />
  <text x="420" y="93" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Drive Motor</text>
  <line x1="60" y1="108" x2="780" y2="108" stroke="#475569" stroke-width="3" />
  <rect x="408" y="146" width="24" height="185" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />

  <!-- Flocculator Paddles -->
  <g stroke="#92400e" stroke-width="2.2">
    <line x1="332" y1="168" x2="332" y2="248" />
    <line x1="358" y1="168" x2="358" y2="248" />
    <line x1="482" y1="168" x2="482" y2="248" />
    <line x1="508" y1="168" x2="508" y2="248" />
    <line x1="315" y1="208" x2="525" y2="208" stroke="#475569" stroke-width="1.6" />
  </g>
  <text x="345" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">Slow Paddles</text>
  <text x="495" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">tf = 30 min</text>

  <!-- Flow Paths -->
  <path d="M 225 402 L 420 402 L 420 355" fill="none" stroke="#0284c7" stroke-width="3.6" />
  <line x1="265" y1="402" x2="345" y2="402" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="215" y="406" text-anchor="end" font-size="11.5" font-weight="700" fill="#0369a1">Coagulated Influent</text>

  <path d="M 405 164 Q 360 220 285 272 Q 190 260 110 154" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />
  <path d="M 435 164 Q 480 220 555 272 Q 650 260 730 154" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />

  <!-- Peripheral Launders -->
  <rect x="60" y="142" width="32" height="24" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <rect x="748" y="142" width="32" height="24" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <text x="148" y="176" font-size="11" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="692" y="176" text-anchor="end" font-size="11" font-weight="700" fill="#0f766e">Effluent Launder</text>

  <!-- Clarifier Zone Labels & Scraper -->
  <text x="175" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Outer Clarifier Zone</text>
  <text x="175" y="234" text-anchor="middle" font-size="10.5" fill="#334155">(SOR = 35 m³/m²/d)</text>
  <text x="665" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Outer Clarifier Zone</text>
  <text x="665" y="234" text-anchor="middle" font-size="10.5" fill="#334155">(tc = 2.5 hr, SWD = 3.5 m)</text>

  <!-- Scraper Truss & Central Hopper -->
  <polygon points="385,338 402,368 438,368 455,338" fill="#fde68a" stroke="#92400e" stroke-width="1.5" />
  <line x1="95" y1="286" x2="390" y2="334" stroke="#78350f" stroke-width="2.2" />
  <line x1="745" y1="286" x2="450" y2="334" stroke="#78350f" stroke-width="2.2" />
  <path d="M 420 368 L 420 408 L 570 408" fill="none" stroke="#78350f" stroke-width="3" marker-end="url(#arr-amber)" />
  <text x="578" y="412" font-size="11.5" font-weight="700" fill="#78350f">Sludge Withdrawal Pipe</text>

  <!-- Dimensions Df & Do -->
  <line x1="285" y1="62" x2="555" y2="62" stroke="#92400e" stroke-width="1.5" marker-start="url(#arr-amber)" marker-end="url(#arr-amber)" />
  <rect x="372" y="52" width="96" height="16" fill="#ffffff" />
  <text x="420" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400e">Df = 11.0 m</text>

  <line x1="60" y1="436" x2="780" y2="436" stroke="#0f172a" stroke-width="1.5" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="348" y="426" width="144" height="18" fill="#ffffff" />
  <text x="420" y="439" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Outer Diameter Do = 25.0 m</text>
"""
    return svg_wrap(840, 456, "Circular Clariflocculator — Concentric Flocculation &amp; Clarification Zones", body)


def build_tapered_flocculation() -> str:
    body = """
  <!-- Tank Outer Shell -->
  <rect x="75" y="128" width="675" height="165" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <rect x="76" y="128" width="673" height="22" fill="#ffffff" />
  <line x1="75" y1="150" x2="750" y2="150" stroke="#0284c7" stroke-width="2.2" />

  <!-- Compartment Baffles (Underflow / Overflow) -->
  <line x1="300" y1="128" x2="300" y2="258" stroke="#334155" stroke-width="3.5" />
  <line x1="525" y1="162" x2="525" y2="293" stroke="#334155" stroke-width="3.5" />

  <!-- Three Paddles (Fast -> Medium -> Gentle) -->
  <g stroke="#0f172a" stroke-width="2">
    <!-- Stage 1 -->
    <rect x="164" y="88" width="46" height="24" rx="3" fill="#be123c" />
    <text x="187" y="104" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Fast</text>
    <line x1="187" y1="112" x2="187" y2="262" />
    <rect x="132" y="182" width="110" height="58" fill="none" stroke="#be123c" stroke-width="2" />
    <!-- Stage 2 -->
    <rect x="389" y="88" width="46" height="24" rx="3" fill="#b45309" />
    <text x="412" y="104" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Med</text>
    <line x1="412" y1="112" x2="412" y2="262" />
    <rect x="357" y="182" width="110" height="58" fill="none" stroke="#b45309" stroke-width="2" />
    <!-- Stage 3 -->
    <rect x="614" y="88" width="46" height="24" rx="3" fill="#0f766e" />
    <text x="637" y="104" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Slow</text>
    <line x1="637" y1="112" x2="637" y2="262" />
    <rect x="582" y="182" width="110" height="58" fill="none" stroke="#0f766e" stroke-width="2" />
  </g>

  <!-- Floc Particle Growth Illustration -->
  <g fill="#78350f">
    <circle cx="115" cy="215" r="2" /><circle cx="122" cy="235" r="2" /><circle cx="112" cy="252" r="2" />
    <circle cx="332" cy="205" r="4.5" /><circle cx="342" cy="242" r="4.5" /><circle cx="485" cy="218" r="5" />
    <circle cx="562" cy="205" r="7.5" /><circle cx="715" cy="232" r="8" /><circle cx="705" cy="195" r="7" />
  </g>

  <!-- Inlet / Outlet Arrows -->
  <line x1="25" y1="196" x2="70" y2="196" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="48" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Flash Mix</text>
  <line x1="750" y1="196" x2="800" y2="196" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="778" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">To Clarifier</text>

  <!-- Stage Cards Below -->
  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <rect x="82" y="308" width="210" height="58" rx="6" fill="#fef2f2" stroke="#fecdd3" stroke-width="1.4" />
    <text x="187" y="328" fill="#be123c">Stage 1: G₁ = 50–70 s⁻¹</text>
    <text x="187" y="346" font-size="10.5" font-weight="500" fill="#334155">Rapid collision of micro-flocs</text>

    <rect x="307" y="308" width="210" height="58" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.4" />
    <text x="412" y="328" fill="#b45309">Stage 2: G₂ = 30–45 s⁻¹</text>
    <text x="412" y="346" font-size="10.5" font-weight="500" fill="#334155">Medium floc agglomeration</text>

    <rect x="532" y="308" width="210" height="58" rx="6" fill="#f0fdfa" stroke="#99f6e4" stroke-width="1.4" />
    <text x="637" y="328" fill="#0f766e">Stage 3: G₃ = 15–25 s⁻¹</text>
    <text x="637" y="346" font-size="10.5" font-weight="500" fill="#334155">Large settleable floc (no shear)</text>
  </g>
"""
    return svg_wrap(840, 384, "Three-Stage Tapered Flocculation Basin (Stepped Velocity Gradient G₁ &gt; G₂ &gt; G₃)", body)


def build_slow_vs_rapid_sand_filter() -> str:
    body = """
  <!-- LEFT: SLOW SAND FILTER (SSF) -->
  <text x="210" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0369a1">(a) Slow Sand Filter (100–200 L/m²/hr)</text>
  <rect x="55" y="84" width="310" height="292" fill="#ffffff" stroke="#0f172a" stroke-width="2.2" />
  <!-- Supernatant Water (1.0 m) -->
  <rect x="56" y="106" width="308" height="72" fill="#e0f2fe" />
  <line x1="56" y1="106" x2="364" y2="106" stroke="#0284c7" stroke-width="2" />
  <text x="210" y="144" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Supernatant Water (1.0–1.2 m)</text>
  <!-- Schmutzdecke -->
  <rect x="56" y="178" width="308" height="10" fill="#65a30d" />
  <text x="210" y="173" text-anchor="middle" font-size="10.5" font-weight="700" fill="#365314">Schmutzdecke (Biological Film 1–2 cm)</text>
  <!-- Fine Sand Bed -->
  <rect x="56" y="188" width="308" height="102" fill="#fde68a" />
  <text x="210" y="236" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">Fine Filter Sand (0.9–1.1 m)</text>
  <text x="210" y="254" text-anchor="middle" font-size="10.5" fill="#92400e">d₁₀ = 0.2–0.3 mm, Cu = 2.0–3.0</text>
  <!-- Graded Gravel -->
  <rect x="56" y="290" width="308" height="44" fill="#cbd5e1" />
  <text x="210" y="316" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Graded Gravel Support (0.3–0.45 m)</text>
  <!-- Open-Jointed Underdrains -->
  <rect x="56" y="334" width="308" height="41" fill="#e2e8f0" />
  <circle cx="115" cy="355" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <circle cx="210" cy="355" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <circle cx="305" cy="355" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <text x="210" y="395" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Open-Jointed Tile Underdrains → Filtrate</text>
  <!-- Raw Inlet & Filtered Outlet -->
  <line x1="15" y1="126" x2="50" y2="126" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="14" y="116" font-size="10" font-weight="700" fill="#0369a1">Plain Settled</text>

  <!-- Divider -->
  <line x1="415" y1="54" x2="415" y2="412" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: RAPID SAND FILTER (RSF) -->
  <text x="630" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#6b21a8">(b) Rapid Sand Gravity Filter (4800–6000 L/m²/hr)</text>
  <rect x="465" y="84" width="315" height="292" fill="#ffffff" stroke="#0f172a" stroke-width="2.2" />
  <!-- Supernatant Water -->
  <rect x="466" y="106" width="313" height="90" fill="#e0f2fe" />
  <line x1="466" y1="106" x2="779" y2="106" stroke="#0284c7" stroke-width="2" />
  <!-- Wash-water Troughs -->
  <path d="M 520 120 L 520 144 L 552 144 L 552 120" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 692 120 L 692 144 L 724 144 L 724 120" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" />
  <text x="622" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="#6b21a8">Wash-Water Troughs</text>
  <text x="622" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Water Head (1.0–1.5 m)</text>
  <!-- Coarse Uniform Sand -->
  <rect x="466" y="196" width="313" height="84" fill="#fde68a" />
  <text x="622" y="234" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">Coarse Uniform Sand (0.60–0.75 m)</text>
  <text x="622" y="252" text-anchor="middle" font-size="10.5" fill="#92400e">d₁₀ = 0.45–0.55 mm, Cu = 1.3–1.7</text>
  <!-- Graded Gravel -->
  <rect x="466" y="280" width="313" height="50" fill="#cbd5e1" />
  <text x="622" y="309" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Graded Gravel (0.45 m, 2–50 mm)</text>
  <!-- Perforated Laterals & Manifold -->
  <rect x="466" y="330" width="313" height="45" fill="#e2e8f0" />
  <rect x="598" y="336" width="48" height="32" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6" />
  <line x1="485" y1="352" x2="598" y2="352" stroke="#0f172a" stroke-width="3.2" />
  <line x1="646" y1="352" x2="760" y2="352" stroke="#0f172a" stroke-width="3.2" />
  <text x="622" y="395" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Manifold + Perforated Laterals (Backwash ↑ / Filtrate ↓)</text>
  <!-- Coagulated Inlet & Backwash Up Arrow -->
  <line x1="430" y1="126" x2="462" y2="126" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <line x1="500" y1="348" x2="500" y2="212" stroke="#7e22ce" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#arr)" />
  <text x="506" y="272" font-size="9.5" font-weight="700" fill="#6b21a8">Backwash ↑</text>
"""
    return svg_wrap(840, 415, "Slow Sand Filter vs Rapid Sand Gravity Filter — Labelled Cross-Sections", body)


def build_multimedia_filter() -> str:
    body = """
  <!-- LEFT: Single-Media RSF (Surface Cake Blinding) -->
  <text x="200" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#be123c">(a) Single-Media Sand Filter (Surface Straining)</text>
  <rect x="75" y="84" width="250" height="270" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
  <rect x="76" y="85" width="248" height="46" fill="#e0f2fe" />
  <!-- Fine sand on top after backwash -->
  <rect x="76" y="131" width="248" height="175" fill="#fde68a" />
  <!-- Thick floc cake at top -->
  <rect x="76" y="131" width="248" height="14" fill="#92400e" />
  <text x="200" y="114" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Rapid Head-Loss Crust at Top</text>
  <text x="200" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">Fine Grains at Top (Backwash Stratification)</text>
  <text x="200" y="236" text-anchor="middle" font-size="10.5" fill="#92400e">Lower bed under-utilized → shorter runs</text>
  <rect x="76" y="306" width="248" height="47" fill="#cbd5e1" />
  <text x="200" y="334" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Gravel Support + Underdrains</text>

  <line x1="415" y1="54" x2="415" y2="390" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: Multi-Media Filter (Coarse-to-Fine In-Depth) -->
  <text x="625" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f766e">(b) Multi-Media Filter (Coarse-to-Fine Depth Storage)</text>
  <rect x="465" y="84" width="250" height="270" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
  <rect x="466" y="85" width="248" height="46" fill="#e0f2fe" />
  <!-- Layer 1: Coarse Anthracite -->
  <rect x="466" y="131" width="248" height="72" fill="#475569" fill-opacity="0.22" />
  <text x="590" y="164" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e293b">1. Coarse Anthracite (0.45 m)</text>
  <text x="590" y="182" text-anchor="middle" font-size="10.5" fill="#334155">d ≈ 1.0–1.5 mm, Gs = 1.5 (Traps large flocs)</text>
  <!-- Layer 2: Silica Sand -->
  <rect x="466" y="203" width="248" height="60" fill="#fde68a" />
  <text x="590" y="231" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">2. Medium Silica Sand (0.25 m)</text>
  <text x="590" y="248" text-anchor="middle" font-size="10.5" fill="#92400e">d ≈ 0.50 mm, Gs = 2.65 (Mid-size solids)</text>
  <!-- Layer 3: Garnet -->
  <rect x="466" y="263" width="248" height="43" fill="#fecdd3" />
  <text x="590" y="283" text-anchor="middle" font-size="11" font-weight="700" fill="#9f1239">3. Fine Garnet / Ilmenite (0.10 m)</text>
  <text x="590" y="299" text-anchor="middle" font-size="10" fill="#881337">d ≈ 0.25 mm, Gs = 4.0 (Final polishing)</text>
  <!-- Gravel -->
  <rect x="466" y="306" width="248" height="47" fill="#cbd5e1" />
  <text x="590" y="334" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Gravel + Air-Scour Underdrains</text>

  <!-- Right Side Benefits Annotation -->
  <line x1="726" y1="138" x2="726" y2="300" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="736" y="205" font-size="11" font-weight="700" fill="#0f766e">Coarse</text>
  <text x="736" y="221" font-size="11" font-weight="700" fill="#0f766e">to Fine</text>
  <text x="736" y="237" font-size="11" font-weight="700" fill="#0f766e">In-Depth</text>
  <text x="736" y="253" font-size="11" font-weight="700" fill="#0f766e">Storage</text>

  <text x="420" y="384" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Result: 2–3× Higher Filtration Rate (150–250 L/m²/min) &amp; 2–3× Longer Runs Without Surface Blinding</text>
"""
    return svg_wrap(840, 402, "Multi-Media Filtration Bed Stratification vs Single-Media Filter", body)


def build_jar_test_coagulation() -> str:
    body = """
  <!-- LEFT: 6-Paddle Gang Stirrer Jar Test -->
  <text x="235" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Laboratory 6-Jar Gang Stirrer Apparatus</text>
  <rect x="48" y="88" width="376" height="22" rx="4" fill="#334155" />
  <text x="236" y="103" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Variable-Speed Motor (100 rpm 1 min → 25 rpm 20 min)</text>

  <!-- 6 Beakers -->
  <g>
    <rect x="52" y="148" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="114" y="148" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="176" y="148" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="238" y="148" width="52" height="106" rx="3" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2" />
    <rect x="300" y="148" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="362" y="148" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
  </g>
  <!-- Paddles & Dose Labels -->
  <g stroke="#475569" stroke-width="1.6">
    <line x1="78" y1="110" x2="78" y2="232" /><line x1="66" y1="226" x2="90" y2="226" />
    <line x1="140" y1="110" x2="140" y2="232" /><line x1="128" y1="226" x2="152" y2="226" />
    <line x1="202" y1="110" x2="202" y2="232" /><line x1="190" y1="226" x2="214" y2="226" />
    <line x1="264" y1="110" x2="264" y2="232" /><line x1="252" y1="226" x2="276" y2="226" />
    <line x1="326" y1="110" x2="326" y2="232" /><line x1="314" y1="226" x2="338" y2="226" />
    <line x1="388" y1="110" x2="388" y2="232" /><line x1="376" y1="226" x2="400" y2="226" />
  </g>
  <g font-size="10.5" font-weight="700" text-anchor="middle" fill="#0f172a">
    <text x="78" y="274">10</text>
    <text x="140" y="274">20</text>
    <text x="202" y="274">30</text>
    <text x="264" y="274" fill="#0f766e">40 ★</text>
    <text x="326" y="274">50</text>
    <text x="388" y="274">60</text>
    <text x="235" y="294" fill="#475569">Incremental Alum Dose (mg/L) + 30 min Settling</text>
  </g>

  <line x1="445" y1="54" x2="445" y2="338" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: Residual Turbidity Curve -->
  <text x="640" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(b) Determination of Optimum Coagulant Dose</text>
  <line x1="495" y1="90" x2="495" y2="288" stroke="#0f172a" stroke-width="2" />
  <line x1="488" y1="288" x2="792" y2="288" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />
  <text x="470" y="190" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a" transform="rotate(-90 470 190)">Residual Turbidity (NTU)</text>
  <text x="645" y="314" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Alum Dose (mg/L)</text>

  <!-- U-shaped Turbidity Curve -->
  <path d="M 515 118 Q 575 135 612 208 Q 642 264 665 256 Q 715 245 772 205" fill="none" stroke="#0284c7" stroke-width="2.8" />
  <line x1="654" y1="258" x2="654" y2="288" stroke="#0f766e" stroke-width="2" stroke-dasharray="5 3" />
  <circle cx="654" cy="258" r="5" fill="#0f766e" />
  <text x="654" y="330" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Optimum Dose (40 mg/L)</text>
  <text x="725" y="188" text-anchor="middle" font-size="10.5" font-weight="600" fill="#be123c">Restabilization</text>
  <text x="725" y="201" text-anchor="middle" font-size="10.5" font-weight="600" fill="#be123c">(Overdose)</text>
"""
    return svg_wrap(840, 352, "Jar Test Apparatus &amp; Optimum Coagulant Dose Curve", body)


# ---------------------------------------------------------------------------
# UNIT 3 DIAGRAMS
# ---------------------------------------------------------------------------

def build_breakpoint_chlorination_curve() -> str:
    body = """
  <!-- Shaded 4 Zones -->
  <rect x="95" y="64" width="110" height="296" fill="#fef2f2" fill-opacity="0.65" />
  <rect x="205" y="64" width="175" height="296" fill="#fffbeb" fill-opacity="0.65" />
  <rect x="380" y="64" width="150" height="296" fill="#f3e8ff" fill-opacity="0.55" />
  <rect x="530" y="64" width="235" height="296" fill="#f0fdfa" fill-opacity="0.65" />

  <!-- Axes -->
  <line x1="95" y1="64" x2="95" y2="368" stroke="#0f172a" stroke-width="2" />
  <line x1="88" y1="360" x2="778" y2="360" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />
  <text x="36" y="212" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" transform="rotate(-90 36 212)">Residual Chlorine (mg/L)</text>
  <text x="435" y="408" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Applied Chlorine Dose (mg/L)</text>

  <!-- 45-deg Zero-Demand Reference Line -->
  <line x1="95" y1="360" x2="395" y2="68" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6 4" />
  <text x="305" y="142" font-size="10.5" font-weight="600" fill="#64748b" transform="rotate(-44 305 142)">Zero Demand (45°)</text>

  <!-- Zone Dividers -->
  <g stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 4">
    <line x1="205" y1="64" x2="205" y2="360" />
    <line x1="380" y1="64" x2="380" y2="360" />
    <line x1="530" y1="64" x2="530" y2="360" />
  </g>

  <!-- Main Breakpoint Curve -->
  <path d="M 95 360 L 205 360 C 260 328 320 198 380 184 C 440 196 485 288 530 296 L 755 82" fill="none" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round" />

  <!-- Key Points -->
  <circle cx="380" cy="184" r="5" fill="#b45309" />
  <circle cx="530" cy="296" r="6" fill="#7e22ce" />
  <text x="538" y="314" font-size="12" font-weight="700" fill="#6b21a8">BREAKPOINT</text>
  <text x="538" y="330" font-size="10.5" font-weight="600" fill="#6b21a8">(Cl₂ : NH₃-N ≈ 7.6–10 : 1)</text>

  <!-- Zone Top Titles & Details -->
  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <text x="150" y="84" fill="#be123c">Zone I</text>
    <text x="150" y="100" font-size="10.5" font-weight="600" fill="#881337">Initial Demand</text>
    <text x="150" y="346" font-size="10" fill="#9f1239">Fe²⁺, Mn²⁺, H₂S</text>

    <text x="292" y="84" fill="#b45309">Zone II</text>
    <text x="292" y="100" font-size="10.5" font-weight="600" fill="#78350f">Chloramines Rise</text>
    <text x="342" y="174" font-size="10.5" fill="#92400e">Hump (~5:1)</text>

    <text x="455" y="84" fill="#6b21a8">Zone III</text>
    <text x="455" y="100" font-size="10.5" font-weight="600" fill="#581c87">Chloramine Oxidation</text>
    <text x="455" y="238" font-size="10" fill="#6b21a8">→ N₂↑ + NCl₃</text>

    <text x="648" y="84" fill="#0f766e">Zone IV (45° Slope)</text>
    <text x="648" y="100" font-size="10.5" font-weight="600" fill="#115e59">Free Available Chlorine</text>
    <text x="650" y="176" font-size="11" fill="#0f766e" transform="rotate(-43 650 176)">HOCl + OCl⁻ (Free Residual)</text>
  </g>
  <rect x="485" y="366" width="90" height="20" rx="4" fill="#7e22ce" />
  <text x="530" y="380" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Breakpoint Dose</text>
"""
    return svg_wrap(820, 424, "Breakpoint Chlorination Curve — Four Zones &amp; Reaction Chemistry", body)


def build_chlorine_ph_speciation() -> str:
    body = """
  <!-- Optimal pH Band 6.5 to 7.5 -->
  <rect x="355" y="76" width="84" height="274" fill="#ccfbf1" fill-opacity="0.65" />
  <text x="397" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Optimum</text>
  <text x="397" y="110" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">pH 6.5–7.5</text>

  <!-- Axes -->
  <line x1="115" y1="76" x2="115" y2="358" stroke="#0f172a" stroke-width="2" />
  <line x1="108" y1="350" x2="735" y2="350" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />

  <!-- Y ticks (0% to 100%, height 260 -> y=90 to y=350) -->
  <g font-size="11" fill="#475569" text-anchor="end">
    <text x="104" y="94">100%</text>
    <text x="104" y="224">50%</text>
    <text x="104" y="354">0%</text>
  </g>
  <line x1="115" y1="90" x2="715" y2="90" stroke="#e2e8f0" stroke-width="1" />
  <line x1="115" y1="220" x2="715" y2="220" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5 4" />

  <!-- X ticks: pH 4 to 11 (width 600 -> 85.7 px per unit; pKa=7.54 -> x=418.4) -->
  <g font-size="11.5" font-weight="600" fill="#334155" text-anchor="middle">
    <text x="115" y="370">4</text>
    <text x="200" y="370">5</text>
    <text x="286" y="370">6</text>
    <text x="372" y="370">7</text>
    <text x="458" y="370">8</text>
    <text x="543" y="370">9</text>
    <text x="629" y="370">10</text>
    <text x="715" y="370">11</text>
  </g>
  <text x="415" y="395" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Water pH</text>
  <text x="42" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" transform="rotate(-90 42 220)">Fraction of Free Chlorine (%)</text>

  <!-- HOCl Curve (Stronger, 80-100x) -->
  <path d="M 115 90 L 200 92 C 286 96 340 120 418 220 C 495 318 545 344 629 349 L 715 350" fill="none" stroke="#0f766e" stroke-width="3.2" />
  <text x="215" y="128" font-size="12.5" font-weight="700" fill="#0f766e">HOCl (Potent: 80–100×)</text>

  <!-- OCl- Curve (Weak) -->
  <path d="M 115 350 L 200 348 C 286 344 340 320 418 220 C 495 122 545 96 629 91 L 715 90" fill="none" stroke="#be123c" stroke-width="3.2" />
  <text x="615" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="#be123c">OCl⁻ (Weak)</text>

  <!-- Crossover point pKa = 7.54 -->
  <circle cx="418" cy="220" r="5" fill="#0f172a" />
  <line x1="418" y1="220" x2="418" y2="350" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3" />
  <text x="430" y="213" font-size="11.5" font-weight="700" fill="#0f172a">pKa = 7.54 (50% / 50%)</text>
"""
    return svg_wrap(800, 412, "pH vs Available Chlorine Speciation (HOCl ⇌ H⁺ + OCl⁻ at 20 °C)", body)


def build_gravity_feed_chlorinator() -> str:
    body = """
  <!-- Solution Tank -->
  <rect x="65" y="102" width="190" height="156" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="66" y="102" width="188" height="24" fill="#ffffff" />
  <line x1="65" y1="126" x2="255" y2="126" stroke="#0284c7" stroke-width="2" />
  <!-- Mechanical Stirrer -->
  <rect x="140" y="70" width="40" height="22" rx="3" fill="#334155" />
  <line x1="160" y1="92" x2="160" y2="232" stroke="#0f172a" stroke-width="2.5" />
  <line x1="125" y1="224" x2="195" y2="224" stroke="#0f172a" stroke-width="3" />
  <text x="160" y="158" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">NaOCl / Bleaching</text>
  <text x="160" y="174" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Solution Tank</text>

  <!-- Pipe to Constant-Head Float Chamber -->
  <path d="M 255 232 L 350 232 L 350 182" fill="none" stroke="#0f172a" stroke-width="3" />
  <line x1="275" y1="232" x2="325" y2="232" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />

  <!-- Constant-Head Float Chamber -->
  <rect x="350" y="128" width="160" height="130" fill="#ccfbf1" stroke="#0f172a" stroke-width="2" />
  <rect x="351" y="128" width="158" height="32" fill="#ffffff" />
  <line x1="350" y1="160" x2="510" y2="160" stroke="#0f766e" stroke-width="2.2" />
  <!-- Float Ball & Lever -->
  <circle cx="425" cy="160" r="14" fill="#fde68a" stroke="#b45309" stroke-width="1.8" />
  <line x1="355" y1="182" x2="412" y2="164" stroke="#334155" stroke-width="2" />
  <text x="430" y="206" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Constant-Head</text>
  <text x="430" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Float Chamber</text>

  <!-- Constant Head h Dimension -->
  <line x1="532" y1="160" x2="532" y2="232" stroke="#be123c" stroke-width="1.6" marker-start="url(#arr-red)" marker-end="url(#arr-red)" />
  <text x="542" y="200" font-size="11.5" font-weight="700" fill="#be123c">Constant Head h</text>

  <!-- Orifice / Calibrated Needle Valve + Rotameter -->
  <path d="M 510 232 L 642 232 L 642 296" fill="none" stroke="#0f766e" stroke-width="3" marker-end="url(#arr-teal)" />
  <polygon points="565,222 585,232 565,242" fill="#be123c" />
  <polygon points="605,222 585,232 605,242" fill="#be123c" />
  <text x="585" y="214" text-anchor="middle" font-size="11" font-weight="700" fill="#9f1239">Needle Valve</text>
  <text x="585" y="264" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Qc = Cd · a · √(2gh)</text>

  <!-- Clear Water Sump Below -->
  <rect x="550" y="302" width="220" height="72" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <line x1="550" y1="320" x2="770" y2="320" stroke="#0284c7" stroke-width="2" />
  <text x="660" y="348" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Clear Water Sump Inlet</text>
  <text x="660" y="364" text-anchor="middle" font-size="10.5" fill="#334155">(30 min contact time)</text>
"""
    return svg_wrap(820, 396, "Gravity Feed (Constant-Head Solution) Chlorinator Schematic", body)


# ---------------------------------------------------------------------------
# UNIT 4 DIAGRAMS
# ---------------------------------------------------------------------------

def build_wastewater_bar_screen() -> str:
    body = """
  <!-- TOP: PLAN VIEW WITH BYPASS CHANNEL -->
  <text x="420" y="64" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Plan View — Main Bar Screen Chamber &amp; Gated Overflow Bypass</text>
  <!-- Main Channel -->
  <path d="M 65 135 L 155 135 L 220 100 L 585 100 L 650 135 L 760 135 L 760 175 L 650 175 L 585 210 L 220 210 L 155 175 L 65 175 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <!-- Parallel Overflow Bypass Channel -->
  <path d="M 190 100 L 235 66 L 570 66 L 615 100" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8" />
  <line x1="235" y1="100" x2="570" y2="100" stroke="#0f172a" stroke-width="2.2" />
  <!-- Sluice Stop-Log Gates -->
  <line x1="270" y1="68" x2="270" y2="98" stroke="#be123c" stroke-width="3.5" />
  <line x1="535" y1="68" x2="535" y2="98" stroke="#be123c" stroke-width="3.5" />
  <text x="402" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#9f1239">Overflow Bypass Channel (Sluice Gates Closed Normally)</text>

  <!-- Screen Bars in Plan -->
  <g stroke="#1e293b" stroke-width="2">
    <line x1="392" y1="104" x2="392" y2="206" />
    <line x1="402" y1="104" x2="402" y2="206" />
    <line x1="412" y1="104" x2="412" y2="206" />
  </g>
  <line x1="80" y1="155" x2="155" y2="155" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <line x1="655" y1="155" x2="735" y2="155" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="320" y="159" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">va = 0.3–0.6 m/s</text>
  <text x="492" y="159" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Bar Spacing 20–50 mm</text>
  <text x="188" y="226" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">1:4 Flare</text>

  <!-- BOTTOM: LONGITUDINAL SECTION -->
  <text x="420" y="254" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(b) Longitudinal Section (Inclined Rack at θ = 30°–45° &amp; Drainage Platform)</text>
  <rect x="95" y="274" width="635" height="122" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
  <!-- Upstream & Downstream Water Levels (Head Loss hL) -->
  <rect x="96" y="314" width="286" height="81" fill="#e0f2fe" />
  <rect x="382" y="328" width="347" height="67" fill="#ccfbf1" />
  <line x1="96" y1="314" x2="382" y2="314" stroke="#0284c7" stroke-width="2" />
  <line x1="382" y1="328" x2="729" y2="328" stroke="#0f766e" stroke-width="2" />
  <!-- Head loss hL arrow -->
  <line x1="455" y1="314" x2="455" y2="328" stroke="#be123c" stroke-width="1.6" />
  <text x="464" y="324" font-size="10.5" font-weight="700" fill="#be123c">hL ≤ 0.15 m (clean)</text>

  <!-- Inclined Steel Bar Screen + Perforated Platform -->
  <line x1="340" y1="395" x2="435" y2="288" stroke="#0f172a" stroke-width="4.5" />
  <rect x="435" y="288" width="110" height="10" fill="#94a3b8" stroke="#0f172a" stroke-width="1.5" />
  <text x="495" y="282" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Perforated Drainage Apron</text>
  <!-- Angle theta -->
  <path d="M 380 395 A 40 40 0 0 0 367 365" fill="none" stroke="#b45309" stroke-width="1.6" />
  <text x="392" y="382" font-size="11" font-weight="700" fill="#b45309">θ = 30°–45°</text>
  <line x1="125" y1="355" x2="295" y2="355" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="560" y1="362" x2="705" y2="362" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
"""
    return svg_wrap(840, 418, "Wastewater Hand-Cleaned Bar Screen — Plan &amp; Longitudinal Section", body)


def build_grit_chamber_parshall_flume() -> str:
    body = """
  <!-- LEFT/MAIN: Longitudinal Section with Parshall Flume -->
  <text x="315" y="64" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Horizontal-Flow Grit Channel &amp; Parshall Flume Control</text>

  <!-- Channel Concrete Base & Grit Hopper -->
  <path d="M 45 128 L 45 256 L 345 256 L 345 232 L 480 232 L 505 268 L 575 268 L 575 288 L 45 288 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" />
  <!-- Grit Storage Zone -->
  <rect x="75" y="232" width="270" height="24" fill="#fde68a" stroke="#92400e" stroke-width="1.4" />
  <text x="210" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Grit Storage Zone (0.3 m)</text>

  <!-- Water Body -->
  <path d="M 45 138 L 355 138 Q 415 142 465 178 L 575 198 L 575 268 L 505 268 L 480 232 L 345 232 L 345 232 L 45 232 Z" fill="#e0f2fe" fill-opacity="0.72" />
  <path d="M 45 138 L 355 138 Q 415 142 465 178 L 575 198" fill="none" stroke="#0284c7" stroke-width="2.2" />

  <!-- Velocity & Settling Arrows -->
  <line x1="65" y1="162" x2="310" y2="162" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="190" y="154" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Constant vh = 0.25–0.30 m/s</text>
  <line x1="85" y1="142" x2="320" y2="230" stroke="#be123c" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#arr-red)" />
  <text x="175" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Grit Trajectory (d ≥ 0.15 mm)</text>

  <!-- Parshall Flume Labels & Step Z -->
  <line x1="345" y1="120" x2="345" y2="232" stroke="#334155" stroke-width="1.4" stroke-dasharray="4 3" />
  <line x1="480" y1="120" x2="480" y2="232" stroke="#334155" stroke-width="1.4" stroke-dasharray="4 3" />
  <text x="415" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#6b21a8">Parshall Flume (Throat W)</text>
  <line x1="365" y1="138" x2="365" y2="232" stroke="#6b21a8" stroke-width="1.5" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="373" y="185" font-size="10.5" font-weight="700" fill="#6b21a8">Ha</text>
  <text x="345" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Step Z (D = 1.1Ha − Z)</text>

  <!-- Plan Strip Below (a) -->
  <text x="315" y="314" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">Plan View of Grit Channel + Parshall Flume</text>
  <path d="M 45 332 L 345 332 L 395 348 L 445 348 L 495 332 L 575 332 L 575 394 L 495 394 L 445 378 L 395 378 L 345 394 L 45 394 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8" />
  <line x1="420" y1="348" x2="420" y2="378" stroke="#be123c" stroke-width="2" marker-start="url(#arr-red)" marker-end="url(#arr-red)" />
  <text x="420" y="408" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Throat Width W</text>
  <text x="195" y="368" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Rectangular Channel (Width B, Length L)</text>

  <!-- RIGHT PANEL: Sutro Weir Inset -->
  <line x1="598" y1="54" x2="598" y2="412" stroke="#e2e8f0" stroke-width="1.3" />
  <text x="718" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f766e">(b) Sutro Weir</text>
  <rect x="625" y="96" width="186" height="190" fill="#94a3b8" stroke="#0f172a" stroke-width="1.8" />
  <!-- Hyperbolic Opening -->
  <path d="M 645 270 L 791 270 L 791 232 C 745 230 732 162 728 118 L 708 118 C 704 162 691 230 645 232 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8" />
  <line x1="645" y1="232" x2="791" y2="232" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4 3" />
  <text x="718" y="256" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Base b × a</text>
  <text x="718" y="312" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">x = b(1 − (2/π)tan⁻¹√(y/a))</text>
  <text x="718" y="330" text-anchor="middle" font-size="10.5" fill="#334155">Q ∝ h → Constant vh</text>
"""
    return svg_wrap(840, 424, "Grit Chamber Velocity Control — Parshall Flume &amp; Proportional Sutro Weir", body)


def build_vortex_aerated_grit_chambers() -> str:
    body = """
  <!-- LEFT: VORTEX GRIT CHAMBER WITH SCUM REMOVAL -->
  <text x="205" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Vortex-Type Grit Chamber with Scum Skimmer</text>
  <path d="M 65 110 L 65 268 L 165 320 L 165 352 L 245 352 L 245 320 L 345 268 L 345 110" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="66" y="110" width="278" height="22" fill="#ffffff" />
  <line x1="65" y1="132" x2="345" y2="132" stroke="#0284c7" stroke-width="2" />
  <!-- Rotating Vortex Paddle -->
  <rect x="184" y="80" width="42" height="22" rx="3" fill="#334155" />
  <text x="205" y="95" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ffffff">Drive</text>
  <line x1="205" y1="102" x2="205" y2="276" stroke="#0f172a" stroke-width="3" />
  <line x1="150" y1="226" x2="260" y2="226" stroke="#0f172a" stroke-width="2.5" />
  <!-- Tangential Flow Arrows -->
  <path d="M 110 175 C 110 210 295 210 295 175 C 295 152 135 152 135 178" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />
  <!-- Scum Baffle & Skimmer -->
  <rect x="302" y="124" width="38" height="20" fill="#fef3c7" stroke="#b45309" stroke-width="1.4" />
  <text x="275" y="124" text-anchor="end" font-size="10.5" font-weight="700" fill="#b45309">Scum Trough</text>
  <!-- Grit Hopper -->
  <rect x="165" y="320" width="80" height="32" fill="#fde68a" stroke="#92400e" stroke-width="1.5" />
  <text x="205" y="340" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Grit Hopper</text>
  <text x="205" y="378" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">td = 20–30 s | Central Grit + Floating Scum</text>

  <line x1="415" y1="54" x2="415" y2="392" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: AERATED GRIT CHAMBER CROSS-SECTION -->
  <text x="625" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Aerated Grit Chamber (Cross-Section Spiral Roll)</text>
  <path d="M 480 110 L 480 315 L 555 340 L 605 340 L 620 315 L 755 315 L 755 110" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="481" y="110" width="273" height="24" fill="#ffffff" />
  <line x1="480" y1="134" x2="755" y2="134" stroke="#0284c7" stroke-width="2" />
  <!-- Air Diffuser Header on Left Wall -->
  <path d="M 465 88 L 502 88 L 502 252 L 522 252" fill="none" stroke="#7e22ce" stroke-width="3" />
  <circle cx="522" cy="252" r="7" fill="#7e22ce" />
  <text x="460" y="92" text-anchor="end" font-size="10.5" font-weight="700" fill="#6b21a8">Air Supply</text>
  <!-- Rising Bubbles -->
  <g fill="#ffffff" stroke="#7e22ce" stroke-width="1.3">
    <circle cx="518" cy="230" r="3" /><circle cx="526" cy="205" r="3.5" /><circle cx="519" cy="180" r="3" /><circle cx="525" cy="155" r="4" />
  </g>
  <!-- Helical Spiral Roll Arrow -->
  <path d="M 548 158 C 650 152 720 180 715 230 C 710 282 620 296 565 268" fill="none" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="635" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Spiral Roll (0.30 m/s)</text>
  <text x="635" y="234" text-anchor="middle" font-size="10.5" fill="#334155">Strips grease off grit</text>
  <!-- Grit Hopper -->
  <polygon points="480,315 555,340 605,340 620,315" fill="#fde68a" stroke="#92400e" stroke-width="1.4" />
  <text x="625" y="378" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">td = 3 min | Air Controls Roll Independent of Flow</text>
"""
    return svg_wrap(840, 400, "Mechanized Grit Chambers — Vortex-Type &amp; Aerated Spiral-Roll Units", body)


def build_primary_circular_pst() -> str:
    body = """
  <!-- Tank Profile -->
  <path d="M 96 112 L 96 288 L 401 338 L 418 372 L 454 372 L 471 338 L 776 288 L 776 112" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.2" />
  <rect x="97" y="112" width="678" height="24" fill="#ffffff" />
  <line x1="96" y1="136" x2="776" y2="136" stroke="#0284c7" stroke-width="2.2" />

  <!-- Cantilevered Double-Sided Peripheral V-Notch Launder -->
  <rect x="96" y="136" width="38" height="26" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.6" />
  <rect x="738" y="136" width="38" height="26" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.6" />
  <!-- Submerged Scum Baffle -->
  <line x1="146" y1="126" x2="146" y2="174" stroke="#be123c" stroke-width="2.5" />
  <line x1="726" y1="126" x2="726" y2="174" stroke="#be123c" stroke-width="2.5" />
  <text x="154" y="168" font-size="10.5" font-weight="700" fill="#be123c">Scum Baffle</text>
  <text x="718" y="168" text-anchor="end" font-size="10.5" font-weight="700" fill="#be123c">Skimmer Arm → Scum Box</text>
  <text x="94" y="102" font-size="10.5" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="778" y="102" text-anchor="end" font-size="10.5" font-weight="700" fill="#0f766e">Peripheral Launder (WLR ≤ 125 m³/m/d)</text>

  <!-- Central Feedwell & Influent Pipe -->
  <rect x="371" y="124" width="130" height="94" fill="none" stroke="#0f172a" stroke-width="2.2" />
  <text x="436" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Central Energy-Dissipating Feedwell</text>
  <rect x="424" y="142" width="24" height="190" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <path d="M 240 406 L 436 406 L 436 356" fill="none" stroke="#0284c7" stroke-width="3.6" />
  <line x1="270" y1="406" x2="350" y2="406" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="230" y="410" text-anchor="end" font-size="11" font-weight="700" fill="#0369a1">Raw Screened Sewage Q</text>

  <!-- Radial Flow Paths -->
  <path d="M 414 164 Q 371 225 291 215 L 139 148" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />
  <path d="M 458 164 Q 501 225 581 215 L 733 148" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />

  <!-- Rotating Scraper & Central Hopper -->
  <polygon points="401,338 418,372 454,372 471,338" fill="#fde68a" stroke="#92400e" stroke-width="1.5" />
  <line x1="136" y1="286" x2="406" y2="334" stroke="#78350f" stroke-width="2.2" />
  <line x1="736" y1="286" x2="466" y2="334" stroke="#78350f" stroke-width="2.2" />
  <text x="255" y="280" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Radial Scraper Truss (0.03 rpm)</text>
  <text x="625" y="280" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">1:12 Floor Slope</text>

  <!-- Sludge Withdrawal -->
  <path d="M 436 372 L 436 408 L 535 408" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="542" y="412" font-size="11" font-weight="700" fill="#78350f">Primary Sludge (60% SS, 32% BOD rem)</text>

  <!-- Dimensions D & SWD -->
  <line x1="96" y1="78" x2="776" y2="78" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="346" y="68" width="180" height="18" fill="#ffffff" />
  <text x="436" y="81" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Diameter D (SOR = 35–50 m³/m²/d)</text>

  <line x1="74" y1="136" x2="74" y2="288" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="66" y="214" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">SWD</text>
  <text x="66" y="228" text-anchor="end" font-size="10" fill="#475569">2.5–3.5 m</text>
"""
    return svg_wrap(840, 434, "Primary Circular Sewage Sedimentation Tank — Construction &amp; Flow Features", body)


def build_trickling_filter_biofilm() -> str:
    body = """
  <!-- LEFT: TRICKLING FILTER CROSS-SECTION -->
  <text x="235" y="64" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(a) Rotary-Distributor Trickling Filter Section</text>
  <rect x="55" y="142" width="360" height="205" fill="#f8fafc" stroke="#0f172a" stroke-width="2" />
  <!-- Filter Media Bed -->
  <rect x="56" y="158" width="358" height="132" fill="#e2e8f0" />
  <text x="235" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#334155">Stone / Plastic Media Bed</text>
  <text x="235" y="234" text-anchor="middle" font-size="10.5" fill="#475569">(Depth 1.8–3.0 m Low Rate; 0.9–2.5 m High Rate)</text>

  <!-- Central Rotary Distributor -->
  <rect x="223" y="102" width="24" height="190" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8" />
  <rect x="85" y="114" width="300" height="10" fill="#0284c7" stroke="#0f172a" stroke-width="1.4" />
  <!-- Spray Jets -->
  <g stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 3">
    <line x1="115" y1="124" x2="115" y2="156" />
    <line x1="165" y1="124" x2="165" y2="156" />
    <line x1="305" y1="124" x2="305" y2="156" />
    <line x1="355" y1="124" x2="355" y2="156" />
  </g>
  <text x="235" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Rotary Distributor Spray Arms</text>

  <!-- Underdrain Blocks & Air Ventilation -->
  <rect x="56" y="290" width="358" height="32" fill="#cbd5e1" stroke="#475569" stroke-width="1.2" />
  <text x="235" y="310" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Vitrified Underdrains + Air Ventilation</text>
  <rect x="56" y="322" width="358" height="24" fill="#ccfbf1" />
  <line x1="255" y1="334" x2="438" y2="334" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="235" y="366" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Effluent + Sloughed Solids → Secondary Clarifier</text>
  <path d="M 95 376 L 235 376 L 235 292" fill="none" stroke="#0284c7" stroke-width="3" />
  <text x="90" y="380" text-anchor="end" font-size="10.5" font-weight="700" fill="#0369a1">Settled Sewage</text>

  <line x1="452" y1="54" x2="452" y2="392" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: STRATIFIED BIOFILM & SLOUGHING ZOOM -->
  <text x="645" y="64" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">(b) Biofilm Microbiology &amp; Sloughing</text>

  <!-- Stone Media Surface -->
  <rect x="478" y="92" width="76" height="270" rx="6" fill="#cbd5e1" stroke="#334155" stroke-width="2" />
  <text x="516" y="226" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b" transform="rotate(-90 516 226)">Filter Media Stone</text>

  <!-- Inner Anaerobic Layer (Sloughing) -->
  <rect x="554" y="92" width="66" height="270" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
  <text x="587" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" transform="rotate(-90 587 226)">Anaerobic Layer (CH₄, H₂S)</text>

  <!-- Outer Aerobic Zoogleal Slime Layer -->
  <rect x="620" y="92" width="74" height="270" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
  <text x="657" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="#166534" transform="rotate(-90 657 226)">Aerobic Zoogleal Biofilm</text>

  <!-- Trickling Liquid Film + Air -->
  <rect x="694" y="92" width="44" height="270" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
  <line x1="716" y1="108" x2="716" y2="342" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="752" y="138" font-size="10.5" font-weight="700" fill="#0369a1">Sewage</text>
  <text x="752" y="152" font-size="10.5" font-weight="700" fill="#0369a1">Film ↓</text>
  <line x1="762" y1="210" x2="700" y2="210" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />
  <text x="748" y="198" font-size="10.5" font-weight="700" fill="#0f766e">O₂ + BOD</text>

  <!-- Sloughing Callout -->
  <path d="M 587 346 Q 635 385 695 380" fill="none" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="645" y="398" text-anchor="middle" font-size="11" font-weight="700" fill="#be123c">Thick Film (&gt;2 mm) Loses Grip → Sloughs Off</text>
"""
    return svg_wrap(840, 414, "Trickling Filter Cross-Section &amp; Stratified Biofilm Sloughing Mechanism", body)


def build_wastewater_treatment_flowsheets() -> str:
    body = """
  <!-- Flow Sheet A: Conventional ASP -->
  <rect x="24" y="56" width="792" height="104" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="38" y="76" font-size="12" font-weight="700" fill="#0369a1">Flow Sheet A: Conventional Activated Sludge Process (Medium/Large Cities)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="90" width="90" height="36" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="83" y="112" fill="#0f172a">Bar Screens</text>
    <line x1="128" y1="108" x2="146" y2="108" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="151" y="90" width="96" height="36" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="199" y="112" fill="#92400e">Grit Chamber</text>
    <line x1="247" y1="108" x2="265" y2="108" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="270" y="90" width="106" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="323" y="112" fill="#0369a1">Primary Clarifier</text>
    <line x1="376" y1="108" x2="394" y2="108" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="399" y="90" width="112" height="36" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="455" y="112" fill="#166534">Aeration Tank</text>
    <line x1="511" y1="108" x2="529" y2="108" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="534" y="90" width="118" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="593" y="112" fill="#0369a1">Secondary Clarifier</text>
    <line x1="652" y1="108" x2="670" y2="108" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="675" y="90" width="124" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="737" y="112" fill="#0f766e">Chlorination → Out</text>
    <!-- RAS Line -->
    <path d="M 593 126 L 593 146 L 455 146 L 455 130" fill="none" stroke="#b45309" stroke-width="1.6" marker-end="url(#arr-amber)" />
    <text x="524" y="143" font-size="9.5" fill="#92400e">RAS (Qr)</text>
  </g>

  <!-- Flow Sheet B: High-Rate Trickling Filter -->
  <rect x="24" y="172" width="792" height="104" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="38" y="192" font-size="12" font-weight="700" fill="#6b21a8">Flow Sheet B: High-Rate Trickling Filter Plant (Attached Growth with Recirculation)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="206" width="90" height="36" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="83" y="228" fill="#0f172a">Bar Screens</text>
    <line x1="128" y1="224" x2="146" y2="224" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="151" y="206" width="96" height="36" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="199" y="228" fill="#92400e">Grit Chamber</text>
    <line x1="247" y1="224" x2="265" y2="224" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="270" y="206" width="106" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="323" y="228" fill="#0369a1">Primary Clarifier</text>
    <line x1="376" y1="224" x2="394" y2="224" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="399" y="206" width="112" height="36" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="455" y="228" fill="#6b21a8">Trickling Filter</text>
    <line x1="511" y1="224" x2="529" y2="224" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="534" y="206" width="118" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="593" y="228" fill="#0369a1">Humus Clarifier</text>
    <line x1="652" y1="224" x2="670" y2="224" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="675" y="206" width="124" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="737" y="228" fill="#0f766e">Chlorination → Out</text>
    <!-- Recirculation Line -->
    <path d="M 593 242 L 593 262 L 455 262 L 455 246" fill="none" stroke="#7e22ce" stroke-width="1.6" marker-end="url(#arr)" />
    <text x="524" y="259" font-size="9.5" fill="#6b21a8">Recirculation R</text>
  </g>

  <!-- Flow Sheet C: SBR / Extended Aeration -->
  <rect x="24" y="288" width="792" height="96" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="38" y="308" font-size="12" font-weight="700" fill="#0f766e">Flow Sheet C: SBR / Extended Aeration Plant (No Primary Clarifier Needed)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="322" width="130" height="38" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="103" y="345" fill="#0f172a">Fine Screens (6 mm)</text>
    <line x1="168" y1="341" x2="196" y2="341" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="202" y="322" width="128" height="38" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="266" y="345" fill="#92400e">Grit + Grease Trap</text>
    <line x1="330" y1="341" x2="358" y2="341" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="364" y="322" width="224" height="38" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="476" y="345" fill="#166534">SBR Basin (Fill–React–Settle–Decant)</text>
    <line x1="588" y1="341" x2="616" y2="341" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="622" y="322" width="177" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="710" y="345" fill="#0f766e">UV / Cl₂ → Reuse / Discharge</text>
  </g>
"""
    return svg_wrap(840, 400, "Wastewater Treatment Plant Flow Sheets — Preliminary, Primary &amp; Secondary Arrangements", body)


# ---------------------------------------------------------------------------
# UNIT 5 DIAGRAMS
# ---------------------------------------------------------------------------

def build_asp_microbial_growth_curve() -> str:
    body = """
  <!-- Shaded 4 Growth Phases -->
  <rect x="95" y="64" width="110" height="286" fill="#f1f5f9" />
  <rect x="205" y="64" width="180" height="286" fill="#fef2f2" fill-opacity="0.7" />
  <rect x="385" y="64" width="160" height="286" fill="#f0fdfa" fill-opacity="0.75" />
  <rect x="545" y="64" width="210" height="286" fill="#fffbeb" fill-opacity="0.7" />

  <!-- Axes -->
  <line x1="95" y1="64" x2="95" y2="358" stroke="#0f172a" stroke-width="2" />
  <line x1="88" y1="350" x2="770" y2="350" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />
  <text x="42" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" transform="rotate(-90 42 208)">Biomass (X) &amp; Substrate (S)</text>
  <text x="430" y="394" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Aeration Time, t</text>

  <!-- Phase Separators -->
  <g stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 4">
    <line x1="205" y1="64" x2="205" y2="350" />
    <line x1="385" y1="64" x2="385" y2="350" />
    <line x1="545" y1="64" x2="545" y2="350" />
  </g>

  <!-- Biomass Curve X (Black/Teal) -->
  <path d="M 100 322 C 155 322 180 318 205 308 C 265 280 325 180 385 130 C 440 94 495 92 545 104 C 625 124 685 186 745 244" fill="none" stroke="#0f172a" stroke-width="3.4" />
  <text x="465" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Biomass Mass (X)</text>

  <!-- Substrate Curve S (Blue Dashed) -->
  <path d="M 100 105 C 160 106 190 110 205 116 C 275 148 335 245 385 302 C 445 338 510 344 745 346" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="7 4" />
  <text x="150" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Substrate BOD (S)</text>

  <!-- Phase Headers -->
  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <text x="150" y="370" fill="#475569">1. Lag Phase</text>
    <text x="295" y="370" fill="#be123c">2. Log-Growth Phase</text>
    <text x="465" y="370" fill="#0f766e">3. Declining / Stationary</text>
    <text x="650" y="370" fill="#b45309">4. Endogenous Phase</text>
  </g>

  <!-- ASP Operating Target Zone -->
  <rect x="485" y="135" width="215" height="32" rx="6" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <text x="592" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Conventional &amp; Extended ASP Zone</text>
  <text x="295" y="218" text-anchor="middle" font-size="10.5" font-weight="600" fill="#9f1239">High F/M (Dispersed Flocs)</text>
  <text x="650" y="232" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">Dense Settleable Flocs</text>
"""
    return svg_wrap(820, 412, "Characteristic Batch Microbial Growth Curves in Activated Sludge Process (ASP)", body)


def build_asp_modifications_flowsheets() -> str:
    body = """
  <!-- 1. Conventional Plug-Flow ASP -->
  <rect x="24" y="56" width="386" height="168" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="217" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">1. Conventional Plug-Flow ASP</text>
  <rect x="115" y="102" width="136" height="44" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="183" y="128" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Plug-Flow Aeration (L/B&gt;5)</text>
  <rect x="280" y="102" width="76" height="44" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="318" y="128" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Sec. Clarifier</text>
  <line x1="42" y1="124" x2="110" y2="124" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="72" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Q (Influent)</text>
  <line x1="251" y1="124" x2="275" y2="124" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="356" y1="124" x2="396" y2="124" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 318 146 L 318 182 L 96 182 L 96 124" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="206" y="176" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS (Qr) | WAS (Qw ↓)</text>
  <line x1="318" y1="182" x2="318" y2="210" stroke="#78350f" stroke-width="1.6" marker-end="url(#arr-amber)" />

  <!-- 2. Step Aeration ASP -->
  <rect x="430" y="56" width="386" height="168" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="623" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">2. Step Aeration ASP (Equalized O₂ Demand)</text>
  <rect x="505" y="118" width="156" height="42" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="583" y="143" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">4-Step Aeration Basin</text>
  <rect x="690" y="118" width="76" height="42" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="728" y="143" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clarifier</text>
  <!-- Stepped Feed Header -->
  <path d="M 448 96 L 635 96" fill="none" stroke="#0284c7" stroke-width="2" />
  <line x1="525" y1="96" x2="525" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="560" y1="96" x2="560" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="595" y1="96" x2="595" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="635" y1="96" x2="635" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <text x="475" y="90" font-size="10" font-weight="700" fill="#0369a1">Q Split</text>
  <line x1="661" y1="139" x2="685" y2="139" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="766" y1="139" x2="804" y2="139" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 728 160 L 728 192 L 478 192 L 478 139 L 500 139" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="604" y="186" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS Enters Head of Tank</text>

  <!-- 3. Contact Stabilization ASP -->
  <rect x="24" y="238" width="386" height="168" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="217" y="258" text-anchor="middle" font-size="12" font-weight="700" fill="#6b21a8">3. Contact Stabilization ASP (40–50% Smaller Tank)</text>
  <rect x="108" y="280" width="96" height="42" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="156" y="305" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">Contact (30–60m)</text>
  <rect x="244" y="280" width="96" height="42" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="292" y="305" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Sec. Clarifier</text>
  <rect x="165" y="348" width="112" height="38" fill="#fef3c7" stroke="#b45309" stroke-width="1.8" />
  <text x="221" y="371" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">Stabilization (3–6 hr)</text>
  <line x1="42" y1="301" x2="103" y2="301" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="204" y1="301" x2="239" y2="301" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="340" y1="301" x2="394" y2="301" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 292 322 L 292 367 L 281 367" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <path d="M 165 367 L 88 367 L 88 301" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />

  <!-- 4. Complete-Mix (CSTR) -->
  <rect x="430" y="238" width="386" height="168" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
  <text x="623" y="258" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">4. Complete-Mix (CSTR) ASP (High Shock Tolerance)</text>
  <rect x="515" y="280" width="128" height="48" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="579" y="301" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Completely Mixed</text>
  <text x="579" y="317" text-anchor="middle" font-size="10" fill="#15803d">(Uniform S &amp; DO)</text>
  <rect x="682" y="280" width="80" height="48" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="722" y="308" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clarifier</text>
  <line x1="448" y1="304" x2="510" y2="304" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="643" y1="304" x2="677" y2="304" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="762" y1="304" x2="804" y2="304" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 722 328 L 722 368 L 486 368 L 486 304" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="604" y="362" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS Return Loop</text>
"""
    return svg_wrap(840, 424, "Activated Sludge Process (ASP) Mixing Regimes &amp; Flow Modifications", body)


def build_sbr_operating_cycles() -> str:
    body = """
  <!-- 5 Equal Sequential Tank Diagrams -->
  <g font-family="Inter, Arial, Helvetica, sans-serif">
    <!-- Phase 1: FILL -->
    <text x="92" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">1. FILL (25%)</text>
    <rect x="26" y="80" width="132" height="175" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
    <rect x="27" y="138" width="130" height="87" fill="#e0f2fe" />
    <rect x="27" y="225" width="130" height="29" fill="#fde68a" />
    <line x1="48" y1="68" x2="48" y2="128" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arr-blue)" />
    <text x="92" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Level Rising ↑</text>
    <text x="92" y="244" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Active Sludge</text>
    <text x="92" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Influent + Mixing</text>

    <!-- Phase 2: REACT -->
    <text x="256" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">2. REACT (35%)</text>
    <rect x="190" y="80" width="132" height="175" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
    <rect x="191" y="96" width="130" height="158" fill="#ccfbf1" />
    <!-- Diffused air bubbles -->
    <line x1="205" y1="246" x2="307" y2="246" stroke="#0f766e" stroke-width="3" />
    <g fill="#ffffff" stroke="#0f766e" stroke-width="1.2">
      <circle cx="222" cy="218" r="3" /><circle cx="256" cy="196" r="3.5" /><circle cx="290" cy="214" r="3" />
      <circle cx="238" cy="156" r="3.5" /><circle cx="274" cy="142" r="3" />
    </g>
    <text x="256" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Air ON (DO ~2 mg/L)</text>
    <text x="256" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">BOD + Nitrification</text>

    <!-- Phase 3: SETTLE -->
    <text x="420" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#6b21a8">3. SETTLE (20%)</text>
    <rect x="354" y="80" width="132" height="175" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
    <rect x="355" y="96" width="130" height="114" fill="#e0f2fe" />
    <rect x="355" y="210" width="130" height="44" fill="#fde68a" />
    <text x="420" y="150" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clear Supernatant</text>
    <text x="420" y="236" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Settling Blanket ↓</text>
    <text x="420" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Air OFF (Quiescent)</text>

    <!-- Phase 4: DRAW / DECANT -->
    <text x="584" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">4. DECANT (15%)</text>
    <rect x="518" y="80" width="132" height="175" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
    <rect x="519" y="142" width="130" height="72" fill="#e0f2fe" />
    <rect x="519" y="214" width="130" height="40" fill="#fde68a" />
    <!-- Floating Decanter -->
    <path d="M 556 142 L 600 142 L 600 162 L 664 162" fill="none" stroke="#15803d" stroke-width="2.5" marker-end="url(#arr-teal)" />
    <text x="584" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">Floating Decanter</text>
    <text x="584" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Treated Effluent Out</text>

    <!-- Phase 5: IDLE -->
    <text x="748" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">5. IDLE (5%)</text>
    <rect x="682" y="80" width="132" height="175" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
    <rect x="683" y="168" width="130" height="52" fill="#e0f2fe" />
    <rect x="683" y="220" width="130" height="34" fill="#fde68a" />
    <path d="M 748 255 L 748 274 L 788 274" fill="none" stroke="#78350f" stroke-width="2.2" marker-end="url(#arr-amber)" />
    <text x="748" y="241" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Sludge Blanket</text>
    <text x="720" y="276" text-anchor="end" font-size="10" font-weight="700" fill="#92400e">WAS Qw</text>
  </g>

  <!-- Timeline Footer Bar -->
  <rect x="26" y="302" width="788" height="32" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="420" y="322" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Single-Tank Cyclic Operation (4–6 hr Total Cycle) • No Separate Secondary Clarifier Required</text>
"""
    return svg_wrap(840, 352, "Sequencing Batch Reactor (SBR) — Five Sequential Operating Cycles", body)


def build_aeration_diffused_vs_surface() -> str:
    body = """
  <!-- LEFT: DIFFUSED AERATION -->
  <text x="205" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0369a1">(a) Diffused Aeration System (Deep Tanks 4.5–6.5 m)</text>
  <rect x="55" y="100" width="300" height="224" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="56" y="100" width="298" height="24" fill="#ffffff" />
  <line x1="55" y1="124" x2="355" y2="124" stroke="#0284c7" stroke-width="2" />
  <!-- Air Blower & Submerged Diffuser Header -->
  <rect x="26" y="64" width="66" height="24" rx="4" fill="#7e22ce" />
  <text x="59" y="80" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Blower</text>
  <path d="M 92 76 L 138 76 L 138 296 L 315 296" fill="none" stroke="#7e22ce" stroke-width="3" />
  <!-- Diffuser Discs -->
  <ellipse cx="165" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <ellipse cx="235" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <ellipse cx="305" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <!-- Fine Bubbles -->
  <g fill="#ffffff" stroke="#7e22ce" stroke-width="1.2">
    <circle cx="160" cy="252" r="3" /><circle cx="170" cy="212" r="3.5" /><circle cx="164" cy="172" r="3" />
    <circle cx="230" cy="256" r="3.5" /><circle cx="240" cy="214" r="3" /><circle cx="234" cy="176" r="3.5" />
    <circle cx="300" cy="250" r="3" /><circle cx="310" cy="210" r="3.5" /><circle cx="304" cy="170" r="3" />
  </g>
  <text x="205" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#6b21a8">Fine-Bubble Oxygen Transfer (N₀ = 1.5–3.0 kg O₂/kWh)</text>

  <line x1="415" y1="54" x2="415" y2="352" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: SURFACE AERATOR -->
  <text x="625" y="66" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f766e">(b) Mechanical Surface Aerator (Shallow Tanks ≤ 4.5 m)</text>
  <rect x="475" y="100" width="300" height="196" fill="#e0f2fe" stroke="#0f172a" stroke-width="2" />
  <rect x="476" y="100" width="298" height="28" fill="#ffffff" />
  <line x1="475" y1="128" x2="775" y2="128" stroke="#0284c7" stroke-width="2" />
  <!-- Motor Bridge & Cone Impeller -->
  <line x1="465" y1="90" x2="785" y2="90" stroke="#475569" stroke-width="3" />
  <rect x="602" y="64" width="46" height="26" rx="4" fill="#334155" />
  <text x="625" y="81" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Motor</text>
  <line x1="625" y1="90" x2="625" y2="136" stroke="#0f172a" stroke-width="3" />
  <polygon points="585,126 665,126 645,148 605,148" fill="#0f766e" stroke="#0f172a" stroke-width="1.6" />
  <!-- Spray & Circulation Loops -->
  <path d="M 590 124 Q 560 105 535 126" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="3 3" />
  <path d="M 660 124 Q 690 105 715 126" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="3 3" />
  <path d="M 595 162 C 520 165 505 235 555 268 C 590 278 608 242 612 175" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 655 162 C 730 165 745 235 695 268 C 660 278 642 242 638 175" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="625" y="324" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Surface Entrainment + Bottom Mixing (N₀ = 1.2–2.2 kg O₂/kWh)</text>
"""
    return svg_wrap(840, 366, "Diffused Aeration vs Mechanical Surface Aerator — Oxygen Transfer &amp; Mixing", body)


def build_settling_types_classification() -> str:
    body = """
  <g font-family="Inter, Arial, Helvetica, sans-serif" text-anchor="middle">
    <!-- Type I -->
    <rect x="28" y="64" width="182" height="270" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="44" y="96" width="150" height="150" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <circle cx="80" cy="130" r="5" fill="#78350f" /><line x1="80" y1="138" x2="80" y2="164" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="120" cy="175" r="5" fill="#78350f" /><line x1="120" y1="183" x2="120" y2="209" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="158" cy="145" r="5" fill="#78350f" /><line x1="158" y1="153" x2="158" y2="179" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <text x="119" y="86" font-size="12" font-weight="700" fill="#0369a1">Type I: Discrete</text>
    <text x="119" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Independent constant vs</text>
    <text x="119" y="290" font-size="10" fill="#475569">Stokes' Law</text>
    <text x="119" y="314" font-size="10" font-weight="600" fill="#0369a1">Eg: Grit Chamber, PST</text>

    <!-- Type II -->
    <rect x="228" y="64" width="182" height="270" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="244" y="96" width="150" height="150" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <circle cx="285" cy="122" r="3" fill="#92400e" /><circle cx="300" cy="128" r="3" fill="#92400e" />
    <circle cx="320" cy="166" r="6" fill="#92400e" /><line x1="320" y1="174" x2="320" y2="196" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="348" cy="210" r="9" fill="#92400e" /><line x1="348" y1="221" x2="348" y2="240" stroke="#0f172a" stroke-width="1.8" marker-end="url(#arr)" />
    <text x="319" y="86" font-size="12" font-weight="700" fill="#0f766e">Type II: Flocculent</text>
    <text x="319" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Coalesces; vs ↑ w/ depth</text>
    <text x="319" y="290" font-size="10" fill="#475569">Depends on SOR &amp; Depth</text>
    <text x="319" y="314" font-size="10" font-weight="600" fill="#0f766e">Eg: Clariflocculator, PST</text>

    <!-- Type III -->
    <rect x="428" y="64" width="182" height="270" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="444" y="96" width="150" height="150" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="445" y="158" width="148" height="87" fill="#fde68a" />
    <line x1="445" y1="158" x2="593" y2="158" stroke="#b45309" stroke-width="2" />
    <line x1="519" y1="158" x2="519" y2="195" stroke="#92400e" stroke-width="2" marker-end="url(#arr-amber)" />
    <text x="519" y="136" font-size="10" font-weight="700" fill="#0369a1">Sharp Interface</text>
    <text x="519" y="86" font-size="12" font-weight="700" fill="#b45309">Type III: Zone (Hindered)</text>
    <text x="519" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Blanket settles as unit</text>
    <text x="519" y="290" font-size="10" fill="#475569">Inter-particle hindrance</text>
    <text x="519" y="314" font-size="10" font-weight="600" fill="#b45309">Eg: Sec. Clarifier Upper</text>

    <!-- Type IV -->
    <rect x="628" y="64" width="182" height="270" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="644" y="96" width="150" height="150" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="645" y="196" width="148" height="49" fill="#d97706" fill-opacity="0.45" />
    <line x1="690" y1="184" x2="690" y2="212" stroke="#78350f" stroke-width="2" marker-end="url(#arr-amber)" />
    <line x1="748" y1="184" x2="748" y2="212" stroke="#78350f" stroke-width="2" marker-end="url(#arr-amber)" />
    <text x="719" y="232" font-size="10" font-weight="700" fill="#78350f">Water Squeezed Out ↑</text>
    <text x="719" y="86" font-size="12" font-weight="700" fill="#9f1239">Type IV: Compression</text>
    <text x="719" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Self-weight compaction</text>
    <text x="719" y="290" font-size="10" fill="#475569">Physical solid contact</text>
    <text x="719" y="314" font-size="10" font-weight="600" fill="#9f1239">Eg: Gravity Thickener</text>
  </g>
"""
    return svg_wrap(840, 356, "Four Fundamental Types of Settling (Fitch / Camp Classification)", body)


def build_anaerobic_sludge_digester() -> str:
    body = """
  <!-- Tank Walls + Conical Bottom + Floating Gas Dome -->
  <path d="M 165 142 L 165 320 L 365 376 L 445 376 L 645 320 L 645 142" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4" />
  <!-- Floating Gas Holder Cover -->
  <path d="M 176 146 C 245 78 565 78 634 146 Z" fill="#fef2f2" stroke="#be123c" stroke-width="2.2" />
  <!-- Methane Gas Dome Pipe -->
  <path d="M 405 94 L 405 56 L 560 56" fill="none" stroke="#be123c" stroke-width="3" marker-end="url(#arr-red)" />
  <text x="568" y="60" font-size="11.5" font-weight="700" fill="#be123c">Biogas (65–70% CH₄, 30–35% CO₂)</text>

  <!-- Layered Digestion Zones -->
  <rect x="166" y="146" width="478" height="32" fill="#e2e8f0" />
  <text x="405" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Scum Layer (Gas Release Zone)</text>

  <rect x="166" y="178" width="478" height="58" fill="#e0f2fe" />
  <text x="405" y="211" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Supernatant Liquor Zone (Returned to Plant Head)</text>

  <rect x="166" y="236" width="478" height="84" fill="#fef3c7" />
  <text x="405" y="280" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">Actively Digesting Sludge Zone (35 °C Mesophilic, pH 6.8–7.2)</text>

  <polygon points="166,320 365,376 445,376 644,320" fill="#d97706" fill-opacity="0.45" stroke="#78350f" stroke-width="1.4" />
  <text x="405" y="346" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">Digested Stabilized Sludge (1:4–1:6 Cone)</text>

  <!-- Feed, Supernatant, Heating & Digested Sludge Pipes -->
  <line x1="65" y1="264" x2="162" y2="264" stroke="#b45309" stroke-width="3" marker-end="url(#arr-amber)" />
  <text x="58" y="236" text-anchor="start" font-size="10.5" font-weight="700" fill="#92400e">Raw Thickened</text>
  <text x="58" y="250" text-anchor="start" font-size="10.5" font-weight="700" fill="#92400e">Sludge (4–6%)</text>

  <line x1="645" y1="206" x2="738" y2="206" stroke="#0284c7" stroke-width="2.6" marker-end="url(#arr-blue)" />
  <text x="742" y="202" font-size="10.5" font-weight="700" fill="#0369a1">Supernatant</text>
  <text x="742" y="216" font-size="10.5" font-weight="700" fill="#0369a1">Return</text>

  <path d="M 405 376 L 405 404 L 620 404" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="628" y="408" font-size="11.5" font-weight="700" fill="#78350f">Digested Sludge → Drying Beds</text>
"""
    return svg_wrap(840, 424, "Anaerobic Sludge Digester — Stratified Zones &amp; Methane Gas Recovery", body)


def main() -> None:
    diagrams = {
        "horizontal_sedimentation_tank.svg": build_horizontal_sedimentation_tank(),
        "circular_water_clarifier.svg": build_circular_water_clarifier(),
        "rapid_mixing_devices.svg": build_rapid_mixing_devices(),
        "wtp_flowchart_conventional.svg": build_wtp_flowchart_conventional(),
        "desalination_irrigation_flowcharts.svg": build_desalination_irrigation_flowcharts(),
        "clariflocculator_section.svg": build_clariflocculator_section(),
        "tapered_flocculation.svg": build_tapered_flocculation(),
        "slow_vs_rapid_sand_filter.svg": build_slow_vs_rapid_sand_filter(),
        "multimedia_filter.svg": build_multimedia_filter(),
        "jar_test_coagulation.svg": build_jar_test_coagulation(),
        "breakpoint_chlorination_curve.svg": build_breakpoint_chlorination_curve(),
        "chlorine_ph_speciation.svg": build_chlorine_ph_speciation(),
        "gravity_feed_chlorinator.svg": build_gravity_feed_chlorinator(),
        "wastewater_bar_screen.svg": build_wastewater_bar_screen(),
        "grit_chamber_parshall_flume.svg": build_grit_chamber_parshall_flume(),
        "vortex_aerated_grit_chambers.svg": build_vortex_aerated_grit_chambers(),
        "primary_circular_pst.svg": build_primary_circular_pst(),
        "trickling_filter_biofilm.svg": build_trickling_filter_biofilm(),
        "wastewater_treatment_flowsheets.svg": build_wastewater_treatment_flowsheets(),
        "asp_microbial_growth_curve.svg": build_asp_microbial_growth_curve(),
        "asp_modifications_flowsheets.svg": build_asp_modifications_flowsheets(),
        "sbr_operating_cycles.svg": build_sbr_operating_cycles(),
        "aeration_diffused_vs_surface.svg": build_aeration_diffused_vs_surface(),
        "settling_types_classification.svg": build_settling_types_classification(),
        "anaerobic_sludge_digester.svg": build_anaerobic_sludge_digester(),
    }
    for fname, content in diagrams.items():
        save_svg(fname, content)
    print(f"✓ Generated and XML-validated {len(diagrams)} SVG diagrams in {OUT_DIR}")


if __name__ == "__main__":
    main()
