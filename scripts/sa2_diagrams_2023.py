"""
Vector SVG Engineering Diagrams Suite for Structural Analysis - II: 2023 Examination Paper.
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
# 2023-Q1 & Q2: Portal Frame Fig. 1 (Columns 4m, 6m, UDL on column, 60kN on beam)
# =========================================================================
def diag_2023_q1_frame():
    svg = f"""<svg viewBox="0 0 540 290" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Beam Dimensions (y = 16-24) -->
    <line x1="120" y1="22" x2="207" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="163" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">2 m</text>
    <line x1="207" y1="22" x2="380" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="293" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">4 m</text>
    
    <!-- Vertical Point Load 60 kN on Beam BC -->
    <text x="207" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">60 kN</text>
    <line x1="207" y1="58" x2="207" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    
    <!-- Beam BC (y = 96) -->
    <line x1="120" y1="96" x2="380" y2="96" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
    <text x="290" y="115" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Beam BC (1.5I)</text>
    
    <!-- Column AB: Height 4m (y=96 to 236) -->
    <line x1="120" y1="96" x2="120" y2="236" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <!-- Horizontal UDL 20 kN/m on Column AB -->
    <text x="75" y="166" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">20 kN/m</text>
    <path d="M 96 96 Q 78 119 96 143 Q 78 166 96 189 Q 78 213 96 236" fill="none" stroke="#ef4444" stroke-width="1.8"/>
    <line x1="75" y1="120" x2="114" y2="120" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="75" y1="166" x2="114" y2="166" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="75" y1="212" x2="114" y2="212" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    
    <!-- Column CD: Height 6m (y=96 to 286) -->
    <line x1="380" y1="96" x2="380" y2="286" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <line x1="395" y1="96" x2="395" y2="286" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="410" y="195" fill="#64748b" font-size="11" font-weight="600">6 m (1.5I)</text>
    
    <!-- Column AB Dimension -->
    <line x1="45" y1="96" x2="45" y2="236" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="35" y="166" fill="#64748b" font-size="11" font-weight="600" text-anchor="end">4 m (I)</text>

    <!-- Fixed Support at Base A -->
    <line x1="95" y1="236" x2="145" y2="236" stroke="currentColor" stroke-width="3"/>
    <rect x="95" y="236" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>
    
    <!-- Fixed Support at Base D -->
    <line x1="355" y1="286" x2="405" y2="286" stroke="currentColor" stroke-width="3"/>
    <rect x="355" y="286" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>
    
    <!-- Node Labels -->
    <text x="110" y="86" fill="currentColor" font-size="13" font-weight="700">B</text>
    <text x="390" y="86" fill="currentColor" font-size="13" font-weight="700">C</text>
    <text x="120" y="260" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">A (Fixed)</text>
    <text x="380" y="310" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">D (Fixed)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 1: Non-Symmetrical Portal Frame with Distributed Lateral Load on Column AB")

# =========================================================================
# 2023-Q3: Two-Hinged Parabolic Arch Fig. 2 (20kN at 6.25m, UDL on right half)
# =========================================================================
def diag_2023_q3_arch():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Dimensions -->
    <line x1="70" y1="22" x2="170" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="120" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">6.25 m</text>
    <line x1="170" y1="22" x2="270" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="220" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">6.25 m</text>
    <line x1="270" y1="22" x2="470" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="370" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">12.5 m (Right Half)</text>

    <!-- Point Load 20 kN at x = 6.25m (px = 170) -->
    <text x="170" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">20 kN</text>
    <line x1="170" y1="58" x2="170" y2="108" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- UDL 5 kN/m on Right Half (270 to 470) -->
    <text x="370" y="58" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">5 kN/m</text>
    <path d="M 270 85 Q 295 70 320 85 Q 345 70 370 85 Q 395 70 420 85 Q 445 70 470 85" fill="none" stroke="#ef4444" stroke-width="1.8"/>

    <!-- Parabolic Arch Rib: L = 400 px, h = 95 px (y=180 to crown y=85) -->
    <path d="M 70 180 Q 270 -10 470 180" fill="none" stroke="currentColor" stroke-width="4"/>
    <line x1="50" y1="180" x2="490" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>

    <!-- Supports A & B -->
    <polygon points="70,180 60,196 80,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="70" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>
    <polygon points="470,180 460,196 480,196" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <circle cx="470" cy="180" r="3.5" fill="#fff" stroke="currentColor"/>

    <!-- Horizontal Thrust Arrows -->
    <line x1="25" y1="180" x2="62" y2="180" stroke="#10b981" stroke-width="2.2" marker-end="url(#arr-green)"/>
    <text x="15" y="172" fill="#10b981" font-size="11" font-weight="700">H = 52.98 kN</text>
    <line x1="515" y1="180" x2="478" y2="180" stroke="#10b981" stroke-width="2.2" marker-end="url(#arr-green)"/>
    <text x="480" y="172" fill="#10b981" font-size="11" font-weight="700">H = 52.98 kN</text>

    <!-- Labels -->
    <text x="54" y="175" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="480" y="175" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="270" y="105" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">Crown C (Rise h = 5m)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 2: Two-Hinged Parabolic Arch (Span 25m, Rise 5m) with Quarter-Point Load & Right-Half UDL")

