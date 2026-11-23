"""
Vector SVG Engineering Diagrams Suite for Structural Analysis - II: 2026 Examination Paper.
Strictly adheres to:
1. 4-Tier Vertical Zoning (No overlapping text or arrows)
2. Engineering Accuracy (Supports, loadings, FBDs, SFD, BMD, ILD, Plastic Mechanisms)
"""

def get_defs():
    return """<defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
      <marker id="arr-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#3b82f6"/>
      </marker>
      <marker id="arr-amber" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto">
        <path d="M 0 2 L 8 5 L 0 8 z" fill="#f59e0b"/>
      </marker>
      <marker id="arr-dim" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">
        <path d="M 0 2 L 8 5 L 0 8 z" fill="#64748b"/>
      </marker>
      <pattern id="hatch-pat" width="8" height="8" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
        <line x1="0" y1="0" x2="0" y2="8" stroke="#94a3b8" stroke-width="1.5"/>
      </pattern>
    </defs>"""

def wrap_box(svg_str, caption):
    return f'<div class="sol-diagram-box">\n  {svg_str}\n  <span class="sol-diagram-caption">{caption}</span>\n</div>'

# =========================================================================
# 2026-Q1a: Two-Hinged Semicircular Arch (R = 8m, Load at 2m from left)
# =========================================================================
def diag_2026_q1a():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Arch Springing Axis -->
    <line x1="80" y1="180" x2="460" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Semicircular Arch Rib: Center at (270, 180), R = 150 px -->
    <path d="M 120 180 A 150 150 0 0 1 420 180" fill="none" stroke="currentColor" stroke-width="4"/>
    
    <!-- Springing Supports A & B -->
    <polygon points="120,180 110,196 130,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="120" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>
    <line x1="102" y1="196" x2="138" y2="196" stroke="currentColor" stroke-width="2"/>
    
    <polygon points="420,180 410,196 430,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="420" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>
    <line x1="402" y1="196" x2="438" y2="196" stroke="currentColor" stroke-width="2"/>
    
    <!-- Load at x = 2m: angle alpha = acos(6/8) = 41.41 deg -->
    <!-- Position: x = 270 - 150*cos(41.41 deg) = 270 - 112.5 = 157.5, y = 180 - 150*sin(41.41 deg) = 180 - 99.2 = 80.8 -->
    <circle cx="157.5" cy="80.8" r="3" fill="#ef4444"/>
    <line x1="157.5" y1="36" x2="157.5" y2="76" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="157.5" y="30" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">W = 10 kN</text>
    
    <!-- Radial line from center to load -->
    <line x1="270" y1="180" x2="157.5" y2="80.8" stroke="#64748b" stroke-width="1" stroke-dasharray="3,3"/>
    <path d="M 195 180 A 75 75 0 0 0 213.7 130.4" fill="none" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="225" y="165" fill="#f59e0b" font-size="11" font-weight="700">α = 41.4°</text>
    <text x="200" y="115" fill="#64748b" font-size="11" font-weight="600">R = 8 m</text>
    
    <!-- Dimension from left end (2m) -->
    <line x1="120" y1="190" x2="157.5" y2="190" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="139" y="205" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">2 m</text>
    
    <!-- Horizontal Thrust Arrows -->
    <line x1="75" y1="180" x2="112" y2="180" stroke="#10b981" stroke-width="2" marker-end="url(#arr-green)"/>
    <text x="50" y="174" fill="#10b981" font-size="11" font-weight="700">H = 1.39 kN</text>
    <line x1="465" y1="180" x2="428" y2="180" stroke="#10b981" stroke-width="2" marker-end="url(#arr-green)"/>
    <text x="440" y="174" fill="#10b981" font-size="11" font-weight="700">H = 1.39 kN</text>
    
    <!-- Node Labels -->
    <text x="105" y="175" fill="currentColor" font-size="13" font-weight="700">A</text>
    <text x="430" y="175" fill="currentColor" font-size="13" font-weight="700">B</text>
    <text x="270" y="24" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">Crown C (Rise R = 8m)</text>
  </svg>"""
    return wrap_box(svg, "Two-Hinged Semicircular Arch (R = 8m) with 10 kN Point Load & Horizontal Thrust Reactions")

# =========================================================================
# 2026-Q1b: Combined Arch Thrust (Temperature Rise, Rib Shortening, Support Yield)
# =========================================================================
def diag_2026_q1b():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Arch Springing Axis -->
    <line x1="80" y1="160" x2="460" y2="160" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Original Arch Rib -->
    <path d="M 120 160 Q 270 40 420 160" fill="none" stroke="currentColor" stroke-width="3.5"/>
    
    <!-- Expanded / Deformed Arch Profile under Temperature Rise -->
    <path d="M 120 160 Q 270 28 420 160" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,3"/>
    <text x="270" y="22" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">Thermal Crown Elevation (+Δh = l·α·T)</text>
    
    <!-- Support Yielding at Right Abutment -->
    <line x1="420" y1="160" x2="455" y2="160" stroke="#3b82f6" stroke-width="2.5" marker-end="url(#arr-blue)"/>
    <text x="438" y="150" fill="#3b82f6" font-size="11" font-weight="700">Yield Δ</text>
    
    <!-- Resulting Inward Horizontal Thrust H -->
    <line x1="75" y1="160" x2="112" y2="160" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="65" y="152" fill="#10b981" font-size="11" font-weight="700">H_net</text>
    
    <!-- Formula Summary Box -->
    <rect x="70" y="172" width="400" height="24" rx="4" fill="hsl(var(--secondary))"/>
    <text x="270" y="188" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">H = [∫(M₀y/EI₀)dx + l·α·T - Δ] / [∫(y²/EI₀)dx + l/(A_m·E)]</text>
  </svg>"""
    return wrap_box(svg, "Arch Kinematics: Combined Temperature Rise, Rib Shortening, and Lateral Abutment Yielding")

