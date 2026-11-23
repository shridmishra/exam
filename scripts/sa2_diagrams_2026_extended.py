"""
Extended Vector SVG Engineering Diagrams Suite for Structural Analysis - II: 2026 Examination Paper.
Adds step-by-step solvable diagrams for all 17 questions:
- Coordinate integration schematics
- Elemental equilibrium & strain diagrams
- Geometric proofs of reaction loci
- Bending Moment Diagrams (Sagging/Hogging peaks)
- Shear Force Diagrams (SFD)
- Force & Displacement method structural dual models
- Matrix method unit displacement & released cantilever states
- Influence line diagrams (ILD) for horizontal thrust, moment, and support reactions
- Plastic collapse virtual work kinematic mechanisms (Beam, Sway, Combined)
- Stress distribution blocks (Elastic vs Plastic) & Plastic Neutral Axis (PNA)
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
      <pattern id="hatch-green" width="8" height="8" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
        <line x1="0" y1="0" x2="0" y2="8" stroke="#10b981" stroke-width="1.2" opacity="0.4"/>
      </pattern>
      <pattern id="hatch-red" width="8" height="8" patternTransform="rotate(-45 0 0)" patternUnits="userSpaceOnUse">
        <line x1="0" y1="0" x2="0" y2="8" stroke="#ef4444" stroke-width="1.2" opacity="0.4"/>
      </pattern>
    </defs>"""

def wrap_box(svg_str, caption):
    return f'<div class="sol-diagram-box">\n  {svg_str}\n  <span class="sol-diagram-caption">{caption}</span>\n</div>'

# =========================================================================
# 2026-Q1a Step 2: Semicircular Arch Angular Integration Coordinate Diagram
# =========================================================================
def diag_2026_q1a_element():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Base Springing Axis -->
    <line x1="70" y1="180" x2="470" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Semicircular Rib: Center (270, 180), R = 150 px -->
    <path d="M 120 180 A 150 150 0 0 1 420 180" fill="none" stroke="currentColor" stroke-width="3"/>
    
    <!-- Center Point O -->
    <circle cx="270" cy="180" r="3.5" fill="#64748b"/>
    <text x="270" y="196" fill="#64748b" font-size="12" font-weight="700" text-anchor="middle">O (Center)</text>
    
    <!-- Differential Element ds at angle θ: say θ = 65 deg -->
    <!-- x = 270 - 150*cos(65) = 270 - 63.4 = 206.6, y = 180 - 150*sin(65) = 180 - 135.9 = 44.1 -->
    <line x1="270" y1="180" x2="206.6" y2="44.1" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="3,3"/>
    <line x1="206.6" y1="44.1" x2="206.6" y2="180" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="2,2"/>
    
    <!-- Arc ds highlight -->
    <path d="M 213 47 A 150 150 0 0 0 200 42" fill="none" stroke="#ef4444" stroke-width="5"/>
    <circle cx="206.6" cy="44.1" r="3" fill="#ef4444"/>
    <text x="180" y="36" fill="#ef4444" font-size="11" font-weight="700">Element ds = R dθ</text>
    <text x="220" y="110" fill="#f59e0b" font-size="11" font-weight="700">y = R sin θ</text>
    <text x="235" y="130" fill="#64748b" font-size="10">R = 8 m</text>
    
    <!-- Horizontal coordinate x from left springing A -->
    <line x1="120" y1="180" x2="206.6" y2="180" stroke="#3b82f6" stroke-width="2"/>
    <text x="160" y="172" fill="#3b82f6" font-size="11" font-weight="600" text-anchor="middle">x = R(1 - cos θ)</text>
    
    <!-- Theta Angle Arc -->
    <path d="M 210 180 A 60 60 0 0 0 244.6 125.6" fill="none" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="240" y="165" fill="#3b82f6" font-size="11" font-weight="700">θ</text>
    
    <!-- Springing Labels -->
    <text x="105" y="185" fill="currentColor" font-size="13" font-weight="700">A</text>
    <text x="430" y="185" fill="currentColor" font-size="13" font-weight="700">B</text>
    
    <!-- Integration limits text box -->
    <rect x="330" y="50" width="180" height="70" rx="5" fill="hsl(var(--card))" stroke="#64748b" stroke-width="1"/>
    <text x="340" y="70" fill="currentColor" font-size="11" font-weight="700">Integration Form:</text>
    <text x="340" y="88" fill="#10b981" font-size="11">∫ y² ds = π R³ / 2</text>
    <text x="340" y="106" fill="#3b82f6" font-size="11">H = (W / π) sin² α</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Angular Coordinate System for Two-Hinged Semicircular Arch Integration")

# =========================================================================
# 2026-Q1b Step 2: Arch Differential Element Equilibrium & Strain Components
# =========================================================================
def diag_2026_q1b_element():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Center Segment Element ds -->
    <path d="M 160 120 C 230 70 310 70 380 120" fill="none" stroke="currentColor" stroke-width="8" stroke-linecap="round"/>
    
    <!-- Normal Thrust N Arrows at ends -->
    <line x1="100" y1="150" x2="155" y2="124" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="90" y="165" fill="#10b981" font-size="12" font-weight="700">Thrust N</text>
    
    <line x1="440" y1="150" x2="385" y2="124" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="400" y="165" fill="#10b981" font-size="12" font-weight="700">Thrust N</text>
    
    <!-- Differential Length Marker -->
    <line x1="160" y1="105" x2="380" y2="105" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="270" y="98" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Original Element ds</text>
    
    <!-- Strain Components Annotation -->
    <rect x="70" y="15" width="400" height="48" rx="6" fill="hsl(var(--card))" stroke="#3b82f6" stroke-width="1"/>
    <text x="85" y="34" fill="#3b82f6" font-size="11" font-weight="700">Thermal Expansion: +α · T · ds  (Spans outwards)</text>
    <text x="85" y="52" fill="#ef4444" font-size="11" font-weight="700">Rib Shortening Strain: -[N / (A · E)] · ds  (Compresses inwards)</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Differential Arch Rib Element Subjected to Normal Thrust & Temperature Strain")

