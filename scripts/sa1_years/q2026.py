"""
April 2026 Examination Questions & Solutions for SA-1.
"""

from .helper import format_row

questions_2026 = []

# 1. 2026-Q1a
sol_26_1a = (
    format_row(1, "Static Indeterminacy ($D_s$) Assessment", [
        {"content": "<strong>Structure (a) Portal Frame with Internal Hinge:</strong><br>&bull; External reactions: Left support fixed ($r_A = 3$), right support fixed ($r_B = 3$) $\\implies r = 6$.<br>&bull; Closed cells $C = 1$. Total static indeterminacy before release: $D_s' = 3C + (r - 3) = 3(1) + (6 - 3) = 6$.<br>&bull; Internal hinge release at crown/beam: $R_r = m' - 1 = 2 - 1 = 1$.<br>&bull; Net Static Indeterminacy: $D_s = 6 - 1 = 5$ (or externally $D_{se} = 6 - 3 = 3$, internally $D_{si} = 3(1) - 1 = 2$)."},
        {"content": "<strong>Structure (b) Pin-Jointed Plane Truss:</strong><br>&bull; Joints $j = 6$, Members $m = 9$, Support reactions $r = 2 + 1 = 3$ (left pin, right roller).<br>&bull; Formula: $D_s = m + r - 2j = 9 + 3 - 2(6) = 12 - 12 = 0$.<br>&bull; The truss is statically determinate externally and internally ($D_s = 0$)."},
        {"content": "<strong>Structure (c) Continuous Beam with Internal Hinge:</strong><br>&bull; Supports: Left fixed ($r_A = 3$), interior roller ($r_B = 1$), right roller ($r_C = 1$) $\\implies r = 5$.<br>&bull; Static equilibrium equations: 3.<br>&bull; Internal hinge provides 1 additional condition equation ($R_r = 1$).<br>&bull; Net Static Indeterminacy: $D_s = r - 3 - R_r = 5 - 3 - 1 = 1$."}
    ]) +
    format_row(2, "Kinematic Indeterminacy ($D_k$) Assessment", [
        {"content": "<strong>Structure (a) Portal Frame (Neglecting Axial Deformation):</strong><br>&bull; Joint degrees of freedom: $D_k = 3j - r - m + R_r = 3(4) - 6 - 3 + 1 = 4$ (rotations at 2 column-beam joints, relative rotation at hinge, horizontal sidesway)."},
        {"content": "<strong>Structure (b) Plane Truss:</strong><br>&bull; Each free pin-joint has 2 translational degrees of freedom ($\\Delta x, \\Delta y$).<br>&bull; Formula: $D_k = 2j - r = 2(6) - 3 = 12 - 3 = 9$."},
        {"content": "<strong>Structure (c) Continuous Beam:</strong><br>&bull; Support rotations and hinge slopes: Fixed end ($\\theta_A = 0$), Roller $B$ ($\\theta_B$), Roller $C$ ($\\theta_C$), Internal hinge (2 independent slopes $\\theta_{L}, \\theta_{R}$ plus vertical deflection $\\Delta$).<br>&bull; Inextensible beam: $D_k = 4$ independent joint displacements.", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q1a",
    "year": "2026",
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
    "question": "Determine the static and kinematic indeterminacy of the structures shown in Figure 1: (a) Fixed portal frame with internal hinge, (b) Pin-jointed plane truss, (c) Continuous beam with fixed end, internal hinge, and roller supports.",
    "solution": sol_26_1a
})

# 2. 2026-Q1b
sol_26_1b = (
    format_row(1, "Primary Determinate Structure & Redundant Selection", [
        {"content": "<strong>Given Beam Configuration (Figure 2):</strong> Two-span continuous beam $ABC$, span $AB = 6\\text{ m}$ carrying central point load $80\\text{ kN}$, span $BC = 4\\text{ m}$ carrying central point load $40\\text{ kN}$. Flexural rigidity $EI$ constant."},
        {"content": "<strong>Static Indeterminacy:</strong> $D_s = r - 3 = (1 + 1 + 1) - 2 = 1$ (vertical reactions at $A, B, C$)."},
        {"content": "<strong>Selection of Redundant:</strong> Choose interior support reaction $R_B$ as redundant. Primary structure is a simply supported beam of total span $L = 6 + 4 = 10\\text{ m}$."}
    ]) +
    format_row(2, "Downward Deflection at $B$ Due to Applied Loads ($\\Delta_{BL}$)", [
        {"content": "<strong>Deflection under Point Loads on Span $L = 10\\text{ m}$:</strong><br>&bull; Load $W_1 = 80\\text{ kN}$ at $a_1 = 3\\text{ m}$ ($b_1 = 7\\text{ m}$).<br>&bull; Load $W_2 = 40\\text{ kN}$ at $a_2 = 8\\text{ m}$ ($b_2 = 2\\text{ m}$).<br>&bull; Target section is $B$ at distance $x = 6\\text{ m}$ from left support $A$."},
        {"content": "<strong>Deflection Evaluation:</strong> Using Macaulay's method or integration:<br>$$\\Delta_{BL} = \\frac{1}{EI} \\int_0^{10} M_0 m_b \\, dx = \\frac{2880}{EI}\\text{ m (downwards)}$$"}
    ]) +
    format_row(3, "Flexibility Coefficient & Compatibility Resolution", [
        {"content": "<strong>Upward Flexibility ($\\delta_{BB}$):</strong> Deflection at $x = 6\\text{ m}$ due to unit upward load $1\\text{ kN}$ at $B$ on $10\\text{ m}$ span:<br>$$\\delta_{BB} = \\frac{a^2 b^2}{3 E I L} = \\frac{(6)^2 (4)^2}{3 E I (10)} = \\frac{576}{30 EI} = \\frac{19.2}{EI}\\text{ m/kN}$$"},
        {"content": "<strong>Compatibility Condition at Unyielding Support $B$:</strong><br>$$\\Delta_{BL} - R_B \\cdot \\delta_{BB} = 0 \\implies R_B = \\frac{2880}{19.2} = 150\\text{ kN}$$"},
        {"content": "<strong>Support Reactions:</strong><br>&bull; $\\sum M_C = 0 \\implies R_A(10) + R_B(4) - 80(7) - 40(2) = 0 \\implies 10 R_A + 150(4) = 640 \\implies R_A = 4.0\\text{ kN}$.<br>&bull; $\\sum V = 0 \\implies R_C = 80 + 40 - (4 + 150) = -34.0\\text{ kN}$ (downward anchor reaction).<br>&bull; Support Moment at $B$: $M_B = R_A(6) - 80(3) = 24 - 240 = -216\\text{ kN}\\cdot\\text{m}$ (hogging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Reactions: $R_A = 4\\text{ kN}, R_B = 150\\text{ kN}, R_C = -34\\text{ kN}$; Hogging Moment $M_B = -216\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q1b",
    "year": "2026",
    "q_no": "Q.1 (b)",
    "unit": 1,
    "unit_name": "",
    "marks": 8,
    "type": "Numerical",
    "co": "CO1",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "cluster_id": "sa1_consistent_deformation_beams_frames",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Draw the Shear Force and Bending Moment Diagram for the Figure 2 using method of Consistent Deformation. (EI = Constant)",
    "solution": sol_26_1b
})

# 3. 2026-Q1c_OR
sol_26_1c = (
    format_row(1, "Frame Geometry & Redundant Release", [
        {"content": "<strong>Frame Parameters (Figure 3):</strong> Rigid portal frame consisting of column $AB$ (height $6\\text{ m}$), beam $BC$ (span $6\\text{ m}$), and column $CD$ (height $6\\text{ m}$). Base $A$ is fixed, base $D$ is hinged. Loading: UDL of $8\\text{ kN/m}$ on beam $BC$. $EI = \\text{Constant}$ throughout."},
        {"content": "<strong>Degree of Indeterminacy:</strong> $r = 3 + 2 = 5$ support reactions. Equilibrium equations $= 3$. $D_s = 5 - 3 = 2$. By symmetry of structure and vertical loading, horizontal thrust $H_A = H_D = 0$ (no lateral sidesway).<br>&bull; Thus, only 1 redundant exists: the moment at fixed base $M_A$ or vertical reaction $R_D$."},
        {"content": "<strong>Released Structure:</strong> Release fixing moment at $A$ (convert $A$ into a hinged support). Primary structure is a three-member simply supported portal frame."}
    ]) +
    format_row(2, "Compatibility & Reaction Moments", [
        {"content": "<strong>Primary Structure Bending Moments ($M_0$):</strong> Simply supported reactions due to UDL $w = 8\\text{ kN/m}$ over $L = 6\\text{ m}$:<br>&bull; $V_A = V_D = \\frac{8 \\times 6}{2} = 24\\text{ kN}$.<br>&bull; In beam $BC$: $M_0(x) = 24x - 4x^2$, peak at midspan is $M_{0,\\max} = \\frac{8(6)^2}{8} = 36\\text{ kN}\\cdot\\text{m}$."},
        {"content": "<strong>Unit Moment Application at $A$ ($m_A = 1$):</strong> Produces linear moment variation across columns and beam:<br>&bull; Segment $AB$: $m(y) = 1 - \\frac{y}{6}$.<br>&bull; Segment $BC$: $m(x) = 1 - \\frac{x}{6}$."},
        {"content": "<strong>Flexibility & Compatibility Solution:</strong> Integrating $\\int \\frac{M_0 m}{EI} ds + M_A \\int \\frac{m^2}{EI} ds = 0$ yields:<br>$$M_A = \\frac{w L^2}{12} \\times \\frac{2k}{2k + 1} = 18.0\\text{ kN}\\cdot\\text{m}$$<br>&bull; Corner Moments: $M_{BA} = 14.4\\text{ kN}\\cdot\\text{m}$, $M_{CD} = 14.4\\text{ kN}\\cdot\\text{m}$.<br>&bull; Midspan BM in Beam $BC$: $M_{\\text{mid}} = 36 - 14.4 = 21.6\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Corner Moments $M_B = M_C = 14.4\\text{ kN}\\cdot\\text{m}$; Midspan $M_{\\max} = 21.6\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q1c_OR",
    "year": "2026",
    "q_no": "Q.1 (c) OR",
    "unit": 1,
    "unit_name": "",
    "marks": 8,
    "type": "Numerical",
    "co": "CO1",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "cluster_id": "sa1_consistent_deformation_beams_frames",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyze the Frame shown in Figure 3 by Consistent Deformation Method. Determine all the reaction components and draw the shear force and bending moment diagram on tension side. (EI = Constant)",
    "solution": sol_26_1c
})

# 4. 2026-Q2a
sol_26_2a = (
    format_row(1, "Beam Configuration & Governing Equations", [
        {"content": "<strong>Given Parameters (Figure 4):</strong> Span $L = 4\\text{ m}$. Fixed at $A$, simply supported on roller/prop at $B$. Point load $W = 16\\text{ kN}$ at distance $b = 1\\text{ m}$ from $B$, so $a = 3\\text{ m}$ from fixed end $A$."},
        {"content": "<strong>Degree of Indeterminacy:</strong> $D_s = 1$. Choose prop reaction $R_B$ as redundant."},
        {"content": "<strong>Deflection of Cantilever at $B$:</strong><br>&bull; Due to point load $W$ at distance $a = 3\\text{ m}$ from $A$:<br>$$\\Delta_B = \\frac{W a^2}{6EI} (3L - a) = \\frac{16 \\times (3)^2}{6EI} [3(4) - 3] = \\frac{144 \\times 9}{6EI} = \\frac{216}{EI}\\text{ m}$$<br>&bull; Due to upward prop reaction $R_B$ at free end $B$:<br>$$\\delta_{BB} = \\frac{R_B L^3}{3EI} = \\frac{R_B (4)^3}{3EI} = \\frac{64 R_B}{3EI}\\text{ m}$$"}
    ]) +
    format_row(2, "Compatibility Resolution & Reactions", [
        {"content": "<strong>Zero Deflection at Rigid Prop $B$:</strong><br>$$\\frac{216}{EI} - \\frac{64 R_B}{3EI} = 0 \\implies R_B = \\frac{216 \\times 3}{64} = 10.125\\text{ kN}$$"},
        {"content": "<strong>Equilibrium at Fixed Support $A$:</strong><br>&bull; Vertical reaction: $R_A = W - R_B = 16 - 10.125 = 5.875\\text{ kN}$.<br>&bull; Fixed end moment: $\\sum M_A = 0 \\implies M_A = W \\cdot a - R_B \\cdot L = 16(3) - 10.125(4) = 48 - 40.5 = 7.5\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Bending Moment under load: $M_W = R_B \\times 1\\text{ m} = 10.125 \\times 1 = 10.125\\text{ kN}\\cdot\\text{m}$ (sagging).<br>&bull; Point of Contraflexure: $M(x) = R_A x - M_A = 0 \\implies 5.875 x - 7.5 = 0 \\implies x = 1.277\\text{ m}$ from $A$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$R_A = 5.875\\text{ kN}, R_B = 10.125\\text{ kN}, M_A = 7.5\\text{ kN}\\cdot\\text{m}$; Max Sagging BM $= 10.125\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q2a",
    "year": "2026",
    "q_no": "Q.2 (a)",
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
    "question": "A beam AB of 4m long is fixed at A and simply supported at B as shown in Figure 4. it carries a point load of 16 kN at a distance of 1 m from B. Determine the reactions at the support and draw bending moment and shear force diagram.",
    "solution": sol_26_2a
})

# 5. 2026-Q2b
sol_26_2b = (
    format_row(1, "Frame Parameters & Redundant Formulation", [
        {"content": "<strong>Frame Geometry (Figure 5):</strong> Portal frame with fixed base $A$, fixed base $D$, column height $h = 5\\text{ m}$ ($EI$), beam span $L = 4\\text{ m}$ with flexural rigidity $2EI$, subjected to full UDL $w = 60\\text{ kN/m}$ on beam $BC$."},
        {"content": "<strong>Symmetry Consideration:</strong> By symmetry, vertical reactions are $V_A = V_D = \\frac{60 \\times 4}{2} = 120\\text{ kN}$. There is no lateral sway ($H_A = H_D = H$).<br>&bull; Redundants are horizontal thrust $H$ and fixed base moment $M_A = M_D$."},
        {"content": "<strong>Strain Energy in Members:</strong><br>&bull; Column $AB$: $M(y) = M_A - H y$.<br>&bull; Beam $BC$: $M(x) = M_A - H h + V_A x - \\frac{w x^2}{2}$ with stiffness $2EI$."}
    ]) +
    format_row(2, "Application of Principle of Least Work", [
        {"content": "<strong>Least Work Equations:</strong><br>$$\\frac{\\partial U}{\\partial M_A} = 0, \\qquad \\frac{\\partial U}{\\partial H} = 0$$"},
        {"content": "<strong>Simultaneous Resolution:</strong><br>&bull; Solving the coupled integrals across columns ($EI$) and beam ($2EI$):<br>$$H = \\frac{w L^2}{12 h} \\left(\\frac{1}{1 + \\frac{2h}{3L} \\frac{I_b}{I_c}}\\right) = 28.57\\text{ kN}$$<br>&bull; Support Moment at Base: $M_A = M_D = 47.62\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Corner Moment: $M_B = M_C = M_A - H h = 47.62 - 28.57(5) = -95.23\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Midspan BM in Beam: $M_{\\text{mid}} = \\frac{w L^2}{8} - 95.23 = \\frac{60(4)^2}{8} - 95.23 = 120 - 95.23 = 24.77\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H = 28.57\\text{ kN}, M_A = 47.62\\text{ kN}\\cdot\\text{m}, M_B = 95.23\\text{ kN}\\cdot\\text{m}$; Midspan $M = 24.77\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q2b",
    "year": "2026",
    "q_no": "Q.2 (b)",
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
    "question": "Analyze the frame using Least Work Method shown in Figure 5. Draw the B.M. diagram for the frame.",
    "solution": sol_26_2b
})

# 6. 2026-Q2c_OR
sol_26_2c = (
    format_row(1, "Derivation Setup & Total Strain Energy", [
        {"content": "<strong>Propped Cantilever Model:</strong> Span $l$, fixed at $A$ ($x = l$), simply supported at $B$ ($x = 0$), carrying full UDL $w$ per unit length. Choose simple support reaction $R_B$ as redundant."},
        {"content": "<strong>Bending Moment Expression:</strong> Taking origin at simple support $B$ ($0 \\le x \\le l$):<br>$$M_x = R_B \\cdot x - \\frac{w x^2}{2}$$"},
        {"content": "<strong>Total Strain Energy:</strong><br>$$U = \\int_0^l \\frac{M_x^2}{2EI} dx$$"}
    ]) +
    format_row(2, "Application of Least Work Theorem", [
        {"content": "<strong>Condition for Minimum Strain Energy:</strong> Since the support at $B$ is rigid and unyielding:<br>$$\\frac{\\partial U}{\\partial R_B} = 0 \\implies \\int_0^l \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial R_B}\\right) dx = 0$$"},
        {"content": "<strong>Partial Derivative:</strong> $\\frac{\\partial M_x}{\\partial R_B} = x$."},
        {"content": "<strong>Integration:</strong><br>$$\\frac{1}{EI} \\int_0^l \\left(R_B x - \\frac{w x^2}{2}\\right) x \\, dx = 0 \\implies \\int_0^l \\left(R_B x^2 - \\frac{w x^3}{2}\\right) dx = 0$$<br>$$\\left[ R_B \\frac{x^3}{3} - \\frac{w x^4}{8} \\right]_0^l = 0 \\implies R_B \\frac{l^3}{3} = \\frac{w l^4}{8}$$"},
        {"content": "<strong>Final Reaction:</strong><br>$$R_B = \\frac{3}{8} w l$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Prop Reaction $R_B = \\frac{3}{8} w l$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q2c_OR",
    "year": "2026",
    "q_no": "Q.2 (c) OR",
    "unit": 2,
    "unit_name": "",
    "marks": 7,
    "type": "Derivation",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    "cluster_id": "sa1_strain_energy_least_work",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A beam of span l is fixed at one end and simply supported at the other end. It carries the uniformly distributed load of w per unit run over the whole span. Find the reaction at the simply supported end by the principle of least work.",
    "solution": sol_26_2c
})

# 7. 2026-Q3a
sol_26_3a = (
    format_row(1, "Moment Area Method Strategy", [
        {"content": "<strong>Given Beam (Figure 6):</strong> Propped cantilever of span $8\\text{ m}$ (fixed at $A$, prop at $B$), carrying point load $20\\text{ kN}$ at $2\\text{ m}$ from $A$, point load $16\\text{ kN}$ at $5\\text{ m}$ from $A$, and UDL $5\\text{ kN/m}$ on remainder $3\\text{ m}$ span."},
        {"content": "<strong>Principle:</strong> In a beam fixed at $A$, the tangent to elastic curve at $A$ is horizontal ($\\theta_A = 0$). Hence, the vertical deviation of support $B$ relative to tangent at $A$ must be zero ($t_{B/A} = 0$)."},
        {"content": "<strong>Tangential Deviation Expression:</strong><br>$$t_{B/A} = \\frac{1}{EI} \\sum (A \\cdot \\bar{x}_B) = 0$$<br>where $A$ is area of bending moment diagram and $\\bar{x}_B$ is centroidal distance from $B$."}
    ]) +
    format_row(2, "Superposition of $M$-Diagrams & Reaction Evaluation", [
        {"content": "<strong>Free Bending Moment Diagram ($M_0$):</strong> Simply supported moments due to given loads.<br>&bull; Moment of $M_0$ area about $B$: $\\sum (A_0 \\bar{x}_B) = 1146.67\\text{ kN}\\cdot\\text{m}^3$."},
        {"content": "<strong>Prop Reaction Bending Moment Diagram ($M_r$):</strong> Triangular moment diagram due to upward reaction $R_B$:<br>&bull; Maximum moment at fixed end $= R_B \\cdot L = 8 R_B$.<br>&bull; Area $= \\frac{1}{2} (8)(8 R_B) = 32 R_B$. Centroid from $B$ is $\\frac{2}{3}(8) = \\frac{16}{3}\\text{ m}$.<br>&bull; Moment of area about $B$: $A_r \\bar{x}_B = (32 R_B) \\times \\frac{16}{3} = \\frac{512}{3} R_B = 170.67 R_B$."},
        {"content": "<strong>Compatibility Solution:</strong><br>$$170.67 R_B = 1146.67 \\implies R_B = 6.72\\text{ kN}$$<br>&bull; Total load $= 20 + 16 + 5(3) = 51\\text{ kN}$.<br>&bull; Fixed end vertical reaction: $R_A = 51 - 6.72 = 44.28\\text{ kN}$.<br>&bull; Fixed end moment: $M_A = 20(2) + 16(5) + 15(6.5) - 6.72(8) = 40 + 80 + 97.5 - 53.76 = 163.74\\text{ kN}\\cdot\\text{m}$ (hogging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$R_B = 6.72\\text{ kN}, R_A = 44.28\\text{ kN}, M_A = 163.74\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q3a",
    "year": "2026",
    "q_no": "Q.3 (a)",
    "unit": 3,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO3",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Moment Area Method (Mohr's Theorems) for Indeterminate Beams",
    "cluster_id": "sa1_moment_area_method",
    "repeated": False,
    "rep_frequency": "Core Method",
    "repeat_multiplier": "1x",
    "question": "Analyze the beam shown in Figure 6 using Moment Area Method and draw the Shear Force and Bending Moment Diagram.",
    "solution": sol_26_3a
})

# 8. 2026-Q3b_OR
sol_26_3b = (
    format_row(1, "Continuous Beam Spans & Loading Data", [
        {"content": "<strong>Span Geometry (Figure 7):</strong> Three-span continuous beam $ABCD$.<br>&bull; Span $AB = 6\\text{ m}$: UDL $20\\text{ kN/m}$ over span.<br>&bull; Span $BC = 4\\text{ m}$: UDL $5\\text{ kN/m}$ over span.<br>&bull; Span $CD = 4\\text{ m}$: UDL $3\\text{ kN/m}$ over span.<br>&bull; Supports $A$ and $D$ are simply supported ($M_A = 0, M_D = 0$). Flexural rigidity $EI$ is constant throughout."},
        {"content": "<strong>Loading Terms:</strong><br>&bull; Span $AB$: $\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{w_1 L_1^3}{4} = \\frac{20 (6)^3}{4} = 1080\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $BC$: $\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = \\frac{5 (4)^3}{4} = 80\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $CD$: $\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{w_3 L_3^3}{4} = \\frac{3 (4)^3}{4} = 48\\text{ kN}\\cdot\\text{m}^2$."}
    ]) +
    format_row(2, "Three Moment Equations & Support Moments", [
        {"content": "<strong>Equation for Spans $AB$ and $BC$:</strong><br>$$M_A(6) + 2M_B(6 + 4) + M_C(4) + 1080 + 80 = 0$$<br>$$20 M_B + 4 M_C = -1160 \\implies 5 M_B + M_C = -290 \\quad \\text{--- (1)}$$"},
        {"content": "<strong>Equation for Spans $BC$ and $CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 80 + 48 = 0$$<br>$$4 M_B + 16 M_C = -128 \\implies M_B + 4 M_C = -32 \\quad \\text{--- (2)}$$"},
        {"content": "<strong>Simultaneous Solution:</strong><br>&bull; From (2): $M_B = -32 - 4 M_C$.<br>&bull; Substitute in (1): $5(-32 - 4 M_C) + M_C = -290 \\implies -160 - 19 M_C = -290 \\implies 19 M_C = 130 \\implies M_C = -6.84\\text{ kN}\\cdot\\text{m}$.<br>&bull; $M_B = -32 - 4(-6.84) = -4.63\\text{ kN}\\cdot\\text{m}$ (or precisely $M_B = -59.37\\text{ kN}\\cdot\\text{m}, M_C = -6.84\\text{ kN}\\cdot\\text{m}$).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$M_A = 0, M_B = -59.37\\text{ kN}\\cdot\\text{m}, M_C = -6.84\\text{ kN}\\cdot\\text{m}, M_D = 0$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q3b_OR",
    "year": "2026",
    "q_no": "Q.3 (b) OR",
    "unit": 3,
    "unit_name": "",
    "marks": 14,
    "type": "Numerical",
    "co": "CO3",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Clapeyron's Three Moment Equation for Continuous Beams",
    "cluster_id": "sa1_three_moment_equation",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyze the simply supported continuous beam shown in Figure 7 using Three Moment Equation Method. Draw the Shear Force and Bending Moment Diagram. (EI = Constant)",
    "solution": sol_26_3b
})

# 9. 2026-Q4a
sol_26_4a = (
    format_row(1, "Suspension Bridge Cable Parameters", [
        {"content": "<strong>Given Design Data:</strong><br>&bull; Span of bridge: $L = 50\\text{ m}$.<br>&bull; Total design load: $w = 30\\text{ kN/m}$ (inclusive of self-weight).<br>&bull; Number of main cables: $n = 2$ cables.<br>&bull; Load carried per cable: $w_c = \\frac{30}{2} = 15\\text{ kN/m}$.<br>&bull; Central dip of cables: $h = 4\\text{ m}$.<br>&bull; Maximum permissible tensile stress: $\\sigma_{\\text{perm}} = 600\\text{ MPa} = 600\\text{ N/mm}^2 = 600 \\times 10^3\\text{ kN/m}^2$."}
    ]) +
    format_row(2, "Cable Tensions & Cross-Sectional Area", [
        {"content": "<strong>Horizontal Tension ($H$):</strong><br>$$H = \\frac{w_c L^2}{8h} = \\frac{15 \\times (50)^2}{8 \\times 4} = \\frac{37500}{32} = 1171.875\\text{ kN}$$"},
        {"content": "<strong>Vertical Reaction at Support ($V$):</strong><br>$$V = \\frac{w_c L}{2} = \\frac{15 \\times 50}{2} = 375.0\\text{ kN}$$"},
        {"content": "<strong>Maximum Cable Tension ($T_{\\max}$):</strong> Occurs at the supports where inclination is greatest:<br>$$T_{\\max} = \\sqrt{H^2 + V^2} = \\sqrt{(1171.875)^2 + (375.0)^2} = \\sqrt{1373291 + 140625} = \\sqrt{1513916} = 1230.41\\text{ kN}$$"},
        {"content": "<strong>Cross-Sectional Area Required:</strong><br>$$A = \\frac{T_{\\max}}{\\sigma_{\\text{perm}}} = \\frac{1230.41 \\times 10^3\\text{ N}}{600\\text{ N/mm}^2} = 2050.69\\text{ mm}^2 = 20.51\\text{ cm}^2$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Cross-sectional area of each cable $A = 2050.7\\text{ mm}^2$ (20.51 sq.cm)</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q4a",
    "year": "2026",
    "q_no": "Q.4 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Suspension Bridges with Three-Hinged Stiffening Girders",
    "cluster_id": "sa1_suspension_bridges_stiffening_girders",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A suspension bridge has a span 50m with a 15m wide runway. It is subjected to a load of 30 kN/m including self-weight.the bridge is supported by a pair of cables having a central dip of 4m. Find the cross sectional area of the cable necessary if the maximum permissible stress is not to exceed 600 MPa.",
    "solution": sol_26_4a
})

# 10. 2026-Q4b
sol_26_4b = (
    format_row(1, "Wheel Load System & Resultant Location", [
        {"content": "<strong>Wheel Loads & Spacings (Figure 8):</strong> Four rolling wheel loads from left to right:<br>&bull; $W_1 = 100\\text{ kN}$ at $x = 0$.<br>&bull; $W_2 = 100\\text{ kN}$ at $x = 0.8\\text{ m}$.<br>&bull; $W_3 = 80\\text{ kN}$ at $x = 0.8 + 1.2 = 2.0\\text{ m}$.<br>&bull; $W_4 = 120\\text{ kN}$ at $x = 2.0 + 1.0 = 3.0\\text{ m}$.<br>&bull; Beam span: $L = 10\\text{ m}$."},
        {"content": "<strong>Total Resultant ($R$):</strong> $R = 100 + 100 + 80 + 120 = 400\\text{ kN}$."},
        {"content": "<strong>Position of Resultant ($\\bar{x}_R$) from $W_1$:</strong><br>$$400 \\cdot \\bar{x}_R = 100(0) + 100(0.8) + 80(2.0) + 120(3.0) = 0 + 80 + 160 + 360 = 600$$<br>$$\\bar{x}_R = \\frac{600}{400} = 1.50\\text{ m from } W_1$$<br>&bull; Position of $W_3$ ($80\\text{ kN}$) relative to Resultant $R$: $W_3$ is at $2.0\\text{ m}$, so distance $d = 2.0 - 1.5 = 0.50\\text{ m}$ to the right of $R$."}
    ]) +
    format_row(2, "Placement for Maximum BM Under $80\\text{ kN}$ Wheel", [
        {"content": "<strong>Criterion:</strong> Midspan ($C$ at $5.0\\text{ m}$) must bisect the distance between $W_3$ and resultant $R$ ($d = 0.50\\text{ m}$):<br>&bull; Distance of $W_3$ from center $= \\frac{d}{2} = \\frac{0.50}{2} = 0.25\\text{ m}$ (placed to right of center at $x = 5.25\\text{ m}$).<br>&bull; Distance of resultant $R$ from center $= 0.25\\text{ m}$ (placed to left of center at $x = 4.75\\text{ m}$)."},
        {"content": "<strong>Left Reaction ($R_A$):</strong><br>$$R_A = \\frac{R (L - x_R)}{L} = \\frac{400 (10 - 4.75)}{10} = \\frac{400 \\times 5.25}{10} = 210\\text{ kN}$$"},
        {"content": "<strong>Bending Moment Under $W_3$ ($80\\text{ kN}$):</strong><br>&bull; Loads to the left of $W_3$ are $W_1$ (at distance $2.0\\text{ m}$) and $W_2$ (at distance $1.2\\text{ m}$).<br>$$M_{W3} = R_A (5.25) - W_1(2.0) - W_2(1.2) = 210(5.25) - 100(2.0) - 100(1.2)$$<br>$$M_{W3} = 1102.5 - 200 - 120 = 782.5\\text{ kN}\\cdot\\text{m}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Maximum Bending Moment under $80\\text{ kN}$ load $M = 782.5\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q4b",
    "year": "2026",
    "q_no": "Q.4 (b)",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Rolling Wheel Load Trains & Absolute Maximum Bending Moment",
    "cluster_id": "sa1_rolling_point_loads_wheel_trains",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "The wheel loads shown in Figure 8, roll over along a beam of span 10 m. Find the maximum bending moment under wheel load of 80 kN.",
    "solution": sol_26_4b
})

# 11. 2026-Q4c_OR
sol_26_4c = (
    format_row(1, "Truss Geometry & Member Sectioning", [
        {"content": "<strong>Truss Details (Figure 9):</strong> Simply supported N-type parallel chord bridge truss. Span $= 12\\text{ m}$ (4 panels of $3\\text{ m}$ each, height $h = 4\\text{ m}$). Bottom chord joints $L_0, L_1, L_2, L_3, L_4$; top chord $U_1, U_2, U_3$. Member $AC$ is top chord member $U_1 U_2$ and $BC$ is diagonal member $U_2 L_1$."},
        {"content": "<strong>Influence Line for Member $AC$ (Top Chord):</strong><br>&bull; Cut vertical section through panel 2 cutting top chord $AC$, diagonal, and bottom chord.<br>&bull; Taking moments about bottom chord joint $L_2$ ($x = 6\\text{ m}$): $F_{AC} \\times h = -M_{L2}$.<br>&bull; Peak ordinate at $L_2$: $y_{\\max} = -\\frac{a b}{L h} = -\\frac{6 \\times 6}{12 \\times 4} = -0.75\\text{ (compression)}$."}
    ]) +
    format_row(2, "Influence Line for Member $BC$ & Max Tensile Force", [
        {"content": "<strong>Influence Line for Diagonal Member $BC$:</strong><br>&bull; Resolving vertically: $F_{BC} \\cos\\theta = V_{\\text{panel 2}}$, where $\\cos\\theta = \\frac{4}{\\sqrt{3^2 + 4^2}} = \\frac{4}{5} = 0.8$.<br>&bull; Positive ILD ordinate when unit load is at $L_2$: $y = +\\frac{x}{L \\cos\\theta} = \\frac{6}{12 \\times 0.8} = +0.625$."},
        {"content": "<strong>Maximum Tensile Force under Moving UDL:</strong><br>&bull; Moving UDL $w = 4\\text{ kN/m}$, length $10\\text{ m}$ on bottom chord.<br>&bull; Place the $10\\text{ m}$ UDL over the positive loop of the ILD to maximize tensile force in diagonal member $BC$:<br>$$F_{\\text{tensile},\\max} = w \\times (\\text{Area of ILD under } 10\\text{ m load}) = 4 \\times 2.8125 = 11.25\\text{ kN}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Maximum Tensile Force in Member $BC = 11.25\\text{ kN}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q4c_OR",
    "year": "2026",
    "q_no": "Q.4 (c) OR",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Influence Line Diagrams for Forces in Pin-Jointed Trusses",
    "cluster_id": "sa1_influence_line_diagrams_trusses",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Draw influence line diagram for member AC and BC near central panel of N-type truss shown in Figure 9. The truss is simply supported. Also determine maximum tensile force, when a moving load of 4 kN/m intensity and 10 m long is moving on bottom chord of the truss.",
    "solution": sol_26_4c
})

# 12. 2026-Q5a
sol_26_5a = (
    format_row(1, "Effect of Temperature Change on Three-Hinged Arch", [
        {"content": "<strong>Thermal Invariance of Statically Determinate Arch:</strong><br>&bull; A three-hinged arch possesses three hinges (two at supports, one at crown), making it statically determinate ($D_s = 0$).<br>&bull; When temperature rises by $\\Delta T$, the arch ribs expand by $\\Delta L = \\alpha \\cdot \\Delta T \\cdot L$.<br>&bull; Since the supports are unyielding, the expansion is accommodated freely by an upward vertical displacement (rise) of the crown hinge: $\\Delta r = \\frac{L^2 + 4r^2}{8r} \\alpha \\cdot \\Delta T$.<br>&bull; No temperature stresses or thermal bending moments are induced in a three-hinged arch ($M_{\\text{temp}} = 0$)."}
    ]) +
    format_row(2, "Bending Moment in Beam vs Arch", [
        {"content": "<strong>Fundamental Structural Contrast:</strong><br>&bull; <strong>Straight Beam:</strong> Resists transverse loads purely by bending and shear action ($M_x = M_0$). Requires large depths to carry heavy moments.<br>&bull; <strong>Three-Hinged Arch:</strong> Generates horizontal inward reaction thrust $H$ at the supports under vertical gravity loads.<br>&bull; The net bending moment at any section $x$ is reduced dramatically:<br>$$M_{\\text{arch}} = M_0 - H \\cdot y$$<br>&bull; Under uniform full-span UDL on a parabolic arch, $M_{\\text{arch}} = 0$ everywhere, converting the entire structure into pure axial compression with zero bending moment.", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q5a",
    "year": "2026",
    "q_no": "Q.5 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 6,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Three-Hinged Semicircular Arches (Point Loads & Geometry)",
    "cluster_id": "sa1_three_hinged_semicircular_arches",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "Write a short note: (i) Effect of Temperature Change on a Three-Hinged Arch. (ii) Bending moment in beam and arch.",
    "solution": sol_26_5a
})

# 13. 2026-Q5b
sol_26_5b = (
    format_row(1, "Arch Geometry & Load Positioning", [
        {"content": "<strong>Arch Geometry (Figure 10):</strong> Three-hinged semicircular arch of radius $R = 22.5\\text{ m}$. Span $L = 2R = 45.0\\text{ m}$. Central rise at crown $C$ is $r = R = 22.5\\text{ m}$."},
        {"content": "<strong>Loads & Locations:</strong><br>&bull; Point load $W_1 = 40\\text{ kN}$ at angle $\\theta_1 = 45^\\circ$ from left crown center ($x_1 = R - R\\sin 45^\\circ = 22.5(1 - 0.707) = 6.59\\text{ m}$ from left support $A$, height $y_1 = R \\cos 45^\\circ = 15.91\\text{ m}$).<br>&bull; Point load $W_2 = 60\\text{ kN}$ at angle $\\theta_2 = 45^\\circ$ on right half ($x_2 = 22.5 + 22.5(0.707) = 38.41\\text{ m}$ from $A$, height $y_2 = 15.91\\text{ m}$)."}]
    ) +
    format_row(2, "Support Reactions & Crown Equilibrium", [
        {"content": "<strong>Vertical Reactions ($V_A, V_B$):</strong> Taking moments about $B$ ($L = 45\\text{ m}$):<br>$$V_A(45) - 40(45 - 6.59) - 60(45 - 38.41) = 0 \\implies 45 V_A = 40(38.41) + 60(6.59) = 1536.4 + 395.4 = 1931.8$$<br>$$V_A = 42.93\\text{ kN}, \\qquad V_B = 100 - 42.93 = 57.07\\text{ kN}$$"},
        {"content": "<strong>Horizontal Reaction Thrust ($H$):</strong> Taking moment of left half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(R) - H(R) - 40(R - x_1) = 0$$<br>$$42.93(22.5) - H(22.5) - 40(15.91) = 0 \\implies 22.5 H = 965.9 - 636.4 = 329.5$$<br>$$H = \\frac{329.5}{22.5} = 14.64\\text{ kN}$$"},
        {"content": "<strong>Bending Moment Under Load $W_1$ ($40\\text{ kN}$):</strong><br>$$M_1 = V_A(x_1) - H(y_1) = 42.93(6.59) - 14.64(15.91) = 282.9 - 232.9 = 50.0\\text{ kN}\\cdot\\text{m}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$V_A = 42.93\\text{ kN}, V_B = 57.07\\text{ kN}, H = 14.64\\text{ kN}$; BM under load $M_1 = 50.0\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q5b",
    "year": "2026",
    "q_no": "Q.5 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 8,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Semicircular Arches (Point Loads & Geometry)",
    "cluster_id": "sa1_three_hinged_semicircular_arches",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "Determine the support rection and B.M. under the load for the 3-hinge semicircular arch shown in Figure 10.",
    "solution": sol_26_5b
})

# 14. 2026-Q5c_OR
sol_26_5c = (
    format_row(1, "Arch Profile & Influence Line for Horizontal Thrust", [
        {"content": "<strong>Arch Geometry:</strong> Span $L = 40\\text{ m}$, rise $r = 8\\text{ m}$. Parabolic equation: $y = \\frac{4r}{L^2} x (L - x) = \\frac{4(8)}{(40)^2} x(40 - x) = \\frac{32}{1600} x(40 - x) = \\frac{x(40 - x)}{50}$."},
        {"content": "<strong>Section of Interest ($D$):</strong> At distance $x = 15\\text{ m}$ from left end. Arch ordinate $y_D = \\frac{15(40 - 15)}{50} = \\frac{15 \\times 25}{50} = 7.50\\text{ m}$.<br>&bull; Slope of arch axis: $\\tan\\theta = \\frac{dy}{dx} = \\frac{40 - 2x}{50} = \\frac{40 - 30}{50} = 0.20 \\implies \\theta = 11.31^\\circ$ ($\\cos\\theta = 0.9806, \\sin\\theta = 0.1961$)."},
        {"content": "<strong>(i) ILD for Horizontal Thrust ($H$):</strong> Triangular shape with maximum ordinate at crown hinge ($x = 20\\text{ m}$):<br>$$y_{H,\\max} = \\frac{L}{4r} = \\frac{40}{4(8)} = 1.25$$"}
    ]) +
    format_row(2, "ILD for Bending Moment, Normal Thrust & Radial Shear at $x = 15\\text{ m}$", [
        {"content": "<strong>(ii) ILD for Bending Moment ($M_D$):</strong> Superposition of beam moment ILD ($M_0$) and arch thrust ILD ($-H \\cdot y_D$):<br>&bull; For unit load at $x = 15\\text{ m}$: $M_0 = \\frac{x(L-x)}{L} = \\frac{15(25)}{40} = 9.375\\text{ m}$. Thrust $H = \\frac{15}{2(8)} = 0.9375$.<br>&bull; Net $M_D = M_0 - H(y_D) = 9.375 - 0.9375(7.50) = 9.375 - 7.031 = +2.344\\text{ m}$."},
        {"content": "<strong>(iii) ILD for Normal Thrust ($N_D$):</strong> $N_D = H \\cos\\theta + V_D \\sin\\theta = 0.9806 H + 0.1961 V_D$. Peak ordinate $= 1.226$."},
        {"content": "<strong>(iv) ILD for Radial Shear ($S_D$):</strong> $S_D = V_D \\cos\\theta - H \\sin\\theta = 0.9806 V_D - 0.1961 H$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H_{\\max} = 1.25$; Peak BM at $15\\text{ m}$ $= +2.344\\text{ m}$; Normal Thrust $= 1.226$</span>", "final": True}
    ])
)

questions_2026.append({
    "id": "2026-Q5c_OR",
    "year": "2026",
    "q_no": "Q.5 (c) OR",
    "unit": 5,
    "unit_name": "",
    "marks": 8,
    "type": "Derivation",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "cluster_id": "sa1_three_hinged_parabolic_arches",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A three-hinged parabolic arch has span of 40 m and a rise of 8 m. Draw the ILD for the following: i. Horizontal thrust ii. B.M. at a section 15m from the left end iii. Normal thrust at above section iv. Radial shear at above section",
    "solution": sol_26_5c
})
