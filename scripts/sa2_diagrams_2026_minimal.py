"""
Minimal, Precision Engineering Vector Diagrams for SA-2 2026 Solutions.
Strictly textbook drafting style:
- Clean charcoal/slate strokes (#1e293b, #334155)
- Subtle, delicate fills/tints (rgba(15, 23, 42, 0.05), rgba(37, 99, 235, 0.08))
- Transparent backgrounds (zero heavy borders or outer boxes)
- Clear, readable typography (sans-serif, proper font-size)
- Space-efficient dimensions
"""

def wrap_svg(svg_content, caption):
    return f'''<div class="sol-diagram-wrap">
  {svg_content}
  <div class="sol-diagram-caption">{caption}</div>
</div>'''

def diag_q1c_reaction_locus():
    svg = '''<svg viewBox="0 0 500 150" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Springing Axis -->
    <line x1="60" y1="125" x2="440" y2="125" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
    
    <!-- Semicircular Rib R = 110, Center (250, 125) -->
    <path d="M 140 125 A 110 110 0 0 1 360 125" fill="none" stroke="#1e293b" stroke-width="2"/>
    
    <!-- Reaction Locus Line at y = 1.57 R = 110 * 1.57 = 173 px above springing (scaled to y = 25) -->
    <line x1="80" y1="28" x2="420" y2="28" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="5,4"/>
    <text x="425" y="32" fill="#2563eb" font-size="10.5" font-weight="600">Reaction Locus: y = 1.57 R</text>
    
    <!-- Reaction Line R_A to Intersection P -->
    <line x1="140" y1="125" x2="210" y2="28" stroke="#475569" stroke-width="1.2"/>
    <line x1="360" y1="125" x2="210" y2="28" stroke="#475569" stroke-width="1.2"/>
    
    <!-- Intersection Point P -->
    <circle cx="210" cy="28" r="3.5" fill="#2563eb"/>
    <text x="210" y="20" fill="#1e293b" font-size="10" font-weight="700" text-anchor="middle">P(x, 1.57R)</text>
    <line x1="210" y1="28" x2="210" y2="125" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="2,2"/>
    
    <!-- Hinges at A and B -->
    <circle cx="140" cy="125" r="3" fill="#1e293b"/>
    <circle cx="360" cy="125" r="3" fill="#1e293b"/>
    <text x="130" y="138" fill="#1e293b" font-size="11" font-weight="700">A</text>
    <text x="365" y="138" fill="#1e293b" font-size="11" font-weight="700">B</text>
    
    <!-- Crown -->
    <circle cx="250" cy="15" r="2.5" fill="#94a3b8"/>
    <text x="250" y="12" fill="#64748b" font-size="9" text-anchor="middle">Crown (y = R)</text>
    
    <!-- Dimension 1.57 R -->
    <line x1="105" y1="125" x2="105" y2="28" stroke="#64748b" stroke-width="0.8"/>
    <polyline points="102,34 105,28 108,34" fill="none" stroke="#64748b" stroke-width="0.8"/>
    <polyline points="102,119 105,125 108,119" fill="none" stroke="#64748b" stroke-width="0.8"/>
    <text x="100" y="80" fill="#64748b" font-size="9.5" text-anchor="end">y = πR/2</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Straight Horizontal Reaction Locus of Two-Hinged Semicircular Arch at Height y = 1.57 R")

def diag_q1d_bmd():
    svg = '''<svg viewBox="0 0 520 150" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Baseline Span L = 30m -->
    <line x1="50" y1="105" x2="470" y2="105" stroke="#1e293b" stroke-width="1.5"/>
    <text x="42" y="108" fill="#1e293b" font-size="10.5" font-weight="700">A</text>
    <text x="475" y="108" fill="#1e293b" font-size="10.5" font-weight="700">B</text>
    
    <!-- Net BMD curve: Sagging positive (upwards), Hogging negative (downwards) -->
    <!-- x = 0 (A): 0 -->
    <!-- x = 10m: Peak Sagging +185.0 kNm -->
    <!-- Contraflexure: ~18m -->
    <!-- x = 22.8m: Peak Hogging -193.4 kNm -->
    <!-- x = 30m (B): 0 -->
    <path d="M 50 105 Q 110 25 190 32 T 300 105 Q 370 148 470 105" fill="rgba(37, 99, 235, 0.08)" stroke="#2563eb" stroke-width="1.6"/>
    
    <!-- Shading fill to baseline -->
    <path d="M 50 105 Q 110 25 190 32 L 300 105 Z" fill="rgba(16, 185, 129, 0.12)"/>
    <path d="M 300 105 Q 370 148 470 105 Z" fill="rgba(239, 68, 68, 0.10)"/>
    
    <!-- Peak Values -->
    <circle cx="190" cy="32" r="3" fill="#10b981"/>
    <text x="190" y="22" fill="#047857" font-size="10" font-weight="700" text-anchor="middle">+185.0 kNm (x = 10m)</text>
    
    <circle cx="370" cy="142" r="3" fill="#ef4444"/>
    <text x="370" y="152" fill="#b91c1c" font-size="10" font-weight="700" text-anchor="middle">-193.4 kNm (x = 22.8m)</text>
    
    <!-- Zero Crossing Points (Contraflexure) -->
    <text x="300" y="98" fill="#64748b" font-size="8.5" text-anchor="middle">Contraflexure</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Final Resultant Bending Moment Diagram (BMD) of Two-Hinged Parabolic Arch (kNm)")

