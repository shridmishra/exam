#!/usr/bin/env python3
"""
Generate high-precision, textbook-grade engineering SVG diagrams with CAD material
hatching (concrete, water, treated effluent, sand, gravel, stone, sludge),
coordinate gridlines, dimension callouts, and zero-overlap annotations for all
Water & Wastewater Treatment Technologies (CE 31703) PYQs in public/images/water/.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "public" / "images" / "water"
OUT_DIR.mkdir(parents=True, exist_ok=True)


COMMON_PATTERNS = """
    <pattern id="conc" width="12" height="12" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" fill="#e2e8f0" />
      <circle cx="3" cy="3" r="0.9" fill="#64748b" />
      <circle cx="9" cy="9" r="0.7" fill="#64748b" />
      <path d="M 7 2 L 10 4.5 L 6.5 5 z" fill="#94a3b8" />
    </pattern>
    <pattern id="water" width="18" height="10" patternUnits="userSpaceOnUse">
      <rect width="18" height="10" fill="#dbeafe" fill-opacity="0.75" />
      <path d="M 0 5 Q 4.5 3 9 5 T 18 5" fill="none" stroke="#3b82f6" stroke-width="0.9" opacity="0.45" />
    </pattern>
    <pattern id="treated" width="18" height="10" patternUnits="userSpaceOnUse">
      <rect width="18" height="10" fill="#ccfbf1" fill-opacity="0.75" />
      <path d="M 0 5 Q 4.5 3 9 5 T 18 5" fill="none" stroke="#0d9488" stroke-width="0.9" opacity="0.4" />
    </pattern>
    <pattern id="sand" width="10" height="10" patternUnits="userSpaceOnUse">
      <rect width="10" height="10" fill="#fef3c7" />
      <circle cx="2.5" cy="3" r="0.95" fill="#d97706" opacity="0.7" />
      <circle cx="7.5" cy="7.5" r="0.9" fill="#b45309" opacity="0.7" />
      <circle cx="7" cy="2" r="0.7" fill="#92400e" opacity="0.5" />
    </pattern>
    <pattern id="gravel" width="16" height="14" patternUnits="userSpaceOnUse">
      <rect width="16" height="14" fill="#cbd5e1" />
      <circle cx="4" cy="4" r="2.2" fill="#94a3b8" stroke="#475569" stroke-width="0.6" />
      <circle cx="12" cy="5" r="2.0" fill="#e2e8f0" stroke="#475569" stroke-width="0.6" />
      <circle cx="8" cy="10.5" r="2.3" fill="#94a3b8" stroke="#475569" stroke-width="0.6" />
    </pattern>
    <pattern id="stone" width="20" height="18" patternUnits="userSpaceOnUse">
      <rect width="20" height="18" fill="#e2e8f0" />
      <ellipse cx="5.5" cy="5" rx="4.2" ry="3.2" fill="#cbd5e1" stroke="#64748b" stroke-width="0.8" />
      <ellipse cx="15" cy="6" rx="3.8" ry="3" fill="#f1f5f9" stroke="#64748b" stroke-width="0.8" />
      <ellipse cx="10" cy="13.5" rx="4.5" ry="3.1" fill="#cbd5e1" stroke="#64748b" stroke-width="0.8" />
    </pattern>
    <pattern id="sludge" width="12" height="12" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" fill="#fde68a" />
      <line x1="0" y1="12" x2="12" y2="0" stroke="#b45309" stroke-width="0.8" opacity="0.45" />
      <circle cx="4" cy="4" r="0.9" fill="#78350f" opacity="0.55" />
      <circle cx="9" cy="9" r="0.8" fill="#78350f" opacity="0.55" />
    </pattern>
    <pattern id="anthracite" width="12" height="12" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" fill="#cbd5e1" fill-opacity="0.65" />
      <polygon points="2,4 5,1 8,4 5,7" fill="#475569" opacity="0.55" />
      <polygon points="7,10 10,7 12,10 9,12" fill="#334155" opacity="0.5" />
    </pattern>
"""


def svg_wrap(w: int, h: int, title: str, body: str, extra_defs: str = "") -> str:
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
        f'    <marker id="arr-purple" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 1 2 L 9 5 L 1 8 z" fill="#7e22ce" />\n'
        f'    </marker>\n'
        f'{COMMON_PATTERNS}{extra_defs}'
        f'  </defs>\n'
        f'  <rect width="{w}" height="{h}" fill="#ffffff" />\n'
        f'  <text x="{w // 2}" y="29" text-anchor="middle" font-size="16.5" font-weight="700" fill="#0f172a">{title}</text>\n'
        f'  <line x1="26" y1="42" x2="{w - 26}" y2="42" stroke="#e2e8f0" stroke-width="1.2" />\n'
        f'{body}\n'
        f'</svg>\n'
    )


def water_level_marker(x: float, y: float) -> str:
    return (
        f'<polygon points="{x-5},{y-7} {x+5},{y-7} {x},{y}" fill="#0284c7" />'
        f'<line x1="{x-7}" y1="{y+3}" x2="{x+7}" y2="{y+3}" stroke="#0284c7" stroke-width="1.1" />'
        f'<line x1="{x-4}" y1="{y+6}" x2="{x+4}" y2="{y+6}" stroke="#0284c7" stroke-width="1.0" />'
    )


def save_svg(filename: str, content: str) -> None:
    ET.fromstring(content)
    (OUT_DIR / filename).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# UNIT 1 DIAGRAMS
# ---------------------------------------------------------------------------

def build_horizontal_sedimentation_tank() -> str:
    body = f"""
  <!-- (a) PLAN VIEW -->
  <text x="420" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Plan View (Rectangular Basin, L : B = 3 to 5)</text>
  <!-- Outer Concrete Wall Thickness -->
  <rect x="115" y="74" width="600" height="118" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="123" y="82" width="584" height="102" fill="url(#water)" stroke="#0f172a" stroke-width="1.4" />
  <!-- Zone dividers -->
  <line x1="188" y1="82" x2="188" y2="184" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 4" />
  <line x1="646" y1="82" x2="646" y2="184" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 4" />
  <!-- Perforated baffle wall in plan -->
  <line x1="172" y1="82" x2="172" y2="184" stroke="#0f172a" stroke-width="3" stroke-dasharray="8 5" />

  <!-- Influent & Effluent Pipes -->
  <rect x="50" y="123" width="73" height="20" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <line x1="58" y1="133" x2="108" y2="133" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="80" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Influent Q</text>

  <rect x="674" y="82" width="33" height="102" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <text x="691" y="133" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e" transform="rotate(-90 691 133)">Launder</text>
  <rect x="707" y="123" width="72" height="20" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.6" />
  <line x1="720" y1="133" x2="770" y2="133" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="748" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Effluent</text>

  <!-- Plan Flow Vectors -->
  <line x1="210" y1="104" x2="620" y2="104" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="210" y1="133" x2="620" y2="133" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="210" y1="162" x2="620" y2="162" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <rect x="295" y="121" width="230" height="22" rx="4" fill="#ffffff" fill-opacity="0.88" />
  <text x="410" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Uniform Plug Flow (vh ≤ 0.30 m/min)</text>
  <text x="148" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Inlet</text>

  <!-- Width B -->
  <line x1="94" y1="82" x2="94" y2="184" stroke="#0f172a" stroke-width="1.3" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="86" y="137" text-anchor="end" font-size="11.5" font-weight="700" fill="#0f172a">B</text>

  <!-- (b) LONGITUDINAL SECTION -->
  <text x="420" y="218" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Longitudinal Section — Four Functional Zones &amp; Ideal Camp–Hazen Settling</text>

  <!-- Concrete Shell with Hatching -->
  <path d="M 115 236 L 125 236 L 125 392 L 165 436 L 222 436 L 242 392 L 705 376 L 705 236 L 715 236 L 715 386 L 248 402 L 228 446 L 160 446 L 115 398 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <!-- Interior Water & Sludge -->
  <path d="M 125 262 L 705 262 L 705 376 L 242 392 L 125 392 Z" fill="url(#water)" />
  <polygon points="125,392 165,436 222,436 242,392 646,378 646,358 188,358" fill="url(#sludge)" stroke="#92400e" stroke-width="1.2" />
  <line x1="125" y1="262" x2="705" y2="262" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(320, 262)}
  <text x="460" y="254" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">Freeboard = 0.5 m | TWL</text>

  <!-- Zone Separators -->
  <line x1="188" y1="262" x2="188" y2="392" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 4" />
  <line x1="646" y1="262" x2="646" y2="378" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 4" />
  <line x1="188" y1="358" x2="646" y2="358" stroke="#92400e" stroke-width="1.5" stroke-dasharray="6 4" />

  <!-- Perforated Inlet Diffuser Baffle -->
  <g stroke="#0f172a" stroke-width="3.2">
    <line x1="168" y1="268" x2="168" y2="290" />
    <line x1="168" y1="300" x2="168" y2="322" />
    <line x1="168" y1="332" x2="168" y2="354" />
  </g>
  <text x="150" y="384" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">Diffuser</text>

  <!-- Mechanical Scraper Flights on Floor -->
  <g fill="#78350f" stroke="#78350f" stroke-width="1.4">
    <line x1="255" y1="378" x2="625" y2="365" />
    <rect x="295" y="370" width="6" height="8" />
    <rect x="415" y="366" width="6" height="8" />
    <rect x="535" y="361" width="6" height="8" />
  </g>

  <!-- Sludge Drain Pipe -->
  <path d="M 193 436 L 193 468 L 118 468" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="206" y="468" font-size="11" font-weight="700" fill="#78350f">Hydrostatic Sludge Withdrawal (1–2% Floor Slope)</text>

  <!-- Scum Baffle & V-Notch Effluent Weir -->
  <line x1="658" y1="256" x2="658" y2="300" stroke="#be123c" stroke-width="2.6" />
  <rect x="676" y="264" width="29" height="34" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <rect x="715" y="278" width="60" height="16" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.5" />
  <line x1="720" y1="286" x2="768" y2="286" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

  <!-- Influent Pipe Section -->
  <rect x="50" y="276" width="65" height="18" fill="#bae6fd" stroke="#0f172a" stroke-width="1.5" />
  <line x1="58" y1="285" x2="106" y2="285" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />

  <!-- Ideal Particle Settling Trajectories -->
  <line x1="188" y1="264" x2="646" y2="358" stroke="#be123c" stroke-width="2.2" marker-end="url(#arr-red)" />
  <line x1="188" y1="306" x2="435" y2="358" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arr-teal)" />
  <rect x="310" y="278" width="224" height="18" rx="3" fill="#ffffff" fill-opacity="0.9" />
  <text x="422" y="291" text-anchor="middle" font-size="11" font-weight="700" fill="#be123c">Critical Trajectory (vs = v0 = Q/As)</text>
  <rect x="250" y="336" width="124" height="16" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="312" y="348" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e">100% Captured at h</text>
  <text x="445" y="376" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Sludge Zone (Mechanical Scraper Flights)</text>

  <!-- Dimensions L & H -->
  <line x1="188" y1="414" x2="646" y2="414" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="336" y="405" width="162" height="18" rx="3" fill="#ffffff" />
  <text x="417" y="418" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Settling Length L = vh · td</text>

  <line x1="740" y1="262" x2="740" y2="358" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="748" y="314" font-size="11" font-weight="700" fill="#0f172a">SWD (H)</text>
  <text x="748" y="328" font-size="10" fill="#475569">3.0–4.5 m</text>
"""
    return svg_wrap(840, 488, "Horizontal Rectangular Sedimentation Tank — Plan &amp; Longitudinal Section", body)


def build_circular_water_clarifier() -> str:
    body = f"""
  <!-- LEFT: SECTIONAL ELEVATION -->
  <text x="275" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Sectional Elevation (Central Feed, Radial Flow)</text>

  <!-- Concrete Walls & Sloped Floor -->
  <path d="M 42 110 L 52 110 L 52 272 L 245 312 L 260 344 L 290 344 L 305 312 L 498 272 L 498 110 L 508 110 L 508 282 L 312 320 L 296 354 L 254 354 L 238 320 L 42 282 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <!-- Water Body -->
  <path d="M 52 132 L 498 132 L 498 272 L 305 312 L 245 312 L 52 272 Z" fill="url(#water)" />
  <line x1="52" y1="132" x2="498" y2="132" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(138, 132)}

  <!-- Top Walkway Bridge & Drive Motor -->
  <line x1="42" y1="104" x2="508" y2="104" stroke="#475569" stroke-width="3" />
  <rect x="255" y="80" width="40" height="24" rx="3" fill="#334155" stroke="#0f172a" stroke-width="1.4" />
  <text x="275" y="96" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ffffff">Drive</text>

  <!-- Peripheral Effluent Launders -->
  <rect x="52" y="132" width="24" height="24" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <rect x="474" y="132" width="24" height="24" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <text x="52" y="98" font-size="10" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="498" y="98" text-anchor="end" font-size="10" font-weight="700" fill="#0f766e">Launder</text>

  <!-- Central Feedwell Drum & Vertical Influent Pipe -->
  <rect x="266" y="142" width="18" height="174" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <path d="M 275 354 L 275 390 L 122 390" fill="none" stroke="#0284c7" stroke-width="4" />
  <line x1="145" y1="390" x2="215" y2="390" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="115" y="394" text-anchor="end" font-size="11" font-weight="700" fill="#0369a1">Influent Q</text>

  <!-- Feedwell Baffle Drum -->
  <rect x="225" y="122" width="100" height="86" fill="none" stroke="#0f172a" stroke-width="2.2" />
  <rect x="210" y="110" width="130" height="14" rx="2" fill="#ffffff" fill-opacity="0.88" />
  <text x="275" y="120" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Central Feedwell (0.2D)</text>

  <!-- Radial Flow Arrows -->
  <path d="M 255 168 Q 228 218 182 202 L 82 146" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />
  <path d="M 295 168 Q 322 218 368 202 L 468 146" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

  <!-- Mechanical Sludge Scraper Arms & Hopper -->
  <polygon points="245,312 260,344 290,344 305,312" fill="url(#sludge)" stroke="#92400e" stroke-width="1.5" />
  <line x1="88" y1="268" x2="255" y2="308" stroke="#78350f" stroke-width="2.2" />
  <line x1="462" y1="268" x2="295" y2="308" stroke="#78350f" stroke-width="2.2" />
  <text x="148" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Rotating Scraper Truss</text>
  <text x="405" y="272" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">1:12 Floor Slope</text>

  <!-- Sludge Withdrawal -->
  <path d="M 275 354 L 275 416 L 415 416" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="422" y="420" font-size="11" font-weight="700" fill="#78350f">Sludge Withdrawal</text>

  <!-- Dimensions H & D -->
  <line x1="42" y1="72" x2="508" y2="72" stroke="#0f172a" stroke-width="1.3" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="215" y="63" width="120" height="16" fill="#ffffff" />
  <text x="275" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Diameter D = √(4As/π)</text>

  <line x1="28" y1="132" x2="28" y2="272" stroke="#0f172a" stroke-width="1.3" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="22" y="206" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">H</text>

  <!-- RIGHT: PLAN VIEW + CRITERIA BOX -->
  <line x1="540" y1="54" x2="540" y2="424" stroke="#e2e8f0" stroke-width="1.3" />
  <text x="690" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Plan View &amp; Design Norms</text>

  <circle cx="690" cy="196" r="106" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <circle cx="690" cy="196" r="98" fill="url(#water)" stroke="#0f172a" stroke-width="1.4" />
  <circle cx="690" cy="196" r="88" fill="none" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="4 3" />
  <circle cx="690" cy="196" r="22" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8" />
  <line x1="690" y1="196" x2="796" y2="196" stroke="#78350f" stroke-width="3" />
  <text x="742" y="188" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Bridge</text>

  <line x1="690" y1="170" x2="690" y2="112" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="690" y1="222" x2="690" y2="280" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="664" y1="196" x2="606" y2="196" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />

  <rect x="556" y="318" width="268" height="94" rx="7" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3" />
  <text x="690" y="338" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">CPHEEO Design Norms (Plain Water)</text>
  <text x="570" y="358" font-size="10.5" font-weight="600" fill="#0369a1">• Volume: V = Q · td / 24 (td = 4–6 hr)</text>
  <text x="570" y="376" font-size="10.5" font-weight="600" fill="#0f766e">• SOR = 12–18 m³/m²/d | SWD = 3.0–4.5 m</text>
  <text x="570" y="394" font-size="10.5" font-weight="600" fill="#78350f">• Diameter D = √(4As/π) ≤ 60 m (typ. 15–35 m)</text>