# =========================================================================
# 2026-Q1c Step 2: Reaction Locus Envelope Proof (y = πR / 2)
# =========================================================================
def diag_2026_q1c_geometry():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Horizontal Baseline -->
    <line x1="60" y1="180" x2="480" y2="180" stroke="#64748b" stroke-width="1.5"/>
    
    <!-- Semicircular Arch Rib R = 140 -->
    <path d="M 130 180 A 140 140 0 0 1 410 180" fill="none" stroke="currentColor" stroke-width="3"/>
    
    <!-- Horizontal Reaction Locus Line at y = pi*R/2 = 1.57 * 140 = 220 (scaled to y = 45) -->
    <line x1="80" y1="50" x2="460" y2="50" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="6,4"/>
    <text x="470" y="54" fill="#ef4444" font-size="12" font-weight="700">Reaction Locus: y = πR / 2</text>
    
    <!-- Reaction Line R_A passing through (130, 180) and P(220, 50) -->
    <line x1="130" y1="180" x2="220" y2="50" stroke="#3b82f6" stroke-width="2"/>
    <!-- Reaction Line R_B passing through (410, 180) and P(220, 50) -->
    <line x1="410" y1="180" x2="220" y2="50" stroke="#10b981" stroke-width="2"/>
    
    <!-- Intersection Point P -->
    <circle cx="220" cy="50" r="4.5" fill="#ef4444"/>
    <text x="220" y="38" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">P (Reaction Intersection Point)</text>
    <line x1="220" y1="50" x2="220" y2="180" stroke="#64748b" stroke-width="1" stroke-dasharray="3,3"/>
    
    <!-- Height Dimension pi R / 2 -->
    <line x1="110" y1="180" x2="110" y2="50" stroke="#ef4444" stroke-width="1.2" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="95" y="115" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">1.57 R</text>
    
    <!-- Support nodes -->
    <text x="120" y="195" fill="currentColor" font-size="13" font-weight="700">A</text>
    <text x="415" y="195" fill="currentColor" font-size="13" font-weight="700">B</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Geometric Proof of Straight Horizontal Reaction Locus Line at Constant Height y = 1.57 R")

# =========================================================================
# 2026-Q1d Step 2: Parabolic Arch Beam Moment (μ) vs Arch Thrust Moment (H·y)
# =========================================================================
def diag_2026_q1d_bm_components():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Baseline Axis -->
    <line x1="60" y1="170" x2="480" y2="170" stroke="#64748b" stroke-width="1.5"/>
    
    <!-- Simply Supported Beam Moment Curve μ (Blue) -->
    <!-- Max at x=10m (200px from left): say y = 50px -->
    <path d="M 80 170 C 130 90 200 45 280 65 C 360 85 420 135 460 170" fill="none" stroke="#3b82f6" stroke-width="3"/>
    <text x="210" y="55" fill="#3b82f6" font-size="12" font-weight="700">Beam Moment Curve μ(x)</text>
    
    <!-- Arch Thrust Moment Curve H·y (Amber dashed) -->
    <!-- Perfect Parabola from (80,170) to (460,170) with vertex at (270, 75) -->
    <path d="M 80 170 Q 270 40 460 170" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="5,3"/>
    <text x="320" y="80" fill="#f59e0b" font-size="12" font-weight="700">Arch Thrust Moment H·y(x)</text>
    
    <!-- Hatch between curves representing Resultant Moment M = μ - H·y -->
    <text x="160" y="115" fill="#10b981" font-size="11" font-weight="700">+Sagging Region</text>
    <text x="370" y="115" fill="#ef4444" font-size="11" font-weight="700">-Hogging Region</text>
    
    <!-- Node labels -->
    <text x="75" y="185" fill="currentColor" font-size="12" font-weight="700">A (x=0)</text>
    <text x="260" y="185" fill="currentColor" font-size="12" font-weight="700">Midspan (15m)</text>
    <text x="450" y="185" fill="currentColor" font-size="12" font-weight="700">B (30m)</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Superposition of Simply Supported Moment μ(x) and Relief Moment H·y(x)")

# =========================================================================
# 2026-Q1d Step 3: Resultant Bending Moment Diagram (BMD)
# =========================================================================
def diag_2026_q1d_bmd():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum Line -->
    <line x1="60" y1="120" x2="480" y2="120" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="124" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="485" y="124" fill="currentColor" font-size="12" font-weight="700">B</text>
    
    <!-- Positive Sagging Moment Wave (Left Half): peak +185.0 kNm at x = 10m -->
    <path d="M 70 120 Q 150 40 220 120" fill="url(#hatch-green)" stroke="#10b981" stroke-width="2.5"/>
    <text x="150" y="55" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">+185.0 kN·m (Sagging)</text>
    <text x="150" y="70" fill="#64748b" font-size="10" text-anchor="middle">at x = 10.0 m (Under 30 kN Load)</text>
    
    <!-- Negative Hogging Moment Wave (Right Half): peak -193.4 kNm at x = 22.8m -->
    <path d="M 220 120 Q 340 195 470 120" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="2.5"/>
    <text x="340" y="165" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">-193.4 kN·m (Hogging)</text>
    <text x="340" y="180" fill="#64748b" font-size="10" text-anchor="middle">at x = 22.8 m (7.2m from B)</text>
    
    <!-- Central inflection point -->
    <circle cx="220" cy="120" r="3" fill="#64748b"/>
    <text x="220" y="110" fill="#64748b" font-size="10" text-anchor="middle">Contraflexure</text>
  </svg>"""
    return wrap_box(svg, "Step 3: Final Resultant Bending Moment Diagram (BMD) Showing Peak Sagging & Hogging Moments")

# =========================================================================
# 2026-Q1d_OR Step 1: Loading Diagram (Span 20m, Rise 6m, UDL on 5m)
# =========================================================================
def diag_2026_q1d_or_loading():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Springing Axis -->
    <line x1="60" y1="180" x2="480" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>
    
    <!-- Parabolic Arch Rib: L = 20m (scaled 400px, 80 to 480), h = 6m (scaled 120px) -->
    <path d="M 80 180 Q 280 60 480 180" fill="none" stroke="currentColor" stroke-width="3.5"/>
    
    <!-- UDL 15 kN/m for first 5m (from x=80 to x=180) -->
    <rect x="80" y="115" width="100" height="15" fill="none" stroke="#ef4444" stroke-width="1.5"/>
    <!-- UDL Arrows -->
    <line x1="90" y1="100" x2="90" y2="128" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="115" y1="100" x2="115" y2="128" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="140" y1="100" x2="140" y2="128" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="165" y1="100" x2="165" y2="128" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <text x="130" y="92" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">w = 15 kN/m (5m)</text>
    
    <!-- Reactions -->
    <line x1="80" y1="215" x2="80" y2="185" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="40" y="210" fill="#10b981" font-size="11" font-weight="700">V_A = 65.6 kN</text>
    
    <line x1="480" y1="215" x2="480" y2="185" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="440" y="210" fill="#10b981" font-size="11" font-weight="700">V_B = 9.4 kN</text>
    
    <!-- Horizontal Thrust -->
    <line x1="35" y1="180" x2="72" y2="180" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="30" y="172" fill="#10b981" font-size="11" font-weight="700">H = 18.43 kN</text>
    
    <!-- Section Cut at 5m marker -->
    <line x1="180" y1="130" x2="180" y2="180" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="3,3"/>
    <circle cx="180" cy="135" r="4" fill="#3b82f6"/>
    <text x="180" y="125" fill="#3b82f6" font-size="11" font-weight="700">Section x = 5m</text>
  </svg>"""
    return wrap_box(svg, "Step 1: Parabolic Arch Loading & Support Reactions (L = 20m, h = 6m, UDL on 5m)")