def diag_q1d_or_section():
    svg = '''<svg viewBox="0 0 460 130" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Horizontal & Vertical Reference Axes at Section x = 5m -->
    <line x1="70" y1="85" x2="350" y2="85" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
    <line x1="200" y1="15" x2="200" y2="115" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
    
    <!-- Arch Tangent at θ = 30.96 deg -->
    <line x1="97" y1="147" x2="303" y2="23" stroke="#1e293b" stroke-width="2"/>
    <text x="310" y="24" fill="#1e293b" font-size="10" font-weight="600">Arch Tangent</text>
    
    <!-- Angle theta -->
    <path d="M 245 85 A 45 45 0 0 0 238 62" fill="none" stroke="#2563eb" stroke-width="1"/>
    <text x="250" y="76" fill="#2563eb" font-size="10">θ = 30.96°</text>
    
    <!-- Thrust H arrow (horizontal) -->
    <line x1="200" y1="85" x2="280" y2="85" stroke="#64748b" stroke-width="1.5"/>
    <polygon points="280,82 288,85 280,88" fill="#64748b"/>
    <text x="285" y="98" fill="#64748b" font-size="9.5">H = 18.43 kN</text>
    
    <!-- Vertical Shear Vx arrow (upwards) -->
    <line x1="200" y1="85" x2="200" y2="25" stroke="#64748b" stroke-width="1.5"/>
    <polygon points="197,25 200,17 203,25" fill="#64748b"/>
    <text x="150" y="35" fill="#64748b" font-size="9.5">V_D = 9.38 kN</text>
    
    <!-- Normal Thrust N arrow (along tangent) -->
    <line x1="200" y1="85" x2="270" y2="43" stroke="#047857" stroke-width="2"/>
    <polygon points="266,40 277,39 272,49" fill="#047857"/>
    <text x="282" y="52" fill="#047857" font-size="10.5" font-weight="700">N = 20.63 kN</text>
    
    <!-- Radial Shear S arrow (normal to tangent) -->
    <line x1="200" y1="85" x2="160" y2="18" stroke="#b91c1c" stroke-width="1.8"/>
    <polygon points="156,22 155,10 165,17" fill="#b91c1c"/>
    <text x="110" y="22" fill="#b91c1c" font-size="10.5" font-weight="700">S = 1.45 kN</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Resolution of Normal Thrust (N) and Radial Shear (S) along Arch Tangent at x = 5 m")

def diag_q2b_frame_bmd():
    svg = '''<svg viewBox="0 0 500 170" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Beam Axis ABC -->
    <line x1="60" y1="120" x2="420" y2="120" stroke="#1e293b" stroke-width="1.5"/>
    <!-- Column BD -->
    <line x1="210" y1="120" x2="210" y2="165" stroke="#1e293b" stroke-width="1.5"/>
    
    <text x="50" y="124" fill="#1e293b" font-size="11" font-weight="700">A</text>
    <text x="205" y="112" fill="#1e293b" font-size="11" font-weight="700">B</text>
    <text x="425" y="124" fill="#1e293b" font-size="11" font-weight="700">C</text>
    <text x="215" y="168" fill="#1e293b" font-size="11" font-weight="700">D</text>
    
    <!-- Span AB BMD (Sagging under 90kN at 1m, Hogging at B = 40 kNm) -->
    <polygon points="60,120 110,65 170,120" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="110" y="58" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">+43.3 kNm</text>
    
    <polygon points="170,120 210,80 210,120" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.2"/>
    <text x="210" y="72" fill="#b91c1c" font-size="9.5" font-weight="700" text-anchor="middle">-40.0</text>
    
    <!-- Span BC BMD (UDL, Hogging at B = 70 kNm, Fixed at C = 85 kNm, Sagging center) -->
    <polygon points="210,50 420,35 420,120 210,120" fill="rgba(239, 68, 68, 0.08)" stroke="#b91c1c" stroke-width="1.2"/>
    <text x="225" y="44" fill="#b91c1c" font-size="9.5" font-weight="700">-70.0</text>
    <text x="425" y="32" fill="#b91c1c" font-size="9.5" font-weight="700">-85.0</text>
    
    <!-- Sagging parabola in BC -->
    <path d="M 245 120 Q 315 158 385 120 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="315" y="152" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">+42.5 kNm</text>
    
    <!-- Column BD Moment (Linear from +30 kNm at B to +15 kNm at D) -->
    <polygon points="210,120 185,120 197,165 210,165" fill="rgba(37, 99, 235, 0.10)" stroke="#2563eb" stroke-width="1.2"/>
    <text x="160" y="130" fill="#2563eb" font-size="9" font-weight="600">30.0</text>
    <text x="175" y="165" fill="#2563eb" font-size="9" font-weight="600">15.0</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Final Bending Moment Diagram (BMD) of Continuous Rigid Frame ABCD (kNm)")

