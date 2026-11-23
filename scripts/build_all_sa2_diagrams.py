#!/usr/bin/env python3
"""
Master Injector for Structural Analysis - II Engineering Diagrams.
Loads verified diagram generators for 2026, 2024, 2023, and 2022,
injects them cleanly into `subjects/sa-2/compile_data.py`, and updates `src/data/sa_2_questions.json`.
"""

import sys
import re
import pprint
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
if str(repo_root / "scripts") not in sys.path:
    sys.path.insert(0, str(repo_root / "scripts"))
if str(repo_root / "subjects" / "sa-2") not in sys.path:
    sys.path.insert(0, str(repo_root / "subjects" / "sa-2"))

import sa2_diagrams_2026 as d26
import sa2_diagrams_2026_extended as ext
import sa2_diagrams_2024 as d24
import sa2_diagrams_2023 as d23
import sa2_diagrams_2022 as d22
import compile_data

print("Loading questions from compile_data.py...")
questions = compile_data.questions

def clean_existing_diagrams(html: str) -> str:
    """Removes any previous diagram box wrappers to avoid duplicate stacking."""
    cleaned = re.sub(r'<div class="sol-diagram-box">[\s\S]*?</div>\s*', '', html)
    return cleaned.strip()

# =========================================================================
# 1. 2026-Q2b: Full multi-step solution injection
# =========================================================================
fig1 = d26.diag_2026_q2b_frame()
fig2 = d26.diag_2026_q2b_fem()
fig3 = d26.diag_2026_q2b_joint()
fig4 = d26.diag_2026_q2b_sfd()
fig5 = d26.diag_2026_q2b_bmd()