# =========================================================================
# 2026-Q2a Step 1: Force Method Structural Transformation
# =========================================================================
def diag_2026_q2a_force_method():
    svg = f"""<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Indeterminate Continuous Beam (Top) -->
    <line x1="60" y1="40" x2="460" y2="40" stroke="currentColor" stroke-width="3"/>
    <polygon points="60,40 52,55 68,55" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <polygon points="260,40 252,55 268,55" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <polygon points="460,40 452,55 468,55" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <text x="475" y="44" fill="currentColor" font-size="11" font-weight="600">Actual (D_s = 1)</text>
    
    <!-- Transform Arrow Down -->
    <line x1="260" y1="65" x2="260" y2="95" stroke="#3b82f6" stroke-width="2" marker-end="url(#arr-blue)"/>
    <text x="270" y="85" fill="#3b82f6" font-size="10" font-weight="700">Remove Redundant Support</text>
    
    <!-- Released Primary Determinate Structure (Bottom) -->
    <line x1="60" y1="130" x2="460" y2="130" stroke="currentColor" stroke-width="3"/>
    <polygon points="60,130 52,145 68,145" fill="none" stroke="currentColor" stroke-width="1.5"/>
    <polygon points="460,130 452,145 468,145" fill="none" stroke="currentColor" stroke-width="1.5"/>
    
    <!-- Redundant Force R_B applied -->
    <line x1="260" y1="165" x2="260" y2="135" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="270" y="160" fill="#10b981" font-size="12" font-weight="700">Redundant Force R_B</text>
    
    <text x="70" y="165" fill="#64748b" font-size="11">Compatibility Condition: Δ_B + f_BB · R_B = 0</text>
  </svg>"""
    return wrap_box(svg, "Force Method: Releasing Redundant Restraints to Establish Determinate Base Structure")

# =========================================================================
# 2026-Q2a Step 2: Displacement Method Structural Transformation
# =========================================================================
def diag_2026_q2a_disp_method():
    svg = f"""<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Indeterminate Beam (Top) -->
    <line x1="60" y1="40" x2="460" y2="40" stroke="currentColor" stroke-width="3"/>
    <circle cx="260" cy="40" r="5" fill="#fff" stroke="currentColor" stroke-width="2"/>
    <text x="260" y="25" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="middle">Unknown Joint Rotation θ_B</text>
    
    <!-- Transform Arrow Down -->
    <line x1="260" y1="65" x2="260" y2="95" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    <text x="270" y="85" fill="#ef4444" font-size="10" font-weight="700">Apply Artificial Rotational Lock</text>
    
    <!-- Clamped Kinematically Determinate Structure (Bottom) -->
    <line x1="60" y1="130" x2="460" y2="130" stroke="currentColor" stroke-width="3"/>
    <rect x="252" y="118" width="16" height="24" fill="#ef4444" rx="2"/>
    <text x="275" y="135" fill="#ef4444" font-size="11" font-weight="700">Clamp Locked: θ_B = 0</text>
    
    <!-- Equilibrium equation -->
    <text x="70" y="165" fill="#64748b" font-size="11">Equilibrium Condition: Σ M_B = K_BA θ_B + K_BC θ_B + MF_B = 0</text>
  </svg>"""
    return wrap_box(svg, "Displacement Method: Locking Degrees of Freedom & Applying Joint Equilibrium")

# =========================================================================
# 2026-Q2b_OR Step 1: Continuous Beam ABC Loading & Geometry
# =========================================================================
def diag_2026_q2b_or_beam():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Dimension lines -->
    <line x1="70" y1="25" x2="270" y2="25" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="170" y="20" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Span AB = 5 m (I)</text>
    
    <line x1="270" y1="25" x2="470" y2="25" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="370" y="20" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Span BC = 4 m (3I)</text>
    
    <!-- Beam Axis -->
    <line x1="70" y1="120" x2="470" y2="120" stroke="currentColor" stroke-width="3.5"/>
    
    <!-- Load on AB: 100 kN at midspan (x = 170) -->
    <line x1="170" y1="65" x2="170" y2="114" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="170" y="55" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">100 kN</text>
    
    <!-- Load on BC: UDL 24 kN/m (x = 270 to 470) -->
    <rect x="270" y="90" width="200" height="15" fill="none" stroke="#ef4444" stroke-width="1.5"/>
    <line x1="300" y1="78" x2="300" y2="102" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="340" y1="78" x2="340" y2="102" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="380" y1="78" x2="380" y2="102" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <line x1="420" y1="78" x2="420" y2="102" stroke="#ef4444" stroke-width="1.5" marker-end="url(#arr-red)"/>
    <text x="370" y="72" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">w = 24 kN/m</text>
    
    <!-- Supports -->
    <!-- Support A: Hinge -->
    <polygon points="70,120 62,136 78,136" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <text x="70" y="152" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">A (Hinged)</text>
    
    <!-- Support B: Roller (Settles 20mm) -->
    <circle cx="270" cy="126" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/>
    <text x="270" y="152" fill="#3b82f6" font-size="12" font-weight="700" text-anchor="middle">B (Sinks 20mm)</text>
    
    <!-- Support C: Fixed -->
    <line x1="470" y1="100" x2="470" y2="140" stroke="currentColor" stroke-width="4"/>
    <line x1="470" y1="105" x2="480" y2="115" stroke="currentColor" stroke-width="1.5"/>
    <line x1="470" y1="120" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="470" y="152" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">C (Fixed)</text>
  </svg>"""
    return wrap_box(svg, "Step 1: Continuous Beam ABC Loading & Support Boundary Conditions (Settlement at B)")

# =========================================================================
# 2026-Q2b_OR Step 3: Final Bending Moment Diagram (BMD)
# =========================================================================
def diag_2026_q2b_or_bmd():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum line -->
    <line x1="60" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="134" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="265" y="145" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="485" y="134" fill="currentColor" font-size="12" font-weight="700">C</text>
    
    <!-- Support Hogging Moments (Red): M_B = -72.4 kNm, M_C = -34.8 kNm -->
    <polygon points="70,130 270,80 470,105 470,130 70,130" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="2"/>
    <circle cx="270" cy="80" r="3.5" fill="#ef4444"/>
    <text x="270" y="72" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">M_B = -72.4 kNm</text>
    
    <circle cx="470" cy="105" r="3.5" fill="#ef4444"/>
    <text x="440" y="98" fill="#ef4444" font-size="11" font-weight="700">M_C = -34.8 kNm</text>
    
    <!-- Free Sagging Moment Parabolas / Triangles (Green) -->
    <!-- Span AB Point Load Triangle: Peak WL/4 = 100*5/4 = 125 kNm (Net sagging ~ +78.8 kNm) -->
    <path d="M 70 130 L 170 185 L 270 130" fill="none" stroke="#10b981" stroke-width="2"/>
    <text x="170" y="200" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Sagging +78.8 kNm</text>
    
    <!-- Span BC UDL Parabola: Peak wL^2/8 = 24*16/8 = 48 kNm (Net sagging ~ +14.2 kNm) -->
    <path d="M 270 130 Q 370 170 470 130" fill="none" stroke="#10b981" stroke-width="2"/>
    <text x="370" y="180" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Sagging +14.2 kNm</text>
  </svg>"""
    return wrap_box(svg, "Step 3: Final Bending Moment Diagram (BMD) Superposing Span Sagging & Settlement Hogging Moments")

