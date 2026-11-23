"""
Vector SVG Engineering Diagrams Suite for Structural Analysis - II: 2024 Examination Paper.
Strictly adheres to:
1. 4-Tier Vertical Zoning (No overlapping text or arrows)
2. Engineering Accuracy (Supports, loadings, FBDs, SFD, BMD, ILD, Plastic Cross-Sections, FEM)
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
# 2024-Q1 & Q2: Portal Frame Fig. 1 (Columns 4m, 5m, loads 48kN, 96kN)
# =========================================================================
def diag_2024_q1_frame():
    svg = f"""<svg viewBox="0 0 540 290" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Beam Dimensions (y = 16-24) -->
    <line x1="120" y1="22" x2="250" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="185" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">3 m</text>
    <line x1="250" y1="22" x2="380" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="315" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">3 m</text>
    
    <!-- Vertical Point Load 96 kN on Beam BC -->
    <text x="250" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">96 kN</text>
    <line x1="250" y1="58" x2="250" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    
    <!-- Beam BC (y = 96) -->
    <line x1="120" y1="96" x2="380" y2="96" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
    <text x="250" y="115" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Beam BC (2I)</text>
    
    <!-- Column AB: Height 4m (y=96 to 236) -->
    <line x1="120" y1="96" x2="120" y2="236" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <!-- Lateral Load 48 kN on Column AB (at y = 131, which is 1m below B) -->
    <line x1="45" y1="131" x2="114" y2="131" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="75" y="122" fill="#ef4444" font-size="11" font-weight="700">48 kN</text>
    <!-- Column AB Height Dimensions -->
    <line x1="105" y1="96" x2="105" y2="131" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="95" y="118" fill="#64748b" font-size="9" text-anchor="end">1 m</text>
    <line x1="105" y1="131" x2="105" y2="236" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="95" y="188" fill="#64748b" font-size="9" text-anchor="end">3 m</text>
    
    <!-- Column CD: Height 5m (y=96 to 271) -->
    <line x1="380" y1="96" x2="380" y2="271" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <!-- Column CD Height Dimension -->
    <line x1="395" y1="96" x2="395" y2="271" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="410" y="188" fill="#64748b" font-size="11" font-weight="600">5 m (I)</text>
    
    <!-- Fixed Support at Base A -->
    <line x1="95" y1="236" x2="145" y2="236" stroke="currentColor" stroke-width="3"/>
    <rect x="95" y="236" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>
    
    <!-- Fixed Support at Base D -->
    <line x1="355" y1="271" x2="405" y2="271" stroke="currentColor" stroke-width="3"/>
    <rect x="355" y="271" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>
    
    <!-- Node Labels -->
    <text x="110" y="86" fill="currentColor" font-size="13" font-weight="700">B</text>
    <text x="390" y="86" fill="currentColor" font-size="13" font-weight="700">C</text>
    <text x="120" y="260" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">A (Fixed)</text>
    <text x="380" y="295" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">D (Fixed)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Non-Symmetrical Portal Frame ABCD with Lateral & Transverse Loads")