"""
    return svg_wrap(840, 440, "Circular Water Sedimentation Tank — Plan &amp; Cross-Section", body)


def build_rapid_mixing_devices() -> str:
    body = f"""
  <!-- LEFT PANEL: Mechanical Flash Mixer -->
  <text x="210" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">1. Mechanical Impeller Flash Mixer (G = 300–700 s⁻¹)</text>

  <!-- Concrete Walls -->
  <path d="M 105 128 L 115 128 L 115 262 L 265 262 L 265 128 L 275 128 L 275 272 L 105 272 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="115" y="148" width="150" height="114" fill="url(#water)" />
  <line x1="115" y1="148" x2="265" y2="148" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(242, 148)}

  <!-- Motor & Shaft -->
  <rect x="167" y="84" width="46" height="30" rx="4" fill="#334155" stroke="#0f172a" stroke-width="1.5" />
  <text x="190" y="103" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Motor</text>
  <line x1="190" y1="114" x2="190" y2="226" stroke="#0f172a" stroke-width="3" />
  <!-- Radial Turbine Blades -->
  <rect x="156" y="216" width="68" height="10" rx="2" fill="#1e293b" />
  <rect x="156" y="208" width="8" height="24" rx="1" fill="#334155" />
  <rect x="216" y="208" width="8" height="24" rx="1" fill="#334155" />

  <!-- Wall Baffles -->
  <rect x="115" y="156" width="11" height="92" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />
  <rect x="254" y="156" width="11" height="92" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />

  <!-- Coagulant Feed -->
  <path d="M 148 108 L 148 160" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="142" y="104" text-anchor="end" font-size="10.5" font-weight="700" fill="#be123c">Alum Dose</text>

  <!-- Raw In & Mixed Out -->
  <rect x="52" y="172" width="53" height="16" fill="#bae6fd" stroke="#0f172a" stroke-width="1.4" />
  <line x1="56" y1="180" x2="100" y2="180" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="78" y="164" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Raw Q</text>

  <rect x="275" y="172" width="55" height="16" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.4" />
  <line x1="280" y1="180" x2="326" y2="180" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="304" y="164" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e">To Flocc.</text>

  <!-- Plan Inset -->
  <circle cx="190" cy="346" r="52" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
  <circle cx="190" cy="346" r="45" fill="url(#water)" stroke="#0f172a" stroke-width="1.2" />
  <circle cx="190" cy="346" r="18" fill="none" stroke="#0f172a" stroke-width="1.8" />
  <line x1="172" y1="346" x2="208" y2="346" stroke="#0f172a" stroke-width="2.2" />
  <line x1="190" y1="328" x2="190" y2="364" stroke="#0f172a" stroke-width="2.2" />
  <rect x="187" y="301" width="6" height="10" fill="#334155" />
  <rect x="187" y="381" width="6" height="10" fill="#334155" />
  <rect x="145" y="343" width="10" height="6" fill="#334155" />
  <rect x="225" y="343" width="10" height="6" fill="#334155" />
  <text x="190" y="416" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Plan: 4 Baffles (0.1D), td = 30–60 s, Camp Gt ≈ 10⁴–3×10⁴</text>

  <!-- Divider -->
  <line x1="415" y1="52" x2="415" y2="424" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT PANEL: Hydraulic Jump & Baffled Channel -->
  <text x="625" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">2. Hydraulic Mixers (No Moving Parts)</text>

  <!-- 2a: Hydraulic Jump -->
  <text x="625" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">(a) Hydraulic Jump / Standing Wave Weir</text>
  <path d="M 455 180 L 542 180 L 578 206 L 785 206 L 785 224 L 455 224 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 455 128 L 534 128 Q 564 134 584 186 Q 604 152 630 156 L 785 156 L 785 206 L 578 206 L 542 180 L 455 180 Z" fill="url(#water)" />
  <path d="M 455 128 L 534 128 Q 564 134 584 186 Q 604 152 630 156 L 785 156" fill="none" stroke="#0284c7" stroke-width="2.2" />
  <path d="M 594 176 Q 608 164 620 176 Q 608 188 594 176" fill="none" stroke="#0369a1" stroke-width="1.4" marker-end="url(#arr-blue)" />
  <path d="M 588 116 L 588 164" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="588" y="110" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Alum Injection at Jump</text>
  <text x="688" y="188" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Turbulent Jump Roller</text>

  <!-- 2b: Over-and-Under Baffled Channel -->
  <text x="625" y="256" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">(b) Around-the-End / Over-Under Baffled Channel</text>
  <rect x="455" y="270" width="330" height="118" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="462" y="277" width="316" height="104" fill="url(#water)" stroke="#0f172a" stroke-width="1.2" />
  <rect x="518" y="277" width="6" height="78" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />
  <rect x="583" y="303" width="6" height="78" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />
  <rect x="648" y="277" width="6" height="78" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />
  <rect x="713" y="303" width="6" height="78" fill="url(#conc)" stroke="#0f172a" stroke-width="1.2" />
  <path d="M 472 300 L 494 300 L 494 366 L 552 366 L 552 292 L 616 292 L 616 366 L 680 366 L 680 292 L 758 292" fill="none" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="620" y="416" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">180° Eddy Turbulence | P = G²·μ·V = γw·Q·hL</text>
"""
    return svg_wrap(840, 440, "Rapid Mixing (Flash Mix) Devices — Mechanical &amp; Hydraulic Types", body)


def build_wtp_flowchart_conventional() -> str:
    body = """
  <g font-size="11" font-weight="700" text-anchor="middle">
    <!-- Row 1 -->
    <rect x="28" y="76" width="144" height="78" rx="8" fill="#f1f5f9" stroke="#334155" stroke-width="1.8" />
    <rect x="28" y="76" width="144" height="22" rx="8" fill="#334155" />
    <text x="100" y="91" fill="#ffffff" font-size="10.5">1. Raw River Intake</text>
    <text x="100" y="116" font-size="10.5" font-weight="600" fill="#0f172a">Coarse &amp; Fine Screens</text>
    <text x="100" y="135" font-size="10.5" fill="#0369a1">Design Q = 27.5 MLD</text>

    <line x1="172" y1="115" x2="212" y2="115" stroke="#0284c7" stroke-width="2.4" marker-end="url(#arr-blue)" />

    <rect x="218" y="76" width="160" height="78" rx="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
    <rect x="218" y="76" width="160" height="22" rx="8" fill="#0284c7" />
    <text x="298" y="91" fill="#ffffff" font-size="10.5">2. Cascade Aerator</text>
    <text x="298" y="116" font-size="10.5" font-weight="600" fill="#0f172a">4–5 Steps, D ≈ 6.5 m</text>
    <text x="298" y="135" font-size="10" fill="#0369a1">Strips CO₂/H₂S, adds DO</text>

    <line x1="378" y1="115" x2="418" y2="115" stroke="#0284c7" stroke-width="2.4" marker-end="url(#arr-blue)" />

    <rect x="424" y="76" width="166" height="78" rx="8" fill="#fef2f2" stroke="#be123c" stroke-width="1.8" />
    <rect x="424" y="76" width="166" height="22" rx="8" fill="#be123c" />
    <text x="507" y="91" fill="#ffffff" font-size="10.5">3. Flash Mixer (Alum)</text>
    <text x="507" y="116" font-size="10.5" font-weight="600" fill="#0f172a">td = 45 s, G = 500 s⁻¹</text>
    <text x="507" y="135" font-size="10" fill="#9f1239">V = 14.3 m³ (D=2.4 m)</text>

    <line x1="590" y1="115" x2="630" y2="115" stroke="#0284c7" stroke-width="2.4" marker-end="url(#arr-blue)" />

    <rect x="636" y="76" width="174" height="78" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="1.8" />
    <rect x="636" y="76" width="174" height="22" rx="8" fill="#b45309" />
    <text x="723" y="91" fill="#ffffff" font-size="10.5">4. Clariflocculator (2 Nos.)</text>
    <text x="723" y="116" font-size="9.5" font-weight="600" fill="#0f172a">Flocc 30 min | Settling 2.5 hr</text>
    <text x="723" y="135" font-size="10" fill="#92400e">Df = 9.0 m, Dc = 25.0 m</text>

    <!-- Connector down -->
    <path d="M 723 154 L 723 220" fill="none" stroke="#0284c7" stroke-width="2.4" marker-end="url(#arr-blue)" />

    <!-- Row 2 (Right to Left) -->
    <rect x="636" y="226" width="174" height="78" rx="8" fill="#faf5ff" stroke="#7e22ce" stroke-width="1.8" />
    <rect x="636" y="226" width="174" height="22" rx="8" fill="#7e22ce" />
    <text x="723" y="241" fill="#ffffff" font-size="10.5">5. Rapid Sand Filters</text>
    <text x="723" y="266" font-size="10.5" font-weight="600" fill="#0f172a">6 Working + 1 Standby</text>
    <text x="723" y="285" font-size="10" fill="#6b21a8">7.5 × 5.5 m (rf = 5 m/hr)</text>

    <line x1="636" y1="265" x2="596" y2="265" stroke="#0284c7" stroke-width="2.4" marker-end="url(#arr-blue)" />

    <rect x="424" y="226" width="166" height="78" rx="8" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8" />
    <rect x="424" y="226" width="166" height="22" rx="8" fill="#0f766e" />
    <text x="507" y="241" fill="#ffffff" font-size="10.5">6. Post-Chlorination</text>
    <text x="507" y="266" font-size="10.5" font-weight="600" fill="#0f172a">Contact Time = 30 min</text>
    <text x="507" y="285" font-size="10" fill="#0f766e">Free Residual ≥ 0.2 mg/L</text>

    <line x1="424" y1="265" x2="384" y2="265" stroke="#0f766e" stroke-width="2.4" marker-end="url(#arr-teal)" />

    <rect x="218" y="226" width="160" height="78" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="1.8" />
    <rect x="218" y="226" width="160" height="22" rx="8" fill="#15803d" />
    <text x="298" y="241" fill="#ffffff" font-size="10.5">7. Clear Water Sump</text>
    <text x="298" y="266" font-size="10.5" font-weight="600" fill="#0f172a">8-hr Storage (9200 m³)</text>
    <text x="298" y="285" font-size="10" fill="#166534">55 m × 42 m × 4.0 m</text>

    <line x1="218" y1="265" x2="178" y2="265" stroke="#0f766e" stroke-width="2.4" marker-end="url(#arr-teal)" />

    <rect x="28" y="226" width="144" height="78" rx="8" fill="#ecfdf5" stroke="#047857" stroke-width="1.8" />
    <rect x="28" y="226" width="144" height="22" rx="8" fill="#047857" />
    <text x="100" y="241" fill="#ffffff" font-size="10.5">8. Distribution Pumps</text>
    <text x="100" y="266" font-size="10.5" font-weight="600" fill="#0f172a">Elevated Service</text>
    <text x="100" y="285" font-size="10" fill="#065f46">Reservoirs → City</text>
  </g>

  <!-- Sludge & Backwash Loop -->
  <rect x="218" y="336" width="372" height="44" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.4" stroke-dasharray="5 3" />
  <text x="404" y="362" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">Sludge &amp; Backwash Loop: Sludge → Thickener → Drying Beds | Wash Recycled</text>
  <path d="M 810 124 L 826 124 L 826 364 L 596 364" fill="none" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-amber)" />
  <path d="M 723 304 L 723 348 L 596 348" fill="none" stroke="#7e22ce" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-purple)" />