sol_2026_q2b = (
    '<strong>1. Problem Identification & Structural Frame Details:</strong><br>\n'
    + fig1 + '\n'
    '<ul class="sol-list">\n'
    '  <li><span class="sol-item-num">1.</span> <strong>Joint Geometry & Members:</strong> Rigid node B interconnects three framing elements:\n'
    '    <br>&bull; <em>Span AB:</em> Length $L_1 = 3\\text{ m}$, flexural rigidity $I$, pinned end at A, carrying concentrated point load $W = 90\\text{ kN}$ at $a = 1\\text{ m}, b = 2\\text{ m}$.\n'
    '    <br>&bull; <em>Span BC:</em> Length $L_2 = 4\\text{ m}$, flexural rigidity $I$, fixed support at C, carrying uniformly distributed load $w = 60\\text{ kN/m}$.\n'
    '    <br>&bull; <em>Column BD:</em> Height $H = 4\\text{ m}$, flexural rigidity $2I$, fixed foundation base at D, no transverse lateral load.\n'
    '  </li>\n'
    '</ul>\n\n'
    '<strong>2. Fixed End Moments (FEM Calculation & Member Diagrams):</strong><br>\n'
    + fig2 + '\n'
    '<ul class="sol-list">\n'
    '  <li><span class="sol-item-num">2.</span> <strong>Span AB ($L = 3\\text{ m}$, Pinned at A):</strong>\n'
    '    <br>For standard fixed-fixed beam:\n'
    '    <br>$$MF_{AB} = -\\frac{W a b^2}{L^2} = -\\frac{90(1)(2^2)}{3^2} = -40.0\\text{ kN}\\cdot\\text{m}$$\n'
    '    <br>$$MF_{BA} = +\\frac{W a^2 b}{L^2} = +\\frac{90(1^2)(2)}{3^2} = +20.0\\text{ kN}\\cdot\\text{m}$$\n'
    '    <br>Since support A is a simple hinge/roller ($M_{AB} = 0$), release hinge A and modify FEM at B:\n'
    '    <br>$$MF\'_{BA} = MF_{BA} - \\frac{MF_{AB}}{2} = +20.0 - \\left(\\frac{-40.0}{2}\\right) = +40.0\\text{ kN}\\cdot\\text{m}$$\n'
    '  </li>\n'
    '  <li><span class="sol-item-num">3.</span> <strong>Span BC ($L = 4\\text{ m}$, Fixed at C):</strong>\n'
    '    <br>$$MF_{BC} = -\\frac{w L^2}{12} = -\\frac{60(4^2)}{12} = -80.0\\text{ kN}\\cdot\\text{m}$$\n'
    '    <br>$$MF_{CB} = +\\frac{w L^2}{12} = +\\frac{60(4^2)}{12} = +80.0\\text{ kN}\\cdot\\text{m}$$\n'
    '  </li>\n'
    '  <li><span class="sol-item-num">4.</span> <strong>Column BD ($L = 4\\text{ m}$, Fixed at D):</strong>\n'
    '    <br>No transverse loads act along column length: $MF_{BD} = 0.0, \\quad MF_{DB} = 0.0$.\n'
    '  </li>\n'
    '</ul>\n\n'
    '<strong>3. Member Rotational Stiffness & Distribution Factors at Joint B:</strong><br>\n'
    '<ul class="sol-list">\n'
    '  <li><span class="sol-item-num">5.</span> <strong>Relative Stiffness Formulation ($k$):</strong>\n'
    '    <br>&bull; Member BA (far end A pinned): $k_{BA} = \\frac{3}{4} \\frac{I}{L_1} = \\frac{3}{4} \\frac{I}{3} = 0.250 I$\n'
    '    <br>&bull; Member BC (far end C fixed): $k_{BC} = \\frac{I}{L_2} = \\frac{I}{4} = 0.250 I$\n'
    '    <br>&bull; Column BD (far end D fixed): $k_{BD} = \\frac{2I}{H} = \\frac{2I}{4} = 0.500 I$\n'
    '    <br>Total Joint Stiffness: $\\sum k_B = 0.250I + 0.250I + 0.500I = 1.000 I$.\n'
    '  </li>\n'
    '  <li><span class="sol-item-num">6.</span> <strong>Distribution Factors ($DF = k / \\sum k$):</strong>\n'
    '    <br>&bull; $DF_{BA} = \\frac{0.250}{1.000} = 0.25$\n'
    '    <br>&bull; $DF_{BC} = \\frac{0.250}{1.000} = 0.25$\n'
    '    <br>&bull; $DF_{BD} = \\frac{0.500}{1.000} = 0.50$\n'
    '    <br>Check: $\\sum DF = 0.25 + 0.25 + 0.50 = 1.00$ <span class="sol-badge-safe">OK</span>\n'
    '  </li>\n'
    '</ul>\n\n'
    '<strong>4. Moment Distribution Computational Table:</strong><br>\n'
    '<div class="sol-table-wrap">\n'
    '<table class="sol-table">\n'
    '  <thead>\n'
    '    <tr>\n'
    '      <th>Joint</th>\n'
    '      <th>A</th>\n'
    '      <th colspan="3" style="text-align: center;">B</th>\n'
    '      <th>C</th>\n'
    '      <th>D</th>\n'
    '    </tr>\n'
    '    <tr>\n'
    '      <th>Member</th>\n'
    '      <th>AB</th>\n'
    '      <th>BA</th>\n'
    '      <th>BC</th>\n'
    '      <th>BD</th>\n'
    '      <th>CB</th>\n'
    '      <th>DB</th>\n'
    '    </tr>\n'
    '    <tr>\n'
    '      <th>Distribution Factor (DF)</th>\n'
    '      <td>—</td>\n'
    '      <td><strong>0.25</strong></td>\n'
    '      <td><strong>0.25</strong></td>\n'
    '      <td><strong>0.50</strong></td>\n'
    '      <td>—</td>\n'
    '      <td>—</td>\n'
    '    </tr>\n'
    '  </thead>\n'
    '  <tbody>\n'
    '    <tr>\n'
    '      <td><strong>Initial Modified FEM (kNm)</strong></td>\n'
    '      <td>0.0</td>\n'
    '      <td>+40.0</td>\n'
    '      <td>-80.0</td>\n'
    '      <td>0.0</td>\n'
    '      <td>+80.0</td>\n'
    '      <td>0.0</td>\n'
    '    </tr>\n'
    '    <tr>\n'
    '      <td><strong>Joint B Unbalance & Balance</strong><br><span class="text-xs text-muted-foreground">Unbalance = +40 - 80 = -40 kNm &rarr; Apply +40 kNm</span></td>\n'
    '      <td>—</td>\n'
    '      <td>+10.0</td>\n'
    '      <td>+10.0</td>\n'
    '      <td>+20.0</td>\n'
    '      <td>—</td>\n'
    '      <td>—</td>\n'
    '    </tr>\n'
    '    <tr>\n'
    '      <td><strong>Carry-Over (COF = +0.5 to fixed ends)</strong></td>\n'
    '      <td>—</td>\n'
    '      <td>—</td>\n'
    '      <td>—</td>\n'
    '      <td>—</td>\n'
    '      <td>+5.0</td>\n'
    '      <td>+10.0</td>\n'
    '    </tr>\n'
    '    <tr class="sol-table-total">\n'
    '      <td><strong>Final Moments (kNm)</strong></td>\n'
    '      <td><strong>0.0</strong></td>\n'
    '      <td><strong>+50.0</strong></td>\n'
    '      <td><strong>-70.0</strong></td>\n'
    '      <td><strong>+20.0</strong></td>\n'
    '      <td><strong>+85.0</strong></td>\n'
    '      <td><strong>+10.0</strong></td>\n'
    '    </tr>\n'
    '  </tbody>\n'
    '</table>\n'
    '</div>\n\n'
    '<strong>5. Free Body Diagrams & Joint Equilibrium Verification:</strong><br>\n'
    + fig3 + '\n'
    '<ul class="sol-list">\n'
    '  <li><span class="sol-item-num">7.</span> <strong>Member Free Body Details:</strong>\n'
    '    <br>&bull; <em>Member AB:</em> $M_{AB} = 0$, $M_{BA} = 50.0\\text{ kNm}$ (hogging at B). Vertical reaction at A is $R_A = \\frac{90(2) - 50}{3} = 43.33\\text{ kN} \\uparrow$, shear at B is $V_{BA} = 46.67\\text{ kN} \\uparrow$.\n'
    '    <br>&bull; <em>Member BC:</em> $M_{BC} = 70.0\\text{ kNm}$ (hogging), $M_{CB} = 85.0\\text{ kNm}$ (hogging). Shear reactions: $V_{B} = 116.25\\text{ kN} \\uparrow$, $V_{C} = 123.75\\text{ kN} \\uparrow$.\n'
    '    <br>&bull; <em>Column BD:</em> Top moment $M_{BD} = 20.0\\text{ kNm}$, base moment $M_{DB} = 10.0\\text{ kNm}$. Column shear force $H_D = \\frac{20 + 10}{4} = 7.5\\text{ kN} \\rightarrow$.\n'
    '  </li>\n'
    '  <li class="sol-item-final"><span class="sol-item-num">8.</span> <strong>Joint Equilibrium Summary:</strong>\n'
    '    <br>$$\\sum M_B = M_{BA} + M_{BC} + M_{BD} = +50.0 - 70.0 + 20.0 = 0.0\\text{ kN}\\cdot\\text{m}$$\n'
    '    <br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_A = 0, \\quad M_{BA} = +50\\text{ kNm}, \\quad M_{BC} = -70\\text{ kNm}, \\quad M_{BD} = +20\\text{ kNm}, \\quad M_{CB} = +85\\text{ kNm}, \\quad M_{DB} = +10\\text{ kNm}$</span>\n'
    '  </li>\n'
    '</ul>\n\n'
    '<strong>6. Shear Force Diagram (SFD):</strong><br>\n'
    + fig4 + '\n\n'
    '<strong>7. Final Bending Moment Diagram (BMD):</strong><br>\n'
    + fig5
)