# =========================================================================
# 2023-Q4: Fixed Beam Fig. 3 Flexibility Matrix Method
# =========================================================================
def diag_2023_q4_fixed_beam():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Dimensions -->
    <line x1="70" y1="22" x2="270" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="170" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">4 m</text>
    <line x1="270" y1="22" x2="370" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="320" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">2 m</text>
    <line x1="370" y1="22" x2="470" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="420" y="16" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">2 m</text>

    <!-- Point load 400 kN at centre (x = 270) -->
    <text x="270" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">400 kN</text>
    <line x1="270" y1="58" x2="270" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- UDL 20 kN/m on left 6m (70 to 370) -->
    <text x="170" y="56" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">20 kN/m</text>
    <path d="M 70 92 Q 107 75 145 92 Q 182 75 220 92 Q 257 75 295 92 Q 332 75 370 92" fill="none" stroke="#ef4444" stroke-width="1.8"/>

    <!-- Beam Line AB -->
    <line x1="70" y1="96" x2="470" y2="96" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>

    <!-- Fixed Support at A (Left Wall) -->
    <line x1="70" y1="76" x2="70" y2="116" stroke="currentColor" stroke-width="3"/>
    <rect x="56" y="76" width="14" height="40" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Fixed Support at B (Right Wall) -->
    <line x1="470" y1="76" x2="470" y2="116" stroke="currentColor" stroke-width="3"/>
    <rect x="470" y="76" width="14" height="40" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Redundant Moments Coordinates M_A and M_B -->
    <path d="M 100 85 A 14 14 0 0 0 100 115" fill="none" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="105" y="130" fill="#3b82f6" font-size="11" font-weight="700">R_1 = M_A</text>
    <path d="M 440 115 A 14 14 0 0 0 440 85" fill="none" stroke="#3b82f6" stroke-width="2.2" marker-end="url(#arr-blue)"/>
    <text x="390" y="130" fill="#3b82f6" font-size="11" font-weight="700">R_2 = M_B</text>

    <!-- Labels -->
    <text x="45" y="90" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="490" y="90" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="270" y="170" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Span L = 8 m (Flexibility Redundants Released at Fixed Clamps)</text>
  </svg>"""
    return wrap_box(svg, "Fig. 3: Clamped-Clamped Fixed Beam AB with Combined UDL and Central Heavy Point Load")

# =========================================================================
# 2023-Q6: ILD for Bending Moment at Midspan of Left Span (8m, 7m)
# =========================================================================
def diag_2023_q6_ild():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <line x1="50" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="44" y="134" fill="currentColor" font-size="11" font-weight="700">A</text>
    <text x="280" y="145" fill="currentColor" font-size="11" font-weight="700">B (8m)</text>
    <text x="485" y="134" fill="currentColor" font-size="11" font-weight="700">C (15m)</text>

    <!-- ILD for BM at D (x=4m): Positive triangle on AB, negative loop on BC -->
    <!-- Peak at x=4m (px = 165): +1.53 m -->
    <polygon points="50,130 165,55 280,130" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981" stroke-width="2.5"/>
    <circle cx="165" cy="55" r="3.5" fill="#10b981"/>
    <text x="165" y="45" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+1.53 m (Max Sagging)</text>

    <!-- Negative Loop on BC -->
    <path d="M 280 130 Q 380 170 480 130 Z" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2"/>
    <circle cx="380" cy="160" r="3" fill="#ef4444"/>
    <text x="380" y="180" fill="#ef4444" font-size="10" font-weight="600" text-anchor="middle">-0.38 m (Hogging)</text>

    <text x="270" y="205" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Influence Line Diagram for Bending Moment at Midspan D (x = 4 m)</text>
  </svg>"""
    return wrap_box(svg, "Influence Line Diagram (ILD) for Bending Moment at Midspan of Span AB")

# =========================================================================
# 2023-Q7: Portal Frame Fig. 5 Plastic Collapse Load Wc
# =========================================================================
def diag_2023_q7_frame():
    svg = f"""<svg viewBox="0 0 540 280" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Top Beam Dimensions -->
    <line x1="120" y1="22" x2="225" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="172" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">3 m</text>
    <line x1="225" y1="22" x2="400" y2="22" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="312" y="16" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">5 m</text>

    <!-- Vertical Load 12 kN on Beam BC -->
    <text x="225" y="52" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">12 kN</text>
    <line x1="225" y1="58" x2="225" y2="92" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- Lateral Load 2W at Joint B -->
    <text x="50" y="92" fill="#ef4444" font-size="12" font-weight="700">2W</text>
    <line x1="75" y1="96" x2="114" y2="96" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>

    <!-- Beam BC: Span 8m, Capacity 3Mp -->
    <line x1="120" y1="96" x2="400" y2="96" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
    <text x="312" y="115" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">Beam BC (3Mp)</text>

    <!-- Column AB: Height 4m, Capacity Mp -->
    <line x1="120" y1="96" x2="120" y2="216" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <text x="80" y="160" fill="currentColor" font-size="11" font-weight="600">4m (Mp)</text>

    <!-- Column CD: Height 6m, Capacity 2Mp -->
    <line x1="400" y1="96" x2="400" y2="276" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <text x="415" y="190" fill="currentColor" font-size="11" font-weight="600">6m (2Mp)</text>

    <!-- Fixed Support at A -->
    <line x1="95" y1="216" x2="145" y2="216" stroke="currentColor" stroke-width="3"/>
    <rect x="95" y="216" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Fixed Support at D -->
    <line x1="375" y1="276" x2="425" y2="276" stroke="currentColor" stroke-width="3"/>
    <rect x="375" y="276" width="50" height="12" fill="url(#hatch-pat)" stroke="#94a3b8"/>

    <!-- Node Labels -->
    <text x="110" y="86" fill="currentColor" font-size="13" font-weight="700">B</text>
    <text x="410" y="86" fill="currentColor" font-size="13" font-weight="700">C</text>
    <text x="120" y="240" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">A</text>
    <text x="400" y="300" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">D</text>
  </svg>"""
    return wrap_box(svg, "Fig. 5: Frame with Asymmetric Columns, Lateral Load 2W, and Graded Plastic Moment Capacities")