def diag_q2b_or_bmd():
    svg = '''<svg viewBox="0 0 500 130" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Beam Axis ABC -->
    <line x1="50" y1="80" x2="450" y2="80" stroke="#1e293b" stroke-width="1.5"/>
    <text x="42" y="84" fill="#1e293b" font-size="11" font-weight="700">A</text>
    <text x="250" y="96" fill="#1e293b" font-size="11" font-weight="700">B (Settled 20mm)</text>
    <text x="455" y="84" fill="#1e293b" font-size="11" font-weight="700">C</text>
    
    <!-- Support Moments: M_AB = -25 kNm, M_BA = +48 kNm, M_BC = -48 kNm, M_CB = +12 kNm -->
    <polygon points="50,80 50,55 120,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.2"/>
    <text x="50" y="48" fill="#b91c1c" font-size="9" font-weight="700">-25.0</text>
    
    <polygon points="170,80 250,32 250,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.2"/>
    <polygon points="250,32 330,80 250,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.2"/>
    <text x="250" y="24" fill="#b91c1c" font-size="10" font-weight="700" text-anchor="middle">-48.0 kNm</text>
    
    <!-- Span Sagging moments -->
    <path d="M 70 80 Q 130 115 190 80 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.3"/>
    <text x="130" y="110" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">+38.5 kNm</text>
    
    <path d="M 280 80 Q 350 112 420 80 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.3"/>
    <text x="350" y="108" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">+28.0 kNm</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Final Bending Moment Diagram (BMD) of Continuous Beam ABC Accounting for Support Settlement")

def diag_q3b_bmd():
    svg = '''<svg viewBox="0 0 500 130" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Continuous Beam ABC: Span AB = 4m, Span BC = 4m -->
    <line x1="50" y1="80" x2="450" y2="80" stroke="#1e293b" stroke-width="1.5"/>
    <text x="42" y="84" fill="#1e293b" font-size="11" font-weight="700">A</text>
    <text x="250" y="96" fill="#1e293b" font-size="11" font-weight="700">B</text>
    <text x="455" y="84" fill="#1e293b" font-size="11" font-weight="700">C</text>
    
    <!-- Support Hogging Moment at B = 160 kNm -->
    <polygon points="130,80 250,25 250,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.3"/>
    <polygon points="250,25 370,80 250,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.3"/>
    <text x="250" y="18" fill="#b91c1c" font-size="10.5" font-weight="700" text-anchor="middle">-160.0 kNm</text>
    
    <!-- Midspan Sagging in AB (Point Load) -->
    <polygon points="50,80 140,118 200,80" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="140" y="112" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">+80.0 kNm</text>
    
    <!-- Midspan Sagging in BC (UDL) -->
    <path d="M 280 80 Q 360 120 450 80 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="360" y="114" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">+60.0 kNm</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Final Bending Moment Diagram (BMD) of Continuous Beam ABC via Stiffness Matrix Method")