# Question-by-question mapping of diagram injections
DIAGRAM_MAP = {
    # 2026 Examination Paper (Comprehensive Step-by-Step Solvable Diagrams)
    "2026-Q1a": [d26.diag_2026_q1a(), ext.diag_2026_q1a_element()],
    "2026-Q1b": [d26.diag_2026_q1b(), ext.diag_2026_q1b_element()],
    "2026-Q1c": [d26.diag_2026_q1c(), ext.diag_2026_q1c_geometry()],
    "2026-Q1d": [d26.diag_2026_q1d_loading(), ext.diag_2026_q1d_bm_components(), ext.diag_2026_q1d_bmd()],
    "2026-Q1d_OR": [ext.diag_2026_q1d_or_loading(), d26.diag_2026_q1d_or_section()],
    "2026-Q2a": [ext.diag_2026_q2a_force_method(), ext.diag_2026_q2a_disp_method()],
    "2026-Q2b_OR": [ext.diag_2026_q2b_or_beam(), d26.diag_2026_q2b_or_settlement(), ext.diag_2026_q2b_or_bmd()],
    "2026-Q3a": [ext.diag_2026_q3a_matrix_dual()],
    "2026-Q3b": [d26.diag_2026_q3b_beam(), ext.diag_2026_q3b_unit_rotation(), ext.diag_2026_q3b_bmd()],
    "2026-Q3b_OR": [d26.diag_2026_q3b_or_beam(), ext.diag_2026_q3b_or_released(), ext.diag_2026_q3b_or_bmd()],
    "2026-Q4a": [d26.diag_2026_q4a_ild(), ext.diag_2026_q4a_ild_moment()],
    "2026-Q4a_OR": [d26.diag_2026_q4a_or_ild(), ext.diag_2026_q4a_or_ild_rb()],
    "2026-Q5a_i": [ext.diag_2026_q5a_rect(), ext.diag_2026_q5a_circ(), d26.diag_2026_q5a_stress()],
    "2026-Q5a_ii": [ext.diag_2026_q5a_ii_frame(), ext.diag_2026_q5a_ii_beam_mech(), ext.diag_2026_q5a_ii_sway_mech(), ext.diag_2026_q5a_ii_combined_mech(), ext.diag_2026_q5a_ii_collapse_bmd()],
    "2026-Q5_OR_i": [ext.diag_2026_q5_or_i_elastic_na(), d26.diag_2026_q5_or_i_tsection()],
    "2026-Q5_OR_ii": [ext.diag_2026_q5_or_ii_equal_area(), ext.diag_2026_q5_or_ii_plastic_hinge()],

    # 2024 Examination Paper
    "2024-Q1": [d24.diag_2024_q1_frame(), d24.diag_2024_q1_sway()],
    "2024-Q2": [d24.diag_2024_q1_frame()],
    "2024-Q3": [d24.diag_2024_q3_arch()],
    "2024-Q4": [d24.diag_2024_q4_beam()],
    "2024-Q5": [d24.diag_2024_q5_column_analogy()],
    "2024-Q6": [d24.diag_2024_q6_ild()],
    "2024-Q7a": [d24.diag_2024_q7a_islb()],
    "2024-Q8a": [d24.diag_2024_q8a_fem_mesh()],

    # 2023 Examination Paper
    "2023-Q1": [d23.diag_2023_q1_frame()],
    "2023-Q2": [d23.diag_2023_q1_frame()],
    "2023-Q3": [d23.diag_2023_q3_arch()],
    "2023-Q4": [d23.diag_2023_q4_fixed_beam()],
    "2023-Q6": [d23.diag_2023_q6_ild()],
    "2023-Q7": [d23.diag_2023_q7_frame()],

    # 2022 Examination Paper
    "2022-Q1a": [d22.diag_2022_q1a_thermal()],
    "2022-Q1b": [d22.diag_2022_q1b_arch()],
    "2022-Q1c_OR": [d22.diag_2022_q1c_funicular()],
    "2022-Q2b": [d22.diag_2022_q2b_frame()],
    "2022-Q2b_OR": [d22.diag_2022_q2b_or_beam()],
    "2022-Q3a": [d22.diag_2022_q3a_ild_panel()],
    "2022-Q3b": [d22.diag_2022_q3b_ild()],
}