def diag_2024_q1_sway():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Initial Frame Axis (Dashed) -->
    <line x1="120" y1="70" x2="380" y2="70" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    <line x1="120" y1="70" x2="120" y2="190" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    <line x1="380" y1="70" x2="380" y2="210" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Lateral Drift Delta at Roof Level -->
    <line x1="120" y1="70" x2="160" y2="70" stroke="#3b82f6" stroke-width="2" marker-end="url(#arr-blue)"/>
    <text x="140" y="60" fill="#3b82f6" font-size="11" font-weight="700">Δ</text>
    <line x1="380" y1="70" x2="420" y2="70" stroke="#3b82f6" stroke-width="2" marker-end="url(#arr-blue)"/>
    <text x="400" y="60" fill="#3b82f6" font-size="11" font-weight="700">Δ</text>
    
    <!-- Sway Deformed Shape -->
    <!-- Column AB: rotated by psi_AB = Delta / 4 -->
    <line x1="120" y1="190" x2="160" y2="70" stroke="#ef4444" stroke-width="3"/>
    <!-- Beam BC: translated horizontally -->
    <line x1="160" y1="70" x2="420" y2="70" stroke="#ef4444" stroke-width="3.5"/>
    <!-- Column CD: rotated by psi_CD = Delta / 5 -->
    <line x1="380" y1="210" x2="420" y2="70" stroke="#ef4444" stroke-width="3"/>
    
    <!-- Sway Chord Angles -->
    <text x="100" y="130" fill="#ef4444" font-size="10" font-weight="600">ψ_AB = Δ/4</text>
    <text x="430" y="140" fill="#ef4444" font-size="10" font-weight="600">ψ_CD = Δ/5</text>
    <text x="290" y="90" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Pure Sway Mode (Chord Rotation)</text>
  </svg>"""
    return wrap_box(svg, "Sway Deflected Profile of Portal Frame ABCD (Columns Drift Horizontally by Δ)")

# =========================================================================
# 2024-Q3: Two-Hinged Parabolic Arch Fig. 2 (L = 25m, h = 5m)
# =========================================================================
def diag_2024_q3_arch():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Dimension Tier (y = 18-24) -->
    <line x1="70" y1="22" x2="270" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="170" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">12.5 m (Left Half)</text>
    <line x1="270" y1="22" x2="470" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="370" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">12.5 m (Right Half)</text>

    <!-- Point Load 50 kN at Crown -->
    <text x="270" y="48" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">50 kN</text>
    <line x1="270" y1="54" x2="270" y2="82" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- UDL 20 kN/m on Left Half (70 to 270) -->
    <text x="170" y="58" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">20 kN/m</text>
    <path d="M 70 85 Q 95 70 120 85 Q 145 70 170 85 Q 195 70 220 85 Q 245 70 270 85" fill="none" stroke="#ef4444" stroke-width="1.8"/>

    <!-- Parabolic Arch Rib: L = 400 px, h = 95 px (y=180 to crown y=85) -->
    <path d="M 70 180 Q 270 -10 470 180" fill="none" stroke="currentColor" stroke-width="4"/>
    <line x1="50" y1="180" x2="490" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>

    <!-- Hinged Supports A & B -->
    <polygon points="70,180 60,196 80,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="70" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>
    <polygon points="470,180 460,196 480,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="470" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>

    <!-- Horizontal Thrust Arrows -->
    <line x1="25" y1="180" x2="62" y2="180" stroke="#10b981" stroke-width="2.2" marker-end="url(#arr-green)"/>
    <text x="15" y="172" fill="#10b981" font-size="11" font-weight="700">H = 205.08 kN</text>
    <line x1="515" y1="180" x2="478" y2="180" stroke="#10b981" stroke-width="2.2" marker-end="url(#arr-green)"/>
    <text x="475" y="172" fill="#10b981" font-size="11" font-weight="700">H = 205.08 kN</text>

    <!-- Labels -->
    <text x="54" y="175" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="480" y="175" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="270" y="105" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">Crown C (Rise h = 5m)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 2: Two-Hinged Parabolic Arch (Span 25m, Rise 5m) with Left-Half UDL & Crown Point Load")

# =========================================================================
# 2024-Q4: Beam Fig. 3 Flexibility Matrix Method
# =========================================================================
def diag_2024_q4_beam():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Dimensions -->
    <line x1="60" y1="22" x2="260" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="160" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Span AB = 6 m (I)</text>
    <line x1="260" y1="22" x2="393" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="326" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">4 m</text>
    <line x1="393" y1="22" x2="460" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="426" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">2 m</text>

    <!-- Point load 60 kN on BC -->
    <text x="393" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">60 kN</text>
    <line x1="393" y1="58" x2="393" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- UDL 10 kN/m on AB -->
    <text x="160" y="54" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">10 kN/m</text>
    <path d="M 60 92 Q 85 75 110 92 Q 135 75 160 92 Q 185 75 210 92 Q 235 75 260 92" fill="none" stroke="#ef4444" stroke-width="1.8"/>

    <!-- Continuous Beam Line AC -->
    <line x1="60" y1="96" x2="460" y2="96" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>

    <!-- Support A (Fixed at Left Wall) -->
    <line x1="60" y1="76" x2="60" y2="116" stroke="currentColor" stroke-width="3"/>
    <rect x="46" y="76" width="14" height="40" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Support B (Roller) -->
    <polygon points="260,96 252,112 268,112" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="260" cy="96" r="3" fill="#fff" stroke="currentColor"/>

    <!-- Support C (Roller) -->
    <polygon points="460,96 452,112 468,112" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="460" cy="96" r="3" fill="#fff" stroke="currentColor"/>

    <!-- Redundant Reaction Coordinate Arrows -->
    <line x1="260" y1="145" x2="260" y2="118" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="270" y="135" fill="#3b82f6" font-size="11" font-weight="700">R_1 = R_B</text>
    <line x1="460" y1="145" x2="460" y2="118" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="470" y="135" fill="#3b82f6" font-size="11" font-weight="700">R_2 = R_C</text>

    <!-- Labels -->
    <text x="35" y="90" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="250" y="86" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="470" y="90" fill="currentColor" font-size="12" font-weight="700">C</text>
  </svg>"""
    return wrap_box(svg, "Fig. 3: Continuous Beam ABC Loading & Primary Redundant Release Coordinates (R_B, R_C)")