def diag_q3b_or_bmd():
    svg = '''<svg viewBox="0 0 500 130" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Propped Cantilever AC: Fixed at A, Propped at B and C -->
    <line x1="50" y1="80" x2="450" y2="80" stroke="#1e293b" stroke-width="1.5"/>
    <text x="40" y="84" fill="#1e293b" font-size="11" font-weight="700">A (Fixed)</text>
    <text x="250" y="96" fill="#1e293b" font-size="11" font-weight="700">B</text>
    <text x="455" y="84" fill="#1e293b" font-size="11" font-weight="700">C</text>
    
    <!-- Fixed Support Moment at A = -58.3 kNm -->
    <polygon points="50,80 50,30 110,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.3"/>
    <text x="50" y="24" fill="#b91c1c" font-size="9.5" font-weight="700">-58.3 kNm</text>
    
    <!-- Intermediate Support Moment at B = -32.5 kNm -->
    <polygon points="190,80 250,48 310,80" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.3"/>
    <text x="250" y="40" fill="#b91c1c" font-size="9.5" font-weight="700" text-anchor="middle">-32.5 kNm</text>
    
    <!-- Span Sagging moments -->
    <path d="M 80 80 Q 140 112 200 80 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="140" y="108" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">+41.2 kNm</text>
    
    <path d="M 280 80 Q 360 108 450 80 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.4"/>
    <text x="360" y="104" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">+22.4 kNm</text>
  </svg>'''
    return wrap_svg(svg, "Fig.: Final Bending Moment Diagram (BMD) of Propped Continuous Beam AC via Flexibility Matrix Method")