"""
    return svg_wrap(840, 398, "Conventional Water Treatment Plant Flowchart (27.5 MLD Ujjain WTP)", body)


def build_desalination_irrigation_flowcharts() -> str:
    body = """
  <!-- SECTION (i) SEAWATER DESALINATION -->
  <rect x="24" y="54" width="792" height="168" rx="8" fill="#f8fafc" stroke="#0284c7" stroke-width="1.5" />
  <rect x="24" y="54" width="792" height="28" rx="8" fill="#0369a1" />
  <text x="40" y="73" font-size="12" font-weight="700" fill="#ffffff">(i) Seawater Desalination for Potable Supply (Raw TDS ≈ 35,000 mg/L → Treated TDS ≤ 500 mg/L)</text>

  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <text x="38" y="114" fill="#0f172a" text-anchor="start">Alt 1 (SWRO):</text>
    <text x="38" y="128" font-size="9" font-weight="600" fill="#475569" text-anchor="start">40–45% Recovery</text>
    <rect x="148" y="94" width="106" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="201" y="110" fill="#0369a1">Intake + Screen</text>
    <text x="201" y="123" font-size="9" font-weight="600" fill="#334155">NaOCl Shock</text>
    <line x1="254" y1="112" x2="274" y2="112" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="280" y="94" width="116" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="338" y="110" fill="#0369a1">DMF / UF + 5μm</text>
    <text x="338" y="123" font-size="9" font-weight="600" fill="#334155">SDI &lt; 3 Pretreat</text>
    <line x1="396" y1="112" x2="416" y2="112" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="422" y="94" width="112" height="36" rx="5" fill="#fee2e2" stroke="#be123c" stroke-width="1.5" />
    <text x="478" y="110" fill="#9f1239">HP Pump (60 bar)</text>
    <text x="478" y="123" font-size="9" font-weight="600" fill="#881337">+ Energy Recovery</text>
    <line x1="534" y1="112" x2="554" y2="112" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="560" y="94" width="118" height="36" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="619" y="110" fill="#6b21a8">SWRO Membranes</text>
    <text x="619" y="123" font-size="9" font-weight="600" fill="#581c87">99.5% Salt Reject</text>
    <line x1="619" y1="130" x2="619" y2="145" stroke="#be123c" stroke-width="1.4" stroke-dasharray="3 2" />
    <text x="619" y="155" font-size="9" font-weight="700" fill="#be123c">Brine Reject (65 g/L)</text>
    <line x1="678" y1="112" x2="698" y2="112" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="704" y="94" width="98" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="753" y="110" fill="#0f766e">Lime + Cl₂</text>
    <text x="753" y="123" font-size="9" font-weight="600" fill="#115e59">Remineralize</text>

    <text x="38" y="182" fill="#0f172a" text-anchor="start">Alt 2 (MSF):</text>
    <text x="38" y="196" font-size="9" font-weight="600" fill="#475569" text-anchor="start">Thermal Flash</text>
    <rect x="148" y="164" width="106" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="201" y="180" fill="#0369a1">Intake + Deaerator</text>
    <text x="201" y="193" font-size="9" font-weight="600" fill="#334155">O₂ &amp; CO₂ Strip</text>
    <line x1="254" y1="182" x2="274" y2="182" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="280" y="164" width="116" height="36" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="338" y="180" fill="#92400e">Brine Heater</text>
    <text x="338" y="193" font-size="9" font-weight="600" fill="#78350f">Steam (110 °C)</text>
    <line x1="396" y1="182" x2="416" y2="182" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />

    <rect x="422" y="164" width="132" height="36" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="488" y="180" fill="#92400e">Multi-Stage Flash</text>
    <text x="488" y="193" font-size="9" font-weight="600" fill="#78350f">20–30 Vacuum Stages</text>
    <line x1="554" y1="182" x2="574" y2="182" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="580" y="164" width="108" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="634" y="180" fill="#0369a1">Condenser</text>
    <text x="634" y="193" font-size="9" font-weight="600" fill="#334155">Distillate &lt;50 mg/L</text>
    <line x1="688" y1="182" x2="704" y2="182" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="710" y="164" width="92" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="756" y="180" fill="#0f766e">Potable Out</text>
    <text x="756" y="193" font-size="9" font-weight="600" fill="#115e59">Blend + Cl₂</text>
  </g>

  <!-- SECTION (ii) GROUNDWATER FOR IRRIGATION -->
  <rect x="24" y="234" width="792" height="168" rx="8" fill="#f8fafc" stroke="#15803d" stroke-width="1.5" />
  <rect x="24" y="234" width="792" height="28" rx="8" fill="#15803d" />
  <text x="40" y="253" font-size="12" font-weight="700" fill="#ffffff">(ii) Brackish Groundwater for Irrigation (Target EC &lt; 2250 μS/cm, SAR &lt; 10, Boron &lt; 1 mg/L)</text>

  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <text x="38" y="295" fill="#0f172a" text-anchor="start">Alt 1 (Gypsum):</text>
    <text x="38" y="309" font-size="9" font-weight="600" fill="#475569" text-anchor="start">High SAR Control</text>
    <rect x="148" y="276" width="108" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="202" y="292" fill="#0369a1">Tube Well Pump</text>
    <text x="202" y="305" font-size="9" font-weight="600" fill="#334155">Brackish Feed</text>
    <line x1="256" y1="294" x2="278" y2="294" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="284" y="276" width="114" height="36" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="341" y="292" fill="#92400e">Sand Separator</text>
    <text x="341" y="305" font-size="9" font-weight="600" fill="#78350f">Grit Hydrocyclone</text>
    <line x1="398" y1="294" x2="420" y2="294" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="426" y="276" width="128" height="36" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="490" y="292" fill="#166534">Gypsum Bed</text>
    <text x="490" y="305" font-size="9" font-weight="600" fill="#15803d">Adds Ca²⁺ (↓ SAR)</text>
    <line x1="554" y1="294" x2="576" y2="294" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="582" y="276" width="116" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="640" y="292" fill="#0f766e">Canal Blend</text>
    <text x="640" y="305" font-size="9" font-weight="600" fill="#115e59">Dilutes TDS/EC</text>
    <line x1="698" y1="294" x2="716" y2="294" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="722" y="276" width="80" height="36" rx="5" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5" />
    <text x="762" y="292" fill="#166534">Irrigation</text>
    <text x="762" y="305" font-size="9" font-weight="600" fill="#15803d">Furrow/Flood</text>

    <text x="38" y="359" fill="#0f172a" text-anchor="start">Alt 2 (BWRO):</text>
    <text x="38" y="373" font-size="9" font-weight="600" fill="#475569" text-anchor="start">High TDS &amp; Boron</text>
    <rect x="148" y="340" width="108" height="36" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="202" y="356" fill="#0369a1">Tube Well + MMF</text>
    <text x="202" y="369" font-size="9" font-weight="600" fill="#334155">Iron / Turbidity</text>
    <line x1="256" y1="358" x2="278" y2="358" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="284" y="340" width="114" height="36" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="341" y="356" fill="#6b21a8">Antiscalant + 5μm</text>
    <text x="341" y="369" font-size="9" font-weight="600" fill="#581c87">CaSO₄/SiO₂ Guard</text>
    <line x1="398" y1="358" x2="420" y2="358" stroke="#7e22ce" stroke-width="1.8" marker-end="url(#arr-purple)" />

    <rect x="426" y="340" width="128" height="36" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="490" y="356" fill="#6b21a8">LP BWRO (15 bar)</text>
    <text x="490" y="369" font-size="9" font-weight="600" fill="#581c87">75–85% Recovery</text>
    <line x1="554" y1="358" x2="576" y2="358" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="582" y="340" width="116" height="36" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="640" y="356" fill="#0f766e">Permeate Blend</text>
    <text x="640" y="369" font-size="9" font-weight="600" fill="#115e59">Bypass + Target EC</text>
    <line x1="698" y1="358" x2="716" y2="358" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="722" y="340" width="80" height="36" rx="5" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5" />
    <text x="762" y="356" fill="#166534">Drip Filter</text>
    <text x="762" y="369" font-size="9" font-weight="600" fill="#15803d">Micro-Irri.</text>
  </g>
"""
    return svg_wrap(840, 418, "Water Treatment Process Flow Diagrams — Seawater Desalination &amp; Irrigation Supply", body)


# ---------------------------------------------------------------------------
# UNIT 2 DIAGRAMS
# ---------------------------------------------------------------------------

def build_clariflocculator_section() -> str:
    body = f"""
  <!-- Outer Concrete Shell & Floor Hopper -->
  <path d="M 54 114 L 64 114 L 64 282 L 385 334 L 402 366 L 438 366 L 455 334 L 776 282 L 776 114 L 786 114 L 786 292 L 462 342 L 444 376 L 396 376 L 378 342 L 54 292 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 64 140 L 776 140 L 776 282 L 455 334 L 385 334 L 64 282 Z" fill="url(#water)" />
  <line x1="64" y1="140" x2="776" y2="140" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(155, 140)}

  <!-- Inner Concentric Flocculator Wall (Concrete Baffle Drum) -->
  <rect x="282" y="132" width="10" height="128" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
  <rect x="548" y="132" width="10" height="128" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
  <rect x="292" y="140" width="256" height="142" fill="#fef3c7" fill-opacity="0.28" />

  <!-- Motor Bridge -->
  <line x1="54" y1="106" x2="786" y2="106" stroke="#475569" stroke-width="3" />
  <rect x="380" y="74" width="80" height="26" rx="4" fill="#334155" stroke="#0f172a" stroke-width="1.5" />
  <text x="420" y="91" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Drive Motor</text>
  <rect x="408" y="146" width="24" height="185" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />

  <!-- Flocculator Paddles -->
  <g stroke="#92400e" stroke-width="2.4">
    <line x1="332" y1="168" x2="332" y2="246" />
    <line x1="358" y1="168" x2="358" y2="246" />
    <line x1="482" y1="168" x2="482" y2="246" />
    <line x1="508" y1="168" x2="508" y2="246" />
    <line x1="312" y1="207" x2="528" y2="207" stroke="#475569" stroke-width="1.6" />
  </g>
  <text x="345" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">Slow Paddles</text>
  <text x="495" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">tf = 30 min</text>

  <!-- Flow Paths -->
  <path d="M 225 404 L 420 404 L 420 356" fill="none" stroke="#0284c7" stroke-width="3.6" />
  <line x1="265" y1="404" x2="345" y2="404" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="215" y="408" text-anchor="end" font-size="11.5" font-weight="700" fill="#0369a1">Coagulated Influent</text>

  <path d="M 405 164 Q 360 220 287 272 Q 190 258 112 152" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />
  <path d="M 435 164 Q 480 220 553 272 Q 650 258 728 152" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />

  <!-- Peripheral Launders -->
  <rect x="64" y="140" width="32" height="24" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <rect x="744" y="140" width="32" height="24" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <text x="148" y="176" font-size="10.5" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="692" y="176" text-anchor="end" font-size="10.5" font-weight="700" fill="#0f766e">Effluent Launder</text>

  <!-- Clarifier Zone Labels -->
  <rect x="108" y="202" width="134" height="36" rx="4" fill="#ffffff" fill-opacity="0.86" />
  <text x="175" y="217" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Outer Clarifier Zone</text>
  <text x="175" y="232" text-anchor="middle" font-size="10" fill="#334155">(SOR = 35 m³/m²/d)</text>

  <rect x="598" y="202" width="134" height="36" rx="4" fill="#ffffff" fill-opacity="0.86" />
  <text x="665" y="217" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Outer Clarifier Zone</text>
  <text x="665" y="232" text-anchor="middle" font-size="10" fill="#334155">(tc = 2.5 hr, SWD = 3.5 m)</text>

  <!-- Scraper Truss & Central Hopper -->
  <polygon points="385,334 402,366 438,366 455,334" fill="url(#sludge)" stroke="#92400e" stroke-width="1.5" />
  <line x1="95" y1="280" x2="390" y2="330" stroke="#78350f" stroke-width="2.2" />
  <line x1="745" y1="280" x2="450" y2="330" stroke="#78350f" stroke-width="2.2" />
  <path d="M 420 376 L 420 408 L 570 408" fill="none" stroke="#78350f" stroke-width="3" marker-end="url(#arr-amber)" />
  <text x="578" y="412" font-size="11" font-weight="700" fill="#78350f">Alum Sludge Withdrawal</text>

  <!-- Dimensions Df & Do -->
  <line x1="285" y1="60" x2="555" y2="60" stroke="#92400e" stroke-width="1.5" marker-start="url(#arr-amber)" marker-end="url(#arr-amber)" />
  <rect x="372" y="51" width="96" height="16" fill="#ffffff" />
  <text x="420" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">Df = 11.0 m</text>

  <line x1="54" y1="436" x2="786" y2="436" stroke="#0f172a" stroke-width="1.5" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="346" y="426" width="148" height="18" fill="#ffffff" />
  <text x="420" y="439" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Outer Diameter Do = 25.0 m</text>
"""
    return svg_wrap(840, 456, "Circular Clariflocculator — Concentric Flocculation &amp; Clarification Zones", body)


def build_tapered_flocculation() -> str:
    body = f"""
  <!-- Concrete Outer Walls -->
  <path d="M 65 124 L 75 124 L 75 288 L 745 288 L 745 124 L 755 124 L 755 298 L 65 298 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="75" y="148" width="670" height="140" fill="url(#water)" />
  <line x1="75" y1="148" x2="745" y2="148" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(132, 148)}

  <!-- Concrete Baffle Walls (Underflow / Overflow) -->
  <rect x="294" y="124" width="10" height="130" fill="url(#conc)" stroke="#0f172a" stroke-width="1.5" />
  <rect x="518" y="160" width="10" height="128" fill="url(#conc)" stroke="#0f172a" stroke-width="1.5" />

  <!-- Three Paddles (Fast -> Medium -> Gentle) -->
  <g stroke="#0f172a" stroke-width="1.8">
    <rect x="164" y="84" width="46" height="24" rx="4" fill="#be123c" />
    <text x="187" y="100" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">High</text>
    <line x1="187" y1="108" x2="187" y2="262" />
    <rect x="132" y="180" width="110" height="58" fill="none" stroke="#be123c" stroke-width="2" />
    <line x1="132" y1="209" x2="242" y2="209" stroke="#be123c" stroke-width="1.6" />

    <rect x="389" y="84" width="46" height="24" rx="4" fill="#b45309" />
    <text x="412" y="100" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Med</text>
    <line x1="412" y1="108" x2="412" y2="262" />
    <rect x="357" y="180" width="110" height="58" fill="none" stroke="#b45309" stroke-width="2" />

    <rect x="614" y="84" width="46" height="24" rx="4" fill="#0f766e" />
    <text x="637" y="100" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Slow</text>
    <line x1="637" y1="108" x2="637" y2="262" />
    <rect x="582" y="180" width="110" height="58" fill="none" stroke="#0f766e" stroke-width="2" />
  </g>

  <!-- Progressive Floc Particle Growth -->
  <g fill="#78350f">
    <circle cx="106" cy="202" r="2" /><circle cx="115" cy="226" r="2" /><circle cx="104" cy="250" r="2" />
    <circle cx="326" cy="200" r="4.5" /><circle cx="338" cy="242" r="4.5" /><circle cx="485" cy="214" r="5" />
    <circle cx="556" cy="198" r="7.5" /><circle cx="716" cy="232" r="8" /><circle cx="704" cy="192" r="7" />
  </g>

  <!-- Inlet / Outlet -->
  <rect x="20" y="188" width="45" height="16" fill="#bae6fd" stroke="#0f172a" stroke-width="1.4" />
  <line x1="25" y1="196" x2="60" y2="196" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="42" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Flash Mix</text>

  <rect x="755" y="188" width="52" height="16" fill="#ccfbf1" stroke="#0f172a" stroke-width="1.4" />
  <line x1="758" y1="196" x2="800" y2="196" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="782" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e">To Clarifier</text>

  <!-- Stage Cards Below -->
  <g font-size="11" font-weight="700" text-anchor="middle">
    <rect x="76" y="310" width="214" height="58" rx="6" fill="#fef2f2" stroke="#fecdd3" stroke-width="1.4" />
    <text x="183" y="330" fill="#be123c">Stage 1: G₁ = 50–70 s⁻¹</text>
    <text x="183" y="348" font-size="10.5" font-weight="500" fill="#334155">Rapid collision of micro-flocs</text>

    <rect x="304" y="310" width="214" height="58" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.4" />
    <text x="411" y="330" fill="#b45309">Stage 2: G₂ = 30–45 s⁻¹</text>
    <text x="411" y="348" font-size="10.5" font-weight="500" fill="#334155">Medium floc agglomeration</text>

    <rect x="532" y="310" width="214" height="58" rx="6" fill="#f0fdfa" stroke="#99f6e4" stroke-width="1.4" />
    <text x="639" y="330" fill="#0f766e">Stage 3: G₃ = 15–25 s⁻¹</text>
    <text x="639" y="348" font-size="10.5" font-weight="500" fill="#334155">Large dense flocs (no shear)</text>
  </g>