# =========================================================================
# 2026-Q3a Step 1: Flexibility Matrix vs Stiffness Matrix Core Formulations
# =========================================================================
def diag_2026_q3a_matrix_dual():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Left Box: Flexibility Matrix Method -->
    <rect x="20" y="20" width="235" height="160" rx="6" fill="hsl(var(--card))" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="137" y="45" fill="#3b82f6" font-size="13" font-weight="700" text-anchor="middle">Flexibility Matrix Method</text>
    <text x="35" y="70" fill="currentColor" font-size="11">• Unknowns: Redundant Forces {{Q}}</text>
    <text x="35" y="90" fill="currentColor" font-size="11">• Governed by: Compatibility</text>
    <text x="35" y="110" fill="currentColor" font-size="11">• System Matrix: [F] {{Q}} = {{Δ}}</text>
    <text x="35" y="130" fill="#64748b" font-size="10">• Suitability: Low Static Indeterminacy (D_s)</text>
    <text x="35" y="150" fill="#10b981" font-size="11" font-weight="600">f_ij = ∫ (m_i · m_j / EI) ds</text>
    
    <!-- Right Box: Stiffness Matrix Method -->
    <rect x="285" y="20" width="235" height="160" rx="6" fill="hsl(var(--card))" stroke="#ef4444" stroke-width="1.5"/>
    <text x="402" y="45" fill="#ef4444" font-size="13" font-weight="700" text-anchor="middle">Stiffness Matrix Method</text>
    <text x="300" y="70" fill="currentColor" font-size="11">• Unknowns: Displacements / Rotations {{D}}</text>
    <text x="300" y="90" fill="currentColor" font-size="11">• Governed by: Equilibrium</text>
    <text x="300" y="110" fill="currentColor" font-size="11">• System Matrix: [K] {{D}} = {{P}}</text>
    <text x="300" y="130" fill="#64748b" font-size="10">• Suitability: Highly Indeterminate Frames</text>
    <text x="300" y="150" fill="#ef4444" font-size="11" font-weight="600">k_ij = Forces from unit displacement</text>
  </svg>"""
    return wrap_box(svg, "Step 1: Structural Dual Principles: Flexibility Matrix vs Stiffness Matrix Methods")

# =========================================================================
# 2026-Q3b Step 2: Continuous Beam ABC Unit Rotation & Stiffness Form
# =========================================================================
def diag_2026_q3b_unit_rotation():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Beam Axis -->
    <line x1="70" y1="120" x2="470" y2="120" stroke="currentColor" stroke-width="3"/>
    
    <!-- Rotation θ_B = 1 Applied at Node B -->
    <circle cx="270" cy="120" r="5" fill="#3b82f6"/>
    <path d="M 255 105 A 20 20 0 1 1 285 105" fill="none" stroke="#3b82f6" stroke-width="2" marker-end="url(#arr-blue)"/>
    <text x="270" y="90" fill="#3b82f6" font-size="12" font-weight="700" text-anchor="middle">Unit Rotation θ_B = 1</text>
    
    <!-- Rotational Stiffness Moments -->
    <text x="160" y="145" fill="#10b981" font-size="11" font-weight="700">k_BA = 4EI / 10 = 0.40 EI</text>
    <text x="340" y="145" fill="#10b981" font-size="11" font-weight="700">k_BC = 4EI / 8 = 0.50 EI</text>
    
    <!-- Joint Stiffness Box -->
    <rect x="140" y="20" width="260" height="40" rx="5" fill="hsl(var(--card))" stroke="#10b981" stroke-width="1.5"/>
    <text x="270" y="44" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">Total K_11 = 0.40EI + 0.50EI = 0.90 EI</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Generation of Direct Stiffness Coefficient K_11 via Unit Angular Rotation θ_B = 1")

# =========================================================================
# 2026-Q3b Step 3: Final Bending Moment Diagram (BMD)
# =========================================================================
def diag_2026_q3b_bmd():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum line -->
    <line x1="60" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="134" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="265" y="145" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="485" y="134" fill="currentColor" font-size="12" font-weight="700">C</text>
    
    <!-- Support Hogging Moment at B (Red Triangle): M_B = -160 kNm -->
    <polygon points="70,130 270,60 470,130" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="2"/>
    <circle cx="270" cy="60" r="4" fill="#ef4444"/>
    <text x="270" y="48" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">M_B = -160 kN·m (Hogging)</text>
    
    <!-- Free Sagging Moment on Span AB (Midspan load 72 kN): WL/4 = 72*10/4 = 180 kNm -->
    <path d="M 70 130 L 170 190 L 270 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <text x="170" y="205" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+180 kN·m (Sagging)</text>
    
    <!-- Free Sagging Moment on Span BC (UDL 36 kN/m): wL^2/8 = 36*64/8 = 288 kNm -->
    <path d="M 270 130 Q 370 195 470 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <text x="370" y="205" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">+288 kN·m (Sagging)</text>
  </svg>"""
    return wrap_box(svg, "Step 3: Final Bending Moment Diagram (BMD) Showing Hogging at Support B (-160 kNm) & Midspan Sagging")

# =========================================================================
# 2026-Q3b_OR Step 2: Primary Released Cantilever Structure
# =========================================================================
def diag_2026_q3b_or_released():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Fixed Wall at A -->
    <line x1="70" y1="70" x2="70" y2="150" stroke="currentColor" stroke-width="4"/>
    <line x1="60" y1="80" x2="70" y2="90" stroke="currentColor" stroke-width="1.5"/>
    <line x1="60" y1="105" x2="70" y2="115" stroke="currentColor" stroke-width="1.5"/>
    <line x1="60" y1="130" x2="70" y2="140" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="115" fill="currentColor" font-size="13" font-weight="700">A</text>
    
    <!-- Cantilever Beam AC -->
    <line x1="70" y1="110" x2="470" y2="110" stroke="currentColor" stroke-width="3.5"/>
    
    <!-- Redundant Forces Q_1 and Q_2 acting upwards -->
    <line x1="270" y1="160" x2="270" y2="116" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="270" y="175" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Redundant Q_1 = R_B</text>
    
    <line x1="470" y1="160" x2="470" y2="116" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="470" y="175" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Redundant Q_2 = R_C</text>
    
    <!-- Applied point loads on cantilever -->
    <line x1="170" y1="65" x2="170" y2="104" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    <text x="170" y="55" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">24 kN</text>
    
    <line x1="370" y1="65" x2="370" y2="104" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-red)"/>
    <text x="370" y="55" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">12 kN</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Primary Released Cantilever Beam AC Subjected to Applied Loads & Redundant Forces Q_1, Q_2")

