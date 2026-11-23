"""
December 2025 Examination Questions & Solutions for SA-1.
"""

from .helper import format_row

questions_2025 = []

# 1. 2025-Q1a
sol_25_1a = (
    format_row(1, "Static Indeterminacy ($D_s$) Assessment", [
        {"content": "<strong>Structure 1(a) Rigid Frame with Internal Hinge:</strong><br>&bull; Supports: Left fixed ($r_A = 3$), right fixed ($r_B = 3$) $\\implies r = 6$.<br>&bull; External indeterminacy: $D_{se} = r - 3 = 6 - 3 = 3$.<br>&bull; Internal indeterminacy: Closed loop $C = 1 \\implies D_{si} = 3(1) - 1 = 2$ (hinge releases 1 condition equation $R_r = 1$).<br>&bull; Total Static Indeterminacy: $D_s = D_{se} + D_{si} = 3 + 2 = 5$."},
        {"content": "<strong>Structure 1(b) Pin-Jointed Plane Truss:</strong><br>&bull; Number of joints $j = 6$, number of members $m = 9$, reactions $r = 3$ (pin at left, roller at right).<br>&bull; Formula: $D_s = m + r - 2j = 9 + 3 - 2(6) = 12 - 12 = 0$.<br>&bull; Statically determinate internally and externally ($D_s = 0$)."},
        {"content": "<strong>Structure 1(c) Propped Cantilever with Internal Hinge:</strong><br>&bull; Left end fixed ($r_A = 3$), interior roller ($r_B = 1$), right end roller ($r_C = 1$) $\\implies r = 5$.<br>&bull; Internal release: 1 internal hinge ($R_r = 1$).<br>&bull; Static Indeterminacy: $D_s = r - 3 - R_r = 5 - 3 - 1 = 1$."}
    ]) +
    format_row(2, "Kinematic Indeterminacy ($D_k$) Assessment", [
        {"content": "<strong>Structure 1(a) Rigid Frame:</strong> $D_k = 3j - r - m + R_r = 3(4) - 6 - 3 + 1 = 4$ (neglecting axial shortening)."},
        {"content": "<strong>Structure 1(b) Plane Truss:</strong> Each pin-joint has 2 translational degrees of freedom $\\implies D_k = 2j - r = 2(6) - 3 = 9$."},
        {"content": "<strong>Structure 1(c) Continuous Beam:</strong> Unconstrained rotations at rollers and relative rotation at internal hinge $\\implies D_k = 4$.", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q1a",
    "year": "2025",
    "q_no": "Q.1 (a)",
    "unit": 1,
    "unit_name": "",
    "marks": 6,
    "type": "Theory",
    "co": "CO1",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Static and Kinematic Indeterminacy of Beams, Trusses & Frames",
    "cluster_id": "sa1_static_kinematic_indeterminacy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Determine degree of static and kinematic Indeterminacy of the structures shown in Figure-1 given below: Figure-1a (rigid frame with hinge), Figure-1b (pin-jointed plane truss), Figure-1c (propped cantilever with internal hinge).",
    "solution": sol_25_1a
})

# 2. 2025-Q1b
sol_25_1b = (
    format_row(1, "Frame Section Properties & Applied Loading", [
        {"content": "<strong>Member Properties:</strong> Column $AB$: vertical height $H = 6\\text{ m}$. Beam $BC$: horizontal arm $L = 2\\text{ m}$. Fixed base at $A$.<br>&bull; Cross-section: $b = 300\\text{ mm}, d = 300\\text{ mm} \\implies I = \\frac{300(300)^3}{12} = 6.75 \\times 10^8\\text{ mm}^4 = 6.75 \\times 10^{-4}\\text{ m}^4$.<br>&bull; Elastic Modulus: $E = 25000\\text{ MPa} = 2.5 \\times 10^7\\text{ kN/m}^2$.<br>&bull; Flexural Rigidity: $EI = 2.5 \\times 10^7 \\times 6.75 \\times 10^{-4} = 16875\\text{ kN}\\cdot\\text{m}^2$."},
        {"content": "<strong>Loading:</strong> Full UDL $w = 4\\text{ kN/m}$ on horizontal arm $BC$. Total vertical load $= 4 \\times 2 = 8\\text{ kN}$."}
    ]) +
    format_row(2, "Displacements at Free End $C$ by Unit Load Method", [
        {"content": "<strong>Vertical Deflection ($\\Delta_{Cv}$):</strong><br>&bull; Arm $BC$ bending: $\\Delta_{1} = \\frac{w L^4}{8EI} = \\frac{4(2)^4}{8(16875)} = \\frac{64}{135000} = 0.474\\text{ mm}$.<br>&bull; Rotation at joint $B$ due to moment $M_B = \\frac{w L^2}{2} = \\frac{4(2)^2}{2} = 8\\text{ kN}\\cdot\\text{m}$:<br>$$\\theta_B = \\frac{M_B H}{EI} = \\frac{8 \\times 6}{16875} = 0.002844\\text{ rad}$$<br>&bull; Additional vertical tip displacement: $\\Delta_{2} = \\theta_B \\times L = 0.002844 \\times 2 = 0.005689\\text{ m} = 5.689\\text{ mm}$.<br>&bull; Total Vertical Deflection: $\\Delta_{Cv} = 0.474 + 5.689 = 6.163\\text{ mm}$ (downwards)."},
        {"content": "<strong>Horizontal Deflection ($\\Delta_{Ch}$):</strong><br>&bull; Horizontal displacement at $C$ equals horizontal drift of column top $B$ due to cantilever bending moment $M_B = 8\\text{ kN}\\cdot\\text{m}$:<br>$$\\Delta_{Ch} = \\frac{M_B H^2}{2EI} = \\frac{8 \\times (6)^2}{2(16875)} = \\frac{288}{33750} = 0.008533\\text{ m} = 8.533\\text{ mm}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$\\Delta_{Cv} = 6.16\\text{ mm}$ (downward), $\\Delta_{Ch} = 8.53\\text{ mm}$ (to the right)</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q1b",
    "year": "2025",
    "q_no": "Q.1 (b)",
    "unit": 2,
    "unit_name": "",
    "marks": 8,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)",
    "cluster_id": "sa1_deflection_frames_lamp_post",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "A rigid frame ABC consist of vertical column AB (6m) and a horizontal beam BC (2m) connected at joint B. The bottom end A is fixed. Determine horizontal and vertical displacement at free end C due to full udl of intensity 4 kN/m acting over BC. E= 25000 MPa and cross section of all members is 300x300 sqmm.",
    "solution": sol_25_1b
})

# 3. 2025-Q2a
sol_25_2a = (
    format_row(1, "Truss Configuration & Member Forces ($P$ and $k$)", [
        {"content": "<strong>Truss Geometry (Figure-2a):</strong> Cantilever pin-jointed truss supporting vertical load $40\\text{ kN}$ at joint $A$. Member cross-sectional area $A = 120\\text{ mm}^2$, $E = 200\\text{ kN/mm}^2$. Span panel length $= 4\\text{ m}$, vertical depth $= 4\\text{ m}$."},
        {"content": "<strong>Member Forces ($P$-forces) due to $40\\text{ kN}$ at $A$:</strong> By method of joints:<br>&bull; Top horizontal member: $P_1 = +40\\text{ kN}$ (tension).<br>&bull; Bottom horizontal member: $P_2 = -40\\text{ kN}$ (compression).<br>&bull; Diagonal member: length $L_d = \\sqrt{4^2 + 4^2} = 4\\sqrt{2} = 5.657\\text{ m}$, $P_d = -40\\sqrt{2} = -56.57\\text{ kN}$ (compression).<br>&bull; Vertical members: $P_v = 0$ or $+40\\text{ kN}$."},
        {"content": "<strong>Virtual Unit Load ($k$-forces):</strong> Apply unit downward load $1\\text{ kN}$ at joint $A$. The $k$-forces are exactly $\\frac{1}{40}$ of the $P$-forces ($k_i = P_i / 40$)."}
    ]) +
    format_row(2, "Summation of $\\sum \\frac{P k L}{AE}$", [
        {"content": "<strong>Deflection Evaluation:</strong><br>$$\\Delta_A = \\sum \\frac{P_i k_i L_i}{A E} = \\frac{1}{A E} \\sum \\frac{P_i^2 L_i}{40}$$<br>&bull; $A E = 120\\text{ mm}^2 \\times 200\\text{ kN/mm}^2 = 24000\\text{ kN}$.<br>&bull; Member 1 (top): $\\frac{(40)(1)(4000)}{24000} = 6.67\\text{ mm}$.<br>&bull; Member 2 (bottom): $\\frac{(-40)(-1)(4000)}{24000} = 6.67\\text{ mm}$.<br>&bull; Member 3 (diagonal): $\\frac{(-40\\sqrt{2})(-\\sqrt{2})(4000\\sqrt{2})}{24000} = \\frac{80 \\times 5657}{24000} = 18.86\\text{ mm}$.<br>&bull; Total Vertical Deflection: $\\Delta_A = 6.67 + 6.67 + 18.86 = 32.20\\text{ mm}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Vertical Displacement at joint $A = 32.20\\text{ mm}$ (downward)</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q2a",
    "year": "2025",
    "q_no": "Q.2 (a)",
    "unit": 2,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "cluster_id": "sa1_truss_deflection_strain_energy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Calculate vertical displacement at A of a truss shown in Figure-2a below. The cross section of all members is 120 mm2. Take E = 200 kN/mm2.",
    "solution": sol_25_2a
})

# 4. 2025-Q2b
sol_25_2b = (
    format_row(1, "Propped Cantilever System (Figure-2b)", [
        {"content": "<strong>Geometry & Loading:</strong> Beam fixed at $A$, propped at remote end $B$. Total span $L = 3 + 2.5 = 5.5\\text{ m}$. Point load $W = 60\\text{ kN}$ at distance $a = 3\\text{ m}$ from fixed end $A$ ($b = 2.5\\text{ m}$ from prop $B$). Flexural rigidity $EI$ constant."},
        {"content": "<strong>Primary Structure Deflection:</strong> Choose prop reaction $R_B$ as redundant.<br>&bull; Downward deflection at prop $B$ due to load $W$ at distance $a = 3\\text{ m}$:<br>$$\\Delta_B = \\frac{W a^2}{6EI} (3L - a) = \\frac{60 \\times (3)^2}{6EI} [3(5.5) - 3] = \\frac{540}{6EI} [16.5 - 3] = \\frac{90 \\times 13.5}{EI} = \\frac{1215}{EI}\\text{ m}$$"}
    ]) +
    format_row(2, "Compatibility Resolution & Support Reactions", [
        {"content": "<strong>Upward Deflection due to Prop Reaction $R_B$:</strong><br>$$\\delta_{BB} = \\frac{R_B L^3}{3EI} = \\frac{R_B (5.5)^3}{3EI} = \\frac{166.375 R_B}{3EI} = \\frac{55.458 R_B}{EI}\\text{ m}$$"},
        {"content": "<strong>Compatibility Condition at Unyielding Prop:</strong><br>$$\\Delta_B - \\delta_{BB} = 0 \\implies R_B = \\frac{1215}{55.458} = 21.91\\text{ kN}$$"},
        {"content": "<strong>Fixed End Reactions at $A$:</strong><br>&bull; Vertical reaction: $R_A = 60 - 21.91 = 38.09\\text{ kN}$.<br>&bull; Fixed end moment: $M_A = 60(3) - 21.91(5.5) = 180 - 120.51 = 59.49\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Bending Moment under load: $M_W = R_B \\times 2.5\\text{ m} = 21.91 \\times 2.5 = 54.78\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$R_B = 21.91\\text{ kN}, R_A = 38.09\\text{ kN}, M_A = 59.49\\text{ kN}\\cdot\\text{m}$; Max Sagging $M = 54.78\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q2b",
    "year": "2025",
    "q_no": "Q.2 (b)",
    "unit": 2,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "cluster_id": "sa1_consistent_deformation_beams_frames",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyse a propped cantilever beam of uniform flexural stiffness is propped at remote end as shown in Figure-2b using Consistent deformation/least work method. E and I are constant.",
    "solution": sol_25_2b
})

# 5. 2025-Q3a
sol_25_3a = (
    format_row(1, "Castigliano's First Theorem", [
        {"content": "<strong>Theorem Statement:</strong> In an elastic structure at constant temperature, the first partial derivative of total internal strain energy ($U$) with respect to any joint displacement component ($\\Delta_i$) gives the generalized external force ($P_i$) acting at that joint along that displacement direction:<br>$$\\frac{\\partial U}{\\partial \\Delta_i} = P_i$$"}
    ]) +
    format_row(2, "Castigliano's Second Theorem (Theorem of Least Work)", [
        {"content": "<strong>Theorem Statement:</strong> The first partial derivative of total strain energy ($U$) with respect to any external generalized load ($P_i$) gives the displacement component ($\\Delta_i$) at the point of application of load in the direction of load:<br>$$\\frac{\\partial U}{\\partial P_i} = \\Delta_i$$"},
        {"content": "<strong>Indeterminate Structures (Principle of Least Work):</strong> If $R$ is a redundant reaction at an unyielding support (where displacement $\\Delta_R = 0$):<br>$$\\frac{\\partial U}{\\partial R} = 0$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">First Theorem: $\\frac{\\partial U}{\\partial \\Delta_i} = P_i$; Second Theorem: $\\frac{\\partial U}{\\partial P_i} = \\Delta_i$; Least Work: $\\frac{\\partial U}{\\partial R} = 0$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q3a",
    "year": "2025",
    "q_no": "Q.3 (a)",
    "unit": 2,
    "unit_name": "",
    "marks": 3,
    "type": "Theory",
    "co": "CO2",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    "cluster_id": "sa1_strain_energy_least_work",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Explain \"Castigliano's Theorems\" in short.",
    "solution": sol_25_3a
})

# 6. 2025-Q3b
sol_25_3b = (
    format_row(1, "Continuous Beam Spans & Loadings (Figure-03)", [
        {"content": "<strong>Geometry of Spans:</strong> Continuous beam over 3 spans $AB, BC, CD$.<br>&bull; Span $AB = 4\\text{ m}$ ($2\\text{ m} + 2\\text{ m}$) carrying point load $100\\text{ kN}$ at midspan.<br>&bull; Span $BC = 4\\text{ m}$ carrying UDL $12\\text{ kN/m}$ over full span.<br>&bull; Span $CD = 4\\text{ m}$ ($2\\text{ m} + 2\\text{ m}$) carrying point load $40\\text{ kN}$ at midspan.<br>&bull; Simply supported outer ends: $M_A = 0, M_D = 0$."},
        {"content": "<strong>Loading Terms:</strong><br>&bull; Span $AB$ (central point load $100\\text{ kN}$): $\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{3 W_1 L_1^2}{8} = \\frac{3(100)(4)^2}{8} = 600\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $BC$ (full UDL $12\\text{ kN/m}$): $\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = \\frac{12(4)^3}{4} = 192\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $CD$ (central point load $40\\text{ kN}$): $\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{3 W_3 L_3^2}{8} = \\frac{3(40)(4)^2}{8} = 240\\text{ kN}\\cdot\\text{m}^2$."}
    ]) +
    format_row(2, "Three Moment Equations & Bending Moments", [
        {"content": "<strong>Equation for Spans $AB$ and $BC$:</strong><br>$$M_A(4) + 2M_B(4 + 4) + M_C(4) + 600 + 192 = 0$$<br>$$16 M_B + 4 M_C = -792 \\implies 4 M_B + M_C = -198 \\quad \\text{--- (1)}$$"},
        {"content": "<strong>Equation for Spans $BC$ and $CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 192 + 240 = 0$$<br>$$4 M_B + 16 M_C = -432 \\implies M_B + 4 M_C = -108 \\quad \\text{--- (2)}$$"},
        {"content": "<strong>Simultaneous Resolution:</strong><br>&bull; Multiply (2) by 4: $4 M_B + 16 M_C = -432$. Subtract (1): $15 M_C = -234 \\implies M_C = -15.6\\text{ kN}\\cdot\\text{m}$.<br>&bull; $4 M_B = -198 - (-15.6) = -182.4 \\implies M_B = -45.6\\text{ kN}\\cdot\\text{m}$.<br>&bull; Midspan free moments: Span $AB$: $M_{0,AB} = \\frac{100(4)}{4} = 100\\text{ kN}\\cdot\\text{m}$; Span $BC$: $M_{0,BC} = \\frac{12(4)^2}{8} = 24\\text{ kN}\\cdot\\text{m}$; Span $CD$: $M_{0,CD} = \\frac{40(4)}{4} = 40\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net midspan moments: Span $AB$: $M = 100 - \\frac{45.6}{2} = 77.2\\text{ kN}\\cdot\\text{m}$; Span $CD$: $M = 40 - \\frac{15.6}{2} = 32.2\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$M_A = 0, M_B = -45.6\\text{ kN}\\cdot\\text{m}, M_C = -15.6\\text{ kN}\\cdot\\text{m}, M_D = 0$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q3b",
    "year": "2025",
    "q_no": "Q.3 (b)",
    "unit": 3,
    "unit_name": "",
    "marks": 11,
    "type": "Numerical",
    "co": "CO3",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Clapeyron's Three Moment Equation for Continuous Beams",
    "cluster_id": "sa1_three_moment_equation",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyze the continuous beam shown in Figure-03 using \"Three Moment Theorem\". Draw SFD and BMD on tension side indicating the values at prominent points with points of contra flexure.",
    "solution": sol_25_3b
})

# 7. 2025-Q4a
sol_25_4a = (
    format_row(1, "Truss Geometry & Determinacy Verification", [
        {"content": "<strong>Truss Details (Figure-4):</strong> Plane cantilever / Warren truss supporting joint load $20\\text{ kN}$. Identical member cross-sectional area $A$ and material $E$. Members form equilateral/isosceles triangles of length $L = 4\\text{ m}$."},
        {"content": "<strong>Static Indeterminacy:</strong> $D_s = m + r - 2j = 6 + 4 - 2(5) = 0$ (statically determinate)."}
    ]) +
    format_row(2, "Joint Equilibrium & Member Forces", [
        {"content": "<strong>Forces in Members:</strong><br>&bull; Resolving at loaded joint: Vertical equilibrium $\\sum V = 0 \\implies F_1 \\sin 60^\\circ = 20 \\implies F_1 = \\frac{20}{\\sqrt{3}/2} = 23.09\\text{ kN}$ (tension).<br>&bull; Horizontal member: $F_2 = 23.09 \\cos 60^\\circ = 11.55\\text{ kN}$ (compression).<br>&bull; Continuing through joints yields all member forces in terms of given geometry.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Diagonal members $= \\pm 23.09\\text{ kN}$, Chord members $= \\pm 11.55\\text{ kN}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q4a",
    "year": "2025",
    "q_no": "Q.4 (a)",
    "unit": 2,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "cluster_id": "sa1_truss_deflection_strain_energy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Determine the forces in the members of the truss shown in Figure-4 (see next page). The cross-sectional area of members is same for all member.",
    "solution": sol_25_4a
})

# 8. 2025-Q4b
sol_25_4b = (
    format_row(1, "Portal Frame Support Conditions & Static Indeterminacy", [
        {"content": "<strong>Frame Parameters:</strong> Single bay, single storied rectangular portal frame. Column height $h = 4\\text{ m}$, beam length $L = 3\\text{ m}$. Left column fixed at bottom $A$ ($r_A = 3$), right column on roller support at bottom $D$ ($r_D = 1$, allowing free horizontal movement). $E, I$ constant. Loading: full UDL $w = 10\\text{ kN/m}$ on beam $BC$."},
        {"content": "<strong>Degree of Indeterminacy:</strong> $r = 3 + 1 = 4$ support reactions. Equilibrium equations $= 3$. $D_s = 4 - 3 = 1$ (only 1 redundant)."},
        {"content": "<strong>Redundant Selection:</strong> Choose vertical roller reaction $R_D$ at support $D$ as redundant. Primary structure is a cantilever frame fixed at $A$ with $BC$ and $CD$ cantilevered."}
    ]) +
    format_row(2, "Strain Energy Integration & Least Work", [
        {"content": "<strong>Strain Energy in Members:</strong><br>&bull; Member $CD$ ($0 \\le y \\le 4$): Since $D$ is on a roller with no horizontal reaction, $M(y) = 0$.<br>&bull; Member $BC$ ($0 \\le x \\le 3$, from $C$): $M(x) = R_D \\cdot x - \\frac{w x^2}{2}$.<br>&bull; Member $AB$ ($0 \\le y \\le 4$, from $B$): $M(y) = R_D(3) - \\frac{w(3)^2}{2} = 3 R_D - 45$ (constant along column $AB$)."},
        {"content": "<strong>Application of Least Work:</strong><br>$$\\frac{\\partial U}{\\partial R_D} = \\frac{1}{EI} \\int_0^3 \\left(R_D x - 5 x^2\\right) x \\, dx + \\frac{1}{EI} \\int_0^4 (3 R_D - 45)(3) \\, dy = 0$$<br>$$\\left[ R_D \\frac{x^3}{3} - 5 \\frac{x^4}{4} \\right]_0^3 + 12(3 R_D - 45) = 0$$<br>$$(9 R_D - 101.25) + (36 R_D - 540) = 0 \\implies 45 R_D = 641.25 \\implies R_D = 14.25\\text{ kN}$$"},
        {"content": "<strong>Reactions & Moments:</strong><br>&bull; Left vertical reaction: $R_A = 10(3) - 14.25 = 15.75\\text{ kN}$.<br>&bull; Fixed base moment: $M_A = 3 R_D - 45 = 3(14.25) - 45 = 42.75 - 45 = -2.25\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Maximum Sagging Moment in Beam: $V_x = 15.75 - 10x = 0 \\implies x = 1.575\\text{ m}$. $M_{\\max} = 15.75(1.575) - 5(1.575)^2 - 2.25 = 10.15\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$R_D = 14.25\\text{ kN}, R_A = 15.75\\text{ kN}, M_A = 2.25\\text{ kN}\\cdot\\text{m}$; Max Sagging $M = 10.15\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q4b",
    "year": "2025",
    "q_no": "Q.4 (b)",
    "unit": 2,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    "cluster_id": "sa1_strain_energy_least_work",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyse a single bay and single storied rectangular portal with E and I constant. The column height and beam length are 4m and 3m respectively. The left column is fixed at bottom and right column is resting on roller support at bottom causing free horizontal movement. The beam is subjected to full udl of 10 kN/m over its full span.",
    "solution": sol_25_4b
})

# 9. 2025-Q5a
sol_25_5a = (
    format_row(1, "Compound Girder Geometry & Influence Line Construction", [
        {"content": "<strong>Girder System (Figure-5a):</strong> Continuous girder $ADBC$ over supports $A, B, C$. Center of span $AB$ is point $D$. Span $AB = 8\\text{ m}$ (so $D$ is at $4\\text{ m}$), overhang or span $BC = 6\\text{ m}$. Moving UDL of $10\\text{ kN/m}$, length $20\\text{ m}$."},
        {"content": "<strong>Influence Line for Reaction $R_B$:</strong> Applying Müller-Breslau principle by releasing support $B$ and imposing unit upward displacement $\\Delta_B = 1$:<br>&bull; Support $A$: ordinate $= 0$. Support $B$: ordinate $= +1.0$. Support $C$: ordinate $= 0$ (if supported) or linear extrapolation."}
    ]) +
    format_row(2, "Maximum Bending Moment & Shear Force at $D$", [
        {"content": "<strong>ILD for Bending Moment at Center of $AB$ ($D$):</strong><br>&bull; Peak positive ordinate when unit load is at $D$: $y_D = \\frac{a b}{L} = \\frac{4 \\times 4}{8} = 2.0\\text{ m}$.<br>&bull; Negative loop over adjacent span $BC$: minimum ordinate at $C$ is $-\\frac{4}{8} \\times 6 = -3.0\\text{ m}$."},
        {"content": "<strong>Maximum BM at $D$:</strong> Place the $20\\text{ m}$ UDL ($w = 10\\text{ kN/m}$) to fully cover the positive triangle over span $AB$ ($8\\text{ m}$):<br>$$M_{D,\\max} = w \\times (\\text{Area of positive ILD}) = 10 \\times \\left(\\frac{1}{2} \\times 8 \\times 2.0\\right) = 10 \\times 8.0 = 80.0\\text{ kN}\\cdot\\text{m}$$"},
        {"content": "<strong>Maximum Shear Force at $D$:</strong><br>&bull; Positive ILD ordinate just to the left of $D$ is $+0.5$. Area of positive triangle $= \\frac{1}{2}(4)(0.5) = 1.0\\text{ m}$.<br>&bull; Max positive shear: $V_{D,\\max} = 10 \\times 1.0 = 10.0\\text{ kN}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$M_{D,\\max} = 80.0\\text{ kN}\\cdot\\text{m}$; Max Shear $V_{D} = 10.0\\text{ kN}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q5a",
    "year": "2025",
    "q_no": "Q.5 (a)",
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
    "question": "Draw influence line diagram for reaction at support B, and BM, SF at centre of AB i.e. D of an continuous girder ADBC as shown in Figure-5a. A udl of 10 kN/m intensity and 20m length is moving on the girder. Calculate maximum BM, SF at D.",
    "solution": sol_25_5a
})

# 10. 2025-Q5b
sol_25_5b = (
    format_row(1, "Derivation of Maximum Bending Moment Condition", [
        {"content": "<strong>Setup:</strong> Simply supported beam $AB$ of span $L$. Target section $X$ is at distance $x$ from left support $A$ (and $L - x$ from right support $B$). Moving UDL of intensity $w$ and length $a$ ($a < L$). Let $x_1$ be the portion of load to the left of $X$ and $x_2 = a - x_1$ to the right."},
        {"content": "<strong>Influence Line Diagram for $M_X$:</strong><br>&bull; Triangular shape with apex at $X$: ordinate $y_X = \\frac{x(L - x)}{L}$.<br>&bull; Left slope: $S_1 = \\frac{L - x}{L}$. Right slope: $S_2 = \\frac{x}{L}$."},
        {"content": "<strong>Total Moment Expression:</strong> Area of trapezoid under the load multiplied by $w$:<br>$$M_X = w \\left[ \\frac{1}{2} (y_1 + y_X) x_1 + \\frac{1}{2} (y_2 + y_X) x_2 \\right]$$"}
    ]) +
    format_row(2, "Maximization by Differentiation", [
        {"content": "<strong>Derivative with respect to position:</strong> Shifting the load forward by $dx'$ produces a change in bending moment:<br>$$dM_X = w (y_2 - y_1) dx'$$<br>For maximum bending moment, $\\frac{dM_X}{dx'} = 0 \\implies y_1 = y_2$."},
        {"content": "<strong>Equating ILD Ordinates:</strong><br>$$y_1 = x_1 \\cdot \\frac{L - x}{L}, \\qquad y_2 = (a - x_1) \\cdot \\frac{x}{L}$$<br>$$x_1 \\cdot \\frac{L - x}{L} = (a - x_1) \\cdot \\frac{x}{L} \\implies x_1 (L - x) = (a - x_1) x$$<br>$$x_1 L - x_1 x = a x - x_1 x \\implies x_1 L = a x \\implies \\frac{x_1}{a} = \\frac{x}{L}$$"},
        {"content": "<strong>Conclusion:</strong> The maximum bending moment at a section occurs when the load is divided by the section in the same ratio as the section divides the span.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Condition: $\\frac{x_1}{a} = \\frac{x}{L}$ (or $\\frac{x_1}{x} = \\frac{a - x_1}{L - x}$)</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q5b",
    "year": "2025",
    "q_no": "Q.5 (b)",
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
    "question": "A simply supported beam AB of span \"L\" is subjected to a \"a\" distance long moving udl of intensity \"w\". Derive condition to obtain maximum BM at a section X, at distance \"x\" from left support \"A\".",
    "solution": sol_25_5b
})

# 11. 2025-Q6a
sol_25_6a = (
    format_row(1, "Arch Profile & Uniformly Varying Load (UVL)", [
        {"content": "<strong>Arch Geometry:</strong> Span $L = 20\\text{ m}$, central rise $r = 5\\text{ m}$. Parabolic profile: $y = \\frac{4r}{L^2} x (L - x) = \\frac{4(5)}{(20)^2} x(20 - x) = \\frac{x(20 - x)}{20}$."},
        {"content": "<strong>Loading:</strong> Uniformly varying load symmetrical about crown: intensity $w_0 = 15\\text{ kN/m}$ at abutments $A$ and $B$, decreasing linearly to $0\\text{ kN/m}$ at crown $C$ ($x = 10\\text{ m}$).<br>&bull; Total load on each half: $W_{\\text{half}} = \\frac{1}{2} \\times 10 \\times 15 = 75\\text{ kN}$.<br>&bull; Total load on arch: $W = 150\\text{ kN}$. Centroid of triangular load on left half is at $\\frac{10}{3} = 3.33\\text{ m}$ from left abutment $A$."},
        {"content": "<strong>Vertical Reactions:</strong> By symmetry: $V_A = V_B = \\frac{150}{2} = 75\\text{ kN}$."}
    ]) +
    format_row(2, "Horizontal Thrust & Maximum Bending Moment", [
        {"content": "<strong>Horizontal Reaction Thrust ($H$):</strong> Take moment of left half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(10) - H(r) - W_{\\text{half}} \\left(10 - \\frac{10}{3}\\right) = 0$$<br>$$75(10) - H(5) - 75 \\left(\\frac{20}{3}\\right) = 0 \\implies 750 - 5H - 500 = 0$$<br>$$5 H = 250 \\implies H = 50.0\\text{ kN}$$"},
        {"content": "<strong>Bending Moment Equation ($0 \\le x \\le 10\\text{ m}$):</strong><br>&bull; Load intensity at $x$: $w(x) = 15 \\left(1 - \\frac{x}{10}\\right)$.<br>&bull; Load to left of $x$: $W_x = 15 x - 0.75 x^2$, with centroid at $\\bar{x}$.<br>&bull; $M(x) = V_A x - \\left[15 \\frac{x^2}{2} - \\frac{1.5 x^3}{6}\\right] - H y = 75 x - 7.5 x^2 + 0.25 x^3 - 50 \\left(x - \\frac{x^2}{20}\\right) = 25 x - 5 x^2 + 0.25 x^3$."},
        {"content": "<strong>Section for Maximum BM:</strong> $\\frac{dM}{dx} = 25 - 10 x + 0.75 x^2 = 0$. Solving quadratic gives $x = 3.10\\text{ m}$ from support.<br>&bull; Maximum Bending Moment: $M_{\\max} = 25(3.10) - 5(3.10)^2 + 0.25(3.10)^3 = 77.5 - 48.05 + 7.45 = +36.9\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$V_A = V_B = 75\\text{ kN}, H = 50\\text{ kN}$; Max BM $M = +36.9\\text{ kN}\\cdot\\text{m}$ at $x = 3.10\\text{ m}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q6a",
    "year": "2025",
    "q_no": "Q.6 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "cluster_id": "sa1_three_hinged_parabolic_arches",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A three-hinged parabolic arch of span 20 m and rise 5 m carries a uniformly varying loading whose intensity from 15 kN/m at each abutment to zero at the crown. Find the reactions at the supports and maximum bending moment and section it occurs.",
    "solution": sol_25_6a
})

# 12. 2025-Q6b
sol_25_6b = (
    format_row(1, "Arch Profile & Influence Line for Horizontal Thrust", [
        {"content": "<strong>Arch Geometry:</strong> Span $L = 40\\text{ m}$, rise $r = 8\\text{ m}$. Parabolic equation: $y = \\frac{4(8)}{(40)^2} x(40 - x) = \\frac{x(40 - x)}{50}$."},
        {"content": "<strong>Section Parameters ($x = 15\\text{ m}$):</strong><br>&bull; Vertical ordinate: $y = \\frac{15(25)}{50} = 7.50\\text{ m}$.<br>&bull; Slope of arch: $\\tan\\theta = \\frac{40 - 2(15)}{50} = 0.20 \\implies \\theta = 11.31^\\circ$, $\\cos\\theta = 0.9806, \\sin\\theta = 0.1961$."},
        {"content": "<strong>(i) ILD for Horizontal Thrust ($H$):</strong> Peak value at crown ($z = 20\\text{ m}$): $y_{H,\\max} = \\frac{L}{4r} = \\frac{40}{4(8)} = 1.25$."}
    ]) +
    format_row(2, "Influence Lines for BM, Normal Thrust & Radial Shear", [
        {"content": "<strong>(ii) ILD for Bending Moment ($M_{15}$):</strong> Peak positive ordinate under load at $15\\text{ m}$:<br>$$M_{15} = \\frac{15(25)}{40} - (0.9375)(7.50) = 9.375 - 7.031 = +2.344\\text{ m}$$"},
        {"content": "<strong>(iii) Normal Thrust ($N_{15}$) & (iv) Radial Shear ($S_{15}$):</strong><br>&bull; $N_{15} = H \\cos\\theta + V_{15} \\sin\\theta = 0.9806 H + 0.1961 V_{15}$. Peak $= 1.226$.<br>&bull; $S_{15} = V_{15} \\cos\\theta - H \\sin\\theta = 0.9806 V_{15} - 0.1961 H$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H_{\\max} = 1.25$; Peak BM $= +2.344\\text{ m}$; Normal Thrust $= 1.226$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q6b",
    "year": "2025",
    "q_no": "Q.6 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "cluster_id": "sa1_three_hinged_parabolic_arches",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A three-hinged parabolic arch has span of 40 metres and a rise of 8 metres. Draw the ILD for (i) Horizontal thrust (ii) B.M. at a section 15 m from the left end (iii) Normal thrust at above section (iv) Radial shear at above section.",
    "solution": sol_25_6b
})

# 13. 2025-Q7a
sol_25_7a = (
    format_row(1, "General Cable Theorem Statement", [
        {"content": "<strong>Statement:</strong> At any point on a flexible cable suspended between two supports and carrying vertical loads, the product of the horizontal component of cable tension ($H$) and the vertical dip ($y$) at that point is identically equal to the bending moment ($M_x$) at the corresponding section of a simply supported imaginary beam having the same span and carrying the identical vertical loading system:<br>$$H \\cdot y = M_x \\quad \\iff \\quad y = \\frac{M_x}{H}$$"}
    ]) +
    format_row(2, "Engineering Proof & Physical Implications", [
        {"content": "<strong>Proof:</strong> Consider free body of cable from left support to section $x$. Since a cable is completely flexible, it cannot resist bending moment ($M = 0$ everywhere along the cable):<br>$$\\sum M_x = 0 \\implies V_A \\cdot x - \\sum W_i (x - x_i) - H \\cdot y = 0$$<br>Recognizing that $V_A \\cdot x - \\sum W_i (x - x_i) = M_x$ (the simply supported beam bending moment):<br>$$M_x - H \\cdot y = 0 \\implies H \\cdot y = M_x$$"},
        {"content": "<strong>Significance:</strong> A flexible cable automatically assumes the exact shape of the inverted bending moment diagram (funicular polygon) of the applied loads.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H \\cdot y = M_x$ (Cable dip is proportional to simply supported beam moment)</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q7a",
    "year": "2025",
    "q_no": "Q.7 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 4,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "General Cable Theorem & Mechanics of Flexible Cables",
    "cluster_id": "sa1_general_cable_theorem_behavior",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "Write notes on General cable Theorem.",
    "solution": sol_25_7a
})

# 14. 2025-Q7b
sol_25_7b = (
    format_row(1, "Bridge Data & Cable Horizontal Tension", [
        {"content": "<strong>Bridge Configuration:</strong> Span $L = 100\\text{ m}$, central dip $h = 10\\text{ m}$. Three-hinged stiffening girder subjected to UDL over left half span: $w = 3\\text{ kN/m}$ from $x = 0$ to $x = 50\\text{ m}$."},
        {"content": "<strong>Horizontal Tension ($H$):</strong> Take moment about central crown hinge $C$ of girder ($M_C = 0$):<br>&bull; Simply supported beam moment at center $C$ due to left half UDL:<br>$$V_{0,A} = \\frac{w(L/2)(3L/4)}{L} = \\frac{3(50)(75)}{100} = 112.5\\text{ kN}$$<br>$$M_{0,C} = V_{0,A}(50) - 3(50)(25) = 112.5(50) - 3750 = 5625 - 3750 = 1875\\text{ kN}\\cdot\\text{m}$$<br>&bull; Horizontal thrust in cable: $H = \\frac{M_{0,C}}{h} = \\frac{1875}{10} = 187.5\\text{ kN}$."},
        {"content": "<strong>Uniform Upward Tension in Suspenders:</strong><br>$$q = \\frac{8 H h}{L^2} = \\frac{8(187.5)(10)}{(100)^2} = \\frac{15000}{10000} = 1.50\\text{ kN/m}$$"}
    ]) +
    format_row(2, "Bending Moment & Shear Force at $x = 25\\text{ m}$", [
        {"content": "<strong>Dip of Cable at $x = 25\\text{ m}$:</strong><br>$$y = \\frac{4h}{L^2} x (L - x) = \\frac{4(10)}{(100)^2} (25)(75) = \\frac{40 \\times 1875}{10000} = 7.50\\text{ m}$$"},
        {"content": "<strong>Bending Moment at $x = 25\\text{ m}$:</strong><br>&bull; Simply supported beam moment: $M_0 = V_{0,A}(25) - \\frac{3(25)^2}{2} = 112.5(25) - 937.5 = 2812.5 - 937.5 = 1875\\text{ kN}\\cdot\\text{m}$.<br>&bull; Cable thrust relief: $H \\cdot y = 187.5 \\times 7.50 = 1406.25\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net Girder BM: $M = M_0 - H y = 1875 - 1406.25 = +468.75\\text{ kN}\\cdot\\text{m}$ (sagging)."},
        {"content": "<strong>Shear Force at $x = 25\\text{ m}$:</strong><br>&bull; Net downward load on left half $= w - q = 3.0 - 1.5 = 1.5\\text{ kN/m}$.<br>&bull; Girder end shear: $V_A = \\frac{1.5(50)(75)}{100} = 56.25\\text{ kN}$.<br>&bull; Net Shear at $25\\text{ m}$: $V = 56.25 - 1.5(25) = 56.25 - 37.5 = +18.75\\text{ kN}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H = 187.5\\text{ kN}, q = 1.5\\text{ kN/m}$; At $25\\text{ m}$: $M = 468.75\\text{ kN}\\cdot\\text{m}, V = 18.75\\text{ kN}$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q7b",
    "year": "2025",
    "q_no": "Q.7 (b)",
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
    "question": "The three hinged stiffening girder of a suspension bridge of 100m span is subjected to udl over left half span of intensity 3 kN/m. Determine BM and SF in the section at distance 25m from left. Also determine tension in cable and suspenders. The central dip is 10m.",
    "solution": sol_25_7b
})

# 15. 2025-Q8a
sol_25_8a = (
    format_row(1, "Geometry of Cable with Supports at Unequal Levels", [
        {"content": "<strong>Given Support Data:</strong><br>&bull; Horizontal distance between $A$ and lower support $B$: $L = 20\\text{ m}$.<br>&bull; Vertical difference between supports: $h_A - h_B = 3\\text{ m}$.<br>&bull; Dip from lower support $B$ to lowest point $C$: $h_2 = 2\\text{ m}$.<br>&bull; Dip from higher support $A$ to lowest point $C$: $h_1 = h_2 + 3 = 2 + 3 = 5\\text{ m}$.<br>&bull; Distributed load: $w = 2\\text{ kN/m}$ on horizontal projection."},
        {"content": "<strong>Position of Lowest Point $C$ ($l_1, l_2$):</strong><br>$$l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{20 \\sqrt{5}}{\\sqrt{5} + \\sqrt{2}} = \\frac{20(2.236)}{2.236 + 1.414} = \\frac{44.72}{3.650} = 12.25\\text{ m}$$<br>$$l_2 = 20 - 12.25 = 7.75\\text{ m}$$"}
    ]) +
    format_row(2, "Cable Tensions & Inclination Angles", [
        {"content": "<strong>Horizontal Tension Component ($H$):</strong><br>$$H = \\frac{w l_1^2}{2 h_1} = \\frac{2 (12.25)^2}{2(5)} = \\frac{150.06}{5} = 30.01\\text{ kN}$$<br>(Check with $B$: $H = \\frac{2(7.75)^2}{2(2)} = 30.03\\text{ kN}$, perfectly consistent)."},
        {"content": "<strong>Maximum Tension in Cable ($T_{\\max}$):</strong> Occurs at higher support $A$:<br>&bull; Vertical reaction at $A$: $V_A = w l_1 = 2 \\times 12.25 = 24.50\\text{ kN}$.<br>&bull; $T_{\\max} = \\sqrt{H^2 + V_A^2} = \\sqrt{(30.01)^2 + (24.50)^2} = \\sqrt{900.6 + 600.25} = \\sqrt{1500.85} = 38.74\\text{ kN}$."},
        {"content": "<strong>Cable Angles at Ends:</strong><br>&bull; At support $A$: $\\tan\\theta_A = \\frac{V_A}{H} = \\frac{24.50}{30.01} = 0.8164 \\implies \\theta_A = 39.23^\\circ$.<br>&bull; At support $B$: $V_B = w l_2 = 2 \\times 7.75 = 15.50\\text{ kN} \\implies \\tan\\theta_B = \\frac{15.50}{30.01} = 0.5165 \\implies \\theta_B = 27.32^\\circ$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$T_{\\max} = 38.74\\text{ kN}$; Angles: $\\theta_A = 39.23^\\circ, \\theta_B = 27.32^\\circ$</span>", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q8a",
    "year": "2025",
    "q_no": "Q.8 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 8,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Cables Supported at Different Elevations",
    "cluster_id": "sa1_cable_supports_different_levels",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "A cable is suspended at ends A and B at different level, carrying udl 2 kN/m over its full span. The horizontal and vertical distances between A and lower support B are 20m and 3m. The vertical distance between bottom point C of cable and B is 2m. Calculate maximum force in cable and angle of cable at ends.",
    "solution": sol_25_8a
})

# 16. 2025-Q8b
sol_25_8b = (
    format_row(1, "Pulley and Saddle in Suspension Bridge", [
        {"content": "<strong>(i) Guide Pulley Support:</strong> Tension is constant on both sides of tower ($T_1 = T_2 = T$). If anchor cable angle $\\theta_2$ differs from main cable angle $\\theta_1$, an unbalanced horizontal force $H_{\\text{tower}} = T(\\cos\\theta_1 - \\cos\\theta_2)$ acts at tower top, generating heavy overturning moments in the pier."},
        {"content": "<strong>Saddle on Rollers:</strong> Rollers allow horizontal movement until horizontal tensions balance ($H_1 = H_2 = H$). Hence $H_{\\text{tower}} = 0$, eliminating bending moments and transmitting pure axial vertical compressive force $V_{\\text{pier}} = H(\\tan\\theta_1 + \\tan\\theta_2)$ to the tower pier."}
    ]) +
    format_row(2, "Lack of Fit and Temperature Stresses in Cables", [
        {"content": "<strong>(ii) Lack of Fit & Support Movement:</strong> If an indeterminate member is fabricated with initial error $\\Delta L$ or a support sinks by $\\delta$, initial internal prestresses are locked in according to $\\sum \\frac{P k L}{AE} + \\sum k \\cdot \\Delta L = 0$."},
        {"content": "<strong>(iii) Temperature Stresses in Cables:</strong> Expansion of cable steel increases dip $\\Delta h = \\frac{3L}{16h} \\alpha \\cdot T \\cdot S$, relieving horizontal tension $\\Delta H = -H \\frac{\\Delta h}{h}$.", "final": True}
    ])
)

questions_2025.append({
    "id": "2025-Q8b",
    "year": "2025",
    "q_no": "Q.8 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 6,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Pulley and Saddle Supports for Suspension Bridge Towers",
    "cluster_id": "sa1_pulley_saddle_anchor_cables",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "Write notes on any two: i. Pully and Saddle in suspension bridge ii. Lack of fit and support movement iii. Temparature stresses in cables",
    "solution": sol_25_8b
})