"""
    return svg_wrap(840, 384, "Three-Stage Tapered Flocculation Basin (Stepped Velocity Gradient G₁ &gt; G₂ &gt; G₃)", body)


def build_slow_vs_rapid_sand_filter() -> str:
    body = f"""
  <!-- LEFT: SLOW SAND FILTER (SSF) -->
  <text x="210" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0369a1">(a) Slow Sand Filter (100–200 L/m²/hr)</text>
  <!-- Concrete Tank Walls -->
  <rect x="50" y="82" width="320" height="298" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="60" y="82" width="300" height="288" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" />
  <!-- Supernatant Water (1.0 m) -->
  <rect x="60" y="106" width="300" height="72" fill="url(#water)" />
  <line x1="60" y1="106" x2="360" y2="106" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(110, 106)}
  <text x="215" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Supernatant Water (1.0–1.2 m)</text>
  <!-- Schmutzdecke -->
  <rect x="60" y="178" width="300" height="10" fill="#65a30d" />
  <text x="210" y="173" text-anchor="middle" font-size="10" font-weight="700" fill="#365314">Schmutzdecke (Biological Mat 1–2 cm)</text>
  <!-- Fine Sand Bed -->
  <rect x="60" y="188" width="300" height="98" fill="url(#sand)" stroke="#92400e" stroke-width="1.2" />
  <rect x="108" y="218" width="204" height="40" rx="4" fill="#ffffff" fill-opacity="0.82" />
  <text x="210" y="234" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">Fine Filter Sand (0.9–1.1 m)</text>
  <text x="210" y="250" text-anchor="middle" font-size="10" fill="#92400e">d₁₀ = 0.2–0.3 mm, Cu = 2.0–3.0</text>
  <!-- Graded Gravel -->
  <rect x="60" y="286" width="300" height="44" fill="url(#gravel)" stroke="#475569" stroke-width="1.2" />
  <rect x="115" y="299" width="190" height="18" rx="3" fill="#ffffff" fill-opacity="0.85" />
  <text x="210" y="312" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Graded Gravel (0.3–0.45 m)</text>
  <!-- Open-Jointed Underdrains -->
  <rect x="60" y="330" width="300" height="40" fill="#e2e8f0" />
  <circle cx="115" cy="350" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <circle cx="210" cy="350" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <circle cx="305" cy="350" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" />
  <text x="210" y="398" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Open-Jointed Tile Underdrains → Filtrate</text>
  <!-- Raw Inlet -->
  <line x1="16" y1="126" x2="54" y2="126" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="14" y="116" font-size="9.5" font-weight="700" fill="#0369a1">Plain Settled</text>

  <!-- Divider -->
  <line x1="415" y1="52" x2="415" y2="410" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: RAPID SAND FILTER (RSF) -->
  <text x="630" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#6b21a8">(b) Rapid Sand Gravity Filter (4800–6000 L/m²/hr)</text>
  <rect x="460" y="82" width="325" height="298" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="470" y="82" width="305" height="288" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" />
  <!-- Supernatant Water -->
  <rect x="470" y="106" width="305" height="88" fill="url(#water)" />
  <line x1="470" y1="106" x2="775" y2="106" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(622, 106)}
  <!-- Wash-water Troughs -->
  <path d="M 522 120 L 522 144 L 554 144 L 554 120" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 692 120 L 692 144 L 724 144 L 724 120" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" />
  <rect x="562" y="122" width="122" height="18" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="623" y="135" text-anchor="middle" font-size="10" font-weight="700" fill="#6b21a8">Wash-Water Troughs</text>
  <text x="623" y="176" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Water Head (1.0–1.5 m)</text>
  <!-- Coarse Uniform Sand -->
  <rect x="470" y="194" width="305" height="84" fill="url(#sand)" stroke="#92400e" stroke-width="1.2" />
  <rect x="525" y="216" width="196" height="40" rx="4" fill="#ffffff" fill-opacity="0.84" />
  <text x="623" y="232" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">Coarse Sand (0.60–0.75 m)</text>
  <text x="623" y="248" text-anchor="middle" font-size="10" fill="#92400e">d₁₀ = 0.45–0.55 mm, Cu = 1.3–1.7</text>
  <!-- Graded Gravel -->
  <rect x="470" y="278" width="305" height="50" fill="url(#gravel)" stroke="#475569" stroke-width="1.2" />
  <rect x="528" y="294" width="190" height="18" rx="3" fill="#ffffff" fill-opacity="0.86" />
  <text x="623" y="307" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Graded Gravel (0.45 m, 2–50 mm)</text>
  <!-- Perforated Laterals & Manifold -->
  <rect x="470" y="328" width="305" height="42" fill="#e2e8f0" />
  <rect x="600" y="334" width="46" height="30" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6" />
  <line x1="485" y1="349" x2="600" y2="349" stroke="#0f172a" stroke-width="3.2" />
  <line x1="646" y1="349" x2="760" y2="349" stroke="#0f172a" stroke-width="3.2" />
  <text x="623" y="398" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Manifold + Perforated Laterals (Backwash ↑ / Filtrate ↓)</text>
  <!-- Coagulated Inlet & Backwash Up Arrow -->
  <line x1="430" y1="126" x2="464" y2="126" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <line x1="496" y1="346" x2="496" y2="210" stroke="#7e22ce" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#arr-purple)" />
  <text x="502" y="272" font-size="9.5" font-weight="700" fill="#6b21a8">Backwash ↑</text>
"""
    return svg_wrap(840, 416, "Slow Sand Filter vs Rapid Sand Gravity Filter — Labelled Cross-Sections", body)


def build_multimedia_filter() -> str:
    body = """
  <!-- LEFT: Single-Media RSF -->
  <text x="200" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#be123c">(a) Single-Media Sand Filter (Surface Blinding)</text>
  <rect x="70" y="82" width="260" height="274" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="78" y="82" width="244" height="264" fill="#ffffff" stroke="#0f172a" stroke-width="1.2" />
  <rect x="78" y="84" width="244" height="46" fill="url(#water)" />
  <line x1="78" y1="100" x2="322" y2="100" stroke="#0284c7" stroke-width="1.8" />
  <rect x="78" y="130" width="244" height="172" fill="url(#sand)" />
  <rect x="78" y="130" width="244" height="14" fill="#92400e" />
  <text x="200" y="118" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Dense Floc Cake at Top</text>
  <rect x="92" y="196" width="216" height="44" rx="4" fill="#ffffff" fill-opacity="0.86" />
  <text x="200" y="214" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">Fine Grains on Top (Stratified)</text>
  <text x="200" y="231" text-anchor="middle" font-size="10" fill="#92400e">Lower bed unused → short filter runs</text>
  <rect x="78" y="302" width="244" height="44" fill="url(#gravel)" />
  <rect x="115" y="315" width="170" height="18" rx="3" fill="#ffffff" fill-opacity="0.85" />
  <text x="200" y="328" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Gravel + Underdrains</text>

  <line x1="415" y1="52" x2="415" y2="390" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: Multi-Media Filter -->
  <text x="625" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f766e">(b) Multi-Media Filter (Coarse-to-Fine Depth Storage)</text>
  <rect x="460" y="82" width="260" height="274" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="468" y="82" width="244" height="264" fill="#ffffff" stroke="#0f172a" stroke-width="1.2" />
  <rect x="468" y="84" width="244" height="46" fill="url(#water)" />
  <line x1="468" y1="100" x2="712" y2="100" stroke="#0284c7" stroke-width="1.8" />

  <!-- Layer 1: Anthracite -->
  <rect x="468" y="130" width="244" height="72" fill="url(#anthracite)" />
  <rect x="480" y="146" width="220" height="40" rx="4" fill="#ffffff" fill-opacity="0.88" />
  <text x="590" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#1e293b">1. Coarse Anthracite (0.45 m)</text>
  <text x="590" y="178" text-anchor="middle" font-size="10" fill="#334155">d ≈ 1.0–1.5 mm, Gs = 1.5 (Large flocs)</text>

  <!-- Layer 2: Silica Sand -->
  <rect x="468" y="202" width="244" height="58" fill="url(#sand)" />
  <rect x="480" y="212" width="220" height="38" rx="4" fill="#ffffff" fill-opacity="0.86" />
  <text x="590" y="227" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">2. Medium Silica Sand (0.25 m)</text>
  <text x="590" y="243" text-anchor="middle" font-size="10" fill="#92400e">d ≈ 0.50 mm, Gs = 2.65</text>

  <!-- Layer 3: Garnet -->
  <rect x="468" y="260" width="244" height="42" fill="#fecdd3" />
  <text x="590" y="278" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9f1239">3. Fine Garnet / Ilmenite (0.10 m)</text>
  <text x="590" y="294" text-anchor="middle" font-size="9.5" fill="#881337">d ≈ 0.25 mm, Gs = 4.0 (Polishing)</text>

  <rect x="468" y="302" width="244" height="44" fill="url(#gravel)" />
  <rect x="502" y="315" width="176" height="18" rx="3" fill="#ffffff" fill-opacity="0.86" />
  <text x="590" y="328" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">Gravel + Air-Scour Drains</text>

  <line x1="730" y1="138" x2="730" y2="298" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="740" y="205" font-size="11" font-weight="700" fill="#0f766e">Coarse</text>
  <text x="740" y="221" font-size="11" font-weight="700" fill="#0f766e">to Fine</text>
  <text x="740" y="237" font-size="11" font-weight="700" fill="#0f766e">In-Depth</text>
  <text x="740" y="253" font-size="11" font-weight="700" fill="#0f766e">Storage</text>

  <text x="420" y="384" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Result: 2–3× Higher Filtration Rate (150–250 L/m²/min) &amp; 2–3× Longer Runs Without Surface Blinding</text>
"""
    return svg_wrap(840, 402, "Multi-Media Filtration Bed Stratification vs Single-Media Filter", body)


def build_jar_test_coagulation() -> str:
    body = """
  <!-- LEFT: 6-Paddle Gang Stirrer Jar Test -->
  <text x="235" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Laboratory 6-Jar Gang Stirrer Apparatus</text>
  <rect x="48" y="86" width="376" height="22" rx="4" fill="#334155" />
  <text x="236" y="101" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Variable-Speed Motor (100 rpm 1 min → 25 rpm 20 min)</text>

  <!-- 6 Beakers showing turbidity/floc settling -->
  <g>
    <rect x="52" y="146" width="52" height="106" rx="3" fill="#fef3c7" stroke="#0f172a" stroke-width="1.6" />
    <rect x="114" y="146" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="176" y="146" width="52" height="106" rx="3" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="238" y="146" width="52" height="106" rx="3" fill="url(#treated)" stroke="#0f766e" stroke-width="2.2" />
    <rect x="239" y="238" width="50" height="13" fill="url(#sludge)" />
    <rect x="300" y="146" width="52" height="106" rx="3" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6" />
    <rect x="362" y="146" width="52" height="106" rx="3" fill="#fef3c7" stroke="#0f172a" stroke-width="1.6" />
  </g>
  <g stroke="#475569" stroke-width="1.6">
    <line x1="78" y1="108" x2="78" y2="230" /><line x1="66" y1="224" x2="90" y2="224" />
    <line x1="140" y1="108" x2="140" y2="230" /><line x1="128" y1="224" x2="152" y2="224" />
    <line x1="202" y1="108" x2="202" y2="230" /><line x1="190" y1="224" x2="214" y2="224" />
    <line x1="264" y1="108" x2="264" y2="230" /><line x1="252" y1="224" x2="276" y2="224" />
    <line x1="326" y1="108" x2="326" y2="230" /><line x1="314" y1="224" x2="338" y2="224" />
    <line x1="388" y1="108" x2="388" y2="230" /><line x1="376" y1="224" x2="400" y2="224" />
  </g>
  <g font-size="10.5" font-weight="700" text-anchor="middle" fill="#0f172a">
    <text x="78" y="272">10</text>
    <text x="140" y="272">20</text>
    <text x="202" y="272">30</text>
    <text x="264" y="272" fill="#0f766e">40 ★</text>
    <text x="326" y="272">50</text>
    <text x="388" y="272">60</text>
    <text x="235" y="294" fill="#475569">Alum Dose (mg/L) + 30 min Quiescent Settling</text>
  </g>

  <line x1="445" y1="52" x2="445" y2="338" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: Gridded Residual Turbidity Curve -->
  <text x="640" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Optimum Coagulant Dose Curve</text>
  <g stroke="#f1f5f9" stroke-width="1">
    <line x1="495" y1="130" x2="780" y2="130" />
    <line x1="495" y1="182" x2="780" y2="182" />
    <line x1="495" y1="234" x2="780" y2="234" />
    <line x1="560" y1="90" x2="560" y2="288" />
    <line x1="654" y1="90" x2="654" y2="288" />
    <line x1="740" y1="90" x2="740" y2="288" />
  </g>
  <line x1="495" y1="88" x2="495" y2="288" stroke="#0f172a" stroke-width="2" />
  <line x1="488" y1="288" x2="792" y2="288" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />
  <text x="470" y="190" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a" transform="rotate(-90 470 190)">Residual Turbidity (NTU)</text>
  <text x="645" y="312" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Alum Dose (mg/L)</text>

  <path d="M 515 116 Q 575 135 612 208 Q 642 264 665 256 Q 715 245 772 202" fill="none" stroke="#0284c7" stroke-width="2.8" />
  <line x1="654" y1="258" x2="654" y2="288" stroke="#0f766e" stroke-width="2" stroke-dasharray="5 3" />
  <circle cx="654" cy="258" r="5" fill="#0f766e" />
  <text x="654" y="330" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Optimum Dose (40 mg/L)</text>
  <text x="725" y="184" text-anchor="middle" font-size="10.5" font-weight="600" fill="#be123c">Restabilization</text>
  <text x="725" y="198" text-anchor="middle" font-size="10.5" font-weight="600" fill="#be123c">(Overdose)</text>
"""
    return svg_wrap(840, 352, "Jar Test Apparatus &amp; Optimum Coagulant Dose Curve", body)


# ---------------------------------------------------------------------------
# UNIT 3 DIAGRAMS
# ---------------------------------------------------------------------------

def build_breakpoint_chlorination_curve() -> str:
    body = """
  <!-- Shaded 4 Zones -->
  <rect x="95" y="64" width="110" height="296" fill="#fef2f2" fill-opacity="0.6" />
  <rect x="205" y="64" width="175" height="296" fill="#fffbeb" fill-opacity="0.6" />
  <rect x="380" y="64" width="150" height="296" fill="#f3e8ff" fill-opacity="0.52" />
  <rect x="530" y="64" width="235" height="296" fill="#f0fdfa" fill-opacity="0.6" />

  <!-- Subtle Horizontal Gridlines -->
  <g stroke="#e2e8f0" stroke-width="0.9">
    <line x1="95" y1="120" x2="765" y2="120" />
    <line x1="95" y1="184" x2="765" y2="184" />
    <line x1="95" y1="248" x2="765" y2="248" />
    <line x1="95" y1="304" x2="765" y2="304" />
  </g>

  <!-- Axes -->
  <line x1="95" y1="60" x2="95" y2="368" stroke="#0f172a" stroke-width="2" />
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
    <text x="342" y="172" font-size="10.5" fill="#92400e">Hump (~5:1)</text>

    <text x="455" y="84" fill="#6b21a8">Zone III</text>
    <text x="455" y="100" font-size="10.5" font-weight="600" fill="#581c87">Chloramine Oxidation</text>
    <text x="455" y="236" font-size="10" fill="#6b21a8">→ N₂↑ + NCl₃</text>

    <text x="648" y="84" fill="#0f766e">Zone IV (45° Slope)</text>
    <text x="648" y="100" font-size="10.5" font-weight="600" fill="#115e59">Free Available Chlorine</text>
    <text x="650" y="176" font-size="11" fill="#0f766e" transform="rotate(-43 650 176)">HOCl + OCl⁻ (Free Residual)</text>
  </g>
  <rect x="485" y="366" width="90" height="20" rx="4" fill="#7e22ce" />
  <text x="530" y="380" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Breakpoint Dose</text>

  <!-- Summary Chemistry Footer -->
  <rect x="52" y="420" width="718" height="30" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3" />
  <text x="411" y="439" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Key Equations: NH₃ + HOCl → NH₂Cl (5:1) → NHCl₂ + NCl₃ → N₂↑ (at Breakpoint ~7.6–10:1) → Free Residual ≥ 0.2 mg/L</text>