# =========================================================================
# 2026-Q4a Step 2: ILD for Bending Moment at Quarter Span (x = 3m or 4m)
# =========================================================================
def diag_2026_q4a_ild_moment():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum line -->
    <line x1="60" y1="110" x2="480" y2="110" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="114" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="200" y="105" fill="currentColor" font-size="11" font-weight="700">D (x=4m)</text>
    <text x="485" y="114" fill="currentColor" font-size="12" font-weight="700">B</text>
    
    <!-- Positive Loop (0 to 4m): Peak +1.33 m at x = 4m -->
    <path d="M 60 110 L 200 45 L 260 110" fill="url(#hatch-green)" stroke="#10b981" stroke-width="2.5"/>
    <text x="170" y="35" fill="#10b981" font-size="11" font-weight="700">+1.333 m (Max Sagging)</text>
    
    <!-- Negative Loop (4m to 12m): Peak -1.56 m at x = 8m -->
    <path d="M 260 110 Q 370 175 480 110" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="2.5"/>
    <text x="370" y="195" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">-1.562 m (Max Hogging)</text>
    
    <!-- Load Multiplier Note -->
    <rect x="250" y="15" width="230" height="28" rx="4" fill="hsl(var(--card))" stroke="#3b82f6" stroke-width="1"/>
    <text x="365" y="33" fill="#3b82f6" font-size="11" font-weight="600" text-anchor="middle">For 50 kN Load: M_max = 50 × η</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Influence Line Diagram (ILD) for Bending Moment at Section D (x = 4m)")

# =========================================================================
# 2026-Q4a_OR Step 2: Müller-Breslau ILD for Support Reaction R_B
# =========================================================================
def diag_2026_q4a_or_ild_rb():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum line -->
    <line x1="60" y1="140" x2="480" y2="140" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="144" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="305" y="155" fill="currentColor" font-size="12" font-weight="700">B (7m)</text>
    <text x="485" y="144" fill="currentColor" font-size="12" font-weight="700">C (12m)</text>
    
    <!-- Unit Displacement Δ_B = 1 upwards -->
    <!-- Deflected shape curve: 0 at A, +1.00 at B, 0 at C -->
    <path d="M 60 140 Q 200 45 305 45 Q 400 45 480 140" fill="url(#hatch-green)" stroke="#10b981" stroke-width="2.5"/>
    <circle cx="305" cy="45" r="4.5" fill="#10b981"/>
    <text x="305" y="32" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">Peak Ordinate η_B = +1.000</text>
    
    <!-- Unit Displacement Arrow -->
    <line x1="305" y1="135" x2="305" y2="52" stroke="#3b82f6" stroke-width="2" marker-end="url(#arr-blue)"/>
    <text x="315" y="95" fill="#3b82f6" font-size="11" font-weight="700">Δ_B = 1.0</text>
    
    <!-- Ordinate callout -->
    <text x="180" y="75" fill="#64748b" font-size="10">Midspan AB: η = +0.58</text>
    <text x="410" y="75" fill="#64748b" font-size="10">Midspan BC: η = +0.55</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Müller-Breslau Influence Line Diagram (ILD) for Intermediate Support Reaction R_B")

