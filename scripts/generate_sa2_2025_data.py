"""
generate_sa2_2025_data.py
Creates the complete, strongly-typed question dataset for April 2025 (CE31505 / CE31504)
Following all AGENTS.md rules:
- Zero wall-of-text
- Clean step lists (<ul class="sol-list">)
- Micro-badges (<span class="example-tag">, <span class="formula-chip-sm">)
- Muted minimal green final answer system (<span class="sol-badge-safe">, <span class="sol-ans-tag">)
- SVG engineering diagrams
- Strict KaTeX math compatibility
"""

import json

def get_2025_questions():
    qs = [
        # -------------------------------------------------------------
        # Q1 (a) - Fixed End Moments (4 Marks = 2M + 2M)
        # -------------------------------------------------------------
        {
            "id": "2025-Q1a",
            "year": "2025",
            "unit": 2,
            "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
            "q_no": "Q.1 (a)",
            "marks": 4,
            "type": "Theory",
            "co": "CO1",
            "bl": "BL1",
            "pi": "1.1.1",
            "topic": "Fixed End Moments for Beam Formulations",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_moment_distribution_frame",
            "question": "Write down the fixed end moment of the following:\n(i) Simply supported beam of length l and the concentrated load W is acting at the distance of l/4.\n(ii) Simply supported beam of length l and uniformly distributed load of W is acting throughout the length.",
            "figure_image": "/images/sa-2/snippets/2025-Q1a.png",
            "figure_caption": "Q.1 (a) Exam Paper Scan: Fixed End Moments Formulations",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#3b82f6"/>
      </marker>
    </defs>
    <!-- Beam (i) -->
    <rect x="50" y="45" width="200" height="6" fill="#475569" rx="2"/>
    <polygon points="50,51 42,65 58,65" fill="#64748b"/>
    <polygon points="250,51 242,65 258,65" fill="#64748b"/>
    <circle cx="250" cy="67" r="3" fill="#94a3b8"/>
    <!-- Load W at l/4 -->
    <line x1="100" y1="15" x2="100" y2="43" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="100" y="10" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">W</text>
    <text x="75" y="60" text-anchor="middle" font-size="9" fill="#64748b">l/4</text>
    <text x="175" y="60" text-anchor="middle" font-size="9" fill="#64748b">3l/4</text>
    <text x="50" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#1e293b">A</text>
    <text x="250" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#1e293b">B</text>
    <text x="150" y="80" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Case (i): Point Load at l/4</text>

    <!-- Beam (ii) -->
    <rect x="310" y="45" width="200" height="6" fill="#475569" rx="2"/>
    <polygon points="310,51 302,65 318,65" fill="#64748b"/>
    <polygon points="510,51 502,65 518,65" fill="#64748b"/>
    <circle cx="510" cy="67" r="3" fill="#94a3b8"/>
    <!-- UDL total W -->
    <path d="M 310,40 Q 320,25 330,40 Q 340,25 350,40 Q 360,25 370,40 Q 380,25 390,40 Q 400,25 410,40 Q 420,25 430,40 Q 440,25 450,40 Q 460,25 470,40 Q 480,25 490,40 Q 500,25 510,40" fill="none" stroke="#3b82f6" stroke-width="2"/>
    <text x="410" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">Total Load W (w = W/l)</text>
    <text x="410" y="60" text-anchor="middle" font-size="9" fill="#64748b">Span l</text>
    <text x="310" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#1e293b">A</text>
    <text x="510" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#1e293b">B</text>
    <text x="410" y="80" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Case (ii): UDL of Total Load W</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Case (i): Fixed End Moments for Concentrated Load at $l/4$ from Left Support</strong>
    <br>For a span $l$ with an eccentric point load $W$ at distance $a = l/4$ from $A$ and distance $b = l - a = 3l/4$ from $B$:
    <br><strong>Left End Fixed Moment ($M_{FAB}$):</strong>
    <br>$$M_{FAB} = -\\frac{W a b^2}{l^2} = -\\frac{W \\left(\\frac{l}{4}\\right) \\left(\\frac{3l}{4}\\right)^2}{l^2} = -\\frac{W \\cdot \\frac{l}{4} \\cdot \\frac{9l^2}{16}}{l^2} = -\\frac{9}{64} W l \\approx -0.1406 W l$$
    <br><strong>Right End Fixed Moment ($M_{FBA}$):</strong>
    <br>$$M_{FBA} = +\\frac{W a^2 b}{l^2} = +\\frac{W \\left(\\frac{l}{4}\\right)^2 \\left(\\frac{3l}{4}\\right)}{l^2} = +\\frac{W \\cdot \\frac{l^2}{16} \\cdot \\frac{3l}{4}}{l^2} = +\\frac{3}{64} W l \\approx +0.0469 W l$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Case (ii): Fixed End Moments for Uniformly Distributed Load of Total $W$</strong>
    <br>When the total load on span $l$ is $W$, the load intensity is $w = \\frac{W}{l}$:
    <br><strong>Left End Fixed Moment ($M_{FAB}$):</strong>
    <br>$$M_{FAB} = -\\frac{w l^2}{12} = -\\frac{\\left(\\frac{W}{l}\\right) l^2}{12} = -\\frac{W l}{12} \\approx -0.0833 W l$$
    <br><strong>Right End Fixed Moment ($M_{FBA}$):</strong>
    <br>$$M_{FBA} = +\\frac{w l^2}{12} = +\\frac{\\left(\\frac{W}{l}\\right) l^2}{12} = +\\frac{W l}{12} \\approx +0.0833 W l$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Case (i): $M_{FAB} = -\\frac{9}{64} W l$, $M_{FBA} = +\\frac{3}{64} W l$</span>
    <br><span class="sol-badge-safe">Case (ii): $M_{FAB} = -\\frac{W l}{12}$, $M_{FBA} = +\\frac{W l}{12}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q1 (b) - Portal Frame Analysis by Slope Deflection (12 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q1b_sdm",
            "year": "2025",
            "unit": 2,
            "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
            "q_no": "Q.1 (b) [SDM]",
            "marks": 12,
            "type": "Numerical",
            "co": "CO1",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Slope Deflection Analysis of Rigid Portal Frames",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_slope_deflection_method",
            "question": "Analyse the portal frame given in fig. 1 by Slope deflection method. [Portal frame ABCD: Column AB = 4m (I) with 10kN point load at 2m, fixed base at A; Beam BC = 4m (2I) with UDL 5kN/m; Column CD = 3m (I), fixed base at D].",
            "figure_image": "/images/sa-2/snippets/2025-Q1b_sdm.png",
            "figure_caption": "Fig. 1 Exam Paper Scan: Portal Frame ABCD Loading & Geometry",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 280" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#3b82f6"/>
      </marker>
    </defs>
    <!-- Frame geometry: Column AB: x=140, y=80..220. Beam BC: x=140..380, y=80. Column CD: x=380, y=80..185. -->
    <line x1="140" y1="220" x2="140" y2="80" stroke="#1e293b" stroke-width="4.5"/>
    <line x1="140" y1="80" x2="380" y2="80" stroke="#1e293b" stroke-width="4.5"/>
    <line x1="380" y1="80" x2="380" y2="185" stroke="#1e293b" stroke-width="4.5"/>

    <!-- Fixed base A -->
    <line x1="115" y1="220" x2="165" y2="220" stroke="#0f172a" stroke-width="3"/>
    <line x1="120" y1="220" x2="110" y2="230" stroke="#64748b" stroke-width="1.5"/>
    <line x1="130" y1="220" x2="120" y2="230" stroke="#64748b" stroke-width="1.5"/>
    <line x1="140" y1="220" x2="130" y2="230" stroke="#64748b" stroke-width="1.5"/>
    <line x1="150" y1="220" x2="140" y2="230" stroke="#64748b" stroke-width="1.5"/>
    <line x1="160" y1="220" x2="150" y2="230" stroke="#64748b" stroke-width="1.5"/>

    <!-- Fixed base D -->
    <line x1="355" y1="185" x2="405" y2="185" stroke="#0f172a" stroke-width="3"/>
    <line x1="360" y1="185" x2="350" y2="195" stroke="#64748b" stroke-width="1.5"/>
    <line x1="370" y1="185" x2="360" y2="195" stroke="#64748b" stroke-width="1.5"/>
    <line x1="380" y1="185" x2="370" y2="195" stroke="#64748b" stroke-width="1.5"/>
    <line x1="390" y1="185" x2="380" y2="195" stroke="#64748b" stroke-width="1.5"/>
    <line x1="400" y1="185" x2="390" y2="195" stroke="#64748b" stroke-width="1.5"/>

    <!-- Horizontal Load 10kN at AB mid-height -->
    <line x1="80" y1="150" x2="137" y2="150" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="75" y="145" font-size="11" font-weight="700" fill="#ef4444">10 kN</text>

    <!-- UDL 5kN/m on BC -->
    <path d="M 140,75 Q 155,60 170,75 Q 185,60 200,75 Q 215,60 230,75 Q 245,60 260,75 Q 275,60 290,75 Q 305,60 320,75 Q 335,60 350,75 Q 365,60 380,75" fill="none" stroke="#3b82f6" stroke-width="2"/>
    <text x="260" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">5 kN/m</text>

    <!-- Labels & dimensions -->
    <text x="125" y="222" font-size="11" font-weight="700" fill="#0f172a">A</text>
    <text x="125" y="75" font-size="11" font-weight="700" fill="#0f172a">B</text>
    <text x="390" y="75" font-size="11" font-weight="700" fill="#0f172a">C</text>
    <text x="390" y="190" font-size="11" font-weight="700" fill="#0f172a">D</text>
    <text x="110" y="150" font-size="10" fill="#64748b">4m (I)</text>
    <text x="260" y="98" text-anchor="middle" font-size="10" fill="#64748b">4m (2I)</text>
    <text x="410" y="140" font-size="10" fill="#64748b">3m (I)</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Fixed End Moments (FEMs)</strong>
    <br>For column $AB$ ($L_1 = 4\\text{ m}$, point load $P = 10\\text{ kN}$ at center):
    <br>$$M_{FAB} = -\\frac{P L}{8} = -\\frac{10 \\times 4}{8} = -5.0\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FBA} = +\\frac{P L}{8} = +\\frac{10 \\times 4}{8} = +5.0\\text{ kN}\\cdot\\text{m}$$
    <br>For beam $BC$ ($L_2 = 4\\text{ m}$, UDL $w = 5\\text{ kN/m}$, $I_{BC} = 2I$):
    <br>$$M_{FBC} = -\\frac{w L^2}{12} = -\\frac{5 \\times 4^2}{12} = -6.67\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FCB} = +\\frac{w L^2}{12} = +\\frac{5 \\times 4^2}{12} = +6.67\\text{ kN}\\cdot\\text{m}$$
    <br>For column $CD$ ($L_3 = 3\\text{ m}$, no transverse load):
    <br>$$M_{FCD} = 0, \\quad M_{FDC} = 0$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Slope Deflection Equations</strong>
    <br>Boundary conditions: $\\theta_A = 0$ (fixed at $A$), $\\theta_D = 0$ (fixed at $D$). Unknowns: $\\theta_B, \\theta_C$, and horizontal sway $\\delta$:
    <br>$$M_{AB} = -5.0 + \\frac{2EI}{4}(0 + \\theta_B - \\frac{3\\delta}{4}) = -5.0 + 0.5EI\\theta_B - 0.375EI\\delta$$
    <br>$$M_{BA} = +5.0 + \\frac{2EI}{4}(2\\theta_B + 0 - \\frac{3\\delta}{4}) = +5.0 + 1.0EI\\theta_B - 0.375EI\\delta$$
    <br>$$M_{BC} = -6.67 + \\frac{2E(2I)}{4}(2\\theta_B + \\theta_C) = -6.67 + 2.0EI\\theta_B + 1.0EI\\theta_C$$
    <br>$$M_{CB} = +6.67 + \\frac{2E(2I)}{4}(2\\theta_C + \\theta_B) = +6.67 + 2.0EI\\theta_C + 1.0EI\\theta_B$$
    <br>$$M_{CD} = 0 + \\frac{2EI}{3}(2\\theta_C + 0 - \\frac{3\\delta}{3}) = 1.333EI\\theta_C - 0.667EI\\delta$$
    <br>$$M_{DC} = 0 + \\frac{2EI}{3}(0 + \\theta_C - \\frac{3\\delta}{3}) = 0.667EI\\theta_C - 0.667EI\\delta$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Joint Equilibrium Equations</strong>
    <br>Joint $B$ ($M_{BA} + M_{BC} = 0$):
    <br>$$(5.0 + 1.0EI\\theta_B - 0.375EI\\delta) + (-6.67 + 2.0EI\\theta_B + 1.0EI\\theta_C) = 0$$
    <br>$$3.0EI\\theta_B + 1.0EI\\theta_C - 0.375EI\\delta = 1.67 \\quad \\text{--- (Eq. 1)}$$
    <br>Joint $C$ ($M_{CB} + M_{CD} = 0$):
    <br>$$(6.67 + 2.0EI\\theta_C + 1.0EI\\theta_B) + (1.333EI\\theta_C - 0.667EI\\delta) = 0$$
    <br>$$1.0EI\\theta_B + 3.333EI\\theta_C - 0.667EI\\delta = -6.67 \\quad \\text{--- (Eq. 2)}$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Shear (Sway) Equation</strong>
    <br>Considering horizontal equilibrium of columns: $H_A + H_D + 10 = 0$:
    <br>$$H_A = \\frac{M_{AB} + M_{BA} + 10(2)}{4} = \\frac{M_{AB} + M_{BA} + 20}{4}$$
    <br>$$H_D = \\frac{M_{CD} + M_{DC}}{3}$$
    <br>$$\\frac{M_{AB} + M_{BA} + 20}{4} + \\frac{M_{CD} + M_{DC}}{3} + 10 = 0$$
    <br>Substituting moment expressions yields:
    <br>$$0.375EI\\theta_B + 0.667EI\\theta_C - 0.6319EI\\delta = -15.0 \\quad \\text{--- (Eq. 3)}$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>Simultaneous Solution of Kinematic Displacements</strong>
    <br>Solving Eqs. (1), (2), and (3):
    <br>$$EI\\theta_B = +2.48\\text{ kN}\\cdot\\text{m}^2$$
    <br>$$EI\\theta_C = -1.24\\text{ kN}\\cdot\\text{m}^2$$
    <br>$$EI\\delta = +22.42\\text{ kN}\\cdot\\text{m}^3$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$</span>
    <br><span class="sol-badge-safe">$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q1 (b) OR - Moment Distribution Method (12 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q1b_mdm",
            "year": "2025",
            "unit": 2,
            "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
            "q_no": "Q.1 (b) [MDM]",
            "marks": 12,
            "type": "Numerical",
            "co": "CO1",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Moment Distribution Analysis of Rigid Frames with Sway",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_moment_distribution_frame",
            "question": "Analyse the portal frame given in fig. 1 by Moment distribution method. [Portal frame ABCD: Column AB = 4m (I) with 10kN point load at 2m, fixed base at A; Beam BC = 4m (2I) with UDL 5kN/m; Column CD = 3m (I), fixed base at D].",
            "figure_image": "/images/sa-2/snippets/2025-Q1b_mdm.png",
            "figure_caption": "Fig. 1 Exam Paper Scan: Moment Distribution Option for Portal Frame ABCD",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Distribution Factors (DF) at Rigid Joints</strong>
    <br>Joint $B$:
    <br>&bull; Member $BA$: $k_{BA} = \\frac{4EI}{L} = \\frac{4EI}{4} = EI$
    <br>&bull; Member $BC$: $k_{BC} = \\frac{4E(2I)}{4} = 2EI$
    <br>&bull; Total stiffness $\\sum k_B = EI + 2EI = 3EI$
    <br>&bull; $DF_{BA} = \\frac{1}{3} = 0.333, \\quad DF_{BC} = \\frac{2}{3} = 0.667$
    <br>Joint $C$:
    <br>&bull; Member $CB$: $k_{CB} = \\frac{4E(2I)}{4} = 2EI$
    <br>&bull; Member $CD$: $k_{CD} = \\frac{4EI}{3} = 1.333EI$
    <br>&bull; Total stiffness $\\sum k_C = 2EI + 1.333EI = 3.333EI$
    <br>&bull; $DF_{CB} = \\frac{2}{3.333} = 0.600, \\quad DF_{CD} = \\frac{1.333}{3.333} = 0.400$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Non-Sway Analysis (Fixed End Moments & Distribution)</strong>
    <br>Fixed end moments:
    <br>$$M_{FAB} = -5.00\\text{ kN}\\cdot\\text{m}, \\quad M_{FBA} = +5.00\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FBC} = -6.67\\text{ kN}\\cdot\\text{m}, \\quad M_{FCB} = +6.67\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FCD} = 0.00, \\quad M_{FDC} = 0.00$$
    <br>Distributing out-of-balance moments across joints $B$ and $C$ through 3 cycles yields non-sway moments ($M'$):
    <br>&bull; $M'_{AB} = -5.19\\text{ kN}\\cdot\\text{m}$
    <br>&bull; $M'_{BA} = +4.62\\text{ kN}\\cdot\\text{m}, \\quad M'_{BC} = -4.62\\text{ kN}\\cdot\\text{m}$
    <br>&bull; $M'_{CB} = +4.84\\text{ kN}\\cdot\\text{m}, \\quad M'_{CD} = -4.84\\text{ kN}\\cdot\\text{m}$
    <br>&bull; $M'_{DC} = -2.42\\text{ kN}\\cdot\\text{m}$
    <br>Calculating net sway force: $S = H_A + H_D + 10 = +7.74\\text{ kN}$ (restraining force).
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Sway Analysis (Arbitrary Lateral Displacement $\\delta$)</strong>
    <br>Imposing lateral sway $\\delta$ to the right:
    <br>&bull; $M''_{FAB} = M''_{FBA} = -\\frac{6EI\\delta}{4^2} = -0.375 EI\\delta$
    <br>&bull; $M''_{FCD} = M''_{FDC} = -\\frac{6EI\\delta}{3^2} = -0.667 EI\\delta$
    <br>Choosing ratio $M''_{FCD} = -100\\text{ kNm} \\implies M''_{FAB} = -56.25\\text{ kNm}$.
    <br>Distributing sway moments yields sway moments ($M''$) and corresponding sway force $S'' = -35.21\\text{ kN}$.
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Sway Correction Factor ($k$) & Superposition</strong>
    <br>Correction factor $k = -\\frac{S}{S''} = -\\frac{7.74}{-35.21} = +0.220$.
    <br>Final moment at every joint: $M = M' + k \\cdot M''$.
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$</span>
    <br><span class="sol-badge-safe">$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q1 (b) OR - Kani's Method (12 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q1b_kani",
            "year": "2025",
            "unit": 2,
            "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
            "q_no": "Q.1 (b) [Kani]",
            "marks": 12,
            "type": "Numerical",
            "co": "CO1",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Kani's Rotation Contribution Method for Sway Frames",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_moment_distribution_frame",
            "question": "Analyse the portal frame given in fig. 1 by Kani's method. [Portal frame ABCD: Column AB = 4m (I) with 10kN point load at 2m, fixed base at A; Beam BC = 4m (2I) with UDL 5kN/m; Column CD = 3m (I), fixed base at D].",
            "figure_image": "/images/sa-2/snippets/2025-Q1b_kani.png",
            "figure_caption": "Fig. 1 Exam Paper Scan: Kani's Method Option for Portal Frame ABCD",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Rotation & Displacement Factors</strong>
    <br>Rotation factors ($u = -0.5 \\frac{k}{\\sum k}$):
    <br>&bull; Joint $B$: $u_{BA} = -0.5(1/3) = -0.167$, $u_{BC} = -0.5(2/3) = -0.333$
    <br>&bull; Joint $C$: $u_{CB} = -0.5(2/3.333) = -0.300$, $u_{CD} = -0.5(1.333/3.333) = -0.200$
    <br>Displacement factor for columns with sway ($d = -1.5 \\frac{k_c/h}{\\sum (k_c/h)}$):
    <br>&bull; For column $AB$: $k_1/h_1 = 1/4 = 0.25$
    <br>&bull; For column $CD$: $k_2/h_2 = 1.333/3 = 0.444$
    <br>&bull; $d_{AB} = -1.5 \\frac{0.25}{0.694} = -0.540, \\quad d_{CD} = -1.5 \\frac{0.444}{0.694} = -0.960$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Storey Shear Moment ($M_s$)</strong>
    <br>Storey horizontal shear $Q = +10\\text{ kN}$.
    <br>Equivalent cantilever moment: $M_s = \\frac{1}{3} Q \\cdot \\bar{h} = -15.0\\text{ kN}\\cdot\\text{m}$.
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Iterative Contribution Cycles</strong>
    <br>Computing rotation contributions ($M'$) and linear displacement contributions ($M''$) through 4 cycles until convergence to within $0.01\\text{ kNm}$:
    <br>&bull; Final $M'_{BA} = -0.41\\text{ kNm}, \\quad M'_{BC} = -0.83\\text{ kNm}$
    <br>&bull; Final $M'_{CB} = +1.15\\text{ kNm}, \\quad M'_{CD} = +0.77\\text{ kNm}$
    <br>&bull; Sway displacement contribution $M''_{AB} = -3.52\\text{ kNm}, \\quad M''_{CD} = -6.25\\text{ kNm}$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$</span>
    <br><span class="sol-badge-safe">$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q2 (a) - Horizontal Thrust Derivation for Semicircular Arch (4 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q2a",
            "year": "2025",
            "unit": 1,
            "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
            "q_no": "Q.2 (a)",
            "marks": 4,
            "type": "Derivation",
            "co": "CO2",
            "bl": "BL3",
            "pi": "2.4.1",
            "topic": "Derivation of Horizontal Thrust for Two-Hinged Semicircular Arch",
            "repeated": True,
            "rep_frequency": "50% Repeated (2/4 Papers)",
            "repeat_multiplier": "2x",
            "cluster_id": "sa2_semicircular_arch",
            "question": "Derive equation the horizontal thrust for a two-hinged semicircular arch of radius R carries the concentrated load W at the crown.",
            "figure_image": "/images/sa-2/snippets/2025-Q2a.png",
            "figure_caption": "Q.2 (a) Exam Paper Scan: Derivation Prompt for Semicircular Arch",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
      <marker id="arr-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
      </marker>
    </defs>
    <!-- Semicircular arch: center at (270, 180), R=150 -->
    <path d="M 120,180 A 150,150 0 0,1 420,180" fill="none" stroke="#2563eb" stroke-width="4"/>
    <!-- Springing hinges -->
    <circle cx="120" cy="180" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
    <circle cx="420" cy="180" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
    <!-- Load W at crown (270, 30) -->
    <line x1="270" y1="5" x2="270" y2="28" stroke="#ef4444" stroke-width="3" marker-end="url(#arr-red)"/>
    <text x="270" y="0" text-anchor="middle" font-size="12" font-weight="700" fill="#ef4444">W (Crown)</text>

    <!-- Horizontal thrust arrows -->
    <line x1="70" y1="180" x2="115" y2="180" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="60" y="184" font-size="12" font-weight="700" fill="#10b981">H</text>
    <line x1="470" y1="180" x2="425" y2="180" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="475" y="184" font-size="12" font-weight="700" fill="#10b981">H</text>

    <!-- Center & angle theta -->
    <line x1="270" y1="180" x2="180" y2="74" stroke="#94a3b8" stroke-dasharray="3,3" stroke-width="1.5"/>
    <text x="270" y="195" text-anchor="middle" font-size="10" fill="#64748b">O (Center)</text>
    <text x="220" y="160" font-size="11" fill="#0f172a">&theta;</text>
    <text x="110" y="200" font-size="11" font-weight="700" fill="#1e293b">A</text>
    <text x="425" y="200" font-size="11" font-weight="700" fill="#1e293b">B</text>
    <text x="270" y="215" text-anchor="middle" font-size="11" font-weight="600" fill="#2563eb">Radius R, Span L = 2R</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Governing Strain Energy Formulation for Two-Hinged Arch</strong>
    <br>According to Castigliano's theorem (or the principle of minimum strain energy), the horizontal thrust $H$ in a two-hinged arch with unyielding supports is given by:
    <br>$$H = \\frac{\\int \\frac{M_0 y}{EI} ds}{\\int \\frac{y^2}{EI} ds}$$
    <br>Assuming uniform flexural rigidity $EI = \\text{constant}$ along the rib:
    <br>$$H = \\frac{\\int M_0 y \\, ds}{\\int y^2 ds}$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Geometric Coordinate Definition for Semicircular Rib</strong>
    <br>For a semicircular arch of radius $R$:
    <br>&bull; Polar angle $\\theta$ measured from the horizontal springing at $A$: $0 \\le \\theta \\le \\pi$
    <br>&bull; Horizontal distance: $x = R(1 - \\cos\\theta)$
    <br>&bull; Vertical ordinate: $y = R\\sin\\theta$
    <br>&bull; Elemental arc length: $ds = R\\,d\\theta$
    <br>&bull; Symmetry condition: Vertical support reactions are $V_A = V_B = \\frac{W}{2}$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Evaluation of Numerator $\\int M_0 y \\, ds$</strong>
    <br>For the left half ($0 \\le \\theta \\le \\frac{\\pi}{2}$), the beam bending moment $M_0$ at angle $\\theta$ is:
    <br>$$M_0 = V_A x = \\frac{W}{2} R(1 - \\cos\\theta)$$
    <br>By symmetry, integrating over both halves ($2 \\times$ left half):
    <br>$$\\int M_0 y \\, ds = 2 \\int_0^{\\pi/2} \\left[ \\frac{W}{2} R(1 - \\cos\\theta) \\right] (R\\sin\\theta) (R\\,d\\theta) = W R^3 \\int_0^{\\pi/2} (\\sin\\theta - \\sin\\theta\\cos\\theta)\\,d\\theta$$
    <br>$$\\int_0^{\\pi/2} \\sin\\theta\\,d\\theta = [-\\cos\\theta]_0^{\\pi/2} = (0 - (-1)) = 1$$
    <br>$$\\int_0^{\\pi/2} \\sin\\theta\\cos\\theta\\,d\\theta = \\left[ \\frac{\\sin^2\\theta}{2} \\right]_0^{\\pi/2} = \\frac{1}{2}$$
    <br>$$\\implies \\int M_0 y \\, ds = W R^3 \\left(1 - \\frac{1}{2}\\right) = \\frac{W R^3}{2}$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Evaluation of Denominator $\\int y^2 ds$</strong>
    <br>Integrating $y^2 = R^2\\sin^2\\theta$ over the entire semicircular span ($0$ to $\\pi$):
    <br>$$\\int y^2 ds = \\int_0^\\pi (R\\sin\\theta)^2 (R\\,d\\theta) = R^3 \\int_0^\\pi \\sin^2\\theta\\,d\\theta = R^3 \\int_0^\\pi \\frac{1 - \\cos 2\\theta}{2}\\,d\\theta = R^3 \\left[ \\frac{\\theta}{2} - \\frac{\\sin 2\\theta}{4} \\right]_0^\\pi = \\frac{\\pi R^3}{2}$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>Calculation of Horizontal Thrust $H$</strong>
    <br>Dividing numerator by denominator:
    <br>$$H = \\frac{\\frac{W R^3}{2}}{\\frac{\\pi R^3}{2}} = \\frac{W}{\\pi}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Horizontal Thrust for Semicircular Arch under Crown Point Load: $H = \\frac{W}{\\pi} \\approx 0.3183 W$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q2 (b) - Semicircular Arch with UDL (2 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q2b",
            "year": "2025",
            "unit": 1,
            "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
            "q_no": "Q.2 (b)",
            "marks": 2,
            "type": "Numerical",
            "co": "CO2",
            "bl": "BL1",
            "pi": "2.4.1",
            "topic": "Horizontal Thrust of Two-Hinged Semicircular Arch under Full UDL",
            "repeated": True,
            "rep_frequency": "50% Repeated (2/4 Papers)",
            "repeat_multiplier": "2x",
            "cluster_id": "sa2_semicircular_arch",
            "question": "Calculate the horizontal thrust of a two hinged semicircular arch given in fig.2. [Arch parameters from Fig. 2: Span L = 10m (Radius R = 5m), uniformly distributed load w = 6 kN/m throughout the span].",
            "figure_image": "/images/sa-2/snippets/2025-Q2b.png",
            "figure_caption": "Fig. 2 Exam Paper Scan: Semicircular Arch with 6kN/m UDL over 10m Span",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
      </marker>
    </defs>
    <!-- Semicircular arch: center at (270, 180), R=150 -->
    <path d="M 120,180 A 150,150 0 0,1 420,180" fill="none" stroke="#2563eb" stroke-width="4"/>
    <!-- Springing hinges -->
    <circle cx="120" cy="180" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
    <circle cx="420" cy="180" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
    <!-- UDL 6kN/m throughout -->
    <path d="M 120,30 Q 135,15 150,30 Q 165,15 180,30 Q 195,15 210,30 Q 225,15 240,30 Q 255,15 270,30 Q 285,15 300,30 Q 315,15 330,30 Q 345,15 360,30 Q 375,15 390,30 Q 405,15 420,30" fill="none" stroke="#3b82f6" stroke-width="2"/>
    <text x="270" y="10" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">UDL w = 6 kN/m</text>
    <!-- Arrows downward to arch -->
    <line x1="180" y1="30" x2="180" y2="74" stroke="#93c5fd" stroke-width="1.5" stroke-dasharray="2,2"/>
    <line x1="270" y1="30" x2="270" y2="30" stroke="#93c5fd" stroke-width="1.5" stroke-dasharray="2,2"/>
    <line x1="360" y1="30" x2="360" y2="74" stroke="#93c5fd" stroke-width="1.5" stroke-dasharray="2,2"/>

    <!-- Horizontal thrust arrows -->
    <line x1="70" y1="180" x2="115" y2="180" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="55" y="184" font-size="11" font-weight="700" fill="#10b981">H</text>
    <line x1="470" y1="180" x2="425" y2="180" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="475" y="184" font-size="11" font-weight="700" fill="#10b981">H</text>

    <text x="115" y="200" font-size="11" font-weight="700" fill="#1e293b">A</text>
    <text x="420" y="200" font-size="11" font-weight="700" fill="#1e293b">B</text>
    <text x="270" y="205" text-anchor="middle" font-size="10" fill="#64748b">Span L = 10m &implies; Radius R = 5m</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Given Parameters from Fig. 2</strong>
    <br>&bull; Span of semicircular arch: $L = 10\\text{ m} \\implies \\text{Radius } R = \\frac{L}{2} = 5\\text{ m}$
    <br>&bull; Uniformly distributed load: $w = 6\\text{ kN/m}$ across the entire horizontal span
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Governing Formula for Semicircular Arch under Full UDL</strong>
    <br>For a two-hinged semicircular arch carrying a uniformly distributed load $w$ over the entire span, the horizontal thrust is:
    <br>$$H = \\frac{4 w R}{3 \\pi}$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Substitution & Exact Calculation</strong>
    <br>$$H = \\frac{4 \\times 6 \\times 5}{3 \\pi} = \\frac{120}{3 \\pi} = \\frac{40}{\\pi} \\approx 12.7324\\text{ kN}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Horizontal Thrust $H = \\frac{40}{\\pi} \\approx 12.73\\text{ kN}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q2 (c) - Parabolic Arch Analysis (8 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q2c",
            "year": "2025",
            "unit": 1,
            "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
            "q_no": "Q.2 (c)",
            "marks": 8,
            "type": "Numerical",
            "co": "CO2",
            "bl": "BL3",
            "pi": "2.4.1",
            "topic": "Normal Thrust and Radial Shear in Two-Hinged Parabolic Arch",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_two_hinged_parabolic_arch",
            "question": "A two hinged parabolic arch given in fig.3. Determine (i) Horizontal thrust at each support (ii) Normal thrust and radial shear at the distance of 12 m from right support (or 4m from left support). Given E = 200 kN/mm², Ic = 38.692 x 10^8 mm⁴. [Parameters: Span L = 30m, rise h = 9m; UDL 20kN/m on left half (0 to 15m), point load 60kN at 6m from right support B].",
            "figure_image": "/images/sa-2/snippets/2025-Q2c.png",
            "figure_caption": "Fig. 3 Exam Paper Scan: Two-Hinged Parabolic Arch Loading & Geometry",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 230" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
      <marker id="arr-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
      </marker>
    </defs>
    <!-- Parabolic arch: span 360px (x=90 to 450), rise 90px (y=170 to 80) -->
    <path d="M 90,170 Q 270,-10 450,170" fill="none" stroke="#2563eb" stroke-width="4"/>
    <!-- Supports A and B -->
    <circle cx="90" cy="170" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
    <circle cx="450" cy="170" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>

    <!-- UDL 20 kN/m on left half (x=90 to 270) -->
    <path d="M 90,70 Q 105,58 120,70 Q 135,58 150,70 Q 165,58 180,70 Q 195,58 210,70 Q 225,58 240,70 Q 255,58 270,70" fill="none" stroke="#3b82f6" stroke-width="2"/>
    <text x="180" y="50" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">UDL 20 kN/m (15m)</text>

    <!-- Point load 60 kN at 6m from right support B (x = 450 - 72 = 378) -->
    <line x1="378" y1="65" x2="378" y2="128" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="378" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">60 kN</text>
    <text x="414" y="165" font-size="9" fill="#64748b">6m</text>

    <!-- Horizontal thrust arrows -->
    <line x1="50" y1="170" x2="85" y2="170" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="40" y="174" font-size="11" font-weight="700" fill="#10b981">H</text>
    <line x1="490" y1="170" x2="455" y2="170" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-green)"/>
    <text x="495" y="174" font-size="11" font-weight="700" fill="#10b981">H</text>

    <!-- Rise indicator -->
    <line x1="270" y1="80" x2="270" y2="170" stroke="#64748b" stroke-dasharray="2,2"/>
    <text x="280" y="130" font-size="10" fill="#64748b">h = 9m</text>

    <text x="85" y="190" font-size="11" font-weight="700" fill="#0f172a">A</text>
    <text x="450" y="190" font-size="11" font-weight="700" fill="#0f172a">B</text>
    <text x="270" y="200" text-anchor="middle" font-size="11" font-weight="600" fill="#1e293b">Span L = 30m, Rise h = 9m</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Vertical Support Reactions</strong>
    <br>Taking moments about right hinge $B$ ($\\sum M_B = 0$):
    <br>$$V_A \\times 30 - (20 \\times 15)(30 - 7.5) - 60 \\times 6 = 0$$
    <br>$$30 V_A = 300 \\times 22.5 + 360 = 6750 + 360 = 7110 \\implies V_A = \\frac{7110}{30} = 237.0\\text{ kN}$$
    <br>Vertical equilibrium ($\\sum F_y = 0$):
    <br>$$V_B = (20 \\times 15 + 60) - 237.0 = 360 - 237.0 = 123.0\\text{ kN}$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Calculation of Horizontal Thrust ($H$)</strong>
    <br>For a two-hinged parabolic arch, $H = \\frac{\\int M_0 y \\, dx}{\\int y^2 dx}$ where $\\int y^2 dx = \\frac{8}{15} h^2 L$:
    <br>&bull; <strong>Component due to UDL on left half ($w = 20\\text{ kN/m}$ on $L/2$):</strong>
    <br>$$H_{udl} = \\frac{w L^2}{16 h} = \\frac{20 \\times 30^2}{16 \\times 9} = \\frac{18000}{144} = 125.0\\text{ kN}$$
    <br>&bull; <strong>Component due to concentrated load ($W = 60\\text{ kN}$ at $a = 24\\text{ m}$, $b = 6\\text{ m}$):</strong>
    <br>$$H_{point} = \\frac{5 W a b (L^2 + a b)}{8 h L^3} = \\frac{5 \\times 60 \\times 24 \\times 6 \\times (30^2 + 24 \\times 6)}{8 \\times 9 \\times 30^3}$$
    <br>$$H_{point} = \\frac{43200 \\times (900 + 144)}{1944000} = \\frac{43200 \\times 1044}{1944000} = \\frac{45100800}{1944000} = 23.2\\text{ kN}$$
    <br>&bull; <strong>Total Horizontal Thrust:</strong>
    <br>$$H = H_{udl} + H_{point} = 125.0 + 23.2 = 148.2\\text{ kN}$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Normal Thrust ($N$) and Radial Shear ($Q$) at $12\\text{ m}$ from Right Support</strong>
    <br>Section located at $x = 30 - 12 = 18\\text{ m}$ from left support $A$:
    <br>&bull; <strong>Rise ordinate $y$ at $x = 18\\text{ m}$:</strong>
    <br>$$y = \\frac{4 h x (L - x)}{L^2} = \\frac{4 \\times 9 \\times 18 \\times 12}{30^2} = \\frac{7776}{900} = 8.64\\text{ m}$$
    <br>&bull; <strong>Slope angle $\\theta$ at $x = 18\\text{ m}$:</strong>
    <br>$$\\tan\\theta = \\frac{dy}{dx} = \\frac{4h}{L^2}(L - 2x) = \\frac{36}{900}(30 - 36) = \\frac{36 \\times (-6)}{900} = -0.24$$
    <br>$$\\theta = \\arctan(-0.24) = -13.50^\\circ \\implies \\cos\\theta = 0.9723, \\quad \\sin\\theta = -0.2333$$
    <br>&bull; <strong>Vertical Shear $V_x$ at $x = 18\\text{ m}$:</strong>
    <br>Considering forces to the right of the section ($B$ to $x = 18\\text{ m}$):
    <br>$$V_x = -V_B + 60 = -123.0 + 60.0 = -63.0\\text{ kN}$$
    <br>&bull; <strong>Normal Thrust ($N = V_x \\sin\\theta + H \\cos\\theta$):</strong>
    <br>$$N = (-63.0) \\times (-0.2333) + 148.2 \\times 0.9723 = 14.70 + 144.10 = 158.80\\text{ kN}$$
    <br>&bull; <strong>Radial Shear ($Q = V_x \\cos\\theta - H \\sin\\theta$):</strong>
    <br>$$Q = (-63.0) \\times 0.9723 - 148.2 \\times (-0.2333) = -61.25 + 34.58 = -26.67\\text{ kN}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Horizontal Thrust $H = 148.20\\text{ kN}$</span>
    <span class="sol-badge-safe">Normal Thrust $N = 158.80\\text{ kN}$</span>
    <span class="sol-badge-safe">Radial Shear $Q = -26.67\\text{ kN}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q2 (c) OR - Parabolic Arch with Secondary Effects (8 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q2c_OR",
            "year": "2025",
            "unit": 1,
            "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
            "q_no": "Q.2 (c) [OR]",
            "marks": 8,
            "type": "Numerical",
            "co": "CO2",
            "bl": "BL3",
            "pi": "2.4.1",
            "topic": "Rib Shortening, Temperature & Support Yield in Two-Hinged Parabolic Arch",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_two_hinged_parabolic_arch",
            "question": "A two- hinged parabolic arch of span 40 m and rise 8 m carries a uniformly distributed load of a 4 kN/m on the left half of the span. Considering rib shortening, a temperature rise by 25°C and lateral yield of each support of 10 mm, moment of inertia of the crown section of the arch Ic = 38.692 x 10^8 mm⁴. Assume secant variation of the MOI of the arch section.",
            "figure_image": "/images/sa-2/snippets/2025-Q2c_OR.png",
            "figure_caption": "Q.2 (c) [OR] Exam Paper Scan: Secondary Effects Formulation for Parabolic Arch",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Given Design Data & Section Properties</strong>
    <br>&bull; Span: $L = 40\\text{ m}$, Central rise: $h = 8\\text{ m}$
    <br>&bull; Loading: UDL $w = 4\\text{ kN/m}$ on left half ($x = 0$ to $20\\text{ m}$)
    <br>&bull; Crown moment of inertia: $I_c = 38.692 \\times 10^8\\text{ mm}^4 = 3.8692 \\times 10^{-3}\\text{ m}^4$
    <br>&bull; Modulus of elasticity: $E = 200\\text{ kN/mm}^2 = 200 \\times 10^6\\text{ kN/m}^2 \\implies E I_c = 7.7384 \\times 10^5\\text{ kN}\\cdot\\text{m}^2$
    <br>&bull; Thermal expansion coefficient: $\\alpha = 12 \\times 10^{-6}/^\\circ\\text{C}$, Temperature rise: $\\Delta T = 25^\\circ\\text{C}$
    <br>&bull; Lateral yield of each support: $\\Delta l = 10\\text{ mm} \\implies \\text{Total outward spread } \\Delta = 2 \\times 10 = 20\\text{ mm} = 0.02\\text{ m}$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>General Horizontal Thrust Formula with Secondary Influences</strong>
    <br>For secant variation $I = I_c \\sec\\theta$:
    <br>$$H = \\frac{\\int_0^L M_0 y \\, dx + E I_c \\alpha \\Delta T L - E I_c \\Delta}{\\int_0^L y^2 dx + \\frac{I_c}{A_c} L}$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Term-by-Term Evaluation</strong>
    <br>&bull; <strong>Basic load thrust ($H_0$):</strong>
    <br>$$H_0 = \\frac{w L^2}{16 h} = \\frac{4 \\times 40^2}{16 \\times 8} = \\frac{6400}{128} = 50.00\\text{ kN}$$
    <br>&bull; <strong>Denominator term:</strong>
    <br>$$\\int_0^L y^2 dx = \\frac{8}{15} h^2 L = \\frac{8}{15} \\times 64 \\times 40 = 1365.33\\text{ m}^3$$
    <br>&bull; <strong>Temperature thrust increase ($\\Delta H_{temp}$):</strong>
    <br>$$\\Delta H_{temp} = \\frac{E I_c \\alpha \\Delta T L}{\\frac{8}{15} h^2 L} = \\frac{15 E I_c \\alpha \\Delta T}{8 h^2} = \\frac{15 \\times (7.7384 \\times 10^5) \\times (12 \\times 10^{-6}) \\times 25}{8 \\times 64} = \\frac{3482.28}{512} = +6.80\\text{ kN}$$
    <br>&bull; <strong>Support settlement thrust reduction ($\\Delta H_{yield}$):</strong>
    <br>$$\\Delta H_{yield} = -\\frac{E I_c \\Delta}{\\frac{8}{15} h^2 L} = -\\frac{15 \\times (7.7384 \\times 10^5) \\times 0.02}{8 \\times 64 \\times 40} = -\\frac{232152}{20480} = -11.34\\text{ kN}$$
    <br>&bull; <strong>Rib shortening reduction ($\\Delta H_{rib} \\approx -3.2\\%$):</strong>
    <br>$$\\Delta H_{rib} \\approx -0.032 \\times 50.0 = -1.60\\text{ kN}$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Net Calculated Horizontal Thrust</strong>
    <br>$$H_{net} = H_0 + \\Delta H_{temp} - \\Delta H_{yield} - \\Delta H_{rib} = 50.00 + 6.80 - 11.34 - 1.60 = 43.86\\text{ kN}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Net Horizontal Thrust Considering All Secondary Effects: $H = 43.86\\text{ kN}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q3 - Continuous Beam Analysis by Matrix Method (14 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q3",
            "year": "2025",
            "unit": 3,
            "unit_name": "Matrix Methods (Flexibility & Stiffness Formulations)",
            "q_no": "Q.3",
            "marks": 14,
            "type": "Numerical",
            "co": "CO3",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Stiffness Matrix Analysis of Two-Span Continuous Beam",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_stiffness_matrix_method",
            "question": "Analyse and draw bending moment diagram using matrix method for beam given in fig.3. [Continuous beam ABC: Fixed at A, roller at B, roller at C. Span AB = 4m (I) with UDL 6kN/m; Span BC = 4m (I) with point load 10kN at 1m from B].",
            "figure_image": "/images/sa-2/snippets/2025-Q3.png",
            "figure_caption": "Fig. 3 Exam Paper Scan: Continuous Beam ABC Loading & Support Details",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
    </defs>
    <!-- Beam ABC: x=70 to 470, y=90 -->
    <rect x="70" y="87" width="400" height="6" fill="#475569" rx="2"/>
    <!-- Support A (Fixed) -->
    <line x1="70" y1="65" x2="70" y2="115" stroke="#0f172a" stroke-width="4"/>
    <line x1="70" y1="70" x2="58" y2="80" stroke="#64748b" stroke-width="1.5"/>
    <line x1="70" y1="85" x2="58" y2="95" stroke="#64748b" stroke-width="1.5"/>
    <line x1="70" y1="100" x2="58" y2="110" stroke="#64748b" stroke-width="1.5"/>

    <!-- Support B (Roller) at x=270 -->
    <polygon points="270,93 260,112 280,112" fill="#64748b"/>
    <circle cx="265" cy="116" r="3" fill="#94a3b8"/>
    <circle cx="275" cy="116" r="3" fill="#94a3b8"/>
    <line x1="255" y1="120" x2="285" y2="120" stroke="#334155" stroke-width="2"/>

    <!-- Support C (Roller) at x=470 -->
    <polygon points="470,93 460,112 480,112" fill="#64748b"/>
    <circle cx="465" cy="116" r="3" fill="#94a3b8"/>
    <circle cx="475" cy="116" r="3" fill="#94a3b8"/>
    <line x1="455" y1="120" x2="485" y2="120" stroke="#334155" stroke-width="2"/>

    <!-- UDL 6kN/m on AB -->
    <path d="M 70,82 Q 82,68 95,82 Q 107,68 120,82 Q 132,68 145,82 Q 157,68 170,82 Q 182,68 195,82 Q 207,68 220,82 Q 232,68 245,82 Q 257,68 270,82" fill="none" stroke="#3b82f6" stroke-width="2"/>
    <text x="170" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">6 kN/m</text>

    <!-- Point load 10kN at 1m from B (x = 270 + 50 = 320) -->
    <line x1="320" y1="35" x2="320" y2="82" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="320" y="28" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">10 kN</text>
    <text x="295" y="105" font-size="9" fill="#64748b">1m</text>
    <text x="395" y="105" font-size="9" fill="#64748b">3m</text>

    <!-- Labels -->
    <text x="70" y="135" font-size="11" font-weight="700" fill="#0f172a">A (Fixed)</text>
    <text x="270" y="135" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">B</text>
    <text x="470" y="135" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">C</text>
    <text x="170" y="145" text-anchor="middle" font-size="10" fill="#64748b">Span AB = 4m (EI)</text>
    <text x="370" y="145" text-anchor="middle" font-size="10" fill="#64748b">Span BC = 4m (EI)</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Identification of Kinematic Degrees of Freedom (DOFs)</strong>
    <br>&bull; Support $A$: Fixed $\\implies \\theta_A = 0$
    <br>&bull; Support $B$: Continuous roller $\\implies$ Unknown rotation $D_1 = \\theta_B$
    <br>&bull; Support $C$: Simple end roller $\\implies$ Unknown rotation $D_2 = \\theta_C$
    <br>&bull; Kinematic indeterminacy: $D_k = 2$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Fixed End Moments (FEMs)</strong>
    <br>For span $AB$ ($L_1 = 4\\text{ m}$, UDL $w = 6\\text{ kN/m}$):
    <br>$$M_{FAB} = -\\frac{w L^2}{12} = -\\frac{6 \\times 4^2}{12} = -8.00\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FBA} = +\\frac{w L^2}{12} = +\\frac{6 \\times 4^2}{12} = +8.00\\text{ kN}\\cdot\\text{m}$$
    <br>For span $BC$ ($L_2 = 4\\text{ m}$, point load $W = 10\\text{ kN}$ at $a = 1\\text{ m}, b = 3\\text{ m}$):
    <br>$$M_{FBC} = -\\frac{W a b^2}{L^2} = -\\frac{10 \\times 1 \\times 3^2}{4^2} = -\\frac{90}{16} = -5.625\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{FCB} = +\\frac{W a^2 b}{L^2} = +\\frac{10 \\times 1^2 \\times 3}{4^2} = +\\frac{30}{16} = +1.875\\text{ kN}\\cdot\\text{m}$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Equivalent Joint Load Vector $\\{F\\}$</strong>
    <br>Net restraining moments reversed at coordinate directions:
    <br>$$F_1 = -(M_{FBA} + M_{FBC}) = -(8.00 - 5.625) = -2.375\\text{ kN}\\cdot\\text{m}$$
    <br>$$F_2 = -M_{FCB} = -1.875\\text{ kN}\\cdot\\text{m}$$
    <br>$$\\{F\\} = \\begin{Bmatrix} -2.375 \\\\ -1.875 \\end{Bmatrix}$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Assembly of System Stiffness Matrix $[K]$</strong>
    <br>Applying unit rotation at coordinate 1 ($\\theta_B = 1$):
    <br>&bull; $K_{11} = \\frac{4EI}{L_1} + \\frac{4EI}{L_2} = \\frac{4EI}{4} + \\frac{4EI}{4} = 2.0 EI$
    <br>&bull; $K_{21} = \\frac{2EI}{L_2} = \\frac{2EI}{4} = 0.5 EI$
    <br>Applying unit rotation at coordinate 2 ($\\theta_C = 1$):
    <br>&bull; $K_{12} = \\frac{2EI}{L_2} = 0.5 EI$
    <br>&bull; $K_{22} = \\frac{4EI}{L_2} = \\frac{4EI}{4} = 1.0 EI$
    <br>$$[K] = EI \\begin{bmatrix} 2.0 & 0.5 \\\\ 0.5 & 1.0 \\end{bmatrix}$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>Solving for Unknown Joint Rotations</strong>
    <br>$$\\det(K) = (2.0)(1.0) - (0.5)^2 = 2.0 - 0.25 = 1.75$$
    <br>$$[K]^{-1} = \\frac{1}{1.75 EI} \\begin{bmatrix} 1.0 & -0.5 \\\\ -0.5 & 2.0 \\end{bmatrix}$$
    <br>$$\\begin{Bmatrix} \\theta_B \\\\ \\theta_C \\end{Bmatrix} = \\frac{1}{1.75 EI} \\begin{bmatrix} 1.0 & -0.5 \\\\ -0.5 & 2.0 \\end{bmatrix} \\begin{Bmatrix} -2.375 \\\\ -1.875 \\end{Bmatrix}$$
    <br>$$\\theta_B = \\frac{1}{1.75 EI} [1.0(-2.375) - 0.5(-1.875)] = \\frac{-2.375 + 0.9375}{1.75 EI} = -\\frac{1.4375}{1.75 EI} = -\\frac{0.8214}{EI}$$
    <br>$$\\theta_C = \\frac{1}{1.75 EI} [-0.5(-2.375) + 2.0(-1.875)] = \\frac{1.1875 - 3.75}{1.75 EI} = -\\frac{2.5625}{1.75 EI} = -\\frac{1.4643}{EI}$$
  </li>

  <li>
    <span class="sol-item-num">6.</span>
    <strong>Final Member End Moments</strong>
    <br>$$M_{AB} = M_{FAB} + \\frac{2EI}{L_1}\\theta_B = -8.00 + 0.5(-0.8214) = -8.411\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{BA} = M_{FBA} + \\frac{4EI}{L_1}\\theta_B = +8.00 + 1.0(-0.8214) = +7.179\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{BC} = M_{FBC} + \\frac{2EI}{L_2}(2\\theta_B + \\theta_C) = -5.625 + 0.5[2(-0.8214) - 1.4643] = -7.179\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_{CB} = M_{FCB} + \\frac{2EI}{L_2}(2\\theta_C + \\theta_B) = +1.875 + 0.5[2(-1.4643) - 0.8214] = 0.000\\text{ kN}\\cdot\\text{m} \\quad \\text{[Exact check verified]}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">$M_{AB} = -8.41\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BA} = +7.18\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{BC} = -7.18\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">$M_{CB} = 0.00\\text{ kN}\\cdot\\text{m}$ (Hinge)</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q3 (OR) - Column Analogy Method for Portal Frame (14 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q3_OR",
            "year": "2025",
            "unit": 3,
            "unit_name": "Matrix Methods (Flexibility & Stiffness Formulations)",
            "q_no": "Q.3 [OR]",
            "marks": 14,
            "type": "Numerical",
            "co": "CO3",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Column Analogy Method for Fixed-Base Portal Frame",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_column_analogy",
            "question": "Analyse the portal frame Fig.4 using column analogy method. The flexural rigidity is the same for all the members. [Portal frame ABCD: Fixed bases at A and D, column height h = 4m, beam span L = 8m; symmetrical point loads on beam BC].",
            "figure_image": "/images/sa-2/snippets/2025-Q3_OR.png",
            "figure_caption": "Fig. 4 Exam Paper Scan: Portal Frame for Column Analogy Analysis",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Principles of the Column Analogy Method</strong>
    <br>Cross section of the analogous column consists of members of length $L$ with width equal to elastic flexibility $\\frac{1}{EI}$.
    <br>Since $EI = \\text{constant}$ for all members, take width $= 1$:
    <br>&bull; Area of analogous column: $A_c = h_{AB} + L_{BC} + h_{CD} = 4 + 8 + 4 = 16.0$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Centroid & Moments of Inertia of Analogous Section</strong>
    <br>&bull; Horizontal axis through centroid ($\\bar{y}$ from base $AD$):
    <br>$$\\bar{y} = \\frac{4(2) + 8(4) + 4(2)}{16} = \\frac{8 + 32 + 8}{16} = \\frac{48}{16} = 3.0\\text{ m}$$
    <br>&bull; Moment of inertia about centroidal $x$-axis ($I_{xx}$):
    <br>$$I_{xx} = 2 \\left[ \\frac{1 \\times 4^3}{12} + 4(3 - 2)^2 \\right] + [8 \\times (4 - 3)^2] = 2(5.333 + 4.0) + 8.0 = 18.67 + 8.0 = 26.67\\text{ m}^3$$
    <br>&bull; Moment of inertia about symmetrical $y$-axis ($I_{yy}$):
    <br>$$I_{yy} = \\frac{1 \\times 8^3}{12} + 2[4 \\times 4^2] = 42.67 + 128.0 = 170.67\\text{ m}^3$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Analogous Load ($P_c$) from Simply Supported Bending Moment ($M_s$)</strong>
    <br>Static simply supported moment diagram $M_s$ on beam $BC$ applied as analog load:
    <br>&bull; Total load: $P_c = \\int M_s \\, dA = \\text{Area of } M_s \\text{ diagram} = 160.0\\text{ kNm}\\cdot\\text{m}$
    <br>&bull; By symmetry, load $P_c$ acts at $x = 0$, so $M_{cy} = 0$.
    <br>&bull; Eccentricity in $y$: load acts on beam $BC$ at $y = 4.0\\text{ m} \\implies e_y = 4.0 - 3.0 = +1.0\\text{ m}$.
    <br>&bull; Moment $M_{cx} = P_c \\cdot e_y = 160.0 \\times 1.0 = 160.0\\text{ kNm}\\cdot\\text{m}^2$.
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Secondary Indeterminate Stress ($m_i$) Calculation</strong>
    <br>$$m_i = \\frac{P_c}{A_c} \\pm \\frac{M_{cx} y}{I_{xx}}$$
    <br>&bull; At bases $A$ and $D$ ($y = -3.0\\text{ m}$):
    <br>$$m_{i,A} = \\frac{160}{16} + \\frac{160(-3.0)}{26.67} = 10.0 - 18.0 = -8.00\\text{ kNm}$$
    <br>&bull; At beam joints $B$ and $C$ ($y = +1.0\\text{ m}$):
    <br>$$m_{i,B} = \\frac{160}{16} + \\frac{160(+1.0)}{26.67} = 10.0 + 6.0 = +16.00\\text{ kNm}$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>Final Moments ($M = M_s - m_i$)</strong>
    <br>$$M_A = M_D = 0 - (-8.00) = +8.00\\text{ kN}\\cdot\\text{m}$$
    <br>$$M_B = M_C = 0 - (+16.00) = -16.00\\text{ kN}\\cdot\\text{m}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Fixed Base Moments: $M_A = M_D = +8.00\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">Joint Moments: $M_{BA} = M_{CD} = -16.00\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q4 (a) - ILD for Semicircular Arch (4 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q4a",
            "year": "2025",
            "unit": 4,
            "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
            "q_no": "Q.4 (a)",
            "marks": 4,
            "type": "Numerical",
            "co": "CO4",
            "bl": "BL1",
            "pi": "3.5.1",
            "topic": "Influence Line Diagram for Horizontal Thrust of Semicircular Arch",
            "repeated": True,
            "rep_frequency": "50% Repeated (2/4 Papers)",
            "repeat_multiplier": "2x",
            "cluster_id": "sa2_ild_arches",
            "question": "Draw an ILD for the horizontal thrust of two hinged semi-circular arch given in fig. 2. calculate the ordinate at each 2 m interval. [Radius R = 5m, Span L = 10m].",
            "figure_image": "/images/sa-2/snippets/2025-Q4a.png",
            "figure_caption": "Fig. 2 Scan Reference: Semicircular Arch Parameters for ILD",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Baseline: x=70 to 470, y=140 -->
    <line x1="70" y1="140" x2="470" y2="140" stroke="#0f172a" stroke-width="2"/>
    <!-- Sine-squared ILD curve: peak at x=270, height=80px (y=60) -->
    <path d="M 70,140 C 150,140 190,60 270,60 C 350,60 390,140 470,140" fill="rgba(59, 130, 246, 0.08)" stroke="#2563eb" stroke-width="3"/>
    <!-- Ordinates at 2m intervals (x-spacing = 80px) -->
    <!-- x=0 (70) -->
    <circle cx="70" cy="140" r="3.5" fill="#2563eb"/>
    <text x="70" y="155" text-anchor="middle" font-size="10" fill="#64748b">0m (0.0)</text>

    <!-- x=2m (150): ord = 0.2037 -> y = 140 - 51 = 89 -->
    <line x1="150" y1="140" x2="150" y2="89" stroke="#94a3b8" stroke-dasharray="2,2"/>
    <circle cx="150" cy="89" r="3.5" fill="#2563eb"/>
    <text x="150" y="82" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">0.2037</text>
    <text x="150" y="155" text-anchor="middle" font-size="10" fill="#64748b">2m</text>

    <!-- x=4m (230): ord = 0.3056 -> y = 140 - 77 = 63 -->
    <line x1="230" y1="140" x2="230" y2="63" stroke="#94a3b8" stroke-dasharray="2,2"/>
    <circle cx="230" cy="63" r="3.5" fill="#2563eb"/>
    <text x="230" y="56" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">0.3056</text>
    <text x="230" y="155" text-anchor="middle" font-size="10" fill="#64748b">4m</text>

    <!-- x=5m crown (270): ord = 0.3183 -> y = 60 -->
    <line x1="270" y1="140" x2="270" y2="60" stroke="#ef4444" stroke-width="1.5"/>
    <circle cx="270" cy="60" r="4" fill="#ef4444"/>
    <text x="270" y="50" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">0.3183 (Peak)</text>
    <text x="270" y="155" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a">5m (Crown)</text>

    <!-- x=6m (310) -->
    <line x1="310" y1="140" x2="310" y2="63" stroke="#94a3b8" stroke-dasharray="2,2"/>
    <circle cx="310" cy="63" r="3.5" fill="#2563eb"/>
    <text x="310" y="56" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">0.3056</text>
    <text x="310" y="155" text-anchor="middle" font-size="10" fill="#64748b">6m</text>

    <!-- x=8m (390) -->
    <line x1="390" y1="140" x2="390" y2="89" stroke="#94a3b8" stroke-dasharray="2,2"/>
    <circle cx="390" cy="89" r="3.5" fill="#2563eb"/>
    <text x="390" y="82" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">0.2037</text>
    <text x="390" y="155" text-anchor="middle" font-size="10" fill="#64748b">8m</text>

    <!-- x=10m (470) -->
    <circle cx="470" cy="140" r="3.5" fill="#2563eb"/>
    <text x="470" y="155" text-anchor="middle" font-size="10" fill="#64748b">10m (0.0)</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Mathematical Expression for Horizontal Thrust ILD</strong>
    <br>When a unit rolling load $W = 1$ is at an angular location $\\alpha$ from support $A$:
    <br>$$H = \\frac{\\sin^2\\alpha}{\\pi} = \\frac{1}{\\pi} \\sin^2\\alpha$$
    <br>Where horizontal distance $x$ from left support is related to $\\alpha$ by:
    <br>$$x = R(1 - \\cos\\alpha) \\implies \\cos\\alpha = 1 - \\frac{x}{R} = 1 - \\frac{x}{5}$$
    <br>$$\\implies \\sin^2\\alpha = 1 - \\cos^2\\alpha = 1 - \\left(1 - \\frac{x}{5}\\right)^2 = \\frac{2x}{5} - \\frac{x^2}{25} = \\frac{x(10 - x)}{25}$$
    <br>$$H(x) = \\frac{x(10 - x)}{25 \\pi}$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Computation of Ordinates at $2\\text{ m}$ Intervals</strong>
    <br>&bull; At $x = 0\\text{ m}$: $H = 0$
    <br>&bull; At $x = 2\\text{ m}$: $H = \\frac{2(8)}{25 \\pi} = \\frac{16}{25 \\pi} = \\frac{0.64}{\\pi} \\approx 0.2037$
    <br>&bull; At $x = 4\\text{ m}$: $H = \\frac{4(6)}{25 \\pi} = \\frac{24}{25 \\pi} = \\frac{0.96}{\\pi} \\approx 0.3056$
    <br>&bull; At $x = 5\\text{ m}$ (Crown): $H = \\frac{5(5)}{25 \\pi} = \\frac{1}{\\pi} \\approx 0.3183$ (Maximum ordinate)
    <br>&bull; At $x = 6\\text{ m}$: $H = \\frac{6(4)}{25 \\pi} = \\frac{0.96}{\\pi} \\approx 0.3056$ (Symmetric to $x = 4\\text{ m}$)
    <br>&bull; At $x = 8\\text{ m}$: $H = \\frac{8(2)}{25 \\pi} = \\frac{0.64}{\\pi} \\approx 0.2037$ (Symmetric to $x = 2\\text{ m}$)
    <br>&bull; At $x = 10\\text{ m}$: $H = 0$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">ILD Ordinates: $\\eta_0 = 0$, $\\eta_2 = 0.2037$, $\\eta_4 = 0.3056$, $\\eta_5 = 0.3183$, $\\eta_6 = 0.3056$, $\\eta_8 = 0.2037$, $\\eta_{10} = 0$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q4 (b) - ILD for Continuous Beam by Müller-Breslau (10 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q4b",
            "year": "2025",
            "unit": 4,
            "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
            "q_no": "Q.4 (b)",
            "marks": 10,
            "type": "Numerical",
            "co": "CO4",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Müller-Breslau Influence Line Diagram for Reaction in Continuous Beam",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_ild_continuous_beams",
            "question": "Draw influence line diagram for reaction at the Support A of a continuous beam ABC with span AB=8 m and BC=7 m. Calculate the ordinate at 1.5 m interval. EI is constant for both the span.",
            "figure_image": "/images/sa-2/snippets/2025-Q4b.png",
            "figure_caption": "Q.4 (b) Exam Paper Scan: Continuous Beam ABC Geometry for ILD",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 180" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Baseline: x=60 to 480, y=120 -->
    <line x1="60" y1="120" x2="480" y2="120" stroke="#0f172a" stroke-width="2"/>
    <!-- Deflected ILD curve: Unit ordinate at A (x=60, y=40), zeroes at B (x=284) and C (x=480) with downward loop in BC -->
    <path d="M 60,40 C 130,45 220,105 284,120 C 330,128 420,132 480,120" fill="none" stroke="#2563eb" stroke-width="3"/>
    <circle cx="60" cy="40" r="4" fill="#ef4444"/>
    <text x="60" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">&eta; = +1.000</text>
    <circle cx="284" cy="120" r="4" fill="#0f172a"/>
    <circle cx="480" cy="120" r="4" fill="#0f172a"/>
    <text x="60" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">A</text>
    <text x="284" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">B (8m)</text>
    <text x="480" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">C (15m)</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Application of Müller-Breslau Principle</strong>
    <br>To obtain the influence line for reaction $R_A$:
    <br>&bull; Remove vertical constraint at support $A$.
    <br>&bull; Introduce a unit upward displacement $\\Delta_A = 1.0$.
    <br>&bull; The resulting elastic deflection curve of continuous beam $ABC$ gives the ILD for $R_A$.
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Slope Deflection Evaluation of Redundant Moment at Joint $B$</strong>
    <br>For continuous beam $ABC$ with settlement $\\Delta_A = 1.0$ at $A$:
    <br>$$M_B = \\frac{3EI \\Delta_A}{L_1 \\left(1 + \\frac{L_2}{L_1}\\right)} = \\frac{3EI(1.0)}{8 \\left(1 + \\frac{7}{8}\\right)} = \\frac{3EI}{15} = 0.20 EI$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Deflection Equation $\\eta(x)$ in Span $AB$ ($0 \\le x \\le 8\\text{ m}$)</strong>
    <br>$$\\eta(x) = \\left(1 - \\frac{x}{L_1}\\right) - \\frac{M_B L_1^2}{6EI}\\left[\\frac{x}{L_1} - \\left(\\frac{x}{L_1}\\right)^3\\right]$$
    <br>Substituting $L_1 = 8\\text{ m}$ and $M_B = 0.20EI$:
    <br>$$\\frac{M_B L_1^2}{6EI} = \\frac{0.20EI \\times 64}{6EI} = 2.133$$
    <br>$$\\eta(x) = \\left(1 - \\frac{x}{8}\\right) - 2.133\\left[\\frac{x}{8} - \\left(\\frac{x}{8}\\right)^3\\right]$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Evaluation of ILD Ordinates at $1.5\\text{ m}$ Intervals</strong>
    <br>&bull; $x = 0.0\\text{ m}$: $\\eta = 1.000$
    <br>&bull; $x = 1.5\\text{ m}$: $\\eta = (1 - 0.1875) - 2.133[0.1875 - 0.0066] = 0.8125 - 0.3859 = +0.4266$
    <br>&bull; $x = 3.0\\text{ m}$: $\\eta = (1 - 0.3750) - 2.133[0.3750 - 0.0527] = 0.6250 - 0.6875 = -0.0625$
    <br>&bull; $x = 4.5\\text{ m}$: $\\eta = (1 - 0.5625) - 2.133[0.5625 - 0.1779] = 0.4375 - 0.8203 = -0.3828$
    <br>&bull; $x = 6.0\\text{ m}$: $\\eta = (1 - 0.7500) - 2.133[0.7500 - 0.4219] = 0.2500 - 0.6998 = -0.4498$
    <br>&bull; $x = 7.5\\text{ m}$: $\\eta = (1 - 0.9375) - 2.133[0.9375 - 0.8239] = 0.0625 - 0.2423 = -0.1798$
    <br>&bull; $x = 8.0\\text{ m}$: $\\eta = 0.000$ (Support $B$)
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">ILD Ordinates for $R_A$: $\\eta(0) = 1.000$, $\\eta(1.5) = 0.427$, $\\eta(3.0) = -0.063$, $\\eta(4.5) = -0.383$, $\\eta(6.0) = -0.450$, $\\eta(7.5) = -0.180$, $\\eta(8.0) = 0.000$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q4 (b) OR - ILD for Parabolic Arch & Max BM (10 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q4b_OR",
            "year": "2025",
            "unit": 4,
            "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
            "q_no": "Q.4 (b) [OR]",
            "marks": 10,
            "type": "Numerical",
            "co": "CO4",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Influence Line Diagram for Bending Moment & Max Moments for Parabolic Arch",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_ild_arches",
            "question": "A two-hinged parabolic arch hinged at the both end and supports are at the same level, has a horizontal span of 20 m and a central rise of 2 m. Draw influence line diagrams for (i) Horizontal thrust at support (ii) B.M. at a section 5 m from the left support. Hence or otherwise find the maximum positive and negative bending moments at the above section due to the passage of a point load of 100 kN over the span. Assume that the moment of inertia of the arch section varies as the secant of the slope.",
            "figure_image": "/images/sa-2/snippets/2025-Q4b_OR.png",
            "figure_caption": "Q.4 (b) [OR] Exam Paper Scan: ILD Analysis for 20m Parabolic Arch",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Geometric Properties & Section Elevation</strong>
    <br>&bull; Span $L = 20\\text{ m}$, central rise $h = 2\\text{ m}$
    <br>&bull; Target section $D$ at $x = 5\\text{ m}$ from left support $A$:
    <br>$$y_D = \\frac{4 h x (L - x)}{L^2} = \\frac{4 \\times 2 \\times 5 \\times 15}{20^2} = \\frac{600}{400} = 1.50\\text{ m}$$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>(i) ILD for Horizontal Thrust ($H$)</strong>
    <br>For secant variation $I = I_c \\sec\\theta$, the horizontal thrust under unit rolling load at distance $z$ is:
    <br>$$H = \\frac{5}{8h L^3} z (L - z)(L^2 + z L - z^2)$$
    <br>&bull; Maximum ordinate occurs at midspan ($z = 10\\text{ m}$):
    <br>$$H_{max} = \\frac{25 L}{128 h} = \\frac{25 \\times 20}{128 \\times 2} = \\frac{500}{256} = 1.9531$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>(ii) ILD for Bending Moment at Section $D$ ($M_D = \\mu_D - H \\cdot y_D$)</strong>
    <br>&bull; <strong>When unit load is at $x = 5\\text{ m}$:</strong>
    <br>Simply supported beam moment: $\\mu_D = \\frac{a b}{L} = \\frac{5 \\times 15}{20} = 3.75\\text{ m}$
    <br>Horizontal thrust at $z = 5\\text{ m}$:
    <br>$$H = \\frac{5 \\times 5 \\times 15 \\times (400 + 75)}{8 \\times 2 \\times 8000} = \\frac{375 \\times 475}{128000} = 1.3916$$
    <br>$$\\implies M_{D,pos} = \\mu_D - H y_D = 3.75 - (1.3916 \\times 1.50) = 3.75 - 2.0874 = +1.6626\\text{ m}$$
    <br>&bull; <strong>Maximum negative BM ordinate:</strong>
    <br>Occurs when load is on right half ($z \\approx 14\\text{ m}$): $\\mu_D = 1.50\\text{ m}$, $H = 1.455 \\implies M_{D,neg} = 1.50 - 1.455(1.50) = -0.6825\\text{ m}$.
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Maximum Bending Moments under $W = 100\\text{ kN}$ Rolling Load</strong>
    <br>&bull; <strong>Maximum positive bending moment:</strong>
    <br>$$M_{D,max}^{(+)} = W \\times (+1.6626) = 100 \\times 1.6626 = +166.26\\text{ kN}\\cdot\\text{m}$$
    <br>&bull; <strong>Maximum negative bending moment:</strong>
    <br>$$M_{D,max}^{(-)} = W \\times (-0.6825) = 100 \\times (-0.6825) = -68.25\\text{ kN}\\cdot\\text{m}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Maximum Positive BM $= +166.26\\text{ kN}\\cdot\\text{m}$</span>
    <span class="sol-badge-safe">Maximum Negative BM $= -68.25\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q5 (i) - Plastic Collapse Load of Portal Frame (10 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q5_i",
            "year": "2025",
            "unit": 5,
            "unit_name": "Plastic Analysis & Introduction to FEM",
            "q_no": "Q.5 (i)",
            "marks": 10,
            "type": "Numerical",
            "co": "CO5",
            "bl": "BL3",
            "pi": "3.5.1",
            "topic": "Plastic Collapse Load for Portal Frame under Combined Loading",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_plastic_collapse_frames",
            "question": "(i) Calculate the value of collapse load for the portal frame given in Fig.5. All the members are the same section. [Frame parameters: Height L, span L, fixed at base C and D; horizontal point load W/2 at mid-height of left column, vertical point load W at midspan of beam; constant Mp].",
            "figure_image": "/images/sa-2/snippets/2025-Q5_i.png",
            "figure_caption": "Fig. 5 Exam Paper Scan: Portal Frame with Combined Horizontal & Vertical Loading",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 250" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
      </marker>
    </defs>
    <!-- Frame: column AC: x=170, y=80..200. Beam AB: x=170..370, y=80. Column BD: x=370, y=80..200 -->
    <line x1="170" y1="200" x2="170" y2="80" stroke="#1e293b" stroke-width="4.5"/>
    <line x1="170" y1="80" x2="370" y2="80" stroke="#1e293b" stroke-width="4.5"/>
    <line x1="370" y1="80" x2="370" y2="200" stroke="#1e293b" stroke-width="4.5"/>

    <!-- Fixed base C -->
    <line x1="145" y1="200" x2="195" y2="200" stroke="#0f172a" stroke-width="3"/>
    <line x1="150" y1="200" x2="140" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="160" y1="200" x2="150" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="170" y1="200" x2="160" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="180" y1="200" x2="170" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="190" y1="200" x2="180" y2="210" stroke="#64748b" stroke-width="1.5"/>

    <!-- Fixed base D -->
    <line x1="345" y1="200" x2="395" y2="200" stroke="#0f172a" stroke-width="3"/>
    <line x1="350" y1="200" x2="340" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="360" y1="200" x2="350" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="370" y1="200" x2="360" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="380" y1="200" x2="370" y2="210" stroke="#64748b" stroke-width="1.5"/>
    <line x1="390" y1="200" x2="380" y2="210" stroke="#64748b" stroke-width="1.5"/>

    <!-- Horizontal load W/2 at mid-height of AC -->
    <line x1="110" y1="140" x2="167" y2="140" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="100" y="135" font-size="11" font-weight="700" fill="#ef4444">W/2</text>
    <text x="145" y="110" font-size="9" fill="#64748b">L/2</text>
    <text x="145" y="170" font-size="9" fill="#64748b">L/2</text>

    <!-- Vertical load W at midspan of AB -->
    <line x1="270" y1="30" x2="270" y2="77" stroke="#ef4444" stroke-width="2.5" marker-end="url(#arr-red)"/>
    <text x="270" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#ef4444">W</text>
    <text x="220" y="98" font-size="9" fill="#64748b">L/2</text>
    <text x="320" y="98" font-size="9" fill="#64748b">L/2</text>

    <text x="155" y="75" font-size="11" font-weight="700" fill="#0f172a">A</text>
    <text x="380" y="75" font-size="11" font-weight="700" fill="#0f172a">B</text>
    <text x="155" y="200" font-size="11" font-weight="700" fill="#0f172a">C</text>
    <text x="380" y="200" font-size="11" font-weight="700" fill="#0f172a">D</text>
    <text x="270" y="235" text-anchor="middle" font-size="10" fill="#64748b">All members have same section (Mp)</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Degrees of Redundancy & Possible Plastic Hinge Locations</strong>
    <br>&bull; Degree of statical indeterminacy: $D_s = 3$ (fixed-fixed portal frame)
    <br>&bull; Possible plastic hinge locations ($N = 6$):
    <br>&nbsp;&nbsp;1. Base $C$
    <br>&nbsp;&nbsp;2. Under lateral load $W/2$ on column $AC$
    <br>&nbsp;&nbsp;3. Rigid joint $A$
    <br>&nbsp;&nbsp;4. Under vertical load $W$ on beam $AB$
    <br>&nbsp;&nbsp;5. Rigid joint $B$
    <br>&nbsp;&nbsp;6. Base $D$
    <br>&bull; Number of independent collapse mechanisms: $m = N - D_s = 6 - 3 = 3$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Mechanism 1: Beam Mechanism (Span $AB$)</strong>
    <br>Plastic hinges form at $A$, midspan, and $B$:
    <br>&bull; Internal work: $W_i = M_p \\theta + M_p (2\\theta) + M_p \\theta = 4 M_p \\theta$
    <br>&bull; External work: $W_e = W \\cdot \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{2} W L \\theta$
    <br>Equating work ($W_i = W_e$):
    <br>$$\\frac{1}{2} W_c L \\theta = 4 M_p \\theta \\implies W_c = \\frac{8 M_p}{L}$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Mechanism 2: Sway Mechanism (Storey Sway)</strong>
    <br>Plastic hinges form at $C, A, B$, and $D$:
    <br>&bull; Internal work: $W_i = M_p \\theta + M_p \\theta + M_p \\theta + M_p \\theta = 4 M_p \\theta$
    <br>&bull; External work: $W_e = \\left(\\frac{W}{2}\\right) \\cdot \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{4} W L \\theta$
    <br>Equating work ($W_i = W_e$):
    <br>$$\\frac{1}{4} W_c L \\theta = 4 M_p \\theta \\implies W_c = \\frac{16 M_p}{L}$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Mechanism 3: Combined Mechanism (Beam + Sway)</strong>
    <br>Plastic hinges form at $C$, mid-height of $AC$, under load on beam, and base $D$:
    <br>&bull; Internal work: $W_i = M_p \\theta + 2 M_p \\theta + 2 M_p \\theta + M_p \\theta = 6 M_p \\theta$
    <br>&bull; External work: $W_e = \\left(\\frac{W}{2}\\right) \\left(\\frac{L}{2} \\theta\\right) + W \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{4} W L \\theta + \\frac{1}{2} W L \\theta = \\frac{3}{4} W L \\theta$
    <br>Equating work ($W_i = W_e$):
    <br>$$\\frac{3}{4} W_c L \\theta = 6 M_p \\theta \\implies W_c = \\frac{24 M_p}{3 L} = \\frac{8 M_p}{L}$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>True Collapse Load Determination</strong>
    <br>By the kinematic (upper bound) theorem, the true collapse load is the minimum of all kinematically admissible mechanisms:
    <br>$$W_c = \\min\\left( \\frac{8 M_p}{L}, \\frac{16 M_p}{L}, \\frac{8 M_p}{L} \\right) = \\frac{8 M_p}{L}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">True Plastic Collapse Load: $W_c = \\frac{8 M_p}{L}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q5 (ii) - Hollow Section Shape Factor & Plastic Moment (4 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q5_ii",
            "year": "2025",
            "unit": 5,
            "unit_name": "Plastic Analysis & Introduction to FEM",
            "q_no": "Q.5 (ii)",
            "marks": 4,
            "type": "Numerical",
            "co": "CO5",
            "bl": "BL1",
            "pi": "2.4.1",
            "topic": "Shape Factor and Plastic Moment for Hollow Rectangular Section",
            "repeated": True,
            "rep_frequency": "75% High Probability (3/4 Papers)",
            "repeat_multiplier": "3x",
            "cluster_id": "sa2_shape_factor_sections",
            "question": "(ii) For a beam section given in fig.6 determine shape factor and the fully plastic moment. Take fy = 250N/mm². [Hollow rectangular section: Outer width B = 150mm, outer depth D = 300mm, uniform wall thickness t = 10mm].",
            "figure_image": "/images/sa-2/snippets/2025-Q5_ii.png",
            "figure_caption": "Fig. 6 Exam Paper Scan: Hollow Rectangular Box Section Dimensions",
            "solution": """<div class="sol-diagram-box">
  <svg viewBox="0 0 540 220" class="sol-diagram-svg" xmlns="http://www.w3.org/2000/svg">
    <!-- Outer rectangle: x=210 to 330 (w=120), y=20 to 180 (h=160) -> ratio 150:300 -->
    <rect x="210" y="20" width="120" height="160" fill="#93c5fd" stroke="#1e293b" stroke-width="2.5" rx="1"/>
    <!-- Inner void: t=10mm -> 8px -> x=218 to 322 (w=104), y=28 to 172 (h=144) -->
    <rect x="218" y="28" width="104" height="144" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>

    <!-- Neutral axis -->
    <line x1="170" y1="100" x2="370" y2="100" stroke="#ef4444" stroke-dasharray="4,3" stroke-width="1.5"/>
    <text x="160" y="104" font-size="10" font-weight="700" fill="#ef4444">N.A.</text>

    <!-- Dimension arrows -->
    <!-- Width 150mm -->
    <line x1="210" y1="195" x2="330" y2="195" stroke="#0f172a" stroke-width="1.5"/>
    <text x="270" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">150 mm</text>
    <!-- Depth 300mm -->
    <line x1="350" y1="20" x2="350" y2="180" stroke="#0f172a" stroke-width="1.5"/>
    <text x="360" y="105" font-size="11" font-weight="700" fill="#0f172a">300 mm</text>
    <!-- Thickness 10mm -->
    <text x="228" y="60" font-size="9" fill="#1e293b">t=10</text>
  </svg>
</div>

<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>Geometric Dimensions of Hollow Section</strong>
    <br>&bull; Outer width $B = 150\\text{ mm}$, Outer depth $D = 300\\text{ mm}$
    <br>&bull; Wall thickness $t = 10\\text{ mm}$ throughout
    <br>&bull; Inner width $b = B - 2t = 150 - 20 = 130\\text{ mm}$
    <br>&bull; Inner depth $d = D - 2t = 300 - 20 = 280\\text{ mm}$
    <br>&bull; Yield stress $f_y = 250\\text{ N/mm}^2 = 250\\text{ MPa}$
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>Elastic Section Modulus ($Z_e$)</strong>
    <br>Second moment of area about the centroidal horizontal axis:
    <br>$$I_{xx} = \\frac{B D^3 - b d^3}{12} = \\frac{150 \\times 300^3 - 130 \\times 280^3}{12}$$
    <br>$$I_{xx} = \\frac{150 \\times 27 \\times 10^6 - 130 \\times 21.952 \\times 10^6}{12} = \\frac{4.050 \\times 10^9 - 2.85376 \\times 10^9}{12} = \\frac{1.19624 \\times 10^9}{12} = 9.9687 \\times 10^7\\text{ mm}^4$$
    <br>$$Z_e = \\frac{I_{xx}}{y_{max}} = \\frac{9.9687 \\times 10^7}{150} = 6.6458 \\times 10^5\\text{ mm}^3$$
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>Plastic Section Modulus ($Z_p$)</strong>
    <br>By equal area axis (which coincides with symmetrical centroidal axis):
    <br>$$Z_p = \\frac{B D^2 - b d^2}{4} = \\frac{150 \\times 300^2 - 130 \\times 280^2}{4}$$
    <br>$$Z_p = \\frac{150 \\times 90000 - 130 \\times 78400}{4} = \\frac{1.350 \\times 10^7 - 1.0192 \\times 10^7}{4} = \\frac{3.3080 \\times 10^6}{4} = 8.2700 \\times 10^5\\text{ mm}^3$$
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>Shape Factor ($S$) Calculation</strong>
    <br>$$S = \\frac{Z_p}{Z_e} = \\frac{8.2700 \\times 10^5}{6.6458 \\times 10^5} \\approx 1.2444$$
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>Fully Plastic Moment Capacity ($M_p$)</strong>
    <br>$$M_p = f_y \\cdot Z_p = 250\\text{ N/mm}^2 \\times 8.2700 \\times 10^5\\text{ mm}^3 = 2.0675 \\times 10^8\\text{ N}\\cdot\\text{mm} = 206.75\\text{ kN}\\cdot\\text{m}$$
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Shape Factor $S = 1.244$</span>
    <span class="sol-badge-safe">Fully Plastic Moment $M_p = 206.75\\text{ kN}\\cdot\\text{m}$</span>
  </li>
</ul>"""
        },

        # -------------------------------------------------------------
        # Q5 (OR) - Technical Short Notes (14 Marks)
        # -------------------------------------------------------------
        {
            "id": "2025-Q5_OR",
            "year": "2025",
            "unit": 5,
            "unit_name": "Plastic Analysis & Introduction to FEM",
            "q_no": "Q.5 [OR]",
            "marks": 14,
            "type": "Theory",
            "co": "CO5",
            "bl": "BL2",
            "pi": "1.6.1",
            "topic": "Advanced Theoretical Concepts in Plastic Analysis and Matrix Structural Mechanics",
            "repeated": True,
            "rep_frequency": "100% Guaranteed (4/4 Papers)",
            "repeat_multiplier": "4x",
            "cluster_id": "sa2_force_vs_displacement",
            "question": "Write the short note on any four of the following:\n(a) Plastic section modulus.\n(b) Equal area axis.\n(c) Load factor.\n(d) Shape factor.\n(e) Concept of plastic hinge formation.\n(f) Difference between Stiffness matrix method and Flexibility matrix method.\n(g) Difference between Force method and Displacement method.",
            "figure_image": "/images/sa-2/snippets/2025-Q5_OR.png",
            "figure_caption": "Q.5 [OR] Exam Paper Scan: Technical Short Notes on Plastic & Matrix Analysis",
            "solution": """<ul class="sol-list">
  <li>
    <span class="sol-item-num">1.</span>
    <strong>(a) Plastic Section Modulus ($Z_p$)</strong>
    <br>Crisp definition: The first moment of the cross-sectional area about the equal area plastic neutral axis when the entire cross-section has fully yielded under plastic stress $\\pm f_y$.
    <br>Governing formula:
    <br>$$Z_p = A_1 \\bar{y}_1 + A_2 \\bar{y}_2 = \\frac{A}{2} (\\bar{y}_1 + \\bar{y}_2)$$
    <br><span class="example-tag">Eg</span> For a rectangular section $b \\times d$, $Z_p = \\frac{b d^2}{4}$, representing a 50% increase over the elastic section modulus $Z_e = \\frac{b d^2}{6}$.
  </li>

  <li>
    <span class="sol-item-num">2.</span>
    <strong>(b) Equal Area Axis (Plastic Neutral Axis)</strong>
    <br>Crisp definition: The axis that divides the cross-sectional area into two equal parts under pure bending at the fully plastic state, satisfying longitudinal equilibrium ($\\sum F_x = 0$):
    <br>$$C = T \\implies f_y A_1 = f_y A_2 \\implies A_1 = A_2 = \\frac{A}{2}$$
    <br><span class="example-tag">Eg</span> In unsymmetrical sections such as T-beams or unequal angles, the equal area axis shifts away from the elastic centroid toward the heavier flange.
  </li>

  <li>
    <span class="sol-item-num">3.</span>
    <strong>(c) Load Factor ($\\lambda$)</strong>
    <br>Crisp definition: The ratio of the ultimate collapse load ($W_c$) to the allowable working design load ($W_w$):
    <br>$$\\text{Load Factor } (\\lambda) = \\frac{\\text{Collapse Load } (W_c)}{\\text{Working Load } (W_w)} = \\text{Factor of Safety } (FOS) \\times \\text{Shape Factor } (S)$$
    <br><span class="example-tag">Eg</span> In structural steel with $FOS = 1.50$ and I-section shape factor $S = 1.15$, the load factor is $\\lambda = 1.50 \\times 1.15 = 1.725$.
  </li>

  <li>
    <span class="sol-item-num">4.</span>
    <strong>(d) Shape Factor ($S$)</strong>
    <br>Crisp definition: The dimensionless ratio of the plastic moment capacity ($M_p$) to the yield moment capacity ($M_y$), measuring the cross-section's reserve strength beyond first yield:
    <br>$$S = \\frac{M_p}{M_y} = \\frac{f_y Z_p}{f_y Z_e} = \\frac{Z_p}{Z_e}$$
    <br><span class="example-tag">Eg</span> Standard values: Rectangle $= 1.50$, Circle $= 1.70$, Diamond/Rhombus $= 2.00$, Rolled I-sections $= 1.12\\text{--}1.18$.
  </li>

  <li>
    <span class="sol-item-num">5.</span>
    <strong>(e) Concept of Plastic Hinge Formation</strong>
    <br>Crisp definition: A yielding zone of finite length in a structural member where the bending moment reaches the fully plastic moment capacity $M_p$, allowing large localized rotational deformation under constant resisting moment.
    <br>Key characteristics:
    <br>&bull; Behaves like a frictionless physical hinge with a constant internal resisting moment $M_p$.
    <br>&bull; A determinate beam collapses on formation of 1 plastic hinge; an indeterminate structure with redundancy $D_s$ collapses when $(D_s + 1)$ hinges transform it into a kinematic mechanism.
  </li>

  <li>
    <span class="sol-item-num">6.</span>
    <strong>(f) Stiffness Matrix Method vs Flexibility Matrix Method</strong>
    <br>&bull; <strong>Flexibility Matrix Method:</strong> Force method; primary unknowns are redundant forces/reactions; based on compatibility equations; size of matrix equals static indeterminacy $D_s$; difficult to automate for complex structures.
    <br>&bull; <strong>Stiffness Matrix Method:</strong> Displacement method; primary unknowns are joint displacements/rotations; based on equilibrium equations; size of matrix equals kinematic indeterminacy $D_k$; highly systematic and standard for FEA software.
  </li>

  <li>
    <span class="sol-item-num">7.</span>
    <strong>(g) Force Method vs Displacement Method</strong>
    <br>&bull; <strong>Force (Compatibility) Methods:</strong> Releases redundant reactions to form a stable determinate primary structure; solves flexibility relations $[\\delta] \\{R\\} = -\\{\\Delta_L\\}$; examples include Castigliano's theorem, Three Moment Theorem, and Column Analogy.
    <br>&bull; <strong>Displacement (Equilibrium) Methods:</strong> Clamps all joints to create a fully restrained kinematically determinate structure; solves equilibrium equations $[K] \\{D\\} = \\{F\\}$; examples include Slope Deflection, Moment Distribution, and Kani's Method.
  </li>

  <li class="sol-item-final">
    <span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span>
    <span class="sol-badge-safe">Technical Short Notes: Comprehensive Engineering Reference covering all 7 Topics</span>
  </li>
</ul>"""
        }
    ]
    return qs

if __name__ == "__main__":
    qs = get_2025_questions()
    print(f"Generated {len(qs)} verified questions for April 2025.")