def diag_q4a_ild():
    svg = '''<svg viewBox="0 0 520 135" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Panel 1: ILD for Thrust H (Left) -->
    <g transform="translate(10, 5)">
      <line x1="20" y1="95" x2="230" y2="95" stroke="#1e293b" stroke-width="1.3"/>
      <text x="15" y="98" fill="#1e293b" font-size="9.5" font-weight="700">A</text>
      <text x="235" y="98" fill="#1e293b" font-size="9.5" font-weight="700">B</text>
      
      <!-- Smooth Bell Curve peaking at center -->
      <path d="M 20 95 Q 125 15 230 95 Z" fill="rgba(37, 99, 235, 0.08)" stroke="#2563eb" stroke-width="1.5"/>
      <circle cx="125" cy="40" r="3" fill="#2563eb"/>
      <text x="125" y="32" fill="#2563eb" font-size="9.5" font-weight="700" text-anchor="middle">η_max = 25 L / 128 h</text>
      <text x="125" y="112" fill="#1e293b" font-size="10" font-weight="600" text-anchor="middle">(a) ILD for Horizontal Thrust H</text>
    </g>

    <!-- Panel 2: ILD for Bending Moment at x = 4m (Right) -->
    <g transform="translate(265, 5)">
      <line x1="20" y1="65" x2="230" y2="65" stroke="#1e293b" stroke-width="1.3"/>
      <text x="15" y="68" fill="#1e293b" font-size="9.5" font-weight="700">A</text>
      <text x="235" y="68" fill="#1e293b" font-size="9.5" font-weight="700">B</text>
      
      <!-- Positive Sagging Loop 0 to 4m, then Negative Loop 4m to L -->
      <path d="M 20 65 Q 45 25 70 65 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.3"/>
      <text x="45" y="20" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">+η_pos</text>
      
      <path d="M 70 65 Q 150 105 230 65 Z" fill="rgba(239, 68, 68, 0.10)" stroke="#b91c1c" stroke-width="1.3"/>
      <text x="150" y="100" fill="#b91c1c" font-size="9" font-weight="700" text-anchor="middle">-η_neg</text>
      
      <text x="125" y="112" fill="#1e293b" font-size="10" font-weight="600" text-anchor="middle">(b) ILD for Moment at x = 4 m</text>
    </g>
  </svg>'''
    return wrap_svg(svg, "Fig.: Influence Line Diagrams (ILD) for Two-Hinged Parabolic Arch (Horizontal Thrust & Moment at x = 4 m)")

def diag_q4a_or_ild():
    svg = '''<svg viewBox="0 0 520 135" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Panel 1: ILD for R_A (Left) -->
    <g transform="translate(10, 5)">
      <line x1="20" y1="55" x2="230" y2="55" stroke="#1e293b" stroke-width="1.2"/>
      <text x="12" y="58" fill="#1e293b" font-size="9.5" font-weight="700">A</text>
      <text x="140" y="68" fill="#1e293b" font-size="9.5" font-weight="700">B</text>
      <text x="235" y="58" fill="#1e293b" font-size="9.5" font-weight="700">C</text>
      
      <!-- Unit displacement at A = 1.0, zero at B and C -->
      <path d="M 20 20 Q 80 32 140 55 T 230 55" fill="none" stroke="#2563eb" stroke-width="1.6"/>
      <path d="M 20 20 Q 80 32 140 55 L 20 55 Z" fill="rgba(37, 99, 235, 0.08)"/>
      <path d="M 140 55 Q 185 70 230 55 Z" fill="rgba(239, 68, 68, 0.08)"/>
      <circle cx="20" cy="20" r="3" fill="#2563eb"/>
      <text x="25" y="18" fill="#2563eb" font-size="9.5" font-weight="700">1.0</text>
      <text x="125" y="112" fill="#1e293b" font-size="10" font-weight="600" text-anchor="middle">(a) ILD for Reaction R_A (Unit Lift at A)</text>
    </g>

    <!-- Panel 2: ILD for R_B (Right) -->
    <g transform="translate(265, 5)">
      <line x1="20" y1="75" x2="230" y2="75" stroke="#1e293b" stroke-width="1.2"/>
      <text x="12" y="78" fill="#1e293b" font-size="9.5" font-weight="700">A</text>
      <text x="130" y="88" fill="#1e293b" font-size="9.5" font-weight="700">B</text>
      <text x="235" y="78" fill="#1e293b" font-size="9.5" font-weight="700">C</text>
      
      <!-- Unit displacement at B = 1.0, zero at A and C -->
      <path d="M 20 75 Q 75 30 130 30 Q 185 30 230 75 Z" fill="rgba(16, 185, 129, 0.12)" stroke="#047857" stroke-width="1.6"/>
      <circle cx="130" cy="30" r="3" fill="#047857"/>
      <text x="130" y="22" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">1.0</text>
      <text x="125" y="112" fill="#1e293b" font-size="10" font-weight="600" text-anchor="middle">(b) ILD for Reaction R_B (Unit Lift at B)</text>
    </g>
  </svg>'''
    return wrap_svg(svg, "Fig.: Müller-Breslau Influence Line Diagrams for Support Reactions R_A and R_B of Continuous Beam ABC")