# =========================================================================
# 2024-Q5: Portal Frame Fig. 4 by Column Analogy Method
# =========================================================================
def diag_2024_q5_column_analogy():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Left: Actual Portal Frame -->
    <g transform="translate(20, 20)">
      <text x="110" y="16" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Actual Frame (Span 6m, Height 4m)</text>
      <!-- Frame ABCD -->
      <line x1="50" y1="140" x2="50" y2="50" stroke="currentColor" stroke-width="3.5"/>
      <line x1="50" y1="50" x2="170" y2="50" stroke="currentColor" stroke-width="3.5"/>
      <line x1="170" y1="50" x2="170" y2="140" stroke="currentColor" stroke-width="3.5"/>
      <!-- Point Load 96 kN at midspan -->
      <line x1="110" y1="20" x2="110" y2="46" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
      <text x="110" y="14" fill="#ef4444" font-size="10" font-weight="700" text-anchor="middle">96 kN</text>
      <!-- Fixed Bases A and D -->
      <line x1="38" y1="140" x2="62" y2="140" stroke="currentColor" stroke-width="2.5"/>
      <line x1="158" y1="140" x2="182" y2="140" stroke="currentColor" stroke-width="2.5"/>
    </g>

    <!-- Right: Analogous Column Cross Section -->
    <g transform="translate(270, 20)">
      <text x="120" y="16" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Analogous Column Section (Width = 1/EI)</text>
      <!-- Cross section outline (Inverted U-Shape) -->
      <path d="M 50 140 L 50 50 L 190 50 L 190 140" fill="none" stroke="#3b82f6" stroke-width="6" stroke-linecap="round"/>
      <!-- Neutral Axis / Centroid G -->
      <line x1="30" y1="80" x2="210" y2="80" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="4,3"/>
      <circle cx="120" cy="80" r="3.5" fill="#f59e0b"/>
      <text x="130" y="75" fill="#f59e0b" font-size="10" font-weight="700">Centroid G (ȳ = 2.29m)</text>
      <text x="120" y="160" fill="currentColor" font-size="10" font-weight="600" text-anchor="middle">Area A_a = L/EI = 14 / EI</text>
    </g>
  </svg>"""
    return wrap_box(svg, "Fig. 4: Portal Frame ABCD and its Cross-Sectional Analogous Column Model")

# =========================================================================
# 2024-Q6: ILD for Reaction R_A of Continuous Beam (9m, 7m)
# =========================================================================
def diag_2024_q6_ild():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="50" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="44" y="134" fill="currentColor" font-size="11" font-weight="700">A</text>
    <text x="290" y="145" fill="currentColor" font-size="11" font-weight="700">B (9m)</text>
    <text x="485" y="134" fill="currentColor" font-size="11" font-weight="700">C (16m)</text>

    <!-- Müller-Breslau Curve for R_A (Unit Lift at A: +1.0) -->
    <!-- Positive loop from A to B (+1.0 down to 0), negative loop from B to C (0 down to -0.15 up to 0) -->
    <path d="M 50 50 Q 150 70 290 130 Q 380 165 480 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    
    <!-- Shading -->
    <path d="M 50 130 L 50 50 Q 150 70 290 130 Z" fill="rgba(16, 185, 129, 0.15)"/>
    <path d="M 290 130 Q 380 165 480 130 Z" fill="rgba(239, 68, 68, 0.15)"/>

    <!-- Key Ordinates Plotted -->
    <circle cx="50" cy="50" r="3.5" fill="#10b981"/>
    <text x="50" y="40" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+1.000</text>
    
    <circle cx="150" cy="80" r="3" fill="#10b981"/>
    <text x="150" y="70" fill="#10b981" font-size="10" font-weight="600" text-anchor="middle">+0.625</text>
    
    <circle cx="290" cy="130" r="3.5" fill="#64748b"/>
    <text x="290" y="122" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">0.000</text>
    
    <circle cx="385" cy="155" r="3" fill="#ef4444"/>
    <text x="385" y="175" fill="#ef4444" font-size="10" font-weight="600" text-anchor="middle">-0.128</text>
    <text x="270" y="200" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Influence Line Diagram for Support Reaction R_A</text>
  </svg>"""
    return wrap_box(svg, "Quantitative Influence Line Diagram (ILD) for Left Support Reaction R_A at Regular Intervals")

