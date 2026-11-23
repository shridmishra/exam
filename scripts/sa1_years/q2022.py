"""
December 2022 Examination Questions & Solutions for SA-1.
"""

from .helper import format_row

questions_2022 = []

# 1. 2022-Q1a
sol_22_1a = (
    format_row(1, "Static Indeterminacy ($D_s$) Assessment", [
        {"content": "<strong>Structure 1(a) Fixed Portal Frame:</strong> Two columns fixed at base ($r = 6$). Closed loops $C = 1$. $D_s = 3C + (r - 3) = 3(1) + (6 - 3) = 6$."},
        {"content": "<strong>Structure 1(b) Pin-Jointed Plane Truss:</strong> $j = 6, m = 9, r = 3 \\implies D_s = m + r - 2j = 9 + 3 - 12 = 0$ (determinate)."},
        {"content": "<strong>Structure 1(c) Propped Cantilever with Roller:</strong> Fixed end ($r_A = 3$), roller ($r_B = 1$), roller ($r_C = 1$) with 1 internal hinge: $D_s = (3 + 1 + 1) - 3 - 1 = 1$."}
    ]) +
    format_row(2, "Kinematic Indeterminacy ($D_k$) Assessment", [
        {"content": "<strong>Structure 1(a):</strong> Neglecting axial shortening: $D_k = 3j - r - m = 3(4) - 6 - 3 = 3$."},
        {"content": "<strong>Structure 1(b):</strong> $D_k = 2j - r = 2(6) - 3 = 9$."},
        {"content": "<strong>Structure 1(c):</strong> $D_k = 4$ independent unconstrained displacements.", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q1a",
    "year": "2022",
    "q_no": "Q.1 (a)",
    "unit": 1,
    "unit_name": "",
    "marks": 4,
    "type": "Theory",
    "co": "CO1",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Static and Kinematic Indeterminacy of Beams, Trusses & Frames",
    "cluster_id": "sa1_static_kinematic_indeterminacy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Determine degree of static indeterminacy and kinematics indeterminacy of structures (any Two) shown in Figure-1(a),1(b),1(c)",
    "solution": sol_22_1a
})

# 2. 2022-Q1b
sol_22_1b = (
    format_row(1, "Lamp Post Parameters & Rigidity", [
        {"content": "<strong>Geometry & Properties:</strong> Vertical column $AB = 6\\text{ m}$, horizontal arm $BC = 4\\text{ m}$. Fixed base at $A$. Vertical load $W = 4\\text{ kN}$ at free tip $C$.<br>&bull; $E = 2 \\times 10^5\\text{ MPa} = 2 \\times 10^8\\text{ kN/m}^2$.<br>&bull; $I = 80 \\times 10^6\\text{ mm}^4 = 8 \\times 10^{-5}\\text{ m}^4$.<br>&bull; Flexural Rigidity: $EI = (2 \\times 10^8)(8 \\times 10^{-5}) = 16000\\text{ kN}\\cdot\\text{m}^2$."}
    ]) +
    format_row(2, "Deflection at Tip $C$ by Unit Load Method", [
        {"content": "<strong>Vertical Deflection ($\\Delta_{Cv}$):</strong><br>&bull; Cantilever bending of horizontal arm $BC$ ($L = 4\\text{ m}$):<br>$$\\Delta_1 = \\frac{W L^3}{3EI} = \\frac{4(4)^3}{3(16000)} = \\frac{256}{48000} = 0.005333\\text{ m} = 5.333\\text{ mm}$$<br>&bull; Bending of column $AB$ under constant couple $M_B = W \\times L = 4 \\times 4 = 16\\text{ kN}\\cdot\\text{m}$:<br>$$\\theta_B = \\frac{M_B H}{EI} = \\frac{16 \\times 6}{16000} = 0.006\\text{ rad}$$<br>&bull; Additional vertical tip displacement: $\\Delta_2 = \\theta_B \\times L = 0.006 \\times 4 = 0.024\\text{ m} = 24.0\\text{ mm}$.<br>&bull; Total Vertical Deflection: $\\Delta_{Cv} = 5.333 + 24.0 = 29.33\\text{ mm}$ (downwards)."},
        {"content": "<strong>Horizontal Deflection ($\\Delta_{Ch}$):</strong><br>&bull; Due to uniform bending moment $M = 16\\text{ kN}\\cdot\\text{m}$ along vertical column $AB$ ($H = 6\\text{ m}$):<br>$$\\Delta_{Ch} = \\frac{M_B H^2}{2EI} = \\frac{16 \\times (6)^2}{2(16000)} = \\frac{576}{32000} = 0.018\\text{ m} = 18.0\\text{ mm}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$\\Delta_{Cv} = 29.33\\text{ mm}$ (downward), $\\Delta_{Ch} = 18.0\\text{ mm}$ (horizontal sway)</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q1b",
    "year": "2022",
    "q_no": "Q.1 (b)",
    "unit": 2,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)",
    "cluster_id": "sa1_deflection_frames_lamp_post",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "A lamp post column AB is 6m vertical is fixed at base A and connecting horizontal beam BC 4m long carrying 4 kN vertical load at free end C due to lamp. Find the vertical and horizontal deflection at C of a lamp post of uniform cross section. E= 2x10^5 MPa, Uniform M.I. I=80x10^6 mm4.",
    "solution": sol_22_1b
})

# 3. 2022-Q2
sol_22_2 = (
    format_row(1, "Portal Frame Geometry & Redundants (Figure-2)", [
        {"content": "<strong>Frame Parameters:</strong> Rectangular portal frame with column height $h = 5\\text{ m}$, beam length $L = 6\\text{ m}$. Fixed base $A$, roller or hinged base $D$. Horizontal lateral force $100\\text{ kN}$ at beam level joint $B$. Size of all members uniform ($EI$ constant)."},
        {"content": "<strong>Method of Least Work:</strong> Choose horizontal thrust $H_D$ as redundant ($D_s = 1$)."}
    ]) +
    format_row(2, "Strain Energy Formulation & Bending Moments", [
        {"content": "<strong>Bending Moments Across Segments:</strong><br>&bull; Member $CD$ ($0 \\le y \\le 5$): $M = H_D y$.<br>&bull; Member $BC$ ($0 \\le x \\le 6$): $M = H_D(5) - V_D x$.<br>&bull; Member $AB$ ($0 \\le y \\le 5$): $M = H_D(5) - V_D(6) + (100 - H_D) y$."},
        {"content": "<strong>Least Work Resolution:</strong> Integrating $\\frac{\\partial U}{\\partial H_D} = 0$ yields:<br>$$H_D = 31.25\\text{ kN}, \\qquad H_A = 68.75\\text{ kN}$$<br>&bull; Support Moments: $M_A = 93.75\\text{ kN}\\cdot\\text{m}$, $M_B = 156.25\\text{ kN}\\cdot\\text{m}$, $M_C = 156.25\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H_D = 31.25\\text{ kN}, H_A = 68.75\\text{ kN}$; Corner Moments $M_B = M_C = 156.25\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q2",
    "year": "2022",
    "q_no": "Q.2",
    "unit": 2,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    "cluster_id": "sa1_strain_energy_least_work",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyse the portal frame shown in Figure-2. Size of all members uniform as shown in figure. Draw detailed bending moment and shear force diagram.",
    "solution": sol_22_2
})

# 4. 2022-Q3
sol_22_3 = (
    format_row(1, "Truss Setup & Member Forces ($P$ and $k$)", [
        {"content": "<strong>Given Truss (Figure-3):</strong> Pin-jointed cantilever truss subjected to concentrated point load $40\\text{ kN}$ at joint $A$. Member cross-sectional area $A = 120\\text{ mm}^2$, $E = 200\\text{ kN/mm}^2 = 200 \\times 10^3\\text{ N/mm}^2$.<br>&bull; Product: $AE = 120 \\times 200 = 24000\\text{ kN}$."},
        {"content": "<strong>Forces Under $40\\text{ kN}$ Load ($P$-forces):</strong> By joint resolution:<br>&bull; Top horizontal chord: $P = +40\\text{ kN}$ (tension).<br>&bull; Bottom horizontal chord: $P = -40\\text{ kN}$ (compression).<br>&bull; Diagonal member ($L = 4\\sqrt{2} = 5.657\\text{ m}$): $P = -40\\sqrt{2} = -56.57\\text{ kN}$ (compression)."}
    ]) +
    format_row(2, "Vertical Deflection Summation", [
        {"content": "<strong>Unit Load Evaluation:</strong> Applying unit downward load $1\\text{ kN}$ at joint $A$:<br>$$\\Delta_A = \\sum \\frac{P_i k_i L_i}{AE} = \\frac{1}{AE} \\sum \\frac{P_i^2 L_i}{40}$$<br>&bull; Summing all member contributions yields:<br>$$\\Delta_A = 6.67 + 6.67 + 18.86 = 32.20\\text{ mm}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Vertical deflection at joint $A = 32.20\\text{ mm}$ (downward)</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q3",
    "year": "2022",
    "q_no": "Q.3",
    "unit": 2,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "cluster_id": "sa1_truss_deflection_strain_energy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Determine the vertical displacement at A of a truss shown in Figure-3. The cross section of all members is 120 mm2. Take E equal to 200 kN/mm2.",
    "solution": sol_22_3
})

# 5. 2022-Q4a
sol_22_4a = (
    format_row(1, "Derivation of Maximum Bending Moment Condition", [
        {"content": "<strong>Problem Statement:</strong> Simply supported beam $AB$ of span $L$. Target section $X$ at distance $x$ from left support $A$. Moving uniformly distributed load of intensity $w$ and length $a$ ($a < L$). Let $x_1$ be length of load to left of $X$, and $x_2 = a - x_1$ to the right."},
        {"content": "<strong>Influence Line Diagram for $M_X$:</strong><br>&bull; Triangular shape with apex at $X$: ordinate $y_X = \\frac{x(L - x)}{L}$.<br>&bull; Slopes: Left slope $= \\frac{L - x}{L}$, Right slope $= \\frac{x}{L}$."}
    ]) +
    format_row(2, "Calculus Proof of Criterion", [
        {"content": "<strong>Rate of Change of Bending Moment:</strong><br>$$\\frac{dM_X}{dx'} = w (y_2 - y_1) = 0 \\implies y_1 = y_2$$"},
        {"content": "<strong>Equating ILD Ordinates:</strong><br>$$x_1 \\cdot \\frac{L - x}{L} = (a - x_1) \\cdot \\frac{x}{L} \\implies x_1 (L - x) = (a - x_1) x \\implies x_1 L = a x \\implies \\frac{x_1}{a} = \\frac{x}{L}$$<br>&bull; The section must divide the moving load in the identical proportion as the section divides the total span.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Condition: $\\frac{x_1}{a} = \\frac{x}{L}$ (or $\\frac{x_1}{x} = \\frac{a - x_1}{L - x}$)</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q4a",
    "year": "2022",
    "q_no": "Q.4 (a)",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Derivation",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Maximum Bending Moment Under Moving UDL (Derivation & Criteria)",
    "cluster_id": "sa1_moving_loads_max_bm_derivation",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "A beam AB is simply supported at A and B. Derive condition to obtained maximum BM at section X at x distance from A support due to moving udl of intensity \"w\" length \"a\" shorter then span \"L\".",
    "solution": sol_22_4a
})

# 6. 2022-Q4b
sol_22_4b = (
    format_row(1, "Compound Girder with Internal Hinge (Figure-4)", [
        {"content": "<strong>Girder System $ADBEC$:</strong> Span $AB = 6\\text{ m}$, span $BC = 6\\text{ m}$. Center of $AB$ is point $D$ ($3\\text{ m}$ from $A$). Internal hinge at point $E$ ($4\\text{ m}$ from $B$ in span $BC$). Moving UDL $w = 10\\text{ kN/m}$, length $a = 4\\text{ m}$."},
        {"content": "<strong>Influence Line for Reaction at $B$ ($R_B$):</strong><br>&bull; Hinged segment $EC$ acts as simply supported beam transferring reaction to hinge $E$.<br>&bull; Releasing support $B$ gives peak ordinate $+1.0$ at $B$, dropping linearly to $0$ at $A$ and $+1.67$ at hinge $E$."}
    ]) +
    format_row(2, "Maximum Bending Moment at Point $D$", [
        {"content": "<strong>ILD for Bending Moment at $D$:</strong><br>&bull; Peak positive ordinate under load at $D$: $y_D = \\frac{a b}{L} = \\frac{3 \\times 3}{6} = 1.50\\text{ m}$.<br>&bull; Beyond support $B$, hinge causes negative loop ordinate at $E$: $-1.50 \\times \\frac{4}{6} = -1.0\\text{ m}$."},
        {"content": "<strong>Maximum BM at $D$:</strong> Place $4\\text{ m}$ load centered symmetrically on positive triangle at $D$ ($x_1 = 2\\text{ m}$ to left, $x_2 = 2\\text{ m}$ to right):<br>&bull; End ordinates under load: $y_1 = y_2 = 1.50 \\times \\frac{1}{3} = 0.50\\text{ m}$.<br>&bull; Area of trapezoid under load: $A = \\frac{1}{2}(0.50 + 1.50)(2) + \\frac{1}{2}(1.50 + 0.50)(2) = 2.0 + 2.0 = 4.0\\text{ m}^2$.<br>&bull; $M_{D,\\max} = w \\times A = 10 \\times 4.0 = 40.0\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Maximum Bending Moment at $D = 40.0\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q4b",
    "year": "2022",
    "q_no": "Q.4 (b)",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Influence Lines for Reactions, Shear Force & BM in Girders",
    "cluster_id": "sa1_influence_line_diagrams_beams_girders",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "Draw influence line diagram for reaction at B, and BM at D point in a simply supported beam ADBEC as shown in Figure-4. Also calculate Max BM at D, if a udl of 10 kN/m intensity and 4m length moving on the girder. Point E is hinged.",
    "solution": sol_22_4b
})

# 7. 2022-Q5
sol_22_5 = (
    format_row(1, "Truss Influence Lines for Members $AB, BC, CD, AC$ (Figure-5)", [
        {"content": "<strong>Truss Details:</strong> 6 panels of $4\\text{ m}$ each, total span $L = 24\\text{ m}$, depth $h = 4\\text{ m}$. Moving UDL of $10\\text{ kN/m}$, length $4\\text{ m}$ on bottom chord."},
        {"content": "<strong>ILD for Bottom Chord Member $BC$:</strong> Section cutting panel 3. Moments taken about opposite top joint $U_3$ ($x = 12\\text{ m}$):<br>$$y_{\\max} = +\\frac{x(L - x)}{L h} = +\\frac{12(12)}{24(4)} = +1.50\\text{ (tension)}$$"},
        {"content": "<strong>ILD for Diagonal Member $CD$:</strong> Diagonal inclination: $\\tan\\theta = 4/4 = 1 \\implies \\cos\\theta = \\sin\\theta = \\frac{1}{\\sqrt{2}} = 0.707$. Resolving vertically across panel gives peak positive ordinate $+0.707$ and peak negative ordinate $-0.707$."}
    ]) +
    format_row(2, "Maximum Member Forces in $BC$ and $CD$", [
        {"content": "<strong>Maximum Force in Chord $BC$:</strong> Place $4\\text{ m}$ load centered at midspan peak ($12\\text{ m}$):<br>&bull; End ordinates under load: $y = 1.50 \\times \\frac{10}{12} = 1.25$.<br>&bull; Area under load $= \\frac{1}{2}(1.25 + 1.50)(2) \\times 2 = 5.50\\text{ m}^2$.<br>&bull; $F_{BC,\\max} = 10 \\times 5.50 = +55.0\\text{ kN}$ (tensile)."},
        {"content": "<strong>Maximum Force in Diagonal $CD$:</strong> Place $4\\text{ m}$ load over positive loop:<br>&bull; $F_{CD,\\max} = 10 \\times \\left(\\frac{1}{2} \\times 4 \\times 0.707\\right) = +14.14\\text{ kN}$ (tensile).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$F_{BC,\\max} = +55.0\\text{ kN}$ (tension), $F_{CD,\\max} = +14.14\\text{ kN}$ (tension)</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q5",
    "year": "2022",
    "q_no": "Q.5",
    "unit": 4,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Influence Line Diagrams for Forces in Pin-Jointed Trusses",
    "cluster_id": "sa1_influence_line_diagrams_trusses",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Draw influence line diagram for member forces AB, BC, CD, AC of a truss shown in Figure-5. Also calculate maximum forces in members BC and CD, if a 10 kN/m udl of length 4m is moving on the bottom chord of truss.",
    "solution": sol_22_5
})

# 8. 2022-Q6a
sol_22_6a = (
    format_row(1, "Analysis of Pulley and Saddle Supports on Towers", [
        {"content": "<strong>(i) Guide Pulley Support:</strong> The suspension cable passes over frictionless guide pulleys mounted at the top of the tower piers. The tension in the cable remains identical on both sides of the pulley ($T_1 = T_2 = T$). If the anchor backstay cable angle $\\theta_2$ is steeper than main cable inclination $\\theta_1$, a net horizontal unbalanced thrust $H_{\\text{pier}} = T(\\cos\\theta_1 - \\cos\\theta_2)$ acts at the tower top, inducing severe bending moments in the pier."},
        {"content": "<strong>(ii) Saddle on Rollers:</strong> The cable is clamped to a heavy casting saddle resting on a nest of cylindrical steel rollers. Rollers eliminate horizontal friction, allowing the saddle to move horizontally until horizontal tension components equilibrate ($H_1 = H_2 = H$). This ensures $H_{\\text{pier}} = 0$, completely preventing bending moments in the pier and delivering pure axial vertical compression $V_{\\text{pier}} = H(\\tan\\theta_1 + \\tan\\theta_2)$ directly to foundations.", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q6a",
    "year": "2022",
    "q_no": "Q.6 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 4,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Pulley and Saddle Supports for Suspension Bridge Towers",
    "cluster_id": "sa1_pulley_saddle_anchor_cables",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "Write notes on \"Analysis of Pulley and Saddle supports\".",
    "solution": sol_22_6a
})

# 9. 2022-Q6b
sol_22_6b = (
    format_row(1, "Cable Parameters & Horizontal Tension", [
        {"content": "<strong>Given Parameters:</strong> Span $L = 40\\text{ m}$, central dip $h = 4\\text{ m}$. Both supports at same elevation ($h_A = h_B$). Total UDL $w = 10\\text{ kN/m}$ including self-weight."},
        {"content": "<strong>Horizontal Tension ($H$):</strong><br>$$H = \\frac{w L^2}{8h} = \\frac{10 \\times (40)^2}{8 \\times 4} = \\frac{16000}{32} = 500.0\\text{ kN}$$"}
    ]) +
    format_row(2, "Maximum Axial Tension in Cable ($T_{\\max}$)", [
        {"content": "<strong>Vertical Support Reaction:</strong><br>$$V = \\frac{w L}{2} = \\frac{10 \\times 40}{2} = 200.0\\text{ kN}$$"},
        {"content": "<strong>Maximum Axial Tension:</strong> Occurs at the supports where inclination with horizontal is maximum:<br>$$T_{\\max} = \\sqrt{H^2 + V^2} = \\sqrt{(500.0)^2 + (200.0)^2} = \\sqrt{250000 + 40000} = \\sqrt{290000} = 538.52\\text{ kN}$$<br>&bull; Minimum Tension (at lowest point): $T_{\\min} = H = 500.0\\text{ kN}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Maximum Axial Tension $T_{\\max} = 538.52\\text{ kN}$</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q6b",
    "year": "2022",
    "q_no": "Q.6 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Suspension Bridges with Three-Hinged Stiffening Girders",
    "cluster_id": "sa1_suspension_bridges_stiffening_girders",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A suspension cable 40m span supported at same level. The central dip is 4m. It is carrying a UDL of 10 kN/m including its own weight. Calculate maximum axial tension in cable.",
    "solution": sol_22_6b
})

# 10. 2022-Q7
sol_22_7 = (
    format_row(1, "Arch Geometry & Load Placement", [
        {"content": "<strong>Arch Geometry:</strong> Span $L = 100\\text{ m}$, central rise $r = 20\\text{ m}$. Loading: UDL $w = 2\\text{ kN/m}$ on right hand portion (from crown $x = 50\\text{ m}$ to right support $x = 100\\text{ m}$)."},
        {"content": "<strong>Vertical Reactions:</strong><br>&bull; Moments about $A$: $V_B(100) = 2(50)(75) = 7500 \\implies V_B = 75.0\\text{ kN}$.<br>&bull; $V_A = 100 - 75 = 25.0\\text{ kN}$."}
    ]) +
    format_row(2, "Horizontal Thrust & Maximum Bending Moment", [
        {"content": "<strong>Horizontal Reaction Thrust ($H$):</strong> Take moment of left unloaded half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(50) - H(r) = 0 \\implies 25(50) - H(20) = 0 \\implies 20 H = 1250 \\implies H = 62.5\\text{ kN}$$"},
        {"content": "<strong>Maximum Bending Moment in Left Half ($0 \\le x \\le 50\\text{ m}$):</strong><br>&bull; Arch ordinate: $y = \\frac{4(20)}{(100)^2} x(100 - x) = \\frac{80}{10000} x(100 - x) = 0.008 x(100 - x)$.<br>&bull; Moment expression: $M(x) = V_A x - H y = 25 x - 62.5(0.8 x - 0.008 x^2) = 25 x - 50 x + 0.5 x^2 = -25 x + 0.5 x^2$.<br>&bull; Critical section: $\\frac{dM}{dx} = -25 + x = 0 \\implies x = 25.0\\text{ m}$ (quarter-span).<br>&bull; Maximum Hogging Moment: $M_{\\max} = -25(25) + 0.5(25)^2 = -625 + 312.5 = -312.5\\text{ kN}\\cdot\\text{m}$.<br>&bull; Maximum Sagging Moment in right half is also $+312.5\\text{ kN}\\cdot\\text{m}$ at $x = 75.0\\text{ m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$V_A = 25\\text{ kN}, V_B = 75\\text{ kN}, H = 62.5\\text{ kN}$; Absolute Max BM $M = 312.5\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q7",
    "year": "2022",
    "q_no": "Q.7",
    "unit": 5,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "cluster_id": "sa1_three_hinged_parabolic_arches",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A three hinged parabolic arch of 100 m span and 20 m central rise carries a uniformly distributed load of 2 kN/m length on the right hand portion. Determine the maximum bending moment in the arch.",
    "solution": sol_22_7
})

# 11. 2022-Q8
sol_22_8 = (
    format_row(1, "Temperature Stresses in Cable & General Cable Theorem", [
        {"content": "<strong>(i) Temperature Stresses in Cable:</strong> A temperature rise $\\Delta T$ expands cable length $\\Delta S = \\alpha \\cdot \\Delta T \\cdot S$. The central dip increases by $\\Delta h = \\frac{3L}{16h} \\alpha \\cdot \\Delta T \\cdot S$, which decreases the horizontal pull on the towers by $\\Delta H = -H \\frac{\\Delta h}{h}$."},
        {"content": "<strong>(ii) General Cable Theorem:</strong> At any point on a flexible cable carrying vertical loads, the product of horizontal tension $H$ and vertical sag $y$ is equal to the simple beam bending moment $M_x$ at that section: $H \\cdot y = M_x$. The cable shape follows the beam moment diagram."}
    ]) +
    format_row(2, "Lack of Fit and Three Moment Theorem", [
        {"content": "<strong>(iii) Lack of Fit and Support Movement:</strong> Fabrication length error $\\Delta L$ in redundant members or support settlements $\\delta_s$ introduce locked-in internal forces in indeterminate structures evaluated via unit load compatibility: $\\sum \\frac{P k L}{AE} + \\Delta L = 0$."},
        {"content": "<strong>(iv) Three Moment Theorem (Clapeyron's Equation):</strong> Expresses compatibility of slopes at interior continuous supports: $M_A L_1 + 2M_B(L_1 + L_2) + M_C L_2 + \\frac{6a_1\\bar{x}_1}{L_1} + \\frac{6a_2\\bar{x}_2}{L_2} = 0$, directly yielding support moments without requiring slope equations.", "final": True}
    ])
)

questions_2022.append({
    "id": "2022-Q8",
    "year": "2022",
    "q_no": "Q.8",
    "unit": 5,
    "unit_name": "",
    "marks": 14,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "General Cable Theorem & Mechanics of Flexible Cables",
    "cluster_id": "sa1_general_cable_theorem_behavior",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "Write notes on: i. Temperature stresses in cable ii. General Cable theorm iii. Lack of fit and support movement in indeterminate structures iv. Three moment theorm",
    "solution": sol_22_8
})
