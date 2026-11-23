#!/usr/bin/env python3
"""
Structural Analysis - I (CE 31007 / CE 31005) Dataset Builder.
Generates:
  1. subjects/sa-1/canonical_data.json
  2. subjects/sa-1/master_formulas.json
  3. subjects/sa-1/compile_data.py
"""

import os
import json
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
sa1_dir = repo_root / "subjects" / "sa-1"
sa1_dir.mkdir(parents=True, exist_ok=True)

# ==========================================
# 1. CANONICAL TOPIC CLUSTERS
# ==========================================
canonical_clusters = [
  {
    "id": "sa1_static_kinematic_indeterminacy",
    "unit": 1,
    "title": "Static and Kinematic Indeterminacy of Beams, Trusses & Frames",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Indeterminacy Assessment Standard:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Static Indeterminacy ($D_s$):</strong> $D_s = D_{se} + D_{si} - R_r$.<br>&bull; External: $D_{se} = r - 3$ (where $r$ is total support reaction components).<br>&bull; Internal for plane frame: $D_{si} = 3C$ (where $C$ is number of closed loops / cells).<br>&bull; For plane truss: $D_s = m + r - 2j$.<br>&bull; Released reactions ($R_r$): At internal hinge connecting $m'$ members, $R_r = \\sum (m' - 1)$ or $R_r = 1$ for a simple two-member hinge.</li><li><span class=\"sol-item-num\">2.</span> <strong>Kinematic Indeterminacy ($D_k$ / Degree of Freedom):</strong><br>&bull; Neglecting axial deformation (inextensible): $D_k = 3j - r - m + \\text{hinge releases}$.<br>&bull; Considering axial deformation (extensible): $D_k = 3j - r + \\text{hinge releases}$.<br>&bull; For pin-jointed plane truss: $D_k = 2j - r$.</li></ul>",
    "questions": [
      "2026-Q1a",
      "2025-Q1a",
      "2023-Q1a",
      "2022-Q1a"
    ]
  },
  {
    "id": "sa1_consistent_deformation_beams_frames",
    "unit": 1,
    "title": "Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Consistent Deformation Analysis Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Identify Redundants ($R$):</strong> Determine static indeterminacy $D_s$ and choose redundant reactions (e.g., prop reaction $R_B$ or internal moments).</li><li><span class=\"sol-item-num\">2.</span> <strong>Primary Statically Determinate Structure:</strong> Remove redundant restraints to create stable released structure.</li><li><span class=\"sol-item-num\">3.</span> <strong>Displacement Calculations:</strong><br>&bull; Deflection due to applied external loads: $\\Delta_{L} = \\int \\frac{M m}{EI} dx$.<br>&bull; Flexibility coefficient due to unit redundant load: $\\delta = \\int \\frac{m^2}{EI} dx$.</li><li><span class=\"sol-item-num\">4.</span> <strong>Compatibility Equation:</strong> $\\Delta_L + R \\cdot \\delta = \\Delta_{support}$ (where $\\Delta_{support} = 0$ for unyielding support, or $\\delta_s$ for sinking). Solve for $R$, determine all reactions, and plot SFD and BMD.</li></ul>",
    "questions": [
      "2026-Q1b",
      "2026-Q1c_OR",
      "2025-Q2b",
      "2023-Q1b",
      "2023-Q1c_OR"
    ]
  },
  {
    "id": "sa1_strain_energy_least_work",
    "unit": 2,
    "title": "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Principle of Least Work Governing Procedure:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Total Strain Energy Expression:</strong> Express total flexural strain energy $U = \\int \\frac{M_x^2}{2EI} dx$ in terms of external loads and unknown redundant reaction $R$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Least Work Criterion:</strong> The redundant force in an indeterminate structure takes such a value that makes the internal strain energy a minimum:<br>$$\\frac{\\partial U}{\\partial R} = \\int \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial R}\\right) dx = 0$$</li><li><span class=\"sol-item-num\">3.</span> <strong>Evaluation:</strong> Evaluate integrals span by span across all members, equate total to zero, and solve directly for redundant reaction $R$.</li></ul>",
    "questions": [
      "2026-Q2a",
      "2026-Q2b",
      "2026-Q2c_OR",
      "2025-Q3a",
      "2025-Q4b",
      "2022-Q2"
    ]
  },
  {
    "id": "sa1_truss_deflection_strain_energy",
    "unit": 2,
    "title": "Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2025, 2023, 2022],
    "master_solution": "<strong>Truss Deflection & Force Computation:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>$P$-Forces (External Loads):</strong> Analyze truss under given applied external loads to obtain axial forces $P$ in each member using method of joints.</li><li><span class=\"sol-item-num\">2.</span> <strong>$k$-Forces (Virtual Unit Load):</strong> Apply virtual unit load ($1\\text{ kN}$) at target joint along desired deflection direction (vertical or horizontal) and compute member forces $k$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Deflection Equation:</strong> Joint displacement is evaluated as:<br>$$\\Delta = \\sum \\frac{P \\cdot k \\cdot L}{A \\cdot E} + \\sum k \\cdot (\\Delta L_{\\text{lack}}) + \\sum k \\cdot (\\alpha \\cdot \\Delta T \\cdot L)$$</li><li><span class=\"sol-item-num\">4.</span> <strong>Indeterminate Trusses:</strong> Redundant member force $X = -\\frac{\\sum \\frac{P k L}{AE}}{\\sum \\frac{k^2 L}{AE}}$. Final force $S = P + k \\cdot X$.</li></ul>",
    "questions": [
      "2025-Q2a",
      "2025-Q4a",
      "2023-Q2a",
      "2023-Q2c_OR",
      "2022-Q3"
    ]
  },
  {
    "id": "sa1_deflection_frames_lamp_post",
    "unit": 2,
    "title": "Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)",
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "priority": "MEDIUM",
    "years": [2025, 2022],
    "master_solution": "<strong>Rigid Bent / Lamp Post Deflection Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>System Formulation:</strong> Structure consists of vertical column $AB$ and horizontal cantilever arm $BC$. Write bending moment equations $M_x$ for column $AB$ and arm $BC$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Unit Virtual Loads:</strong> Apply unit horizontal load for $\\Delta_H$ and unit vertical load for $\\Delta_V$ at free end $C$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Integration over Segments:</strong> $\\Delta = \\int_{BC} \\frac{M m}{EI} dx + \\int_{AB} \\frac{M m}{EI} dy$.</li></ul>",
    "questions": [
      "2025-Q1b",
      "2022-Q1b"
    ]
  },
  {
    "id": "sa1_three_moment_equation",
    "unit": 3,
    "title": "Clapeyron's Three Moment Equation for Continuous Beams",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Three Moment Equation Standard Formulation:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Governing Relationship for Spans $AB$ and $BC$:</strong><br>$$M_A L_1 + 2 M_B (L_1 + L_2) + M_C L_2 + \\frac{6a_1 \\bar{x}_1}{L_1} + \\frac{6a_2 \\bar{x}_2}{L_2} = 6EI \\left(\\frac{\\Delta_A - \\Delta_B}{L_1} + \\frac{\\Delta_C - \\Delta_B}{L_2}\\right)$$</li><li><span class=\"sol-item-num\">2.</span> <strong>Loading Terms:</strong><br>&bull; For UDL $w$ over span $L$: $\\frac{6a\\bar{x}}{L} = \\frac{w L^3}{4}$.<br>&bull; For central point load $W$: $\\frac{6a\\bar{x}}{L} = \\frac{3 W L^2}{8}$.<br>&bull; For eccentric point load $W$ at distance $a$ from left and $b$ from right: $\\frac{6a_1\\bar{x}_1}{L} = \\frac{W a b (L + a)}{L}$, $\\frac{6a_2\\bar{x}_2}{L} = \\frac{W a b (L + b)}{L}$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Boundary Conditions:</strong> Simply supported ends: $M = 0$. Fixed end: create imaginary zero span $L_0 = 0$ with $M_0 L_0 + 2 M_A (L_0 + L_1) + M_B L_1 + \\dots = 0$.</li><li><span class=\"sol-item-num\">4.</span> <strong>Plot SFD & BMD:</strong> Superimpose free bending moment diagram ($M_0$) with support moment diagram ($M_s$). Locate points of contraflexure where net $M = 0$.</li></ul>",
    "questions": [
      "2026-Q3b_OR",
      "2025-Q3b",
      "2023-Q2b",
      "2022-Q8"
    ]
  },
  {
    "id": "sa1_moment_area_method",
    "unit": 3,
    "title": "Moment Area Method (Mohr's Theorems) for Indeterminate Beams",
    "rep_frequency": "Core Method",
    "priority": "MEDIUM",
    "years": [2026],
    "master_solution": "<strong>Mohr's Theorems Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>First Mohr Theorem:</strong> The change in slope between two points $A$ and $B$ equals the area of the $\\frac{M}{EI}$ diagram between those points: $\\theta_B - \\theta_A = \\int_A^B \\frac{M}{EI} dx$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Second Mohr Theorem:</strong> The vertical deviation of point $B$ from tangent at $A$ equals the first moment of the $\\frac{M}{EI}$ area about $B$: $t_{B/A} = \\int_A^B \\frac{M}{EI} x \\, dx$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Indeterminate Beams:</strong> For propped cantilever, vertical deviation $t_{B/A} = 0$, giving reaction $R_B$.</li></ul>",
    "questions": [
      "2026-Q3a"
    ]
  },
  {
    "id": "sa1_moving_loads_max_bm_derivation",
    "unit": 4,
    "title": "Maximum Bending Moment Under Moving UDL (Derivation & Criteria)",
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "priority": "HIGH",
    "years": [2025, 2023, 2022],
    "master_solution": "<strong>Derivation of Maximum Bending Moment Condition:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Governing Criterion:</strong> For a moving uniformly distributed load of intensity $w$ and length $a$ ($a < L$), the maximum bending moment at a section $X$ at distance $x$ from left support occurs when the load is divided by the section in the same ratio as the section divides the span:<br>$$\\frac{x_1}{a} = \\frac{x}{L} \\quad \\implies \\quad \\frac{x_1}{x} = \\frac{a - x_1}{L - x}$$</li><li><span class=\"sol-item-num\">2.</span> <strong>Proof by Calculus:</strong> Net rate of change of BM is $\\frac{dM_x}{dx'} = w (y_1 - y_2) = 0$, requiring ordinates at load tail and head under ILD to be equal ($y_1 = y_2$). Since ILD slopes are $\\frac{L-x}{L}$ and $\\frac{x}{L}$, the equal height requirement directly yields $x_1/x = x_2/(L-x)$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Maximum BM Value:</strong> $M_{x,\\max} = \\text{Area of ILD under load} \\times w$.</li></ul>",
    "questions": [
      "2025-Q5b",
      "2023-Q3b",
      "2022-Q4a"
    ]
  },
  {
    "id": "sa1_rolling_point_loads_wheel_trains",
    "unit": 4,
    "title": "Rolling Wheel Load Trains & Absolute Maximum Bending Moment",
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "priority": "MEDIUM",
    "years": [2026, 2023],
    "master_solution": "<strong>Rolling Wheel Loads Governing Procedure:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Resultant Force & Position:</strong> Calculate total resultant $R = \\sum W_i$ and its location $\\bar{x}_R$ from the leading wheel using static moment of forces $\\sum (W_i x_i) = R \\cdot \\bar{x}_R$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Maximum BM Under a Specific Wheel:</strong> The maximum BM under wheel load $W_k$ occurs when wheel $W_k$ and the resultant $R$ are equidistant from the center of span ($C$):<br>$$\\text{Distance of } W_k \\text{ from center} = \\text{Distance of } R \\text{ from center} = \\frac{d}{2}$$<br>(where $d$ is distance between wheel $W_k$ and resultant $R$).</li><li><span class=\"sol-item-num\">3.</span> <strong>Evaluation:</strong> Position loads accordingly, find left support reaction $R_A = \\frac{R (L - x_R)}{L}$, and compute $M_k = R_A \\cdot x_k - \\sum_{\\text{left}} W_i (x_k - x_i)$.</li></ul>",
    "questions": [
      "2026-Q4b",
      "2023-Q3c"
    ]
  },
  {
    "id": "sa1_influence_line_diagrams_beams_girders",
    "unit": 4,
    "title": "Influence Lines for Reactions, Shear Force & BM in Girders",
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "priority": "HIGH",
    "years": [2025, 2023, 2022],
    "master_solution": "<strong>ILD for Continuous & Compound Beams:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Müller-Breslau Principle:</strong> The ordinates of the influence line for any stress resultant (reaction, shear, or moment) are proportional to the deflected shape of the structure obtained by removing the corresponding restraint and applying a unit generalized displacement in its direction.</li><li><span class=\"sol-item-num\">2.</span> <strong>Internal Hinge Release:</strong> At an internal hinge, slope changes abruptly without transmitting moment. The beam segments act as determinate hinged mechanisms.</li><li><span class=\"sol-item-num\">3.</span> <strong>Maximum Response:</strong> Max positive shear occurs when positive loop of ILD is fully loaded; max negative shear occurs when negative loop is loaded. Max BM occurs under criterion $x_1/a = x/L$.</li></ul>",
    "questions": [
      "2025-Q5a",
      "2023-Q3b",
      "2022-Q4b"
    ]
  },
  {
    "id": "sa1_influence_line_diagrams_trusses",
    "unit": 4,
    "title": "Influence Line Diagrams for Forces in Pin-Jointed Trusses",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Truss Member Force ILD Strategy:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Method of Sections:</strong> Pass a vertical section cutting three members including target member.</li><li><span class=\"sol-item-num\">2.</span> <strong>Chord Members (Top & Bottom):</strong> Take moment about opposite joint: $F_{\\text{chord}} = \\frac{M_{\\text{joint}}}{h}$. The ILD is identical in shape to the BM ILD for that joint divided by truss depth $h$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Web / Diagonal Members:</strong> Resolve forces vertically: $F_{\\text{diag}} \\sin\\theta = \\pm V_{\\text{panel}}$. The ILD represents panel shear divided by $\\sin\\theta$, with a linear variation across the loaded panel.</li><li><span class=\"sol-item-num\">4.</span> <strong>Maximum Tensile / Compressive Force:</strong> Multiply area of corresponding positive or negative ILD loop by moving UDL intensity.</li></ul>",
    "questions": [
      "2026-Q4c_OR",
      "2025-Q6b",
      "2023-Q3a",
      "2022-Q5"
    ]
  },
  {
    "id": "sa1_three_hinged_parabolic_arches",
    "unit": 5,
    "title": "Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023, 2022],
    "master_solution": "<strong>Three-Hinged Parabolic Arch Analysis Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Arch Equation:</strong> Central rise $r$, span $L$: $y = \\frac{4r}{L^2} x (L - x)$, slope $\\tan\\theta = \\frac{dy}{dx} = \\frac{4r}{L^2} (L - 2x)$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Support Reactions:</strong> Compute vertical reactions $V_A, V_B$ from overall equilibrium. Horizontal thrust $H$ is found by taking moment about crown hinge $C$ ($M_C = 0$):<br>$$H = \\frac{M_{0,C}}{r}$$</li><li><span class=\"sol-item-num\">3.</span> <strong>Bending Moment at Section $x$:</strong> $M_x = M_0 - H \\cdot y$. For full-span UDL $w$: $M_x = 0$ everywhere (pure compression).</li><li><span class=\"sol-item-num\">4.</span> <strong>Normal Thrust ($N$) & Radial Shear ($S$):</strong><br>&bull; Normal Thrust: $N = H \\cos\\theta + V_x \\sin\\theta$<br>&bull; Radial Shear: $S = V_x \\cos\\theta - H \\sin\\theta$.</li><li><span class=\"sol-item-num\">5.</span> <strong>ILD Formulations:</strong> For unit load at distance $z$ from left:<br>&bull; $H = \\frac{z}{2r}$ (for $z \\le L/2$) and $H = \\frac{L-z}{2r}$ (for $z > L/2$). Maximum ordinate at crown is $\\frac{L}{4r}$.</li></ul>",
    "questions": [
      "2026-Q5c_OR",
      "2025-Q6a",
      "2025-Q6b",
      "2023-Q4b",
      "2022-Q7"
    ]
  },
  {
    "id": "sa1_three_hinged_semicircular_arches",
    "unit": 5,
    "title": "Three-Hinged Semicircular Arches (Point Loads & Geometry)",
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "priority": "MEDIUM",
    "years": [2026],
    "master_solution": "<strong>Three-Hinged Semicircular Arch Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Geometry:</strong> Radius $R$, span $L = 2R$, rise at crown $r = R$. Equation of axis with origin at center: $x^2 + y^2 = R^2 \\implies y = \\sqrt{R^2 - x^2}$.</li><li><span class=\"sol-item-num\">2.</span> <strong>Horizontal Thrust ($H$):</strong> Take moment about central crown hinge $C$ ($M_C = 0$): $H = \\frac{M_{0,C}}{R}$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Bending Moment under Load:</strong> $M = M_0 - H \\cdot y_{\\text{load}}$.</li></ul>",
    "questions": [
      "2026-Q5a",
      "2026-Q5b"
    ]
  },
  {
    "id": "sa1_general_cable_theorem_behavior",
    "unit": 5,
    "title": "General Cable Theorem & Mechanics of Flexible Cables",
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "priority": "HIGH",
    "years": [2025, 2023, 2022],
    "master_solution": "<strong>General Cable Theorem Statement & Proof:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Theorem Statement:</strong> At any section of a flexible cable carrying vertical loads, the product of the horizontal component of tension ($H$) and the vertical dip ($y$) at that section is equal to the bending moment ($M_x$) at the same section on a simply supported beam of the same span subjected to the same loading:<br>$$H \\cdot y = M_x \\quad \\implies \\quad y = \\frac{M_x}{H}$$</li><li><span class=\"sol-item-num\">2.</span> <strong>Tension at Any Point:</strong> Maximum tension occurs at supports where inclination $\\theta$ is steepest: $T_{\\max} = \\sqrt{H^2 + V_{\\max}^2} = H \\sec\\theta_{\\max}$. Minimum tension occurs at lowest point where cable is horizontal: $T_{\\min} = H$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Cable Profile:</strong> Under uniformly distributed vertical load $w$ per unit horizontal run, the cable takes a parabolic profile: $y = \\frac{4h}{L^2} x(L - x)$, with $H = \\frac{wL^2}{8h}$.</li></ul>",
    "questions": [
      "2025-Q7a",
      "2023-Q4a",
      "2022-Q8"
    ]
  },
  {
    "id": "sa1_suspension_bridges_stiffening_girders",
    "unit": 5,
    "title": "Suspension Bridges with Three-Hinged Stiffening Girders",
    "rep_frequency": "100% Guaranteed (4/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2023],
    "master_solution": "<strong>Stiffening Girder Analysis Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Function of Stiffening Girder:</strong> Transmits moving concentrated wheel loads as a uniform upward tension load $q$ to the suspenders and cable, maintaining the parabolic geometry and preventing local oscillations.</li><li><span class=\"sol-item-num\">2.</span> <strong>Uniform Upward Suspenders Load:</strong> For moving concentrated load $W$ at distance $x_1$ from left support:<br>$$H = \\frac{M_{0,C}}{h} = \\frac{W x_1}{2h} \\quad (x_1 \\le L/2) \\quad \\implies \\quad q = \\frac{8H h}{L^2} = \\frac{4W x_1}{L^2}$$</li><li><span class=\"sol-item-num\">3.</span> <strong>Bending Moment & Shear Force in Girder:</strong> Girder is subjected simultaneously to downward live load $W$ and uniform upward tension $q$:<br>$$M_x = M_0 - H \\cdot y_x, \\qquad V_x = V_0 - H \\tan\\theta_x$$</li><li><span class=\"sol-item-num\">4.</span> <strong>Maximum Cable Tension:</strong> $T_{\\max} = H \\sqrt{1 + 16 \\frac{h^2}{L^2}}$. Cable area $A = \\frac{T_{\\max}}{\\sigma_{\\text{perm}}}$.</li></ul>",
    "questions": [
      "2026-Q4a",
      "2025-Q7b",
      "2023-Q5a",
      "2023-Q5c_OR"
    ]
  },
  {
    "id": "sa1_cable_supports_different_levels",
    "unit": 5,
    "title": "Cables Supported at Different Elevations",
    "rep_frequency": "50% Repeated (2/4 Papers)",
    "priority": "MEDIUM",
    "years": [2025, 2023],
    "master_solution": "<strong>Cables with Unequal Level Supports Protocol:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Geometry & Low Point Position:</strong> Span $L$, vertical difference between supports $h_A - h_B = d$. Let low point $C$ be at dips $h_1$ below higher support $A$ and $h_2$ below lower support $B$ ($h_1 - h_2 = d$). Horizontal spans to low point $l_1, l_2$ ($l_1 + l_2 = L$):<br>$$l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}}, \\qquad l_2 = \\frac{L \\sqrt{h_2}}{\\sqrt{h_1} + \\sqrt{h_2}}$$</li><li><span class=\"sol-item-num\">2.</span> <strong>Horizontal Tension:</strong> $H = \\frac{w l_1^2}{2 h_1} = \\frac{w l_2^2}{2 h_2}$.</li><li><span class=\"sol-item-num\">3.</span> <strong>Maximum Tension ($T_{\\max}$):</strong> Occurs at the higher support $A$: $T_{\\max} = \\sqrt{H^2 + (w l_1)^2}$.</li><li><span class=\"sol-item-num\">4.</span> <strong>Total Cable Length:</strong> $S = (l_1 + l_2) + \\frac{2}{3} \\frac{h_1^2}{l_1} + \\frac{2}{3} \\frac{h_2^2}{l_2}$.</li></ul>",
    "questions": [
      "2025-Q8a",
      "2023-Q5b"
    ]
  },
  {
    "id": "sa1_pulley_saddle_anchor_cables",
    "unit": 5,
    "title": "Pulley and Saddle Supports for Suspension Bridge Towers",
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "priority": "HIGH",
    "years": [2025, 2023, 2022],
    "master_solution": "<strong>Comparison of Pulley vs Saddle Supports:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Guide Pulley Support:</strong> Tension is equal on both sides ($T_1 = T_2 = T$).<br>&bull; Vertical force on pier: $V = T (\\sin\\theta_1 + \\sin\\theta_2)$.<br>&bull; Horizontal outward force: $H_{\\text{tower}} = T (\\cos\\theta_1 - \\cos\\theta_2) \\ne 0$. Produces bending moment in tower pier.</li><li><span class=\"sol-item-num\">2.</span> <strong>Saddle on Rollers Support:</strong> Rollers allow saddle to move horizontally until horizontal tension equilibrates ($H_1 = H_2 = H$):<br>&bull; Anchor cable tension adjusts: $T_2 = H \\sec\\theta_2$.<br>&bull; Horizontal force on pier: $H_{\\text{tower}} = 0$ (no lateral bending).<br>&bull; Pure axial vertical compressive force on pier: $V = H (\\tan\\theta_1 + \\tan\\theta_2)$.</li></ul>",
    "questions": [
      "2025-Q8b",
      "2023-Q4a",
      "2022-Q6a"
    ]
  },
  {
    "id": "sa1_cable_temperature_stresses",
    "unit": 5,
    "title": "Temperature Effects on Cables & Three-Hinged Arches",
    "rep_frequency": "75% High Probability (3/4 Papers)",
    "priority": "HIGH",
    "years": [2026, 2025, 2022],
    "master_solution": "<strong>Temperature Effects & Stress Variations:</strong><br><ul class=\"sol-list\"><li><span class=\"sol-item-num\">1.</span> <strong>Change in Cable Dip ($\\Delta h$):</strong> Differentiating cable length $S = L + \\frac{8}{3} \\frac{h^2}{L}$ gives:<br>$$\\Delta S = \\frac{16h}{3L} \\Delta h = \\alpha \\cdot T \\cdot S \\quad \\implies \\quad \\Delta h = \\frac{3L}{16h} \\alpha \\cdot T \\cdot S$$</li><li><span class=\"sol-item-num\">2.</span> <strong>Change in Horizontal Cable Tension ($\\Delta H$):</strong> Since $H = \\frac{wL^2}{8h}$, differentiating gives:<br>$$\\frac{\\Delta H}{H} = -\\frac{\\Delta h}{h} \\quad \\implies \\quad \\Delta H = -H \\frac{\\Delta h}{h}$$<br>(Temperature rise increases dip and decreases horizontal tension).</li><li><span class=\"sol-item-num\">3.</span> <strong>Three-Hinged Arch Temperature Invariance:</strong> In a three-hinged arch, thermal expansion simply raises the central crown hinge without causing any thermal bending moments or change in horizontal thrust (statically determinate).</li></ul>",
    "questions": [
      "2026-Q5a",
      "2025-Q8b",
      "2022-Q8"
    ]
  }
]

