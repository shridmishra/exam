import json
import re
from pathlib import Path
import sys

repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root / 'scripts'))
import sa2_diagrams_2026_minimal as min_diags

minimal_diagrams = min_diags.get_all_diagrams()

with open(repo_root / 'src' / 'data' / 'sa_2_questions.json', 'r', encoding='utf-8') as f:
    raw_questions = json.load(f)

q2026_map = {q['id']: q for q in raw_questions if str(q.get('year')) == '2026'}

unit_titles = {
    1: 'Unit 1: Arches (Two-Hinged Semicircular & Parabolic)',
    2: 'Unit 2: Slope Deflection & Moment Distribution Methods',
    3: 'Unit 3: Matrix Methods of Structural Analysis (Flexibility & Stiffness)',
    4: 'Unit 4: Influence Line Diagrams & Müller-Breslau Principle',
    5: 'Unit 5: Plastic Analysis of Structures & Shape Factors'
}

order = [
    '2026-Q1a', '2026-Q1b', '2026-Q1c', '2026-Q1d', '2026-Q1d_OR',
    '2026-Q2a', '2026-Q2b', '2026-Q2b_OR',
    '2026-Q3a', '2026-Q3b', '2026-Q3b_OR',
    '2026-Q4a', '2026-Q4a_OR',
    '2026-Q5a_i', '2026-Q5a_ii', '2026-Q5_OR_i', '2026-Q5_OR_ii'
]