"""
    return svg_wrap(820, 462, "Breakpoint Chlorination Curve — Four Zones &amp; Reaction Chemistry", body)


def build_chlorine_ph_speciation() -> str:
    body = """
  <!-- Optimal pH Band 6.5 to 7.5 -->
  <rect x="355" y="76" width="84" height="274" fill="#ccfbf1" fill-opacity="0.65" />
  <text x="397" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Optimum</text>
  <text x="397" y="110" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">pH 6.5–7.5</text>

  <!-- Gridlines -->
  <g stroke="#e2e8f0" stroke-width="0.9">
    <line x1="115" y1="90" x2="715" y2="90" />
    <line x1="115" y1="155" x2="715" y2="155" />
    <line x1="115" y1="220" x2="715" y2="220" stroke="#94a3b8" stroke-dasharray="5 4" />
    <line x1="115" y1="285" x2="715" y2="285" />
    <line x1="200" y1="76" x2="200" y2="350" />
    <line x1="286" y1="76" x2="286" y2="350" />
    <line x1="458" y1="76" x2="458" y2="350" />
    <line x1="543" y1="76" x2="543" y2="350" />
    <line x1="629" y1="76" x2="629" y2="350" />
  </g>

  <line x1="115" y1="76" x2="115" y2="358" stroke="#0f172a" stroke-width="2" />
  <line x1="108" y1="350" x2="735" y2="350" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />

  <g font-size="11" fill="#475569" text-anchor="end">
    <text x="104" y="94">100%</text>
    <text x="104" y="159">75%</text>
    <text x="104" y="224">50%</text>
    <text x="104" y="289">25%</text>
    <text x="104" y="354">0%</text>
  </g>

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

  <path d="M 115 90 L 200 92 C 286 96 340 120 418 220 C 495 318 545 344 629 349 L 715 350" fill="none" stroke="#0f766e" stroke-width="3.2" />
  <rect x="132" y="114" width="166" height="22" rx="4" fill="#ffffff" fill-opacity="0.92" />
  <text x="215" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">HOCl (Potent: 80–100×)</text>

  <path d="M 115 350 L 200 348 C 286 344 340 320 418 220 C 495 122 545 96 629 91 L 715 90" fill="none" stroke="#be123c" stroke-width="3.2" />
  <rect x="556" y="114" width="118" height="22" rx="4" fill="#ffffff" fill-opacity="0.92" />
  <text x="615" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#be123c">OCl⁻ (Weak)</text>

  <circle cx="418" cy="220" r="5" fill="#0f172a" />
  <line x1="418" y1="220" x2="418" y2="350" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3" />
  <text x="430" y="213" font-size="11.5" font-weight="700" fill="#0f172a">pKa = 7.54 (50% / 50%)</text>

  <!-- Summary Strip -->
  <rect x="75" y="406" width="665" height="30" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3" />
  <text x="408" y="425" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Cl₂ + H₂O ⇌ HOCl + HCl (pH &gt; 4)  |  At pH 7.0: ~78% HOCl  |  At pH 8.5: ~90% OCl⁻ (Slow Kill)</text>
"""
    return svg_wrap(800, 448, "pH vs Available Chlorine Speciation (HOCl ⇌ H⁺ + OCl⁻ at 20 °C)", body)


def build_gravity_feed_chlorinator() -> str:
    body = f"""
  <!-- Solution Tank (FRP / Concrete) -->
  <rect x="60" y="98" width="200" height="162" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="68" y="98" width="184" height="154" fill="url(#water)" stroke="#0f172a" stroke-width="1.3" />
  <rect x="68" y="98" width="184" height="26" fill="#ffffff" />
  <line x1="68" y1="124" x2="252" y2="124" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(102, 124)}

  <!-- Mechanical Stirrer -->
  <rect x="140" y="68" width="40" height="22" rx="3" fill="#334155" />
  <line x1="160" y1="90" x2="160" y2="230" stroke="#0f172a" stroke-width="2.5" />
  <line x1="125" y1="222" x2="195" y2="222" stroke="#0f172a" stroke-width="3" />
  <text x="160" y="156" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">NaOCl / Bleaching</text>
  <text x="160" y="172" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Solution Tank</text>

  <!-- Pipe to Float Chamber -->
  <path d="M 260 230 L 346 230 L 346 180" fill="none" stroke="#0f172a" stroke-width="3" />
  <line x1="275" y1="230" x2="325" y2="230" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />

  <!-- Constant-Head Float Chamber -->
  <rect x="346" y="126" width="166" height="134" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="353" y="126" width="152" height="126" fill="url(#treated)" stroke="#0f172a" stroke-width="1.3" />
  <rect x="353" y="126" width="152" height="32" fill="#ffffff" />
  <line x1="353" y1="158" x2="505" y2="158" stroke="#0f766e" stroke-width="2.2" />
  {water_level_marker(380, 158)}
  <circle cx="428" cy="158" r="13" fill="#fde68a" stroke="#b45309" stroke-width="1.8" />
  <line x1="358" y1="180" x2="416" y2="162" stroke="#334155" stroke-width="2" />
  <text x="429" y="204" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Constant-Head</text>
  <text x="429" y="220" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Float Chamber</text>

  <!-- Constant Head h Dimension -->
  <line x1="530" y1="158" x2="530" y2="230" stroke="#be123c" stroke-width="1.6" marker-start="url(#arr-red)" marker-end="url(#arr-red)" />
  <text x="539" y="198" font-size="11.5" font-weight="700" fill="#be123c">Constant Head h</text>

  <!-- Orifice / Calibrated Needle Valve -->
  <path d="M 512 230 L 644 230 L 644 294" fill="none" stroke="#0f766e" stroke-width="3" marker-end="url(#arr-teal)" />
  <polygon points="566,220 586,230 566,240" fill="#be123c" />
  <polygon points="606,220 586,230 606,240" fill="#be123c" />
  <text x="586" y="212" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9f1239">Needle Valve</text>
  <text x="586" y="262" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Qc = Cd · a · √(2gh)</text>

  <!-- Clear Water Sump Below -->
  <rect x="546" y="298" width="228" height="78" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="554" y="298" width="212" height="70" fill="url(#water)" stroke="#0f172a" stroke-width="1.2" />
  <line x1="554" y1="316" x2="766" y2="316" stroke="#0284c7" stroke-width="2" />
  <text x="660" y="344" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Clear Water Sump Inlet</text>
  <text x="660" y="360" text-anchor="middle" font-size="10" fill="#334155">(30 min contact time)</text>
"""
    return svg_wrap(820, 396, "Gravity Feed (Constant-Head Solution) Chlorinator Schematic", body)


# ---------------------------------------------------------------------------
# UNIT 4 DIAGRAMS
# ---------------------------------------------------------------------------

def build_wastewater_bar_screen() -> str:
    body = f"""
  <!-- (a) PLAN VIEW -->
  <text x="420" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Plan View — Main Bar Screen Chamber &amp; Gated Overflow Bypass</text>
  <path d="M 65 135 L 155 135 L 220 100 L 585 100 L 650 135 L 760 135 L 760 175 L 650 175 L 585 210 L 220 210 L 155 175 L 65 175 Z" fill="url(#water)" stroke="#0f172a" stroke-width="2" />
  <path d="M 190 100 L 235 66 L 570 66 L 615 100" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8" />
  <line x1="235" y1="100" x2="570" y2="100" stroke="#0f172a" stroke-width="2.2" />
  <line x1="270" y1="68" x2="270" y2="98" stroke="#be123c" stroke-width="3.5" />
  <line x1="535" y1="68" x2="535" y2="98" stroke="#be123c" stroke-width="3.5" />
  <text x="402" y="88" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9f1239">Overflow Bypass Channel (Sluice Gates Closed Normally)</text>

  <g stroke="#1e293b" stroke-width="2">
    <line x1="392" y1="104" x2="392" y2="206" />
    <line x1="402" y1="104" x2="402" y2="206" />
    <line x1="412" y1="104" x2="412" y2="206" />
  </g>
  <line x1="80" y1="155" x2="155" y2="155" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <line x1="655" y1="155" x2="735" y2="155" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <rect x="255" y="144" width="126" height="18" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="318" y="157" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">va = 0.3–0.6 m/s</text>
  <rect x="424" y="144" width="144" height="18" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="496" y="157" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Spacing b = 20–50 mm</text>
  <text x="188" y="226" text-anchor="middle" font-size="10" font-weight="600" fill="#475569">1:4 Flare</text>

  <!-- (b) LONGITUDINAL SECTION -->
  <text x="420" y="254" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Longitudinal Section (Inclined Rack at θ = 30°–45° &amp; Drainage Platform)</text>
  <rect x="90" y="272" width="645" height="128" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="98" y="272" width="629" height="120" fill="#ffffff" stroke="#0f172a" stroke-width="1.2" />
  <rect x="98" y="312" width="284" height="80" fill="url(#water)" />
  <rect x="382" y="326" width="345" height="66" fill="url(#treated)" />
  <line x1="98" y1="312" x2="382" y2="312" stroke="#0284c7" stroke-width="2" />
  <line x1="382" y1="326" x2="727" y2="326" stroke="#0f766e" stroke-width="2" />
  {water_level_marker(150, 312)}

  <line x1="455" y1="312" x2="455" y2="326" stroke="#be123c" stroke-width="1.6" />
  <text x="464" y="322" font-size="10.5" font-weight="700" fill="#be123c">hL ≤ 0.15 m (clean)</text>

  <line x1="340" y1="392" x2="435" y2="286" stroke="#0f172a" stroke-width="4.5" />
  <rect x="435" y="286" width="112" height="10" fill="url(#conc)" stroke="#0f172a" stroke-width="1.4" />
  <text x="495" y="280" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">Perforated Drainage Apron</text>
  <path d="M 380 392 A 40 40 0 0 0 367 362" fill="none" stroke="#b45309" stroke-width="1.6" />
  <text x="392" y="380" font-size="10.5" font-weight="700" fill="#b45309">θ = 30°–45°</text>
  <line x1="125" y1="354" x2="295" y2="354" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="560" y1="360" x2="705" y2="360" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />

  <!-- Kirschmer Headloss Formula Callout -->
  <rect x="90" y="408" width="645" height="28" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3" />
  <text x="412" y="426" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">Kirschmer Headloss: hL = β · (w/b)^(4/3) · hv · sinθ  |  Clean hL ≤ 0.15 m  |  50% Clogged Max hL ≈ 0.30–0.60 m</text>