# =========================================================================
# 2026-Q1c: Reaction Locus for Two-Hinged Semicircular Arch
# =========================================================================
def diag_2026_q1c():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Arch Springing Baseline -->
    <line x1="90" y1="180" x2="450" y2="180" stroke="#64748b" stroke-width="1.5"/>
    
    <!-- Semicircular Arch Rib -->
    <path d="M 120 180 A 150 150 0 0 1 420 180" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="3,3"/>
    
    <!-- Reaction Locus Line: y_L = π·R/2 ≈ 1.57 R (Horizontal Straight Line) -->
    <line x1="80" y1="45" x2="460" y2="45" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="6,4"/>
    <text x="270" y="36" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">Reaction Locus: y = πR / 2 ≈ 1.57 R (Horizontal Straight Line)</text>
    
    <circle cx="270" cy="45" r="4.5" fill="#ef4444"/>
    <text x="270" y="62" fill="#ef4444" font-size="10" font-weight="600" text-anchor="middle">Constant Height y = 1.57 R (Independent of load position α)</text>
    
    <!-- Reaction lines intersecting exactly on locus -->
    <line x1="120" y1="180" x2="270" y2="45" stroke="#10b981" stroke-width="2"/>
    <line x1="420" y1="180" x2="270" y2="45" stroke="#10b981" stroke-width="2"/>
    <text x="175" y="125" fill="#10b981" font-size="11" font-weight="700">R_A</text>
    <text x="355" y="125" fill="#10b981" font-size="11" font-weight="700">R_B</text>
    
    <!-- Node Labels -->
    <text x="105" y="185" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="430" y="185" fill="currentColor" font-size="12" font-weight="700">B</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Reaction Locus for Two-Hinged Semicircular Arch Showing Intersection Envelope of Support Reactions")

# =========================================================================
# 2026-Q1d: Two-Hinged Parabolic Arch (L = 30m, h = 6m, 30kN, 20kN, UDL 10kN/m)
# =========================================================================
def diag_2026_q1d_loading():
    svg = f"""<svg viewBox="0 0 540 230" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Dimensions Top Tier (y = 15-28) -->
    <line x1="70" y1="20" x2="210" y2="20" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="140" y="15" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">10 m</text>
    <line x1="210" y1="20" x2="270" y2="20" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="240" y="15" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">5 m</text>
    <line x1="270" y1="20" x2="470" y2="20" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="370" y="15" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">15 m</text>
    
    <!-- Load Tier (y = 40-75) -->
    <!-- Point load 30 kN at x = 10m (px = 203) -->
    <text x="203" y="45" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">30 kN</text>
    <line x1="203" y1="50" x2="203" y2="92" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    
    <!-- Point load 20 kN at x = 15m (Crown px = 270) -->
    <text x="270" y="45" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">20 kN</text>
    <line x1="270" y1="50" x2="270" y2="82" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    
    <!-- UDL 10 kN/m on Left Half (70 to 270) -->
    <text x="140" y="60" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">UDL 10 kN/m</text>
    <path d="M 70 85 Q 95 70 120 85 Q 145 70 170 85 Q 195 70 220 85 Q 245 70 270 85" fill="none" stroke="#ef4444" stroke-width="1.6"/>
    
    <!-- Parabolic Arch Rib: L = 400 px, h = 100 px (from y=185 to crown y=85) -->
    <!-- Equation: y = 185 - 100 * [4 * (x-70)/400 * (1 - (x-70)/400)] -->
    <path d="M 70 185 Q 270 -15 470 185" fill="none" stroke="currentColor" stroke-width="4"/>
    <line x1="50" y1="185" x2="490" y2="185" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Supports A & B -->
    <polygon points="70,185 60,201 80,201" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="70" cy="185" r="3.5" fill="#fff" stroke="currentColor"/>
    <polygon points="470,185 460,201 480,201" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="470" cy="185" r="3.5" fill="#fff" stroke="currentColor"/>
    
    <!-- Horizontal Thrust Arrows -->
    <line x1="25" y1="185" x2="62" y2="185" stroke="#10b981" stroke-width="2" marker-end="url(#arr-green)"/>
    <text x="15" y="177" fill="#10b981" font-size="11" font-weight="700">H = 138.74 kN</text>
    <line x1="515" y1="185" x2="478" y2="185" stroke="#10b981" stroke-width="2" marker-end="url(#arr-green)"/>
    <text x="480" y="177" fill="#10b981" font-size="11" font-weight="700">H = 138.74 kN</text>
    
    <!-- Labels -->
    <text x="56" y="180" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="480" y="180" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="270" y="112" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Span L = 30m, Rise h = 6m</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Two-Hinged Parabolic Arch (Span 30m, Rise 6m) Loading Schematic")

# =========================================================================
# 2026-Q1d_OR: Two-Hinged Parabolic Arch (L = 20m, h = 6m, Section at 5m)
# =========================================================================
def diag_2026_q1d_or_section():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Section Cut FBD at x = 5m -->
    <g transform="translate(60, 20)">
      <!-- Inclined Arch Rib Segment at theta = 30.96 deg -->
      <line x1="20" y1="140" x2="220" y2="44" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>
      <line x1="20" y1="140" x2="220" y2="140" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,3"/>
      
      <!-- Angle Theta -->
      <path d="M 90 140 A 70 70 0 0 0 83 105" fill="none" stroke="#f59e0b" stroke-width="1.8"/>
      <text x="96" y="125" fill="#f59e0b" font-size="11" font-weight="700">θ = 30.96°</text>
      
      <!-- Normal Thrust N (Along Tangent) -->
      <line x1="160" y1="73" x2="230" y2="39" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
      <text x="235" y="35" fill="#10b981" font-size="12" font-weight="700">N = 20.63 kN</text>
      
      <!-- Radial Shear S (Normal to Tangent) -->
      <line x1="160" y1="73" x2="135" y2="20" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
      <text x="135" y="14" fill="#ef4444" font-size="12" font-weight="700">S = 1.45 kN</text>
      
      <!-- Components H and V_D -->
      <line x1="160" y1="73" x2="225" y2="73" stroke="#3b82f6" stroke-width="1.8" marker-end="url(#arr-blue)"/>
      <text x="195" y="90" fill="#3b82f6" font-size="11" font-weight="600">H = 18.43 kN</text>
      
      <line x1="160" y1="73" x2="160" y2="135" stroke="#3b82f6" stroke-width="1.8" marker-end="url(#arr-blue)"/>
      <text x="105" y="110" fill="#3b82f6" font-size="11" font-weight="600">V_D = 9.38 kN</text>
    </g>
    
    <!-- Vector Formula Box on Right -->
    <rect x="320" y="45" width="200" height="120" rx="6" fill="hsl(var(--card))" stroke="hsl(var(--border) / 0.6)"/>
    <text x="420" y="70" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">Equilibrium Resolution</text>
    <text x="335" y="95" fill="#10b981" font-size="11" font-weight="600">N = H_D·cos θ + V_D·sin θ</text>
    <text x="335" y="115" fill="#10b981" font-size="11" font-weight="700">= 20.63 kN (Thrust)</text>
    <text x="335" y="140" fill="#ef4444" font-size="11" font-weight="600">S = H_D·sin θ - V_D·cos θ</text>
    <text x="335" y="158" fill="#ef4444" font-size="11" font-weight="700">= 1.45 kN (Radial Shear)</text>
  </svg>"""
    return wrap_box(svg, "Free Body Diagram of Section at x = 5m Resolving Normal Thrust (N) and Radial Shear (Q)")