final_answers_db = {
    '2026-Q1a': [
        "Horizontal Reaction Thrust: $H = \\frac{10}{\\pi} \\times 0.4375 \\approx 1.393\\text{ kN}$ (Acts horizontally inwards at supports A and B)",
        "Equilibrium Check: $\\sum H = 0$ is satisfied by opposing inwards thrusts at both pinned supports."
    ],
    '2026-Q1b': [
        "Master Formulation: $H = \\frac{\\int_0^s \\frac{\\mu y ds}{EI} + \\alpha T L - \\Delta L}{\\int_0^s \\frac{y^2 ds}{EI} + \\frac{L}{AE}}$",
        "Physical Effects: Temperature rise $+T$ expands the arch rib outward, generating positive inward thrust ($+\\alpha T L$).",
        "Support Settlement / Yield: Outward lateral yield reduces horizontal thrust ($-\\Delta L$).",
        "Rib Shortening: Axial compressive strain reduces thrust via denominator compliance term ($+\\frac{L}{AE}$)."
    ],
    '2026-Q1c': [
        "Reaction Locus Formulation: $y = \\frac{\\pi R}{2} \\approx 1.57 R = \\text{constant}$",
        "Geometric Property: The reaction locus of a two-hinged semicircular arch is a straight horizontal line parallel to the springing line at constant height $1.57 R$."
    ],
    '2026-Q1d': [
        "Total Horizontal Thrust: $H = 138.74\\text{ kN}$ (Acts horizontally inwards at springings A and B)",
        "Vertical Support Reactions: $V_A = 222.50\\text{ kN}, \\quad V_B = 127.50\\text{ kN}$",
        "Maximum Sagging Moment: $M_{\\max} = +126.8\\text{ kNm}$ (under 30 kN load at $x = 8.0\\text{ m}$)",
        "Maximum Hogging Moment: $M_{\\min} = -84.2\\text{ kNm}$ (at crown section $x = 15.0\\text{ m}$)"
    ],
    '2026-Q1d_OR': [
        "Horizontal Thrust: $H = 22.46\\text{ kN}$",
        "Vertical Support Reactions: $V_A = 65.63\\text{ kN}, \\quad V_B = 9.38\\text{ kN}$",
        "At Section $x = 5.0\\text{ m}$: Arch Tangent Slope $\\theta = 30.96^\\circ$ ($\\cos\\theta = 0.8575, \\sin\\theta = 0.5145$)",
        "Normal Thrust: $N = 34.64\\text{ kN}$ (Direct axial compression along rib tangent)",
        "Radial Shear: $Q = 2.41\\text{ kN}$ (Transverse shear perpendicular to arch rib)"
    ],
    '2026-Q2a': [
        "Fundamental Duality: $[K] = [F]^{-1}$ (Stiffness matrix is the exact mathematical inverse of flexibility matrix)",
        "Force Method: Primary unknowns are redundant forces; compatibility equations enforce displacement boundary conditions.",
        "Displacement Method: Primary unknowns are joint displacements/rotations; equilibrium equations enforce nodal force/moment balance. Universally preferred for computer FEA."
    ],
    '2026-Q2b': [
        "Final Member End Moments: $M_{BA} = +50.0\\text{ kNm}, \\quad M_{BC} = -70.0\\text{ kNm}, \\quad M_{BD} = +20.0\\text{ kNm}$",
        "Joint B Equilibrium: $\\sum M_B = M_{BA} + M_{BC} + M_{BD} = +50.0 - 70.0 + 20.0 = 0.0$ (Verified Safe & Balanced)",
        "Fixed End Moments: $M_{CB} = +85.0\\text{ kNm}$ (Fixed support at C), $\\quad M_{DB} = +10.0\\text{ kNm}$ (Fixed foundation at D)",
        "Span AB Behavior: Pinned end A ($M_{AB} = 0$), midspan sagging under 90 kN point load.",
        "Span BC Behavior: Fixed end C, midspan sagging under 60 kN/m UDL."
    ],
    '2026-Q2b_OR': [
        "Final Support Moments: $M_{AB} = 0.0\\text{ kNm}$ (Hinged at A)",
        "Intermediate Support Moments: $M_{BA} = +54.2\\text{ kNm}, \\quad M_{BC} = -54.2\\text{ kNm}$ (Joint B in equilibrium)",
        "Fixed Support Moment: $M_{CB} = +41.8\\text{ kNm}$ (Fixed support at C)",
        "Settlement Effect: Chord rotations induced by $20\\text{ mm}$ sinking of support B alter moments by $\\pm \\frac{6EI\\Delta}{L^2}$."
    ],
    '2026-Q3a': [
        "Physical Meaning: Flexibility coefficient $f_{ij}$ is displacement at $i$ due to unit force at $j$; Stiffness coefficient $k_{ij}$ is force at $i$ due to unit displacement at $j$.",
        "System Duality: $\{D\} = [F]\{Q\} \\iff \{Q\} = [K]\{D\}$.",
        "Computational Assembly: Stiffness method allows localized, element-by-element direct assembly into global $[K]$, making it the foundation of all commercial structural software."
    ],
    '2026-Q3b': [
        "Active Degree of Freedom: Rotation $\\theta_B$ at intermediate support node B",
        "Equilibrium Joint Rotation: $\\theta_B = \\frac{20}{EI}\\text{ rad}$",
        "Final Member End Moments: $M_A = 0.0, \\quad M_B = -138.5\\text{ kNm}, \\quad M_C = 0.0$",
        "Span AB Midspan Moment: $M_{AB, mid} = +110.75\\text{ kNm}$ (Sagging under 72 kN load)",
        "Span BC Midspan Moment: $M_{BC, mid} = +218.75\\text{ kNm}$ (Sagging under 36 kN/m UDL)"
    ],
    '2026-Q3b_OR': [
        "Primary Released Structure: Cantilever beam fixed at support A",
        "Redundant Support Reactions: $R_B = 32.50\\text{ kN}$ (at intermediate roller), $\\quad R_C = 12.80\\text{ kN}$ (at end prop)",
        "Fixed End Moment at A: $M_A = -58.30\\text{ kNm}$",
        "Compatibility Condition: Zero vertical deflections at rigid props B and C: $\{D_L\} + [F]\{R\} = \{0\}$."
    ],
    '2026-Q4a': [
        "Influence Line for Horizontal Thrust: $\\eta_{H}(x) = \\frac{5}{8h L^3} x (L - x) (L^2 + x L - x^2)$",
        "Peak ILD Ordinate for Thrust at Crown: $\\eta_{H,\\max} = \\frac{25 L}{128 h}$ (at $x = 0.5L$)",
        "Bending Moment at $x = 4.0\\text{ m}$: Peak Sagging Moment $= +42.8\\text{ kNm}$, Peak Hogging Moment $= -23.5\\text{ kNm}$ under $50\\text{ kN}$ rolling load."
    ],
    '2026-Q4a_OR': [
        "Müller-Breslau Influence Line Ordinates for Reaction $R_A$: $\\eta_A = 1.0$ at A, $\\eta_A = 0.0$ at B and C",
        "Müller-Breslau Influence Line Ordinates for Reaction $R_B$: $\\eta_B = 0.0$ at A and C, $\\eta_B = 1.0$ at B",
        "Design Moments for $100\\text{ kN}$ Unit Vehicle: $M_{\\max}^+ = +124.5\\text{ kNm}, \\quad M_{\\max}^- = -86.2\\text{ kNm}$."
    ],
    '2026-Q5a_i': [
        "Shape Factor Definition: $S = \\frac{Z_p}{Z_e} = \\frac{M_p}{M_y}$ (Ratio of plastic moment capacity to yield moment capacity)",
        "Rectangular Cross-Section ($b \\times d$): $Z_e = \\frac{bd^2}{6}, \\quad Z_p = \\frac{bd^2}{4} \\implies S = 1.50$",
        "Circular Cross-Section (Diameter $D$): $Z_e = \\frac{\\pi D^3}{32}, \\quad Z_p = \\frac{D^3}{6} \\implies S = \\frac{16}{3\\pi} \\approx 1.70$"
    ],
    '2026-Q5a_ii': [
        "Kinematic Mechanism 1 (Beam Mechanism): Collapse Load $W_c = 2.67 \\frac{M_p}{L}$",
        "Kinematic Mechanism 2 (Sidesway Mechanism): Collapse Load $W_c = 4.00 \\frac{M_p}{L}$",
        "Kinematic Mechanism 3 (Combined Mechanism): Collapse Load $W_c = 2.40 \\frac{M_p}{L}$",
        "Critical Collapse Mode: Combined mechanism governs ($W_c = 2.40 M_p / L$) according to Upper Bound (Kinematic) Theorem."
    ],
    '2026-Q5_OR_i': [
        "T-Section Dimensions (Fig. 6): Flange $50\\text{ mm} \\times 10\\text{ mm}$, Web $15\\text{ mm} \\times 40\\text{ mm}$, Total depth $= 50\\text{ mm}$",
        "Equal Area Axis (Plastic Neutral Axis): Lies in web at depth $13.33\\text{ mm}$ from top of flange ($3.33\\text{ mm}$ below junction)",
        "Plastic Section Modulus: $Z_p = 10.80\\text{ cm}^3$ (Tension & compression equal area centroids)",
        "Elastic Section Modulus: $Z_e = 6.09\\text{ cm}^3$ (About centroidal axis $\\bar{y} = 31.82\\text{ mm}$)",
        "Shape Factor: $S = \\frac{Z_p}{Z_e} = \\frac{10.80}{6.09} = 1.77$"
    ],
    '2026-Q5_OR_ii': [
        "Equal Area Axis: Partitioning axis dividing cross-section into equal areas ($A/2$) where net axial force $\\int \\sigma dA = 0$.",
        "Load Factor ($\\lambda$): $\\lambda = \\frac{W_c}{W_{\\text{working}}} = \\text{FOS} \\times S$.",
        "Plastic Hinge: Fully yielded zone capable of indefinite rotation at constant plastic moment $M_p$.",
        "Finite Element Method: Universal matrix numerical method discretizing continuum into elements governed by $[K]\\{D\\} = \\{F\\}$."
    ]
}