# ==========================================
# 2. MASTER FORMULAS (20 Core Governing Formulations)
# ==========================================
master_formulas = [
  {
    "id": "sa1-f01-static-indeterminacy",
    "unit": 1,
    "title": "Static Indeterminacy of Plane Frames & Trusses",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "D_s = (3m + r) - 3j - R_r",
    "latex_sub": "D_{se} = r - 3, \\quad D_{si} = 3C - R_r",
    "latex_raw": "D_s = (3m + r) - 3j - R_r",
    "params": [
      {"sym": "D_s", "name": "Total degree of static indeterminacy", "unit": "dimensionless"},
      {"sym": "m", "name": "Number of structural members", "unit": "count"},
      {"sym": "r", "name": "Total independent support reaction components", "unit": "count"},
      {"sym": "j", "name": "Number of joints in the structure", "unit": "count"},
      {"sym": "R_r", "name": "Number of released reaction components (e.g., internal hinges)", "unit": "count"},
      {"sym": "C", "name": "Number of closed cells or loops in rigid frame", "unit": "count"}
    ],
    "notes": "For pin-jointed plane trusses, governing equation reduces to D_s = m + r - 2j."
  },
  {
    "id": "sa1-f02-kinematic-indeterminacy",
    "unit": 1,
    "title": "Kinematic Indeterminacy (Degree of Freedom)",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "D_k = 3j - r - m + \\sum (m' - 1)",
    "latex_sub": "D_k = 3j - r \\quad (\\text{axial deformation included})",
    "latex_raw": "D_k = 3j - r - m + \\sum (m' - 1)",
    "params": [
      {"sym": "D_k", "name": "Degree of kinematic indeterminacy (free independent joint displacements)", "unit": "dof"},
      {"sym": "j", "name": "Total number of joints", "unit": "count"},
      {"sym": "r", "name": "Restrained support reactions", "unit": "count"},
      {"sym": "m", "name": "Number of members (subtracted when axial deformation is neglected)", "unit": "count"},
      {"sym": "m'", "name": "Number of members meeting at an internal hinge", "unit": "count"}
    ],
    "notes": "For pin-jointed trusses without bending stiffness, D_k = 2j - r."
  },
  {
    "id": "sa1-f03-consistent-deformation",
    "unit": 1,
    "title": "Compatibility Equation (Consistent Deformation)",
    "frequency": "Core Method Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\Delta_{L} + R \\cdot \\delta = \\Delta_{\\text{support}}",
    "latex_sub": "\\Delta_L = \\int \\frac{M_0 m}{EI} dx, \\quad \\delta = \\int \\frac{m^2}{EI} dx",
    "latex_raw": "\\Delta_{L} + R \\cdot \\delta = \\Delta_{\\text{support}}",
    "params": [
      {"sym": "\\Delta_L", "name": "Deflection in primary structure along redundant due to external loads", "unit": "m"},
      {"sym": "R", "name": "Unknown redundant reaction force or moment", "unit": "kN"},
      {"sym": "\\delta", "name": "Flexibility coefficient (displacement due to unit redundant load)", "unit": "m/kN"},
      {"sym": "\\Delta_{\\text{support}}", "name": "Preset support settlement or sinking", "unit": "m"}
    ],
    "notes": "Extends to multi-redundant systems using flexibility matrix [\\delta] {R} = -{\\Delta_L}."
  },
  {
    "id": "sa1-f04-strain-energy-flexure",
    "unit": 2,
    "title": "Flexural Strain Energy & Castigliano's First Theorem",
    "frequency": "Core Formulation",
    "freq_badge": "badge-core",
    "latex_main": "U = \\int_0^L \\frac{M_x^2}{2EI} dx, \\qquad \\Delta_i = \\frac{\\partial U}{\\partial P_i} = \\int_0^L \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial P_i}\\right) dx",
    "latex_sub": "\\theta_i = \\frac{\\partial U}{\\partial M_i} = \\int_0^L \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial M_i}\\right) dx",
    "latex_raw": "U = \\int_0^L \\frac{M_x^2}{2EI} dx",
    "params": [
      {"sym": "U", "name": "Total flexural strain energy", "unit": "kN\\cdot m"},
      {"sym": "M_x", "name": "Internal bending moment at section x", "unit": "kN\\cdot m"},
      {"sym": "EI", "name": "Flexural rigidity of the member", "unit": "kN\\cdot m^2"},
      {"sym": "\\Delta_i", "name": "Deflection along direction of applied load P_i", "unit": "m"}
    ],
    "notes": "Castigliano's First Theorem: \\frac{\\partial U}{\\partial \\Delta_i} = P_i. Second Theorem: \\frac{\\partial U}{\\partial P_i} = \\Delta_i."
  },
  {
    "id": "sa1-f05-least-work-theorem",
    "unit": 2,
    "title": "Principle of Least Work (Castigliano's Second Theorem for Redundants)",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\frac{\\partial U}{\\partial R} = \\int_0^L \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial R}\\right) dx = 0",
    "latex_sub": "\\sum \\int \\frac{M_x m_r}{EI} dx = 0",
    "latex_raw": "\\frac{\\partial U}{\\partial R} = 0",
    "params": [
      {"sym": "U", "name": "Total strain energy of the structure", "unit": "kN\\cdot m"},
      {"sym": "R", "name": "Redundant force or moment chosen to equilibrate structure", "unit": "kN"},
      {"sym": "m_r", "name": "Bending moment rate \\frac{\\partial M_x}{\\partial R} due to unit value of redundant", "unit": "dimensionless"}
    ],
    "notes": "Equates to zero when support does not settle; equals settlement \\Delta if support yields."
  },
  {
    "id": "sa1-f06-unit-load-truss-deflection",
    "unit": 2,
    "title": "Unit Load Method for Truss Joint Deflection",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\Delta = \\sum \\frac{P \\cdot k \\cdot L}{A \\cdot E} + \\sum k \\cdot \\Delta L_{\\text{fit}} + \\sum k \\cdot (\\alpha \\cdot \\Delta T \\cdot L)",
    "latex_sub": "X = -\\frac{\\sum \\frac{P k L}{AE}}{\\sum \\frac{k^2 L}{AE}}",
    "latex_raw": "\\Delta = \\sum \\frac{P \\cdot k \\cdot L}{A \\cdot E}",
    "params": [
      {"sym": "\\Delta", "name": "Deflection of truss joint along virtual unit load line", "unit": "mm"},
      {"sym": "P", "name": "Axial force in truss member due to actual external loads", "unit": "kN"},
      {"sym": "k", "name": "Axial force in truss member due to unit dummy load applied at joint", "unit": "dimensionless"},
      {"sym": "L", "name": "Length of the member", "unit": "mm"},
      {"sym": "A", "name": "Cross-sectional area of member", "unit": "\\text{mm}^2"},
      {"sym": "E", "name": "Modulus of elasticity", "unit": "kN/\\text{mm}^2"},
      {"sym": "\\alpha", "name": "Coefficient of thermal expansion", "unit": "/^\\circ\\text{C}"}
    ],
    "notes": "Positive for tensile forces and elongation; negative for compressive forces and shortening."
  },
  {
    "id": "sa1-f07-three-moment-equation",
    "unit": 3,
    "title": "Clapeyron's Three Moment Equation",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "M_A L_1 + 2 M_B (L_1 + L_2) + M_C L_2 + \\frac{6a_1 \\bar{x}_1}{L_1} + \\frac{6a_2 \\bar{x}_2}{L_2} = 0",
    "latex_sub": "\\text{With support settlement: } 6EI \\left(\\frac{\\Delta_A - \\Delta_B}{L_1} + \\frac{\\Delta_C - \\Delta_B}{L_2}\\right)",
    "latex_raw": "M_A L_1 + 2 M_B (L_1 + L_2) + M_C L_2 + \\frac{6a_1 \\bar{x}_1}{L_1} + \\frac{6a_2 \\bar{x}_2}{L_2} = 0",
    "params": [
      {"sym": "M_A, M_B, M_C", "name": "Support bending moments at consecutive supports A, B, and C", "unit": "kN\\cdot m"},
      {"sym": "L_1, L_2", "name": "Span lengths of adjacent spans AB and BC", "unit": "m"},
      {"sym": "a_1, a_2", "name": "Areas of simply supported bending moment diagrams for spans 1 and 2", "unit": "kN\\cdot m^2"},
      {"sym": "\\bar{x}_1, \\bar{x}_2", "name": "Centroidal distances of M_0 diagrams from outer supports A and C", "unit": "m"},
      {"sym": "\\Delta_A, \\Delta_B, \\Delta_C", "name": "Downward settlements of supports A, B, and C", "unit": "m"}
    ],
    "notes": "For full UDL w: \\frac{6a\\bar{x}}{L} = \\frac{w L^3}{4}. For central point load W: \\frac{6a\\bar{x}}{L} = \\frac{3WL^2}{8}."
  },
  {
    "id": "sa1-f08-mohr-theorems",
    "unit": 3,
    "title": "Mohr's Moment-Area Theorems",
    "frequency": "Core Beam Method",
    "freq_badge": "badge-core",
    "latex_main": "\\theta_B - \\theta_A = \\int_A^B \\frac{M}{EI} dx, \\qquad t_{B/A} = \\int_A^B \\frac{M}{EI} x \\, dx",
    "latex_sub": "t_{B/A} = \\frac{1}{EI} (\\text{Area of } M \\text{ diagram}) \\times \\bar{x}_B",
    "latex_raw": "\\theta_{BA} = \\frac{A}{EI}, \\quad t_{B/A} = \\frac{A \\bar{x}}{EI}",
    "params": [
      {"sym": "\\theta_B - \\theta_A", "name": "Angle between tangents to elastic curve at points A and B", "unit": "rad"},
      {"sym": "t_{B/A}", "name": "Vertical tangential deviation of point B relative to tangent at point A", "unit": "m"},
      {"sym": "A", "name": "Total area of bending moment diagram between sections A and B", "unit": "kN\\cdot m^2"},
      {"sym": "\\bar{x}_B", "name": "Centroidal distance of moment diagram from reference point B", "unit": "m"}
    ],
    "notes": "Crucial for propped cantilever reaction evaluation by setting tangential deviation t_{B/A} = 0."
  },
  {
    "id": "sa1-f09-max-bm-moving-udl",
    "unit": 4,
    "title": "Maximum Bending Moment Under Moving UDL Shorter Than Span",
    "frequency": "High Probability (3x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\frac{x_1}{a} = \\frac{x}{L} \\quad \\iff \\quad \\frac{x_1}{x} = \\frac{a - x_1}{L - x}",
    "latex_sub": "M_{x,\\max} = w \\cdot \\frac{a x (L - x)}{L} - \\frac{w a^2 x^2}{2 L^2}",
    "latex_raw": "\\frac{x_1}{a} = \\frac{x}{L}",
    "params": [
      {"sym": "a", "name": "Length of moving uniformly distributed load", "unit": "m"},
      {"sym": "x_1", "name": "Portion of load length situated to the left of target section X", "unit": "m"},
      {"sym": "x", "name": "Distance of target section X from left support", "unit": "m"},
      {"sym": "L", "name": "Total span of simply supported beam", "unit": "m"},
      {"sym": "w", "name": "Intensity of the moving uniformly distributed load", "unit": "kN/m"}
    ],
    "notes": "Condition requires load to be divided by section in identical ratio as section divides the span."
  },
  {
    "id": "sa1-f10-absolute-max-bm-rolling-loads",
    "unit": 4,
    "title": "Absolute Maximum Bending Moment Under Wheel Load Train",
    "frequency": "Core Rolling Load Formula",
    "freq_badge": "badge-repeated",
    "latex_main": "M_{\\text{abs},\\max} = \\frac{R}{L} \\left(\\frac{L}{2} - \\frac{d}{2}\\right)^2 - \\sum_{\\text{left}} W_i d_i",
    "latex_sub": "\\text{Mid-span bisects distance between load } W_k \\text{ and resultant } R",
    "latex_raw": "M_{\\text{abs},\\max} = \\frac{R}{L} (L/2 - d/2)^2 - \\sum W_i d_i",
    "params": [
      {"sym": "R", "name": "Total resultant of moving wheel loads system", "unit": "kN"},
      {"sym": "d", "name": "Distance between critical wheel load W_k and total resultant R", "unit": "m"},
      {"sym": "L", "name": "Span of simply supported girder", "unit": "m"},
      {"sym": "W_i", "name": "Individual wheel loads lying to the left of critical wheel", "unit": "kN"}
    ],
    "notes": "Critical load W_k is generally the heavier wheel situated closest to the resultant force R."
  },
  {
    "id": "sa1-f11-ild-three-hinged-arch-thrust",
    "unit": 5,
    "title": "Influence Line for Horizontal Thrust in Three-Hinged Arch",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "H_{\\text{ILD}} = \\begin{cases} \\frac{z}{2r}, & 0 \\le z \\le \\frac{L}{2} \\\\[6pt] \\frac{L - z}{2r}, & \\frac{L}{2} < z \\le L \\end{cases}",
    "latex_sub": "y_{\\max} = \\frac{L}{4r} \\quad (\\text{at crown hinge } z = L/2)",
    "latex_raw": "H = \\frac{z}{2r}",
    "params": [
      {"sym": "H_{\\text{ILD}}", "name": "Horizontal thrust value per unit vertical moving load", "unit": "kN/kN"},
      {"sym": "z", "name": "Position of unit vertical moving load from left hinge", "unit": "m"},
      {"sym": "r", "name": "Central rise of the arch", "unit": "m"},
      {"sym": "L", "name": "Span of the arch", "unit": "m"}
    ],
    "notes": "Triangular influence line diagram with peak apex \\frac{L}{4r} located strictly at central crown hinge."
  },
  {
    "id": "sa1-f12-three-hinged-arch-normal-radial",
    "unit": 5,
    "title": "Normal Thrust and Radial Shear in Three-Hinged Arch",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "N_x = H \\cos\\theta + V_x \\sin\\theta, \\qquad S_x = V_x \\cos\\theta - H \\sin\\theta",
    "latex_sub": "\\tan\\theta = \\frac{dy}{dx} = \\frac{4r}{L^2} (L - 2x)",
    "latex_raw": "N_x = H \\cos\\theta + V_x \\sin\\theta",
    "params": [
      {"sym": "N_x", "name": "Normal compressive thrust perpendicular to arch cross-section", "unit": "kN"},
      {"sym": "S_x", "name": "Radial shear force parallel to arch cross-section", "unit": "kN"},
      {"sym": "H", "name": "Horizontal reaction thrust", "unit": "kN"},
      {"sym": "V_x", "name": "Net vertical shear force on equivalent beam at section x", "unit": "kN"},
      {"sym": "\\theta", "name": "Slope angle of arch axis with horizontal at section x", "unit": "rad"}
    ],
    "notes": "Sign convention: \\theta is positive when slope rises from left to right."
  },
  {
    "id": "sa1-f13-general-cable-theorem",
    "unit": 5,
    "title": "General Cable Theorem",
    "frequency": "High Probability (3x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "H \\cdot y = M_x \\quad \\implies \\quad y = \\frac{M_x}{H}",
    "latex_sub": "T_{\\max} = \\sqrt{H^2 + V_{\\max}^2} = H \\sec\\theta_{\\max}",
    "latex_raw": "H \\cdot y = M_x",
    "params": [
      {"sym": "H", "name": "Horizontal component of cable tension (constant throughout cable)", "unit": "kN"},
      {"sym": "y", "name": "Vertical sag or dip of cable at horizontal distance x", "unit": "m"},
      {"sym": "M_x", "name": "Bending moment at section x on simply supported beam of same span and loading", "unit": "kN\\cdot m"},
      {"sym": "T_{\\max}", "name": "Maximum cable tension occurring at highest support point", "unit": "kN"}
    ],
    "notes": "Shows cable takes exact funicular polygon / shape of simply supported beam bending moment diagram."
  },
  {
    "id": "sa1-f14-cable-different-levels",
    "unit": 5,
    "title": "Cable Supported at Unequal Support Levels",
    "frequency": "Core Cable Formula",
    "freq_badge": "badge-core",
    "latex_main": "l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}}, \\qquad l_2 = \\frac{L \\sqrt{h_2}}{\\sqrt{h_1} + \\sqrt{h_2}}",
    "latex_sub": "H = \\frac{w l_1^2}{2h_1} = \\frac{w l_2^2}{2h_2}, \\qquad T_{\\max} = \\sqrt{H^2 + (w l_1)^2}",
    "latex_raw": "l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}}",
    "params": [
      {"sym": "l_1, l_2", "name": "Horizontal distances from low point C to higher support A and lower support B", "unit": "m"},
      {"sym": "h_1, h_2", "name": "Vertical dips from supports A and B to the lowest point of cable C", "unit": "m"},
      {"sym": "L", "name": "Total horizontal distance between supports A and B (l_1 + l_2 = L)", "unit": "m"},
      {"sym": "w", "name": "Uniformly distributed load per horizontal meter", "unit": "kN/m"},
      {"sym": "T_{\\max}", "name": "Maximum cable tension occurring at higher support A", "unit": "kN"}
    ],
    "notes": "Horizontal tension H is uniform and equal in both halves: H = \\frac{w l_1^2}{2h_1} = \\frac{w l_2^2}{2h_2}."
  },
  {
    "id": "sa1-f15-cable-length-parabola",
    "unit": 5,
    "title": "Total Profile Length of Parabolic Cable",
    "frequency": "Standard Formula",
    "freq_badge": "badge-core",
    "latex_main": "S \\approx L + \\frac{8}{3} \\frac{h^2}{L} - \\frac{32}{5} \\frac{h^4}{L^3}",
    "latex_sub": "S = (l_1 + l_2) + \\frac{2}{3} \\frac{h_1^2}{l_1} + \\frac{2}{3} \\frac{h_2^2}{l_2} \\quad (\\text{supports at different levels})",
    "latex_raw": "S = L + \\frac{8}{3} \\frac{h^2}{L}",
    "params": [
      {"sym": "S", "name": "Total profile arc length along curved cable axis", "unit": "m"},
      {"sym": "L", "name": "Horizontal span between cable supports", "unit": "m"},
      {"sym": "h", "name": "Central vertical dip of cable at midspan", "unit": "m"}
    ],
    "notes": "Derived by integrating ds = \\sqrt{1 + (dy/dx)^2} dx using binomial expansion up to second order."
  },
  {
    "id": "sa1-f16-stiffened-suspension-bridge-thrust",
    "unit": 5,
    "title": "Horizontal Thrust in Cable of Stiffened Suspension Bridge",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "H = \\frac{\\int_0^L M_0 y \\, dx}{\\int_0^L y^2 \\, dx} = \\frac{\\mu_C}{h} = \\frac{W x_1}{2h} \\quad \\left(x_1 \\le \\frac{L}{2}\\right)",
    "latex_sub": "q = \\frac{8H h}{L^2} = \\frac{4 W x_1}{L^2}",
    "latex_raw": "H = \\frac{W x_1}{2h}",
    "params": [
      {"sym": "H", "name": "Horizontal component of cable tension induced by point load W", "unit": "kN"},
      {"sym": "W", "name": "Moving concentrated live load on three-hinged stiffening girder", "unit": "kN"},
      {"sym": "x_1", "name": "Distance of live load from left end hinge of girder", "unit": "m"},
      {"sym": "h", "name": "Central dip of cable at midspan", "unit": "m"},
      {"sym": "q", "name": "Uniform upward tension pull per meter exerted by suspenders on girder", "unit": "kN/m"}
    ],
    "notes": "Three-hinged girder transmits concentrated loads as pure uniform upward pull q to the suspension cable."
  },
  {
    "id": "sa1-f17-girder-bm-shear",
    "unit": 5,
    "title": "Bending Moment & Shear Force in Three-Hinged Stiffening Girder",
    "frequency": "Guaranteed Formula (4x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "M_x = M_0 - H \\cdot y_x, \\qquad V_x = V_0 - H \\tan\\theta_x",
    "latex_sub": "y_x = \\frac{4h}{L^2} x(L - x)",
    "latex_raw": "M_x = M_0 - H \\cdot y_x",
    "params": [
      {"sym": "M_x", "name": "Net bending moment in stiffening girder at section x", "unit": "kN\\cdot m"},
      {"sym": "M_0", "name": "Simply supported beam bending moment due to live loads alone", "unit": "kN\\cdot m"},
      {"sym": "H", "name": "Horizontal tension in cable", "unit": "kN"},
      {"sym": "y_x", "name": "Dip of cable at section x", "unit": "m"},
      {"sym": "V_x", "name": "Net shear force in stiffening girder at section x", "unit": "kN"}
    ],
    "notes": "Dead load of girder and deck produces zero bending moment and zero shear force in the girder."
  },
  {
    "id": "sa1-f18-saddle-vs-pulley-towers",
    "unit": 5,
    "title": "Forces on Tower Pier (Saddle on Rollers vs Pulley Support)",
    "frequency": "High Probability (3x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\text{Saddle: } H_{\\text{pier}} = 0, \\quad V_{\\text{pier}} = H (\\tan\\theta_1 + \\tan\\theta_2)",
    "latex_sub": "\\text{Pulley: } T_1 = T_2 = T, \\quad H_{\\text{pier}} = T (\\cos\\theta_1 - \\cos\\theta_2)",
    "latex_raw": "V_{\\text{pier}} = H (\\tan\\theta_1 + \\tan\\theta_2)",
    "params": [
      {"sym": "H_{\\text{pier}}", "name": "Net horizontal transverse force exerted at top of tower pier", "unit": "kN"},
      {"sym": "V_{\\text{pier}}", "name": "Total vertical axial compressive load delivered to tower pier", "unit": "kN"},
      {"sym": "\\theta_1", "name": "Inclination of main suspension cable with horizontal at tower top", "unit": "deg"},
      {"sym": "\\theta_2", "name": "Inclination of anchor backstay cable with horizontal at tower top", "unit": "deg"},
      {"sym": "T", "name": "Cable tension", "unit": "kN"}
    ],
    "notes": "Saddle on rollers eliminates bending moments in pier by maintaining equal horizontal tension components."
  },
  {
    "id": "sa1-f19-cable-temperature-stress",
    "unit": 5,
    "title": "Thermal Variation of Cable Dip and Horizontal Tension",
    "frequency": "High Probability (3x Repeated)",
    "freq_badge": "badge-repeated",
    "latex_main": "\\Delta h = \\frac{3L}{16h} \\alpha \\cdot T \\cdot S, \\qquad \\Delta H = -H \\frac{\\Delta h}{h}",
    "latex_sub": "\\frac{\\Delta H}{H} = -\\frac{3L}{16h^2} \\alpha \\cdot T \\cdot S",
    "latex_raw": "\\Delta h = \\frac{3L}{16h} \\alpha \\cdot T \\cdot S",
    "params": [
      {"sym": "\\Delta h", "name": "Increase in central cable dip due to temperature rise T", "unit": "m"},
      {"sym": "\\Delta H", "name": "Corresponding reduction in horizontal tension component", "unit": "kN"},
      {"sym": "T", "name": "Rise in environmental temperature", "unit": "^\\circ\\text{C}"},
      {"sym": "\\alpha", "name": "Thermal expansion coefficient of cable steel", "unit": "/^\\circ\\text{C}"},
      {"sym": "S", "name": "Profile length of cable", "unit": "m"}
    ],
    "notes": "A temperature rise expands the cable, causing sag to increase and horizontal pull on towers to decrease."
  },
  {
    "id": "sa1-f20-three-hinged-semicircular-arch",
    "unit": 5,
    "title": "Three-Hinged Semicircular Arch Bending Moment",
    "frequency": "Core Arch Formula",
    "freq_badge": "badge-core",
    "latex_main": "M_\\theta = M_0 - H \\cdot R \\sin\\theta, \\qquad H = \\frac{M_{0,\\text{crown}}}{R}",
    "latex_sub": "y = R \\sin\\theta, \\quad x = R(1 - \\cos\\theta)",
    "latex_raw": "M_\\theta = M_0 - H \\cdot R \\sin\\theta",
    "params": [
      {"sym": "M_\\theta", "name": "Bending moment at section located at angle \\theta from springing", "unit": "kN\\cdot m"},
      {"sym": "H", "name": "Horizontal thrust evaluated by setting moment at crown hinge to zero", "unit": "kN"},
      {"sym": "R", "name": "Radius of the semicircular arch", "unit": "m"},
      {"sym": "M_{0,\\text{crown}}", "name": "Simply supported beam moment at the crown under given load", "unit": "kN\\cdot m"}
    ],
    "notes": "Statically determinate structure with three hinges located at left springing, crown apex, and right springing."
  }
]

# Write canonical_data.json and master_formulas.json
with open(sa1_dir / "canonical_data.json", "w", encoding="utf-8") as f:
    json.dump(canonical_clusters, f, indent=2, ensure_ascii=False)
print(f"✓ Saved {len(canonical_clusters)} canonical clusters to subjects/sa-1/canonical_data.json")

with open(sa1_dir / "master_formulas.json", "w", encoding="utf-8") as f:
    json.dump(master_formulas, f, indent=2, ensure_ascii=False)
print(f"✓ Saved {len(master_formulas)} master formulas to subjects/sa-1/master_formulas.json")