# =========================================================================
# 2026-Q2b: Frame ABCD by Moment Distribution Method (Strict 4-Tier Zoning)
# =========================================================================
def diag_2026_q2b_frame():
    svg = f"""<svg viewBox="0 0 540 280" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}

    <!-- TIER 1: Dimension Lines (y = 16-24) -->
    <!-- Dimension AB (1m + 2m) -->
    <line x1="60" y1="22" x2="113" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="86" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">1 m</text>

    <line x1="113" y1="22" x2="220" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="166" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">2 m</text>

    <!-- Dimension BC (4m) -->
    <line x1="220" y1="22" x2="440" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="330" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">4 m</text>

    <!-- Extension ticks for top dimensions -->
    <line x1="60" y1="18" x2="60" y2="28" stroke="#64748b" stroke-width="1"/>
    <line x1="113" y1="18" x2="113" y2="28" stroke="#64748b" stroke-width="1"/>
    <line x1="220" y1="18" x2="220" y2="28" stroke="#64748b" stroke-width="1"/>
    <line x1="440" y1="18" x2="440" y2="28" stroke="#64748b" stroke-width="1"/>

    <!-- TIER 2: Load Values & Arrows (y = 48-88) -->
    <!-- 90 kN point load on AB -->
    <text x="113" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">90 kN</text>
    <line x1="113" y1="58" x2="113" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- 60 kN/m UDL on BC -->
    <rect x="270" y="38" width="120" height="18" rx="3" fill="hsl(var(--card))" stroke="none"/>
    <text x="330" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">60 kN/m (I)</text>
    <path d="M 220 95 Q 247 75 275 95 Q 302 75 330 95 Q 357 75 385 95 Q 412 75 440 95" fill="none" stroke="#ef4444" stroke-width="2"/>
    <line x1="240" y1="68" x2="240" y2="92" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="300" y1="68" x2="300" y2="92" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="360" y1="68" x2="360" y2="92" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="420" y1="68" x2="420" y2="92" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>

    <!-- TIER 3: Structural Framing Members (y = 96) -->
    <!-- Beam AB -->
    <line x1="60" y1="96" x2="220" y2="96" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <text x="140" y="116" fill="currentColor" font-size="11" font-weight="600">I</text>

    <!-- Beam BC -->
    <line x1="220" y1="96" x2="440" y2="96" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>

    <!-- Column BD -->
    <line x1="220" y1="96" x2="220" y2="236" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>

    <!-- Column BD Dimension Line (x = 265, text at 280) -->
    <line x1="260" y1="96" x2="260" y2="236" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="278" y="170" fill="#64748b" font-size="11" font-weight="600">4 m (2I)</text>
    <line x1="255" y1="96" x2="265" y2="96" stroke="#64748b" stroke-width="1"/>
    <line x1="255" y1="236" x2="265" y2="236" stroke="#64748b" stroke-width="1"/>

    <!-- Support A (Pinned Support) -->
    <polygon points="60,96 50,116 70,116" fill="none" stroke="currentColor" stroke-width="2"/>
    <circle cx="60" cy="96" r="3.5" fill="#ffffff" stroke="currentColor" stroke-width="2"/>
    <line x1="44" y1="116" x2="76" y2="116" stroke="currentColor" stroke-width="2"/>
    <line x1="48" y1="116" x2="42" y2="124" stroke="#94a3b8" stroke-width="1.5"/>
    <line x1="56" y1="116" x2="50" y2="124" stroke="#94a3b8" stroke-width="1.5"/>
    <line x1="64" y1="116" x2="58" y2="124" stroke="#94a3b8" stroke-width="1.5"/>
    <line x1="72" y1="116" x2="66" y2="124" stroke="#94a3b8" stroke-width="1.5"/>

    <!-- Support C (Fixed Support at Wall) -->
    <line x1="440" y1="76" x2="440" y2="116" stroke="currentColor" stroke-width="3"/>
    <rect x="440" y="76" width="14" height="40" fill="url(#hatch-pat)" stroke="#94a3b8" stroke-width="1"/>

    <!-- Support D (Fixed Foundation Base) -->
    <line x1="195" y1="236" x2="245" y2="236" stroke="currentColor" stroke-width="3"/>
    <rect x="195" y="236" width="50" height="14" fill="url(#hatch-pat)" stroke="#94a3b8" stroke-width="1"/>

    <!-- Node Labels -->
    <text x="44" y="90" fill="currentColor" font-size="13" font-weight="700">A</text>
    <text x="210" y="86" fill="currentColor" font-size="14" font-weight="700">B</text>
    <text x="460" y="90" fill="currentColor" font-size="13" font-weight="700">C</text>
    <text x="220" y="266" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle">D</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Continuous Rigid Frame ABCD with Dimensions, Stiffnesses & Loadings")

def diag_2026_q2b_fem():
    svg = f"""<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Member AB Clamped-Hinged FEM -->
    <g transform="translate(10, 15)">
      <text x="110" y="16" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Span AB (Pinned at A, Clamped at B)</text>
      <line x1="20" y1="70" x2="200" y2="70" stroke="currentColor" stroke-width="3.5"/>
      <polygon points="20,70 12,85 28,85" fill="none" stroke="currentColor" stroke-width="1.5"/>
      <circle cx="20" cy="70" r="2.5" fill="#fff" stroke="currentColor"/>
      <line x1="200" y1="52" x2="200" y2="88" stroke="currentColor" stroke-width="2.5"/>
      <line x1="80" y1="40" x2="80" y2="67" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
      <text x="80" y="34" fill="#ef4444" font-size="10" font-weight="700" text-anchor="middle">90 kN</text>
      <path d="M 180 55 A 14 14 0 0 0 180 85" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
      <text x="155" y="105" fill="#f59e0b" font-size="11" font-weight="700">MF'_BA = +40 kNm (CCW)</text>
    </g>

    <!-- Member BC Clamped-Clamped FEM -->
    <g transform="translate(270, 15)">
      <text x="120" y="16" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Span BC (Clamped-Clamped)</text>
      <line x1="20" y1="70" x2="220" y2="70" stroke="currentColor" stroke-width="3.5"/>
      <line x1="20" y1="52" x2="20" y2="88" stroke="currentColor" stroke-width="2.5"/>
      <line x1="220" y1="52" x2="220" y2="88" stroke="currentColor" stroke-width="2.5"/>
      <text x="120" y="34" fill="#ef4444" font-size="10" font-weight="700" text-anchor="middle">60 kN/m</text>
      <line x1="60" y1="45" x2="60" y2="67" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
      <line x1="120" y1="45" x2="120" y2="67" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
      <line x1="180" y1="45" x2="180" y2="67" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
      <path d="M 40 85 A 14 14 0 0 0 40 55" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
      <text x="10" y="105" fill="#f59e0b" font-size="10" font-weight="700">MF_BC = -80 (CW)</text>
      <path d="M 200 55 A 14 14 0 0 0 200 85" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
      <text x="145" y="105" fill="#f59e0b" font-size="10" font-weight="700">MF_CB = +80 (CCW)</text>
    </g>
  </svg>"""
    return wrap_box(svg, "Fig. 2: Fixed End Moments (FEMs) on Isolated Spans AB and BC")

def diag_2026_q2b_joint():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <circle cx="270" cy="100" r="15" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2.5"/>
    <text x="270" y="105" font-size="13" font-weight="700" fill="currentColor" text-anchor="middle">B</text>

    <!-- Stub BA (Left) -->
    <line x1="160" y1="100" x2="255" y2="100" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 210 82 A 18 18 0 0 0 210 118" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
    <rect x="110" y="58" width="125" height="18" rx="3" fill="hsl(var(--card))"/>
    <text x="172" y="72" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">M_BA = +50 kNm</text>

    <!-- Stub BC (Right) -->
    <line x1="285" y1="100" x2="380" y2="100" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 330 118 A 18 18 0 0 0 330 82" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
    <rect x="305" y="58" width="125" height="18" rx="3" fill="hsl(var(--card))"/>
    <text x="367" y="72" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">M_BC = -70 kNm</text>

    <!-- Stub BD (Down) -->
    <line x1="270" y1="115" x2="270" y2="185" stroke="currentColor" stroke-width="5.5" stroke-linecap="round"/>
    <path d="M 288 150 A 18 18 0 0 0 252 150" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arr-amber)"/>
    <rect x="290" y="155" width="125" height="18" rx="3" fill="hsl(var(--card))"/>
    <text x="352" y="169" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">M_BD = +20 kNm</text>

    <!-- Equilibrium Pill -->
    <rect x="120" y="10" width="300" height="32" rx="6" fill="rgba(16, 185, 129, 0.12)" stroke="none"/>
    <text x="270" y="30" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">✓ ΣM_B = +50 - 70 + 20 = 0 (Node Fully Balanced)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 3: Free Body Diagram of Node B Verifying Internal Moment Balance")

def diag_2026_q2b_sfd():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <line x1="50" y1="120" x2="470" y2="120" stroke="currentColor" stroke-width="1.5"/>
    <text x="44" y="124" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="210" y="138" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="475" y="124" fill="currentColor" font-size="12" font-weight="700">C</text>

    <!-- Span AB SFD: +43.33 kN from 0 to 1m, then drops by 90 to -46.67 kN -->
    <polygon points="50,120 50,68 113,68 113,120" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981" stroke-width="1.5"/>
    <text x="81" y="60" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+43.3 kN</text>

    <polygon points="113,120 113,176 210,176 210,120" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="1.5"/>
    <text x="161" y="194" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">-46.7 kN</text>

    <!-- Span BC SFD: starts at +116.25 kN, slopes down linearly to -123.75 kN at C -->
    <polygon points="210,120 210,30 331,120" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981" stroke-width="1.5"/>
    <text x="235" y="24" fill="#10b981" font-size="11" font-weight="700">+116.3 kN</text>

    <polygon points="331,120 460,210 460,120" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="1.5"/>
    <text x="440" y="218" fill="#ef4444" font-size="11" font-weight="700">-123.8 kN</text>
    <circle cx="331" cy="120" r="3" fill="#3b82f6"/>
    <text x="331" y="112" fill="#3b82f6" font-size="10" font-weight="700" text-anchor="middle">V = 0 at 1.94 m</text>
  </svg>"""
    return wrap_box(svg, "Fig. 4: Shear Force Diagram (SFD) of Beams AB & BC (Green = Positive / Red = Negative)")