def diag_q5a_shape_factor():
    svg = '''<svg viewBox="0 0 500 135" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Part 1: Rectangular Section (Left) -->
    <g transform="translate(15, 10)">
      <!-- Cross Section b x d -->
      <rect x="15" y="15" width="30" height="70" fill="none" stroke="#1e293b" stroke-width="1.3"/>
      <text x="30" y="100" fill="#1e293b" font-size="9" text-anchor="middle">b × d</text>
      
      <!-- Elastic Stress Distribution (Triangles) -->
      <line x1="80" y1="15" x2="80" y2="85" stroke="#94a3b8" stroke-width="1"/>
      <polygon points="80,15 98,15 80,50" fill="rgba(37, 99, 235, 0.12)" stroke="#2563eb" stroke-width="1"/>
      <polygon points="80,85 62,85 80,50" fill="rgba(239, 68, 68, 0.12)" stroke="#ef4444" stroke-width="1"/>
      <text x="80" y="100" fill="#64748b" font-size="8.5" text-anchor="middle">Elastic (Ze)</text>
      
      <!-- Plastic Stress Distribution (Rectangular Blocks) -->
      <line x1="145" y1="15" x2="145" y2="85" stroke="#94a3b8" stroke-width="1"/>
      <rect x="145" y="15" width="22" height="35" fill="rgba(37, 99, 235, 0.15)" stroke="#2563eb" stroke-width="1"/>
      <rect x="123" y="50" width="22" height="35" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="1"/>
      <text x="145" y="100" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">S = 1.50</text>
      
      <text x="95" y="118" fill="#1e293b" font-size="9.5" font-weight="700" text-anchor="middle">Rectangular Section</text>
    </g>

    <!-- Part 2: Circular Section (Right) -->
    <g transform="translate(265, 10)">
      <!-- Cross Section Circle D -->
      <circle cx="35" cy="50" r="35" fill="none" stroke="#1e293b" stroke-width="1.3"/>
      <text x="35" y="100" fill="#1e293b" font-size="9" text-anchor="middle">Dia D</text>
      
      <!-- Elastic Stress Distribution -->
      <line x1="105" y1="15" x2="105" y2="85" stroke="#94a3b8" stroke-width="1"/>
      <polygon points="105,15 125,15 105,50" fill="rgba(37, 99, 235, 0.12)" stroke="#2563eb" stroke-width="1"/>
      <polygon points="105,85 85,85 105,50" fill="rgba(239, 68, 68, 0.12)" stroke="#ef4444" stroke-width="1"/>
      <text x="105" y="100" fill="#64748b" font-size="8.5" text-anchor="middle">Elastic (Ze)</text>
      
      <!-- Plastic Stress Distribution -->
      <line x1="175" y1="15" x2="175" y2="85" stroke="#94a3b8" stroke-width="1"/>
      <rect x="175" y="15" width="22" height="35" fill="rgba(37, 99, 235, 0.15)" stroke="#2563eb" stroke-width="1"/>
      <rect x="153" y="50" width="22" height="35" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="1"/>
      <text x="175" y="100" fill="#047857" font-size="9" font-weight="700" text-anchor="middle">S = 1.70</text>
      
      <text x="125" y="118" fill="#1e293b" font-size="9.5" font-weight="700" text-anchor="middle">Circular Section</text>
    </g>
  </svg>'''
    return wrap_svg(svg, "Fig.: Elastic vs Fully Plastic Stress Distributions for Rectangular (S = 1.50) and Circular (S = 1.70) Sections")

