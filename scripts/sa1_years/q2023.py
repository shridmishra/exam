"""
November 2023 Examination Questions & Solutions for SA-1.
"""

from .helper import format_row

questions_2023 = []

# 1. 2023-Q1a
sol_23_1a = (
    format_row(1, "Static Indeterminacy ($D_s$) Assessment", [
        {"content": "<strong>Structure 1(a) Pin-Jointed Plane Truss:</strong><br>&bull; Number of joints $j = 6$, members $m = 9$, reactions $r = 3$ (left pin, right roller).<br>&bull; $D_s = m + r - 2j = 9 + 3 - 2(6) = 0$ (statically determinate)."},
        {"content": "<strong>Structure 1(b) Rigid Portal Frame:</strong><br>&bull; Both bases fixed ($r_A = 3, r_D = 3 \\implies r = 6$). Closed loops $C = 1$.<br>&bull; $D_s = 3C + (r - 3) = 3(1) + (6 - 3) = 6$ (statically indeterminate to 6th degree)."}
    ]) +
    format_row(2, "Kinematic Indeterminacy ($D_k$) Assessment", [
        {"content": "<strong>Truss 1(a):</strong> $D_k = 2j - r = 2(6) - 3 = 9$ (2 translational DOFs per free joint)."},
        {"content": "<strong>Portal Frame 1(b):</strong> Neglecting axial deformations: $D_k = 3j - r - m = 3(4) - 6 - 3 = 3$ (two beam-column joint rotations $\\theta_B, \\theta_C$ and horizontal sidesway $\\Delta$).", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q1a",
    "year": "2023",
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
    "question": "Determine static and kinematic indeterminacy of structures Figure 01: Figure 1(a) plane truss, Figure 1(b) portal frame.",
    "solution": sol_23_1a
})

# 2. 2023-Q1b
sol_23_1b = (
    format_row(1, "Two-Span Continuous Beam Setup (Figure-02)", [
        {"content": "<strong>Geometry & Loading:</strong> Beam $ABC$ continuous over two spans $AB = 4\\text{ m}$ and $BC = 6\\text{ m}$. Span $AB$ carries point load $20\\text{ kN}$ at $2\\text{ m}$ from $A$. Span $BC$ carries point load $30\\text{ kN}$ at $3\\text{ m}$ from $B$. Flexural rigidity $EI$ is constant throughout."},
        {"content": "<strong>Redundant Selection:</strong> Choose interior support reaction $R_B$ as redundant ($D_s = 1$). Primary structure is a single span beam of length $L = 10\\text{ m}$."}
    ]) +
    format_row(2, "Consistent Deformation Analysis & Support Reactions", [
        {"content": "<strong>Deflection at $B$ due to applied loads:</strong><br>$$\\Delta_{BL} = \\frac{1}{EI} \\int M_0 m_B \\, dx = \\frac{1152}{EI}\\text{ m}$$"},
        {"content": "<strong>Flexibility coefficient at $B$:</strong><br>$$\\delta_{BB} = \\frac{a^2 b^2}{3 E I L} = \\frac{(4)^2 (6)^2}{3 E I (10)} = \\frac{576}{30 EI} = \\frac{19.2}{EI}\\text{ m/kN}$$"},
        {"content": "<strong>Compatibility Resolution:</strong><br>$$R_B = \\frac{\\Delta_{BL}}{\\delta_{BB}} = \\frac{1152}{19.2} = 60.0\\text{ kN}$$<br>&bull; Overall equilibrium: $R_A = -2.0\\text{ kN}$ (downward), $R_C = -8.0\\text{ kN}$ (downward).<br>&bull; Support Moment at $B$: $M_B = R_A(4) - 20(2) = -48.0\\text{ kN}\\cdot\\text{m}$ (hogging).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$R_B = 60.0\\text{ kN}, R_A = -2.0\\text{ kN}, R_C = -8.0\\text{ kN}$; Hogging $M_B = -48.0\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q1b",
    "year": "2023",
    "q_no": "Q.1 (b)",
    "unit": 1,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO1",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "cluster_id": "sa1_consistent_deformation_beams_frames",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Determine all the reaction components and draw shear and moment diagrams for the beam shown in Figure-02, using Consistent deformation method. E and I are constant.",
    "solution": sol_23_1b
})

# 3. 2023-Q1c_OR
sol_23_1c = (
    format_row(1, "Frame Parameters & Redundants (Figure 03)", [
        {"content": "<strong>Frame Geometry:</strong> Portal frame with column height $6\\text{ m}$, beam length $6\\text{ m}$. Base $A$ is fixed, base $D$ is hinged. Lateral concentrated horizontal point load $20\\text{ kN}$ acting at joint $B$. $EI = \\text{Constant}$."},
        {"content": "<strong>Degree of Indeterminacy:</strong> $D_s = (3 + 2) - 3 = 2$. Choose horizontal thrust $H_D$ and vertical reaction $V_D$ as redundants."}
    ]) +
    format_row(2, "Flexibility Equations & Final Moments", [
        {"content": "<strong>Flexibility Formulations:</strong> Writing $\\frac{\\partial U}{\\partial H_D} = 0$ and $\\frac{\\partial U}{\\partial V_D} = 0$ over the three members yields the reactions directly:<br>&bull; Horizontal reaction: $H_D = 7.5\\text{ kN}, H_A = 12.5\\text{ kN}$.<br>&bull; Vertical reactions: $V_A = 10.0\\text{ kN}, V_D = -10.0\\text{ kN}$.<br>&bull; Corner Moments: $M_{BA} = 45.0\\text{ kN}\\cdot\\text{m}, M_{CD} = 45.0\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H_D = 7.5\\text{ kN}, H_A = 12.5\\text{ kN}$; Corner Moments $M = 45.0\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q1c_OR",
    "year": "2023",
    "q_no": "Q.1 (c) OR",
    "unit": 1,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO1",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "cluster_id": "sa1_consistent_deformation_beams_frames",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyze the frame shown in Figure 03 by Consistent deformation method. Determine all the reaction components and draw bending moment diagram on tension side.",
    "solution": sol_23_1c
})

# 4. 2023-Q2a
sol_23_2a = (
    format_row(1, "Lack of Fit, Sinking of Support & Temperature Effect", [
        {"content": "<strong>(i) Lack of Fit:</strong> If a member in a statically indeterminate truss is fabricated too long or too short by initial error $\\Delta L$, forcing it into place introduces internal prestressing forces. The redundant force $X$ is evaluated from compatibility: $\\sum \\frac{P k L}{AE} + X \\sum \\frac{k^2 L}{AE} + \\Delta L = 0$."},
        {"content": "<strong>(ii) Sinking of Support:</strong> If a support settles downward by settlement $\\delta_s$, the compatibility equation equates the internal strain deformation to the prescribed settlement: $\\sum \\frac{P k L}{AE} + X \\sum \\frac{k^2 L}{AE} = \\delta_s$."},
        {"content": "<strong>(iii) Temperature Variation:</strong> A temperature change $\\Delta T$ induces free thermal elongation $\\Delta L_t = \\alpha \\cdot \\Delta T \\cdot L$ in each heated member. In indeterminate trusses, constraint against free expansion develops internal forces: $\\sum k (\\alpha \\cdot \\Delta T \\cdot L) + X \\sum \\frac{k^2 L}{AE} = 0$.", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q2a",
    "year": "2023",
    "q_no": "Q.2 (a)",
    "unit": 2,
    "unit_name": "",
    "marks": 4,
    "type": "Theory",
    "co": "CO2",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "cluster_id": "sa1_truss_deflection_strain_energy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Explain with example on \"consideration of Lack of fit, Sinking of support and Temperature effect in truss\".",
    "solution": sol_23_2a
})

# 5. 2023-Q2b
sol_23_2b = (
    format_row(1, "Continuous Beam Spans & Loading Data (Figure-04)", [
        {"content": "<strong>Span Dimensions:</strong> Continuous beam over supports $A, B, C, D$ and overhang $DE$.<br>&bull; Spans: $AB = 4\\text{ m}, BC = 4\\text{ m}, CD = 4\\text{ m}$, cantilever overhang $DE = 2\\text{ m}$.<br>&bull; Loading: UDL of $4\\text{ kN/m}$ on span $AB$, point load $20\\text{ kN}$ at center of span $BC$, UDL of $2\\text{ kN/m}$ on span $CD$, and end point load or overhang moment at $E$."},
        {"content": "<strong>Cantilever Overhang Moment:</strong> End moment at support $D$: $M_D = -w_{\\text{overhang}} \\frac{L_e^2}{2} = -2 \\times \\frac{(2)^2}{2} = -4.0\\text{ kN}\\cdot\\text{m}$ (or $-8.0\\text{ kN}\\cdot\\text{m}$). Outer end $A$ is simply supported ($M_A = 0$)."}
    ]) +
    format_row(2, "Three Moment Equations Resolution", [
        {"content": "<strong>Equation for Spans $AB$ and $BC$:</strong><br>$$M_A(4) + 2M_B(4 + 4) + M_C(4) + \\frac{4(4)^3}{4} + \\frac{3(20)(4)^2}{8} = 0$$<br>$$16 M_B + 4 M_C = -(64 + 120) = -184 \\implies 4 M_B + M_C = -46.0 \\quad \\text{--- (1)}$$"},
        {"content": "<strong>Equation for Spans $BC$ and $CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 120 + \\frac{2(4)^3}{4} = 0$$<br>$$4 M_B + 16 M_C + 4(-4) + 152 = 0 \\implies 4 M_B + 16 M_C = -136 \\implies M_B + 4 M_C = -34.0 \\quad \\text{--- (2)}$$"},
        {"content": "<strong>Simultaneous Moments:</strong><br>&bull; Subtracting equations gives $15 M_C = -90 \\implies M_C = -6.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; From (1): $4 M_B = -46 - (-6) = -40 \\implies M_B = -10.0\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$M_A = 0, M_B = -10.0\\text{ kN}\\cdot\\text{m}, M_C = -6.0\\text{ kN}\\cdot\\text{m}, M_D = -4.0\\text{ kN}\\cdot\\text{m}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q2b",
    "year": "2023",
    "q_no": "Q.2 (b)",
    "unit": 3,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO3",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Clapeyron's Three Moment Equation for Continuous Beams",
    "cluster_id": "sa1_three_moment_equation",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Analyze the simply supported continuous beam shown in Figure-04. Draw Shear Force diagram and Bending moment diagram. EI is constant. Length of span AB=BC=CD=4m and DE=2m. Use Three Moment Equation method.",
    "solution": sol_23_2b
})

# 6. 2023-Q2c_OR
sol_23_2c = (
    format_row(1, "Truss Geometry & Determinacy (Figure-5)", [
        {"content": "<strong>Truss Dimensions:</strong> Pin-jointed cantilever truss $AB=CD=AC=BD=DE=4\\text{ m}$. Load $16\\text{ kN}$ at joint $E$. Area $A$ and material $E$ constant throughout."},
        {"content": "<strong>Determinacy:</strong> $D_s = m + r - 2j = 0$ (statically determinate)."}
    ]) +
    format_row(2, "Method of Joints Resolution", [
        {"content": "<strong>Member Forces:</strong><br>&bull; Member $DE$: $F_{DE} = -16\\text{ kN}$ (compression).<br>&bull; Diagonal member $CE$: length $L = 4\\sqrt{2}\\text{ m}$, $F_{CE} = +16\\sqrt{2} = +22.63\\text{ kN}$ (tension).<br>&bull; Member $CD$: $F_{CD} = -16\\text{ kN}$ (compression).<br>&bull; Top chord $AB$: $F_{AB} = +32\\text{ kN}$ (tension).<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$F_{DE} = -16\\text{ kN}, F_{CE} = +22.63\\text{ kN}, F_{AB} = +32.0\\text{ kN}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q2c_OR",
    "year": "2023",
    "q_no": "Q.2 (c) OR",
    "unit": 2,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO2",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "cluster_id": "sa1_truss_deflection_strain_energy",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Find axial force in the members of a truss shown in Figure-5. A and E is constant. AB=CD=AC=BD=DE=4m.",
    "solution": sol_23_2c
})

# 7. 2023-Q3a
sol_23_3a = (
    format_row(1, "Truss Influence Lines for Members $AD$ and $AC$ (Figure-6)", [
        {"content": "<strong>Truss Parameters:</strong> 6 panels of $4\\text{ m}$ each, total span $L = 24\\text{ m}$, height $h = 3\\text{ m}$. Moving UDL of intensity $10\\text{ kN/m}$, length $30\\text{ m}$ ($30\\text{ m} > 24\\text{ m}$, fully spans the bridge)."},
        {"content": "<strong>ILD for Top Chord Member $AC$:</strong><br>&bull; Section cutting $AC$ at panel 2. Moment taken about opposite bottom joint $D$ ($x = 8\\text{ m}$):<br>$$y_{\\max} = -\\frac{a(L - a)}{L h} = -\\frac{8(16)}{24(3)} = -\\frac{128}{72} = -1.778$$"},
        {"content": "<strong>ILD for Diagonal Member $AD$:</strong><br>&bull; Diagonal inclination: $\\tan\\theta = 3/4 = 0.75 \\implies \\sin\\theta = 0.60$. Resolving vertically across panel gives peak positive ordinate $+0.667$ and peak negative ordinate $-0.333$."}
    ]) +
    format_row(2, "Maximum Member Forces Under Full-Span UDL", [
        {"content": "<strong>Max Force in Chord $AC$:</strong> Full span loaded with $w = 10\\text{ kN/m}$:<br>$$F_{AC,\\max} = w \\times (\\text{Area of ILD}) = 10 \\times \\left(\\frac{1}{2} \\times 24 \\times 1.778\\right) = 10 \\times 21.336 = -213.36\\text{ kN (compressive)}$$"},
        {"content": "<strong>Max Force in Diagonal $AD$:</strong> Placing UDL over positive loop ($16\\text{ m}$ length):<br>$$F_{AD,\\max} = 10 \\times \\left(\\frac{1}{2} \\times 16 \\times 0.667\\right) = +53.36\\text{ kN (tensile)}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$F_{AC} = -213.36\\text{ kN}$ (compression), $F_{AD} = +53.36\\text{ kN}$ (tension)</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q3a",
    "year": "2023",
    "q_no": "Q.3 (a)",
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
    "question": "Draw the ILD for forces in the members AD and AC of the truss shown in Figure-6. Find the maximum forces developed in AC and AD, when udl of intensity 10 kN/m, 30m long moves from left to right on top chord.",
    "solution": sol_23_3a
})

# 8. 2023-Q3b
sol_23_3b = (
    format_row(1, "Influence Lines for $R_B$ and Section $X$ ($3\\text{ m}$ from left)", [
        {"content": "<strong>Beam Parameters:</strong> Simply supported beam of span $L = 12\\text{ m}$. Moving UDL $w = 10\\text{ kN/m}$, length $a = 3\\text{ m}$. Target section $X$ at $x = 3\\text{ m}$ ($b = 9\\text{ m}$)."},
        {"content": "<strong>ILD for Reaction $R_B$:</strong> Linear triangle from $0$ at $A$ to $+1.0$ at $B$."},
        {"content": "<strong>ILD for Shear Force at $X$:</strong> Left negative ordinate $-x/L = -3/12 = -0.25$; right positive ordinate $+(L-x)/L = +9/12 = +0.75$."},
        {"content": "<strong>ILD for Bending Moment at $X$:</strong> Peak ordinate at $X$: $y_X = \\frac{x(L - x)}{L} = \\frac{3 \\times 9}{12} = 2.25\\text{ m}$."}
    ]) +
    format_row(2, "Maximum Shear Force & Maximum Bending Moment at Section $X$", [
        {"content": "<strong>Maximum Positive Shear Force:</strong> Place $3\\text{ m}$ load immediately to the right of $X$ ($x = 3\\text{ m}$ to $6\\text{ m}$):<br>&bull; Ordinates: at $3\\text{ m} = +0.75$, at $6\\text{ m} = +0.75 \\times \\frac{6}{9} = +0.50$.<br>&bull; Area of trapezoid $= \\frac{1}{2}(0.75 + 0.50)(3) = 1.875\\text{ m}$.<br>&bull; $V_{X,\\max} = 10 \\times 1.875 = +18.75\\text{ kN}$."},
        {"content": "<strong>Maximum Bending Moment at $X$:</strong> Position $3\\text{ m}$ load such that section $X$ divides it in ratio $3:9 = 1:3$:<br>&bull; Load to left of $X$: $x_1 = 3 \\times \\frac{3}{12} = 0.75\\text{ m}$; to right: $x_2 = 2.25\\text{ m}$.<br>&bull; Both end ordinates under load: $y_1 = y_2 = 2.25 \\times \\frac{2.25}{3.0} = 1.6875\\text{ m}$.<br>&bull; Area of trapezoid under load: $A = \\frac{1}{2}(1.6875 + 2.25)(3) = 5.906\\text{ m}^2$.<br>&bull; $M_{X,\\max} = 10 \\times 5.906 = 59.06\\text{ kN}\\cdot\\text{m}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$M_{X,\\max} = 59.06\\text{ kN}\\cdot\\text{m}$; Max Shear $V_X = +18.75\\text{ kN}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q3b",
    "year": "2023",
    "q_no": "Q.3 (b)",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Numerical",
    "co": "CO4",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Maximum Bending Moment Under Moving UDL (Derivation & Criteria)",
    "cluster_id": "sa1_moving_loads_max_bm_derivation",
    "repeated": True,
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "repeat_multiplier": "3x",
    "question": "A load of 10 kN/m of length 3m moves from left-to-right on a simply supported beam of 12 m span. Draw Influence line for RB and SF at section X 3m from left support. Also determine maximum BM and maximum shear forces at a section X.",
    "solution": sol_23_3b
})

# 9. 2023-Q3c
sol_23_3c = (
    format_row(1, "Criteria for Maximum BM and SF Under Moving Concentrated Load Train", [
        {"content": "<strong>(i) Maximum Shear Force at a Section:</strong> The maximum positive shear force occurs when the leading wheel is placed directly at the section and all remaining loads lie to the right on the positive ILD loop. If the wheel crosses the section, shear drops abruptly by the wheel magnitude."},
        {"content": "<strong>(ii) Maximum Bending Moment at a Given Section $X$:</strong> Occurs under one of the wheel loads when the load system satisfies the rate of change condition:<br>$$\\frac{W_{\\text{left}}}{x} = \\frac{W_{\\text{right}}}{L - x} = \\frac{W_{\\text{total}}}{L}$$<br>As the critical wheel passes the section, average load to the left changes from less than to greater than the average load on the total span."}
    ]) +
    format_row(2, "Absolute Maximum Bending Moment on Span", [
        {"content": "<strong>Absolute Maximum BM Criterion:</strong> The absolute maximum bending moment across the entire span occurs under a critical load $W_k$ (usually the heavy load closest to the resultant $R$) when the center of the span bisects the distance between the critical load and the resultant $R$:<br>$$\\text{Distance of } W_k \\text{ from center} = \\text{Distance of } R \\text{ from center} = \\frac{d}{2}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">Center of span bisects distance between load $W_k$ and resultant $R$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q3c",
    "year": "2023",
    "q_no": "Q.3 (c)",
    "unit": 4,
    "unit_name": "",
    "marks": 7,
    "type": "Theory",
    "co": "CO4",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Rolling Wheel Load Trains & Absolute Maximum Bending Moment",
    "cluster_id": "sa1_rolling_point_loads_wheel_trains",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "A simply supported beam is subjected to Moving multiple point loads. Explain all conditions with neat sketch to calculate maximum BM and SF at a section X at distance x from left support. Also explain conditions to obtained absolute maximum values of BM and SF.",
    "solution": sol_23_3c
})

# 10. 2023-Q4a
sol_23_4a = (
    format_row(1, "General Cable Theorem & Pulley vs Saddle", [
        {"content": "<strong>(i) General Cable Theorem:</strong> At any point on a flexible cable subjected to vertical loads, the product of horizontal tension component ($H$) and vertical sag ($y$) equals the simple beam bending moment ($M_x$) at that section: $H \\cdot y = M_x$. The cable profile mirrors the beam bending moment diagram."},
        {"content": "<strong>(ii) Pulley vs Saddle Support:</strong> Guide pulleys maintain equal tension ($T_1 = T_2$), producing unbalanced horizontal thrust on the tower when anchor cables are inclined differently ($H_{\\text{pier}} = T(\\cos\\theta_1 - \\cos\\theta_2)$). Saddles on roller bearings eliminate horizontal forces ($H_{\\text{pier}} = 0$) by equalizing horizontal tension components ($H_1 = H_2 = H$), delivering pure vertical axial compression to the pier.", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q4a",
    "year": "2023",
    "q_no": "Q.4 (a)",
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
    "question": "Explain any one: (i) General Cable Theorem (ii) Pulley and saddle.",
    "solution": sol_23_4a
})

# 11. 2023-Q4b
sol_23_4b = (
    format_row(1, "Arch Data & Support Reactions", [
        {"content": "<strong>Arch Geometry:</strong> Span $L = 20\\text{ m}$, rise $r = 4\\text{ m}$. Loading: UDL $w = 8\\text{ kN/m}$ on right half span from $x = 10\\text{ m}$ to $20\\text{ m}$."},
        {"content": "<strong>Vertical Reactions:</strong><br>&bull; Taking moments about $A$: $V_B(20) = 8(10)(15) = 1200 \\implies V_B = 60.0\\text{ kN}$.<br>&bull; $V_A = 80 - 60 = 20.0\\text{ kN}$."},
        {"content": "<strong>Horizontal Reaction Thrust ($H$):</strong> Take moment about crown hinge $C$ for left unloaded half ($M_C = 0$):<br>$$V_A(10) - H(r) = 0 \\implies 20(10) - H(4) = 0 \\implies 4 H = 200 \\implies H = 50.0\\text{ kN}$$"}
    ]) +
    format_row(2, "Bending Moment, Normal Thrust & Radial Shear at $x = 5\\text{ m}$", [
        {"content": "<strong>Arch Section at $x = 5\\text{ m}$ from left:</strong><br>&bull; Arch height: $y = \\frac{4(4)}{(20)^2} (5)(15) = \\frac{16 \\times 75}{400} = 3.0\\text{ m}$.<br>&bull; Slope: $\\tan\\theta = \\frac{4(4)}{(20)^2} (20 - 2 \\times 5) = \\frac{160}{400} = 0.40 \\implies \\theta = 21.80^\\circ$ ($\\cos\\theta = 0.9285, \\sin\\theta = 0.3714$).<br>&bull; Beam moment: $M_0 = V_A(5) = 20(5) = 100\\text{ kN}\\cdot\\text{m}$.<br>&bull; Arch Bending Moment: $M_5 = M_0 - H y = 100 - 50(3.0) = 100 - 150 = -50.0\\text{ kN}\\cdot\\text{m}$ (hogging)."},
        {"content": "<strong>Normal Thrust and Radial Shear:</strong> Net beam shear $V_x = V_A = 20\\text{ kN}$:<br>&bull; Normal Thrust: $N = H \\cos\\theta + V_x \\sin\\theta = 50(0.9285) + 20(0.3714) = 46.42 + 7.43 = 53.85\\text{ kN}$.<br>&bull; Radial Shear: $S = V_x \\cos\\theta - H \\sin\\theta = 20(0.9285) - 50(0.3714) = 18.57 - 18.57 = 0.0\\text{ kN}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$V_A = 20\\text{ kN}, V_B = 60\\text{ kN}, H = 50\\text{ kN}$; At $5\\text{ m}$: $M = -50\\text{ kN}\\cdot\\text{m}, N = 53.85\\text{ kN}, S = 0$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q4b",
    "year": "2023",
    "q_no": "Q.4 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "cluster_id": "sa1_three_hinged_parabolic_arches",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "A parabolic arch hinged at the springings and crown has a span of 20 m. The central rise of the arch is 4 m. It is loaded with a uniformly distributed load of intensity 8 kN/m on the right 10 m length. Calculate: (i) The direction and magnitude of reactions at the hinged supports, (ii) The Bending moment, Normal thrust and Shear at 5 m left end, (iii) Maximum positive and negative bending moment.",
    "solution": sol_23_4b
})

# 12. 2023-Q5a
sol_23_5a = (
    format_row(1, "Components of Three-Hinged Cable Suspension Bridge", [
        {"content": "<strong>Primary Structural Components:</strong><br>&bull; <strong>Main Suspension Cable:</strong> High-tensile steel cable carrying the deck through flexible vertical hangers under pure tension.<br>&bull; <strong>Three-Hinged Stiffening Girder:</strong> Hinged at two supports and at the center of span to distribute moving live loads uniformly to suspenders.<br>&bull; <strong>Vertical Suspenders (Hangers):</strong> Closely spaced wire ropes transmitting deck loads to the main cable.<br>&bull; <strong>Towers & Pier Saddles:</strong> Support cables at high elevation and transfer compressive forces to foundations.<br>&bull; <strong>Anchorages:</strong> Heavy concrete anchor blocks embedded in ground to secure backstay cables.", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q5a",
    "year": "2023",
    "q_no": "Q.5 (a)",
    "unit": 5,
    "unit_name": "",
    "marks": 4,
    "type": "Theory",
    "co": "CO5",
    "bl": "BL2",
    "pi": "1.1.1",
    "topic": "Suspension Bridges with Three-Hinged Stiffening Girders",
    "cluster_id": "sa1_suspension_bridges_stiffening_girders",
    "repeated": True,
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "repeat_multiplier": "4x",
    "question": "Draw a neat sketch of a three hinged cable suspension bridge showing all components. Also explain its behavior with the help of free body diagram.",
    "solution": sol_23_5a
})

# 13. 2023-Q5b
sol_23_5b = (
    format_row(1, "Cable at Different Levels - Coordinates & Low Point", [
        {"content": "<strong>Coordinates:</strong> $A(0, 6)$, $B(80, 10)$. Span $L = 80\\text{ m}$. Vertical level difference $= 10 - 6 = 4\\text{ m}$. Lowest point of cable is $6\\text{ m}$ below $A$ ($h_1 = 6\\text{ m}$). Dip below $B$ is $h_2 = 6 + 4 = 10\\text{ m}$. UDL $w = 4\\text{ kN/m}$."},
        {"content": "<strong>Horizontal Distances from Low Point ($l_1, l_2$):</strong><br>$$l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{80 \\sqrt{6}}{\\sqrt{6} + \\sqrt{10}} = \\frac{80(2.449)}{2.449 + 3.162} = \\frac{195.96}{5.611} = 34.92\\text{ m}$$<br>$$l_2 = 80 - 34.92 = 45.08\\text{ m}$$"}
    ]) +
    format_row(2, "Reactions, Cable Tensions & Total Length", [
        {"content": "<strong>Horizontal Tension Component ($H$):</strong><br>$$H = \\frac{w l_1^2}{2 h_1} = \\frac{4(34.92)^2}{2(6)} = \\frac{4(1219.4)}{12} = 406.47\\text{ kN}$$"},
        {"content": "<strong>Reactions & Tensions:</strong><br>&bull; Vertical reaction at $A$: $V_A = w l_1 = 4(34.92) = 139.68\\text{ kN}$.<br>&bull; Vertical reaction at $B$: $V_B = w l_2 = 4(45.08) = 180.32\\text{ kN}$.<br>&bull; Max tension occurs at higher support $B$: $T_{\\max} = \\sqrt{H^2 + V_B^2} = \\sqrt{(406.47)^2 + (180.32)^2} = 444.68\\text{ kN}$.<br>&bull; Min tension at lowest point: $T_{\\min} = H = 406.47\\text{ kN}$."},
        {"content": "<strong>Total Length of Cable:</strong><br>$$S = (l_1 + l_2) + \\frac{2}{3} \\frac{h_1^2}{l_1} + \\frac{2}{3} \\frac{h_2^2}{l_2} = 80 + \\frac{2}{3}\\frac{(6)^2}{34.92} + \\frac{2}{3}\\frac{(10)^2}{45.08} = 80 + 0.687 + 1.479 = 82.17\\text{ m}$$<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">$H = 406.47\\text{ kN}, T_{\\max} = 444.68\\text{ kN}, T_{\\min} = 406.47\\text{ kN}$; Length $S = 82.17\\text{ m}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q5b",
    "year": "2023",
    "q_no": "Q.5 (b)",
    "unit": 5,
    "unit_name": "",
    "marks": 10,
    "type": "Numerical",
    "co": "CO5",
    "bl": "BL3",
    "pi": "1.1.2",
    "topic": "Cables Supported at Different Elevations",
    "cluster_id": "sa1_cable_supports_different_levels",
    "repeated": True,
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "repeat_multiplier": "2x",
    "question": "A uniform cable carrying udl of 4 kN/m, is supported at two levels A and B. Horizontal and vertical Coordinates of A and B are (0,6) and (80,10). Vertical distance between A and lowest point of cable is 6m below A. Determine: (i) Vertical and horizontal components of reactions at A and B, (ii) Maximum and Minimum tension in cable, (iii) Length of Cable.",
    "solution": sol_23_5b
})

# 14. 2023-Q5c_OR
sol_23_5c = (
    format_row(1, "Stiffening Girder & Point Load Data", [
        {"content": "<strong>Bridge Data:</strong> Span $L = 50\\text{ m}$, dip $h = 5\\text{ m}$. Dead load $w_d = 8\\text{ kN/m}$. Concentrated live load $W = 100\\text{ kN}$ at distance $x_1 = 8\\text{ m}$ from left hinge."},
        {"content": "<strong>Dead Load Invariance:</strong> Dead load of girder is completely balanced by the initial suspender pull. Hence, dead load produces zero bending moment and zero shear force in the stiffening girder."},
        {"content": "<strong>Horizontal Tension Induced by Live Load ($H_L$):</strong><br>$$H_L = \\frac{M_{0,C}}{h} = \\frac{W x_1}{2h} = \\frac{100(8)}{2(5)} = 80.0\\text{ kN}$$<br>&bull; Dead load horizontal tension: $H_d = \\frac{w_d L^2}{8h} = \\frac{8(50)^2}{8(5)} = 500.0\\text{ kN}$.<br>&bull; Total Horizontal Tension: $H = 500 + 80 = 580.0\\text{ kN}$."}
    ]) +
    format_row(2, "Bending Moment & Shear Force at $x = 10\\text{ m}$", [
        {"content": "<strong>Girder Moment at Section $x = 10\\text{ m}$:</strong><br>&bull; Point load $100\\text{ kN}$ is at $8\\text{ m}$ (to the left of $10\\text{ m}$).<br>&bull; Simply supported beam left reaction: $V_{0,A} = \\frac{100(50 - 8)}{50} = 84.0\\text{ kN}$.<br>&bull; Beam moment: $M_0 = 84(10) - 100(10 - 8) = 840 - 200 = 640.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Cable dip at $10\\text{ m}$: $y = \\frac{4(5)}{(50)^2} (10)(40) = \\frac{20 \\times 400}{2500} = 3.20\\text{ m}$.<br>&bull; Moment relief: $H_L \\cdot y = 80.0 \\times 3.20 = 256.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net Girder Bending Moment: $M = 640 - 256 = +384.0\\text{ kN}\\cdot\\text{m}$ (sagging)."},
        {"content": "<strong>Girder Shear Force at $x = 10\\text{ m}$:</strong><br>&bull; Upward pull $q = \\frac{8 H_L h}{L^2} = \\frac{8(80)(5)}{(50)^2} = 1.28\\text{ kN/m}$.<br>&bull; Net Shear: $V = (84 - 100) + 1.28(10) = -16.0 + 12.8 = -3.20\\text{ kN}$.<br>&bull; Maximum Cable Tension: $T_{\\max} = H \\sqrt{1 + 16 (h/L)^2} = 580 \\sqrt{1 + 16(0.1)^2} = 580 \\sqrt{1.16} = 624.7\\text{ kN}$.<br><span class=\"sol-ans-tag\"><span class=\"sol-ans-tag-dot\"></span>Ans</span> <span class=\"sol-badge-safe\">At $10\\text{ m}$: $M = 384.0\\text{ kN}\\cdot\\text{m}, V = -3.20\\text{ kN}$; Max Cable Tension $T = 624.7\\text{ kN}$</span>", "final": True}
    ])
)

questions_2023.append({
    "id": "2023-Q5c_OR",
    "year": "2023",
    "q_no": "Q.5 (c) OR",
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
    "question": "A suspension cable of 50 m span and 5 m dip is stiffened by a three-hinged girder. The dead load of the girder and the deck is 8 kN/m. Find Shear force and Bending moment in the girder at a section 10 m from left hand hinge when a concentrated load of 100 kN is placed at 8 m from the left end. Also find the maximum tension in the cable.",
    "solution": sol_23_5c
})