def diag_2026_q2b_bmd():
    svg = f"""<svg viewBox="0 0 540 240" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <line x1="50" y1="130" x2="470" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="42" y="134" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="210" y="148" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="475" y="134" fill="currentColor" font-size="12" font-weight="700">C</text>

    <!-- Support Moment Shading (Hogging / Negative) -->
    <polygon points="50,130 210,60 210,130" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="1.5"/>
    <polygon points="210,60 460,45 460,130 210,130" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="1.5"/>
    <text x="210" y="48" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">-70.0 kNm</text>
    <text x="460" y="35" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">-85.0 kNm</text>

    <!-- Net Sagging Moment AB (Peak under load at 1m: +43.33 kNm) -->
    <polygon points="50,130 113,178 155,130" fill="rgba(16, 185, 129, 0.25)" stroke="#10b981" stroke-width="2"/>
    <text x="113" y="196" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+43.3 kNm (Sagging)</text>
    <circle cx="155" cy="130" r="3" fill="#3b82f6"/>
    <text x="155" y="122" fill="#3b82f6" font-size="9" font-weight="600" text-anchor="middle">Contraflexure</text>

    <!-- Net Sagging Moment BC (Parabolic curve peak at x=1.94m: +42.5 kNm) -->
    <path d="M 260 130 Q 332 205 405 130 Z" fill="rgba(16, 185, 129, 0.25)" stroke="#10b981" stroke-width="2"/>
    <text x="332" y="195" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+42.5 kNm (Net Max)</text>
    <circle cx="260" cy="130" r="3" fill="#3b82f6"/>
    <circle cx="405" cy="130" r="3" fill="#3b82f6"/>
  </svg>"""
    return wrap_box(svg, "Fig. 5: Bending Moment Diagram (BMD) Showing Sagging (Green) & Support Hogging (Red)")

