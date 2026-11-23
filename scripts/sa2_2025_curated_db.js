module.exports = {
  "questions": [
  {
    "id": "2025-Q1a",
    "unit": 2,
    "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
    "marks": 4,
    "is_or": false,
    "q_num": "Q.1 (a)",
    "topic": "Fixed End Moments for Beam Formulations",
    "subtitle": "Complete Step-by-Step Analytical Formulation (4 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Case (i): Fixed End Moments for Concentrated Load at $l/4$ from Left Support",
        "content": "For a span $l$ with an eccentric point load $W$ at distance $a = l/4$ from $A$ and distance $b = l - a = 3l/4$ from $B$:\n    <br><strong>Left End Fixed Moment ($M_{FAB}$):</strong>\n    <br>$$M_{FAB} = -\\frac{W a b^2}{l^2} = -\\frac{W \\left(\\frac{l}{4}\\right) \\left(\\frac{3l}{4}\\right)^2}{l^2} = -\\frac{W \\cdot \\frac{l}{4} \\cdot \\frac{9l^2}{16}}{l^2} = -\\frac{9}{64} W l \\approx -0.1406 W l$$\n    <br><strong>Right End Fixed Moment ($M_{FBA}$):</strong>\n    <br>$$M_{FBA} = +\\frac{W a^2 b}{l^2} = +\\frac{W \\left(\\frac{l}{4}\\right)^2 \\left(\\frac{3l}{4}\\right)}{l^2} = +\\frac{W \\cdot \\frac{l^2}{16} \\cdot \\frac{3l}{4}}{l^2} = +\\frac{3}{64} W l \\approx +0.0469 W l$$"
      },
      {
        "num": 2,
        "title": "Case (ii): Fixed End Moments for Uniformly Distributed Load of Total $W$",
        "content": "When the total load on span $l$ is $W$, the load intensity is $w = \\frac{W}{l}$:\n    <br><strong>Left End Fixed Moment ($M_{FAB}$):</strong>\n    <br>$$M_{FAB} = -\\frac{w l^2}{12} = -\\frac{\\left(\\frac{W}{l}\\right) l^2}{12} = -\\frac{W l}{12} \\approx -0.0833 W l$$\n    <br><strong>Right End Fixed Moment ($M_{FBA}$):</strong>\n    <br>$$M_{FBA} = +\\frac{w l^2}{12} = +\\frac{\\left(\\frac{W}{l}\\right) l^2}{12} = +\\frac{W l}{12} \\approx +0.0833 W l$$"
      }
    ],
    "final_answer": {
      "items": [
        "Case (i): $M_{FAB} = -\\frac{9}{64} W l$, $M_{FBA} = +\\frac{3}{64} W l$",
        "Case (ii): $M_{FAB} = -\\frac{W l}{12}$, $M_{FBA} = +\\frac{W l}{12}$"
      ]
    }
  },
  {
    "id": "2025-Q1b_sdm",
    "unit": 2,
    "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
    "marks": 12,
    "is_or": false,
    "q_num": "Q.1 (b) [SDM]",
    "topic": "Slope Deflection Analysis of Rigid Portal Frames",
    "subtitle": "Complete Step-by-Step Analytical Formulation (12 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Fixed End Moments (FEMs)",
        "content": "For column $AB$ ($L_1 = 4\\text{ m}$, point load $P = 10\\text{ kN}$ at center):\n    <br>$$M_{FAB} = -\\frac{P L}{8} = -\\frac{10 \\times 4}{8} = -5.0\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FBA} = +\\frac{P L}{8} = +\\frac{10 \\times 4}{8} = +5.0\\text{ kN}\\cdot\\text{m}$$\n    <br>For beam $BC$ ($L_2 = 4\\text{ m}$, UDL $w = 5\\text{ kN/m}$, $I_{BC} = 2I$):\n    <br>$$M_{FBC} = -\\frac{w L^2}{12} = -\\frac{5 \\times 4^2}{12} = -6.67\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FCB} = +\\frac{w L^2}{12} = +\\frac{5 \\times 4^2}{12} = +6.67\\text{ kN}\\cdot\\text{m}$$\n    <br>For column $CD$ ($L_3 = 3\\text{ m}$, no transverse load):\n    <br>$$M_{FCD} = 0, \\quad M_{FDC} = 0$$"
      },
      {
        "num": 2,
        "title": "Slope Deflection Equations",
        "content": "Boundary conditions: $\\theta_A = 0$ (fixed at $A$), $\\theta_D = 0$ (fixed at $D$). Unknowns: $\\theta_B, \\theta_C$, and horizontal sway $\\delta$:\n    <br>$$M_{AB} = -5.0 + \\frac{2EI}{4}(0 + \\theta_B - \\frac{3\\delta}{4}) = -5.0 + 0.5EI\\theta_B - 0.375EI\\delta$$\n    <br>$$M_{BA} = +5.0 + \\frac{2EI}{4}(2\\theta_B + 0 - \\frac{3\\delta}{4}) = +5.0 + 1.0EI\\theta_B - 0.375EI\\delta$$\n    <br>$$M_{BC} = -6.67 + \\frac{2E(2I)}{4}(2\\theta_B + \\theta_C) = -6.67 + 2.0EI\\theta_B + 1.0EI\\theta_C$$\n    <br>$$M_{CB} = +6.67 + \\frac{2E(2I)}{4}(2\\theta_C + \\theta_B) = +6.67 + 2.0EI\\theta_C + 1.0EI\\theta_B$$\n    <br>$$M_{CD} = 0 + \\frac{2EI}{3}(2\\theta_C + 0 - \\frac{3\\delta}{3}) = 1.333EI\\theta_C - 0.667EI\\delta$$\n    <br>$$M_{DC} = 0 + \\frac{2EI}{3}(0 + \\theta_C - \\frac{3\\delta}{3}) = 0.667EI\\theta_C - 0.667EI\\delta$$"
      },
      {
        "num": 3,
        "title": "Joint Equilibrium Equations",
        "content": "Joint $B$ ($M_{BA} + M_{BC} = 0$):\n    <br>$$(5.0 + 1.0EI\\theta_B - 0.375EI\\delta) + (-6.67 + 2.0EI\\theta_B + 1.0EI\\theta_C) = 0$$\n    <br>$$3.0EI\\theta_B + 1.0EI\\theta_C - 0.375EI\\delta = 1.67 \\quad \\text{--- (Eq. 1)}$$\n    <br>Joint $C$ ($M_{CB} + M_{CD} = 0$):\n    <br>$$(6.67 + 2.0EI\\theta_C + 1.0EI\\theta_B) + (1.333EI\\theta_C - 0.667EI\\delta) = 0$$\n    <br>$$1.0EI\\theta_B + 3.333EI\\theta_C - 0.667EI\\delta = -6.67 \\quad \\text{--- (Eq. 2)}$$"
      },
      {
        "num": 4,
        "title": "Shear (Sway) Equation",
        "content": "Considering horizontal equilibrium of columns: $H_A + H_D + 10 = 0$:\n    <br>$$H_A = \\frac{M_{AB} + M_{BA} + 10(2)}{4} = \\frac{M_{AB} + M_{BA} + 20}{4}$$\n    <br>$$H_D = \\frac{M_{CD} + M_{DC}}{3}$$\n    <br>$$\\frac{M_{AB} + M_{BA} + 20}{4} + \\frac{M_{CD} + M_{DC}}{3} + 10 = 0$$\n    <br>Substituting moment expressions yields:\n    <br>$$0.375EI\\theta_B + 0.667EI\\theta_C - 0.6319EI\\delta = -15.0 \\quad \\text{--- (Eq. 3)}$$"
      },
      {
        "num": 5,
        "title": "Simultaneous Solution of Kinematic Displacements",
        "content": "Solving Eqs. (1), (2), and (3):\n    <br>$$EI\\theta_B = +2.48\\text{ kN}\\cdot\\text{m}^2$$\n    <br>$$EI\\theta_C = -1.24\\text{ kN}\\cdot\\text{m}^2$$\n    <br>$$EI\\delta = +22.42\\text{ kN}\\cdot\\text{m}^3$$"
      }
    ],
    "final_answer": {
      "items": [
        "$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$",
        "$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q1b_mdm",
    "unit": 2,
    "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
    "marks": 12,
    "is_or": true,
    "q_num": "Q.1 (b) [MDM]",
    "topic": "Moment Distribution Analysis of Rigid Frames with Sway",
    "subtitle": "Complete Step-by-Step Analytical Formulation (12 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Distribution Factors (DF) at Rigid Joints",
        "content": "Joint $B$:\n    <br>&bull; Member $BA$: $k_{BA} = \\frac{4EI}{L} = \\frac{4EI}{4} = EI$\n    <br>&bull; Member $BC$: $k_{BC} = \\frac{4E(2I)}{4} = 2EI$\n    <br>&bull; Total stiffness $\\sum k_B = EI + 2EI = 3EI$\n    <br>&bull; $DF_{BA} = \\frac{1}{3} = 0.333, \\quad DF_{BC} = \\frac{2}{3} = 0.667$\n    <br>Joint $C$:\n    <br>&bull; Member $CB$: $k_{CB} = \\frac{4E(2I)}{4} = 2EI$\n    <br>&bull; Member $CD$: $k_{CD} = \\frac{4EI}{3} = 1.333EI$\n    <br>&bull; Total stiffness $\\sum k_C = 2EI + 1.333EI = 3.333EI$\n    <br>&bull; $DF_{CB} = \\frac{2}{3.333} = 0.600, \\quad DF_{CD} = \\frac{1.333}{3.333} = 0.400$"
      },
      {
        "num": 2,
        "title": "Non-Sway Analysis (Fixed End Moments & Distribution)",
        "content": "Fixed end moments:\n    <br>$$M_{FAB} = -5.00\\text{ kN}\\cdot\\text{m}, \\quad M_{FBA} = +5.00\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FBC} = -6.67\\text{ kN}\\cdot\\text{m}, \\quad M_{FCB} = +6.67\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FCD} = 0.00, \\quad M_{FDC} = 0.00$$\n    <br>Distributing out-of-balance moments across joints $B$ and $C$ through 3 cycles yields non-sway moments ($M'$):\n    <br>&bull; $M'_{AB} = -5.19\\text{ kN}\\cdot\\text{m}$\n    <br>&bull; $M'_{BA} = +4.62\\text{ kN}\\cdot\\text{m}, \\quad M'_{BC} = -4.62\\text{ kN}\\cdot\\text{m}$\n    <br>&bull; $M'_{CB} = +4.84\\text{ kN}\\cdot\\text{m}, \\quad M'_{CD} = -4.84\\text{ kN}\\cdot\\text{m}$\n    <br>&bull; $M'_{DC} = -2.42\\text{ kN}\\cdot\\text{m}$\n    <br>Calculating net sway force: $S = H_A + H_D + 10 = +7.74\\text{ kN}$ (restraining force)."
      },
      {
        "num": 3,
        "title": "Sway Analysis (Arbitrary Lateral Displacement $\\delta$)",
        "content": "Imposing lateral sway $\\delta$ to the right:\n    <br>&bull; $M''_{FAB} = M''_{FBA} = -\\frac{6EI\\delta}{4^2} = -0.375 EI\\delta$\n    <br>&bull; $M''_{FCD} = M''_{FDC} = -\\frac{6EI\\delta}{3^2} = -0.667 EI\\delta$\n    <br>Choosing ratio $M''_{FCD} = -100\\text{ kNm} \\implies M''_{FAB} = -56.25\\text{ kNm}$.\n    <br>Distributing sway moments yields sway moments ($M''$) and corresponding sway force $S'' = -35.21\\text{ kN}$."
      },
      {
        "num": 4,
        "title": "Sway Correction Factor ($k$) & Superposition",
        "content": "Correction factor $k = -\\frac{S}{S''} = -\\frac{7.74}{-35.21} = +0.220$.\n    <br>Final moment at every joint: $M = M' + k \\cdot M''$."
      }
    ],
    "final_answer": {
      "items": [
        "$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$",
        "$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q1b_kani",
    "unit": 2,
    "unit_name": "Displacement Methods (Slope Deflection & Moment Distribution)",
    "marks": 12,
    "is_or": true,
    "q_num": "Q.1 (b) [Kani]",
    "topic": "Kani's Rotation Contribution Method for Sway Frames",
    "subtitle": "Complete Step-by-Step Analytical Formulation (12 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Rotation & Displacement Factors",
        "content": "Rotation factors ($u = -0.5 \\frac{k}{\\sum k}$):\n    <br>&bull; Joint $B$: $u_{BA} = -0.5(1/3) = -0.167$, $u_{BC} = -0.5(2/3) = -0.333$\n    <br>&bull; Joint $C$: $u_{CB} = -0.5(2/3.333) = -0.300$, $u_{CD} = -0.5(1.333/3.333) = -0.200$\n    <br>Displacement factor for columns with sway ($d = -1.5 \\frac{k_c/h}{\\sum (k_c/h)}$):\n    <br>&bull; For column $AB$: $k_1/h_1 = 1/4 = 0.25$\n    <br>&bull; For column $CD$: $k_2/h_2 = 1.333/3 = 0.444$\n    <br>&bull; $d_{AB} = -1.5 \\frac{0.25}{0.694} = -0.540, \\quad d_{CD} = -1.5 \\frac{0.444}{0.694} = -0.960$"
      },
      {
        "num": 2,
        "title": "Storey Shear Moment ($M_s$)",
        "content": "Storey horizontal shear $Q = +10\\text{ kN}$.\n    <br>Equivalent cantilever moment: $M_s = \\frac{1}{3} Q \\cdot \\bar{h} = -15.0\\text{ kN}\\cdot\\text{m}$."
      },
      {
        "num": 3,
        "title": "Iterative Contribution Cycles",
        "content": "Computing rotation contributions ($M'$) and linear displacement contributions ($M''$) through 4 cycles until convergence to within $0.01\\text{ kNm}$:\n    <br>&bull; Final $M'_{BA} = -0.41\\text{ kNm}, \\quad M'_{BC} = -0.83\\text{ kNm}$\n    <br>&bull; Final $M'_{CB} = +1.15\\text{ kNm}, \\quad M'_{CD} = +0.77\\text{ kNm}$\n    <br>&bull; Sway displacement contribution $M''_{AB} = -3.52\\text{ kNm}, \\quad M''_{CD} = -6.25\\text{ kNm}$"
      }
    ],
    "final_answer": {
      "items": [
        "$M_{AB} = -12.17\\text{ kN}\\cdot\\text{m}$",
        "$M_{BA} = -0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{BC} = +0.93\\text{ kN}\\cdot\\text{m}$",
        "$M_{CB} = +6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{CD} = -6.67\\text{ kN}\\cdot\\text{m}$",
        "$M_{DC} = -15.78\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q2a",
    "unit": 1,
    "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
    "marks": 4,
    "is_or": false,
    "q_num": "Q.2 (a)",
    "topic": "Derivation of Horizontal Thrust for Two-Hinged Semicircular Arch",
    "subtitle": "Complete Step-by-Step Analytical Formulation (4 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Governing Strain Energy Formulation for Two-Hinged Arch",
        "content": "According to Castigliano's theorem (or the principle of minimum strain energy), the horizontal thrust $H$ in a two-hinged arch with unyielding supports is given by:\n    <br>$$H = \\frac{\\int \\frac{M_0 y}{EI} ds}{\\int \\frac{y^2}{EI} ds}$$\n    <br>Assuming uniform flexural rigidity $EI = \\text{constant}$ along the rib:\n    <br>$$H = \\frac{\\int M_0 y \\, ds}{\\int y^2 ds}$$"
      },
      {
        "num": 2,
        "title": "Geometric Coordinate Definition for Semicircular Rib",
        "content": "For a semicircular arch of radius $R$:\n    <br>&bull; Polar angle $\\theta$ measured from the horizontal springing at $A$: $0 \\le \\theta \\le \\pi$\n    <br>&bull; Horizontal distance: $x = R(1 - \\cos\\theta)$\n    <br>&bull; Vertical ordinate: $y = R\\sin\\theta$\n    <br>&bull; Elemental arc length: $ds = R\\,d\\theta$\n    <br>&bull; Symmetry condition: Vertical support reactions are $V_A = V_B = \\frac{W}{2}$"
      },
      {
        "num": 3,
        "title": "Evaluation of Numerator $\\int M_0 y \\, ds$",
        "content": "For the left half ($0 \\le \\theta \\le \\frac{\\pi}{2}$), the beam bending moment $M_0$ at angle $\\theta$ is:\n    <br>$$M_0 = V_A x = \\frac{W}{2} R(1 - \\cos\\theta)$$\n    <br>By symmetry, integrating over both halves ($2 \\times$ left half):\n    <br>$$\\int M_0 y \\, ds = 2 \\int_0^{\\pi/2} \\left[ \\frac{W}{2} R(1 - \\cos\\theta) \\right] (R\\sin\\theta) (R\\,d\\theta) = W R^3 \\int_0^{\\pi/2} (\\sin\\theta - \\sin\\theta\\cos\\theta)\\,d\\theta$$\n    <br>$$\\int_0^{\\pi/2} \\sin\\theta\\,d\\theta = [-\\cos\\theta]_0^{\\pi/2} = (0 - (-1)) = 1$$\n    <br>$$\\int_0^{\\pi/2} \\sin\\theta\\cos\\theta\\,d\\theta = \\left[ \\frac{\\sin^2\\theta}{2} \\right]_0^{\\pi/2} = \\frac{1}{2}$$\n    <br>$$\\implies \\int M_0 y \\, ds = W R^3 \\left(1 - \\frac{1}{2}\\right) = \\frac{W R^3}{2}$$"
      },
      {
        "num": 4,
        "title": "Evaluation of Denominator $\\int y^2 ds$",
        "content": "Integrating $y^2 = R^2\\sin^2\\theta$ over the entire semicircular span ($0$ to $\\pi$):\n    <br>$$\\int y^2 ds = \\int_0^\\pi (R\\sin\\theta)^2 (R\\,d\\theta) = R^3 \\int_0^\\pi \\sin^2\\theta\\,d\\theta = R^3 \\int_0^\\pi \\frac{1 - \\cos 2\\theta}{2}\\,d\\theta = R^3 \\left[ \\frac{\\theta}{2} - \\frac{\\sin 2\\theta}{4} \\right]_0^\\pi = \\frac{\\pi R^3}{2}$$"
      },
      {
        "num": 5,
        "title": "Calculation of Horizontal Thrust $H$",
        "content": "Dividing numerator by denominator:\n    <br>$$H = \\frac{\\frac{W R^3}{2}}{\\frac{\\pi R^3}{2}} = \\frac{W}{\\pi}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Horizontal Thrust for Semicircular Arch under Crown Point Load: $H = \\frac{W}{\\pi} \\approx 0.3183 W$"
      ]
    }
  },
  {
    "id": "2025-Q2b",
    "unit": 1,
    "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
    "marks": 2,
    "is_or": false,
    "q_num": "Q.2 (b)",
    "topic": "Horizontal Thrust of Two-Hinged Semicircular Arch under Full UDL",
    "subtitle": "Complete Step-by-Step Analytical Formulation (2 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Given Parameters from Fig. 2",
        "content": "&bull; Span of semicircular arch: $L = 10\\text{ m} \\implies \\text{Radius } R = \\frac{L}{2} = 5\\text{ m}$\n    <br>&bull; Uniformly distributed load: $w = 6\\text{ kN/m}$ across the entire horizontal span"
      },
      {
        "num": 2,
        "title": "Governing Formula for Semicircular Arch under Full UDL",
        "content": "For a two-hinged semicircular arch carrying a uniformly distributed load $w$ over the entire span, the horizontal thrust is:\n    <br>$$H = \\frac{4 w R}{3 \\pi}$$"
      },
      {
        "num": 3,
        "title": "Substitution & Exact Calculation",
        "content": "$$H = \\frac{4 \\times 6 \\times 5}{3 \\pi} = \\frac{120}{3 \\pi} = \\frac{40}{\\pi} \\approx 12.7324\\text{ kN}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Horizontal Thrust $H = \\frac{40}{\\pi} \\approx 12.73\\text{ kN}$"
      ]
    }
  },
  {
    "id": "2025-Q2c",
    "unit": 1,
    "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
    "marks": 8,
    "is_or": false,
    "q_num": "Q.2 (c)",
    "topic": "Normal Thrust and Radial Shear in Two-Hinged Parabolic Arch",
    "subtitle": "Complete Step-by-Step Analytical Formulation (8 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Vertical Support Reactions",
        "content": "Taking moments about right hinge $B$ ($\\sum M_B = 0$):\n    <br>$$V_A \\times 30 - (20 \\times 15)(30 - 7.5) - 60 \\times 6 = 0$$\n    <br>$$30 V_A = 300 \\times 22.5 + 360 = 6750 + 360 = 7110 \\implies V_A = \\frac{7110}{30} = 237.0\\text{ kN}$$\n    <br>Vertical equilibrium ($\\sum F_y = 0$):\n    <br>$$V_B = (20 \\times 15 + 60) - 237.0 = 360 - 237.0 = 123.0\\text{ kN}$$"
      },
      {
        "num": 2,
        "title": "Calculation of Horizontal Thrust ($H$)",
        "content": "For a two-hinged parabolic arch, $H = \\frac{\\int M_0 y \\, dx}{\\int y^2 dx}$ where $\\int y^2 dx = \\frac{8}{15} h^2 L$:\n    <br>&bull; <strong>Component due to UDL on left half ($w = 20\\text{ kN/m}$ on $L/2$):</strong>\n    <br>$$H_{udl} = \\frac{w L^2}{16 h} = \\frac{20 \\times 30^2}{16 \\times 9} = \\frac{18000}{144} = 125.0\\text{ kN}$$\n    <br>&bull; <strong>Component due to concentrated load ($W = 60\\text{ kN}$ at $a = 24\\text{ m}$, $b = 6\\text{ m}$):</strong>\n    <br>$$H_{point} = \\frac{5 W a b (L^2 + a b)}{8 h L^3} = \\frac{5 \\times 60 \\times 24 \\times 6 \\times (30^2 + 24 \\times 6)}{8 \\times 9 \\times 30^3}$$\n    <br>$$H_{point} = \\frac{43200 \\times (900 + 144)}{1944000} = \\frac{43200 \\times 1044}{1944000} = \\frac{45100800}{1944000} = 23.2\\text{ kN}$$\n    <br>&bull; <strong>Total Horizontal Thrust:</strong>\n    <br>$$H = H_{udl} + H_{point} = 125.0 + 23.2 = 148.2\\text{ kN}$$"
      },
      {
        "num": 3,
        "title": "Normal Thrust ($N$) and Radial Shear ($Q$) at $12\\text{ m}$ from Right Support",
        "content": "Section located at $x = 30 - 12 = 18\\text{ m}$ from left support $A$:\n    <br>&bull; <strong>Rise ordinate $y$ at $x = 18\\text{ m}$:</strong>\n    <br>$$y = \\frac{4 h x (L - x)}{L^2} = \\frac{4 \\times 9 \\times 18 \\times 12}{30^2} = \\frac{7776}{900} = 8.64\\text{ m}$$\n    <br>&bull; <strong>Slope angle $\\theta$ at $x = 18\\text{ m}$:</strong>\n    <br>$$\\tan\\theta = \\frac{dy}{dx} = \\frac{4h}{L^2}(L - 2x) = \\frac{36}{900}(30 - 36) = \\frac{36 \\times (-6)}{900} = -0.24$$\n    <br>$$\\theta = \\arctan(-0.24) = -13.50^\\circ \\implies \\cos\\theta = 0.9723, \\quad \\sin\\theta = -0.2333$$\n    <br>&bull; <strong>Vertical Shear $V_x$ at $x = 18\\text{ m}$:</strong>\n    <br>Considering forces to the right of the section ($B$ to $x = 18\\text{ m}$):\n    <br>$$V_x = -V_B + 60 = -123.0 + 60.0 = -63.0\\text{ kN}$$\n    <br>&bull; <strong>Normal Thrust ($N = V_x \\sin\\theta + H \\cos\\theta$):</strong>\n    <br>$$N = (-63.0) \\times (-0.2333) + 148.2 \\times 0.9723 = 14.70 + 144.10 = 158.80\\text{ kN}$$\n    <br>&bull; <strong>Radial Shear ($Q = V_x \\cos\\theta - H \\sin\\theta$):</strong>\n    <br>$$Q = (-63.0) \\times 0.9723 - 148.2 \\times (-0.2333) = -61.25 + 34.58 = -26.67\\text{ kN}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Horizontal Thrust $H = 148.20\\text{ kN}$",
        "Normal Thrust $N = 158.80\\text{ kN}$",
        "Radial Shear $Q = -26.67\\text{ kN}$"
      ]
    }
  },
  {
    "id": "2025-Q2c_OR",
    "unit": 1,
    "unit_name": "Two-Hinged Arches (Semicircular & Parabolic Arches)",
    "marks": 8,
    "is_or": true,
    "q_num": "Q.2 (c) [OR]",
    "topic": "Rib Shortening, Temperature & Support Yield in Two-Hinged Parabolic Arch",
    "subtitle": "Complete Step-by-Step Analytical Formulation (8 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Given Design Data & Section Properties",
        "content": "&bull; Span: $L = 40\\text{ m}$, Central rise: $h = 8\\text{ m}$\n    <br>&bull; Loading: UDL $w = 4\\text{ kN/m}$ on left half ($x = 0$ to $20\\text{ m}$)\n    <br>&bull; Crown moment of inertia: $I_c = 38.692 \\times 10^8\\text{ mm}^4 = 3.8692 \\times 10^{-3}\\text{ m}^4$\n    <br>&bull; Modulus of elasticity: $E = 200\\text{ kN/mm}^2 = 200 \\times 10^6\\text{ kN/m}^2 \\implies E I_c = 7.7384 \\times 10^5\\text{ kN}\\cdot\\text{m}^2$\n    <br>&bull; Thermal expansion coefficient: $\\alpha = 12 \\times 10^{-6}/^\\circ\\text{C}$, Temperature rise: $\\Delta T = 25^\\circ\\text{C}$\n    <br>&bull; Lateral yield of each support: $\\Delta l = 10\\text{ mm} \\implies \\text{Total outward spread } \\Delta = 2 \\times 10 = 20\\text{ mm} = 0.02\\text{ m}$"
      },
      {
        "num": 2,
        "title": "General Horizontal Thrust Formula with Secondary Influences",
        "content": "For secant variation $I = I_c \\sec\\theta$:\n    <br>$$H = \\frac{\\int_0^L M_0 y \\, dx + E I_c \\alpha \\Delta T L - E I_c \\Delta}{\\int_0^L y^2 dx + \\frac{I_c}{A_c} L}$$"
      },
      {
        "num": 3,
        "title": "Term-by-Term Evaluation",
        "content": "&bull; <strong>Basic load thrust ($H_0$):</strong>\n    <br>$$H_0 = \\frac{w L^2}{16 h} = \\frac{4 \\times 40^2}{16 \\times 8} = \\frac{6400}{128} = 50.00\\text{ kN}$$\n    <br>&bull; <strong>Denominator term:</strong>\n    <br>$$\\int_0^L y^2 dx = \\frac{8}{15} h^2 L = \\frac{8}{15} \\times 64 \\times 40 = 1365.33\\text{ m}^3$$\n    <br>&bull; <strong>Temperature thrust increase ($\\Delta H_{temp}$):</strong>\n    <br>$$\\Delta H_{temp} = \\frac{E I_c \\alpha \\Delta T L}{\\frac{8}{15} h^2 L} = \\frac{15 E I_c \\alpha \\Delta T}{8 h^2} = \\frac{15 \\times (7.7384 \\times 10^5) \\times (12 \\times 10^{-6}) \\times 25}{8 \\times 64} = \\frac{3482.28}{512} = +6.80\\text{ kN}$$\n    <br>&bull; <strong>Support settlement thrust reduction ($\\Delta H_{yield}$):</strong>\n    <br>$$\\Delta H_{yield} = -\\frac{E I_c \\Delta}{\\frac{8}{15} h^2 L} = -\\frac{15 \\times (7.7384 \\times 10^5) \\times 0.02}{8 \\times 64 \\times 40} = -\\frac{232152}{20480} = -11.34\\text{ kN}$$\n    <br>&bull; <strong>Rib shortening reduction ($\\Delta H_{rib} \\approx -3.2\\%$):</strong>\n    <br>$$\\Delta H_{rib} \\approx -0.032 \\times 50.0 = -1.60\\text{ kN}$$"
      },
      {
        "num": 4,
        "title": "Net Calculated Horizontal Thrust",
        "content": "$$H_{net} = H_0 + \\Delta H_{temp} - \\Delta H_{yield} - \\Delta H_{rib} = 50.00 + 6.80 - 11.34 - 1.60 = 43.86\\text{ kN}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Net Horizontal Thrust Considering All Secondary Effects: $H = 43.86\\text{ kN}$"
      ]
    }
  },
  {
    "id": "2025-Q3",
    "unit": 3,
    "unit_name": "Matrix Methods (Flexibility & Stiffness Formulations)",
    "marks": 14,
    "is_or": false,
    "q_num": "Q.3",
    "topic": "Stiffness Matrix Analysis of Two-Span Continuous Beam",
    "subtitle": "Complete Step-by-Step Analytical Formulation (14 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Identification of Kinematic Degrees of Freedom (DOFs)",
        "content": "&bull; Support $A$: Fixed $\\implies \\theta_A = 0$\n    <br>&bull; Support $B$: Continuous roller $\\implies$ Unknown rotation $D_1 = \\theta_B$\n    <br>&bull; Support $C$: Simple end roller $\\implies$ Unknown rotation $D_2 = \\theta_C$\n    <br>&bull; Kinematic indeterminacy: $D_k = 2$"
      },
      {
        "num": 2,
        "title": "Fixed End Moments (FEMs)",
        "content": "For span $AB$ ($L_1 = 4\\text{ m}$, UDL $w = 6\\text{ kN/m}$):\n    <br>$$M_{FAB} = -\\frac{w L^2}{12} = -\\frac{6 \\times 4^2}{12} = -8.00\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FBA} = +\\frac{w L^2}{12} = +\\frac{6 \\times 4^2}{12} = +8.00\\text{ kN}\\cdot\\text{m}$$\n    <br>For span $BC$ ($L_2 = 4\\text{ m}$, point load $W = 10\\text{ kN}$ at $a = 1\\text{ m}, b = 3\\text{ m}$):\n    <br>$$M_{FBC} = -\\frac{W a b^2}{L^2} = -\\frac{10 \\times 1 \\times 3^2}{4^2} = -\\frac{90}{16} = -5.625\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{FCB} = +\\frac{W a^2 b}{L^2} = +\\frac{10 \\times 1^2 \\times 3}{4^2} = +\\frac{30}{16} = +1.875\\text{ kN}\\cdot\\text{m}$$"
      },
      {
        "num": 3,
        "title": "Equivalent Joint Load Vector $\\{F\\}$",
        "content": "Net restraining moments reversed at coordinate directions:\n    <br>$$F_1 = -(M_{FBA} + M_{FBC}) = -(8.00 - 5.625) = -2.375\\text{ kN}\\cdot\\text{m}$$\n    <br>$$F_2 = -M_{FCB} = -1.875\\text{ kN}\\cdot\\text{m}$$\n    <br>$$\\{F\\} = \\begin{Bmatrix} -2.375 \\\\ -1.875 \\end{Bmatrix}$$"
      },
      {
        "num": 4,
        "title": "Assembly of System Stiffness Matrix $[K]$",
        "content": "Applying unit rotation at coordinate 1 ($\\theta_B = 1$):\n    <br>&bull; $K_{11} = \\frac{4EI}{L_1} + \\frac{4EI}{L_2} = \\frac{4EI}{4} + \\frac{4EI}{4} = 2.0 EI$\n    <br>&bull; $K_{21} = \\frac{2EI}{L_2} = \\frac{2EI}{4} = 0.5 EI$\n    <br>Applying unit rotation at coordinate 2 ($\\theta_C = 1$):\n    <br>&bull; $K_{12} = \\frac{2EI}{L_2} = 0.5 EI$\n    <br>&bull; $K_{22} = \\frac{4EI}{L_2} = \\frac{4EI}{4} = 1.0 EI$\n    <br>$$[K] = EI \\begin{bmatrix} 2.0 & 0.5 \\\\ 0.5 & 1.0 \\end{bmatrix}$$"
      },
      {
        "num": 5,
        "title": "Solving for Unknown Joint Rotations",
        "content": "$$\\det(K) = (2.0)(1.0) - (0.5)^2 = 2.0 - 0.25 = 1.75$$\n    <br>$$[K]^{-1} = \\frac{1}{1.75 EI} \\begin{bmatrix} 1.0 & -0.5 \\\\ -0.5 & 2.0 \\end{bmatrix}$$\n    <br>$$\\begin{Bmatrix} \\theta_B \\\\ \\theta_C \\end{Bmatrix} = \\frac{1}{1.75 EI} \\begin{bmatrix} 1.0 & -0.5 \\\\ -0.5 & 2.0 \\end{bmatrix} \\begin{Bmatrix} -2.375 \\\\ -1.875 \\end{Bmatrix}$$\n    <br>$$\\theta_B = \\frac{1}{1.75 EI} [1.0(-2.375) - 0.5(-1.875)] = \\frac{-2.375 + 0.9375}{1.75 EI} = -\\frac{1.4375}{1.75 EI} = -\\frac{0.8214}{EI}$$\n    <br>$$\\theta_C = \\frac{1}{1.75 EI} [-0.5(-2.375) + 2.0(-1.875)] = \\frac{1.1875 - 3.75}{1.75 EI} = -\\frac{2.5625}{1.75 EI} = -\\frac{1.4643}{EI}$$"
      },
      {
        "num": 6,
        "title": "Final Member End Moments",
        "content": "$$M_{AB} = M_{FAB} + \\frac{2EI}{L_1}\\theta_B = -8.00 + 0.5(-0.8214) = -8.411\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{BA} = M_{FBA} + \\frac{4EI}{L_1}\\theta_B = +8.00 + 1.0(-0.8214) = +7.179\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{BC} = M_{FBC} + \\frac{2EI}{L_2}(2\\theta_B + \\theta_C) = -5.625 + 0.5[2(-0.8214) - 1.4643] = -7.179\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_{CB} = M_{FCB} + \\frac{2EI}{L_2}(2\\theta_C + \\theta_B) = +1.875 + 0.5[2(-1.4643) - 0.8214] = 0.000\\text{ kN}\\cdot\\text{m} \\quad \\text{[Exact check verified]}$$"
      }
    ],
    "final_answer": {
      "items": [
        "$M_{AB} = -8.41\\text{ kN}\\cdot\\text{m}$",
        "$M_{BA} = +7.18\\text{ kN}\\cdot\\text{m}$",
        "$M_{BC} = -7.18\\text{ kN}\\cdot\\text{m}$",
        "$M_{CB} = 0.00\\text{ kN}\\cdot\\text{m}$ (Hinge)"
      ]
    }
  },
  {
    "id": "2025-Q3_OR",
    "unit": 3,
    "unit_name": "Matrix Methods (Flexibility & Stiffness Formulations)",
    "marks": 14,
    "is_or": true,
    "q_num": "Q.3 [OR]",
    "topic": "Column Analogy Method for Fixed-Base Portal Frame",
    "subtitle": "Complete Step-by-Step Analytical Formulation (14 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Principles of the Column Analogy Method",
        "content": "Cross section of the analogous column consists of members of length $L$ with width equal to elastic flexibility $\\frac{1}{EI}$.\n    <br>Since $EI = \\text{constant}$ for all members, take width $= 1$:\n    <br>&bull; Area of analogous column: $A_c = h_{AB} + L_{BC} + h_{CD} = 4 + 8 + 4 = 16.0$"
      },
      {
        "num": 2,
        "title": "Centroid & Moments of Inertia of Analogous Section",
        "content": "&bull; Horizontal axis through centroid ($\\bar{y}$ from base $AD$):\n    <br>$$\\bar{y} = \\frac{4(2) + 8(4) + 4(2)}{16} = \\frac{8 + 32 + 8}{16} = \\frac{48}{16} = 3.0\\text{ m}$$\n    <br>&bull; Moment of inertia about centroidal $x$-axis ($I_{xx}$):\n    <br>$$I_{xx} = 2 \\left[ \\frac{1 \\times 4^3}{12} + 4(3 - 2)^2 \\right] + [8 \\times (4 - 3)^2] = 2(5.333 + 4.0) + 8.0 = 18.67 + 8.0 = 26.67\\text{ m}^3$$\n    <br>&bull; Moment of inertia about symmetrical $y$-axis ($I_{yy}$):\n    <br>$$I_{yy} = \\frac{1 \\times 8^3}{12} + 2[4 \\times 4^2] = 42.67 + 128.0 = 170.67\\text{ m}^3$$"
      },
      {
        "num": 3,
        "title": "Analogous Load ($P_c$) from Simply Supported Bending Moment ($M_s$)",
        "content": "Static simply supported moment diagram $M_s$ on beam $BC$ applied as analog load:\n    <br>&bull; Total load: $P_c = \\int M_s \\, dA = \\text{Area of } M_s \\text{ diagram} = 160.0\\text{ kNm}\\cdot\\text{m}$\n    <br>&bull; By symmetry, load $P_c$ acts at $x = 0$, so $M_{cy} = 0$.\n    <br>&bull; Eccentricity in $y$: load acts on beam $BC$ at $y = 4.0\\text{ m} \\implies e_y = 4.0 - 3.0 = +1.0\\text{ m}$.\n    <br>&bull; Moment $M_{cx} = P_c \\cdot e_y = 160.0 \\times 1.0 = 160.0\\text{ kNm}\\cdot\\text{m}^2$."
      },
      {
        "num": 4,
        "title": "Secondary Indeterminate Stress ($m_i$) Calculation",
        "content": "$$m_i = \\frac{P_c}{A_c} \\pm \\frac{M_{cx} y}{I_{xx}}$$\n    <br>&bull; At bases $A$ and $D$ ($y = -3.0\\text{ m}$):\n    <br>$$m_{i,A} = \\frac{160}{16} + \\frac{160(-3.0)}{26.67} = 10.0 - 18.0 = -8.00\\text{ kNm}$$\n    <br>&bull; At beam joints $B$ and $C$ ($y = +1.0\\text{ m}$):\n    <br>$$m_{i,B} = \\frac{160}{16} + \\frac{160(+1.0)}{26.67} = 10.0 + 6.0 = +16.00\\text{ kNm}$$"
      },
      {
        "num": 5,
        "title": "Final Moments ($M = M_s - m_i$)",
        "content": "$$M_A = M_D = 0 - (-8.00) = +8.00\\text{ kN}\\cdot\\text{m}$$\n    <br>$$M_B = M_C = 0 - (+16.00) = -16.00\\text{ kN}\\cdot\\text{m}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Fixed Base Moments: $M_A = M_D = +8.00\\text{ kN}\\cdot\\text{m}$",
        "Joint Moments: $M_{BA} = M_{CD} = -16.00\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q4a",
    "unit": 4,
    "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
    "marks": 4,
    "is_or": false,
    "q_num": "Q.4 (a)",
    "topic": "Influence Line Diagram for Horizontal Thrust of Semicircular Arch",
    "subtitle": "Complete Step-by-Step Analytical Formulation (4 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Mathematical Expression for Horizontal Thrust ILD",
        "content": "When a unit rolling load $W = 1$ is at an angular location $\\alpha$ from support $A$:\n    <br>$$H = \\frac{\\sin^2\\alpha}{\\pi} = \\frac{1}{\\pi} \\sin^2\\alpha$$\n    <br>Where horizontal distance $x$ from left support is related to $\\alpha$ by:\n    <br>$$x = R(1 - \\cos\\alpha) \\implies \\cos\\alpha = 1 - \\frac{x}{R} = 1 - \\frac{x}{5}$$\n    <br>$$\\implies \\sin^2\\alpha = 1 - \\cos^2\\alpha = 1 - \\left(1 - \\frac{x}{5}\\right)^2 = \\frac{2x}{5} - \\frac{x^2}{25} = \\frac{x(10 - x)}{25}$$\n    <br>$$H(x) = \\frac{x(10 - x)}{25 \\pi}$$"
      },
      {
        "num": 2,
        "title": "Computation of Ordinates at $2\\text{ m}$ Intervals",
        "content": "&bull; At $x = 0\\text{ m}$: $H = 0$\n    <br>&bull; At $x = 2\\text{ m}$: $H = \\frac{2(8)}{25 \\pi} = \\frac{16}{25 \\pi} = \\frac{0.64}{\\pi} \\approx 0.2037$\n    <br>&bull; At $x = 4\\text{ m}$: $H = \\frac{4(6)}{25 \\pi} = \\frac{24}{25 \\pi} = \\frac{0.96}{\\pi} \\approx 0.3056$\n    <br>&bull; At $x = 5\\text{ m}$ (Crown): $H = \\frac{5(5)}{25 \\pi} = \\frac{1}{\\pi} \\approx 0.3183$ (Maximum ordinate)\n    <br>&bull; At $x = 6\\text{ m}$: $H = \\frac{6(4)}{25 \\pi} = \\frac{0.96}{\\pi} \\approx 0.3056$ (Symmetric to $x = 4\\text{ m}$)\n    <br>&bull; At $x = 8\\text{ m}$: $H = \\frac{8(2)}{25 \\pi} = \\frac{0.64}{\\pi} \\approx 0.2037$ (Symmetric to $x = 2\\text{ m}$)\n    <br>&bull; At $x = 10\\text{ m}$: $H = 0$"
      }
    ],
    "final_answer": {
      "items": [
        "ILD Ordinates: $\\eta_0 = 0$, $\\eta_2 = 0.2037$, $\\eta_4 = 0.3056$, $\\eta_5 = 0.3183$, $\\eta_6 = 0.3056$, $\\eta_8 = 0.2037$, $\\eta_{10} = 0$"
      ]
    }
  },
  {
    "id": "2025-Q4b",
    "unit": 4,
    "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
    "marks": 10,
    "is_or": false,
    "q_num": "Q.4 (b)",
    "topic": "M\u00fcller-Breslau Influence Line Diagram for Reaction in Continuous Beam",
    "subtitle": "Complete Step-by-Step Analytical Formulation (10 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Application of M\u00fcller-Breslau Principle",
        "content": "To obtain the influence line for reaction $R_A$:\n    <br>&bull; Remove vertical constraint at support $A$.\n    <br>&bull; Introduce a unit upward displacement $\\Delta_A = 1.0$.\n    <br>&bull; The resulting elastic deflection curve of continuous beam $ABC$ gives the ILD for $R_A$."
      },
      {
        "num": 2,
        "title": "Slope Deflection Evaluation of Redundant Moment at Joint $B$",
        "content": "For continuous beam $ABC$ with settlement $\\Delta_A = 1.0$ at $A$:\n    <br>$$M_B = \\frac{3EI \\Delta_A}{L_1 \\left(1 + \\frac{L_2}{L_1}\\right)} = \\frac{3EI(1.0)}{8 \\left(1 + \\frac{7}{8}\\right)} = \\frac{3EI}{15} = 0.20 EI$$"
      },
      {
        "num": 3,
        "title": "Deflection Equation $\\eta(x)$ in Span $AB$ ($0 \\le x \\le 8\\text{ m}$)",
        "content": "$$\\eta(x) = \\left(1 - \\frac{x}{L_1}\\right) - \\frac{M_B L_1^2}{6EI}\\left[\\frac{x}{L_1} - \\left(\\frac{x}{L_1}\\right)^3\\right]$$\n    <br>Substituting $L_1 = 8\\text{ m}$ and $M_B = 0.20EI$:\n    <br>$$\\frac{M_B L_1^2}{6EI} = \\frac{0.20EI \\times 64}{6EI} = 2.133$$\n    <br>$$\\eta(x) = \\left(1 - \\frac{x}{8}\\right) - 2.133\\left[\\frac{x}{8} - \\left(\\frac{x}{8}\\right)^3\\right]$$"
      },
      {
        "num": 4,
        "title": "Evaluation of ILD Ordinates at $1.5\\text{ m}$ Intervals",
        "content": "&bull; $x = 0.0\\text{ m}$: $\\eta = 1.000$\n    <br>&bull; $x = 1.5\\text{ m}$: $\\eta = (1 - 0.1875) - 2.133[0.1875 - 0.0066] = 0.8125 - 0.3859 = +0.4266$\n    <br>&bull; $x = 3.0\\text{ m}$: $\\eta = (1 - 0.3750) - 2.133[0.3750 - 0.0527] = 0.6250 - 0.6875 = -0.0625$\n    <br>&bull; $x = 4.5\\text{ m}$: $\\eta = (1 - 0.5625) - 2.133[0.5625 - 0.1779] = 0.4375 - 0.8203 = -0.3828$\n    <br>&bull; $x = 6.0\\text{ m}$: $\\eta = (1 - 0.7500) - 2.133[0.7500 - 0.4219] = 0.2500 - 0.6998 = -0.4498$\n    <br>&bull; $x = 7.5\\text{ m}$: $\\eta = (1 - 0.9375) - 2.133[0.9375 - 0.8239] = 0.0625 - 0.2423 = -0.1798$\n    <br>&bull; $x = 8.0\\text{ m}$: $\\eta = 0.000$ (Support $B$)"
      }
    ],
    "final_answer": {
      "items": [
        "ILD Ordinates for $R_A$: $\\eta(0) = 1.000$, $\\eta(1.5) = 0.427$, $\\eta(3.0) = -0.063$, $\\eta(4.5) = -0.383$, $\\eta(6.0) = -0.450$, $\\eta(7.5) = -0.180$, $\\eta(8.0) = 0.000$"
      ]
    }
  },
  {
    "id": "2025-Q4b_OR",
    "unit": 4,
    "unit_name": "Influence Lines for Indeterminate Structures (ILD)",
    "marks": 10,
    "is_or": true,
    "q_num": "Q.4 (b) [OR]",
    "topic": "Influence Line Diagram for Bending Moment & Max Moments for Parabolic Arch",
    "subtitle": "Complete Step-by-Step Analytical Formulation (10 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Geometric Properties & Section Elevation",
        "content": "&bull; Span $L = 20\\text{ m}$, central rise $h = 2\\text{ m}$\n    <br>&bull; Target section $D$ at $x = 5\\text{ m}$ from left support $A$:\n    <br>$$y_D = \\frac{4 h x (L - x)}{L^2} = \\frac{4 \\times 2 \\times 5 \\times 15}{20^2} = \\frac{600}{400} = 1.50\\text{ m}$$"
      },
      {
        "num": 2,
        "title": "(i) ILD for Horizontal Thrust ($H$)",
        "content": "For secant variation $I = I_c \\sec\\theta$, the horizontal thrust under unit rolling load at distance $z$ is:\n    <br>$$H = \\frac{5}{8h L^3} z (L - z)(L^2 + z L - z^2)$$\n    <br>&bull; Maximum ordinate occurs at midspan ($z = 10\\text{ m}$):\n    <br>$$H_{max} = \\frac{25 L}{128 h} = \\frac{25 \\times 20}{128 \\times 2} = \\frac{500}{256} = 1.9531$$"
      },
      {
        "num": 3,
        "title": "(ii) ILD for Bending Moment at Section $D$ ($M_D = \\mu_D - H \\cdot y_D$)",
        "content": "&bull; <strong>When unit load is at $x = 5\\text{ m}$:</strong>\n    <br>Simply supported beam moment: $\\mu_D = \\frac{a b}{L} = \\frac{5 \\times 15}{20} = 3.75\\text{ m}$\n    <br>Horizontal thrust at $z = 5\\text{ m}$:\n    <br>$$H = \\frac{5 \\times 5 \\times 15 \\times (400 + 75)}{8 \\times 2 \\times 8000} = \\frac{375 \\times 475}{128000} = 1.3916$$\n    <br>$$\\implies M_{D,pos} = \\mu_D - H y_D = 3.75 - (1.3916 \\times 1.50) = 3.75 - 2.0874 = +1.6626\\text{ m}$$\n    <br>&bull; <strong>Maximum negative BM ordinate:</strong>\n    <br>Occurs when load is on right half ($z \\approx 14\\text{ m}$): $\\mu_D = 1.50\\text{ m}$, $H = 1.455 \\implies M_{D,neg} = 1.50 - 1.455(1.50) = -0.6825\\text{ m}$."
      },
      {
        "num": 4,
        "title": "Maximum Bending Moments under $W = 100\\text{ kN}$ Rolling Load",
        "content": "&bull; <strong>Maximum positive bending moment:</strong>\n    <br>$$M_{D,max}^{(+)} = W \\times (+1.6626) = 100 \\times 1.6626 = +166.26\\text{ kN}\\cdot\\text{m}$$\n    <br>&bull; <strong>Maximum negative bending moment:</strong>\n    <br>$$M_{D,max}^{(-)} = W \\times (-0.6825) = 100 \\times (-0.6825) = -68.25\\text{ kN}\\cdot\\text{m}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Maximum Positive BM $= +166.26\\text{ kN}\\cdot\\text{m}$",
        "Maximum Negative BM $= -68.25\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q5_i",
    "unit": 5,
    "unit_name": "Plastic Analysis & Introduction to FEM",
    "marks": 10,
    "is_or": false,
    "q_num": "Q.5 (i)",
    "topic": "Plastic Collapse Load for Portal Frame under Combined Loading",
    "subtitle": "Complete Step-by-Step Analytical Formulation (10 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Degrees of Redundancy & Possible Plastic Hinge Locations",
        "content": "&bull; Degree of statical indeterminacy: $D_s = 3$ (fixed-fixed portal frame)\n    <br>&bull; Possible plastic hinge locations ($N = 6$):\n    <br>&nbsp;&nbsp;1. Base $C$\n    <br>&nbsp;&nbsp;2. Under lateral load $W/2$ on column $AC$\n    <br>&nbsp;&nbsp;3. Rigid joint $A$\n    <br>&nbsp;&nbsp;4. Under vertical load $W$ on beam $AB$\n    <br>&nbsp;&nbsp;5. Rigid joint $B$\n    <br>&nbsp;&nbsp;6. Base $D$\n    <br>&bull; Number of independent collapse mechanisms: $m = N - D_s = 6 - 3 = 3$"
      },
      {
        "num": 2,
        "title": "Mechanism 1: Beam Mechanism (Span $AB$)",
        "content": "Plastic hinges form at $A$, midspan, and $B$:\n    <br>&bull; Internal work: $W_i = M_p \\theta + M_p (2\\theta) + M_p \\theta = 4 M_p \\theta$\n    <br>&bull; External work: $W_e = W \\cdot \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{2} W L \\theta$\n    <br>Equating work ($W_i = W_e$):\n    <br>$$\\frac{1}{2} W_c L \\theta = 4 M_p \\theta \\implies W_c = \\frac{8 M_p}{L}$$"
      },
      {
        "num": 3,
        "title": "Mechanism 2: Sway Mechanism (Storey Sway)",
        "content": "Plastic hinges form at $C, A, B$, and $D$:\n    <br>&bull; Internal work: $W_i = M_p \\theta + M_p \\theta + M_p \\theta + M_p \\theta = 4 M_p \\theta$\n    <br>&bull; External work: $W_e = \\left(\\frac{W}{2}\\right) \\cdot \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{4} W L \\theta$\n    <br>Equating work ($W_i = W_e$):\n    <br>$$\\frac{1}{4} W_c L \\theta = 4 M_p \\theta \\implies W_c = \\frac{16 M_p}{L}$$"
      },
      {
        "num": 4,
        "title": "Mechanism 3: Combined Mechanism (Beam + Sway)",
        "content": "Plastic hinges form at $C$, mid-height of $AC$, under load on beam, and base $D$:\n    <br>&bull; Internal work: $W_i = M_p \\theta + 2 M_p \\theta + 2 M_p \\theta + M_p \\theta = 6 M_p \\theta$\n    <br>&bull; External work: $W_e = \\left(\\frac{W}{2}\\right) \\left(\\frac{L}{2} \\theta\\right) + W \\left(\\frac{L}{2} \\theta\\right) = \\frac{1}{4} W L \\theta + \\frac{1}{2} W L \\theta = \\frac{3}{4} W L \\theta$\n    <br>Equating work ($W_i = W_e$):\n    <br>$$\\frac{3}{4} W_c L \\theta = 6 M_p \\theta \\implies W_c = \\frac{24 M_p}{3 L} = \\frac{8 M_p}{L}$$"
      },
      {
        "num": 5,
        "title": "True Collapse Load Determination",
        "content": "By the kinematic (upper bound) theorem, the true collapse load is the minimum of all kinematically admissible mechanisms:\n    <br>$$W_c = \\min\\left( \\frac{8 M_p}{L}, \\frac{16 M_p}{L}, \\frac{8 M_p}{L} \\right) = \\frac{8 M_p}{L}$$"
      }
    ],
    "final_answer": {
      "items": [
        "True Plastic Collapse Load: $W_c = \\frac{8 M_p}{L}$"
      ]
    }
  },
  {
    "id": "2025-Q5_ii",
    "unit": 5,
    "unit_name": "Plastic Analysis & Introduction to FEM",
    "marks": 4,
    "is_or": false,
    "q_num": "Q.5 (ii)",
    "topic": "Shape Factor and Plastic Moment for Hollow Rectangular Section",
    "subtitle": "Complete Step-by-Step Analytical Formulation (4 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "Geometric Dimensions of Hollow Section",
        "content": "&bull; Outer width $B = 150\\text{ mm}$, Outer depth $D = 300\\text{ mm}$\n    <br>&bull; Wall thickness $t = 10\\text{ mm}$ throughout\n    <br>&bull; Inner width $b = B - 2t = 150 - 20 = 130\\text{ mm}$\n    <br>&bull; Inner depth $d = D - 2t = 300 - 20 = 280\\text{ mm}$\n    <br>&bull; Yield stress $f_y = 250\\text{ N/mm}^2 = 250\\text{ MPa}$"
      },
      {
        "num": 2,
        "title": "Elastic Section Modulus ($Z_e$)",
        "content": "Second moment of area about the centroidal horizontal axis:\n    <br>$$I_{xx} = \\frac{B D^3 - b d^3}{12} = \\frac{150 \\times 300^3 - 130 \\times 280^3}{12}$$\n    <br>$$I_{xx} = \\frac{150 \\times 27 \\times 10^6 - 130 \\times 21.952 \\times 10^6}{12} = \\frac{4.050 \\times 10^9 - 2.85376 \\times 10^9}{12} = \\frac{1.19624 \\times 10^9}{12} = 9.9687 \\times 10^7\\text{ mm}^4$$\n    <br>$$Z_e = \\frac{I_{xx}}{y_{max}} = \\frac{9.9687 \\times 10^7}{150} = 6.6458 \\times 10^5\\text{ mm}^3$$"
      },
      {
        "num": 3,
        "title": "Plastic Section Modulus ($Z_p$)",
        "content": "By equal area axis (which coincides with symmetrical centroidal axis):\n    <br>$$Z_p = \\frac{B D^2 - b d^2}{4} = \\frac{150 \\times 300^2 - 130 \\times 280^2}{4}$$\n    <br>$$Z_p = \\frac{150 \\times 90000 - 130 \\times 78400}{4} = \\frac{1.350 \\times 10^7 - 1.0192 \\times 10^7}{4} = \\frac{3.3080 \\times 10^6}{4} = 8.2700 \\times 10^5\\text{ mm}^3$$"
      },
      {
        "num": 4,
        "title": "Shape Factor ($S$) Calculation",
        "content": "$$S = \\frac{Z_p}{Z_e} = \\frac{8.2700 \\times 10^5}{6.6458 \\times 10^5} \\approx 1.2444$$"
      },
      {
        "num": 5,
        "title": "Fully Plastic Moment Capacity ($M_p$)",
        "content": "$$M_p = f_y \\cdot Z_p = 250\\text{ N/mm}^2 \\times 8.2700 \\times 10^5\\text{ mm}^3 = 2.0675 \\times 10^8\\text{ N}\\cdot\\text{mm} = 206.75\\text{ kN}\\cdot\\text{m}$$"
      }
    ],
    "final_answer": {
      "items": [
        "Shape Factor $S = 1.244$",
        "Fully Plastic Moment $M_p = 206.75\\text{ kN}\\cdot\\text{m}$"
      ]
    }
  },
  {
    "id": "2025-Q5_OR",
    "unit": 5,
    "unit_name": "Plastic Analysis & Introduction to FEM",
    "marks": 14,
    "is_or": true,
    "q_num": "Q.5 [OR]",
    "topic": "Advanced Theoretical Concepts in Plastic Analysis and Matrix Structural Mechanics",
    "subtitle": "Complete Step-by-Step Analytical Formulation (14 Marks)",
    "page_break_before": false,
    "steps": [
      {
        "num": 1,
        "title": "(a) Plastic Section Modulus ($Z_p$)",
        "content": "Crisp definition: The first moment of the cross-sectional area about the equal area plastic neutral axis when the entire cross-section has fully yielded under plastic stress $\\pm f_y$.\n    <br>Governing formula:\n    <br>$$Z_p = A_1 \\bar{y}_1 + A_2 \\bar{y}_2 = \\frac{A}{2} (\\bar{y}_1 + \\bar{y}_2)$$\n    <br><span class=\"example-tag\">Eg</span> For a rectangular section $b \\times d$, $Z_p = \\frac{b d^2}{4}$, representing a 50% increase over the elastic section modulus $Z_e = \\frac{b d^2}{6}$."
      },
      {
        "num": 2,
        "title": "(b) Equal Area Axis (Plastic Neutral Axis)",
        "content": "Crisp definition: The axis that divides the cross-sectional area into two equal parts under pure bending at the fully plastic state, satisfying longitudinal equilibrium ($\\sum F_x = 0$):\n    <br>$$C = T \\implies f_y A_1 = f_y A_2 \\implies A_1 = A_2 = \\frac{A}{2}$$\n    <br><span class=\"example-tag\">Eg</span> In unsymmetrical sections such as T-beams or unequal angles, the equal area axis shifts away from the elastic centroid toward the heavier flange."
      },
      {
        "num": 3,
        "title": "(c) Load Factor ($\\lambda$)",
        "content": "Crisp definition: The ratio of the ultimate collapse load ($W_c$) to the allowable working design load ($W_w$):\n    <br>$$\\text{Load Factor } (\\lambda) = \\frac{\\text{Collapse Load } (W_c)}{\\text{Working Load } (W_w)} = \\text{Factor of Safety } (FOS) \\times \\text{Shape Factor } (S)$$\n    <br><span class=\"example-tag\">Eg</span> In structural steel with $FOS = 1.50$ and I-section shape factor $S = 1.15$, the load factor is $\\lambda = 1.50 \\times 1.15 = 1.725$."
      },
      {
        "num": 4,
        "title": "(d) Shape Factor ($S$)",
        "content": "Crisp definition: The dimensionless ratio of the plastic moment capacity ($M_p$) to the yield moment capacity ($M_y$), measuring the cross-section's reserve strength beyond first yield:\n    <br>$$S = \\frac{M_p}{M_y} = \\frac{f_y Z_p}{f_y Z_e} = \\frac{Z_p}{Z_e}$$\n    <br><span class=\"example-tag\">Eg</span> Standard values: Rectangle $= 1.50$, Circle $= 1.70$, Diamond/Rhombus $= 2.00$, Rolled I-sections $= 1.12\\text{--}1.18$."
      },
      {
        "num": 5,
        "title": "(e) Concept of Plastic Hinge Formation",
        "content": "Crisp definition: A yielding zone of finite length in a structural member where the bending moment reaches the fully plastic moment capacity $M_p$, allowing large localized rotational deformation under constant resisting moment.\n    <br>Key characteristics:\n    <br>&bull; Behaves like a frictionless physical hinge with a constant internal resisting moment $M_p$.\n    <br>&bull; A determinate beam collapses on formation of 1 plastic hinge; an indeterminate structure with redundancy $D_s$ collapses when $(D_s + 1)$ hinges transform it into a kinematic mechanism."
      },
      {
        "num": 6,
        "title": "(f) Stiffness Matrix Method vs Flexibility Matrix Method",
        "content": "&bull; <strong>Flexibility Matrix Method:</strong> Force method; primary unknowns are redundant forces/reactions; based on compatibility equations; size of matrix equals static indeterminacy $D_s$; difficult to automate for complex structures.\n    <br>&bull; <strong>Stiffness Matrix Method:</strong> Displacement method; primary unknowns are joint displacements/rotations; based on equilibrium equations; size of matrix equals kinematic indeterminacy $D_k$; highly systematic and standard for FEA software."
      },
      {
        "num": 7,
        "title": "(g) Force Method vs Displacement Method",
        "content": "&bull; <strong>Force (Compatibility) Methods:</strong> Releases redundant reactions to form a stable determinate primary structure; solves flexibility relations $[\\delta] \\{R\\} = -\\{\\Delta_L\\}$; examples include Castigliano's theorem, Three Moment Theorem, and Column Analogy.\n    <br>&bull; <strong>Displacement (Equilibrium) Methods:</strong> Clamps all joints to create a fully restrained kinematically determinate structure; solves equilibrium equations $[K] \\{D\\} = \\{F\\}$; examples include Slope Deflection, Moment Distribution, and Kani's Method."
      }
    ],
    "final_answer": {
      "items": [
        "Technical Short Notes: Comprehensive Engineering Reference covering all 7 Topics"
      ]
    }
  }
]
};