def diag_q5a_ii_mechanisms():
    svg = '''<svg viewBox="0 0 520 145" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Mode 1: Beam Mechanism (Left) -->
    <g transform="translate(10, 5)">
      <line x1="25" y1="100" x2="25" y2="35" stroke="#1e293b" stroke-width="1.8"/>
      <line x1="125" y1="100" x2="125" y2="35" stroke="#1e293b" stroke-width="1.8"/>
      <!-- Sagging beam -->
      <line x1="25" y1="35" x2="75" y2="60" stroke="#2563eb" stroke-width="2"/>
      <line x1="75" y1="60" x2="125" y2="35" stroke="#2563eb" stroke-width="2"/>
      <!-- 3 Plastic Hinges -->
      <circle cx="25" cy="35" r="3.5" fill="#1e293b"/>
      <circle cx="75" cy="60" r="3.5" fill="#1e293b"/>
      <circle cx="125" cy="35" r="3.5" fill="#1e293b"/>
      <text x="75" y="22" fill="#1e293b" font-size="9.5" font-weight="700" text-anchor="middle">1. Beam Mechanism</text>
      <text x="75" y="118" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">W_c = 2.67 Mp/L</text>
    </g>

    <!-- Mode 2: Sway Mechanism (Center) -->
    <g transform="translate(180, 5)">
      <!-- Lateral drift of columns -->
      <line x1="25" y1="100" x2="48" y2="35" stroke="#2563eb" stroke-width="2"/>
      <line x1="125" y1="100" x2="148" y2="35" stroke="#2563eb" stroke-width="2"/>
      <line x1="48" y1="35" x2="148" y2="35" stroke="#2563eb" stroke-width="2"/>
      <!-- 4 Plastic Hinges at bases & top joints -->
      <circle cx="25" cy="100" r="3.5" fill="#1e293b"/>
      <circle cx="48" cy="35" r="3.5" fill="#1e293b"/>
      <circle cx="125" cy="100" r="3.5" fill="#1e293b"/>
      <circle cx="148" cy="35" r="3.5" fill="#1e293b"/>
      <text x="85" y="22" fill="#1e293b" font-size="9.5" font-weight="700" text-anchor="middle">2. Sway Mechanism</text>
      <text x="85" y="118" fill="#047857" font-size="9.5" font-weight="700" text-anchor="middle">W_c = 4.00 Mp/L</text>
    </g>

    <!-- Mode 3: Combined Mechanism (Right - CRITICAL) -->
    <g transform="translate(350, 5)">
      <line x1="25" y1="100" x2="48" y2="35" stroke="#047857" stroke-width="2.2"/>
      <line x1="125" y1="100" x2="148" y2="35" stroke="#047857" stroke-width="2.2"/>
      <line x1="48" y1="35" x2="98" y2="60" stroke="#047857" stroke-width="2.2"/>
      <line x1="98" y1="60" x2="148" y2="35" stroke="#047857" stroke-width="2.2"/>
      <!-- 4 Plastic Hinges: Left Base, Center Beam, Right Joint, Right Base -->
      <circle cx="25" cy="100" r="4" fill="#047857"/>
      <circle cx="98" cy="60" r="4" fill="#047857"/>
      <circle cx="148" cy="35" r="4" fill="#047857"/>
      <circle cx="125" cy="100" r="4" fill="#047857"/>
      <text x="85" y="22" fill="#047857" font-size="10" font-weight="800" text-anchor="middle">3. Combined (Critical)</text>
      <text x="85" y="118" fill="#047857" font-size="10" font-weight="800" text-anchor="middle">W_c = 2.40 Mp/L (Min)</text>
    </g>
  </svg>'''
    return wrap_svg(svg, "Fig.: Kinematic Plastic Collapse Mechanisms for Portal Frame Fig. 5 (Combined Mechanism is Critical)")