# =========================================================================
# 2026-Q2b_OR: Continuous Beam with Support Settlement
# =========================================================================
def diag_2026_q2b_or_settlement():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Initial Horizontal Axis (Undeflected) -->
    <line x1="50" y1="70" x2="470" y2="70" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>

    <!-- Support A (Hinged at y=70) -->
    <polygon points="50,70 42,86 58,86" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <circle cx="50" cy="70" r="3" fill="#fff" stroke="currentColor"/>

    <!-- Support B (Settled by delta = 20mm downwards to y=115) -->
    <line x1="260" y1="70" x2="260" y2="115" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    <text x="272" y="95" fill="#ef4444" font-size="11" font-weight="700">δ = 20 mm</text>
    <circle cx="260" cy="115" r="4" fill="#ef4444"/>

    <!-- Support C (Fixed at y=70) -->
    <line x1="470" y1="50" x2="470" y2="90" stroke="currentColor" stroke-width="3"/>
    <rect x="470" y="50" width="12" height="40" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Deflected Elastic Chord Profile -->
    <line x1="50" y1="70" x2="260" y2="115" stroke="#3b82f6" stroke-width="3"/>
    <text x="140" y="112" fill="#3b82f6" font-size="11" font-weight="600">Chord AB (ψ_AB = -0.004 rad)</text>

    <line x1="260" y1="115" x2="470" y2="70" stroke="#3b82f6" stroke-width="3"/>
    <text x="380" y="112" fill="#3b82f6" font-size="11" font-weight="600">Chord BC (ψ_BC = +0.005 rad)</text>

    <!-- Labels -->
    <text x="40" y="65" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="250" y="132" fill="currentColor" font-size="12" font-weight="700">B'</text>
    <text x="485" y="65" fill="currentColor" font-size="12" font-weight="700">C</text>
  </svg>"""
    return wrap_box(svg, "Fig. 2: Deflected Beam Chord Geometry Due to 20mm Sinking at Support B")

# =========================================================================
# 2026-Q3b: Continuous Beam ABC by Stiffness Matrix Method
# =========================================================================
def diag_2026_q3b_beam():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="60" y1="100" x2="480" y2="100" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>

    <!-- Dimension Lines -->
    <line x1="60" y1="30" x2="280" y2="30" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="170" y="24" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Span AB = 10 m (EI)</text>

    <line x1="280" y1="30" x2="480" y2="30" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="380" y="24" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Span BC = 8 m (EI)</text>

    <!-- Point load 72 kN at midspan AB (x = 170) -->
    <line x1="170" y1="50" x2="170" y2="94" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="170" y="44" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">72 kN</text>

    <!-- UDL 36 kN/m on BC (280 to 480) -->
    <text x="380" y="55" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">UDL 36 kN/m</text>
    <path d="M 280 98 Q 305 80 330 98 Q 355 80 380 98 Q 405 80 430 98 Q 455 80 480 98" fill="none" stroke="#ef4444" stroke-width="1.8"/>

    <!-- Support A (Roller), B (Roller), C (Roller) -->
    <polygon points="60,100 52,116 68,116" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <polygon points="280,100 272,116 288,116" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <polygon points="480,100 472,116 488,116" fill="none" stroke="currentColor" stroke-width="1.5"/>

    <!-- Active DOF: Rotation at B -->
    <path d="M 270 85 A 15 15 0 0 1 290 85" fill="none" stroke="#3b82f6" stroke-width="2.5" marker-end="url(#arr-blue)"/>
    <text x="280" y="74" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Active DOF θ_B</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Continuous Beam ABC Loading & Active Degree of Freedom (θ_B)")

# =========================================================================
# 2026-Q4a: ILD for Two-Hinged Parabolic Arch (L = 12m, h = 2m)
# =========================================================================
def diag_2026_q4a_ild():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="60" y1="140" x2="480" y2="140" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="144" fill="currentColor" font-size="11" font-weight="700">A</text>
    <text x="485" y="144" fill="currentColor" font-size="11" font-weight="700">B</text>
    
    <!-- Parabolic ILD for H (Peak at crown x=6m: 5L/8h = 0.9375) -->
    <!-- Scaled: L = 420 px, peak = 80 px upwards to y = 60 -->
    <path d="M 60 140 Q 270 60 480 140" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2.5"/>
    <circle cx="270" cy="100" r="3.5" fill="#3b82f6"/>
    <text x="270" y="85" fill="#3b82f6" font-size="12" font-weight="700" text-anchor="middle">Max Ordinate η_H = 0.9375</text>
    <text x="270" y="160" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">ILD for Horizontal Thrust (H)</text>
  </svg>"""
    return wrap_box(svg, "Influence Line Diagram (ILD) for Horizontal Thrust (H) of Two-Hinged Parabolic Arch")