# =========================================================================
# 2026-Q5a_i Step 1: Rectangular Section Stress Blocks (S = 1.50)
# =========================================================================
def diag_2026_q5a_rect():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Section Dimensions b x d -->
    <rect x="50" y="35" width="80" height="140" fill="none" stroke="currentColor" stroke-width="2.5"/>
    <line x1="50" y1="20" x2="130" y2="20" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="90" y="15" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">b</text>
    <line x1="35" y1="35" x2="35" y2="175" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="25" y="110" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">d</text>
    <line x1="45" y1="105" x2="135" y2="105" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="3,3"/>
    <text x="90" y="120" fill="#ef4444" font-size="10" font-weight="700" text-anchor="middle">Neutral Axis</text>
    
    <!-- Elastic Triangular Stress -->
    <line x1="220" y1="35" x2="220" y2="175" stroke="#64748b" stroke-width="1.5"/>
    <polygon points="220,105 270,35 220,35" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="1.5"/>
    <polygon points="220,105 170,175 220,175" fill="url(#hatch-green)" stroke="#10b981" stroke-width="1.5"/>
    <text x="220" y="25" fill="currentColor" font-size="11" font-weight="700" text-anchor="middle">Elastic: Z_e = b d² / 6</text>
    
    <!-- Plastic Rectangular Blocks -->
    <line x1="380" y1="35" x2="380" y2="175" stroke="#64748b" stroke-width="1.5"/>
    <rect x="380" y="35" width="55" height="70" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="1.5"/>
    <rect x="325" y="105" width="55" height="70" fill="url(#hatch-green)" stroke="#10b981" stroke-width="1.5"/>
    <text x="410" y="25" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">Plastic: Z_p = b d² / 4</text>
    
    <!-- Shape factor result badge -->
    <rect x="440" y="80" width="85" height="45" rx="5" fill="hsl(var(--card))" stroke="#10b981" stroke-width="1.8"/>
    <text x="482" y="100" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">S = Z_p / Z_e</text>
    <text x="482" y="118" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">S = 1.50</text>
  </svg>"""
    return wrap_box(svg, "Step 1: Rectangular Section Elastic Stress Profile vs Fully Plastic Rectangular Stress Blocks (S = 1.50)")

# =========================================================================
# 2026-Q5a_i Step 2: Circular Section Stress Blocks (S = 1.70)
# =========================================================================
def diag_2026_q5a_circ():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Circle Section D -->
    <circle cx="100" cy="105" r="65" fill="none" stroke="currentColor" stroke-width="2.5"/>
    <line x1="35" y1="105" x2="165" y2="105" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="3,3"/>
    <text x="100" y="100" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">D = 2R</text>
    <text x="100" y="60" fill="#3b82f6" font-size="10" font-weight="700" text-anchor="middle">y_c = 4R / 3π</text>
    
    <!-- Plastic Centroid Arms y_c -->
    <line x1="100" y1="105" x2="100" y2="75" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <line x1="100" y1="105" x2="100" y2="135" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    
    <!-- Plastic Stress Blocks -->
    <line x1="280" y1="40" x2="280" y2="170" stroke="#64748b" stroke-width="1.5"/>
    <rect x="280" y="40" width="50" height="65" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="1.5"/>
    <rect x="230" y="105" width="50" height="65" fill="url(#hatch-green)" stroke="#10b981" stroke-width="1.5"/>
    <text x="310" y="30" fill="#ef4444" font-size="11" font-weight="700">+f_y (Comp)</text>
    <text x="250" y="185" fill="#10b981" font-size="11" font-weight="700">-f_y (Tens)</text>
    
    <!-- Analytical Derivation box -->
    <rect x="360" y="45" width="165" height="115" rx="5" fill="hsl(var(--card))" stroke="#10b981" stroke-width="1.5"/>
    <text x="370" y="70" fill="currentColor" font-size="11" font-weight="700">Circular Properties:</text>
    <text x="370" y="90" fill="#3b82f6" font-size="11">Z_e = π D³ / 32</text>
    <text x="370" y="110" fill="#ef4444" font-size="11">Z_p = D³ / 6</text>
    <text x="370" y="132" fill="#10b981" font-size="12" font-weight="700">S = 16 / (3π) ≈ 1.70</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Circular Section Semicircular Centroid Arms & Fully Plastic Stress Blocks (S = 1.70)")

# =========================================================================
# 2026-Q5a_ii Step 1: Portal Frame Loading & Critical Hinge Locations
# =========================================================================
def diag_2026_q5a_ii_frame():
    svg = f"""<svg viewBox="0 0 540 230" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Portal Frame: Height L (180 to 60), Span L (170 to 370) -->
    <!-- Column AC -->
    <line x1="170" y1="180" x2="170" y2="60" stroke="currentColor" stroke-width="3.5"/>
    <!-- Beam AB -->
    <line x1="170" y1="60" x2="370" y2="60" stroke="currentColor" stroke-width="3.5"/>
    <!-- Column BD -->
    <line x1="370" y1="60" x2="370" y2="180" stroke="currentColor" stroke-width="3.5"/>
    
    <!-- Fixed Bases C and D -->
    <line x1="150" y1="180" x2="190" y2="180" stroke="currentColor" stroke-width="3.5"/>
    <line x1="350" y1="180" x2="390" y2="180" stroke="currentColor" stroke-width="3.5"/>
    <text x="170" y="198" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">C (Fixed Base)</text>
    <text x="370" y="198" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle">D (Fixed Base)</text>
    
    <!-- Joint Names -->
    <text x="155" y="55" fill="currentColor" font-size="12" font-weight="700">A</text>
    <text x="380" y="55" fill="currentColor" font-size="12" font-weight="700">B</text>
    
    <!-- Loads -->
    <!-- Horizontal load W at joint B -->
    <line x1="100" y1="60" x2="160" y2="60" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="125" y="50" fill="#ef4444" font-size="12" font-weight="700">Load W</text>
    
    <!-- Vertical load 3W at midspan of AB (x = 270) -->
    <line x1="270" y1="15" x2="270" y2="52" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="270" y="10" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">3W</text>
    <circle cx="270" cy="60" r="3.5" fill="#3b82f6"/>
    <text x="270" y="75" fill="#3b82f6" font-size="10" font-weight="700" text-anchor="middle">E (Midspan)</text>
    
    <!-- 5 Possible Plastic Hinge Locations (Red circles) -->
    <circle cx="170" cy="175" r="4.5" fill="#ef4444"/>
    <circle cx="370" cy="175" r="4.5" fill="#ef4444"/>
    <circle cx="175" cy="65" r="4.5" fill="#ef4444"/>
    <circle cx="365" cy="65" r="4.5" fill="#ef4444"/>
    <circle cx="270" cy="60" r="4.5" fill="#ef4444"/>
    
    <!-- Dimensions -->
    <text x="270" y="125" fill="#64748b" font-size="11" text-anchor="middle">Span = L, Height = L</text>
    <text x="430" y="110" fill="#10b981" font-size="11" font-weight="700">N = 5 Possible Hinges</text>
    <text x="430" y="128" fill="#3b82f6" font-size="11" font-weight="700">D_s = 3 (Fixed-Fixed)</text>
    <text x="430" y="146" fill="#ef4444" font-size="11" font-weight="700">Independent Mechs = 2</text>
  </svg>"""
    return wrap_box(svg, "Step 1: Portal Frame Geometry, Loading & The Five Potential Plastic Hinge Locations")

# =========================================================================
# 2026-Q5a_ii Step 2: Beam Mechanism Virtual Displacement Diagram
# =========================================================================
def diag_2026_q5a_ii_beam_mech():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Columns remain vertical -->
    <line x1="170" y1="160" x2="170" y2="70" stroke="currentColor" stroke-width="2" stroke-dasharray="3,3"/>
    <line x1="370" y1="160" x2="370" y2="70" stroke="currentColor" stroke-width="2" stroke-dasharray="3,3"/>
    
    <!-- Deformed Beam AB with midspan sag Δ = (L/2)θ -->
    <line x1="170" y1="70" x2="270" y2="120" stroke="#ef4444" stroke-width="3"/>
    <line x1="270" y1="120" x2="370" y2="70" stroke="#ef4444" stroke-width="3"/>
    
    <!-- Plastic Hinges at A, E, B -->
    <circle cx="170" cy="70" r="5" fill="#ef4444"/>
    <circle cx="270" cy="120" r="5" fill="#ef4444"/>
    <circle cx="370" cy="70" r="5" fill="#ef4444"/>
    
    <!-- Virtual Work labels -->
    <text x="185" y="85" fill="#ef4444" font-size="11" font-weight="700">θ</text>
    <text x="270" y="140" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">2θ (Hinge E)</text>
    <text x="355" y="85" fill="#ef4444" font-size="11" font-weight="700">θ</text>
    
    <!-- Deflection Callout -->
    <line x1="270" y1="70" x2="270" y2="114" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <text x="285" y="95" fill="#3b82f6" font-size="10" font-weight="700">Δ = (L/2)θ</text>
    
    <!-- Work Calculation Box -->
    <rect x="50" y="15" width="440" height="40" rx="5" fill="hsl(var(--card))" stroke="#3b82f6" stroke-width="1"/>
    <text x="270" y="38" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">W_i = M_p(θ + 2θ + θ) = 4 M_p θ  |  W_e = 3W · (L/2) θ  ⇒  W_c = 2.67 M_p / L</text>
  </svg>"""
    return wrap_box(svg, "Step 2: Beam Mechanism Kinematics (Hinges at A, Midspan E, B) Yielding W_c = 2.67 M_p / L")