def diag_q5_or_i_tsection():
    svg = '''<svg viewBox="0 0 460 145" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- T-Section: Flange 50 x 10, Web 15 x 40. Total depth = 50mm -->
    <!-- Scale: 2px = 1mm. Height = 100px. Offset (50, 15) -->
    <g transform="translate(50, 15)">
      <!-- Flange: 50mm wide x 10mm thick = 100px wide x 20px thick -->
      <rect x="0" y="0" width="100" height="20" fill="none" stroke="#1e293b" stroke-width="1.4"/>
      <!-- Web: 15mm thick x 40mm deep = 30px thick x 80px deep. Centered: x = (100-30)/2 = 35 -->
      <rect x="35" y="20" width="30" height="80" fill="none" stroke="#1e293b" stroke-width="1.4"/>
      
      <!-- PNA (Equal Area Axis) at 13.33mm from top = 26.7px from top -->
      <line x1="-15" y1="26.7" x2="115" y2="26.7" stroke="#047857" stroke-width="1.5" stroke-dasharray="4,3"/>
      <text x="120" y="30" fill="#047857" font-size="9.5" font-weight="700">PNA (13.33 mm)</text>
      
      <!-- Elastic Neutral Axis ENA at 31.8mm from base = 36.4px from top -->
      <line x1="15" y1="36.4" x2="85" y2="36.4" stroke="#2563eb" stroke-width="1" stroke-dasharray="3,2"/>
      <text x="88" y="46" fill="#2563eb" font-size="8.5">ENA (18.2 mm)</text>
      
      <!-- Dimensions -->
      <text x="50" y="-5" fill="#64748b" font-size="9" text-anchor="middle">50 mm</text>
      <text x="-5" y="14" fill="#64748b" font-size="8.5" text-anchor="end">10</text>
      <text x="25" y="65" fill="#64748b" font-size="8.5" text-anchor="end">40</text>
      <text x="50" y="112" fill="#64748b" font-size="8.5" text-anchor="middle">15 mm</text>
    </g>

    <!-- Plastic Stress Blocks (Right) -->
    <g transform="translate(260, 15)">
      <line x1="50" y1="0" x2="50" y2="100" stroke="#94a3b8" stroke-width="1"/>
      
      <!-- Compression Block (Above PNA: 0 to 26.7px) -->
      <rect x="50" y="0" width="35" height="26.7" fill="rgba(37, 99, 235, 0.15)" stroke="#2563eb" stroke-width="1"/>
      <text x="92" y="16" fill="#2563eb" font-size="9" font-weight="600">+fy (Comp)</text>
      
      <!-- Tension Block (Below PNA: 26.7px to 100px) -->
      <rect x="15" y="26.7" width="35" height="73.3" fill="rgba(239, 68, 68, 0.12)" stroke="#ef4444" stroke-width="1"/>
      <text x="8" y="65" fill="#ef4444" font-size="9" font-weight="600" text-anchor="end">-fy (Tens)</text>
      
      <text x="50" y="115" fill="#1e293b" font-size="9.5" font-weight="700" text-anchor="middle">Plastic Stress Blocks (Z_p = 10.8 cm³)</text>
    </g>
  </svg>'''
    return wrap_svg(svg, "Fig.: T-Section Dimensions (Fig. 6), Plastic Neutral Axis (PNA) and Fully Plastic Stress Blocks")

def get_all_diagrams():
    return {
        '2026-Q1c': diag_q1c_reaction_locus(),
        '2026-Q1d': diag_q1d_bmd(),
        '2026-Q1d_OR': diag_q1d_or_section(),
        '2026-Q2b': diag_q2b_frame_bmd(),
        '2026-Q2b_OR': diag_q2b_or_bmd(),
        '2026-Q3b': diag_q3b_bmd(),
        '2026-Q3b_OR': diag_q3b_or_bmd(),
        '2026-Q4a': diag_q4a_ild(),
        '2026-Q4a_OR': diag_q4a_or_ild(),
        '2026-Q5a_i': diag_q5a_shape_factor(),
        '2026-Q5a_ii': diag_q5a_ii_mechanisms(),
        '2026-Q5_OR_i': diag_q5_or_i_tsection()
    }

if __name__ == '__main__':
    import json
    out_path = '/tmp/sa2_2026_minimal_diagrams.json'
    diags = get_all_diagrams()
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(diags, f, indent=2)
    print(f'✓ Exported {len(diags)} minimal diagrams to {out_path}')