# =========================================================================
# 2026-Q5a_i: Plastic Stress Distributions (Rectangular & Circular)
# =========================================================================
def diag_2026_q5a_stress():
    svg = f"""<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Rectangular Section: Left side (10 to 240) -->
    <g transform="translate(20, 20)">
      <rect x="20" y="20" width="50" height="100" fill="none" stroke="currentColor" stroke-width="2"/>
      <text x="45" y="135" fill="currentColor" font-size="10" font-weight="600" text-anchor="middle">b × d</text>
      
      <!-- Elastic Stress Profile -->
      <line x1="110" y1="20" x2="110" y2="120" stroke="#64748b" stroke-width="1"/>
      <polygon points="110,70 135,20 110,20" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444"/>
      <polygon points="110,70 85,120 110,120" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981"/>
      <text x="110" y="135" fill="currentColor" font-size="10" font-weight="600" text-anchor="middle">Elastic (Z)</text>
      
      <!-- Plastic Stress Block -->
      <line x1="180" y1="20" x2="180" y2="120" stroke="#64748b" stroke-width="1"/>
      <rect x="180" y="20" width="30" height="50" fill="rgba(239, 68, 68, 0.3)" stroke="#ef4444"/>
      <rect x="150" y="70" width="30" height="50" fill="rgba(16, 185, 129, 0.3)" stroke="#10b981"/>
      <text x="180" y="135" fill="currentColor" font-size="10" font-weight="700" text-anchor="middle">Plastic (S = 1.50)</text>
    </g>

    <!-- Circular Section: Right side (270 to 500) -->
    <g transform="translate(280, 20)">
      <circle cx="50" cy="70" r="50" fill="none" stroke="currentColor" stroke-width="2"/>
      <text x="50" y="135" fill="currentColor" font-size="10" font-weight="600" text-anchor="middle">Diameter D</text>
      
      <!-- Plastic Stress Block -->
      <line x1="150" y1="20" x2="150" y2="120" stroke="#64748b" stroke-width="1"/>
      <rect x="150" y="20" width="32" height="50" fill="rgba(239, 68, 68, 0.3)" stroke="#ef4444"/>
      <rect x="118" y="70" width="32" height="50" fill="rgba(16, 185, 129, 0.3)" stroke="#10b981"/>
      <text x="150" y="135" fill="currentColor" font-size="10" font-weight="700" text-anchor="middle">Plastic (S = 1.70)</text>
    </g>
  </svg>"""
    return wrap_box(svg, "Comparison of Elastic vs Fully Plastic Stress Distributions for Rectangular and Circular Sections")