# =========================================================================
# 2026-Q5a_ii Step 3: Sway Mechanism Virtual Displacement Diagram
# =========================================================================
def diag_2026_q5a_ii_sway_mech():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Base line -->
    <line x1="140" y1="160" x2="420" y2="160" stroke="currentColor" stroke-width="2"/>
    
    <!-- Swayed Columns (Tilted by angle θ): Sway Δ = Lθ -->
    <line x1="170" y1="160" x2="220" y2="70" stroke="#ef4444" stroke-width="3"/>
    <line x1="370" y1="160" x2="420" y2="70" stroke="#ef4444" stroke-width="3"/>
    <!-- Rigid beam translates horizontally -->
    <line x1="220" y1="70" x2="420" y2="70" stroke="#ef4444" stroke-width="3"/>
    
    <!-- 4 Plastic Hinges at Column Ends: C, A, B, D -->
    <circle cx="170" cy="160" r="5" fill="#ef4444"/>
    <circle cx="220" cy="70" r="5" fill="#ef4444"/>
    <circle cx="370" cy="160" r="5" fill="#ef4444"/>
    <circle cx="420" cy="70" r="5" fill="#ef4444"/>
    
    <!-- Sway Displacement Δ -->
    <line x1="170" y1="70" x2="214" y2="70" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <text x="195" y="60" fill="#3b82f6" font-size="10" font-weight="700">Δ = L θ</text>
    
    <!-- Work Calculation Box -->
    <rect x="50" y="15" width="440" height="40" rx="5" fill="hsl(var(--card))" stroke="#3b82f6" stroke-width="1"/>
    <text x="270" y="38" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">W_i = M_p(θ + θ + θ + θ) = 4 M_p θ  |  W_e = W · (L θ)  ⇒  W_c = 4.00 M_p / L</text>
  </svg>"""
    return wrap_box(svg, "Step 3: Sidesway Mechanism Kinematics (Hinges at C, A, B, D) Yielding W_c = 4.00 M_p / L")

# =========================================================================
# 2026-Q5a_ii Step 4: Combined Mechanism (Critical Collapse Mode)
# =========================================================================
def diag_2026_q5a_ii_combined_mech():
    svg = f"""<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Base line -->
    <line x1="140" y1="160" x2="420" y2="160" stroke="currentColor" stroke-width="2"/>
    
    <!-- Combined Mode: Column AC sways; Beam AB sways AND sags at E -->
    <line x1="170" y1="160" x2="220" y2="70" stroke="#10b981" stroke-width="3"/>
    <line x1="220" y1="70" x2="320" y2="120" stroke="#10b981" stroke-width="3"/>
    <line x1="320" y1="120" x2="420" y2="70" stroke="#10b981" stroke-width="3"/>
    <line x1="370" y1="160" x2="420" y2="70" stroke="#10b981" stroke-width="3"/>
    
    <!-- Critical Hinges at C, E, B, D (Joint A cancels out!) -->
    <circle cx="170" cy="160" r="5" fill="#ef4444"/>
    <text x="150" y="165" fill="#ef4444" font-size="11" font-weight="700">Hinge C</text>
    
    <circle cx="320" cy="120" r="5" fill="#ef4444"/>
    <text x="320" y="140" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">Hinge E (2θ)</text>
    
    <circle cx="420" cy="70" r="5" fill="#ef4444"/>
    <text x="430" y="60" fill="#ef4444" font-size="11" font-weight="700">Hinge B (2θ)</text>
    
    <circle cx="370" cy="160" r="5" fill="#ef4444"/>
    <text x="385" y="175" fill="#ef4444" font-size="11" font-weight="700">Hinge D</text>
    
    <!-- Joint A is open / intact -->
    <circle cx="220" cy="70" r="4" fill="#3b82f6"/>
    <text x="210" y="60" fill="#3b82f6" font-size="10" font-weight="700">A (Rigid/No Hinge)</text>
    
    <!-- Critical result banner -->
    <rect x="40" y="10" width="460" height="42" rx="5" fill="hsl(var(--card))" stroke="#10b981" stroke-width="2"/>
    <text x="270" y="27" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">W_i = M_p(θ + 2θ + 2θ + θ) = 6 M_p θ  |  W_e = W(Lθ) + 3W(L/2 θ) = 2.5 W L θ</text>
    <text x="270" y="44" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">CRITICAL COLLAPSE LOAD: W_c = 6 M_p / (2.5 L) = 2.40 M_p / L (Minimum!)</text>
  </svg>"""
    return wrap_box(svg, "Step 4: Combined Mechanism (Critical Collapse Mode) Yielding Minimum Collapse Load W_c = 2.40 M_p / L")

# =========================================================================
# 2026-Q5_OR_i Step 1: T-Section Dimensions & Elastic Centroid Calculation
# =========================================================================
def diag_2026_q5_or_i_elastic_na():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Flange (50 x 10) -->
    <rect x="180" y="30" width="180" height="35" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
    <!-- Web (15 x 40) -->
    <rect x="245" y="65" width="50" height="140" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
    
    <!-- Dimension callouts -->
    <line x1="180" y1="18" x2="360" y2="18" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="270" y="14" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">Flange Width = 50 mm</text>
    
    <line x1="375" y1="30" x2="375" y2="65" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="395" y="52" fill="#64748b" font-size="10" font-weight="600">10 mm</text>
    
    <line x1="310" y1="65" x2="310" y2="205" stroke="#64748b" stroke-width="1" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="330" y="140" fill="#64748b" font-size="10" font-weight="600">Web Depth = 40 mm</text>
    
    <!-- Elastic Neutral Axis Line (y_bar = 32.73 mm from base) -->
    <line x1="150" y1="91" x2="390" y2="91" stroke="#3b82f6" stroke-width="2" stroke-dasharray="4,3"/>
    <text x="135" y="95" fill="#3b82f6" font-size="11" font-weight="700" text-anchor="end">Elastic N.A. (32.7 mm)</text>
    
    <!-- Bottom line -->
    <line x1="150" y1="205" x2="390" y2="205" stroke="#64748b" stroke-width="1"/>
    
    <!-- Dimension from base -->
    <line x1="165" y1="205" x2="165" y2="91" stroke="#3b82f6" stroke-width="1.2" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    <text x="135" y="150" fill="#3b82f6" font-size="10" font-weight="700">y_el = 32.73 mm</text>
  </svg>"""
    return wrap_box(svg, "Step 1: T-Section Dimensions & Location of Elastic Neutral Axis (y_el = 32.73 mm from base)")