# =========================================================================
# 2024-Q7a: ISLB 300 Cross Section & Stress Blocks
# =========================================================================
def diag_2024_q7a_islb():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Left: ISLB 300 Cross Section -->
    <g transform="translate(60, 20)">
      <!-- Top Flange 150 x 9.4 mm -->
      <rect x="30" y="15" width="120" height="15" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
      <!-- Web 6.7 x 281.2 mm -->
      <rect x="85" y="30" width="10" height="100" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
      <!-- Bottom Flange 150 x 9.4 mm -->
      <rect x="30" y="130" width="120" height="15" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
      
      <!-- Dimensions -->
      <text x="90" y="10" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">b_f = 150 mm</text>
      <text x="160" y="85" fill="#64748b" font-size="10" font-weight="600">D = 300 mm</text>
      <line x1="20" y1="80" x2="160" y2="80" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="3,3"/>
      <text x="10" y="83" fill="#ef4444" font-size="9" font-weight="700">NA</text>
    </g>

    <!-- Right: Fully Plastic Stress Distribution -->
    <g transform="translate(280, 20)">
      <line x1="80" y1="15" x2="80" y2="145" stroke="#64748b" stroke-width="1.5"/>
      <!-- Compression Stress Block (+fy) -->
      <polygon points="80,15 130,15 130,80 80,80" fill="rgba(239, 68, 68, 0.25)" stroke="#ef4444" stroke-width="1.5"/>
      <text x="105" y="45" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">+f_y (Comp)</text>
      
      <!-- Tension Stress Block (-fy) -->
      <polygon points="80,80 30,80 30,145 80,145" fill="rgba(16, 185, 129, 0.25)" stroke="#10b981" stroke-width="1.5"/>
      <text x="55" y="115" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">-f_y (Tens)</text>
      
      <text x="80" y="168" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Plastic Modulus Z_p = 542 cm³ (S = 1.13)</text>
    </g>
  </svg>"""
    return wrap_box(svg, "ISLB 300 Rolled Steel I-Section Dimensions & Fully Plastic Stress Distribution")

# =========================================================================
# 2024-Q8a: Finite Element Method 1D Discretization
# =========================================================================
def diag_2024_q8a_fem_mesh():
    svg = f"""<svg viewBox="0 0 540 160" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="60" y1="80" x2="480" y2="80" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>

    <!-- Nodes 1, 2, 3, 4 -->
    <!-- Node 1 -->
    <circle cx="60" cy="80" r="6" fill="#3b82f6"/>
    <text x="60" y="65" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Node 1</text>
    <path d="M 45 70 A 12 12 0 0 1 75 70" fill="none" stroke="#f59e0b" stroke-width="1.8" marker-end="url(#arr-amber)"/>

    <!-- Node 2 -->
    <circle cx="200" cy="80" r="6" fill="#3b82f6"/>
    <text x="200" y="65" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Node 2</text>
    <path d="M 185 70 A 12 12 0 0 1 215 70" fill="none" stroke="#f59e0b" stroke-width="1.8" marker-end="url(#arr-amber)"/>

    <!-- Node 3 -->
    <circle cx="340" cy="80" r="6" fill="#3b82f6"/>
    <text x="340" y="65" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Node 3</text>
    <path d="M 325 70 A 12 12 0 0 1 355 70" fill="none" stroke="#f59e0b" stroke-width="1.8" marker-end="url(#arr-amber)"/>

    <!-- Node 4 -->
    <circle cx="480" cy="80" r="6" fill="#3b82f6"/>
    <text x="480" y="65" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Node 4</text>
    <path d="M 465 70 A 12 12 0 0 1 495 70" fill="none" stroke="#f59e0b" stroke-width="1.8" marker-end="url(#arr-amber)"/>

    <!-- Elements -->
    <rect x="115" y="95" width="30" height="20" rx="3" fill="hsl(var(--secondary))"/>
    <text x="130" y="109" fill="currentColor" font-size="10" font-weight="700" text-anchor="middle">Elem 1</text>
    <rect x="255" y="95" width="30" height="20" rx="3" fill="hsl(var(--secondary))"/>
    <text x="270" y="109" fill="currentColor" font-size="10" font-weight="700" text-anchor="middle">Elem 2</text>
    <rect x="395" y="95" width="30" height="20" rx="3" fill="hsl(var(--secondary))"/>
    <text x="410" y="109" fill="currentColor" font-size="10" font-weight="700" text-anchor="middle">Elem 3</text>
    
    <text x="270" y="145" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Discretization of 1D Continuous Beam into Line Elements with Nodal DOFs</text>
  </svg>"""
    return wrap_box(svg, "Finite Element Discretization Showing Elements, Nodes, and Rotational Degrees of Freedom")