# =========================================================================
# 2026-Q5a_ii: Portal Frame Fig. 5 Collapse Mechanisms
# =========================================================================
def diag_2026_q5a_ii_mechanisms():
    svg = f"""<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Mechanism 1: Beam Mechanism (Left) -->
    <g transform="translate(10, 10)">
      <text x="80" y="18" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">1. Beam Mechanism</text>
      <line x1="20" y1="130" x2="20" y2="40" stroke="currentColor" stroke-width="2.5"/>
      <line x1="140" y1="130" x2="140" y2="40" stroke="currentColor" stroke-width="2.5"/>
      <!-- Sagging Beam with Central Hinge -->
      <line x1="20" y1="40" x2="80" y2="70" stroke="#ef4444" stroke-width="3"/>
      <line x1="80" y1="70" x2="140" y2="40" stroke="#ef4444" stroke-width="3"/>
      <!-- Plastic Hinges -->
      <circle cx="20" cy="40" r="4.5" fill="#ef4444"/>
      <circle cx="80" cy="70" r="4.5" fill="#ef4444"/>
      <circle cx="140" cy="40" r="4.5" fill="#ef4444"/>
      <text x="80" y="145" fill="#ef4444" font-size="10" font-weight="700" text-anchor="middle">W_c = 2.67 Mp/L</text>
    </g>

    <!-- Mechanism 2: Sway Mechanism (Center) -->
    <g transform="translate(180, 10)">
      <text x="80" y="18" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">2. Sway Mechanism</text>
      <line x1="20" y1="130" x2="45" y2="40" stroke="#3b82f6" stroke-width="2.5"/>
      <line x1="140" y1="130" x2="165" y2="40" stroke="#3b82f6" stroke-width="2.5"/>
      <line x1="45" y1="40" x2="165" y2="40" stroke="#3b82f6" stroke-width="3"/>
      <!-- Plastic Hinges at 4 Corners -->
      <circle cx="20" cy="130" r="4.5" fill="#3b82f6"/>
      <circle cx="45" cy="40" r="4.5" fill="#3b82f6"/>
      <circle cx="140" cy="130" r="4.5" fill="#3b82f6"/>
      <circle cx="165" cy="40" r="4.5" fill="#3b82f6"/>
      <text x="90" y="145" fill="#3b82f6" font-size="10" font-weight="700" text-anchor="middle">W_c = 4.00 Mp/L</text>
    </g>

    <!-- Mechanism 3: Combined Mechanism (Right - Critical) -->
    <g transform="translate(360, 10)">
      <text x="80" y="18" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">3. Combined (Critical)</text>
      <line x1="20" y1="130" x2="45" y2="40" stroke="#10b981" stroke-width="2.5"/>
      <line x1="140" y1="130" x2="165" y2="40" stroke="#10b981" stroke-width="2.5"/>
      <line x1="45" y1="40" x2="105" y2="70" stroke="#10b981" stroke-width="3"/>
      <line x1="105" y1="70" x2="165" y2="40" stroke="#10b981" stroke-width="3"/>
      <!-- Plastic Hinges -->
      <circle cx="20" cy="130" r="4.5" fill="#10b981"/>
      <circle cx="105" cy="70" r="4.5" fill="#10b981"/>
      <circle cx="165" cy="40" r="4.5" fill="#10b981"/>
      <circle cx="140" cy="130" r="4.5" fill="#10b981"/>
      <text x="90" y="145" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">W_c = 2.29 Mp/L (Min)</text>
    </g>
  </svg>"""
    return wrap_box(svg, "Plastic Collapse Mechanisms for Portal Frame Fig. 5 (Combined Mode is Critical)")