"""
    return svg_wrap(840, 446, "Wastewater Hand-Cleaned Bar Screen — Plan &amp; Longitudinal Section", body)


def build_grit_chamber_parshall_flume() -> str:
    body = f"""
  <text x="315" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Horizontal-Flow Grit Channel &amp; Parshall Flume Control</text>
  <path d="M 45 126 L 45 256 L 345 256 L 345 232 L 480 232 L 505 268 L 575 268 L 575 288 L 45 288 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="75" y="232" width="270" height="24" fill="url(#sludge)" stroke="#92400e" stroke-width="1.4" />
  <text x="210" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Grit Storage Zone (0.3 m)</text>

  <path d="M 45 138 L 355 138 Q 415 142 465 178 L 575 198 L 575 268 L 505 268 L 480 232 L 45 232 Z" fill="url(#water)" />
  <path d="M 45 138 L 355 138 Q 415 142 465 178 L 575 198" fill="none" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(88, 138)}

  <line x1="65" y1="162" x2="310" y2="162" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="190" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Constant vh = 0.25–0.30 m/s</text>
  <line x1="85" y1="142" x2="320" y2="230" stroke="#be123c" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#arr-red)" />
  <rect x="108" y="191" width="144" height="17" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="180" y="203" text-anchor="middle" font-size="10" font-weight="700" fill="#be123c">Grit Trajectory (d ≥ 0.15 mm)</text>

  <line x1="345" y1="120" x2="345" y2="232" stroke="#334155" stroke-width="1.4" stroke-dasharray="4 3" />
  <line x1="480" y1="120" x2="480" y2="232" stroke="#334155" stroke-width="1.4" stroke-dasharray="4 3" />
  <text x="415" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#6b21a8">Parshall Flume (Throat W)</text>
  <line x1="365" y1="138" x2="365" y2="232" stroke="#6b21a8" stroke-width="1.5" marker-start="url(#arr-purple)" marker-end="url(#arr-purple)" />
  <text x="373" y="185" font-size="10.5" font-weight="700" fill="#6b21a8">Ha</text>
  <text x="345" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Step Z (D = 1.1Ha − Z)</text>

  <!-- Plan Strip Below -->
  <text x="315" y="314" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">Plan View of Grit Channel + Parshall Flume</text>
  <path d="M 45 332 L 345 332 L 395 348 L 445 348 L 495 332 L 575 332 L 575 394 L 495 394 L 445 378 L 395 378 L 345 394 L 45 394 Z" fill="url(#water)" stroke="#0f172a" stroke-width="1.8" />
  <line x1="420" y1="348" x2="420" y2="378" stroke="#be123c" stroke-width="2" marker-start="url(#arr-red)" marker-end="url(#arr-red)" />
  <text x="420" y="408" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be123c">Throat Width W</text>
  <text x="195" y="368" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Rectangular Channel (Width B, Length L)</text>

  <!-- RIGHT PANEL: Sutro Weir -->
  <line x1="598" y1="52" x2="598" y2="412" stroke="#e2e8f0" stroke-width="1.3" />
  <text x="718" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#0f766e">(b) Sutro Weir</text>
  <rect x="625" y="96" width="186" height="190" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 645 270 L 791 270 L 791 232 C 745 230 732 162 728 118 L 708 118 C 704 162 691 230 645 232 Z" fill="url(#water)" stroke="#0f172a" stroke-width="1.8" />
  <line x1="645" y1="232" x2="791" y2="232" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4 3" />
  <text x="718" y="256" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Base b × a</text>
  <rect x="614" y="298" width="208" height="96" rx="6" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.3" />
  <text x="718" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">x = b(1 − (2/π)tan⁻¹√(y/a))</text>
  <text x="718" y="335" text-anchor="middle" font-size="10.5" font-weight="600" fill="#334155">Q ∝ h → Constant vh</text>
  <line x1="628" y1="348" x2="808" y2="348" stroke="#cbd5e1" stroke-width="1" />
  <text x="718" y="366" text-anchor="middle" font-size="10" font-weight="700" fill="#6b21a8">Parshall: Q = C·W·Haⁿ</text>
  <text x="718" y="382" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">(n ≈ 1.52–1.57, Free Flow)</text>
"""
    return svg_wrap(840, 424, "Grit Chamber Velocity Control — Parshall Flume &amp; Proportional Sutro Weir", body)


def build_vortex_aerated_grit_chambers() -> str:
    body = f"""
  <!-- LEFT: VORTEX GRIT CHAMBER -->
  <text x="205" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Vortex-Type Grit Chamber with Scum Skimmer</text>
  <path d="M 60 108 L 70 108 L 70 264 L 165 316 L 165 348 L 245 348 L 245 316 L 340 264 L 340 108 L 350 108 L 350 272 L 252 322 L 252 356 L 158 356 L 158 322 L 60 272 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 70 132 L 340 132 L 340 264 L 245 316 L 165 316 L 70 264 Z" fill="url(#water)" />
  <line x1="70" y1="132" x2="340" y2="132" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(110, 132)}

  <rect x="184" y="80" width="42" height="22" rx="3" fill="#334155" />
  <text x="205" y="95" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ffffff">Drive</text>
  <line x1="205" y1="102" x2="205" y2="276" stroke="#0f172a" stroke-width="3" />
  <line x1="150" y1="224" x2="260" y2="224" stroke="#0f172a" stroke-width="2.5" />
  <path d="M 110 175 C 110 210 295 210 295 175 C 295 152 135 152 135 178" fill="none" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />
  <rect x="300" y="122" width="38" height="20" fill="#fef3c7" stroke="#b45309" stroke-width="1.4" />
  <text x="275" y="122" text-anchor="end" font-size="10.5" font-weight="700" fill="#b45309">Scum Trough</text>
  <rect x="165" y="316" width="80" height="32" fill="url(#sludge)" stroke="#92400e" stroke-width="1.5" />
  <text x="205" y="336" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Grit Hopper</text>
  <text x="205" y="378" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">td = 20–30 s | Central Grit + Floating Scum</text>

  <line x1="415" y1="52" x2="415" y2="392" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: AERATED GRIT CHAMBER -->
  <text x="625" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Aerated Grit Chamber (Cross-Section Spiral Roll)</text>
  <path d="M 474 108 L 484 108 L 484 312 L 555 336 L 605 336 L 620 312 L 752 312 L 752 108 L 762 108 L 762 322 L 626 322 L 610 346 L 550 346 L 474 322 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 484 134 L 752 134 L 752 312 L 620 312 L 605 336 L 555 336 L 484 312 Z" fill="url(#water)" />
  <line x1="484" y1="134" x2="752" y2="134" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(710, 134)}

  <path d="M 462 88 L 504 88 L 504 252 L 524 252" fill="none" stroke="#7e22ce" stroke-width="3" />
  <circle cx="524" cy="252" r="7" fill="#7e22ce" />
  <text x="458" y="92" text-anchor="end" font-size="10.5" font-weight="700" fill="#6b21a8">Air Supply</text>
  <g fill="#ffffff" stroke="#7e22ce" stroke-width="1.3">
    <circle cx="520" cy="230" r="3" /><circle cx="528" cy="205" r="3.5" /><circle cx="521" cy="180" r="3" /><circle cx="527" cy="155" r="4" />
  </g>
  <path d="M 550 158 C 650 152 720 180 715 230 C 710 282 620 296 565 268" fill="none" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <rect x="570" y="202" width="132" height="36" rx="4" fill="#ffffff" fill-opacity="0.86" />
  <text x="636" y="218" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Spiral Roll (0.30 m/s)</text>
  <text x="636" y="233" text-anchor="middle" font-size="10" fill="#334155">Strips grease off grit</text>
  <polygon points="484,312 555,336 605,336 620,312" fill="url(#sludge)" stroke="#92400e" stroke-width="1.4" />
  <text x="625" y="378" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">td = 3 min | Air Controls Roll Independent of Flow</text>
"""
    return svg_wrap(840, 400, "Mechanized Grit Chambers — Vortex-Type &amp; Aerated Spiral-Roll Units", body)


def build_primary_circular_pst() -> str:
    body = f"""
  <!-- Concrete Outer Tank Walls & 1:12 Sloped Hopper Floor -->
  <path d="M 90 110 L 100 110 L 100 284 L 401 334 L 418 368 L 454 368 L 471 334 L 772 284 L 772 110 L 782 110 L 782 294 L 478 342 L 460 378 L 412 378 L 394 342 L 90 294 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <path d="M 100 136 L 772 136 L 772 284 L 471 334 L 401 334 L 100 284 Z" fill="url(#water)" />
  <line x1="100" y1="136" x2="772" y2="136" stroke="#0284c7" stroke-width="2.2" />
  {water_level_marker(210, 136)}

  <!-- Peripheral V-Notch Launders -->
  <rect x="100" y="136" width="36" height="26" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <rect x="736" y="136" width="36" height="26" fill="url(#treated)" stroke="#0f766e" stroke-width="1.5" />
  <!-- Submerged Scum Baffles -->
  <line x1="146" y1="126" x2="146" y2="174" stroke="#be123c" stroke-width="2.6" />
  <line x1="726" y1="126" x2="726" y2="174" stroke="#be123c" stroke-width="2.6" />
  <text x="154" y="168" font-size="10.5" font-weight="700" fill="#be123c">Scum Baffle</text>
  <text x="718" y="168" text-anchor="end" font-size="10.5" font-weight="700" fill="#be123c">Skimmer Arm → Scum Box</text>
  <text x="94" y="102" font-size="10.5" font-weight="700" fill="#0f766e">V-Notch Weir</text>
  <text x="778" y="102" text-anchor="end" font-size="10.5" font-weight="700" fill="#0f766e">Peripheral Launder (WLR ≤ 125 m³/m/d)</text>

  <!-- Central Feedwell & Influent Pipe -->
  <rect x="371" y="124" width="130" height="94" fill="none" stroke="#0f172a" stroke-width="2.2" />
  <rect x="336" y="108" width="200" height="14" rx="2" fill="#ffffff" fill-opacity="0.9" />
  <text x="436" y="119" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Central Energy-Dissipating Feedwell</text>
  <rect x="424" y="142" width="24" height="190" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6" />
  <path d="M 240 406 L 436 406 L 436 356" fill="none" stroke="#0284c7" stroke-width="3.6" />
  <line x1="270" y1="406" x2="350" y2="406" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="230" y="410" text-anchor="end" font-size="11" font-weight="700" fill="#0369a1">Raw Screened Sewage Q</text>

  <!-- Radial Flow Paths -->
  <path d="M 414 164 Q 371 225 291 215 L 139 148" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />
  <path d="M 458 164 Q 501 225 581 215 L 733 148" fill="none" stroke="#0284c7" stroke-width="1.9" marker-end="url(#arr-blue)" />

  <!-- Rotating Scraper & Central Hopper -->
  <polygon points="401,334 418,368 454,368 471,334" fill="url(#sludge)" stroke="#92400e" stroke-width="1.5" />
  <line x1="136" y1="282" x2="406" y2="330" stroke="#78350f" stroke-width="2.2" />
  <line x1="736" y1="282" x2="466" y2="330" stroke="#78350f" stroke-width="2.2" />
  <text x="255" y="276" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Radial Scraper Truss (0.03 rpm)</text>
  <text x="625" y="276" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">1:12 Floor Slope</text>

  <!-- Sludge Withdrawal -->
  <path d="M 436 378 L 436 408 L 535 408" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="542" y="412" font-size="11" font-weight="700" fill="#78350f">Primary Sludge (60% SS, 32% BOD rem)</text>

  <!-- Dimensions D & SWD -->
  <line x1="90" y1="78" x2="782" y2="78" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <rect x="346" y="68" width="180" height="18" fill="#ffffff" />
  <text x="436" y="81" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Diameter D (SOR = 35–50 m³/m²/d)</text>

  <line x1="72" y1="136" x2="72" y2="284" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)" />
  <text x="64" y="214" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">SWD</text>
  <text x="64" y="228" text-anchor="end" font-size="10" fill="#475569">2.5–3.5 m</text>
"""
    return svg_wrap(840, 434, "Primary Circular Sewage Sedimentation Tank — Construction &amp; Flow Features", body)


def build_trickling_filter_biofilm() -> str:
    body = """
  <!-- LEFT: TRICKLING FILTER CROSS-SECTION -->
  <text x="235" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(a) Rotary-Distributor Trickling Filter Section</text>
  <rect x="52" y="140" width="366" height="208" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="62" y="140" width="346" height="198" fill="#ffffff" stroke="#0f172a" stroke-width="1.2" />
  <!-- Filter Media Bed -->
  <rect x="62" y="156" width="346" height="132" fill="url(#stone)" stroke="#64748b" stroke-width="1.2" />
  <rect x="116" y="198" width="238" height="44" rx="4" fill="#ffffff" fill-opacity="0.88" />
  <text x="235" y="216" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">Stone / Plastic Media Bed</text>
  <text x="235" y="233" text-anchor="middle" font-size="10" fill="#475569">(Depth 1.8–3.0 m Low Rate; 0.9–2.5 m High Rate)</text>

  <!-- Central Rotary Distributor -->
  <rect x="223" y="102" width="24" height="188" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8" />
  <rect x="85" y="114" width="300" height="10" fill="#0284c7" stroke="#0f172a" stroke-width="1.4" />
  <g stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 3">
    <line x1="115" y1="124" x2="115" y2="156" />
    <line x1="165" y1="124" x2="165" y2="156" />
    <line x1="305" y1="124" x2="305" y2="156" />
    <line x1="355" y1="124" x2="355" y2="156" />
  </g>
  <text x="235" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">Rotary Distributor Spray Arms</text>

  <!-- Underdrain Blocks & Air Ventilation -->
  <rect x="62" y="288" width="346" height="30" fill="url(#gravel)" stroke="#475569" stroke-width="1.2" />
  <rect x="122" y="294" width="226" height="18" rx="3" fill="#ffffff" fill-opacity="0.86" />
  <text x="235" y="307" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">Vitrified Underdrains + Air Ventilation</text>
  <rect x="62" y="318" width="346" height="22" fill="url(#treated)" />
  <line x1="255" y1="329" x2="438" y2="329" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-teal)" />
  <text x="235" y="366" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Effluent + Sloughed Solids → Secondary Clarifier</text>
  <path d="M 95 376 L 235 376 L 235 290" fill="none" stroke="#0284c7" stroke-width="3" />
  <text x="90" y="380" text-anchor="end" font-size="10.5" font-weight="700" fill="#0369a1">Settled Sewage</text>

  <line x1="452" y1="52" x2="452" y2="392" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: STRATIFIED BIOFILM & SLOUGHING -->
  <text x="645" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">(b) Biofilm Microbiology &amp; Sloughing</text>

  <rect x="478" y="92" width="76" height="270" rx="6" fill="url(#stone)" stroke="#334155" stroke-width="2" />
  <rect x="498" y="156" width="36" height="140" rx="4" fill="#ffffff" fill-opacity="0.82" />
  <text x="516" y="226" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e293b" transform="rotate(-90 516 226)">Filter Media Stone</text>

  <rect x="554" y="92" width="66" height="270" fill="url(#sludge)" stroke="#b45309" stroke-width="1.5" />
  <rect x="572" y="138" width="30" height="176" rx="4" fill="#ffffff" fill-opacity="0.82" />
  <text x="587" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e" transform="rotate(-90 587 226)">Anaerobic Layer (CH₄, H₂S)</text>

  <rect x="620" y="92" width="74" height="270" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
  <text x="657" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="#166534" transform="rotate(-90 657 226)">Aerobic Zoogleal Biofilm</text>

  <rect x="694" y="92" width="44" height="270" fill="url(#water)" stroke="#0284c7" stroke-width="1.5" />
  <line x1="716" y1="108" x2="716" y2="342" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arr-blue)" />
  <text x="752" y="138" font-size="10.5" font-weight="700" fill="#0369a1">Sewage</text>
  <text x="752" y="152" font-size="10.5" font-weight="700" fill="#0369a1">Film ↓</text>
  <line x1="762" y1="210" x2="700" y2="210" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />
  <text x="748" y="198" font-size="10.5" font-weight="700" fill="#0f766e">O₂ + BOD</text>

  <path d="M 587 346 Q 635 385 695 380" fill="none" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <text x="645" y="398" text-anchor="middle" font-size="11" font-weight="700" fill="#be123c">Thick Film (&gt;2 mm) Loses Grip → Sloughs Off</text>