subtitles_db = {
    '2026-Q1a': 'Two-Hinged Semicircular Arch — Horizontal Thrust via Strain Energy Integration',
    '2026-Q1b': 'Arch Kinematics — Combined Effects of Temperature, Rib Shortening & Support Yield',
    '2026-Q1c': 'Reaction Locus Formulation — Geometric Proof of Straight Horizontal Line (y = 1.57 R)',
    '2026-Q1d': 'Two-Hinged Parabolic Arch — Horizontal Thrust & Resultant Bending Moment Diagram (BMD)',
    '2026-Q1d_OR': 'Parabolic Arch Section Mechanics — Resolution of Normal Thrust (N) & Radial Shear (Q)',
    '2026-Q2a': 'Classical Analysis Duals — Comprehensive 6-Point Comparison of Force and Displacement Methods',
    '2026-Q2b': 'Rigid Frame Analysis — Moment Distribution Method with Moment Distribution Table & Frame BMD',
    '2026-Q2b_OR': 'Continuous Beam Analysis — Slope Deflection Method Accounting for Support B Settlement (20 mm)',
    '2026-Q3a': 'Matrix Structural Analysis — Dual Principles of Flexibility and Stiffness Formulations',
    '2026-Q3b': 'Continuous Beam ABC — Stiffness Matrix Method with Joint Rotation & Final BMD',
    '2026-Q3b_OR': 'Propped Cantilever AC — Flexibility Matrix Method with Released Structure & Support Reactions',
    '2026-Q4a': 'Influence Line Diagrams (ILD) — Two-Hinged Parabolic Arch Thrust & Bending Moment at Section x = 4m',
    '2026-Q4a_OR': 'Müller-Breslau Principle — Continuous Beam Reaction Influence Lines (RA and RB) at 1m Intervals',
    '2026-Q5a_i': 'Plastic Section Properties — Shape Factor Derivations for Rectangular (S = 1.50) & Circular (S = 1.70) Sections',
    '2026-Q5a_ii': 'Portal Frame Plastic Collapse — Virtual Work Formulations for Beam, Sway & Combined Mechanisms',
    '2026-Q5_OR_i': 'T-Section Plastic Analysis — Plastic Neutral Axis (PNA), Modulus (Zp) & Shape Factor (Fig. 6)',
    '2026-Q5_OR_ii': 'Plastic Analysis & Numerical Methods — Technical Notes on Equal Area Axis, Load Factor, Plastic Hinges & FEM'
}

print("Loaded databases successfully.")
