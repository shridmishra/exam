"""
sa2_diagrams_2025_minimal.py
Generates clean, minimal, publication-quality SVGs for April 2025 Structural Analysis - II questions.
"""

import json

def get_2025_diagrams():
    diagrams = {}

    # Q1(a): Fixed End Moments (Two Beams)
    diagrams["2025-Q1a"] = """<svg viewBox="0 0 540 160" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/></marker>
  </defs>
  <!-- Beam (i) -->
  <line x1="50" y1="40" x2="50" y2="70" stroke="#0f172a" stroke-width="3"/>
  <line x1="250" y1="40" x2="250" y2="70" stroke="#0f172a" stroke-width="3"/>
  <rect x="50" y="52" width="200" height="6" fill="#334155" rx="2"/>
  <line x1="100" y1="20" x2="100" y2="50" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
  <text x="100" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">W</text>
  <text x="75" y="72" text-anchor="middle" font-size="9.5" fill="#64748b">l/4</text>
  <text x="175" y="72" text-anchor="middle" font-size="9.5" fill="#64748b">3l/4</text>
  <text x="50" y="45" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="245" y="45" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="150" y="95" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Case (i): Point Load at l/4</text>
  <text x="150" y="112" text-anchor="middle" font-size="9.5" fill="#2563eb">M_FAB = -9Wl/64 | M_FBA = +3Wl/64</text>

  <!-- Beam (ii) -->
  <line x1="300" y1="40" x2="300" y2="70" stroke="#0f172a" stroke-width="3"/>
  <line x1="500" y1="40" x2="500" y2="70" stroke="#0f172a" stroke-width="3"/>
  <rect x="300" y="52" width="200" height="6" fill="#334155" rx="2"/>
  <path d="M 300,48 Q 310,34 320,48 Q 330,34 340,48 Q 350,34 360,48 Q 370,34 380,48 Q 390,34 400,48 Q 410,34 420,48 Q 430,34 440,48 Q 450,34 460,48 Q 470,34 480,48 Q 490,34 500,48" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="400" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#2563eb">Total Load W (w = W/l)</text>
  <text x="400" y="72" text-anchor="middle" font-size="9.5" fill="#64748b">Span l</text>
  <text x="300" y="45" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="495" y="45" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="400" y="95" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Case (ii): Uniformly Distributed Load W</text>
  <text x="400" y="112" text-anchor="middle" font-size="9.5" fill="#2563eb">M_FAB = -Wl/12 | M_FBA = +Wl/12</text>
</svg>"""

    # Q1(b): Portal Frame ABCD
    diagrams["2025-Q1b"] = """<svg viewBox="0 0 540 230" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red-f" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
  </defs>
  <!-- Frame columns & beam -->
  <line x1="150" y1="180" x2="150" y2="70" stroke="#1e293b" stroke-width="4"/>
  <line x1="150" y1="70" x2="370" y2="70" stroke="#1e293b" stroke-width="4.5"/>
  <line x1="370" y1="70" x2="370" y2="155" stroke="#1e293b" stroke-width="4"/>

  <!-- Fixed base A -->
  <line x1="125" y1="180" x2="175" y2="180" stroke="#0f172a" stroke-width="3"/>
  <line x1="130" y1="180" x2="120" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="140" y1="180" x2="130" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="150" y1="180" x2="140" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="160" y1="180" x2="150" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="170" y1="180" x2="160" y2="190" stroke="#64748b" stroke-width="1.5"/>

  <!-- Fixed base D -->
  <line x1="345" y1="155" x2="395" y2="155" stroke="#0f172a" stroke-width="3"/>
  <line x1="350" y1="155" x2="340" y2="165" stroke="#64748b" stroke-width="1.5"/>
  <line x1="360" y1="155" x2="350" y2="165" stroke="#64748b" stroke-width="1.5"/>
  <line x1="370" y1="155" x2="360" y2="165" stroke="#64748b" stroke-width="1.5"/>
  <line x1="380" y1="155" x2="370" y2="165" stroke="#64748b" stroke-width="1.5"/>
  <line x1="390" y1="155" x2="380" y2="165" stroke="#64748b" stroke-width="1.5"/>

  <!-- Horizontal load 10 kN at AB mid-height (y=125) -->
  <line x1="95" y1="125" x2="147" y2="125" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red-f)"/>
  <text x="85" y="120" font-size="11" font-weight="700" fill="#ef4444">10 kN</text>

  <!-- UDL 5 kN/m on BC -->
  <path d="M 150,65 Q 162,50 175,65 Q 187,50 200,65 Q 212,50 225,65 Q 237,50 250,65 Q 262,50 275,65 Q 287,50 300,65 Q 312,50 325,65 Q 337,50 350,65 Q 362,50 370,65" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="260" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#2563eb">5 kN/m</text>

  <!-- Labels -->
  <text x="135" y="180" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="135" y="65" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="380" y="65" font-size="11" font-weight="700" fill="#0f172a">C</text>
  <text x="380" y="160" font-size="11" font-weight="700" fill="#0f172a">D</text>
  <text x="110" y="145" font-size="10" fill="#64748b">4m (I)</text>
  <text x="260" y="88" text-anchor="middle" font-size="10" fill="#64748b">Span 4m (2I)</text>
  <text x="395" y="120" font-size="10" fill="#64748b">3m (I)</text>
</svg>"""

    # Q2(a): Two-Hinged Semicircular Arch with Crown Load
    diagrams["2025-Q2a"] = """<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red-a" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
    <marker id="arr-grn-a" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/></marker>
  </defs>
  <path d="M 120,150 A 150,150 0 0,1 420,150" fill="none" stroke="#2563eb" stroke-width="4"/>
  <circle cx="120" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>
  <circle cx="420" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>
  <!-- Crown load -->
  <line x1="270" y1="0" x2="270" y2="22" stroke="#ef4444" stroke-width="3" marker-end="url(#arr-red-a)"/>
  <text x="270" y="-3" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">W (Crown)</text>

  <!-- Thrust arrows -->
  <line x1="70" y1="150" x2="115" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-a)"/>
  <text x="58" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>
  <line x1="470" y1="150" x2="425" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-a)"/>
  <text x="475" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>

  <text x="115" y="170" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="420" y="170" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="270" y="175" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">Radius R, Span L = 2R &implies; H = W/&pi; &approx; 0.3183 W</text>
</svg>"""

    # Q2(b): Two-Hinged Semicircular Arch with UDL
    diagrams["2025-Q2b"] = """<svg viewBox="0 0 540 190" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-grn-b" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/></marker>
  </defs>
  <path d="M 120,150 A 150,150 0 0,1 420,150" fill="none" stroke="#2563eb" stroke-width="4"/>
  <circle cx="120" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>
  <circle cx="420" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>
  <!-- Full UDL 6kN/m -->
  <path d="M 120,25 Q 135,10 150,25 Q 165,10 180,25 Q 195,10 210,25 Q 225,10 240,25 Q 255,10 270,25 Q 285,10 300,25 Q 315,10 330,25 Q 345,10 360,25 Q 375,10 390,25 Q 405,10 420,25" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="270" y="5" text-anchor="middle" font-size="11" font-weight="700" fill="#2563eb">UDL w = 6 kN/m</text>

  <!-- Thrust arrows -->
  <line x1="70" y1="150" x2="115" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-b)"/>
  <text x="58" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>
  <line x1="470" y1="150" x2="425" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-b)"/>
  <text x="475" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>

  <text x="115" y="170" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="420" y="170" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="270" y="175" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">Span L = 10m (R = 5m) &implies; H = 4wR/(3&pi;) = 40/&pi; &approx; 12.73 kN</text>
</svg>"""

    # Q2(c): Two-Hinged Parabolic Arch (30m span, 9m rise)
    diagrams["2025-Q2c"] = """<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red-c" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
    <marker id="arr-grn-c" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/></marker>
  </defs>
  <path d="M 90,150 Q 270,-20 450,150" fill="none" stroke="#2563eb" stroke-width="4"/>
  <circle cx="90" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>
  <circle cx="450" cy="150" r="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>

  <!-- UDL 20kN/m on left half (90 to 270) -->
  <path d="M 90,60 Q 105,48 120,60 Q 135,48 150,60 Q 165,48 180,60 Q 195,48 210,60 Q 225,48 240,60 Q 255,48 270,60" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="180" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#2563eb">UDL 20 kN/m (15m)</text>

  <!-- Point load 60kN at 6m from right support B (x = 450 - 72 = 378) -->
  <line x1="378" y1="55" x2="378" y2="110" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red-c)"/>
  <text x="378" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">60 kN</text>
  <text x="414" y="145" font-size="9" fill="#64748b">6m</text>

  <!-- Thrust arrows -->
  <line x1="50" y1="150" x2="85" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-c)"/>
  <text x="38" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>
  <line x1="490" y1="150" x2="455" y2="150" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-grn-c)"/>
  <text x="495" y="154" font-size="11" font-weight="700" fill="#10b981">H</text>

  <text x="85" y="170" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="450" y="170" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="270" y="180" text-anchor="middle" font-size="10" font-weight="600" fill="#1e293b">Span L = 30m, Rise h = 9m &implies; H = 148.20 kN | N = 158.80 kN | Q = -26.67 kN</text>
</svg>"""

    # Q3: Continuous Beam ABC
    diagrams["2025-Q3"] = """<svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red-3" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
  </defs>
  <!-- Beam line -->
  <rect x="70" y="77" width="400" height="6" fill="#334155" rx="2"/>
  <!-- Support A (Fixed) -->
  <line x1="70" y1="55" x2="70" y2="105" stroke="#0f172a" stroke-width="3.5"/>
  <line x1="70" y1="60" x2="58" y2="70" stroke="#64748b" stroke-width="1.5"/>
  <line x1="70" y1="75" x2="58" y2="85" stroke="#64748b" stroke-width="1.5"/>
  <line x1="70" y1="90" x2="58" y2="100" stroke="#64748b" stroke-width="1.5"/>

  <!-- Support B (Roller) -->
  <polygon points="270,83 260,102 280,102" fill="#64748b"/>
  <circle cx="265" cy="106" r="3" fill="#94a3b8"/>
  <circle cx="275" cy="106" r="3" fill="#94a3b8"/>

  <!-- Support C (Roller) -->
  <polygon points="470,83 460,102 480,102" fill="#64748b"/>
  <circle cx="465" cy="106" r="3" fill="#94a3b8"/>
  <circle cx="475" cy="106" r="3" fill="#94a3b8"/>

  <!-- UDL 6kN/m on AB -->
  <path d="M 70,72 Q 82,58 95,72 Q 107,58 120,72 Q 132,58 145,72 Q 157,58 170,72 Q 182,58 195,72 Q 207,58 220,72 Q 232,58 245,72 Q 257,58 270,72" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="170" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#2563eb">6 kN/m</text>

  <!-- Point load 10kN at 1m from B (x=320) -->
  <line x1="320" y1="25" x2="320" y2="72" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red-3)"/>
  <text x="320" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">10 kN</text>
  <text x="295" y="95" font-size="9" fill="#64748b">1m</text>
  <text x="395" y="95" font-size="9" fill="#64748b">3m</text>

  <!-- Labels -->
  <text x="68" y="125" font-size="11" font-weight="700" fill="#0f172a">A (Fixed)</text>
  <text x="270" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="470" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">C</text>
  <text x="170" y="135" text-anchor="middle" font-size="9.5" fill="#64748b">4m (EI)</text>
  <text x="370" y="135" text-anchor="middle" font-size="9.5" fill="#64748b">4m (EI)</text>
  <text x="270" y="160" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">M_AB = -8.41 kN&middot;m | M_BA = +7.18 kN&middot;m | M_BC = -7.18 kN&middot;m | M_CB = 0.00</text>
</svg>"""

    # Q4(a): ILD for Horizontal Thrust of Semicircular Arch
    diagrams["2025-Q4a"] = """<svg viewBox="0 0 540 160" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <line x1="70" y1="120" x2="470" y2="120" stroke="#0f172a" stroke-width="2"/>
  <path d="M 70,120 C 150,120 190,40 270,40 C 350,40 390,120 470,120" fill="rgba(37, 99, 235, 0.08)" stroke="#2563eb" stroke-width="3"/>
  <!-- Peak at crown -->
  <line x1="270" y1="120" x2="270" y2="40" stroke="#ef4444" stroke-width="1.5"/>
  <circle cx="270" cy="40" r="4" fill="#ef4444"/>
  <text x="270" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">&eta;_max = 0.3183 (1/&pi;)</text>
  <text x="270" y="135" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">5m (Crown)</text>

  <!-- Ordinates -->
  <circle cx="70" cy="120" r="3.5" fill="#2563eb"/>
  <text x="70" y="135" text-anchor="middle" font-size="9" fill="#64748b">0m (0.0)</text>
  <circle cx="150" cy="74" r="3.5" fill="#2563eb"/>
  <text x="150" y="66" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">0.2037</text>
  <text x="150" y="135" text-anchor="middle" font-size="9" fill="#64748b">2m</text>
  <circle cx="230" cy="48" r="3.5" fill="#2563eb"/>
  <text x="230" y="42" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">0.3056</text>
  <text x="230" y="135" text-anchor="middle" font-size="9" fill="#64748b">4m</text>
  <circle cx="310" cy="48" r="3.5" fill="#2563eb"/>
  <text x="310" y="42" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">0.3056</text>
  <text x="310" y="135" text-anchor="middle" font-size="9" fill="#64748b">6m</text>
  <circle cx="390" cy="74" r="3.5" fill="#2563eb"/>
  <text x="390" y="66" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">0.2037</text>
  <text x="390" y="135" text-anchor="middle" font-size="9" fill="#64748b">8m</text>
  <circle cx="470" cy="120" r="3.5" fill="#2563eb"/>
  <text x="470" y="135" text-anchor="middle" font-size="9" fill="#64748b">10m (0.0)</text>
</svg>"""

    # Q5(i): Plastic Collapse Portal Frame
    diagrams["2025-Q5_i"] = """<svg viewBox="0 0 540 210" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-red-5" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/></marker>
  </defs>
  <!-- Frame columns AC and BD, beam AB -->
  <line x1="180" y1="160" x2="180" y2="60" stroke="#1e293b" stroke-width="4.5"/>
  <line x1="180" y1="60" x2="360" y2="60" stroke="#1e293b" stroke-width="4.5"/>
  <line x1="360" y1="60" x2="360" y2="160" stroke="#1e293b" stroke-width="4.5"/>

  <!-- Fixed bases C and D -->
  <line x1="155" y1="160" x2="205" y2="160" stroke="#0f172a" stroke-width="3"/>
  <line x1="160" y1="160" x2="150" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="170" y1="160" x2="160" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="180" y1="160" x2="170" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="190" y1="160" x2="180" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="200" y1="160" x2="190" y2="170" stroke="#64748b" stroke-width="1.5"/>

  <line x1="335" y1="160" x2="385" y2="160" stroke="#0f172a" stroke-width="3"/>
  <line x1="340" y1="160" x2="330" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="350" y1="160" x2="340" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="360" y1="160" x2="350" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="370" y1="160" x2="360" y2="170" stroke="#64748b" stroke-width="1.5"/>
  <line x1="380" y1="160" x2="370" y2="170" stroke="#64748b" stroke-width="1.5"/>

  <!-- Horizontal load W/2 at mid-height (y=110) -->
  <line x1="125" y1="110" x2="177" y2="110" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red-5)"/>
  <text x="115" y="105" font-size="11" font-weight="700" fill="#ef4444">W/2</text>

  <!-- Vertical load W at midspan (x=270) -->
  <line x1="270" y1="20" x2="270" y2="57" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red-5)"/>
  <text x="270" y="12" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">W</text>

  <!-- Labels -->
  <text x="165" y="55" font-size="11" font-weight="700" fill="#0f172a">A</text>
  <text x="370" y="55" font-size="11" font-weight="700" fill="#0f172a">B</text>
  <text x="165" y="165" font-size="11" font-weight="700" fill="#0f172a">C</text>
  <text x="370" y="165" font-size="11" font-weight="700" fill="#0f172a">D</text>
  <text x="270" y="195" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">All members have plastic moment Mp &implies; Collapse Load Wc = 8Mp/L</text>
</svg>"""

    # Q5(ii): Hollow Box Section
    diagrams["2025-Q5_ii"] = """<svg viewBox="0 0 540 200" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
  <!-- Outer Box: 150mm x 300mm -> 120px x 160px -->
  <rect x="210" y="15" width="120" height="150" fill="#93c5fd" stroke="#0f172a" stroke-width="2.5" rx="1"/>
  <!-- Inner Void: t=10mm -> 8px -> width=104, height=134 -->
  <rect x="218" y="23" width="104" height="134" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <!-- Neutral Axis -->
  <line x1="170" y1="90" x2="370" y2="90" stroke="#ef4444" stroke-dasharray="4,3" stroke-width="1.5"/>
  <text x="160" y="94" font-size="10" font-weight="700" fill="#ef4444">N.A.</text>

  <!-- Dimensions -->
  <line x1="210" y1="175" x2="330" y2="175" stroke="#0f172a" stroke-width="1.5"/>
  <text x="270" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">150 mm</text>
  <line x1="345" y1="15" x2="345" y2="165" stroke="#0f172a" stroke-width="1.5"/>
  <text x="355" y="95" font-size="11" font-weight="700" fill="#0f172a">300 mm</text>
  <text x="228" y="55" font-size="9" fill="#1e293b">t=10mm</text>
</svg>"""

    return diagrams

if __name__ == "__main__":
    d = get_2025_diagrams()
    with open('/tmp/sa2_2025_minimal_diagrams.json', 'w') as f:
        json.dump(d, f)
    print(f"Generated {len(d)} minimal vector diagrams for 2025!")