"""
    return svg_wrap(840, 414, "Trickling Filter Cross-Section &amp; Stratified Biofilm Sloughing Mechanism", body)


def build_wastewater_treatment_flowsheets() -> str:
    body = """
  <!-- Flow Sheet A -->
  <rect x="24" y="52" width="792" height="114" rx="8" fill="#f8fafc" stroke="#0284c7" stroke-width="1.4" />
  <rect x="24" y="52" width="792" height="24" rx="8" fill="#0369a1" />
  <text x="38" y="68" font-size="11.5" font-weight="700" fill="#ffffff">Flow Sheet A: Conventional Activated Sludge Process (Medium / Large Cities)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="88" width="90" height="38" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="83" y="105" fill="#0f172a">Bar Screens</text>
    <text x="83" y="119" font-size="9" font-weight="600" fill="#475569">Coarse + Fine</text>
    <line x1="128" y1="107" x2="146" y2="107" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="151" y="88" width="96" height="38" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="199" y="105" fill="#92400e">Grit Chamber</text>
    <text x="199" y="119" font-size="9" font-weight="600" fill="#78350f">vh = 0.3 m/s</text>
    <line x1="247" y1="107" x2="265" y2="107" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="270" y="88" width="106" height="38" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="323" y="105" fill="#0369a1">Primary Clarifier</text>
    <text x="323" y="119" font-size="9" font-weight="600" fill="#334155">−35% BOD, −60% SS</text>
    <line x1="376" y1="107" x2="394" y2="107" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="399" y="88" width="112" height="38" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="455" y="105" fill="#166534">Aeration Tank</text>
    <text x="455" y="119" font-size="9" font-weight="600" fill="#15803d">F/M 0.2–0.4 d⁻¹</text>
    <line x1="511" y1="107" x2="529" y2="107" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="534" y="88" width="118" height="38" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="593" y="105" fill="#0369a1">Secondary Clarifier</text>
    <text x="593" y="119" font-size="9" font-weight="600" fill="#334155">Biomass Settle</text>
    <line x1="652" y1="107" x2="670" y2="107" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="675" y="88" width="124" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="737" y="105" fill="#0f766e">Chlorination → Out</text>
    <text x="737" y="119" font-size="9" font-weight="600" fill="#115e59">BOD &lt; 20 mg/L</text>
    <path d="M 593 126 L 593 150 L 455 150 L 455 130" fill="none" stroke="#b45309" stroke-width="1.6" marker-end="url(#arr-amber)" />
    <text x="524" y="145" font-size="9.5" fill="#92400e">RAS (Qr)</text>
    <line x1="323" y1="126" x2="323" y2="148" stroke="#78350f" stroke-width="1.5" marker-end="url(#arr-amber)" />
    <text x="275" y="152" font-size="9" fill="#78350f">Primary Sludge → Digester</text>
    <line x1="593" y1="150" x2="646" y2="150" stroke="#78350f" stroke-width="1.5" marker-end="url(#arr-amber)" />
    <text x="712" y="153" font-size="9" fill="#78350f">WAS (Qw) → Thickener</text>
  </g>

  <!-- Flow Sheet B -->
  <rect x="24" y="176" width="792" height="114" rx="8" fill="#f8fafc" stroke="#7e22ce" stroke-width="1.4" />
  <rect x="24" y="176" width="792" height="24" rx="8" fill="#6b21a8" />
  <text x="38" y="192" font-size="11.5" font-weight="700" fill="#ffffff">Flow Sheet B: High-Rate Trickling Filter Plant (Attached Growth with Recirculation)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="212" width="90" height="38" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="83" y="229" fill="#0f172a">Bar Screens</text>
    <text x="83" y="243" font-size="9" font-weight="600" fill="#475569">Coarse + Fine</text>
    <line x1="128" y1="231" x2="146" y2="231" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="151" y="212" width="96" height="38" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="199" y="229" fill="#92400e">Grit Chamber</text>
    <text x="199" y="243" font-size="9" font-weight="600" fill="#78350f">Inorganics Out</text>
    <line x1="247" y1="231" x2="265" y2="231" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="270" y="212" width="106" height="38" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="323" y="229" fill="#0369a1">Primary Clarifier</text>
    <text x="323" y="243" font-size="9" font-weight="600" fill="#334155">Protects Nozzles</text>
    <line x1="376" y1="231" x2="394" y2="231" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="399" y="212" width="112" height="38" rx="5" fill="#f3e8ff" stroke="#7e22ce" stroke-width="1.5" />
    <text x="455" y="229" fill="#6b21a8">Trickling Filter</text>
    <text x="455" y="243" font-size="9" font-weight="600" fill="#581c87">Biofilm Oxidation</text>
    <line x1="511" y1="231" x2="529" y2="231" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="534" y="212" width="118" height="38" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
    <text x="593" y="229" fill="#0369a1">Humus Clarifier</text>
    <text x="593" y="243" font-size="9" font-weight="600" fill="#334155">Sloughed Solids</text>
    <line x1="652" y1="231" x2="670" y2="231" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="675" y="212" width="124" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="737" y="229" fill="#0f766e">Chlorination → Out</text>
    <text x="737" y="243" font-size="9" font-weight="600" fill="#115e59">Final Effluent</text>
    <path d="M 593 250 L 593 274 L 455 274 L 455 254" fill="none" stroke="#7e22ce" stroke-width="1.6" marker-end="url(#arr-purple)" />
    <text x="524" y="269" font-size="9.5" fill="#6b21a8">Recirculation R = Qr/Q</text>
    <line x1="323" y1="250" x2="323" y2="272" stroke="#78350f" stroke-width="1.5" marker-end="url(#arr-amber)" />
    <text x="242" y="276" font-size="9" fill="#78350f">Raw + Humus Sludge → Anaerobic Digester</text>
  </g>

  <!-- Flow Sheet C -->
  <rect x="24" y="300" width="792" height="106" rx="8" fill="#f8fafc" stroke="#0f766e" stroke-width="1.4" />
  <rect x="24" y="300" width="792" height="24" rx="8" fill="#0f766e" />
  <text x="38" y="316" font-size="11.5" font-weight="700" fill="#ffffff">Flow Sheet C: SBR / Extended Aeration Plant (No Primary Clarifier Needed)</text>
  <g font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="38" y="336" width="130" height="40" rx="5" fill="#f1f5f9" stroke="#334155" stroke-width="1.5" />
    <text x="103" y="353" fill="#0f172a">Fine Screens (6 mm)</text>
    <text x="103" y="367" font-size="9" font-weight="600" fill="#475569">Protects Decanter</text>
    <line x1="168" y1="356" x2="196" y2="356" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="202" y="336" width="128" height="40" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" />
    <text x="266" y="353" fill="#92400e">Grit + Grease Trap</text>
    <text x="266" y="367" font-size="9" font-weight="600" fill="#78350f">Vortex / Aerated</text>
    <line x1="330" y1="356" x2="358" y2="356" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arr-blue)" />

    <rect x="364" y="336" width="224" height="40" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5" />
    <text x="476" y="353" fill="#166534">SBR Basin (Fill–React–Settle–Decant)</text>
    <text x="476" y="367" font-size="9" font-weight="600" fill="#15803d">Single Basin Biological + Settling + N/P Removal</text>
    <line x1="588" y1="356" x2="616" y2="356" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr-teal)" />

    <rect x="622" y="336" width="177" height="40" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
    <text x="710" y="353" fill="#0f766e">UV / Cl₂ → Discharge</text>
    <text x="710" y="367" font-size="9" font-weight="600" fill="#115e59">Stabilized WAS Dewatered</text>
  </g>
"""
    return svg_wrap(840, 418, "Wastewater Treatment Plant Flow Sheets — Preliminary, Primary &amp; Secondary Arrangements", body)


# ---------------------------------------------------------------------------
# UNIT 5 DIAGRAMS
# ---------------------------------------------------------------------------

def build_asp_microbial_growth_curve() -> str:
    body = """
  <rect x="95" y="64" width="110" height="286" fill="#f1f5f9" />
  <rect x="205" y="64" width="180" height="286" fill="#fef2f2" fill-opacity="0.7" />
  <rect x="385" y="64" width="160" height="286" fill="#f0fdfa" fill-opacity="0.75" />
  <rect x="545" y="64" width="210" height="286" fill="#fffbeb" fill-opacity="0.7" />

  <g stroke="#e2e8f0" stroke-width="0.9">
    <line x1="95" y1="120" x2="755" y2="120" />
    <line x1="95" y1="184" x2="755" y2="184" />
    <line x1="95" y1="248" x2="755" y2="248" />
    <line x1="95" y1="304" x2="755" y2="304" />
  </g>

  <line x1="95" y1="60" x2="95" y2="358" stroke="#0f172a" stroke-width="2" />
  <line x1="88" y1="350" x2="770" y2="350" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)" />
  <text x="42" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" transform="rotate(-90 42 208)">Biomass (X) &amp; Substrate (S)</text>
  <text x="430" y="394" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Aeration Time, t</text>

  <g stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 4">
    <line x1="205" y1="64" x2="205" y2="350" />
    <line x1="385" y1="64" x2="385" y2="350" />
    <line x1="545" y1="64" x2="545" y2="350" />
  </g>

  <path d="M 100 322 C 155 322 180 318 205 308 C 265 280 325 180 385 130 C 440 94 495 92 545 104 C 625 124 685 186 745 244" fill="none" stroke="#0f172a" stroke-width="3.4" />
  <text x="465" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Biomass Mass (X)</text>

  <path d="M 100 105 C 160 106 190 110 205 116 C 275 148 335 245 385 302 C 445 338 510 344 745 346" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="7 4" />
  <text x="150" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Substrate BOD (S)</text>

  <g font-size="11.5" font-weight="700" text-anchor="middle">
    <text x="150" y="370" fill="#475569">1. Lag Phase</text>
    <text x="295" y="370" fill="#be123c">2. Log-Growth Phase</text>
    <text x="465" y="370" fill="#0f766e">3. Declining / Stationary</text>
    <text x="650" y="370" fill="#b45309">4. Endogenous Phase</text>
  </g>

  <rect x="485" y="135" width="215" height="32" rx="6" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5" />
  <text x="592" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Conventional &amp; Extended ASP Zone</text>
  <text x="295" y="218" text-anchor="middle" font-size="10.5" font-weight="600" fill="#9f1239">High F/M (Dispersed Flocs)</text>
  <text x="650" y="232" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">Dense Settleable Flocs</text>

  <!-- Key Kinetics Footer -->
  <rect x="65" y="408" width="695" height="28" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3" />
  <text x="412" y="426" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">F/M = Q·S₀/(V·X)  |  Conventional ASP: F/M 0.2–0.5 d⁻¹, SRT 5–15 d  |  Extended Aeration: F/M 0.05–0.15 d⁻¹, SRT 20–30 d</text>
"""
    return svg_wrap(820, 448, "Characteristic Batch Microbial Growth Curves in Activated Sludge Process (ASP)", body)


def build_asp_modifications_flowsheets() -> str:
    body = """
  <!-- 1. Conventional Plug-Flow ASP -->
  <rect x="24" y="54" width="386" height="172" rx="8" fill="#f8fafc" stroke="#0284c7" stroke-width="1.4" />
  <rect x="24" y="54" width="386" height="24" rx="8" fill="#0369a1" />
  <text x="217" y="70" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">1. Conventional Plug-Flow ASP (HRT 4–8 hr)</text>
  <rect x="115" y="102" width="136" height="44" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="183" y="122" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Plug-Flow Basin</text>
  <text x="183" y="136" text-anchor="middle" font-size="9" font-weight="600" fill="#15803d">(L/B &gt; 5, F/M 0.2–0.4)</text>
  <rect x="280" y="102" width="76" height="44" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="318" y="128" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Sec. Clarifier</text>
  <line x1="42" y1="124" x2="110" y2="124" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <text x="72" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Q (Influent)</text>
  <line x1="251" y1="124" x2="275" y2="124" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="356" y1="124" x2="396" y2="124" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 318 146 L 318 182 L 96 182 L 96 124" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="206" y="176" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS (Qr = 25–50% Q) | WAS (Qw ↓)</text>
  <line x1="318" y1="182" x2="318" y2="212" stroke="#78350f" stroke-width="1.6" marker-end="url(#arr-amber)" />

  <!-- 2. Step Aeration ASP -->
  <rect x="430" y="54" width="386" height="172" rx="8" fill="#f8fafc" stroke="#0f766e" stroke-width="1.4" />
  <rect x="430" y="54" width="386" height="24" rx="8" fill="#0f766e" />
  <text x="623" y="70" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">2. Step Aeration ASP (Equalized O₂ Demand)</text>
  <rect x="505" y="118" width="156" height="42" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="583" y="137" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">4-Step Aeration Basin</text>
  <text x="583" y="151" text-anchor="middle" font-size="9" font-weight="600" fill="#15803d">Uniform OUR Along Tank</text>
  <rect x="690" y="118" width="76" height="42" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="728" y="143" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clarifier</text>
  <path d="M 448 98 L 635 98" fill="none" stroke="#0284c7" stroke-width="2" />
  <line x1="525" y1="98" x2="525" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="560" y1="98" x2="560" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="595" y1="98" x2="595" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <line x1="635" y1="98" x2="635" y2="114" stroke="#0284c7" stroke-width="1.6" marker-end="url(#arr-blue)" />
  <text x="475" y="92" font-size="10" font-weight="700" fill="#0369a1">Q Split</text>
  <line x1="661" y1="139" x2="685" y2="139" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="766" y1="139" x2="804" y2="139" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 728 160 L 728 194 L 478 194 L 478 139 L 500 139" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="604" y="188" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS Enters Head of Tank (MLSS Decreases Stagewise)</text>

  <!-- 3. Contact Stabilization ASP -->
  <rect x="24" y="238" width="386" height="172" rx="8" fill="#f8fafc" stroke="#7e22ce" stroke-width="1.4" />
  <rect x="24" y="238" width="386" height="24" rx="8" fill="#6b21a8" />
  <text x="217" y="254" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">3. Contact Stabilization ASP (40–50% Smaller Tank)</text>
  <rect x="108" y="280" width="96" height="42" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="156" y="299" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Contact (30–60m)</text>
  <text x="156" y="313" text-anchor="middle" font-size="9" font-weight="600" fill="#15803d">Biosorption</text>
  <rect x="244" y="280" width="96" height="42" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="292" y="305" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Sec. Clarifier</text>
  <rect x="155" y="348" width="132" height="40" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="1.8" />
  <text x="221" y="366" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">Stabilization (3–6 hr)</text>
  <text x="221" y="380" text-anchor="middle" font-size="9" font-weight="600" fill="#78350f">Aerobic Oxidation of RAS</text>
  <line x1="42" y1="301" x2="103" y2="301" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="204" y1="301" x2="239" y2="301" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="340" y1="301" x2="394" y2="301" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 292 322 L 292 367 L 291 367" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <path d="M 155 367 L 88 367 L 88 301" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />

  <!-- 4. Complete-Mix (CSTR) -->
  <rect x="430" y="238" width="386" height="172" rx="8" fill="#f8fafc" stroke="#b45309" stroke-width="1.4" />
  <rect x="430" y="238" width="386" height="24" rx="8" fill="#b45309" />
  <text x="623" y="254" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">4. Complete-Mix (CSTR) ASP (High Shock Tolerance)</text>
  <rect x="515" y="280" width="128" height="48" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1.8" />
  <text x="579" y="300" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Completely Mixed</text>
  <text x="579" y="316" text-anchor="middle" font-size="9.5" font-weight="600" fill="#15803d">(Uniform S, DO &amp; F/M)</text>
  <rect x="682" y="280" width="80" height="48" rx="5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" />
  <text x="722" y="308" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clarifier</text>
  <line x1="448" y1="304" x2="510" y2="304" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="643" y1="304" x2="677" y2="304" stroke="#0284c7" stroke-width="2" marker-end="url(#arr-blue)" />
  <line x1="762" y1="304" x2="804" y2="304" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 722 328 L 722 368 L 486 368 L 486 304" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)" />
  <text x="604" y="362" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">RAS Return Loop | Industrial/Shock Loads</text>