# =========================================================================
# 2026-Q5_OR_ii Step 1: Equal Area Axis Principle for Plastic Section Modulus
# =========================================================================
def diag_2026_q5_or_ii_equal_area():
    svg = f"""<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Arbitrary Cross-Section -->
    <path d="M 120 160 C 90 90 120 40 180 30 C 240 40 260 90 220 160 Z" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
    
    <!-- Equal Area Axis (PNA) -->
    <line x1="80" y1="95" x2="270" y2="95" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="5,3"/>
    <text x="280" y="99" fill="#ef4444" font-size="11" font-weight="700">Equal Area Axis (PNA)</text>
    
    <!-- Area Annotations -->
    <text x="170" y="65" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">A_comp = A / 2</text>
    <text x="170" y="135" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">A_tens = A / 2</text>
    
    <!-- Right side formula card -->
    <rect x="330" y="25" width="190" height="135" rx="6" fill="hsl(var(--card))" stroke="#10b981" stroke-width="1.5"/>
    <text x="345" y="50" fill="#10b981" font-size="12" font-weight="700">Equal Area Theorem:</text>
    <text x="345" y="75" fill="currentColor" font-size="11">Total Area = A</text>
    <text x="345" y="95" fill="currentColor" font-size="11">Compression = Tension</text>
    <text x="345" y="115" fill="#3b82f6" font-size="11">f_y · A_c = f_y · A_t</text>
    <text x="345" y="135" fill="#ef4444" font-size="11" font-weight="700">Z_p = (A/2)(y_1 + y_2)</text>
  </svg>"""
    return wrap_box(svg, "Equal Area Axis: Partitioning Cross-Sectional Area into Equal Tension and Compression Halves")

# =========================================================================
# 2026-Q5_OR_ii Step 2: Plastic Hinge Formation Length (l_p) in Beam
# =========================================================================
def diag_2026_q5_or_ii_plastic_hinge():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Beam Elevation with plastic zone -->
    <rect x="70" y="30" width="400" height="40" fill="hsl(var(--secondary))" stroke="currentColor" stroke-width="2"/>
    
    <!-- Central Yield Core spreading vertically and horizontally -->
    <polygon points="270,30 240,50 270,70 300,50" fill="#ef4444" opacity="0.85"/>
    <circle cx="270" cy="50" r="4" fill="#fff"/>
    <text x="270" y="20" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">Plastic Hinge Length (l_p)</text>
    
    <!-- Dimension l_p -->
    <line x1="230" y1="25" x2="310" y2="25" stroke="#ef4444" stroke-width="1.5" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
    
    <!-- Bending Moment Triangle Below (y = 110 to 180) -->
    <line x1="60" y1="170" x2="480" y2="170" stroke="currentColor" stroke-width="1.5"/>
    <line x1="70" y1="170" x2="270" y2="105" stroke="#3b82f6" stroke-width="2.5"/>
    <line x1="270" y1="105" x2="470" y2="170" stroke="#3b82f6" stroke-width="2.5"/>
    
    <!-- Plastic Moment M_p line -->
    <line x1="220" y1="120" x2="320" y2="120" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="3,3"/>
    <text x="270" y="95" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">Peak Moment M = M_p</text>
    <text x="330" y="125" fill="#f59e0b" font-size="10" font-weight="700">M = M_y (Yield Moment)</text>
    
    <!-- Length Formula -->
    <rect x="150" y="180" width="240" height="24" rx="4" fill="hsl(var(--card))" stroke="#64748b" stroke-width="1"/>
    <text x="270" y="196" fill="currentColor" font-size="11" font-weight="600" text-anchor="middle">l_p = L · (1 - M_y / M_p) = L · (1 - 1/S)</text>
  </svg>"""
    return wrap_box(svg, "Plastic Hinge Formation: Yield Penetration along Beam Span Defining Plastic Length l_p")

# =========================================================================
# 2026-Q3b_OR Step 3: Final Bending Moment Diagram (BMD) for Propped Beam AC
# =========================================================================
def diag_2026_q3b_or_bmd():
    svg = f"""<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Datum Line -->
    <line x1="60" y1="130" x2="480" y2="130" stroke="currentColor" stroke-width="1.5"/>
    <text x="50" y="134" fill="currentColor" font-size="12" font-weight="700">A (Fixed)</text>
    <text x="265" y="145" fill="currentColor" font-size="12" font-weight="700">B</text>
    <text x="485" y="134" fill="currentColor" font-size="12" font-weight="700">C</text>
    
    <!-- Support Moments (Hogging, Red) -->
    <polygon points="70,130 70,75 270,95 470,130 470,130 70,130" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="2"/>
    <circle cx="70" cy="75" r="4" fill="#ef4444"/>
    <text x="75" y="65" fill="#ef4444" font-size="11" font-weight="700">M_A = -64.2 kNm</text>
    
    <circle cx="270" cy="95" r="4" fill="#ef4444"/>
    <text x="270" y="85" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">M_B = -28.5 kNm</text>
    
    <!-- Sagging Moments in Spans (Green) -->
    <path d="M 70 130 L 170 185 L 270 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <text x="170" y="200" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Sagging +42.8 kNm</text>
    
    <path d="M 270 130 L 370 175 L 470 130" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <text x="370" y="190" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Sagging +21.4 kNm</text>
  </svg>"""
    return wrap_box(svg, "Step 3: Final Bending Moment Diagram (BMD) for Continuous Propped Cantilever AC")

# =========================================================================
# 2026-Q5a_ii Step 5: Portal Frame Bending Moment Diagram at Collapse
# =========================================================================
def diag_2026_q5a_ii_collapse_bmd():
    svg = f"""<svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    {get_defs()}
    <!-- Base Frame Reference -->
    <line x1="170" y1="180" x2="170" y2="70" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,3"/>
    <line x1="170" y1="70" x2="370" y2="70" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,3"/>
    <line x1="370" y1="70" x2="370" y2="180" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,3"/>
    
    <!-- Moment Distribution Polygons along Frame -->
    <!-- Column AC: Base C moment = -M_p (Left side) -->
    <polygon points="170,180 140,180 170,120 170,180" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="1.8"/>
    <text x="135" y="175" fill="#ef4444" font-size="11" font-weight="700">M_C = -M_p</text>
    
    <!-- Beam AB: Midspan sagging +M_p (Down), Right end B hogging -M_p (Up) -->
    <polygon points="170,70 270,115 370,40 370,70 170,70" fill="url(#hatch-green)" stroke="#10b981" stroke-width="1.8"/>
    <text x="270" y="130" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">M_E = +M_p (Hinge)</text>
    <text x="375" y="35" fill="#ef4444" font-size="11" font-weight="700">M_B = -M_p</text>
    
    <!-- Column BD: Top moment -M_p, Base D moment +M_p -->
    <polygon points="370,70 400,70 370,125 340,180 370,180 370,70" fill="url(#hatch-red)" stroke="#ef4444" stroke-width="1.8"/>
    <text x="340" y="195" fill="#ef4444" font-size="11" font-weight="700">M_D = +M_p</text>
    
    <!-- Verification callout -->
    <rect x="20" y="15" width="220" height="32" rx="4" fill="hsl(var(--card))" stroke="#10b981" stroke-width="1.2"/>
    <text x="130" y="35" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Yield Criterion Satisfied: |M| ≤ M_p</text>
  </svg>"""
    return wrap_box(svg, "Step 5: Portal Frame Bending Moment Diagram at Plastic Collapse Satisfying Static & Yield Conditions")