updated_count = 0
for q in questions:
    qid = q["id"]
    if qid == "2026-Q2b":
        q["solution"] = sol_2026_q2b
        q["formatted_solution"] = sol_2026_q2b
        updated_count += 1
        print(f"✓ Fully replaced multi-step solution for {qid} (5 step-wise diagrams: Fig 1, FEM, FBD, SFD, BMD)")
    elif qid in DIAGRAM_MAP:
        diags = DIAGRAM_MAP[qid]
        clean_sol = clean_existing_diagrams(q["solution"])
        diag_block = "\n".join(diags)
        new_sol = diag_block + "\n" + clean_sol
        q["solution"] = new_sol
        q["formatted_solution"] = new_sol
        updated_count += 1
        print(f"✓ Injected {len(diags)} diagram(s) into {qid}")

header = '''"""
Complete Question Dataset for Structural Analysis - II (CE 31505 / CE 31504 / CE 4102)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester V / VI (III Year B.Tech / B.E. 4YDC).

Archive contains 44 verified questions across 4 examination papers:
  - April-May 2026 (17 questions)
  - April 2024 (10 questions)
  - April 2023 (9 questions)
  - April 2022 (8 questions)
"""

import os
import json
from pathlib import Path

questions = '''

compile_data_path = repo_root / "subjects" / "sa-2" / "compile_data.py"
with open(compile_data_path, "w", encoding="utf-8") as f:
    f.write(header)
    f.write(pprint.pformat(questions, indent=2, width=120))
    f.write("\n\nverified_questions = questions\n")

print(f"\n=======================================================")
print(f" Successfully injected diagrams into {updated_count} questions in compile_data.py!")
print(f"=======================================================\n")