"""
    return svg_wrap(840, 424, "Activated Sludge Process (ASP) Mixing Regimes &amp; Flow Modifications", body)


def build_sbr_operating_cycles() -> str:
    body = """
  <g font-family="Inter, Arial, Helvetica, sans-serif">
    <!-- Phase 1: FILL -->
    <text x="92" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">1. FILL (25%)</text>
    <rect x="24" y="78" width="136" height="178" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="30" y="78" width="124" height="172" fill="#ffffff" stroke="#0f172a" stroke-width="1.1" />
    <rect x="30" y="138" width="124" height="86" fill="url(#water)" />
    <rect x="30" y="224" width="124" height="26" fill="url(#sludge)" />
    <line x1="48" y1="68" x2="48" y2="128" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arr-blue)" />
    <text x="92" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Level Rising ↑</text>
    <text x="92" y="241" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Active Sludge</text>
    <text x="92" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Influent + Mixing</text>

    <!-- Phase 2: REACT -->
    <text x="256" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">2. REACT (35%)</text>
    <rect x="188" y="78" width="136" height="178" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="194" y="78" width="124" height="172" fill="#ffffff" stroke="#0f172a" stroke-width="1.1" />
    <rect x="194" y="96" width="124" height="154" fill="url(#treated)" />
    <line x1="206" y1="242" x2="306" y2="242" stroke="#0f766e" stroke-width="3" />
    <g fill="#ffffff" stroke="#0f766e" stroke-width="1.2">
      <circle cx="222" cy="214" r="3" /><circle cx="256" cy="192" r="3.5" /><circle cx="290" cy="210" r="3" />
      <circle cx="238" cy="154" r="3.5" /><circle cx="274" cy="140" r="3" />
    </g>
    <text x="256" y="120" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">Air ON (DO ~2 mg/L)</text>
    <text x="256" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">BOD + Nitrification</text>

    <!-- Phase 3: SETTLE -->
    <text x="420" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#6b21a8">3. SETTLE (20%)</text>
    <rect x="352" y="78" width="136" height="178" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="358" y="78" width="124" height="172" fill="#ffffff" stroke="#0f172a" stroke-width="1.1" />
    <rect x="358" y="96" width="124" height="114" fill="url(#water)" />
    <rect x="358" y="210" width="124" height="40" fill="url(#sludge)" />
    <text x="420" y="150" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">Clear Supernatant</text>
    <text x="420" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">Settling Blanket ↓</text>
    <text x="420" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Air OFF (Quiescent)</text>

    <!-- Phase 4: DECANT -->
    <text x="584" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">4. DECANT (15%)</text>
    <rect x="516" y="78" width="136" height="178" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="522" y="78" width="124" height="172" fill="#ffffff" stroke="#0f172a" stroke-width="1.1" />
    <rect x="522" y="142" width="124" height="70" fill="url(#water)" />
    <rect x="522" y="212" width="124" height="38" fill="url(#sludge)" />
    <path d="M 558 142 L 600 142 L 600 162 L 664 162" fill="none" stroke="#15803d" stroke-width="2.5" marker-end="url(#arr-teal)" />
    <text x="584" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">Floating Decanter</text>
    <text x="584" y="274" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Treated Effluent Out</text>

    <!-- Phase 5: IDLE -->
    <text x="748" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">5. IDLE (5%)</text>
    <rect x="680" y="78" width="136" height="178" fill="url(#conc)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="686" y="78" width="124" height="172" fill="#ffffff" stroke="#0f172a" stroke-width="1.1" />
    <rect x="686" y="168" width="124" height="50" fill="url(#water)" />
    <rect x="686" y="218" width="124" height="32" fill="url(#sludge)" />
    <path d="M 748 256 L 748 274 L 788 274" fill="none" stroke="#78350f" stroke-width="2.2" marker-end="url(#arr-amber)" />
    <text x="748" y="238" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Sludge Blanket</text>
    <text x="720" y="276" text-anchor="end" font-size="10" font-weight="700" fill="#92400e">WAS Qw</text>
  </g>

  <rect x="24" y="302" width="792" height="32" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="420" y="322" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">Single-Tank Cyclic Operation (4–6 hr Total Cycle) • No Separate Secondary Clarifier Required</text>
"""
    return svg_wrap(840, 352, "Sequencing Batch Reactor (SBR) — Five Sequential Operating Cycles", body)


def build_aeration_diffused_vs_surface() -> str:
    body = f"""
  <!-- LEFT: DIFFUSED AERATION -->
  <text x="205" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0369a1">(a) Diffused Aeration System (Deep Tanks 4.5–6.5 m)</text>
  <path d="M 50 98 L 60 98 L 60 318 L 350 318 L 350 98 L 360 98 L 360 328 L 50 328 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="60" y="122" width="290" height="196" fill="url(#water)" />
  <line x1="60" y1="122" x2="350" y2="122" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(320, 122)}

  <rect x="26" y="62" width="66" height="24" rx="4" fill="#7e22ce" />
  <text x="59" y="78" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Blower</text>
  <path d="M 92 74 L 138 74 L 138 296 L 315 296" fill="none" stroke="#7e22ce" stroke-width="3" />
  <ellipse cx="165" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <ellipse cx="235" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <ellipse cx="305" cy="292" rx="18" ry="5" fill="#6b21a8" />
  <g fill="#ffffff" stroke="#7e22ce" stroke-width="1.2">
    <circle cx="160" cy="252" r="3" /><circle cx="170" cy="212" r="3.5" /><circle cx="164" cy="172" r="3" />
    <circle cx="230" cy="256" r="3.5" /><circle cx="240" cy="214" r="3" /><circle cx="234" cy="176" r="3.5" />
    <circle cx="300" cy="250" r="3" /><circle cx="310" cy="210" r="3.5" /><circle cx="304" cy="170" r="3" />
  </g>
  <rect x="74" y="135" width="262" height="22" rx="4" fill="#ffffff" fill-opacity="0.88" />
  <text x="205" y="150" text-anchor="middle" font-size="10.5" font-weight="700" fill="#6b21a8">Fine-Bubble O₂ Transfer (N₀ = 1.5–3.0 kg/kWh)</text>

  <line x1="415" y1="52" x2="415" y2="352" stroke="#e2e8f0" stroke-width="1.3" />

  <!-- RIGHT: SURFACE AERATOR -->
  <text x="625" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f766e">(b) Mechanical Surface Aerator (Shallow Tanks ≤ 4.5 m)</text>
  <path d="M 470 98 L 480 98 L 480 290 L 770 290 L 770 98 L 780 98 L 780 300 L 470 300 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <rect x="480" y="128" width="290" height="162" fill="url(#water)" />
  <line x1="480" y1="128" x2="770" y2="128" stroke="#0284c7" stroke-width="2" />
  {water_level_marker(740, 128)}

  <line x1="465" y1="90" x2="785" y2="90" stroke="#475569" stroke-width="3" />
  <rect x="602" y="64" width="46" height="26" rx="4" fill="#334155" />
  <text x="625" y="81" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Motor</text>
  <line x1="625" y1="90" x2="625" y2="136" stroke="#0f172a" stroke-width="3" />
  <polygon points="585,126 665,126 645,148 605,148" fill="#0f766e" stroke="#0f172a" stroke-width="1.6" />
  <path d="M 590 124 Q 560 105 535 126" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="3 3" />
  <path d="M 660 124 Q 690 105 715 126" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="3 3" />
  <path d="M 595 162 C 520 165 505 235 555 268 C 590 278 608 242 612 175" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <path d="M 655 162 C 730 165 745 235 695 268 C 660 278 642 242 638 175" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arr-teal)" />
  <text x="625" y="328" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e">Surface Entrainment + Bottom Mixing (N₀ = 1.2–2.2 kg O₂/kWh)</text>
"""
    return svg_wrap(840, 366, "Diffused Aeration vs Mechanical Surface Aerator — Oxygen Transfer &amp; Mixing", body)


def build_settling_types_classification() -> str:
    body = """
  <g font-family="Inter, Arial, Helvetica, sans-serif" text-anchor="middle">
    <!-- Type I -->
    <rect x="28" y="62" width="182" height="272" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="44" y="96" width="150" height="150" fill="url(#water)" stroke="#0f172a" stroke-width="1.6" />
    <circle cx="80" cy="130" r="5" fill="#78350f" /><line x1="80" y1="138" x2="80" y2="164" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="120" cy="175" r="5" fill="#78350f" /><line x1="120" y1="183" x2="120" y2="209" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="158" cy="145" r="5" fill="#78350f" /><line x1="158" y1="153" x2="158" y2="179" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <text x="119" y="84" font-size="12" font-weight="700" fill="#0369a1">Type I: Discrete</text>
    <text x="119" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Independent constant vs</text>
    <text x="119" y="290" font-size="10" fill="#475569">Stokes' Law</text>
    <text x="119" y="314" font-size="10" font-weight="600" fill="#0369a1">Eg: Grit Chamber, PST</text>

    <!-- Type II -->
    <rect x="228" y="62" width="182" height="272" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="244" y="96" width="150" height="150" fill="url(#water)" stroke="#0f172a" stroke-width="1.6" />
    <circle cx="285" cy="122" r="3" fill="#92400e" /><circle cx="300" cy="128" r="3" fill="#92400e" />
    <circle cx="320" cy="166" r="6" fill="#92400e" /><line x1="320" y1="174" x2="320" y2="196" stroke="#0f172a" stroke-width="1.5" marker-end="url(#arr)" />
    <circle cx="348" cy="210" r="9" fill="#92400e" /><line x1="348" y1="221" x2="348" y2="240" stroke="#0f172a" stroke-width="1.8" marker-end="url(#arr)" />
    <text x="319" y="84" font-size="12" font-weight="700" fill="#0f766e">Type II: Flocculent</text>
    <text x="319" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Coalesces; vs ↑ w/ depth</text>
    <text x="319" y="290" font-size="10" fill="#475569">Depends on SOR &amp; Depth</text>
    <text x="319" y="314" font-size="10" font-weight="600" fill="#0f766e">Eg: Clariflocculator, PST</text>

    <!-- Type III -->
    <rect x="428" y="62" width="182" height="272" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="444" y="96" width="150" height="150" fill="url(#water)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="445" y="158" width="148" height="87" fill="url(#sludge)" />
    <line x1="445" y1="158" x2="593" y2="158" stroke="#b45309" stroke-width="2" />
    <line x1="519" y1="158" x2="519" y2="195" stroke="#92400e" stroke-width="2" marker-end="url(#arr-amber)" />
    <rect x="466" y="122" width="106" height="18" rx="3" fill="#ffffff" fill-opacity="0.88" />
    <text x="519" y="135" font-size="10" font-weight="700" fill="#0369a1">Sharp Interface</text>
    <text x="519" y="84" font-size="12" font-weight="700" fill="#b45309">Type III: Zone (Hindered)</text>
    <text x="519" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Blanket settles as unit</text>
    <text x="519" y="290" font-size="10" fill="#475569">Inter-particle hindrance</text>
    <text x="519" y="314" font-size="10" font-weight="600" fill="#b45309">Eg: Sec. Clarifier Upper</text>

    <!-- Type IV -->
    <rect x="628" y="62" width="182" height="272" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" />
    <rect x="644" y="96" width="150" height="150" fill="url(#water)" stroke="#0f172a" stroke-width="1.6" />
    <rect x="645" y="196" width="148" height="49" fill="url(#sludge)" />
    <line x1="690" y1="184" x2="690" y2="212" stroke="#78350f" stroke-width="2" marker-end="url(#arr-amber)" />
    <line x1="748" y1="184" x2="748" y2="212" stroke="#78350f" stroke-width="2" marker-end="url(#arr-amber)" />
    <rect x="652" y="220" width="134" height="18" rx="3" fill="#ffffff" fill-opacity="0.88" />
    <text x="719" y="233" font-size="10" font-weight="700" fill="#78350f">Water Squeezed Out ↑</text>
    <text x="719" y="84" font-size="12" font-weight="700" fill="#9f1239">Type IV: Compression</text>
    <text x="719" y="272" font-size="10.5" font-weight="700" fill="#0f172a">Self-weight compaction</text>
    <text x="719" y="290" font-size="10" fill="#475569">Physical solid contact</text>
    <text x="719" y="314" font-size="10" font-weight="600" fill="#9f1239">Eg: Gravity Thickener</text>
  </g>
"""
    return svg_wrap(840, 356, "Four Fundamental Types of Settling (Fitch / Camp Classification)", body)


def build_anaerobic_sludge_digester() -> str:
    body = """
  <!-- Concrete Outer Tank Walls + Conical Bottom -->
  <path d="M 155 140 L 165 140 L 165 316 L 365 372 L 445 372 L 645 316 L 645 140 L 655 140 L 655 324 L 452 382 L 358 382 L 155 324 Z" fill="url(#conc)" stroke="#0f172a" stroke-width="1.8" />
  <!-- Floating Gas Holder Cover -->
  <path d="M 176 144 C 245 78 565 78 634 144 Z" fill="#fef2f2" stroke="#be123c" stroke-width="2.2" />
  <path d="M 405 94 L 405 56 L 560 56" fill="none" stroke="#be123c" stroke-width="3" marker-end="url(#arr-red)" />
  <text x="568" y="60" font-size="11.5" font-weight="700" fill="#be123c">Biogas (65–70% CH₄, 30–35% CO₂)</text>

  <!-- Layered Digestion Zones -->
  <rect x="166" y="144" width="478" height="32" fill="#e2e8f0" />
  <text x="405" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">Scum Layer (Gas Release Zone)</text>

  <rect x="166" y="176" width="478" height="58" fill="url(#water)" />
  <rect x="236" y="194" width="338" height="22" rx="4" fill="#ffffff" fill-opacity="0.88" />
  <text x="405" y="209" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">Supernatant Liquor Zone (Returned to Plant Head)</text>

  <rect x="166" y="234" width="478" height="82" fill="#fef3c7" />
  <text x="405" y="278" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">Actively Digesting Sludge Zone (35 °C Mesophilic, pH 6.8–7.2)</text>

  <polygon points="166,316 365,372 445,372 644,316" fill="url(#sludge)" stroke="#78350f" stroke-width="1.4" />
  <rect x="275" y="332" width="260" height="20" rx="3" fill="#ffffff" fill-opacity="0.88" />
  <text x="405" y="346" text-anchor="middle" font-size="11" font-weight="700" fill="#78350f">Digested Stabilized Sludge (1:4–1:6 Cone)</text>

  <!-- Feed, Supernatant & Digested Sludge Pipes -->
  <line x1="65" y1="264" x2="160" y2="264" stroke="#b45309" stroke-width="3" marker-end="url(#arr-amber)" />
  <text x="58" y="236" text-anchor="start" font-size="10.5" font-weight="700" fill="#92400e">Raw Thickened</text>
  <text x="58" y="250" text-anchor="start" font-size="10.5" font-weight="700" fill="#92400e">Sludge (4–6%)</text>

  <line x1="645" y1="204" x2="738" y2="204" stroke="#0284c7" stroke-width="2.6" marker-end="url(#arr-blue)" />
  <text x="742" y="200" font-size="10.5" font-weight="700" fill="#0369a1">Supernatant</text>
  <text x="742" y="214" font-size="10.5" font-weight="700" fill="#0369a1">Return</text>

  <!-- External Heat Exchanger & Mixing Recirculation Loop -->
  <path d="M 645 276 L 700 276 L 700 326 L 615 326" fill="none" stroke="#be123c" stroke-width="2" marker-end="url(#arr-red)" />
  <rect x="668" y="284" width="136" height="32" rx="5" fill="#fef2f2" stroke="#be123c" stroke-width="1.4" />
  <text x="736" y="298" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9f1239">External Heat Exchanger</text>
  <text x="736" y="311" text-anchor="middle" font-size="9" font-weight="600" fill="#881337">(Sludge Heated to 35 °C)</text>

  <path d="M 405 382 L 405 406 L 605 406" fill="none" stroke="#78350f" stroke-width="3.2" marker-end="url(#arr-amber)" />
  <text x="613" y="410" font-size="11.5" font-weight="700" fill="#78350f">Digested Sludge → Drying Beds</text>
  <rect x="28" y="388" width="290" height="28" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" />
  <text x="173" y="406" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">HRT 15–30 d (Std) | 10–15 d (High-Rate) | VS ↓ 50%</text>
"""
    return svg_wrap(840, 428, "Anaerobic Sludge Digester — Stratified Zones &amp; Methane Gas Recovery", body)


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
    print(f"✓ Regenerated & XML-validated {len(diagrams)} CAD-hatched SVG diagrams in {OUT_DIR}")


if __name__ == "__main__":
    main()