# =========================================================================
# 2026-Q5_OR_i: T-Section Fig. 6 (Flange 50x10, Web 15x40)
# =========================================================================
def diag_2026_q5_or_i_tsection():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Left: T-Section Dimensions -->
    <g transform="translate(60, 20)">
      <!-- Flange 50 x 10 mm -->
      <rect x="50" y="20" width="100" height="25" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
      <text x="100" y="14" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">50 mm</text>
      <text x="162" y="36" fill="#64748b" font-size="10" font-weight="600">10 mm</text>
      
      <!-- Web 15 x 40 mm -->
      <rect x="85" y="45" width="30" height="100" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
      <text x="100" y="160" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">15 mm</text>
      <text x="125" y="100" fill="#64748b" font-size="10" font-weight="600">40 mm</text>
      
      <!-- Plastic Equal Area Neutral Axis (y_p = 23.33 mm from top) -->
      <!-- Scaled: 20 + 25 + (3.33/40)*100 = 20 + 25 + 8.3 = 53.3 px -->
      <line x1="20" y1="53.3" x2="180" y2="53.3" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,3"/>
      <text x="10" y="56" fill="#ef4444" font-size="10" font-weight="700">PNA</text>
    </g>

    <!-- Right: Fully Plastic Stress Block -->
    <g transform="translate(300, 20)">
      <line x1="70" y1="20" x2="70" y2="145" stroke="#64748b" stroke-width="1.5"/>
      <!-- Compression block (+fy) -->
      <rect x="70" y="20" width="50" height="33.3" fill="rgba(239, 68, 68, 0.25)" stroke="#ef4444"/>
      <text x="95" y="40" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">+f_y (Comp)</text>
      <text x="130" y="38" fill="#64748b" font-size="10">y_1 = 12.3mm</text>
      
      <!-- Tension block (-fy) -->
      <rect x="20" y="53.3" width="50" height="91.7" fill="rgba(16, 185, 129, 0.25)" stroke="#10b981"/>
      <text x="45" y="105" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">-f_y (Tens)</text>
      <text x="130" y="105" fill="#64748b" font-size="10">y_2 = 18.3mm</text>
      
      <text x="70" y="165" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Z_p = A/2 · (y_1 + y_2) = 16,875 mm³</text>
    </g>
  </svg>"""
    return wrap_box(svg, "Fig. 6: T-Section Dimensions, Plastic Neutral Axis (PNA) and Fully Plastic Stress Blocks")

# =========================================================================
# 2026-Q3b_OR: Beam Fig. 4 Flexibility Matrix Method
# =========================================================================
def diag_2026_q3b_or_beam():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Dimensions -->
    <line x1="60" y1="22" x2="160" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="110" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">5 m</text>
    <line x1="160" y1="22" x2="260" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="210" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">5 m</text>
    <line x1="260" y1="22" x2="365" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="312" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">5 m</text>
    <line x1="365" y1="22" x2="470" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="417" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">5 m</text>

    <!-- Point load 24 kN on AB (x = 160) -->
    <text x="160" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">24 kN</text>
    <line x1="160" y1="58" x2="160" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- Point load 12 kN on BC (x = 365) -->
    <text x="365" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">12 kN</text>
    <line x1="365" y1="58" x2="365" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- Beam Line AC -->
    <line x1="60" y1="96" x2="470" y2="96" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <text x="160" y="115" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Span AB = 10m (I)</text>
    <text x="365" y="115" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Span BC = 10m (2I)</text>

    <!-- Support A (Fixed Support at Left Wall) -->
    <line x1="60" y1="76" x2="60" y2="116" stroke="currentColor" stroke-width="3"/>
    <rect x="46" y="76" width="14" height="40" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Support B (Roller) -->
    <polygon points="260,96 252,112 268,112" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="260" cy="96" r="3" fill="#fff" stroke="currentColor"/>

    <!-- Support C (Roller) -->
    <polygon points="470,96 462,112 478,112" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="470" cy="96" r="3" fill="#fff" stroke="currentColor"/>

    <!-- Redundant Reactions Coordinates (R_B and R_C) -->
    <line x1="260" y1="145" x2="260" y2="118" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="270" y="135" fill="#3b82f6" font-size="11" font-weight="700">R_1 = R_B</text>
    <line x1="470" y1="145" x2="470" y2="118" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="480" y="135" fill="#3b82f6" font-size="11" font-weight="700">R_2 = R_C</text>

    <!-- Node Labels -->
    <text x="35" y="90" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="250" y="86" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="480" y="90" fill="currentColor" font-size="12" font-weight="700">C</text>
  </svg>"""
    return wrap_box(svg, "Fig. 4: Continuous Beam AC Fixed at A with Concentrated Loads and Redundant Supports B & C")

# =========================================================================
# 2026-Q4a_OR: ILD for Continuous Beam ABC (7m, 5m)
# =========================================================================
def diag_2026_q4a_or_ild():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="50" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="44" y="134" fill="currentColor" font-size="11" font-weight="700">A</text>
    <text x="300" y="145" fill="currentColor" font-size="11" font-weight="700">B (7m)</text>
    <text x="485" y="134" fill="currentColor" font-size="11" font-weight="700">C (12m)</text>

    <!-- Müller-Breslau Elastic Curve for Support Reaction R_A -->
    <path d="M 50 50 Q 170 75 300 130 Q 390 165 480 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <polygon points="50,130 50,50 170,75 300,130" fill="rgba(16, 185, 129, 0.15)"/>
    <path d="M 300 130 Q 390 165 480 130 Z" fill="rgba(239, 68, 68, 0.15)"/>

    <circle cx="50" cy="50" r="3.5" fill="#10b981"/>
    <text x="50" y="40" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+1.000</text>
    <circle cx="170" cy="78" r="3" fill="#10b981"/>
    <text x="170" y="68" fill="#10b981" font-size="10" font-weight="600" text-anchor="middle">+0.571</text>
    <circle cx="390" cy="155" r="3" fill="#ef4444"/>
    <text x="390" y="175" fill="#ef4444" font-size="10" font-weight="600" text-anchor="middle">-0.142</text>

    <text x="270" y="200" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Müller-Breslau Influence Line Diagram for Support Reaction R_A</text>
  </svg>"""
    return wrap_box(svg, "Influence Line Diagram (ILD) for Left Support Reaction R_A of Continuous Beam ABC")

