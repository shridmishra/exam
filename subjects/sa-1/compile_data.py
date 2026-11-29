"""
Complete Verified Question Bank Dataset for Structural Analysis - I (CE 31007 / CE 31005 / CE 3105)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester V / III Year B.Tech (4YDC).

Archive contains 69 verified questions across 5 examination papers:
  - April 2026 (14 questions)
  - December 2025 (16 questions)
  - November 2024 (14 questions)
  - November 2023 (14 questions)
  - December 2022 (11 questions)
"""

import os
import json
from pathlib import Path

questions = [{'bl': 'BL2',
  'cluster_id': 'sa1_static_kinematic_indeterminacy',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2026 Q.1 (a))',
  'figure_image': '/images/sa-1/snippets/2026-Q1a.png',
  'id': '2026-Q1a',
  'marks': 6,
  'pi': '1.1.1',
  'q_no': 'Q.1 (a)',
  'question': 'Determine the static and kinematic indeterminacy of the structures shown in Figure 1: (a) Fixed portal '
              'frame with internal hinge, (b) Pin-jointed plane truss, (c) Continuous beam with fixed end, internal '
              'hinge, and roller supports.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Static Indeterminacy ($D_s$) Assessment (S. Ramamrutham Method):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Two-Story Portal Frame with Internal Hinge:</strong><br>&bull; Supports: Left '
              'base fixed ($r_A = 3$), right base hinged ($r_B = 2$) $\\implies$ total reactions $r = 3 + 2 = '
              '5$.<br>&bull; Number of joints $j = 6$ (2 base joints + 2 first-floor joints + 2 roof joints); number '
              'of members $m = 6$ (4 columns + 2 beams).<br>&bull; External static indeterminacy: $D_{se} = r - 3 = 5 '
              '- 3 = 2$.<br>&bull; Internal static indeterminacy before hinge release: closed loops $C = 1 \\implies '
              "D_{si}' = 3C = 3(1) = 3$.<br>&bull; Internal hinge on first-story beam connects $m' = 2$ segments "
              "$\\implies$ release $R_r = m' - 1 = 2 - 1 = 1$.<br>&bull; Net Static Indeterminacy: $D_s = 3m + r - 3j "
              '- R_r = 3(6) + 5 - 3(6) - 1 = 23 - 19 = 4$ ($D_{se} = 2, D_{si} = 2$).</li>\n'
              '  <li><strong>Figure 1(b) Pin-Jointed Plane Truss with Cross-Braced Center Bay:</strong><br>&bull; '
              'Joints: 4 bottom chord joints + 2 top chord joints $\\implies j = 6$.<br>&bull; Members: 3 bottom + 1 '
              'top + 2 verticals + 2 outer inclined + 2 crossing diagonals $= m = 10$ (no joint at '
              'X-intersection).<br>&bull; Support reactions: Left hinge ($r_A = 2$) + right roller ($r_B = 1$) '
              '$\\implies r = 3$.<br>&bull; Static Indeterminacy: $D_s = m + r - 2j = 10 + 3 - 2(6) = 13 - 12 = 1$ '
              '($D_{se} = 0$, $D_{si} = 1$).</li>\n'
              '  <li><strong>Figure 1(c) Fixed-Roller Compound Beam with Two Internal Hinges:</strong><br>&bull; '
              'Supports: Left fixed ($r_A = 3$), interior roller ($r_B = 1$), right roller ($r_C = 1$) $\\implies r = '
              '5$.<br>&bull; Two internal hinges provide 2 condition equations ($R_r = 1 + 1 = 2$).<br>&bull; Net '
              'Static Indeterminacy: $D_s = r - 3 - R_r = 5 - 3 - 2 = 0$ (statically determinate Gerber beam; also for '
              'pure vertical loads, $r_v = 4$, 2 equilibrium + 2 hinge equations $= 4 \\implies D_s = 0$).</li>\n'
              '</ul><div class="sol-heading">2. Kinematic Indeterminacy ($D_k$ / Degrees of Freedom) '
              'Assessment:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Portal Frame:</strong><br>&bull; Neglecting axial deformations (inextensible '
              'members): $D_k = 3j - r - m + R_r = 3(6) - 5 - 6 + 1 = 8$ (specifically: 1 rotation at hinged base + 4 '
              'rigid joint rotations + 1 relative hinge rotation + 2 horizontal story sways).<br>&bull; Considering '
              'axial deformations: $D_k = 3j - r + R_r = 18 - 5 + 1 = 14$.</li>\n'
              '  <li><strong>Figure 1(b) Pin-Jointed Plane Truss:</strong><br>&bull; Each pin joint has 2 '
              'translational DOFs ($\\Delta_x, \\Delta_y$): $D_k = 2j - r = 2(6) - 3 = 9$.</li>\n'
              '  <li class="sol-item-final"><strong>Figure 1(c) Compound Beam:</strong><br>&bull; Neglecting axial '
              'deformation: fixed end ($\\theta_A = 0$), rotations at the two rollers ($\\theta_B, \\theta_C$), plus '
              'independent flexural hinge rotations ($\\theta_{H1,L}$ on cantilever $AH_1$ and $\\theta_{H2,R}$ on '
              'span $H_2C$; segment $H_1 B H_2$ is rigid over roller $B$, so $\\theta_B$ fixes $\\Delta_{H1}$ and '
              '$\\Delta_{H2}$).<br>&bull; Using formula ($j = 5$ nodes including hinges, $m = 4$ segments, $R_r = 2$): '
              'flexural $D_k = 2j - r_{\\text{vertical/moment}} - m + R_r = 4$ (with axial DOFs included: $3j - r - m '
              '+ R_r = 15 - 5 - 4 + 2 = 8$).<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">(a) $D_s = 4, D_k = 8$ (inext.); '
              '(b) $D_s = 1, D_k = 9$; (c) $D_s = 0, D_k = 4$ (flexural)</span></li>\n'
              '</ul>',
  'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
  'type': 'Theory',
  'unit': 1,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2026 Q.1 (b))',
  'figure_image': '/images/sa-1/snippets/2026-Q1b.png',
  'id': '2026-Q1b',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.1 (b)',
  'question': 'Draw the Shear Force and Bending Moment Diagram for the Figure 2 using method of Consistent '
              'Deformation. (EI = Constant)',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q1b_sfd_bmd.png" alt="Loading, '
              'Reactions, Shear Force Diagram (SFD) &amp; Tension-Side BMD — April 2026 Q.1(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Loading, Reactions, Shear '
              'Force Diagram (SFD) &amp; Tension-Side BMD — April 2026 Q.1(b)</span></div>\n'
              '<div class="sol-heading">1. Static Indeterminacy & Primary Cantilever Structure (Figure 2):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Beam Geometry & Loading (Figure 2):</strong> Two-span continuous beam $ABC$ with fixed '
              'support at $A$, interior roller at $B$, and end roller at $C$.<br>&bull; Span $AB = 3 + 6 = 9\\text{ '
              'm}$ carrying $W_1 = 80\\text{ kN}$ at $3\\text{ m}$ from $A$ ($6\\text{ m}$ from $B$).<br>&bull; Span '
              '$BC = 2 + 2 = 4\\text{ m}$ carrying $W_2 = 40\\text{ kN}$ at midspan ($2\\text{ m}$ from $B$, i.e., '
              '$11\\text{ m}$ from $A$). $EI = \\text{Constant}$.</li>\n'
              '  <li><strong>Degree of Indeterminacy & Redundants:</strong> Vertical reactions at $A, B, C$ plus '
              'moment $M_A$ give $r_v = 4$ unknowns vs $2$ vertical/moment equilibrium equations $\\implies D_s = 4 - '
              '2 = 2$.<br>&bull; Release roller supports $B$ and $C$ (redundants $R_B$ and $R_C$ acting upwards). '
              'Primary structure is a cantilever $ABC$ of total length $L = 13\\text{ m}$ fixed at $A$.</li>\n'
              '</ul><div class="sol-heading">2. Downward Load Deflections & Flexibility Coefficients ($EI = '
              '\\text{Const.}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Standard Cantilever Deflection Formula:</strong> For a point load $W$ at distance $a$ '
              'from fixed end $A$, downward deflection at $x$ is:<br>&bull; For $x \\le a$: $\\Delta(x) = \\frac{W '
              'x^2}{6EI}(3a - x)$.<br>&bull; For $x > a$: $\\Delta(x) = \\frac{W a^2}{6EI}(3x - a)$.</li>\n'
              '  <li><strong>Downward Deflections Due to External Loads ($80\\text{ kN}$ at $3\\text{ m}$, $40\\text{ '
              'kN}$ at $11\\text{ m}$):</strong><br>&bull; At $B$ ($x = L_1 = 9\\text{ m}$), using $\\Delta_{BL} = '
              '\\sum \\frac{W_i a_i^2}{6EI}(3x - a_i)$:<br>$$\\Delta_{BL} = '
              '\\frac{80(3)^2}{6EI}[3(9) - 3] + \\frac{40(9)^2}{6EI}[3(11) - 9] = \\frac{720(24)}{6EI} + '
              '\\frac{3240(24)}{6EI} = \\frac{2880 + 12960}{EI} = \\frac{15840}{EI}$$<br>&bull; At $C$ ($x = L = 13\\text{ '
              'm}$), using $\\Delta_{CL} = \\sum \\frac{W_i a_i^2}{6EI}(3L - a_i)$:<br>$$\\Delta_{CL} = \\frac{80(3)^2}{6EI}[3(13) - 3] + \\frac{40(11)^2}{6EI}[3(13) - 11] = '
              '\\frac{720(36)}{6EI} + \\frac{4840(28)}{6EI} = \\frac{4320 + 22586.67}{EI} = '
              '\\frac{26906.67}{EI}$$</li>\n'
              '  <li><strong>Flexibility Coefficients (Unit Upward Load at $B$ and $C$):</strong><br>&bull; '
              '$\\delta_{BB} = \\frac{L_1^3}{3EI} = \\frac{9^3}{3EI} = \\frac{243.00}{EI}$<br>&bull; $\\delta_{BC} = \\delta_{CB} = '
              '\\frac{L_1^2}{6EI}(3L - L_1) = \\frac{9^2}{6EI}[3(13) - 9] = \\frac{81(30)}{6EI} = \\frac{405.00}{EI}$<br>&bull; $\\delta_{CC} = '
              '\\frac{L^3}{3EI} = \\frac{13^3}{3EI} = \\frac{2197}{3EI} = \\frac{732.33}{EI}$.</li>\n'
              '</ul><div class="sol-heading">3. Compatibility Equations, Reactions & SFD/BMD Values:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Simultaneous Compatibility System ($\\Delta_B = 0, \\Delta_C = 0$):</strong><br>'
              '$\\delta_{BB} R_B + \\delta_{BC} R_C = \\Delta_{BL}$ and $\\delta_{CB} R_B + \\delta_{CC} R_C = \\Delta_{CL}$:<br>'
              '$$243.00 R_B + 405.00 R_C = 15840.00 \\quad \\text{--- (i)}$$<br>$$405.00 R_B + 732.33 R_C = 26906.67 \\quad '
              '\\text{--- (ii)}$$<br>Solving (i) and (ii): Determinant $D = \\delta_{BB}\\delta_{CC} - \\delta_{BC}^2 = (243)(732.333) - (405)^2 = 177957 - 164025 = '
              '13932$.<br>&bull; $R_B = \\frac{\\Delta_{BL}\\delta_{CC} - \\Delta_{CL}\\delta_{BC}}{D} = \\frac{15840(732.333) - 26906.667(405)}{13932} = \\frac{702960}{13932} = '
              '50.46\\text{ kN}$ (upwards).<br>&bull; $R_C = \\frac{\\delta_{BB}\\Delta_{CL} - \\delta_{BC}\\Delta_{BL}}{D} = \\frac{243(26906.667) - 405(15840)}{13932} = '
              '\\frac{123120}{13932} = 8.84\\text{ kN}$ (upwards).</li>\n'
              '  <li><strong>Fixed End Reactions at $A$:</strong><br>&bull; $R_A = (W_1 + W_2) - (R_B + R_C) = (80 + 40) - (50.46 + 8.84) = '
              '60.71\\text{ kN}$ (upwards).<br>&bull; $M_A = -(W_1 a_1 + W_2 a_2 - R_B L_1 - R_C L) = -(80(3) + 40(11) - 50.457(9) - 8.837(13)) = -(680 - '
              '454.11 - 114.88) = -111.01\\text{ kN}\\cdot\\text{m}$ (hogging).</li>\n'
              '  <li class="sol-item-final"><strong>SFD & BMD Salient Ordinates:</strong><br>&bull; <strong>Shear '
              'Force (SFD):</strong> $V_A = +R_A = +60.71\\text{ kN}$ (from $x=0$ to $3\\text{ m}$); drops to $V_A - W_1 = 60.71 - 80 = '
              '-19.29\\text{ kN}$ ($x=3\\text{ to }9\\text{ m}$); jumps at $B$ to $V_{BL} + R_B = -19.29 + 50.46 = +31.16\\text{ kN}$ '
              '($x=9\\text{ to }11\\text{ m}$); drops at $40\\text{ kN}$ to $V_{BR} - W_2 = 31.16 - 40 = -8.84\\text{ kN}$ '
              '($x=11\\text{ to }13\\text{ m}$), closing to $0$ at $C$.<br>&bull; <strong>Bending Moment '
              '(BMD):</strong> $M_A = -111.01\\text{ kN}\\cdot\\text{m}$ (hogging); under $80\\text{ kN}$ ($x=3\\text{ '
              'm}$): $M_D = M_A + R_A a_1 = -111.01 + 60.71(3) = +71.11\\text{ kN}\\cdot\\text{m}$ (sagging); at $B$: $M_B = R_C L_2 - W_2(L_2/2) = 8.84(4) - '
              '40(2) = -44.65\\text{ kN}\\cdot\\text{m}$ (hogging); under $40\\text{ kN}$ ($x=11\\text{ m}$): $M_E = R_C(L_2/2) = '
              '8.84(2) = +17.67\\text{ kN}\\cdot\\text{m}$ (sagging); $M_C = 0$.<br>&bull; Points of Contraflexure ($M '
              '= 0$): $x = 1.83\\text{ m}$ and $x = 6.69\\text{ m}$ from $A$ in $AB$; $x = 1.43\\text{ m}$ right of '
              '$B$ in $BC$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$R_A = 60.71, R_B = 50.46, R_C = 8.84\\text{ kN}$; $M_A = -111.01, M_B = '
              '-44.65\\text{ kN}\\cdot\\text{m}$; Peaks $+71.11, +17.67\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">4. Salient SFD, Tension-Side BMD &amp; Contraflexure Summary Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Complete Critical Ordinate Table (Measuring $x$ from Fixed End $A$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Section Location</th><th>Distance from $A$</th><th>Shear Force $V$ '
              '(kN)</th><th>Bending Moment $M$ ($\\text{kN}\\cdot\\text{m}$)</th><th>Tension Fibre / '
              'Feature</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Fixed Support $A$</td><td>$0.00\\text{ m}$</td><td>$+60.71$</td><td>$-111.01$ '
              '(Hogging)</td><td>Top fibre (fixing couple)</td></tr>\n'
              '        <tr><td>Contraflexure 1 ($AD$)</td><td>$1.83\\text{ '
              'm}$</td><td>$+60.71$</td><td>$0.00$</td><td>$-111.01 + 60.71x = 0$</td></tr>\n'
              '        <tr><td>Load Point $D$ ($80\\text{ kN}$)</td><td>$3.00\\text{ m}$</td><td>$+60.71 \\to '
              '-19.29$</td><td>$+71.11$ (Sagging)</td><td>Bottom fibre (peak in $AB$)</td></tr>\n'
              '        <tr><td>Contraflexure 2 ($DB$)</td><td>$6.69\\text{ '
              'm}$</td><td>$-19.29$</td><td>$0.00$</td><td>$71.11 - 19.29(x - 3) = 0$</td></tr>\n'
              '        <tr><td>Intermediate Roller $B$</td><td>$9.00\\text{ m}$</td><td>$-19.29 \\to '
              '+31.16$</td><td>$-44.65$ (Hogging)</td><td>Top fibre over support $B$</td></tr>\n'
              '        <tr><td>Contraflexure 3 ($BE$)</td><td>$10.43\\text{ '
              'm}$</td><td>$+31.16$</td><td>$0.00$</td><td>$-44.65 + 31.16(x - 9) = 0$</td></tr>\n'
              '        <tr><td>Load Point $E$ ($40\\text{ kN}$)</td><td>$11.00\\text{ m}$</td><td>$+31.16 \\to '
              '-8.84$</td><td>$+17.67$ (Sagging)</td><td>Bottom fibre (peak in $BC$)</td></tr>\n'
              '        <tr><td>End Roller $C$</td><td>$13.00\\text{ m}$</td><td>$-8.84$</td><td>$0.00$</td><td>Zero '
              'moment at simple end</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2026 Q.1 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2026-Q1c_OR.png',
  'id': '2026-Q1c_OR',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.1 (c) OR',
  'question': 'Analyze the Frame shown in Figure 3 by Consistent Deformation Method. Determine all the reaction '
              'components and draw the shear force and bending moment diagram on tension side. (EI = Constant)',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q1c_or_sfd_bmd.png" alt="Portal '
              'Frame Fixed at A &amp; Roller at D — Loading, SFD &amp; Tension-Side BMD — April 2026 Q.1(c) OR" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Portal Frame Fixed at A '
              '&amp; Roller at D — Loading, SFD &amp; Tension-Side BMD — April 2026 Q.1(c) OR</span></div>\n'
              '<div class="sol-heading">1. Frame Configuration & Redundant Selection (Figure 3):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Frame (Figure 3):</strong> Portal frame $ABCD$ with fixed base at $A$, roller base '
              'at $D$, column heights $AB = CD = 6\\text{ m}$, beam span $BC = 4\\text{ m}$ carrying full UDL $w = '
              '8\\text{ kN/m}$. $EI = \\text{Constant}$.</li>\n'
              '  <li><strong>Static Indeterminacy:</strong> Reactions at $A$ ($r_A = 3$) and roller at $D$ ($r_D = 1$) '
              'give $r = 4$. With 3 equilibrium equations, $D_s = 4 - 3 = 1$. Since $D$ is a roller, horizontal thrust '
              '$H_D = 0 \\implies H_A = 0$.</li>\n'
              '  <li><strong>Primary Determinate Structure:</strong> Release vertical roller reaction $V_D$ (upwards) '
              'at $D$, leaving a cantilever frame $ABCD$ fixed at $A$.</li>\n'
              '</ul><div class="sol-heading">2. Member Moment Equations & Flexibility Integration:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Sign Convention:</strong> Bending moment causing tension on the inside/bottom of the '
              'frame is taken positive (or tension outside positive consistently; here tension on outer/top fiber of '
              '$BC$ &amp; left of $AB$ is $+$, so UDL produces hogging $+M_0$):<br>&bull; <strong>Column $CD$ ($0 \\le '
              'y \\le 6$ from $D$):</strong> $M_0 = 0$, $m = 0$ (no horizontal force at $D$).<br>&bull; <strong>Beam '
              '$BC$ ($0 \\le x \\le L = 4$ from $C$):</strong> External UDL gives $M_0(x) = \\frac{w x^2}{2} = \\frac{8x^2}{2} = 4x^2$ '
              '(tension top); unit upward load $V_D = 1$ gives $m(x) = -x$ (tension bottom).<br>&bull; <strong>Column '
              '$AB$ ($0 \\le y \\le h = 6$ from $B$):</strong> $M_0(y) = \\frac{w L^2}{2} = \\frac{8(4)^2}{2} = 64\\text{ kN}\\cdot\\text{m}$ (constant, '
              'tension left); unit load gives $m(y) = -L = -4$ (constant, tension right).</li>\n'
              '  <li><strong>Displacement $\\Delta_{DL}$ and Flexibility $\\delta_{DD}$:</strong><br>$$\\Delta_{DL} = '
              '\\int_0^L \\frac{M_0 m}{EI}\\,dx + \\int_0^h \\frac{M_0 m}{EI}\\,dy = \\frac{1}{EI}\\int_0^4 '
              '(4x^2)(-x)\\,dx + \\frac{1}{EI}\\int_0^6 (64)(-4)\\,dy$$<br>$$\\Delta_{DL} = '
              '\\frac{1}{EI}\\left[-x^4\\right]_0^4 - \\frac{256(6)}{EI} = \\frac{-256 - 1536}{EI} = '
              '-\\frac{1792}{EI}$$<br>$$\\delta_{DD} = \\int_0^L \\frac{m^2}{EI}\\,dx + \\int_0^h \\frac{m^2}{EI}\\,dy = \\frac{1}{EI}\\int_0^4 (-x)^2\\,dx + \\frac{1}{EI}\\int_0^6 '
              '(-4)^2\\,dy = \\frac{1}{EI}\\left[\\frac{x^3}{3}\\right]_0^4 + \\frac{16(6)}{EI} = \\frac{21.333 + '
              '96}{EI} = \\frac{117.333}{EI}$$</li>\n'
              '</ul><div class="sol-heading">3. Reactions, SFD & BMD Values (Tension Side):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Compatibility Equation ($\\Delta_{DL} + V_D \\cdot \\delta_{DD} = 0$):</strong><br>$$V_D '
              '= -\\frac{\\Delta_{DL}}{\\delta_{DD}} = \\frac{1792}{117.3333} = \\frac{5376}{352} = 15.27\\text{ kN (upwards)}$$<br>&bull; $V_A = w L - V_D = 8(4) - '
              '15.27 = 32 - 15.27 = 16.73\\text{ kN}$ (upwards); $H_A = H_D = 0$.</li>\n'
              '  <li><strong>Shear Force (SFD) &amp; Bending Moment (BMD) Values:</strong><br>&bull; <strong>Column '
              '$CD$:</strong> $V = 0$, $M = 0$ throughout ($M_D = M_C = 0$).<br>&bull; <strong>Column $AB$:</strong> '
              '$V = 0$ (axial compression $= V_A = 16.73\\text{ kN}$), constant bending moment $M_A = M_B = \\frac{w L^2}{2} - V_D L = 64 - 4(15.273) = '
              '2.91\\text{ kN}\\cdot\\text{m}$ (tension on outer/left face of column $AB$ and top face at '
              '$B$).<br>&bull; <strong>Beam $BC$:</strong> $V_B = +V_A = +16.73\\text{ kN}$ decreasing linearly at $w = 8\\text{ '
              'kN/m}$ to $V_C = -V_D = -15.27\\text{ kN}$. Zero shear at $x_0 = \\frac{V_B}{w} = \\frac{16.727}{8} = 2.091\\text{ m}$ from '
              '$B$.<br>&bull; Max sagging BM in $BC$ (tension bottom): $M_{\\max} = M_B + V_B x_0 - \\frac{w x_0^2}{2} = -2.909 + 16.727(2.091) - '
              '4(2.091)^2 = +14.58\\text{ kN}\\cdot\\text{m}$.<br>&bull; Point of contraflexure in $BC$: $M(x) = M_B + V_B x - \\frac{w x^2}{2} = -2.909 + '
              '16.727 x - 4 x^2 = 0 \\implies x = 0.182\\text{ m}$ from $B$.</li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = 16.73\\text{ kN}, V_D = '
              '15.27\\text{ kN}, H_A = H_D = 0$; $M_A = M_B = -2.91\\text{ kN}\\cdot\\text{m}, M_C = 0$; Max $M_{BC} = '
              '+14.58\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. SFD &amp; Tension-Side BMD Critical Ordinates Summary:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Complete Frame Member Summary Table:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Member / Joint</th><th>Shear Force $V$ (kN)</th><th>Bending Moment $M$ '
              '($\\text{kN}\\cdot\\text{m}$)</th><th>Tension-Side Plotting Face</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Column $AB$ ($A \\to B$)</td><td>$0.00$</td><td>$2.91$ (Uniform '
              'hogging)</td><td>Outside (left) face of $AB$</td></tr>\n'
              '        <tr><td>Beam $BC$ at Corner $B$</td><td>$+16.73$</td><td>$-2.91$ (Hogging)</td><td>Top '
              '(outside) face of $BC$</td></tr>\n'
              '        <tr><td>Contraflexure on $BC$</td><td>$+15.27$</td><td>$0.00$</td><td>$0.18\\text{ m}$ right of '
              '$B$ ($3.82\\text{ m}$ left of $C$)</td></tr>\n'
              '        <tr><td>Peak Sagging in $BC$</td><td>$0.00$ ($2.09\\text{ m}$ right of $B$)</td><td>$+14.58$ '
              '(Peak sagging)</td><td>Bottom (inside) face of $BC$</td></tr>\n'
              '        <tr><td>Corner $C$ &amp; Column $CD$</td><td>$-15.27$ ($BC$) / $0$ '
              '($CD$)</td><td>$0.00$</td><td>Zero moment throughout $CD$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2026 Q.2 (a))',
  'figure_image': '/images/sa-1/snippets/2026-Q2a.png',
  'id': '2026-Q2a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.2 (a)',
  'question': 'A beam AB of 4m long is fixed at A and simply supported at B as shown in Figure 4. it carries a point '
              'load of 16 kN at a distance of 1 m from B. Determine the reactions at the support and draw bending '
              'moment and shear force diagram.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_propped_decomp.png" alt="Consistent '
              'Deformation / Propped Cantilever Decomposition ($D_s = 1$)" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Consistent Deformation / Propped Cantilever Decomposition ($D_s = '
              '1$)</span></div>\n'
              '<div class="sol-heading">1. Propped Cantilever Model & Strain Energy Setup (Figure 4):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Data (Figure 4):</strong> Beam $AB$ of span $L = 4\\text{ m}$, fixed at $A$ and '
              'simply supported (propped) at $B$. Point load $W = 16\\text{ kN}$ acts at $b = 1\\text{ m}$ from $B$ '
              '($a = 3\\text{ m}$ from $A$). $EI = \\text{Constant}$.</li>\n'
              '  <li><strong>Redundant Selection:</strong> Static indeterminacy $D_s = 1$. Choose upward prop reaction '
              '$R_B$ at $B$ as redundant.</li>\n'
              '  <li><strong>Bending Moment Equations (measuring $x$ from prop $B$ towards $A$):</strong><br>&bull; '
              'Segment $CB$ ($0 \\le x \\le b = 1\\text{ m}$, right of load): $M_1(x) = R_B x \\implies \\frac{\\partial '
              'M_1}{\\partial R_B} = x$.<br>&bull; Segment $AC$ ($b \\le x \\le L = 4\\text{ m}$, left of load): $M_2(x) = '
              'R_B x - W(x - b) = R_B x - 16(x - 1) \\implies \\frac{\\partial M_2}{\\partial R_B} = x$.</li>\n'
              '</ul><div class="sol-heading">2. Principle of Least Work ($\\frac{\\partial U}{\\partial R_B} = 0$) & '
              'Support Reactions:</div>\n'
              '<ul class="sol-list">\n'
              "  <li><strong>Castigliano's / Least Work Integral:</strong> Using $\\frac{\\partial U}{\\partial R_B} = \\int_0^L \\frac{M}{EI}\\frac{\\partial M}{\\partial R_B}\\,dx = 0$:<br>$$\\frac{\\partial U}{\\partial R_B} = "
              '\\frac{1}{EI}\\int_0^1 (R_B x)(x)\\,dx + \\frac{1}{EI}\\int_1^4 [R_B x - 16(x - 1)] x\\,dx = '
              '0$$<br>$$\\int_0^4 R_B x^2\\,dx - \\int_1^4 (16x^2 - 16x)\\,dx = 0$$<br>$$R_B '
              '\\left[\\frac{x^3}{3}\\right]_0^4 = \\left[\\frac{16x^3}{3} - 8x^2\\right]_1^4$$<br>$$\\frac{64}{3} R_B '
              '= \\left(\\frac{1024}{3} - 128\\right) - \\left(\\frac{16}{3} - 8\\right) = \\frac{640}{3} - '
              '\\left(-\\frac{8}{3}\\right) = \\frac{648}{3} = 216$$<br>$$R_B = \\frac{216 \\times 3}{64} = '
              '10.125\\text{ kN (upwards)}$$</li>\n'
              '  <li><strong>Equilibrium at Fixed End $A$:</strong><br>&bull; Vertical reaction: $R_A = W - R_B = 16 - 10.125 = '
              '5.875\\text{ kN}$ (upwards).<br>&bull; Fixed-end moment: $M_A = R_B L - W a = 10.125(4) - 16(3) = 40.5 - 48.0 = '
              '-7.50\\text{ kN}\\cdot\\text{m}$ (hogging).</li>\n'
              '  <li class="sol-item-final"><strong>SFD &amp; BMD Salient Ordinates:</strong><br>&bull; '
              '<strong>SFD:</strong> $+R_A = +5.875\\text{ kN}$ from $A$ to $C$ ($x=0$ to $3\\text{ m}$); drops to $R_A - W = 5.875 - '
              '16 = -10.125\\text{ kN}$ from $C$ to $B$ ($x=3$ to $4\\text{ m}$).<br>&bull; <strong>BMD:</strong> $M_A '
              '= -7.50\\text{ kN}\\cdot\\text{m}$ (hogging); under $16\\text{ kN}$ load at $C$: $M_C = R_B b = 10.125(1) = '
              '+10.125\\text{ kN}\\cdot\\text{m}$ (sagging); $M_B = 0$.<br>&bull; Point of Contraflexure ($M(x) = M_A + R_A x = 0$): $-7.50 + '
              '5.875 x = 0 \\implies x = \\frac{7.50}{5.875} = 1.277\\text{ m}$ from fixed end $A$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = 5.875\\text{ kN}, R_B = '
              '10.125\\text{ kN}, M_A = -7.50\\text{ kN}\\cdot\\text{m}$; Max Sagging $M_C = +10.125\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. SFD &amp; BMD Critical Ordinates Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Complete Section Summary (Measuring $x$ from Fixed Support $A$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Location</th><th>Distance from $A$</th><th>Shear Force $V$ (kN)</th><th>Bending '
              'Moment $M$ ($\\text{kN}\\cdot\\text{m}$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Fixed Support $A$</td><td>$0.000\\text{ m}$</td><td>$+5.875$</td><td>$-7.500$ '
              '(Hogging)</td></tr>\n'
              '        <tr><td>Point of Contraflexure</td><td>$1.277\\text{ m}$</td><td>$+5.875$</td><td>$0.000$ '
              '($5.875x - 7.50 = 0$)</td></tr>\n'
              '        <tr><td>Load Point $C$ ($16\\text{ kN}$)</td><td>$3.000\\text{ m}$</td><td>$+5.875 \\to '
              '-10.125$</td><td>$+10.125$ (Peak sagging)</td></tr>\n'
              '        <tr><td>Simple Support $B$</td><td>$4.000\\text{ '
              'm}$</td><td>$-10.125$</td><td>$0.000$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2026 Q.2 (b))',
  'figure_image': '/images/sa-1/snippets/2026-Q2b.png',
  'id': '2026-Q2b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.2 (b)',
  'question': 'Analyze the frame using Least Work Method shown in Figure 5. Draw the B.M. diagram for the frame.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q2b_frame_least_work.png" '
              'alt="Two-Hinged Portal Frame ABCD — Elevation, SFD &amp; Tension-Side BMD — April 2026 Q.2(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Two-Hinged Portal Frame ABCD '
              '— Elevation, SFD &amp; Tension-Side BMD — April 2026 Q.2(b)</span></div>\n'
              '<div class="sol-heading">1. Two-Hinged Portal Frame Parameters (Figure 5):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Structure (Figure 5):</strong> Symmetrical two-hinged portal frame $ABCD$ with '
              'hinged bases at $A$ and $D$. Column heights $AB = CD = h = 5\\text{ m}$ (moment of inertia $I$); beam '
              'span $BC = L = 4\\text{ m}$ (moment of inertia $2I$). Full UDL $w = 60\\text{ kN/m}$ on beam '
              '$BC$.</li>\n'
              '  <li><strong>Static Indeterminacy & Redundant:</strong> Two hinges give $r = 2 + 2 = 4 \\implies D_s = '
              '4 - 3 = 1$. By vertical symmetry, $V_A = V_D = \\frac{60 \\times 4}{2} = 120\\text{ kN}$. Choose inward '
              'horizontal thrust $H_A = H_D = H$ as the single redundant.</li>\n'
              '</ul><div class="sol-heading">2. Bending Moment Equations & Principle of Least Work ($\\frac{\\partial '
              'U}{\\partial H} = 0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Member Moment Equations (sagging / inside-tension positive):</strong><br>&bull; '
              '<strong>Column $AB$ ($0 \\le y \\le 5$, $y$ from $A$):</strong> $M_{AB}(y) = -H y \\implies '
              '\\frac{\\partial M}{\\partial H} = -y$ ($I$).<br>&bull; <strong>Column $CD$ ($0 \\le y \\le 5$, $y$ '
              'from $D$):</strong> $M_{CD}(y) = -H y \\implies \\frac{\\partial M}{\\partial H} = -y$ ($I$).<br>&bull; '
              '<strong>Beam $BC$ ($0 \\le x \\le L = 4$, $x$ from $B$):</strong> $M_{BC}(x) = V_B x - \\frac{w x^2}{2} - H h = 120x - 30x^2 - 5H \\implies '
              '\\frac{\\partial M}{\\partial H} = -h = -5$ ($2I$).</li>\n'
              '  <li><strong>Applying Least Work Theorem ($\\frac{\\partial U}{\\partial H} = 2\\int_0^h \\frac{M_{AB}}{EI}\\frac{\\partial M_{AB}}{\\partial H}\\,dy + \\int_0^L \\frac{M_{BC}}{E(2I)}\\frac{\\partial M_{BC}}{\\partial H}\\,dx = 0$):</strong><br>$$\\frac{\\partial U}{\\partial H} = 2\\int_0^5 '
              '\\frac{(-H y)(-y)}{EI}\\,dy + \\int_0^4 \\frac{(120x - 30x^2 - 5H)(-5)}{E(2I)}\\,dx = 0$$<br>&bull; '
              'Column term: $2 H \\left[\\frac{y^3}{3}\\right]_0^5 = \\frac{250}{3} H$.<br>&bull; Beam term: '
              '$-\\frac{5}{2}\\left[60 x^2 - 10 x^3 - 5 H x\\right]_0^4 = -\\frac{5}{2}(960 - 640 - 20 H) = -800 + 50 '
              'H$.<br>$$\\left(\\frac{250}{3} + 50\\right) H = 800 \\implies \\frac{400}{3} H = 800 \\implies H = '
              '6.0\\text{ kN (inwards)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Bending Moment Diagram (BMD) Salient Values:</strong><br>&bull; At '
              'hinged bases: $M_A = M_D = 0$.<br>&bull; At rigid corners $B$ and $C$: $M_B = M_C = -H h = -6.0(5) = '
              '-30.0\\text{ kN}\\cdot\\text{m}$ (tension outside/top).<br>&bull; At midspan of beam $BC$ ($x = '
              '2\\text{ m}$): $M_{\\text{mid}} = \\frac{w L^2}{8} - 30.0 = \\frac{60(4)^2}{8} - 30.0 = 120.0 - 30.0 = '
              '+90.0\\text{ kN}\\cdot\\text{m}$ (sagging, tension bottom).<br>&bull; Points of contraflexure in $BC$: '
              '$120x - 30x^2 - 30 = 0 \\implies x^2 - 4x + 1 = 0 \\implies x = 0.268\\text{ m}$ and $x = 3.732\\text{ '
              'm}$ from $B$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$V_A = V_D = 120\\text{ kN}, H = 6.0\\text{ kN}$; $M_B = M_C = -30.0\\text{ '
              'kN}\\cdot\\text{m}$; Midspan $M = +90.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Points of Contraflexure &amp; Frame Verification Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Points of Contraflexure on Beam $BC$ ($M(x) = 120x - 30x^2 - 30 = 0$):</strong><br>&bull; '
              'Dividing by $30$: $x^2 - 4x + 1 = 0 \\implies x = 2 \\pm \\sqrt{3} = 0.268\\text{ m}$ and $3.732\\text{ '
              'm}$ from corner $B$.<br>&bull; <em>Closed-Form Verification (S. Ramamrutham):</em> $H = '
              '\\frac{wL^3}{4h(2hk + 3L)}$ with $k = \\frac{I_b}{I_c} = 2 \\implies H = \\frac{60(64)}{4(5)(20 + 12)} '
              '= \\frac{3840}{640} = 6.0\\text{ kN}$ (Verified).</li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2026 Q.2 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2026-Q2c_OR.png',
  'id': '2026-Q2c_OR',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.2 (c) OR',
  'question': 'A beam of span l is fixed at one end and simply supported at the other end. It carries the uniformly '
              'distributed load of w per unit run over the whole span. Find the reaction at the simply supported end '
              'by the principle of least work.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q2c_or_propped_udl.png" '
              'alt="Propped Cantilever AB with Full UDL w — Loading, SFD &amp; Tension-Side BMD — April 2026 Q.2(c) '
              'OR" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Propped Cantilever AB '
              'with Full UDL w — Loading, SFD &amp; Tension-Side BMD — April 2026 Q.2(c) OR</span></div>\n'
              '<div class="sol-heading">1. Propped Cantilever Setup & Bending Moment Expression:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Problem Model:</strong> Beam $AB$ of span $l$, fixed at $A$ ($x = l$) and simply '
              'supported at $B$ ($x = 0$), carrying uniform load $w$ per unit run over the entire span ($EI = '
              '\\text{Constant}$).</li>\n'
              '  <li><strong>Selection of Redundant:</strong> Choose vertical reaction $R_B$ at the simply supported '
              'end $B$ as the single redundant ($D_s = 1$).</li>\n'
              '  <li><strong>Bending Moment at Distance $x$ from Simple Support $B$ ($0 \\le x \\le '
              'l$):</strong><br>$$M_x = R_B x - \\frac{w x^2}{2} \\implies \\frac{\\partial M_x}{\\partial R_B} = '
              'x$$</li>\n'
              '</ul><div class="sol-heading">2. Application of Principle of Least Work:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Total Strain Energy:</strong> $U = \\int_0^l \\frac{M_x^2}{2EI}\\,dx$. Since support $B$ '
              "is rigid and unyielding ($\\Delta_B = 0$), Castigliano's Second Theorem (Principle of Least Work) "
              'gives:<br>$$\\frac{\\partial U}{\\partial R_B} = \\int_0^l \\frac{M_x}{EI}\\left(\\frac{\\partial '
              'M_x}{\\partial R_B}\\right)dx = 0$$</li>\n'
              '  <li><strong>Evaluation of Integral:</strong><br>$$\\frac{1}{EI}\\int_0^l \\left(R_B x - \\frac{w '
              'x^2}{2}\\right)x\\,dx = 0 \\implies \\int_0^l \\left(R_B x^2 - \\frac{w x^3}{2}\\right)dx = '
              '0$$<br>$$\\left[R_B \\frac{x^3}{3} - \\frac{w x^4}{8}\\right]_0^l = 0 \\implies R_B \\frac{l^3}{3} = '
              '\\frac{w l^4}{8} \\implies R_B = \\frac{3}{8} w l$$</li>\n'
              '  <li class="sol-item-final"><strong>Additional Check Values:</strong><br>&bull; Reaction at fixed end '
              '$A$: $R_A = w l - \\frac{3}{8}w l = \\frac{5}{8} w l$.<br>&bull; Fixed-end moment at $A$: $M_A = R_B l '
              '- \\frac{w l^2}{2} = \\frac{3}{8}w l^2 - \\frac{4}{8}w l^2 = -\\frac{w l^2}{8}$ (hogging).<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">Reaction at simply supported end $R_B = \\frac{3}{8} w l$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. SFD, BMD Summary Table &amp; Minimum Strain Energy Proof:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Proof of Minimum Strain Energy ($\\frac{\\partial^2 W_i}{\\partial R^2} &gt; '
              '0$):</strong> Since $M = R x - \\frac{w x^2}{2}$ is linear in $R$, $\\frac{\\partial^2 M}{\\partial '
              'R^2} = 0$, so $\\frac{\\partial^2 W_i}{\\partial R^2} = \\int_0^l \\frac{x^2}{EI}\\,dx = '
              '\\frac{l^3}{3EI} &gt; 0$.</li>\n'
              '  <li><strong>Complete Critical Ordinate Table (Measuring from Fixed End $A$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Section Location</th><th>Distance from $A$</th><th>Shear Force $V$</th><th>Bending '
              'Moment $M$</th><th>Tension Fibre &amp; Feature</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Fixed Support '
              '$A$</td><td>$0$</td><td>$+\\frac{5wl}{8}$</td><td>$-\\frac{wl^2}{8}$</td><td>Top fibre (hogging '
              'couple)</td></tr>\n'
              '        <tr><td>Contraflexure '
              'Point</td><td>$\\frac{l}{4}$</td><td>$+\\frac{3wl}{8}$</td><td>$0$</td><td>Parabolic transition across '
              'axis</td></tr>\n'
              '        <tr><td>Zero-Shear '
              'Section</td><td>$\\frac{5l}{8}$</td><td>$0$</td><td>$+\\frac{9wl^2}{128}$</td><td>Bottom fibre (peak '
              'sagging)</td></tr>\n'
              '        <tr><td>Roller Prop $B$</td><td>$l$</td><td>$-\\frac{3wl}{8}$</td><td>$0$</td><td>Linear SFD, '
              'parabolic BMD</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Derivation',
  'unit': 2,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_moment_area_method',
  'co': 'CO3',
  'figure_caption': 'Original Question Paper (2026 Q.3 (a))',
  'figure_image': '/images/sa-1/snippets/2026-Q3a.png',
  'id': '2026-Q3a',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.3 (a)',
  'question': 'Analyze the beam shown in Figure 6 using Moment Area Method and draw the Shear Force and Bending Moment '
              'Diagram.',
  'rep_frequency': 'Core Method',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-heading">1. Fixed Beam Configuration & Moment Area Theorems (Figure 6):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Fixed Beam (Figure 6):</strong> Span $L = 8\\text{ m}$ fixed at both ends $A$ and '
              '$B$.<br>&bull; Point load $20\\text{ kN}$ at $2\\text{ m}$ from $A$; point load $16\\text{ kN}$ at '
              '$5\\text{ m}$ from $A$; UDL $5\\text{ kN/m}$ over right $3\\text{ m}$ ($x = 5\\text{ m}$ to $8\\text{ '
              'm}$). Total load $= 20 + 16 + 5(3) = 51\\text{ kN}$.</li>\n'
              "  <li><strong>Mohr's Moment Area Equations for Fixed Beam ($\\theta_A = \\theta_B = 0$, $t_{B/A} = "
              '0$):</strong><br>&bull; Theorem 1: Total net $M$-diagram area $= 0 \\implies A_0 + A_{\\text{fix}} = '
              '0$, where $A_{\\text{fix}} = \\frac{M_A + M_B}{2} L = 4(M_A + M_B)$.<br>&bull; Theorem 2: Moment of net '
              '$M$-area about $A$ and $B$ equals zero:<br>$$\\bar{x}_A A_0 + \\frac{L^2}{6}(M_A + 2M_B) = 0, \\qquad '
              '\\bar{x}_B A_0 + \\frac{L^2}{6}(2M_A + M_B) = 0$$</li>\n'
              '</ul><div class="sol-heading">2. Free Bending Moment ($M_0$) Area & Moments of Area:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Simply Supported End Reactions:</strong> Using $R_{B0} = \\frac{\\sum W_i x_i + (w L_3) \\bar{x}_3}{L}$ and $R_{A0} = \\sum W - R_{B0}$:<br>$$R_{B0} = \\frac{20(2) + 16(5) + (5 \\times 3)(6.5)}{8} '
              '= \\frac{40 + 80 + 97.5}{8} = \\frac{217.5}{8} = 27.1875\\text{ kN}$$<br>$$R_{A0} = 51 - 27.1875 = '
              '23.8125\\text{ kN}$$</li>\n'
              '  <li><strong>$M_0$ Ordinates &amp; Superposition Area Decomposition:</strong> Using $M_{0,i} = \\frac{W_i a_i b_i}{L}$, $A_i = \\frac{1}{2} L M_{0,i}$, $\\bar{x}_{Ai} = \\frac{L + a_i}{3}$, and $\\bar{x}_{Bi} = \\frac{L + b_i}{3}$:<br>&bull; <strong>Load 1 ($W_1 = 20\\text{ kN}$ at $a=2, b=6$):</strong> Peak '
              '$M_{0,1} = \\frac{20(2)(6)}{8} = 30\\text{ kN}\\cdot\\text{m}$.<br>Area $A_1 = \\frac{1}{2}(8)(30) = '
              '120$. Centroids: $\\bar{x}_{A1} = \\frac{8+2}{3} = \\frac{10}{3}$, $\\bar{x}_{B1} = \\frac{8+6}{3} = '
              '\\frac{14}{3}$.<br>$A_1\\bar{x}_{A1} = 400.0$, $A_1\\bar{x}_{B1} = 560.0$.<br>&bull; <strong>Load 2 '
              '($W_2 = 16\\text{ kN}$ at $a=5, b=3$):</strong> Peak $M_{0,2} = \\frac{16(5)(3)}{8} = 30\\text{ '
              'kN}\\cdot\\text{m}$.<br>Area $A_2 = \\frac{1}{2}(8)(30) = 120$. Centroids: $\\bar{x}_{A2} = '
              '\\frac{8+5}{3} = \\frac{13}{3}$, $\\bar{x}_{B2} = \\frac{8+3}{3} = \\frac{11}{3}$.<br>$A_2\\bar{x}_{A2} '
              '= 520.0$, $A_2\\bar{x}_{B2} = 440.0$.<br>&bull; <strong>Load 3 (UDL $w = 5\\text{ kN/m}$ on $5 \\le x \\le '
              '8$, length $c = 3\\text{ m}$):</strong> With $R_{A0,3} = \\frac{(w c)(L - 6.5)}{L} = \\frac{15(1.5)}{8} = '
              '2.8125\\text{ kN}$, integrating $A_3 = \\int_0^8 M_{0,3}(x)\\,dx$ and $A_3\\bar{x}_{A3} = \\int_0^8 x M_{0,3}(x)\\,dx$:<br>$A_3 = 67.50$, $A_3\\bar{x}_{A3} = 316.875$, $A_3\\bar{x}_{B3} = A_3 L - A_3\\bar{x}_{A3} = 223.125$.<br>&bull; '
              '<strong>Totals:</strong> $A_0 = A_1 + A_2 + A_3 = 307.50\\text{ kN}\\cdot\\text{m}^2$; $\\sum A_0\\bar{x}_A = '
              '1236.875\\text{ kN}\\cdot\\text{m}^3$; $\\sum A_0\\bar{x}_B = 1223.125\\text{ '
              'kN}\\cdot\\text{m}^3$.</li>\n'
              '</ul><div class="sol-heading">3. Fixed-End Moments, Reactions, SFD & BMD Values:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Solving Moment Area Equations ($\\frac{L^2}{6} = \\frac{8^2}{6} = \\frac{64}{6} = '
              '\\frac{32}{3}$):</strong><br>$$\\frac{32}{3}(2M_A + M_B) = -1223.125 \\implies 2M_A + M_B = -114.668 '
              '\\quad \\text{--- (i)}$$<br>$$\\frac{32}{3}(M_A + 2M_B) = -1236.875 \\implies M_A + 2M_B = -115.957 '
              '\\quad \\text{--- (ii)}$$<br>Solving (i) &amp; (ii): $M_A = -37.79\\text{ kN}\\cdot\\text{m}$, $M_B = '
              '-39.08\\text{ kN}\\cdot\\text{m}$ (both hogging).</li>\n'
              '  <li><strong>Support Reactions:</strong><br>&bull; $R_A = R_{A0} + \\frac{M_B - M_A}{L} = 23.8125 + \\frac{-39.082 - (-37.793)}{8} = '
              '23.65\\text{ kN}$; $R_B = \\sum W - R_A = 51 - 23.651 = 27.35\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>SFD &amp; BMD Salient Ordinates:</strong><br>&bull; '
              '<strong>SFD:</strong> $+R_A = +23.65\\text{ kN}$ ($0 \\le x < 2$); $23.65 - 20 = +3.65\\text{ kN}$ ($2 < x < 5$); drops by '
              '$16\\text{ kN}$ to $3.65 - 16 = -12.35\\text{ kN}$ at $x=5^+$, decreasing linearly at $w = 5\\text{ kN/m}$ to '
              '$-12.35 - 5(3) = -27.35\\text{ kN}$ at $B$.<br>&bull; <strong>BMD:</strong> $M_A = -37.79\\text{ kN}\\cdot\\text{m}$; '
              'at $x = 2\\text{ m}$: $M_2 = M_A + R_A(2) = -37.79 + 23.65(2) = +9.51\\text{ kN}\\cdot\\text{m}$; at $x = 5\\text{ '
              'm}$: $M_5 = M_2 + V_{2^+}(3) = 9.51 + 3.65(3) = +20.46\\text{ kN}\\cdot\\text{m}$ (max sagging); $M_B = -39.08\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; Points of Contraflexure ($M(x) = 0$): $x = 1.60\\text{ m}$ and $x = 6.22\\text{ m}$ '
              'from $A$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$M_A = -37.79, M_B = -39.08\\text{ kN}\\cdot\\text{m}$; $R_A = 23.65, R_B = '
              '27.35\\text{ kN}$; Max Sagging $+20.46\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': "Moment Area Method (Mohr's Theorems) for Indeterminate Beams",
  'type': 'Numerical',
  'unit': 3,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_moment_equation',
  'co': 'CO3',
  'figure_caption': 'Original Question Paper (2026 Q.3 (b) OR)',
  'figure_image': '/images/sa-1/snippets/2026-Q3b_OR.png',
  'id': '2026-Q3b_OR',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.3 (b) OR',
  'question': 'Analyze the simply supported continuous beam shown in Figure 7 using Three Moment Equation Method. Draw '
              'the Shear Force and Bending Moment Diagram. (EI = Constant)',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q3b_or_beam_sfd_bmd.png" '
              'alt="Continuous Beam ABCD — Loading, SFD &amp; Tension-Side BMD — April 2026 Q.3(b) OR" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Continuous Beam ABCD — '
              'Loading, SFD &amp; Tension-Side BMD — April 2026 Q.3(b) OR</span></div>\n'
              '<div class="sol-heading">1. Continuous Beam Spans & Loading Terms (Figure 7):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Beam (Figure 7):</strong> Three-span simply supported continuous beam $ABCD$ ($EI = '
              '\\text{Constant}$, so $M_A = 0, M_D = 0$).<br>&bull; Span $AB$: $L_1 = 6\\text{ m}$, point load $W = '
              '20\\text{ kN}$ at $a = 4\\text{ m}$ from $A$ ($b = 2\\text{ m}$ from $B$).<br>&bull; Span $BC$: $L_2 = '
              '4\\text{ m}$, full UDL $w_2 = 5\\text{ kN/m}$.<br>&bull; Span $CD$: $L_3 = 4\\text{ m}$, full UDL $w_3 '
              '= 3\\text{ kN/m}$.</li>\n'
              '  <li><strong>$6a\\bar{x}/L$ Loading Terms:</strong><br>&bull; Span $AB$ (about $A$): '
              '$\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{W a b (L_1 + a)}{L_1} = \\frac{20(4)(2)(6 + 4)}{6} = '
              '\\frac{1600}{6} = 266.67\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $BC$: '
              '$\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = \\frac{5(4)^3}{4} = 80.0\\text{ '
              'kN}\\cdot\\text{m}^2$.<br>&bull; Span $CD$: $\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{w_3 L_3^3}{4} = '
              '\\frac{3(4)^3}{4} = 48.0\\text{ kN}\\cdot\\text{m}^2$.</li>\n'
              '</ul><div class="sol-heading">2. Clapeyron\'s Three Moment Equations & Support Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>General Three-Moment Equation ($EI = \\text{Const.}$):</strong> $M_L L_i + 2M_C(L_i + L_{i+1}) + M_R L_{i+1} = -\\left(\\frac{6a_i\\bar{x}_i}{L_i} + \\frac{6a_{i+1}\\bar{x}_{i+1}}{L_{i+1}}\\right)$.</li>\n'
              '  <li><strong>Spans $AB$ &amp; $BC$ ($M_A = 0$):</strong><br>$$M_A L_1 + 2M_B(L_1 + L_2) + M_C L_2 = -\\left(\\frac{6a_1\\bar{x}_1}{L_1} + \\frac{6a_2\\bar{x}_2}{L_2}\\right)$$<br>$$M_A(6) + 2M_B(6 + 4) + M_C(4) = -(266.67 '
              '+ 80.0) \\implies 20 M_B + 4 M_C = -346.67 \\implies 5 M_B + M_C = -86.67 \\quad \\text{--- '
              '(i)}$$</li>\n'
              '  <li><strong>Spans $BC$ &amp; $CD$ ($M_D = 0$):</strong><br>$$M_B L_2 + 2M_C(L_2 + L_3) + M_D L_3 = -\\left(\\frac{6a_2\\bar{x}_2}{L_2} + \\frac{6a_3\\bar{x}_3}{L_3}\\right)$$<br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) = -(80.0 + '
              '48.0) \\implies 4 M_B + 16 M_C = -128.0 \\implies M_B + 4 M_C = -32.0 \\quad \\text{--- (ii)}$$</li>\n'
              '  <li><strong>Simultaneous Solution:</strong> From (ii), $M_B = -32 - 4 M_C$. Substituting in '
              '(i):<br>$$5(-32 - 4 M_C) + M_C = -86.667 \\implies -19 M_C = 73.333 \\implies M_C = -3.86\\text{ '
              'kN}\\cdot\\text{m}$$<br>$$M_B = -32 - 4(-3.860) = -16.56\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '</ul><div class="sol-heading">3. Support Reactions, SFD & BMD Salient Ordinates:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Span-by-Span Reactions (Using $V_{\\text{left}} = V_{\\text{left},0} + \\frac{M_R - M_L}{L}$):</strong><br>&bull; Span $AB$: $R_A = \\frac{W b}{L_1} + \\frac{M_B - M_A}{L_1} = \\frac{20(2)}{6} + '
              '\\frac{-16.56 - 0}{6} = 6.67 - 2.76 = 3.91\\text{ kN}$; $V_{BL} = W - R_A = 20 - 3.91 = 16.09\\text{ kN}$.<br>&bull; '
              'Span $BC$: $V_{BR} = \\frac{w_2 L_2}{2} + \\frac{M_C - M_B}{L_2} = \\frac{5(4)}{2} + \\frac{-3.86 - (-16.56)}{4} = 10 + 3.18 = 13.18\\text{ kN} \\implies R_B = V_{BL} + V_{BR} = 16.09 + 13.18 '
              '= 29.27\\text{ kN}$; $V_{CL} = w_2 L_2 - V_{BR} = 20 - 13.18 = 6.82\\text{ kN}$.<br>&bull; Span $CD$: $V_{CR} = \\frac{w_3 L_3}{2} + \\frac{M_D - M_C}{L_3} = \\frac{3(4)}{2} + '
              '\\frac{0 - (-3.86)}{4} = 6 + 0.96 = 6.96\\text{ kN} \\implies R_C = V_{CL} + V_{CR} = 6.82 + 6.96 = 13.79\\text{ kN}$; $R_D = w_3 L_3 - V_{CR} = 12 - 6.96 = '
              '5.04\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>Prominent Bending Moments:</strong><br>&bull; Under $20\\text{ '
              'kN}$ load in $AB$ ($x=a=4\\text{ m}$): $M = R_A a = 3.906(4) = +15.63\\text{ kN}\\cdot\\text{m}$ '
              '(sagging).<br>&bull; In $BC$: max moment occurs at zero shear ($x_0 = \\frac{V_{BR}}{w_2} = \\frac{13.175}{5} = 2.635\\text{ '
              'm}$ from $B$): $M_{\\max,BC} = M_B + V_{BR} x_0 - \\frac{w_2 x_0^2}{2} = -16.561 + 13.175(2.635) - \\frac{5}{2}(2.635)^2 = +0.80\\text{ kN}\\cdot\\text{m}$ (nearly '
              'flat sagging, midpoint $-0.21\\text{ kN}\\cdot\\text{m}$).<br>&bull; In $CD$: max sagging at $x_0 = \\frac{V_{CR}}{w_3} = '
              '\\frac{6.965}{3} = 2.322\\text{ m}$ from $C$: $M_{\\max,CD} = M_C + V_{CR} x_0 - \\frac{w_3 x_0^2}{2} = -3.860 + 6.965(2.322) - \\frac{3}{2}(2.322)^2 = +4.23\\text{ '
              'kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$M_B = -16.56, M_C = -3.86\\text{ kN}\\cdot\\text{m}$; $R_A = 3.91, R_B = 29.27, '
              'R_C = 13.79, R_D = 5.04\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
  'type': 'Numerical',
  'unit': 3,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2026 Q.4 (a))',
  'figure_image': '/images/sa-1/snippets/2026-Q4a.png',
  'id': '2026-Q4a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (a)',
  'question': 'A suspension bridge has a span 50m with a 15m wide runway. It is subjected to a load of 30 kN/m '
              'including self-weight.the bridge is supported by a pair of cables having a central dip of 4m. Find the '
              'cross sectional area of the cable necessary if the maximum permissible stress is not to exceed 600 MPa.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q4a_cable.png" alt="Flexible '
              'Parabolic Cable, General Cable Theorem &amp; Area Calculation — April 2026 Q.4(a)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Flexible Parabolic Cable, '
              'General Cable Theorem &amp; Area Calculation — April 2026 Q.4(a)</span></div>\n'
              '<div class="sol-heading">1. Suspension Bridge Cable Load Distribution:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Design Data:</strong> Bridge span $L = 50\\text{ m}$, runway width $= 15\\text{ '
              'm}$, total uniformly distributed load $w = 30\\text{ kN/m}$ (inclusive of self-weight), supported by a '
              'pair of main cables ($n = 2$), central dip $h = 4\\text{ m}$, permissible tensile stress '
              '$\\sigma_{\\text{perm}} = 600\\text{ MPa} = 600\\text{ N/mm}^2$.</li>\n'
              '  <li><strong>Load Carried by Each Cable:</strong><br>$$w_c = \\frac{w}{2} = \\frac{30}{2} = '
              '15.0\\text{ kN/m}$$</li>\n'
              '</ul><div class="sol-heading">2. Cable Tensions & Required Cross-Sectional Area:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Horizontal Component of Cable Tension ($H$):</strong><br>$$H = \\frac{w_c L^2}{8h} = '
              '\\frac{15 \\times (50)^2}{8 \\times 4} = \\frac{37500}{32} = 1171.88\\text{ kN}$$</li>\n'
              '  <li><strong>Vertical Support Reaction per Cable ($V$):</strong><br>$$V = \\frac{w_c L}{2} = \\frac{15 '
              '\\times 50}{2} = 375.0\\text{ kN}$$</li>\n'
              '  <li><strong>Maximum Axial Tension at Supports ($T_{\\max}$):</strong><br>$$T_{\\max} = \\sqrt{H^2 + '
              'V^2} = \\sqrt{(1171.875)^2 + (375.0)^2} = \\sqrt{1373291.02 + 140625.0} = \\sqrt{1513916.02} = '
              '1230.41\\text{ kN}$$</li>\n'
              '  <li class="sol-item-final"><strong>Required Cross-Sectional Area ($A$):</strong><br>$$A = '
              '\\frac{T_{\\max}}{\\sigma_{\\text{perm}}} = \\frac{1230.41 \\times 10^3\\text{ N}}{600\\text{ N/mm}^2} '
              '= 2050.69\\text{ mm}^2 = 20.51\\text{ cm}^2$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Cross-sectional area per cable '
              '$A = 2050.7\\text{ mm}^2$ ($20.51\\text{ cm}^2$)</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_rolling_point_loads_wheel_trains',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2026 Q.4 (b))',
  'figure_image': '/images/sa-1/snippets/2026-Q4b.png',
  'id': '2026-Q4b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (b)',
  'question': 'The wheel loads shown in Figure 8, roll over along a beam of span 10 m. Find the maximum bending moment '
              'under wheel load of 80 kN.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q4b_wheel_train.png" '
              'alt="Critical Position of 4-Wheel Load Train on 10 m Span — April 2026 Q.4(b)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Critical Position of 4-Wheel Load Train on 10 m Span '
              '— April 2026 Q.4(b)</span></div>\n'
              '<div class="sol-heading">1. Resultant Force & Position Relative to $80\\text{ kN}$ Wheel (Figure '
              '8):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Wheel Train Data (Figure 8):</strong> Span $L = 10\\text{ m}$; loads from left to right: '
              '$W_1 = 100\\text{ kN}$ ($0$), $W_2 = 100\\text{ kN}$ ($0.8\\text{ m}$), $W_3 = 80\\text{ kN}$ '
              '($2.0\\text{ m}$), $W_4 = 120\\text{ kN}$ ($3.0\\text{ m}$).</li>\n'
              '  <li><strong>Total Resultant ($R$) &amp; C.G. Location ($\\bar{x}_R$ from $W_1$):</strong><br>$$R = \\sum W_i = '
              '100 + 100 + 80 + 120 = 400\\text{ kN}$$<br>$$R \\cdot \\bar{x}_R = \\sum W_i x_i \\implies 400 \\cdot \\bar{x}_R = 100(0) + 100(0.8) + 80(2.0) + '
              '120(3.0) = 0 + 80 + 160 + 360 = 600 \\implies \\bar{x}_R = \\frac{600}{400} = 1.50\\text{ m from } '
              'W_1$$</li>\n'
              '  <li><strong>Spacing Between $W_3$ ($80\\text{ kN}$) and $R$:</strong> $d = x_3 - \\bar{x}_R = 2.0 - 1.50 = 0.50\\text{ '
              'm}$ ($W_3$ lies $0.50\\text{ m}$ to the right of $R$).</li>\n'
              '</ul><div class="sol-heading">2. Critical Placement & Maximum Bending Moment Under $80\\text{ kN}$ '
              'Wheel:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>S. Ramamrutham Maximum BM Criterion:</strong> Maximum BM under wheel $W_3$ occurs when '
              'midspan $C$ ($\\frac{L}{2} = 5.0\\text{ m}$) bisects the distance $d = 0.50\\text{ m}$ between $W_3$ and '
              '$R$:<br>&bull; $R$ is placed at $x_R = \\frac{L}{2} - \\frac{d}{2} = 5.0 - \\frac{0.50}{2} = 4.75\\text{ m}$ from left support '
              '$A$.<br>&bull; $W_3$ ($80\\text{ kN}$) is placed at $x_3 = \\frac{L}{2} + \\frac{d}{2} = 5.0 + \\frac{0.50}{2} = 5.25\\text{ m}$ from '
              '$A$.<br>&bull; Check all wheels are on span: $W_1$ at $5.25 - 2.0 = 3.25\\text{ m}$, $W_2$ at '
              '$4.05\\text{ m}$, $W_4$ at $6.25\\text{ m}$ (all inside $[0, 10\\text{ m}]$).</li>\n'
              '  <li><strong>Left Support Reaction ($R_A$):</strong><br>$$R_A = \\frac{R(L - x_R)}{L} = \\frac{400(10 '
              '- 4.75)}{10} = \\frac{400(5.25)}{10} = 210.0\\text{ kN}$$</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Bending Moment Under $W_3$ ($80\\text{ '
              'kN}$):</strong><br>$$M_{W3} = R_A x_3 - W_1 d_{13} - W_2 d_{23} = 210(5.25) - 100(2.0) - '
              '100(1.2)$$<br>$$M_{W3} = 1102.5 - 200.0 - 120.0 = 782.50\\text{ kN}\\cdot\\text{m}$$<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Max '
              'Bending Moment under $80\\text{ kN}$ wheel $= 782.5\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_trusses',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2026 Q.4 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2026-Q4c_OR.png',
  'id': '2026-Q4c_OR',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (c) OR',
  'question': 'Draw influence line diagram for member AC and BC near central panel of N-type truss shown in Figure 9. '
              'The truss is simply supported. Also determine maximum tensile force, when a moving load of 4 kN/m '
              'intensity and 10 m long is moving on bottom chord of the truss.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2026_q4c_or_truss_ild.png" '
              'alt="Influence Line Diagrams &amp; Critical UDL Positions for Bottom Chord BC and Diagonal AC — April '
              '2026 Q.4(c) OR" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Influence '
              'Line Diagrams &amp; Critical UDL Positions for Bottom Chord BC and Diagonal AC — April 2026 Q.4(c) '
              'OR</span></div>\n'
              '<div class="sol-heading">1. Truss Geometry & Influence Lines for $BC$ and $AC$ (Figure 9):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Details (Figure 9):</strong> Simply supported N-type parallel chord truss, 4 panels '
              'of $3\\text{ m}$ each ($L = 12\\text{ m}$), height $h = 4\\text{ m}$, load moving on bottom '
              'chord.<br>&bull; From Figure 9: Joint $A$ is on top chord at $x = 3\\text{ m}$ ($U_1$); Joint $B$ is '
              'directly below on bottom chord at $x = 3\\text{ m}$ ($L_1$); Joint $C$ is on bottom chord at $x = '
              '6\\text{ m}$ ($L_2$).<br>&bull; Member $BC$ is the second-panel bottom chord ($x = 3\\text{ m}$ to '
              '$6\\text{ m}$); Member $AC$ is the diagonal slanting down-right from $A(3,4)$ to $C(6,0)$, with '
              '$\\cos\\theta_v = \\frac{h}{\\sqrt{p^2 + h^2}} = \\frac{4}{\\sqrt{3^2 + 4^2}} = 0.80$.</li>\n'
              '  <li><strong>ILD for Bottom Chord $BC$:</strong> Cut vertical section through panel $BC$ and take '
              'moments about opposite top joint $A$ ($x = 3\\text{ m}$): $F_{BC} \\cdot h = +M_A$.<br>&bull; Positive '
              'triangular ILD (tension everywhere) from $0$ at $L_0$ and $L_4$, peaking at $B$ ($x = 3\\text{ '
              'm}$):<br>$$y_{BC,\\max} = +\\frac{a b}{L h} = +\\frac{3 \\times 9}{12 \\times 4} = +\\frac{27}{48} = '
              '+0.5625\\text{ (Tension)}$$</li>\n'
              '  <li><strong>ILD for Diagonal $AC$:</strong> Resolve vertical equilibrium across panel $BC$ ($x = 3 '
              '\\to 6\\text{ m}$):<br>&bull; Load in $[0, 3\\text{ m}]$ (left of $B$): $F_{AC} = -\\frac{R_D}{\\cos\\theta_v} = -\\frac{x}{L\\cos\\theta_v} = '
              '-\\frac{x}{9.6}$, reaching $-\\frac{3}{9.6} = -0.3125$ (Comp.) at $B$.<br>&bull; Load in $[6, 12\\text{ '
              'm}]$ (right of $C$): $F_{AC} = +\\frac{R_A}{\\cos\\theta_v} = +\\frac{L - x}{L\\cos\\theta_v} = +\\frac{12 - x}{9.6}$, reaching $+\\frac{6}{9.6} = '
              '+0.625$ (Tens.) at $C$.<br>&bull; Linear across loaded panel $BC$, crossing zero at $x_{\\text{zero,panel}} = p \\cdot \\frac{|y_-|}{|y_-| + y_+} = 3 \\times '
              '\\frac{0.3125}{0.3125 + 0.625} = 1.0\\text{ m}$ right of $B$ ($x = 4.0\\text{ m}$).</li>\n'
              '</ul><div class="sol-heading">2. Maximum Tensile Forces Under $4\\text{ kN/m}$ UDL ($10\\text{ m}$ '
              'Long):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Maximum Tensile Force in $BC$:</strong> Load length $L_{\\text{load}} = 10\\text{ m} < L = 12\\text{ m}$ '
              'straddles apex at $x = a = 3\\text{ m}$ ($b = 9\\text{ m}$) with equal end ordinates ($\\frac{x_1}{a} = \\frac{L_{\\text{load}} - x_1}{b}$):<br>$$\\frac{x_1}{3} = \\frac{10 - x_1}{9} '
              '\\implies 9x_1 = 30 - 3x_1 \\implies x_1 = 2.5\\text{ m}\\text{ left of } B, \\quad x_2 = 7.5\\text{ '
              'm}\\text{ right of } B$$<br>&bull; End ordinate: $y_{\\text{edge}} = y_{BC,\\max} \\cdot \\frac{a - x_1}{a} = 0.5625 \\times \\frac{0.5}{3} = '
              '0.09375$.<br>&bull; Area under load: $A_{\\text{ILD}} = \\frac{1}{2}(y_{\\text{edge}} + y_{BC,\\max}) L_{\\text{load}} = \\frac{1}{2}(0.09375 + 0.5625)(10) = 3.28125\\text{ '
              'm}$.<br>$$F_{BC,\\max}^+ = w \\cdot A_{\\text{ILD}} = 4 \\times 3.28125 = +13.125\\text{ kN (Tension)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Tensile Force in $AC$:</strong> Positive loop extends from '
              '$x = 4\\text{ m}$ to $12\\text{ m}$ (length $L_+ = 8\\text{ m} < L_{\\text{load}} = 10\\text{ m}$), so the $10\\text{ m}$ '
              'load covers the entire positive triangle:<br>$$F_{AC,\\max}^+ = w \\cdot \\left(\\frac{1}{2} L_+ y_{+\\max}\\right) = 4 \\times \\left(\\frac{1}{2} \\times 8 '
              '\\times 0.625\\right) = 4 \\times 2.50 = +10.0\\text{ kN (Tension)}$$<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Max '
              'Tensile Force: $F_{BC} = +13.125\\text{ kN}$, $F_{AC} = +10.0\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_three_hinged_semicircular_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2026 Q.5 (a))',
  'figure_image': '/images/sa-1/snippets/2026-Q5a.png',
  'id': '2026-Q5a',
  'marks': 6,
  'pi': '1.1.1',
  'q_no': 'Q.5 (a)',
  'question': 'Write a short note: (i) Effect of Temperature Change on a Three-Hinged Arch. (ii) Bending moment in '
              'beam and arch.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. (i) Effect of Temperature Change on a Three-Hinged Arch (S. '
              'Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Zero Thermal Stress (Statically Determinate):</strong> Because a three-hinged arch has '
              'two springing hinges and a crown hinge, it is statically determinate ($D_s = 0$). A uniform temperature '
              'rise $\\Delta T$ causes free lengthening of the arch ribs without inducing any internal thermal bending '
              'moments or stresses ($M_{\\text{temp}} = 0$).</li>\n'
              '  <li><strong>Rise of Crown Hinge ($dh$):</strong> For a flat parabolic arch of span $l$ and rise $h$, '
              'differentiating the semi-arch rib length $s = \\frac{l}{2} + \\frac{4 h^2}{3 l}$ yields:<br>$$ds = '
              '\\frac{8 h}{3 l}\\,dh = \\alpha \\cdot \\Delta T \\cdot \\frac{l}{2} \\implies dh = \\frac{3 l^2}{16 h} '
              '\\alpha \\cdot \\Delta T \\quad \\text{(or } dh = \\frac{l^2 + 4h^2}{4h}\\alpha\\Delta T\\text{ more '
              'generally)}$$</li>\n'
              '  <li><strong>Change in Horizontal Thrust Under Gravity Loads:</strong> Since $H = \\frac{M_{0,C}}{h}$, '
              'the small rise $dh$ of the crown reduces the existing horizontal thrust slightly:<br>$$dH = -H '
              '\\frac{dh}{h}$$</li>\n'
              '</ul><div class="sol-heading">2. (ii) Bending Moment in Beam vs Three-Hinged Arch:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><strong>Structural Contrast:</strong><br>&bull; <strong>Simply Supported '
              'Beam:</strong> Resists transverse loads solely through flexural bending ($M_x = M_{0,x}$) and '
              'transverse shear, requiring deep sections over long spans.<br>&bull; <strong>Three-Hinged '
              'Arch:</strong> Vertical loads induce inward horizontal reaction thrust $H = \\frac{M_{0,C}}{r}$ at the '
              'supports. The thrust creates an opposing hogging moment $H \\cdot y$ at every section, so the net '
              'bending moment reduces to:<br>$$M_{\\text{arch}}(x) = M_{0,x} - H \\cdot y$$<br>&bull; For a parabolic '
              'arch carrying full-span UDL $w$, $M_{0,x} = \\frac{w x(L-x)}{2}$ and $H y = '
              '\\frac{wL^2}{8r}\\cdot\\frac{4r}{L^2}x(L-x) = \\frac{w x(L-x)}{2} \\implies M_{\\text{arch}} = 0$ '
              'everywhere (pure axial compression).<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Temp change gives '
              '$M_{\\text{temp}} = 0, dH = -H(dh/h)$; Arch reduces beam BM via $M_x = M_0 - H y$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Vertical Crown Rise &amp; Eddy\'s Theorem Formulas (S. Ramamrutham '
              'Summary):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Exact Crown Hinge Rise Under Temperature Change ($\\Delta T$):</strong><br>&bull; Each '
              'arch half expands linearly by $\\Delta s = \\alpha\\,\\Delta T\\,s$, causing the crown hinge $C$ to '
              'rise freely by:<br>$$\\delta_C \\approx \\frac{L^2 + 4r^2}{4r}\\,\\alpha\\,\\Delta T \\quad '
              '\\left(\\text{or }\\frac{L^2}{4r}\\,\\alpha\\,\\Delta T\\text{ for flat arches}\\right)$$<br>&bull; '
              'Because $D_s = 4 - 4 = 0$, free rotation at all three hinges accommodates $\\delta_C$ with zero change '
              'in thrust ($\\Delta H = 0$) and zero thermal bending stress.</li>\n'
              "  <li><strong>Eddy's Theorem for Arch Bending Moment Comparison:</strong><br>&bull; $M_{\\text{arch}} = "
              '\\mu_x - H \\cdot y = H(y_{\\text{linear}} - y_{\\text{arch}})$: the bending moment at any arch section '
              'equals the horizontal thrust $H$ multiplied by the vertical intercept between the funicular polygon '
              '(linear arch) and actual arch axis.</li>\n'
              '</ul>',
  'topic': 'Three-Hinged Semicircular Arches (Point Loads & Geometry)',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_semicircular_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2026 Q.5 (b))',
  'figure_image': '/images/sa-1/snippets/2026-Q5b.png',
  'id': '2026-Q5b',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.5 (b)',
  'question': 'Determine the support rection and B.M. under the load for the 3-hinge semicircular arch shown in Figure '
              '10.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Arch Geometry & Load Coordinates (Figure 10):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Arch (Figure 10):</strong> Three-hinged semicircular arch of span $l = 22.5\\text{ '
              'm}$, giving radius $R = \\frac{22.5}{2} = 11.25\\text{ m}$ and central crown rise $r = R = 11.25\\text{ '
              'm}$. <em>(Note: Figure 10 prints auxiliary $2\\text{ m}/4\\text{ m}$ offsets near two centers $O_1, '
              'O_2$, while the question text explicitly specifies a 3-hinge semicircular arch of span $l = 22.5\\text{ '
              'm}$.)</em></li>\n'
              '  <li><strong>Positions of Point Loads:</strong><br>&bull; $W_1 = 40\\text{ kN}$ on left quadrant at '
              '$45^\\circ$ above horizontal:<br>$$x_1 = R(1 - \\cos 45^\\circ) = 11.25(1 - 0.7071) = 3.295\\text{ m '
              'from } A, \\quad y_1 = R\\sin 45^\\circ = 7.955\\text{ m}$$<br>&bull; $W_2 = 60\\text{ kN}$ on right '
              'quadrant at $45^\\circ$ above horizontal:<br>$$x_2 = R(1 + \\cos 45^\\circ) = 11.25(1.7071) = '
              '19.205\\text{ m from } A \\; (3.295\\text{ m from } B), \\quad y_2 = 7.955\\text{ m}$$</li>\n'
              '</ul><div class="sol-heading">2. Support Reactions & Bending Moments Under Loads:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Vertical Reactions ($V_A, V_B$):</strong> Taking moments about $B$ ($\\sum M_B = 0$):<br>$$V_A l = W_1(l - x_1) + W_2(l - x_2)$$<br>$$V_A(22.5) = '
              '40(22.5 - 3.295) + 60(3.295) = 40(19.205) + 60(3.295) = 768.20 + 197.70 = 965.90$$<br>$$V_A = '
              '\\frac{965.90}{22.5} = 42.93\\text{ kN}, \\qquad V_B = (W_1 + W_2) - V_A = (40 + 60) - 42.93 = 57.07\\text{ kN}$$</li>\n'
              '  <li><strong>Horizontal Thrust ($H$):</strong> Taking moments of left half about crown hinge $C$ ($M_C '
              '= 0$):<br>$$V_A\\left(\\frac{l}{2}\\right) - W_1\\left(\\frac{l}{2} - x_1\\right) - H r = 0$$<br>$$42.93(11.25) - 40(11.25 - 3.295) - H(11.25) = 0 \\implies 42.93(11.25) - 40(7.955) = 11.25 '
              'H$$<br>$$482.96 - 318.20 = 11.25 H \\implies H = \\frac{164.76}{11.25} = 14.64\\text{ kN}$$</li>\n'
              '  <li><strong>Resultant Support Reactions:</strong><br>&bull; $R_A = \\sqrt{V_A^2 + H^2} = \\sqrt{42.93^2 + 14.64^2} = '
              '45.36\\text{ kN}$ at $\\theta_A = \\tan^{-1}\\left(\\frac{V_A}{H}\\right) = \\tan^{-1}\\left(\\frac{42.93}{14.64}\\right) = '
              '71.17^\\circ$.<br>&bull; $R_B = \\sqrt{V_B^2 + H^2} = \\sqrt{57.07^2 + 14.64^2} = 58.92\\text{ kN}$ at $\\theta_B = \\tan^{-1}\\left(\\frac{V_B}{H}\\right) = '
              '\\tan^{-1}\\left(\\frac{57.07}{14.64}\\right) = 75.61^\\circ$.</li>\n'
              '  <li class="sol-item-final"><strong>Bending Moments Under Loads:</strong><br>&bull; Under $40\\text{ '
              'kN}$ load: $M_1 = V_A x_1 - H y_1 = 42.93(3.295) - 14.64(7.955) = 141.45 - 116.46 = +24.99\\text{ '
              'kN}\\cdot\\text{m}$ (sagging).<br>&bull; Under $60\\text{ kN}$ load ($x_2\' = l - x_2 = 3.295\\text{ m}$ from $B$): $M_2 = V_B x_2\' - H y_2 = '
              '57.07(3.295) - 14.64(7.955) = 188.05 - 116.46 = +71.59\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = '
              '42.93, V_B = 57.07, H = 14.64\\text{ kN}$; $M_{40} = +24.99\\text{ kN}\\cdot\\text{m}, M_{60} = '
              '+71.59\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Semicircular Arches (Point Loads & Geometry)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2026 Q.5 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2026-Q5c_OR.png',
  'id': '2026-Q5c_OR',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.5 (c) OR',
  'question': 'A three-hinged parabolic arch has span of 40 m and a rise of 8 m. Draw the ILD for the following: i. '
              'Horizontal thrust ii. B.M. at a section 15m from the left end iii. Normal thrust at above section iv. '
              'Radial shear at above section',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_arch_ild_concept.png" '
              'alt="Three-Hinged Parabolic Arch Geometry, Thrust/Shear Resolution &amp; ILDs for H and Mx" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Three-Hinged Parabolic Arch '
              'Geometry, Thrust/Shear Resolution &amp; ILDs for H and Mx</span></div>\n'
              '<div class="sol-heading">1. Arch Profile & Section Geometry at $x = 15\\text{ m}$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Parabolic Arch Geometry:</strong> Span $L = 40\\text{ m}$, rise $r = 8\\text{ m}$.<br>$$y '
              '= \\frac{4r}{L^2} x(L - x) = \\frac{4(8)}{(40)^2} x(40 - x) = \\frac{x(40 - x)}{50}$$</li>\n'
              '  <li><strong>Section $D$ ($x = 15\\text{ m}$ from left support $A$):</strong><br>&bull; Ordinate: $y_D = \\frac{4r}{L^2}x(L-x) '
              '= \\frac{15(40 - 15)}{50} = 7.50\\text{ m}$.<br>&bull; Slope: $\\tan\\theta = \\frac{dy}{dx} = \\frac{4r}{L^2}(L - 2x) = '
              '\\frac{40 - 2(15)}{50} = 0.20 \\implies \\theta = 11.31^\\circ$ ($\\cos\\theta = 0.9806, \\sin\\theta = '
              '0.1961$).</li>\n'
              '</ul><div class="sol-heading">2. Influence Line Diagrams (for Unit Load $1\\text{ kN}$ at Distance $z$ '
              'from $A$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) ILD for Horizontal Thrust ($H = \\frac{M_{0,C}}{r}$):</strong><br>&bull; For $0 \\le z \\le \\frac{L}{2} = 20\\text{ m}$: '
              '$H = \\frac{z}{2r} = \\frac{z}{16}$ (linear from $0$ at $A$ to $\\frac{L}{4r} = +1.25$ at crown $z = 20\\text{ '
              'm}$).<br>&bull; For $20 \\le z \\le 40\\text{ m}$: $H = \\frac{L - z}{2r} = \\frac{40 - z}{16}$ (linear from $+1.25$ at '
              'crown to $0$ at $B$).<br>&bull; At $z = 15\\text{ m}$: $H = \\frac{15}{16} = 0.9375$.</li>\n'
              '  <li><strong>(ii) ILD for Bending Moment at $D$ ($M_D = M_{0,D} - H \\cdot y_D$):</strong><br>&bull; '
              'Beam moment $M_{0,D}$ peaks at $z = x = 15\\text{ m}$: $M_{0,D} = \\frac{x(L - x)}{L} = \\frac{15(25)}{40} = +9.375\\text{ m}$; '
              'at $z = 20\\text{ m}$ ($z > x$): $M_{0,D} = x \\cdot \\frac{L - z}{L} = 15 \\cdot \\frac{20}{40} = +7.50\\text{ m}$.<br>&bull; Thrust relief '
              '$H y_D$ peaks at $z = 20\\text{ m}$: $1.25(7.50) = 9.375\\text{ m}$; at $z = 15\\text{ m}$: '
              '$0.9375(7.50) = 7.031\\text{ m}$.<br>&bull; Net $M_D$ ordinates: $+2.344\\text{ m}$ (max positive) at '
              '$z = 15\\text{ m}$; $-1.875\\text{ m}$ (max negative) at crown $z = 20\\text{ m}$; zero crossing where '
              '$\\frac{15(40-z)}{40} = \\frac{z}{16}(7.5) \\implies 0.375(40-z) = 0.46875 z \\implies z = 17.78\\text{ '
              'm}$.</li>\n'
              '  <li><strong>(iii) ILD for Normal Thrust at $D$ ($N_D = H\\cos\\theta + V_D\\sin\\theta = 0.9806 H + '
              '0.1961 V_D$):</strong><br>&bull; At $z = 15^-\\text{ m}$: $V_D = -\\frac{15}{40} = -0.375 \\implies N_D '
              '= 0.9806(0.9375) + 0.1961(-0.375) = +0.846$.<br>&bull; At $z = 15^+\\text{ m}$: $V_D = +\\frac{25}{40} '
              '= +0.625 \\implies N_D = 0.9806(0.9375) + 0.1961(0.625) = +1.042$.<br>&bull; At crown $z = 20\\text{ '
              'm}$: $V_D = +0.50 \\implies N_D = 0.9806(1.25) + 0.1961(0.50) = 1.226 + 0.098 = +1.324$ (max).</li>\n'
              '  <li class="sol-item-final"><strong>(iv) ILD for Radial Shear at $D$ ($S_D = V_D\\cos\\theta - '
              'H\\sin\\theta = 0.9806 V_D - 0.1961 H$):</strong><br>&bull; At $z = 15^-\\text{ m}$: $S_D = '
              '0.9806(-0.375) - 0.1961(0.9375) = -0.368 - 0.184 = -0.552$.<br>&bull; At $z = 15^+\\text{ m}$: $S_D = '
              '0.9806(+0.625) - 0.1961(0.9375) = +0.613 - 0.184 = +0.429$.<br>&bull; At crown $z = 20\\text{ m}$: $S_D '
              '= 0.9806(0.50) - 0.1961(1.25) = +0.490 - 0.245 = +0.245$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H_{\\max} = 1.25$; $M_D = '
              '+2.344 / -1.875\\text{ m}$; $N_D$ max $= 1.324$; $S_D = -0.552 / +0.429$</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Derivation',
  'unit': 5,
  'unit_name': '',
  'year': '2026'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_static_kinematic_indeterminacy',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2025 Q.1 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q1a.png',
  'id': '2025-Q1a',
  'marks': 6,
  'pi': '1.1.1',
  'q_no': 'Q.1 (a)',
  'question': 'Determine degree of static and kinematic Indeterminacy of the structures shown in Figure-1 given below: '
              'Figure-1a (rigid frame with hinge), Figure-1b (pin-jointed plane truss), Figure-1c (propped cantilever '
              'with internal hinge).',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q1a_indet.png" alt="Analytical '
              'Free-Body Reactions, Closed Loops &amp; Kinematic DOFs — Dec 2025 Q.1(a)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Analytical Free-Body Reactions, Closed Loops &amp; '
              'Kinematic DOFs — Dec 2025 Q.1(a)</span></div>\n'
              '<div class="sol-heading">1. Static Indeterminacy ($D_s$) Assessment (Figure-1):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Two-Bay Multi-Story Portal Frame with Internal Hinges:</strong><br>&bull; '
              'Supports: 3 fixed bases $\\implies r = 3 \\times 3 = 9$.<br>&bull; Joints $j = 8$ (3 base + 3 '
              'first-floor + 2 roof); members $m = 8$ (5 columns + 3 beams).<br>&bull; External indeterminacy: $D_{se} '
              "= r - 3 = 9 - 3 = 6$. Internal closed loops: $C = 2 \\implies D_{si}' = 3(2) = 6$.<br>&bull; Hinges "
              'shown at top-left roof corner ($R_{r1} = 1$) and middle first-floor joint (where 4 members meet: '
              "$R_{r2} = 1$ for beam/column release, or $m'-1 = 3$ if full pin).<br>&bull; Net Static Indeterminacy: "
              '$D_s = 3m + r - 3j - R_r = 3(8) + 9 - 3(8) - 2 = 7$ (with $R_r = 2$; or $D_s = 5$ if middle pin '
              'releases all 4 members).</li>\n'
              '  <li><strong>Figure 1(b) Continuous Pin-Jointed Truss on Three Supports:</strong><br>&bull; Joints: 5 '
              'bottom chord + 3 top chord $= j = 8$.<br>&bull; Members: 4 bottom + 2 top + 3 verticals + 2 outer '
              'inclined + 4 X-diagonals $= m = 15$.<br>&bull; Support reactions: Left hinge ($2$) + center hinge ($2$) '
              '+ right roller ($1$) $\\implies r = 5$.<br>&bull; Static Indeterminacy: $D_s = m + r - 2j = 15 + 5 - '
              '2(8) = 20 - 16 = 4$ ($D_{se} = 5 - 3 = 2, D_{si} = 2$).</li>\n'
              '  <li><strong>Figure 1(c) Fixed-End Continuous Beam with Overhang:</strong><br>&bull; Supports: Left '
              'fixed ($r_A = 3$), two interior rollers ($r_B = 1, r_C = 1$), right free overhang $\\implies r = 5$, '
              'zero internal hinges.<br>&bull; Static Indeterminacy: $D_s = r - 3 = 5 - 3 = 2$ (also $D_s = 2$ for '
              'vertical loads only: 4 vertical/moment reactions minus 2 equilibrium equations).</li>\n'
              '</ul><div class="sol-heading">2. Kinematic Indeterminacy ($D_k$) Assessment:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Frame (inextensible):</strong> $D_k = 3j - r - m + R_r = 3(8) - 9 - 8 + 2 = '
              '9$ (with $R_r = 2$; extensible: $3(8) - 9 + 2 = 17$).</li>\n'
              '  <li><strong>Figure 1(b) Truss:</strong> $D_k = 2j - r = 2(8) - 5 = 11$ translational DOFs.</li>\n'
              '  <li class="sol-item-final"><strong>Figure 1(c) Continuous Beam:</strong> Neglecting axial '
              'deformation: 2 rotations at rollers ($\\theta_B, \\theta_C$) plus 2 DOFs at free overhang tip '
              '($\\theta_D, \\Delta_D$) $\\implies D_k = 4$ (or $D_k = 2$ considering support nodes only).<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">(a) '
              '$D_s = 7, D_k = 9$; (b) $D_s = 4, D_k = 11$; (c) $D_s = 2, D_k = 4$ (or $2$ at supports)</span></li>\n'
              '</ul>',
  'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
  'type': 'Theory',
  'unit': 1,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_deflection_frames_lamp_post',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.1 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q1b.png',
  'id': '2025-Q1b',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.1 (b)',
  'question': 'A rigid frame ABC consist of vertical column AB (6m) and a horizontal beam BC (2m) connected at joint '
              'B. The bottom end A is fixed. Determine horizontal and vertical displacement at free end C due to full '
              'udl of intensity 4 kN/m acting over BC. E= 25000 MPa and cross section of all members is 300x300 sqmm.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Section Properties & Bending Moment Equations:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Frame Data:</strong> Vertical column $AB$ of height $H = 6\\text{ m}$ fixed at $A$; '
              'horizontal arm $BC$ of span $L = 2\\text{ m}$ carrying UDL $w = 4\\text{ kN/m}$. Cross-section $300 '
              '\\times 300\\text{ mm}$, $E = 25000\\text{ MPa}$.<br>$$I = \\frac{bd^3}{12} = \\frac{300(300)^3}{12} = '
              '6.75 \\times 10^8\\text{ mm}^4 = 6.75 \\times 10^{-4}\\text{ m}^4$$<br>$$EI = (2.5 \\times 10^7\\text{ '
              'kN/m}^2)(6.75 \\times 10^{-4}\\text{ m}^4) = 16875\\text{ kN}\\cdot\\text{m}^2$$</li>\n'
              '  <li><strong>External Load Moments ($M$, hogging positive):</strong><br>&bull; Arm $BC$ ($0 \\le x '
              '\\le L = 2$ from free end $C$): $M_{BC}(x) = \\frac{w x^2}{2} = \\frac{4 x^2}{2} = 2x^2$.<br>&bull; Column $AB$ ($0 \\le y '
              '\\le H = 6$ from $B$): $M_{AB}(y) = \\frac{w L^2}{2} = 2(2)^2 = 8.0\\text{ kN}\\cdot\\text{m}$ (constant).</li>\n'
              '</ul><div class="sol-heading">2. Vertical & Horizontal Deflections at $C$ (Unit Load Method):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Vertical Deflection ($\\Delta_{Cv} = \\int \\frac{M \\cdot m_v}{EI}\\,ds$):</strong> Apply unit downward load $1\\text{ kN}$ at '
              '$C$:<br>&bull; $m_{BC}(x) = x$ ($0 \\le x \\le 2$), $m_{AB}(y) = L = 2$ ($0 \\le y \\le '
              '6$).<br>$$\\Delta_{Cv} = \\frac{1}{EI}\\left[\\int_0^L M_{BC}(x) m_{BC}(x)\\,dx + \\int_0^H M_{AB}(y) m_{AB}(y)\\,dy\\right] = \\frac{1}{EI}\\left[\\int_0^2 (2x^2)(x)\\,dx + \\int_0^6 (8)(2)\\,dy\\right]$$<br>$$\\Delta_{Cv} = '
              '\\frac{1}{EI}\\left(\\left[\\frac{x^4}{2}\\right]_0^2 + 16(6)\\right) = \\frac{8 + 96}{16875} = '
              '\\frac{104}{16875} = 0.006163\\text{ m} = 6.16\\text{ mm}$$</li>\n'
              '  <li class="sol-item-final"><strong>Horizontal Deflection ($\\Delta_{Ch} = \\int \\frac{M \\cdot m_h}{EI}\\,ds$):</strong> Apply unit '
              'horizontal rightward load $1\\text{ kN}$ at $C$:<br>&bull; $m_{BC}(x) = 0$ ($0 \\le x \\le 2$), '
              '$m_{AB}(y) = y$ ($0 \\le y \\le 6$).<br>$$\\Delta_{Ch} = \\frac{1}{EI}\\int_0^H M_{AB}(y) m_{AB}(y)\\,dy = \\frac{1}{EI}\\int_0^6 (8)(y)\\,dy = '
              '\\frac{1}{EI}\\left[4y^2\\right]_0^6 = \\frac{144}{16875} = 0.008533\\text{ m} = 8.53\\text{ '
              'mm}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$\\Delta_{Cv} = 6.16\\text{ mm}$ (downward), $\\Delta_{Ch} = 8.53\\text{ mm}$ '
              '(rightward)</span></li>\n'
              '</ul>',
  'topic': 'Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.2 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q2a.png',
  'id': '2025-Q2a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.2 (a)',
  'question': 'Calculate vertical displacement at A of a truss shown in Figure-2a below. The cross section of all '
              'members is 120 mm2. Take E = 200 kN/mm2.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Truss Geometry, Reactions & Method of Joints ($P$-Forces, '
              'Figure-2a):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Truss (Figure-2a):</strong> Two-panel simply supported truss of span $8\\text{ m}$ '
              '($4\\text{ m} + 4\\text{ m}$) and height $4\\text{ m}$. Left hinge $L_0(0,0)$, loaded bottom joint '
              '$A(4,0)$ with $40\\text{ kN}$ downward, right roller $L_2(8,0)$, top chord $T_1(4,4)$ and '
              '$T_2(8,4)$.<br>&bull; Axial rigidity: $A = 120\\text{ mm}^2, E = 200\\text{ kN/mm}^2 \\implies AE = 120 '
              '\\times 200 = 24000\\text{ kN}$.</li>\n'
              '  <li><strong>Support Reactions:</strong> By symmetry, $V_{L0} = V_{L2} = \\frac{W}{2} = \\frac{40}{2} = 20.0\\text{ kN}$ '
              '(upwards), $H_{L0} = 0$.</li>\n'
              '  <li><strong>$P$-Forces by Method of Joints ($\\theta = 45^\\circ, \\sin 45^\\circ = \\cos 45^\\circ = '
              '\\frac{1}{\\sqrt{2}}$):</strong><br>&bull; <strong>Joint $L_0$:</strong> $\\sum F_y = V_{L0} + P_{L0 T1}\\sin\\theta = 0 \\implies 20 + P_{L0 T1}\\sin 45^\\circ '
              '= 0 \\implies P_{L0 T1} = -20\\sqrt{2} = -28.28\\text{ kN}$ (C); $P_{L0 A} = -P_{L0 T1}\\cos\\theta = +20.0\\text{ kN}$ '
              '(T).<br>&bull; <strong>Joint $T_1$:</strong> $P_{T1 T2} = -20.0\\text{ kN}$ (C); $P_{A T1} = '
              '+20.0\\text{ kN}$ (T).<br>&bull; <strong>Joint $L_2$:</strong> $P_{L2 T2} = -20.0\\text{ kN}$ (C); '
              '$P_{A L2} = 0$.<br>&bull; <strong>Joint $T_2$:</strong> $P_{A T2} = +20\\sqrt{2} = +28.28\\text{ kN}$ '
              '(T).</li>\n'
              '</ul><div class="sol-heading">2. Unit Load Method ($k = P / W = P / 40$) & Deflection Calculation Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Member-by-Member Tabulation ($\\Delta_A = \\sum \\frac{P k L}{AE}$):</strong><br><div '
              'class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Member</th><th>Length $L$ '
              '(mm)</th><th>$P$ (kN)</th><th>$k$ (kN/kN)</th><th>$P \\cdot k \\cdot L$ '
              '(kN&middot;mm)</th></tr></thead><tbody><tr><td>$L_0 '
              'A$</td><td>$4000$</td><td>$+20.0$</td><td>$+0.5$</td><td>$40,000$</td></tr><tr><td>$A '
              'L_2$</td><td>$4000$</td><td>$0$</td><td>$0$</td><td>$0$</td></tr><tr><td>$T_1 '
              'T_2$</td><td>$4000$</td><td>$-20.0$</td><td>$-0.5$</td><td>$40,000$</td></tr><tr><td>$A '
              'T_1$</td><td>$4000$</td><td>$+20.0$</td><td>$+0.5$</td><td>$40,000$</td></tr><tr><td>$L_2 '
              'T_2$</td><td>$4000$</td><td>$-20.0$</td><td>$-0.5$</td><td>$40,000$</td></tr><tr><td>$L_0 '
              'T_1$</td><td>$4000\\sqrt{2}$</td><td>$-20\\sqrt{2}$</td><td>$-0.5\\sqrt{2}$</td><td>$80,000\\sqrt{2} = '
              '113,137$</td></tr><tr><td>$A '
              'T_2$</td><td>$4000\\sqrt{2}$</td><td>$+20\\sqrt{2}$</td><td>$+0.5\\sqrt{2}$</td><td>$80,000\\sqrt{2} = '
              '113,137$</td></tr></tbody></table></div></li>\n'
              '  <li class="sol-item-final"><strong>Total Vertical Displacement at $A$:</strong><br>$$\\Delta_A = '
              '\\frac{\\sum P k L}{A E} = \\frac{160,000 + 226,274.2}{24,000} = \\frac{386,274.2}{24,000} = '
              '16.09\\text{ mm (downward)}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Vertical displacement at joint '
              '$A = 16.09\\text{ mm}$ (downward)</span></li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.2 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q2b.png',
  'id': '2025-Q2b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.2 (b)',
  'question': 'Analyse a propped cantilever beam of uniform flexural stiffness is propped at remote end as shown in '
              'Figure-2b using Consistent deformation/least work method. E and I are constant.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q2b_propped_sfd_bmd.png" '
              'alt="Propped Cantilever ABC — Loading, SFD &amp; Tension-Side BMD — Dec 2025 Q.2(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Propped Cantilever ABC — '
              'Loading, SFD &amp; Tension-Side BMD — Dec 2025 Q.2(b)</span></div>\n'
              '<div class="sol-heading">1. Propped Cantilever Setup & Consistent Deformation (Figure-2b):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Geometry &amp; Loading (Figure-2b):</strong> Beam fixed at $A$, propped at $C$, total '
              'span $L = 3 + 2.5 = 5.5\\text{ m}$, carrying $W = 60\\text{ kN}$ at $B$ ($a = 3\\text{ m}$ from $A$, $b '
              '= 2.5\\text{ m}$ from $C$). $EI = \\text{Constant}$.</li>\n'
              '  <li><strong>Bending Moment Equations (origin at prop $C$, $0 \\le x \\le L = 5.5$):</strong> Choose '
              'upward prop reaction $R_C$ as redundant:<br>&bull; Segment $CB$ ($0 \\le x \\le b = 2.5$): $M_0 = 0$, $m = '
              '+x$.<br>&bull; Segment $BA$ ($b \\le x \\le L = 5.5$): $M_0 = -W(x - b) = -60(x - 2.5)$, $m = +x$.</li>\n'
              '</ul><div class="sol-heading">2. Integral Evaluation, Compatibility & Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Load Deflection at $C$ ($\\Delta_{CL} = \\int_0^L \\frac{M_0 m}{EI}\\,dx$):</strong><br>$$\\Delta_{CL} = '
              '\\frac{1}{EI}\\int_{2.5}^{5.5} [-60(x - 2.5)] x\\,dx = -\\frac{60}{EI}\\left[\\frac{x^3}{3} - 1.25 '
              'x^2\\right]_{2.5}^{5.5}$$<br>$$= -\\frac{60}{EI}\\left[(55.4583 - 37.8125) - (5.2083 - 7.8125)\\right] '
              '= -\\frac{60(20.25)}{EI} = -\\frac{1215}{EI}$$</li>\n'
              '  <li><strong>Flexibility Coefficient ($\\delta_{CC} = \\int_0^L \\frac{m^2}{EI}\\,dx = \\frac{L^3}{3EI}$):</strong><br>$$\\delta_{CC} = '
              '\\frac{1}{EI}\\int_0^{5.5} x^2\\,dx = \\frac{(5.5)^3}{3EI} = \\frac{166.375}{3EI} = '
              '\\frac{55.4583}{EI}$$</li>\n'
              '  <li><strong>Compatibility ($\\Delta_{CL} + R_C \\delta_{CC} = 0$):</strong><br>$$R_C = -\\frac{\\Delta_{CL}}{\\delta_{CC}} = '
              '\\frac{1215}{55.4583} = 21.91\\text{ kN (upwards)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Reactions, Moments &amp; Contraflexure:</strong><br>&bull; $R_A = W - R_C = '
              '60 - 21.91 = 38.09\\text{ kN}$ (upwards).<br>&bull; Fixed-end moment at $A$: $M_A = R_C L - W a = 21.91(5.5) - 60(3) = '
              '120.50 - 180 = -59.50\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Bending moment under load $B$: '
              '$M_B = R_C b = 21.91(2.5) = +54.77\\text{ kN}\\cdot\\text{m}$ (sagging).<br>&bull; Point of contraflexure ($M(x) = M_A + R_A x = 0$): '
              '$-59.50 + 38.09 x = 0 \\implies x = \\frac{59.50}{38.09} = 1.56\\text{ m}$ from fixed end $A$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_C = '
              '21.91\\text{ kN}, R_A = 38.09\\text{ kN}$; $M_A = -59.50\\text{ kN}\\cdot\\text{m}, M_B = +54.77\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. SFD &amp; BMD Critical Ordinates Summary Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Complete Section Ordinates (Measuring $x$ from Fixed Support $A$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Location</th><th>Distance from $A$</th><th>Shear Force $V$ (kN)</th><th>Bending '
              'Moment $M$ ($\\text{kN}\\cdot\\text{m}$)</th><th>Tension Side</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Fixed Support $A$</td><td>$0.00\\text{ m}$</td><td>$+38.09$</td><td>$-59.50$ '
              '(Hogging)</td><td>Top fibre</td></tr>\n'
              '        <tr><td>Contraflexure Point</td><td>$1.562\\text{ '
              'm}$</td><td>$+38.09$</td><td>$0.00$</td><td>Baseline crossing</td></tr>\n'
              '        <tr><td>Load Point $B$ ($60\\text{ kN}$)</td><td>$3.00\\text{ m}$</td><td>$+38.09 \\to '
              '-21.91$</td><td>$+54.77$ (Sagging)</td><td>Bottom fibre</td></tr>\n'
              '        <tr><td>Roller Prop $C$</td><td>$5.50\\text{ m}$</td><td>$-21.91$</td><td>$0.00$</td><td>Zero '
              'moment</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.3 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q3a.png',
  'id': '2025-Q3a',
  'marks': 3,
  'pi': '1.1.1',
  'q_no': 'Q.3 (a)',
  'question': 'Explain "Castigliano\'s Theorems" in short.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Castigliano\'s First Theorem:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Statement:</strong> In a linearly elastic structure at constant temperature on unyielding '
              'supports, the partial derivative of the total strain energy $U$ with respect to any generalized joint '
              'displacement $\\Delta_i$ equals the corresponding external force $P_i$ acting at that point in the '
              'direction of displacement:<br>$$\\frac{\\partial U}{\\partial \\Delta_i} = P_i$$</li>\n'
              '  <li><strong>Key Use:</strong> Forms the foundation of stiffness/displacement methods for finding '
              'joint forces from assumed displacement fields.</li>\n'
              '</ul><div class="sol-heading">2. Castigliano\'s Second Theorem & Principle of Least Work:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Second Theorem Statement:</strong> The partial derivative of total strain energy $U$ '
              '(expressed as a function of external loads) with respect to an applied load $P_i$ equals the '
              'displacement $\\Delta_i$ of the point of application along the line of action of '
              '$P_i$:<br>$$\\frac{\\partial U}{\\partial P_i} = \\Delta_i = \\int \\frac{M}{EI}\\left(\\frac{\\partial '
              'M}{\\partial P_i}\\right)dx + \\sum \\frac{P L}{AE}\\left(\\frac{\\partial P}{\\partial '
              'P_i}\\right)$$</li>\n'
              '  <li class="sol-item-final"><strong>Corollary (Principle of Least Work):</strong> For any redundant '
              'reaction $R_j$ at an unyielding support ($\\Delta_{Rj} = 0$), $\\frac{\\partial U}{\\partial R_j} = 0$ '
              '— meaning the redundant force adjusts so as to minimize total internal strain energy.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">1st: '
              '$\\partial U/\\partial \\Delta_i = P_i$; 2nd: $\\partial U/\\partial P_i = \\Delta_i$; Least Work: '
              '$\\partial U/\\partial R = 0$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Four-Line Proof of Minimum Strain Energy &amp; Dummy Load Rule:</div>\n'
              '<ul class="sol-list">\n'
              "  <li><strong>Proof that Redundant Minimizes Strain Energy ($W_i$):</strong> By Castigliano's "
              'First/Force-to-Deflection relation at unyielding redundant $X$, $\\frac{\\partial W_i}{\\partial X} = '
              '\\sum \\int \\frac{M}{EI}\\left(\\frac{\\partial M}{\\partial X}\\right)ds = 0$. Differentiating again '
              'w.r.t. $X$:<br>$$\\frac{\\partial^2 W_i}{\\partial X^2} = \\sum \\int '
              '\\frac{1}{EI}\\left[M\\frac{\\partial^2 M}{\\partial X^2} + \\left(\\frac{\\partial M}{\\partial '
              'X}\\right)^2\\right]ds = \\sum \\int \\frac{1}{EI}\\left(\\frac{\\partial M}{\\partial X}\\right)^2 ds '
              '&gt; 0$$<br>(since $M$ is linear in $X \\implies \\frac{\\partial^2 M}{\\partial X^2} = 0$), proving '
              '$W_i$ is a true minimum.</li>\n'
              '  <li><strong>Dummy Load Technique:</strong> Where no load acts at the desired deflection '
              'point/direction, apply a fictitious load $Q$, express $M(Q)$, compute $\\frac{\\partial W_i}{\\partial '
              'Q}$, and set $Q = 0$ prior to integration.</li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Theory',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_moment_equation',
  'co': 'CO3',
  'figure_caption': 'Original Question Paper (2025 Q.3 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q3b.png',
  'id': '2025-Q3b',
  'marks': 11,
  'pi': '1.1.2',
  'q_no': 'Q.3 (b)',
  'question': 'Analyze the continuous beam shown in Figure-03 using "Three Moment Theorem". Draw SFD and BMD on '
              'tension side indicating the values at prominent points with points of contra flexure.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q3b_beam_sfd_bmd.png" '
              'alt="Fixed-End Three-Span Continuous Beam — Loading, SFD &amp; Tension-Side BMD — Dec 2025 Q.3(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Fixed-End Three-Span '
              'Continuous Beam — Loading, SFD &amp; Tension-Side BMD — Dec 2025 Q.3(b)</span></div>\n'
              '<div class="sol-heading">1. Continuous Beam Spans & Loading Terms (Figure-3):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Beam (Figure-3):</strong> Three-span continuous beam $ABCD$, <strong>fixed at left '
              'end $A$</strong>, rollers at $B, C, D$.<br>&bull; Span $AB$: $L_1 = 4\\text{ m}$ ($2\\text{ m} + '
              '2\\text{ m}$), $W_1 = 100\\text{ kN}$ at midspan ($\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{3 W_1 L_1^2}{8} = \\frac{3(100)(4)^2}{8} = '
              '600$).<br>&bull; Span $BC$: $L_2 = 4\\text{ m}$, UDL $w_2 = 12\\text{ kN/m}$ ($\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = '
              '\\frac{12(4)^3}{4} = 192$).<br>&bull; Span $CD$: $L_3 = 6\\text{ m}$ ($a_3 = 2\\text{ m}$ from $C$, $b_3 = 4\\text{ '
              'm}$ from $D$), $W_3 = 40\\text{ kN}$ load ($\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{W_3 a_3 b_3 (L_3 + b_3)}{L_3} = \\frac{40(2)(4)(6+4)}{6} = 533.33$, '
              'simple end $M_D = 0$).</li>\n'
              '</ul><div class="sol-heading">2. Three Moment Equations (Including Imaginary Zero Span $L_0 = 0$ at '
              'Fixed End $A$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>General Clapeyron Three-Moment Equation ($EI = \\text{Const.}$):</strong> $M_L L_i + 2 M_C (L_i + L_{i+1}) + M_R L_{i+1} = -\\left(\\frac{6a_i\\bar{x}_i}{L_i} + \\frac{6a_{i+1}\\bar{x}_{i+1}}{L_{i+1}}\\right)$.</li>\n'
              '  <li><strong>Span $0-A-B$ ($L_0 = 0, M_0 = 0$):</strong><br>$$M_0 L_0 + 2 M_A (L_0 + L_1) + M_B L_1 = -\\left(0 + \\frac{6a_1\\bar{x}_1}{L_1}\\right)$$<br>$$2 M_A(0 + 4) + M_B(4) = -(0 + 600) '
              '\\implies 8 M_A + 4 M_B = -600 \\implies 2 M_A + M_B = -150 \\quad \\text{--- (i)}$$</li>\n'
              '  <li><strong>Span $A-B-C$:</strong><br>$$M_A L_1 + 2 M_B (L_1 + L_2) + M_C L_2 = -\\left(\\frac{6a_1\\bar{x}_1}{L_1} + \\frac{6a_2\\bar{x}_2}{L_2}\\right)$$<br>$$M_A(4) + 2 M_B(4 + 4) + M_C(4) = -(600 + 192) \\implies M_A + '
              '4 M_B + M_C = -198 \\quad \\text{--- (ii)}$$</li>\n'
              '  <li><strong>Span $B-C-D$ ($M_D = 0$):</strong><br>$$M_B L_2 + 2 M_C (L_2 + L_3) + M_D L_3 = -\\left(\\frac{6a_2\\bar{x}_2}{L_2} + \\frac{6a_3\\bar{x}_3}{L_3}\\right)$$<br>$$M_B(4) + 2 M_C(4 + 6) = -(192 + 533.33) \\implies '
              '4 M_B + 20 M_C = -725.33 \\quad \\text{--- (iii)}$$</li>\n'
              '  <li><strong>Simultaneous Solution:</strong> From (i), $M_A = -75 - 0.5 M_B$. Substituting in (ii) '
              'gives $3.5 M_B + M_C = -123 \\implies M_C = -123 - 3.5 M_B$. Substituting in (iii):<br>$$4 M_B + '
              '20(-123 - 3.5 M_B) = -725.33 \\implies -66 M_B = 1734.67 \\implies M_B = -26.28\\text{ '
              'kN}\\cdot\\text{m}$$<br>$$M_A = -75 - 0.5(-26.283) = -61.86\\text{ kN}\\cdot\\text{m}, \\qquad M_C = '
              '-123 - 3.5(-26.283) = -31.01\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '</ul><div class="sol-heading">3. Support Reactions, SFD, BMD & Contraflexure:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Support Reactions (Using $V_{\\text{left}} = V_{\\text{left},0} + \\frac{M_R - M_L}{L}$):</strong><br>&bull; Span $AB$: $R_A = \\frac{W_1}{2} + \\frac{M_B - M_A}{L_1} = \\frac{100}{2} + \\frac{-26.28 - (-61.86)}{4} '
              '= 58.89\\text{ kN}$, $V_{BL} = W_1 - R_A = 100 - 58.89 = 41.11\\text{ kN}$.<br>&bull; Span $BC$: $V_{BR} = \\frac{w_2 L_2}{2} + '
              '\\frac{M_C - M_B}{L_2} = \\frac{12(4)}{2} + \\frac{-31.01 - (-26.28)}{4} = 22.82\\text{ kN} \\implies R_B = V_{BL} + V_{BR} = 41.11 + 22.82 = 63.92\\text{ kN}$; '
              '$V_{CL} = w_2 L_2 - V_{BR} = 48 - 22.82 = 25.18\\text{ kN}$.<br>&bull; Span $CD$: $V_{CR} = \\frac{W_3 b_3}{L_3} + \\frac{M_D - M_C}{L_3} = \\frac{40(4)}{6} - '
              '\\frac{-31.01}{6} = 31.83\\text{ kN} \\implies R_C = V_{CL} + V_{CR} = 25.18 + 31.83 = 57.02\\text{ kN}$; $R_D = W_3 - V_{CR} = 40 - '
              '31.83 = 8.17\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>Prominent BMD &amp; Contraflexure Points:</strong><br>&bull; '
              'Midspan $AB$ ($x = \\frac{L_1}{2} = 2\\text{ m}$): $M = M_A + R_A x = -61.86 + 58.89(2) = +55.93\\text{ kN}\\cdot\\text{m}$ '
              '(sagging).<br>&bull; In $BC$ (at zero shear $x_0 = \\frac{V_{BR}}{w_2} = \\frac{22.82}{12} = 1.90\\text{ m}$ from $B$): $M = M_B + V_{BR} x_0 - \\frac{w_2 x_0^2}{2} = -26.28 + 22.82(1.90) - '
              '6(1.90)^2 = -4.58\\text{ kN}\\cdot\\text{m}$ (entire span $BC$ remains hogging).<br>&bull; Under '
              '$40\\text{ kN}$ load in $CD$: $M = R_D b_3 = 8.17(4) = +32.66\\text{ kN}\\cdot\\text{m}$ (sagging).<br>&bull; '
              'Points of contraflexure ($M = 0$): $x = 1.05\\text{ m}$ and $x = 3.36\\text{ m}$ from $A$ in $AB$; $x = '
              '0.97\\text{ m}$ from $C$ in $CD$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_A = -61.86, M_B = -26.28, M_C '
              '= -31.01\\text{ kN}\\cdot\\text{m}$; $R_A = 58.89, R_B = 63.92, R_C = 57.02, R_D = 8.17\\text{ '
              'kN}$</span></li>\n'
              '</ul>',
  'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
  'type': 'Numerical',
  'unit': 3,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.4 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q4a.png',
  'id': '2025-Q4a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (a)',
  'question': 'Determine the forces in the members of the truss shown in Figure-4 (see next page). The cross-sectional '
              'area of members is same for all member.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_truss_pk_concept.png" '
              'alt="Decomposition of Indeterminate Truss into Primary P-System &amp; Unit Redundant K-System" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Decomposition of '
              'Indeterminate Truss into Primary P-System &amp; Unit Redundant K-System</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q1b_truss_forces.png" alt="Final '
              'Solved Member Forces for X-Braced Redundant Truss ABCDE — Dec 2025 Q.4(a)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Final Solved Member Forces for X-Braced Redundant '
              'Truss ABCDE — Dec 2025 Q.4(a)</span></div>\n'
              '<div class="sol-heading">1. Static Indeterminacy & Primary Truss ($P$-Forces, Figure-4):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Geometry (Figure-4):</strong> Pin-jointed plane truss with hinge $A(0,0)$, interior '
              'bottom joint $B(4,0)$, roller $C(8,0)$, top joints $D(0,3)$ and $E(4,3)$, carrying $20\\text{ kN}$ '
              'downward at $E$. Cross-sectional area $A$ and $E$ constant for all members ($L_{\\text{diag}} = '
              '\\sqrt{4^2 + 3^2} = 5\\text{ m}, \\sin\\theta = 0.6, \\cos\\theta = 0.8$).</li>\n'
              '  <li><strong>Static Indeterminacy &amp; Reactions:</strong> $D_s = m + r - 2j$ with $j = 5, m = 8, r = 3 \\implies D_s = 8 + 3 '
              '- 2(5) = 1$ (1st-degree internally indeterminate). By symmetry of external load $W = 20\\text{ kN}$: $R_A = R_C = \\frac{W}{2} = 10\\text{ kN}$ '
              '(up), $H_A = 0$.</li>\n'
              '  <li><strong>Redundant Selection ($BD = X$, tension $+$):</strong> Removing diagonal $BD$ gives '
              '$P$-forces:<br>&bull; Joint $C$: $P_{EC} = -\\frac{R_C}{\\sin\\theta} = -\\frac{10}{0.6} = -16.67\\text{ kN}$ (C), $P_{BC} = -P_{EC}\\cos\\theta = '
              '+13.33\\text{ kN}$ (T).<br>&bull; Joint $D$: $P_{AD} = 0, P_{DE} = 0$.<br>&bull; Joint $A$: $P_{AE} = -\\frac{R_A}{\\sin\\theta} = '
              '-\\frac{10}{0.6} = -16.67\\text{ kN}$ (C), $P_{AB} = -P_{AE}\\cos\\theta = +13.33\\text{ kN}$ (T); Joint $B$: $P_{BE} = '
              '0$.</li>\n'
              '</ul><div class="sol-heading">2. Unit Load ($k$-Forces) Table & Final Member Forces:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Unit Tension $X = +1$ in $BD$ (Self-Equilibrating in Panel $ABED$):</strong> $k_{BD} = '
              'k_{AE} = +1.0$, $k_{AB} = k_{DE} = -0.8$, $k_{AD} = k_{BE} = -0.6$, $k_{BC} = k_{EC} = 0$.<br><div '
              'class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Member</th><th>$L$ (m)</th><th>$P$ '
              '(kN)</th><th>$k$</th><th>$P k L$</th><th>$k^2 L$</th><th>$F = P + k X$ '
              '(kN)</th></tr></thead><tbody><tr><td>$AB$</td><td>$4$</td><td>$+13.33$</td><td>$-0.8$</td><td>$-42.67$</td><td>$2.56$</td><td>$+7.50$ '
              '(T)</td></tr><tr><td>$BC$</td><td>$4$</td><td>$+13.33$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$+13.33$ '
              '(T)</td></tr><tr><td>$DE$</td><td>$4$</td><td>$0$</td><td>$-0.8$</td><td>$0$</td><td>$2.56$</td><td>$-5.83$ '
              '(C)</td></tr><tr><td>$AD$</td><td>$3$</td><td>$0$</td><td>$-0.6$</td><td>$0$</td><td>$1.08$</td><td>$-4.38$ '
              '(C)</td></tr><tr><td>$BE$</td><td>$3$</td><td>$0$</td><td>$-0.6$</td><td>$0$</td><td>$1.08$</td><td>$-4.38$ '
              '(C)</td></tr><tr><td>$AE$</td><td>$5$</td><td>$-16.67$</td><td>$+1.0$</td><td>$-83.33$</td><td>$5.00$</td><td>$-9.38$ '
              '(C)</td></tr><tr><td>$BD$</td><td>$5$</td><td>$0$</td><td>$+1.0$</td><td>$0$</td><td>$5.00$</td><td>$+7.29$ '
              '(T)</td></tr><tr><td>$EC$</td><td>$5$</td><td>$-16.67$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$-16.67$ '
              '(C)</td></tr></tbody></table></div></li>\n'
              '  <li class="sol-item-final"><strong>Compatibility Solution:</strong><br>$$X = F_{BD} = -\\frac{\\sum P '
              'k L}{\\sum k^2 L} = -\\frac{-126.0}{17.28} = +7.29\\text{ kN (Tension)}$$<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$F_{BD} = +7.29, F_{AE} = -9.38, F_{AB} = +7.50, F_{BC} = +13.33, F_{EC} = '
              '-16.67\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2025 Q.4 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q4b.png',
  'id': '2025-Q4b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (b)',
  'question': 'Analyse a single bay and single storied rectangular portal with E and I constant. The column height and '
              'beam length are 4m and 3m respectively. The left column is fixed at bottom and right column is resting '
              'on roller support at bottom causing free horizontal movement. The beam is subjected to full udl of 10 '
              'kN/m over its full span.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Frame Support Conditions & Redundant Formulation:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Portal Frame:</strong> Column height $h = 4\\text{ m}$, beam span $L = 3\\text{ '
              'm}$, $EI = \\text{Constant}$. Left base $A$ is fixed ($r_A = 3$), right base $D$ rests on a roller '
              '($r_D = 1$, so $H_D = 0$). Beam $BC$ carries full UDL $w = 10\\text{ kN/m}$.</li>\n'
              '  <li><strong>Static Indeterminacy &amp; Redundant:</strong> $D_s = (3 + 1) - 3 = 1$. Choose vertical '
              'reaction $R_D$ (upwards) at roller $D$ as redundant.</li>\n'
              '</ul><div class="sol-heading">2. Bending Moment Equations & Least Work ($\\frac{\\partial U}{\\partial '
              'R_D} = 0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Segment Moment Equations:</strong><br>&bull; <strong>Column $CD$ ($0 \\le y \\le h = 4$ from '
              '$D$):</strong> $M_{CD} = 0$ (since $H_D = 0$).<br>&bull; <strong>Beam $BC$ ($0 \\le x \\le L = 3$ from '
              '$C$):</strong> $M_{BC}(x) = R_D x - \\frac{w x^2}{2} = R_D x - \\frac{10 x^2}{2} = R_D x - 5x^2 \\implies \\frac{\\partial '
              'M}{\\partial R_D} = x$.<br>&bull; <strong>Column $AB$ ($0 \\le y \\le h = 4$ from $B$):</strong> $M_{AB}(y) '
              '= R_D L - \\frac{w L^2}{2} = 3 R_D - 5(3)^2 = 3 R_D - 45 \\implies \\frac{\\partial M}{\\partial R_D} = L = 3$.</li>\n'
              '  <li><strong>Integration of $\\frac{\\partial U}{\\partial R_D} = \\frac{1}{EI}\\int_0^L M_{BC}\\frac{\\partial M_{BC}}{\\partial R_D}\\,dx + \\frac{1}{EI}\\int_0^h M_{AB}\\frac{\\partial M_{AB}}{\\partial R_D}\\,dy = '
              '0$:</strong><br>$$\\frac{1}{EI}\\int_0^3 (R_D x - 5x^2)x\\,dx + \\frac{1}{EI}\\int_0^4 (3 R_D - '
              '45)(3)\\,dy = 0$$<br>$$\\left[R_D\\frac{x^3}{3} - 5\\frac{x^4}{4}\\right]_0^3 + 9(R_D - 15)(4) = 0 '
              '\\implies (9 R_D - 101.25) + (36 R_D - 540) = 0$$<br>$$45 R_D = 641.25 \\implies R_D = 14.25\\text{ kN '
              '(upwards)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Reactions &amp; Moments:</strong><br>&bull; $R_A = w L - R_D = 10(3) - 14.25 = '
              '15.75\\text{ kN}$ (upwards), $H_A = 0$.<br>&bull; Constant moment along $AB$: $M_A = M_B = R_D L - \\frac{w L^2}{2} = 3(14.25) - '
              '45 = -2.25\\text{ kN}\\cdot\\text{m}$ (hogging/tension outside); $M_C = M_D = 0$.<br>&bull; Max sagging '
              'BM in $BC$ at zero shear ($x_0 = \\frac{R_A}{w} = \\frac{15.75}{10} = 1.575\\text{ m}$ from $B$): $M_{\\max} = M_B + R_A x_0 - \\frac{w x_0^2}{2} = -2.25 + '
              '15.75(1.575) - 5(1.575)^2 = +10.15\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_D = 14.25\\text{ kN}, R_A = '
              '15.75\\text{ kN}$; $M_A = M_B = -2.25\\text{ kN}\\cdot\\text{m}$; Max $M_{BC} = +10.15\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_beams_girders',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2025 Q.5 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q5a.png',
  'id': '2025-Q5a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.5 (a)',
  'question': 'Draw influence line diagram for reaction at support B, and BM, SF at centre of AB i.e. D of an '
              'continuous girder ADBC as shown in Figure-5a. A udl of 10 kN/m intensity and 20m length is moving on '
              'the girder. Calculate maximum BM, SF at D.',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Two-Span Continuous Girder Influence Lines (Figure-5a):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Girder (Figure-5a):</strong> Continuous girder $ABC$ on simple supports $A, B, C$ '
              'with span $AB = 8\\text{ m}$ ($D$ at midspan $x = 4\\text{ m}$) and span $BC = 6\\text{ m}$. Moving UDL '
              '$w = 10\\text{ kN/m}$, length $20\\text{ m}$ ($> 14\\text{ m}$ total span).</li>\n'
              '  <li><strong>ILD for Support Moment $M_B$ &amp; Reaction $R_B$ (via Three Moment Equation $2M_B(L_1 + L_2) = -\\frac{6a\\bar{x}}{L}$ for unit '
              'load):</strong><br>&bull; Load at $x$ in $AB$ ($0 \\le x \\le L_1 = 8$): $2M_B(L_1 + L_2) = -\\frac{x(L_1^2 - x^2)}{L_1} \\implies 2M_B(8 + 6) = -\\frac{x(8^2 - '
              'x^2)}{8} \\implies M_B(x) = -\\frac{x(64 - x^2)}{224}$ (peaks at $x = \\frac{L_1}{\\sqrt{3}} = 4.62\\text{ m}$ with '
              "$-0.878$).<br>&bull; Load at $x'$ from $C$ in $BC$ ($0 \\le x' \\le L_2 = 6$): $M_B(x') = -\\frac{x'(L_2^2 - x'^2)}{2 L_2(L_1 + L_2)} = -\\frac{x'(36 - "
              "x'^2)}{168}$.<br>&bull; Hence ILD for $R_B$: $R_B = R_{B0} - M_B\\left(\\frac{1}{L_1} + "
              '\\frac{1}{L_2}\\right) = R_{B0} - M_B\\left(\\frac{1}{8} + \\frac{1}{6}\\right) = R_{B0} - \\frac{7}{24} M_B$. At $x = 4\\text{ m}$ ($D$): $M_B = -0.857$, $R_B = '
              '0.5 + 0.25 = +0.75$; at $B$: $+1.0$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Bending Moment & Shear Force at $D$ ($x = 4\\text{ '
              'm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>ILD for $M_D$ ($M_D = M_{D0} + M_B\\frac{a}{L_1}$):</strong> $M_D(x) = M_{D0}(x) + \\frac{M_B(x)}{2}$.<br>&bull; Over span '
              '$AB$ ($0 \\le x \\le 8$): Positive loop area $A^+ = \\int_0^8 M_{D0}\\,dx + \\frac{1}{2}\\int_0^8 '
              'M_B(x)\\,dx = \\frac{1}{2}(8)(2.0) - \\frac{1}{448}\\left[32x^2 - \\frac{x^4}{4}\\right]_0^8 = 8.0 - '
              "\\frac{1024}{448} = 8.0 - 2.286 = 5.714\\text{ m}^2$.<br>&bull; Over span $BC$ ($0 \\le x' \\le 6$): "
              "Negative loop area $A^- = \\frac{1}{2}\\int_0^6 M_B(x')\\,dx' = -\\frac{1}{336}\\left[18x'^2 - "
              "\\frac{x'^4}{4}\\right]_0^6 = -\\frac{324}{336} = -0.964\\text{ m}^2$.<br>&bull; Max positive BM at $D$ "
              '(loading $AB$ only): $M_{D,\\max}^+ = w \\cdot A^+ = 10 \\times 5.714 = +57.14\\text{ kN}\\cdot\\text{m}$.<br>&bull; '
              'Max negative BM at $D$ (loading $BC$ only): $M_{D,\\max}^- = w \\cdot A^- = 10 \\times (-0.964) = -9.64\\text{ '
              'kN}\\cdot\\text{m}$.</li>\n'
              '  <li class="sol-item-final"><strong>ILD &amp; Max Shear Force at $D$ ($V_D = V_{D0} + \\frac{M_B}{L_1}$):</strong> $V_D(x) = V_{D0}(x) + '
              '\\frac{M_B(x)}{8}$.<br>&bull; Positive loop (segment $DB$, $4 < x \\le 8$): Area$^+$ $= \\int_4^8 '
              '\\frac{8-x}{8}\\,dx - \\frac{1}{1792}\\left[32x^2 - \\frac{x^4}{4}\\right]_4^8 = 1.0 - '
              '\\frac{576}{1792} = 0.679\\text{ m} \\implies V_{D,\\max}^+ = w \\cdot A_V^+ = 10(0.679) = +6.79\\text{ kN}$.<br>&bull; Negative '
              'loop ($AD$ plus $BC$): Area$^-$ $= -1.0 - \\frac{448}{1792} - \\frac{324}{1344} = -1.491\\text{ m} '
              '\\implies V_{D,\\max}^- = w \\cdot A_V^- = 10(-1.491) = -14.91\\text{ kN}$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_{D,\\max}^+ = +57.14, '
              'M_{D,\\max}^- = -9.64\\text{ kN}\\cdot\\text{m}$; $V_{D,\\max}^+ = +6.79, V_{D,\\max}^- = -14.91\\text{ '
              'kN}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Lines for Reactions, Shear Force & BM in Girders',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_moving_loads_max_bm_derivation',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2025 Q.5 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q5b.png',
  'id': '2025-Q5b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.5 (b)',
  'question': 'A simply supported beam AB of span "L" is subjected to a "a" distance long moving udl of intensity "w". '
              'Derive condition to obtain maximum BM at a section X, at distance "x" from left support "A".',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_moving_udl_ild.png" alt="BM ILD &amp; '
              'Optimal Moving UDL Placement Criteria ($x_1/x = x_2/(L-x) = a/L$)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">BM ILD &amp; Optimal Moving UDL Placement Criteria '
              '($x_1/x = x_2/(L-x) = a/L$)</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q5b_udl_area.png" '
              'alt="Illustrative Worked Numerical Check ($L = 20\\text{ m}, a = 8\\text{ m}, x = 6\\text{ m}, w = '
              '10\\text{ kN/m}$)" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Illustrative Worked Numerical Check ($L = 20\\text{ m}, a = 8\\text{ m}, x '
              '= 6\\text{ m}, w = 10\\text{ kN/m}$)</span></div>\n'
              '<div class="sol-heading">1. Setup & Influence Line Diagram for Bending Moment at $X$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Model:</strong> Simply supported beam $AB$ of span $L$; section $X$ at distance $x$ '
              'from $A$ (and $L - x$ from $B$); moving UDL of intensity $w$ and length $a$ ($a < L$). Let $x_1$ be the '
              'portion of load to the left of $X$ and $x_2 = a - x_1$ to the right of $X$.</li>\n'
              '  <li><strong>ILD for Bending Moment $M_X$:</strong> Triangle of apex height $y_X = \\frac{x(L - '
              'x)}{L}$ at section $X$.<br>&bull; Left slope: $s_1 = \\frac{y_X}{x} = \\frac{L - x}{L}$; Right slope: '
              '$s_2 = \\frac{y_X}{L - x} = \\frac{x}{L}$.<br>&bull; ILD ordinates at load tail and head: $y_1 = (x - '
              'x_1)\\frac{L - x}{L}$ and $y_2 = (L - x - x_2)\\frac{x}{L}$.</li>\n'
              '</ul><div class="sol-heading">2. Calculus Derivation of Maximum BM Condition:</div>\n'
              '<ul class="sol-list">\n'
              "  <li><strong>Moment Expression &amp; Virtual Shift $dx'$:</strong><br>$$M_X = w \\times (\\text{Area "
              'of ILD under load}) = w\\left[\\frac{y_1 + y_X}{2} x_1 + \\frac{y_2 + y_X}{2} x_2\\right]$$<br>Shifting '
              "the load forward by infinitesimal $dx'$ ($dx_1 = -dx', dx_2 = +dx'$) adds strip $w y_2 dx'$ at the "
              "front and removes strip $w y_1 dx'$ at the tail:<br>$$dM_X = w(y_2 - y_1)\\,dx' \\implies "
              "\\frac{dM_X}{dx'} = w(y_2 - y_1) = 0 \\implies y_1 = y_2$$</li>\n"
              '  <li class="sol-item-final"><strong>Equating End Ordinates:</strong><br>$$(x - x_1)\\frac{L - x}{L} = '
              '(L - x - x_2)\\frac{x}{L} \\implies x(L - x) - x_1(L - x) = x(L - x) - x_2 x$$<br>$$x_1(L - x) = (a - '
              'x_1)x \\implies x_1 L - x_1 x = a x - x_1 x \\implies \\frac{x_1}{a} = \\frac{x}{L} \\;\\text{ or }\\; '
              '\\frac{x_1}{x} = \\frac{x_2}{L - x}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Section divides moving UDL in '
              'same ratio as it divides span: $\\frac{x_1}{a} = \\frac{x}{L}$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Case A ($a &gt; L$) vs Case B ($a &lt; L$) Complete Exam Reference:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Case A — Moving UDL Longer Than Span ($a \\ge L$):</strong> Maximum BM at section $x$ '
              'occurs when UDL covers the full span: $M_{X,\\max} = w\\left(\\frac{1}{2} \\cdot L \\cdot '
              '\\frac{x(L-x)}{L}\\right) = \\frac{w x (L - x)}{2}$; absolute max at midspan $M_{\\text{abs,max}} = '
              '\\frac{wL^2}{8}$.</li>\n'
              '  <li><strong>Case B — Moving UDL Shorter Than Span ($a &lt; L$):</strong> Section divides UDL in span '
              'ratio ($\\frac{x_1}{x} = \\frac{x_2}{L - x} = \\frac{a}{L}$), yielding $M_{X,\\max} = '
              '\\frac{wax(L-x)(2L-a)}{2L^2}$; absolute max when centered about midspan: $M_{\\text{abs,max}} = '
              '\\frac{wa}{8}(2L - a)$.</li>\n'
              '</ul>',
  'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
  'type': 'Derivation',
  'unit': 4,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.6 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q6a.png',
  'id': '2025-Q6a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.6 (a)',
  'question': 'A three-hinged parabolic arch of span 20 m and rise 5 m carries a uniformly varying loading whose '
              'intensity from 15 kN/m at each abutment to zero at the crown. Find the reactions at the supports and '
              'maximum bending moment and section it occurs.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Arch Geometry, UVL Load & Support Reactions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Arch Profile:</strong> Span $L = 20\\text{ m}$, central rise $r = 5\\text{ m}$.<br>$$y = '
              '\\frac{4r}{L^2} x(L - x) = \\frac{4(5)}{(20)^2} x(20 - x) = \\frac{x(20 - x)}{20} = x - '
              '\\frac{x^2}{20}$$</li>\n'
              '  <li><strong>Uniformly Varying Load (UVL):</strong> Intensity varies linearly from $w_0 = 15\\text{ kN/m}$ '
              'at abutments $A$ and $B$ to $0$ at crown $C$ ($x = \\frac{L}{2} = 10\\text{ m}$), so $w(x) = w_0\\left(1 - '
              '\\frac{x}{L/2}\\right) = 15\\left(1 - \\frac{x}{10}\\right) = 15 - 1.5x$ on $0 \\le x \\le 10\\text{ m}$.<br>&bull; Total load on each half: '
              '$W_{\\text{half}} = \\frac{1}{2}\\left(\\frac{L}{2}\\right)w_0 = \\frac{1}{2}(10)(15) = 75.0\\text{ kN}$, acting at $\\bar{x} = \\frac{1}{3}\\left(\\frac{L}{2}\\right) = \\frac{10}{3} = 3.333\\text{ '
              'm}$ from each abutment.<br>&bull; By symmetry, vertical reactions: $V_A = V_B = W_{\\text{half}} = 75.0\\text{ kN}$ '
              '(upwards).</li>\n'
              '  <li><strong>Horizontal Thrust ($H$):</strong> Taking moment about crown hinge $C$ ($M_C = '
              '0$):<br>$$V_A\\left(\\frac{L}{2}\\right) - W_{\\text{half}}\\left(\\frac{L}{2} - \\bar{x}\\right) - H r = 0$$<br>$$V_A(10) - W_{\\text{half}}\\left(10 - \\frac{10}{3}\\right) - H(5) = 0 \\implies 75(10) - '
              '75\\left(\\frac{20}{3}\\right) - 5H = 0$$<br>$$750 - 500 = 5H \\implies H = \\frac{250}{5} = '
              '50.0\\text{ kN}$$</li>\n'
              '</ul><div class="sol-heading">2. Bending Moment Equation & Maximum Bending Moment Section:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Moment Expression on Left Half ($0 \\le x \\le 10\\text{ m}$):</strong><br>&bull; Load on '
              '$[0, x]$ decomposes into rectangle $w(x) \\cdot x$ and triangle $\\frac{1}{2}[w_0 - '
              'w(x)]x$:<br>$$M_{\\text{load}}(x) = w(x)\\cdot x\\left(\\frac{x}{2}\\right) + \\frac{1}{2}[w_0 - w(x)]x\\left(\\frac{2x}{3}\\right) = (15 - 1.5x)x\\left(\\frac{x}{2}\\right) + '
              '\\frac{1}{2}(1.5x)x\\left(\\frac{2x}{3}\\right) = 7.5x^2 - 0.75x^3 + 0.5x^3 = 7.5x^2 - '
              '0.25x^3$$<br>&bull; Net Arch Bending Moment:<br>$$M(x) = V_A x - M_{\\text{load}}(x) - H y = 75x - '
              '(7.5x^2 - 0.25x^3) - 50\\left(x - \\frac{x^2}{20}\\right) = 25x - 5x^2 + 0.25x^3$$</li>\n'
              '  <li class="sol-item-final"><strong>Critical Section &amp; Maximum BM ($\\frac{dM}{dx} = '
              '0$):</strong><br>$$\\frac{dM}{dx} = 25 - 10x + 0.75x^2 = 0 \\implies 3x^2 - 40x + 100 = 0 \\implies (3x '
              '- 10)(x - 10) = 0$$<br>&bull; Critical section lies at $x = \\frac{10}{3} = 3.333\\text{ m}$ from each '
              'support ($A$ and $B$).<br>$$M_{\\max} = 25\\left(\\frac{10}{3}\\right) - '
              '5\\left(\\frac{10}{3}\\right)^2 + 0.25\\left(\\frac{10}{3}\\right)^3 = 83.333 - 55.556 + 9.259 = '
              '+37.04\\text{ kN}\\cdot\\text{m (sagging)}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = V_B = 75.0\\text{ kN}, H '
              '= 50.0\\text{ kN}$; Max BM $= +37.04\\text{ kN}\\cdot\\text{m}$ at $x = 3.33\\text{ m}$ from '
              'ends</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.6 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q6b.png',
  'id': '2025-Q6b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.6 (b)',
  'question': 'A three-hinged parabolic arch has span of 40 metres and a rise of 8 metres. Draw the ILD for (i) '
              'Horizontal thrust (ii) B.M. at a section 15 m from the left end (iii) Normal thrust at above section '
              '(iv) Radial shear at above section.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_arch_ild_concept.png" '
              'alt="Three-Hinged Parabolic Arch Geometry &amp; Influence Lines for H, Mx, Normal Thrust &amp; Radial '
              'Shear" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Three-Hinged '
              'Parabolic Arch Geometry &amp; Influence Lines for H, Mx, Normal Thrust &amp; Radial Shear</span></div>\n'
              '<div class="sol-heading">1. Arch Profile & Section Geometry at $x = 15\\text{ m}$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Parabolic Arch Geometry:</strong> Span $L = 40\\text{ m}$, rise $r = 8\\text{ m}$.<br>$$y '
              '= \\frac{4r}{L^2} x(L - x) = \\frac{4(8)}{(40)^2} x(40 - x) = \\frac{x(40 - x)}{50}$$</li>\n'
              '  <li><strong>Section Parameters ($x = 15\\text{ m}$ from $A$):</strong><br>&bull; Vertical height: '
              '$y_D = \\frac{4r}{L^2} x(L - x) = \\frac{15(25)}{50} = 7.50\\text{ m}$.<br>&bull; Slope: $\\tan\\theta = \\frac{4r}{L^2}(L - 2x) = \\frac{40 - 2(15)}{50} = '
              '0.20 \\implies \\theta = 11.31^\\circ$ ($\\cos\\theta = 0.9806, \\sin\\theta = 0.1961$).</li>\n'
              '</ul><div class="sol-heading">2. Influence Line Diagrams (Unit Load at $z$ from $A$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) ILD for Horizontal Thrust ($H = \\frac{M_{0,C}}{r}$):</strong> $H = \\frac{z}{2r} = \\frac{z}{16}$ ($0 \\le z \\le '
              '20\\text{ m}$) and $H = \\frac{L - z}{2r} = \\frac{40 - z}{16}$ ($20 \\le z \\le 40\\text{ m}$). Peak at crown $z = 20\\text{ '
              'm}$ is $H_{\\max} = \\frac{L}{4r} = \\frac{40}{32} = 1.25$; at $z = 15\\text{ m}$: $H = \\frac{15}{16} = 0.9375$.</li>\n'
              '  <li><strong>(ii) ILD for Bending Moment ($M_{15} = M_{0,15} - H \\cdot y_D$):</strong><br>&bull; At '
              '$z = x = 15\\text{ m}$: $M_{15} = \\frac{x(L - x)}{L} - H y_D = \\frac{15(25)}{40} - 0.9375(7.50) = 9.375 - 7.031 = +2.344\\text{ m}$ '
              '(max positive).<br>&bull; At crown $z = 20\\text{ m}$: $M_{15} = x\\frac{L - z}{L} - H_{\\max} y_D = 15(0.5) - 1.25(7.50) = 7.50 - 9.375 = '
              '-1.875\\text{ m}$ (max negative). Zero at $z = 17.78\\text{ m}$.</li>\n'
              '  <li><strong>(iii) ILD for Normal Thrust ($N_{15} = H\\cos\\theta + V_{15}\\sin\\theta = 0.9806 H + 0.1961 V_{15}$):</strong><br>&bull; At '
              '$z = 15^-\\text{ m}$ ($V_{15} = -\\frac{z}{L} = -0.375$): $+0.846$; at $z = 15^+\\text{ m}$ ($V_{15} = \\frac{L-z}{L} = +0.625$): '
              '$+1.042$; at crown $z = 20\\text{ m}$ ($V_{15} = +0.50$): $+1.324$ (max).</li>\n'
              '  <li class="sol-item-final"><strong>(iv) ILD for Radial Shear ($S_{15} = V_{15}\\cos\\theta - H\\sin\\theta = 0.9806 V_{15} - 0.1961 '
              'H$):</strong><br>&bull; At $z = 15^-\\text{ m}$: $-0.552$; jumps at $z = 15^+\\text{ m}$ to $+0.429$; '
              'at crown $z = 20\\text{ m}$: $+0.245$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H_{\\max} = 1.25$; $M_{15} = '
              '+2.344 / -1.875\\text{ m}$; $N_{\\max} = 1.324$; $S_{15} = -0.552 / +0.429$</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_general_cable_theorem_behavior',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.7 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q7a.png',
  'id': '2025-Q7a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.7 (a)',
  'question': 'Write notes on General cable Theorem.',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. General Cable Theorem Statement:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Theorem Statement (S. Ramamrutham):</strong> At any section $x$ of a flexible cable '
              'suspended between two supports and subjected to vertical loads, the product of the horizontal component '
              'of cable tension ($H$) and the vertical dip ($y$) measured from the chord joining the supports equals '
              'the bending moment ($M_x$) at the corresponding section of a simply supported imaginary beam of the '
              'same span carrying the identical vertical load system:<br>$$H \\cdot y = M_x \\quad \\iff \\quad y = '
              '\\frac{M_x}{H}$$</li>\n'
              '</ul><div class="sol-heading">2. Mathematical Proof & Engineering Significance:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Proof by Equilibrium:</strong> Consider the free body of the cable from left support $A$ '
              '(origin) to section $(x, y)$. Because a perfectly flexible cable cannot resist bending moment '
              '($M_{\\text{cable}} = 0$ everywhere), taking moments about $(x, y)$ gives:<br>$$V_A \\cdot x - '
              '\\sum_{x_i < x} W_i(x - x_i) - H \\cdot y = 0$$<br>Here $V_A x - \\sum W_i(x - x_i) = M_x$ (the simply '
              'supported beam bending moment at $x$), directly yielding $H \\cdot y = M_x$.</li>\n'
              '  <li class="sol-item-final"><strong>Physical Significance:</strong> A suspended cable automatically '
              'takes the inverted funicular shape of the simply supported bending moment diagram (e.g., parabolic '
              'under uniform load, polygonal under point loads), allowing direct evaluation of cable dips and '
              'horizontal thrust.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$H \\cdot y = M_x$ (Cable dip is inversely proportional to $H$ and proportional '
              'to simple beam $M_x$)</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Full Differential-Equation Proof (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Equilibrium of Infinitesimal Cable Element $dx$:</strong> With zero flexural rigidity '
              '($EI = 0$), cable force is pure tangential tension $T$ at angle $\\theta$ ($\\tan\\theta = '
              '\\frac{dy}{dx}$, $y$ downward below support chord):<br>&bull; Horizontal equilibrium: '
              '$\\frac{d}{dx}(T\\cos\\theta) = 0 \\implies T\\cos\\theta = H = \\text{constant}$.<br>&bull; Vertical '
              'equilibrium: $\\frac{d}{dx}(T\\sin\\theta) = -w(x) \\implies '
              '\\frac{d}{dx}\\left(H\\frac{dy}{dx}\\right) = H\\frac{d^2y}{dx^2} = -w(x)$.</li>\n'
              '  <li><strong>Double Integration &amp; Boundary Conditions:</strong> Comparing $H\\frac{d^2y}{dx^2} = '
              '-w(x)$ with beam bending $\\frac{d^2\\mu_x}{dx^2} = -w(x)$ gives $H\\cdot y(x) = \\mu_x + C_1 x + C_2$. '
              'Applying $y = 0, \\mu = 0$ at $x = 0$ and $x = L$ yields $C_1 = C_2 = 0 \\implies H \\cdot y = \\mu_x$ '
              '(Proved).</li>\n'
              '  <li><strong>Catenary Note (Self-Weight $w_0$ per Unit Arc Length):</strong> When load acts along '
              'curve arc $ds$ instead of horizontal projection $dx$, the profile is a catenary $y = '
              'c\\cosh\\!\\left(\\frac{x}{c}\\right) - c$ with $c = \\frac{H}{w_0}$.</li>\n'
              '</ul>',
  'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.7 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q7b.png',
  'id': '2025-Q7b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.7 (b)',
  'question': 'The three hinged stiffening girder of a suspension bridge of 100m span is subjected to udl over left '
              'half span of intensity 3 kN/m. Determine BM and SF in the section at distance 25m from left. Also '
              'determine tension in cable and suspenders. The central dip is 10m.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q7b_girder.png" alt="Elevation '
              '&amp; Loading of 100 m Span Three-Hinged Stiffening Girder — Dec 2025 Q.7(b)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Elevation &amp; Loading of 100 m Span Three-Hinged '
              'Stiffening Girder — Dec 2025 Q.7(b)</span></div>\n'
              '<div class="sol-heading">1. Cable Horizontal Thrust & Suspender Pull:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Bridge Data:</strong> Span $L = 100\\text{ m}$, central dip $h = 10\\text{ m}$, '
              'three-hinged stiffening girder carrying UDL $w = 3\\text{ kN/m}$ on left half ($0 \\le x \\le 50\\text{ '
              'm}$).</li>\n'
              '  <li><strong>Simple Beam Reactions &amp; Crown Moment:</strong><br>$$V_{0,A} = \\frac{w(L/2)(3L/4)}{L} = \\frac{3(50)(75)}{100} '
              '= 112.5\\text{ kN}, \\qquad V_{0,B} = \\frac{w L}{2} - V_{0,A} = 150 - 112.5 = 37.5\\text{ kN}$$<br>$$M_{0,C} = V_{0,A}\\left(\\frac{L}{2}\\right) - w\\left(\\frac{L}{2}\\right)\\left(\\frac{L}{4}\\right) = V_{0,A}(50) - '
              '3(50)(25) = 5625 - 3750 = 1875.0\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '  <li><strong>Horizontal Thrust ($H$) &amp; Upward Suspender Load ($q$):</strong><br>$$H = '
              '\\frac{M_{0,C}}{h} = \\frac{1875}{10} = 187.5\\text{ kN}, \\qquad q = \\frac{8 H h}{L^2} = '
              '\\frac{8(187.5)(10)}{(100)^2} = 1.50\\text{ kN/m}$$</li>\n'
              '</ul><div class="sol-heading">2. Bending Moment, Shear Force at $x = 25\\text{ m}$ & Cable '
              'Tension:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Bending Moment at $x = 25\\text{ m}$:</strong><br>&bull; Simple beam moment: $M_0(x) = V_{0,A} x - \\frac{w x^2}{2} = '
              '112.5(25) - \\frac{3(25)^2}{2} = 2812.5 - 937.5 = 1875.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Cable '
              'dip: $y_{25} = \\frac{4h}{L^2} x(L - x) = \\frac{4(10)}{(100)^2}(25)(75) = 7.50\\text{ m}$.<br>&bull; Net Girder BM: $M_{25} = M_0 '
              '- H y_{25} = 1875.0 - 187.5(7.50) = 1875.0 - 1406.25 = +468.75\\text{ kN}\\cdot\\text{m}$ '
              '(sagging).</li>\n'
              '  <li><strong>Shear Force at $x = 25\\text{ m}$:</strong><br>&bull; Net downward load on left half $= w '
              '- q = 3.0 - 1.50 = 1.50\\text{ kN/m}$; net upward load on right half $= q = 1.50\\text{ kN/m}$.<br>&bull; '
              'Girder reaction at $A$: $V_A = V_{0,A} - \\frac{q L}{2} = 112.5 - 1.50(50) = 37.5\\text{ kN}$ '
              '(upward).<br>&bull; At $x = 25\\text{ m}$: $V_0(x) = V_{0,A} - w x = 112.5 - 3(25) = 37.5\\text{ kN}$; $\\tan\\theta_{25} '
              '= \\frac{4h}{L^2}(L - 2x) = \\frac{4(10)}{(100)^2}(100 - 50) = 0.20$.<br>$$V_{25} = V_0 - H \\tan\\theta_{25} = 37.5 - '
              '187.5(0.20) = 37.5 - 37.5 = 0.0\\text{ kN}$$<br><em>(Check via net girder load: $V_A - 1.50(25) = 37.5 '
              '- 37.5 = 0.0\\text{ kN}$, confirming peak girder BM at $x = 25\\text{ m}$.)</em></li>\n'
              '  <li class="sol-item-final"><strong>Maximum Tension in Cable &amp; Suspender '
              'Pull:</strong><br>$$T_{\\max} = H\\sqrt{1 + 16\\left(\\frac{h}{L}\\right)^2} = 187.5\\sqrt{1 + '
              '16(0.1)^2} = 187.5\\sqrt{1.16} = 201.94\\text{ kN}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H = 187.5\\text{ kN}, q = '
              '1.50\\text{ kN/m}, T_{\\max} = 201.94\\text{ kN}$; At $25\\text{ m}$: $M = +468.75\\text{ '
              'kN}\\cdot\\text{m}, V = 0\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_cable_supports_different_levels',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.8 (a))',
  'figure_image': '/images/sa-1/snippets/2025-Q8a.png',
  'id': '2025-Q8a',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.8 (a)',
  'question': 'A cable is suspended at ends A and B at different level, carrying udl 2 kN/m over its full span. The '
              'horizontal and vertical distances between A and lower support B are 20m and 3m. The vertical distance '
              'between bottom point C of cable and B is 2m. Calculate maximum force in cable and angle of cable at '
              'ends.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Geometry & Lowest Point Location for Unequal Supports:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Data:</strong> Span $L = 20\\text{ m}$, vertical level difference $h_A - h_B = '
              '3\\text{ m}$ ($A$ higher than $B$), lowest point $C$ is $h_2 = 2\\text{ m}$ below lower support $B$ '
              '$\\implies h_1 = 2 + 3 = 5\\text{ m}$ below higher support $A$. UDL $w = 2\\text{ kN/m}$.</li>\n'
              '  <li><strong>Horizontal Distances $l_1, l_2$ to Low Point $C$:</strong><br>$$l_1 = \\frac{L '
              '\\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{20 \\sqrt{5}}{\\sqrt{5} + \\sqrt{2}} = '
              '\\frac{20(2.2361)}{2.2361 + 1.4142} = \\frac{44.7214}{3.6503} = 12.251\\text{ m from } A$$<br>$$l_2 = '
              '20 - 12.251 = 7.749\\text{ m from } B$$</li>\n'
              '</ul><div class="sol-heading">2. Cable Tensions & Support Angles:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Horizontal Tension ($H$):</strong><br>$$H = \\frac{w l_1^2}{2 h_1} = '
              '\\frac{2(12.251)^2}{2(5)} = \\frac{300.18}{10} = 30.02\\text{ kN}$$<br>(Check from $B$: $H = '
              '\\frac{2(7.749)^2}{2(2)} = 30.02\\text{ kN}$.)</li>\n'
              '  <li><strong>Vertical Reactions &amp; Maximum Tension ($T_{\\max}$ at higher support '
              '$A$):</strong><br>&bull; $V_A = w l_1 = 2(12.251) = 24.50\\text{ kN}$, $V_B = w l_2 = 2(7.749) = '
              '15.50\\text{ kN}$.<br>$$T_{\\max} = \\sqrt{H^2 + V_A^2} = \\sqrt{(30.02)^2 + (24.50)^2} = \\sqrt{901.2 '
              '+ 600.25} = 38.75\\text{ kN}$$</li>\n'
              '  <li class="sol-item-final"><strong>Cable Inclinations at Supports:</strong><br>&bull; At $A$: '
              '$\\theta_A = \\tan^{-1}\\left(\\frac{V_A}{H}\\right) = \\tan^{-1}\\left(\\frac{24.50}{30.02}\\right) = '
              '39.22^\\circ$.<br>&bull; At $B$: $\\theta_B = \\tan^{-1}\\left(\\frac{V_B}{H}\\right) = '
              '\\tan^{-1}\\left(\\frac{15.50}{30.02}\\right) = 27.31^\\circ$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$T_{\\max} = 38.75\\text{ kN}$; '
              '$\\theta_A = 39.22^\\circ, \\theta_B = 27.31^\\circ$</span></li>\n'
              '</ul>',
  'topic': 'Cables Supported at Different Elevations',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_pulley_saddle_anchor_cables',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2025 Q.8 (b))',
  'figure_image': '/images/sa-1/snippets/2025-Q8b.png',
  'id': '2025-Q8b',
  'marks': 6,
  'pi': '1.1.1',
  'q_no': 'Q.8 (b)',
  'question': 'Write notes on any two: i. Pully and Saddle in suspension bridge ii. Lack of fit and support movement '
              'iii. Temparature stresses in cables',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_pulley_vs_saddle.png" alt="Force '
              'Equilibrium at Tower Top — (a) Guide Pulley vs (b) Roller-Mounted Saddle" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Force Equilibrium at Tower Top — (a) Guide Pulley vs '
              '(b) Roller-Mounted Saddle</span></div>\n'
              '<div class="sol-heading">1. (i) Pulley and Saddle Supports in Suspension Bridges:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Guide Pulley Support:</strong> Cable runs over a frictionless pulley at the tower top, '
              'keeping cable tension equal on both sides ($T_1 = T_2 = T$).<br>&bull; Vertical load on tower: '
              '$V_{\\text{pier}} = T(\\sin\\theta_1 + \\sin\\theta_2)$.<br>&bull; Unbalanced horizontal thrust on '
              'tower top: $H_{\\text{pier}} = T(\\cos\\theta_1 - \\cos\\theta_2) \\ne 0$ when $\\theta_1 \\ne '
              '\\theta_2$, inducing severe bending moment in the pier.</li>\n'
              '  <li><strong>Saddle on Rollers Support:</strong> Cable is clamped to a saddle resting on frictionless '
              'steel rollers, allowing horizontal displacement until horizontal tensions balance ($H_1 = H_2 = '
              'H$).<br>&bull; Anchor cable tension adjusts: $T_2 = H\\sec\\theta_2$.<br>&bull; Net horizontal thrust '
              'on tower $H_{\\text{pier}} = 0$ (zero bending), transmitting pure axial compression $V_{\\text{pier}} = '
              'H(\\tan\\theta_1 + \\tan\\theta_2)$.</li>\n'
              '</ul><div class="sol-heading">2. (ii) Lack of Fit / Support Movement & (iii) Temperature Stresses in '
              'Cables:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(ii) Lack of Fit &amp; Support Sinking:</strong> Fabrication error $\\Delta L$ in a '
              'redundant truss member or support settlement $\\delta_s$ induces self-equilibrating locked-in forces '
              'without external loads, obtained via compatibility:<br>$$X = -\\frac{\\sum k \\cdot \\Delta L}{\\sum '
              '\\frac{k^2 L}{AE}} \\quad \\text{or} \\quad \\sum \\frac{P k L}{AE} + X\\sum \\frac{k^2 L}{AE} = '
              '\\delta_s$$</li>\n'
              '  <li class="sol-item-final"><strong>(iii) Temperature Stresses in Cables:</strong> Temperature rise '
              '$\\Delta T$ elongates cable length $\\Delta S = \\alpha\\Delta T S$. Differentiating $S = L + \\frac{8 '
              'h^2}{3 L}$ gives central dip increase $\\Delta h = \\frac{3 L}{16 h}\\alpha\\Delta T S$ and '
              'corresponding horizontal tension drop $\\Delta H = -H\\frac{\\Delta h}{h}$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Roller '
              'saddle gives $H_{\\text{pier}} = 0$; Temp rise increases dip $\\Delta h$ and reduces $H$</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Pulley vs Roller Saddle Comparison Table (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Side-by-Side Tower Action Summary:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Criterion</th><th>(a) Frictionless Guide Pulley</th><th>(b) Roller-Mounted '
              'Saddle</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Cable Tension Relation</td><td>$T_1 = T_2 = T$ (equal '
              'magnitude)</td><td>$T_1\\cos\\theta_1 = T_2\\cos\\theta_2 = H$ (equal horizontal pull)</td></tr>\n'
              '        <tr><td>Vertical Load on Tower ($V$)</td><td>$T(\\sin\\theta_1 + '
              '\\sin\\theta_2)$</td><td>$H(\\tan\\theta_1 + \\tan\\theta_2)$</td></tr>\n'
              '        <tr><td>Horizontal Force on Tower ($P_H$)</td><td>$T(\\cos\\theta_1 - \\cos\\theta_2) \\ne 0$ '
              '(induces bending)</td><td>$P_H = 0$ (zero bending / overturning moment)</td></tr>\n'
              '        <tr><td>Engineering Use</td><td>Short footbridges or symmetric $\\theta_1 = '
              '\\theta_2$</td><td>Standard for major suspension bridges</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': 'Pulley and Saddle Supports for Suspension Bridge Towers',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2025'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_static_kinematic_indeterminacy',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2024 Q.1 (a))',
  'figure_image': '/images/sa-1/snippets/2024-Q1a.png',
  'id': '2024-Q1a',
  'marks': 6,
  'pi': '1.1.1',
  'q_no': 'Q.1 (a)',
  'question': 'Determine degree of static indeterminacy and kinematics indeterminacy of structures shown in Figure-1: '
              '(a) Two-story portal frame with hinged and fixed base, (b) Pin-jointed plane truss with X-bracing, (c) '
              'Multi-span beam with hinge, rollers, and fixed end.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Governing Equations (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Plane Frame Formulas:</strong> Total static indeterminacy $D_s = D_{se} + D_{si} = (r - '
              '3) + (3C - R_r) = 3m + r - 3j - R_r$. Kinematic indeterminacy neglecting axial deformation: $D_k = 3j - '
              'r - m + R_r$; considering axial deformation: $D_k = 3j - r + R_r$.</li>\n'
              '  <li><strong>Plane Truss Formulas:</strong> $D_s = D_{se} + D_{si} = (r - 3) + (m - (2j - 3)) = m + r '
              '- 2j$. Kinematic indeterminacy: $D_k = 2j - r$.</li>\n'
              '</ul><div class="sol-heading">2. Static ($D_s$) & Kinematic ($D_k$) Indeterminacy Evaluation:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Two-Story Portal Frame (Hinged Base $A$, Fixed Base $B$):</strong><br>&bull; '
              'Reactions: Left hinged base ($r_A = 2$), right fixed base ($r_B = 3$) $\\implies r = 2 + 3 = '
              '5$.<br>&bull; Members &amp; Joints: $m = 6$ (4 columns + 2 beams), $j = 6$ (2 base + 4 upper rigid '
              'joints), closed loops $C = 1$, internal hinges $R_r = 0$.<br>&bull; External indeterminacy: $D_{se} = r '
              '- 3 = 5 - 3 = 2$. Internal indeterminacy: $D_{si} = 3C = 3(1) = 3$.<br>&bull; Total $D_s = 2 + 3 = 5$ '
              '(Formula check: $3(6) + 5 - 3(6) = 5$).<br>&bull; Inextensible $D_k = 3j - r - m = 3(6) - 5 - 6 = 7$ (1 '
              'rotation at hinged base + 4 upper joint rotations + 2 horizontal story sways). Extensible $D_k = 3(6) - '
              '5 = 13$.</li>\n'
              '  <li><strong>Figure 1(b) Pin-Jointed Plane Truss with Left X-Braced Bay:</strong><br>&bull; Joints: 3 '
              'top chord + 3 bottom chord $\\implies j = 6$.<br>&bull; Members: 2 top + 2 bottom + 3 verticals + 2 '
              'crossing diagonals in left bay + 1 diagonal in right bay $\\implies m = 10$ (crossing diagonals have no '
              'central joint).<br>&bull; Reactions: Left pin ($r_L = 2$) + right roller ($r_R = 1$) $\\implies r = '
              '3$.<br>&bull; $D_{se} = 3 - 3 = 0$; $D_{si} = m + 3 - 2j = 10 + 3 - 12 = 1 \\implies D_s = '
              '1$.<br>&bull; Kinematic indeterminacy: $D_k = 2j - r = 2(6) - 3 = 9$ (2 translational DOFs at each '
              'unrestrained pin, 1 horizontal translation at roller).</li>\n'
              '  <li class="sol-item-final"><strong>Figure 1(c) Continuous Beam (Hinge + Two Rollers + Fixed '
              'End):</strong><br>&bull; Supports: Left hinge ($2$) + two interior rollers ($1 + 1$) + right fixed end '
              '($3$) $\\implies r = 7$, zero internal hinges ($R_r = 0$).<br>&bull; General 2D $D_s = r - 3 = 7 - 3 = '
              '4$ (for purely vertical/flexural loading where horizontal restraint is inactive, $r_v = 5$ '
              'vertical/moment unknowns vs 2 equations $\\implies D_s = 5 - 2 = 3$).<br>&bull; Inextensible $D_k = 3$ '
              '(rotations $\\theta_A, \\theta_B, \\theta_C$ at hinge and two interior rollers; fixed end $\\theta_D = '
              '0$). Extensible $D_k = 3(4) - 7 = 5$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">(a) $D_s = 5, D_k = 7$; (b) $D_s '
              '= 1, D_k = 9$; (c) $D_s = 4$ (flexural $3$), $D_k = 3$</span></li>\n'
              '</ul>',
  'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
  'type': 'Theory',
  'unit': 1,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2024 Q.1 (b))',
  'figure_image': '/images/sa-1/snippets/2024-Q1b.png',
  'id': '2024-Q1b',
  'marks': 8,
  'pi': '1.2.1',
  'q_no': 'Q.1 (b)',
  'question': 'Determine the forces in the members of the truss shown in Figure-02. The cross-sectional area of '
              'members are same.',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_truss_pk_concept.png" '
              'alt="Decomposition of Indeterminate Truss into Primary P-System &amp; Unit Redundant K-System" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Decomposition of '
              'Indeterminate Truss into Primary P-System &amp; Unit Redundant K-System</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q1b_truss_forces.png" alt="Final '
              'Solved Member Forces for X-Braced Truss ABCDE — Nov 2024 Q.1(b)" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Final Solved Member Forces for X-Braced Truss ABCDE — Nov 2024 '
              'Q.1(b)</span></div>\n'
              '<div class="sol-heading">1. Static Indeterminacy, Geometry & Primary Truss ($P$-Forces):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Geometry &amp; Static Indeterminacy (Figure-02):</strong> Bottom chord '
              '$A\\text{–}B\\text{–}C$ ($AB = 4\\text{ m}, BC = 4\\text{ m}$), top chord $D\\text{–}E$ ($DE = 4\\text{ '
              'm}$, height $h = 3\\text{ m}$).<br>&bull; Joints $j = 5$ ($A, B, C, D, E$), members $m = 8$ ($AB, BC, '
              'DE, AD, BE, AE, BD, EC$), reactions $r = 3$ ($A$ hinged, $C$ roller).<br>&bull; $D_s = m + r - 2j = 8 + '
              '3 - 2(5) = 1$ (internally indeterminate to 1st degree).<br>&bull; Inclined members $AE, BD, EC$: $L = '
              '\\sqrt{4^2 + 3^2} = 5\\text{ m}$, $\\sin\\theta = \\frac{3}{5} = 0.6$, $\\cos\\theta = \\frac{4}{5} = '
              '0.8$.</li>\n'
              '  <li><strong>Support Reactions for $W = 20\\text{ kN}$ Downward Load at $E$ ($x_E = 4\\text{ m}$, span $L = 8\\text{ m}$):</strong><br>&bull; $\\sum M_A '
              '= 0 \\implies R_C L = W x_E \\implies R_C(8) = 20(4) \\implies R_C = 10.0\\text{ kN}\\;(\\uparrow)$, $R_A = W - R_C = 20 - 10 = '
              '10.0\\text{ kN}\\;(\\uparrow)$, $H_A = 0$.</li>\n'
              '  <li><strong>Select Redundant &amp; Solve Primary Truss ($P$-Forces, cutting diagonal $BD$, Tension '
              '$+$):</strong><br>&bull; Joint $C$ ($\\sum F_y = 0, \\sum F_x = 0$): $P_{EC}\\sin\\theta + R_C = 0 \\implies P_{EC}(0.6) + 10 = 0 \\implies '
              'P_{EC} = -16.667\\text{ kN}$; $P_{BC} + P_{EC}\\cos\\theta = 0 \\implies P_{BC} + P_{EC}(0.8) = 0 \\implies P_{BC} = +13.333\\text{ '
              'kN}$.<br>&bull; Joint $D$: $P_{DE}, P_{AD}$ meet at $90^\\circ$ with no load ($BD$ cut) $\\implies '
              'P_{DE} = 0, P_{AD} = 0$.<br>&bull; Joint $B$: $P_{BE} = 0$, $P_{AB} = P_{BC} = +13.333\\text{ '
              'kN}$.<br>&bull; Joint $A$: $P_{AE}\\sin\\theta + R_A = 0 \\implies P_{AE}(0.6) + 10 = 0 \\implies P_{AE} = -16.667\\text{ kN}$ (check $\\sum '
              'F_x = +13.333 - 16.667(0.8) = 0$).</li>\n'
              '</ul><div class="sol-heading">2. Unit Load Analysis ($k$-Forces) & Tabular Summation ($AE = '
              '\\text{Const.}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Apply Unit Tensile Force $X = +1$ Along Cut Diagonal $BD$:</strong> Only panel $ABED$ '
              'carries self-equilibrating forces:<br>&bull; $k_{BD} = +1.0$ (unit tension between $B$ and '
              '$D$).<br>&bull; Joint $D$: $k_{AD} + k_{BD}\\sin\\theta = 0 \\implies k_{AD} + 1(0.6) = 0 \\implies k_{AD} = -0.6$; $k_{DE} + k_{BD}\\cos\\theta = 0 \\implies k_{DE} + 1(0.8) = 0 '
              '\\implies k_{DE} = -0.8$.<br>&bull; Joint $E$: $\\sum F_x = 0 \\implies -k_{DE} - k_{AE}\\cos\\theta = 0 '
              '\\implies k_{AE} = +1.0$; $\\sum F_y = 0 \\implies k_{BE} + k_{AE}\\sin\\theta = 0 \\implies k_{BE} = '
              '-0.6$.<br>&bull; Joint $B$: $k_{AB} = -k_{BD}\\cos\\theta = -0.8$, $k_{BC} = k_{EC} = 0$.</li>\n'
              '  <li><strong>Member Compatibility Table ($F = P + k X$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Member</th><th>Length $L$ (m)</th><th>$P$ (kN)</th><th>$k$</th><th>$P k '
              'L$</th><th>$k^2 L$</th><th>Final Force $F$ (kN)</th></tr></thead>\n'
              '      <tbody>\n'
              '        '
              '<tr><td>$AB$</td><td>$4$</td><td>$+13.333$</td><td>$-0.8$</td><td>$-42.667$</td><td>$2.56$</td><td>$+7.50$ '
              '(T)</td></tr>\n'
              '        <tr><td>$BC$</td><td>$4$</td><td>$+13.333$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$+13.33$ '
              '(T)</td></tr>\n'
              '        <tr><td>$DE$</td><td>$4$</td><td>$0$</td><td>$-0.8$</td><td>$0$</td><td>$2.56$</td><td>$-5.83$ '
              '(C)</td></tr>\n'
              '        <tr><td>$AD$</td><td>$3$</td><td>$0$</td><td>$-0.6$</td><td>$0$</td><td>$1.08$</td><td>$-4.38$ '
              '(C)</td></tr>\n'
              '        <tr><td>$BE$</td><td>$3$</td><td>$0$</td><td>$-0.6$</td><td>$0$</td><td>$1.08$</td><td>$-4.38$ '
              '(C)</td></tr>\n'
              '        '
              '<tr><td>$AE$</td><td>$5$</td><td>$-16.667$</td><td>$+1.0$</td><td>$-83.333$</td><td>$5.00$</td><td>$-9.38$ '
              '(C)</td></tr>\n'
              '        <tr><td>$EC$</td><td>$5$</td><td>$-16.667$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$-16.67$ '
              '(C)</td></tr>\n'
              '        <tr><td>$BD$</td><td>$5$</td><td>$0$</td><td>$+1.0$</td><td>$0$</td><td>$5.00$</td><td>$+7.29$ '
              '(T)</td></tr>\n'
              '        '
              '<tr><td><strong>Sum</strong></td><td>—</td><td>—</td><td>—</td><td><strong>$-126.000$</strong></td><td><strong>$17.28$</strong></td><td>—</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Compatibility Equation ($\\sum \\frac{P k L}{AE} + X \\sum '
              '\\frac{k^2 L}{AE} = 0$):</strong><br>$$X = F_{BD} = -\\frac{\\sum P k L}{\\sum k^2 L} = '
              '-\\frac{-126.000}{17.28} = +7.292\\text{ kN (Tension)}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$F_{BD} = +7.29\\text{ kN (T)}, '
              'F_{AB} = +7.50\\text{ kN (T)}, F_{BC} = +13.33\\text{ kN (T)}, F_{DE} = -5.83\\text{ kN (C)}, F_{AD} = '
              'F_{BE} = -4.38\\text{ kN (C)}, F_{AE} = -9.38\\text{ kN (C)}, F_{EC} = -16.67\\text{ kN '
              '(C)}$</span></li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2024 Q.1 (b) OR)',
  'figure_image': '/images/sa-1/snippets/2024-Q1b_OR.png',
  'id': '2024-Q1b_OR',
  'marks': 8,
  'pi': '1.1.2',
  'q_no': 'Q.1 (b) OR',
  'question': 'Analyse a cantilever of uniform flexural stiffness is propped at remote end as shown in Figure-03 using '
              'Consistent deformation method. E and I are constant.',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_propped_decomp.png" '
              'alt="Decomposition of Propped Cantilever ($D_s = 1$) into Primary &amp; Unit Systems" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Decomposition of Propped '
              'Cantilever ($D_s = 1$) into Primary &amp; Unit Systems</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2025_q2b_propped_sfd_bmd.png" '
              'alt="Propped Cantilever Loading, SFD &amp; Tension-Side BMD (Identical Geometry: $5.5\\text{ m}, '
              '60\\text{ kN}$ at $3\\text{ m}$)" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Propped Cantilever Loading, SFD &amp; Tension-Side BMD (Identical Geometry: '
              '$5.5\\text{ m}, 60\\text{ kN}$ at $3\\text{ m}$)</span></div>\n'
              '<div class="sol-heading">1. Primary Structure & Unit Load Integrals (Figure-03):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Geometry &amp; Static Indeterminacy:</strong> Cantilever $ABC$ fixed at $A$, roller prop '
              'at $C$. Span $L = 3 + 2.5 = 5.5\\text{ m}$; load $W = 60\\text{ kN}$ downward at $B$ ($3\\text{ m}$ '
              'from $A$, $2.5\\text{ m}$ from $C$). $D_s = (2 + 1) - 2 = 1$ (for vertical loads).</li>\n'
              '  <li><strong>Select Redundant:</strong> Release upward prop reaction $R_C$ at $C$ to obtain a '
              'determinate cantilever fixed at $A$. Measuring $x$ from fixed end $A$ ($0 \\le x \\le L = 5.5\\text{ m}$, '
              'hogging negative):<br>&bull; External load moment $M_0(x)$: for $0 \\le x \\le a = 3\\text{ m}$, $M_0(x) = -W(a - x) = '
              '-60(3 - x)$; for $3 \\le x \\le 5.5\\text{ m}$, $M_0 = 0$.<br>&bull; Unit upward prop load $R_C = '
              '+1\\text{ kN}$ moment $m(x)$: for $0 \\le x \\le L = 5.5\\text{ m}$, $m(x) = +(L - x) = +(5.5 - x)$.</li>\n'
              '  <li><strong>Evaluate Load Deflection at $C$ ($\\Delta_{CL} = \\int_0^a \\frac{M_0(x) m(x)}{EI}\\,dx$, downward '
              'negative):</strong><br>$$\\Delta_{CL} = \\int_0^3 \\frac{[-60(3 - x)][5.5 - x]}{EI}\\,dx = '
              '-\\frac{60}{EI}\\int_0^3 (16.5 - 8.5x + x^2)\\,dx$$<br>$$= -\\frac{60}{EI}\\left[16.5x - 4.25x^2 + '
              '\\frac{x^3}{3}\\right]_0^3 = -\\frac{60}{EI}\\left(49.5 - 38.25 + 9.0\\right) = -\\frac{60(20.25)}{EI} '
              '= -\\frac{1215}{EI}\\text{ (downward)}$$</li>\n'
              '</ul><div class="sol-heading">2. Flexibility Coefficient, Compatibility & Final Diagrams:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Evaluate Flexibility Coefficient ($\\delta_{CC} = \\int_0^L \\frac{m(x)^2}{EI}\\,dx$, upward due to $R_C = 1\\text{ '
              'kN}$):</strong><br>$$\\delta_{CC} = \\int_0^L \\frac{(L - x)^2}{EI}\\,dx = \\int_0^{5.5} \\frac{(5.5 - x)^2}{EI}\\,dx = \\left[-\\frac{(5.5 - '
              'x)^3}{3EI}\\right]_0^{5.5} = \\frac{(5.5)^3}{3EI} = \\frac{166.375}{3EI} = \\frac{55.4583}{EI}$$</li>\n'
              '  <li><strong>Compatibility Condition ($\\Delta_C = \\Delta_{CL} + R_C \\delta_{CC} = '
              '0$):</strong><br>$$-\\frac{1215}{EI} + R_C\\left(\\frac{55.4583}{EI}\\right) = 0 \\implies R_C = -\\frac{\\Delta_{CL}}{\\delta_{CC}} = '
              '\\frac{1215}{55.4583} = 21.91\\text{ kN (upward)}$$</li>\n'
              '  <li><strong>Support Reactions, Bending Moments &amp; Shear Force:</strong><br>&bull; $\\sum F_y = 0 '
              '\\implies R_A = W - R_C = 60 - 21.91 = 38.09\\text{ kN}$ (upward).<br>&bull; SF in $AB$: $+R_A = +38.09\\text{ kN}$; SF '
              'in $BC$: $R_A - W = +38.09 - 60 = -21.91\\text{ kN}$.<br>&bull; Fixed-end moment at $A$: $M_A = R_C L - W a = 21.91(5.5) - 60(3) '
              '= 120.50 - 180 = -59.50\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Bending moment at load point '
              '$B$: $M_B = R_C b = 21.91(2.5) = +54.77\\text{ kN}\\cdot\\text{m}$ (sagging).<br>&bull; Point of '
              'contraflexure ($M(x) = M_A + R_A x = 0$ in $AB$): $-59.50 + 38.09 x = 0 \\implies x = \\frac{59.50}{38.09} = 1.56\\text{ m}$ from fixed support '
              '$A$.</li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_C = 21.91\\text{ kN}, R_A = '
              '38.09\\text{ kN}$; $M_A = -59.50\\text{ kN}\\cdot\\text{m}, M_B = +54.77\\text{ kN}\\cdot\\text{m}$; '
              'Contraflexure at $1.56\\text{ m}$ from $A$</span></li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_moment_equation',
  'co': 'CO3',
  'figure_caption': 'Original Question Paper (2024 Q.2)',
  'figure_image': '/images/sa-1/snippets/2024-Q2.png',
  'id': '2024-Q2',
  'marks': 14,
  'pi': '1.3.1',
  'q_no': 'Q.2',
  'question': 'Analyze the continuous beam shown in Figure-04 using "Three Moment Theorm". Draw SFD and BMD on tension '
              'side indicating the values at prominent points with points of contra flexure.',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q2_beam_sfd_bmd.png" '
              'alt="Three-Span Continuous Beam ABCD — Loading, SFD &amp; Tension-Side BMD — Nov 2024 Q.2" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Three-Span Continuous Beam '
              'ABCD — Loading, SFD &amp; Tension-Side BMD — Nov 2024 Q.2</span></div>\n'
              '<div class="sol-heading">1. Free Bending Moment Diagrams & Elastic Load Terms (Figure-04):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Continuous Beam Geometry:</strong> Spans $AB = L_1 = 4\\text{ m}$, $BC = L_2 = 4\\text{ '
              'm}$, $CD = L_3 = 6\\text{ m}$; end supports $A$ and $D$ are simple $\\implies M_A = 0, M_D = 0$, $EI = '
              '\\text{Constant}$.</li>\n'
              '  <li><strong>Span $AB$ ($L_1 = 4\\text{ m}$, central load $W_1 = 100\\text{ kN}$ at $a = b = 2\\text{ '
              'm}$):</strong><br>&bull; Free peak sagging BM: $M_{0,AB} = \\frac{W_1 L_1}{4} = \\frac{100(4)}{4} = '
              '+100.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; $\\frac{6a_1\\bar{x}_1}{L_1}$ term (symmetric triangle): '
              '$\\frac{6 \\left(\\frac{1}{2} \\cdot 4 \\cdot 100\\right)(2)}{4} = \\frac{3 W_1 L_1^2}{8} = '
              '\\frac{3(100)(16)}{8} = 600.0\\text{ kN}\\cdot\\text{m}^2$.</li>\n'
              '  <li><strong>Span $BC$ ($L_2 = 4\\text{ m}$, full UDL $w_2 = 12\\text{ kN/m}$):</strong><br>&bull; '
              'Free peak sagging BM: $M_{0,BC} = \\frac{w_2 L_2^2}{8} = \\frac{12(4)^2}{8} = +24.0\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; $\\frac{6a_2\\bar{x}_2}{L_2}$ term (parabola): $\\frac{w_2 L_2^3}{4} = '
              '\\frac{12(4)^3}{4} = 192.0\\text{ kN}\\cdot\\text{m}^2$.</li>\n'
              '  <li><strong>Span $CD$ ($L_3 = 6\\text{ m}$, load $W_3 = 40\\text{ kN}$ at $a = 2\\text{ m}$ from $C$, '
              '$b = 4\\text{ m}$ from $D$):</strong><br>&bull; Free peak sagging BM: $M_{0,CD} = \\frac{W_3 a b}{L_3} '
              '= \\frac{40(2)(4)}{6} = +53.33\\text{ kN}\\cdot\\text{m}$.<br>&bull; $\\frac{6a_3\\bar{x}_{3,R}}{L_3}$ '
              'about right end $D$: $\\frac{W_3 a b (L_3 + b)}{L_3} = \\frac{40(2)(4)(6 + 4)}{6} = 533.33\\text{ '
              'kN}\\cdot\\text{m}^2$.</li>\n'
              '</ul><div class="sol-heading">2. Three Moment Equations & Support Moments:</div>\n'
              '<ul class="sol-list">\n'
              "  <li><strong>Clapeyron's Theorem on Spans $AB$ &amp; $BC$ ($M_A = 0$):</strong><br>$$M_A L_1 + 2 M_B "
              '(L_1 + L_2) + M_C L_2 + \\frac{6a_1\\bar{x}_{1,L}}{L_1} + \\frac{6a_2\\bar{x}_{2,R}}{L_2} = 0$$<br>$$0 '
              '+ 2 M_B (4 + 4) + M_C (4) = -(600 + 192) \\implies 16 M_B + 4 M_C = -792 \\implies 4 M_B + M_C = -198.0 '
              '\\quad \\text{--- (i)}$$</li>\n'
              "  <li><strong>Clapeyron's Theorem on Spans $BC$ &amp; $CD$ ($M_D = 0$):</strong><br>$$M_B L_2 + 2 M_C(L_2 + L_3) + M_D L_3 + \\frac{6a_2\\bar{x}_{2,L}}{L_2} + \\frac{6a_3\\bar{x}_{3,R}}{L_3} = 0$$<br>$$M_B(4) + 2 M_C(4 "
              '+ 6) + 0 = -(192 + 533.333) \\implies 4 M_B + 20 M_C = -725.333 \\quad \\text{--- (ii)}$$</li>\n'
              '  <li><strong>Solving Simultaneous Equations (i) &amp; (ii):</strong> Subtracting (i) from '
              '(ii):<br>$$19 M_C = -725.333 - (-198.0) = -527.333 \\implies M_C = -27.754\\text{ '
              'kN}\\cdot\\text{m}$$<br>Substituting into (i): $4 M_B = -198.0 + 27.754 = -170.246 \\implies M_B = '
              '-42.561\\text{ kN}\\cdot\\text{m}$ (both hogging, tension on top).</li>\n'
              '</ul><div class="sol-heading">3. Support Reactions, SFD, BMD & Points of Contraflexure:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Span-by-Span Shear Forces &amp; Reactions ($V_{\\text{left}} = V_{\\text{left},0} + \\frac{M_R - M_L}{L}$, $R = V_{\\text{left}} + '
              'V_{\\text{right}}$):</strong><br>&bull; Span $AB$: $R_A = \\frac{W_1}{2} + \\frac{M_B - M_A}{L_1} = \\frac{100}{2} + \\frac{-42.56 - 0}{4} = 50 + '
              '\\frac{-42.56}{4} = 39.36\\text{ kN}$; $V_{BL} = W_1 - R_A = 100 - 39.36 = 60.64\\text{ kN}$.<br>&bull; Span $BC$: '
              '$V_{BR} = \\frac{w_2 L_2}{2} + \\frac{M_C - M_B}{L_2} = \\frac{12(4)}{2} + \\frac{-27.75 + 42.56}{4} = 27.70\\text{ kN}$; '
              '$V_{CL} = w_2 L_2 - V_{BR} = 48 - 27.70 = 20.30\\text{ kN}$.<br>&bull; Span $CD$: $V_{CR} = \\frac{W_3 b}{L_3} + \\frac{M_D '
              '- M_C}{L_3} = \\frac{40(4)}{6} + \\frac{0 + 27.75}{6} = 26.67 + 4.62 = 31.29\\text{ kN}$; $R_D = W_3 - V_{CR} = 40 - 31.29 = 8.71\\text{ '
              'kN}$.<br>&bull; Total interior reactions: $R_B = V_{BL} + V_{BR} = 60.64 + 27.70 = 88.34\\text{ kN}$, $R_C = V_{CL} + V_{CR} = 20.30 + '
              '31.29 = 51.59\\text{ kN}$ ($\\sum R = 188.00\\text{ kN} = \\sum W$).</li>\n'
              '  <li><strong>Salient BMD Values &amp; Contraflexure Points (Tension Side BMD):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Span / Location</th><th>Shear Force $V$ (kN)</th><th>Bending Moment $M$ '
              '($\\text{kN}\\cdot\\text{m}$)</th><th>Contraflexure ($M = 0$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Support $A$ ($x=0$)</td><td>$+39.36$</td><td>$0$</td><td>—</td></tr>\n'
              '        <tr><td>$AB$ midspan ($x=2\\text{ m}$)</td><td>$+39.36 \\to -60.64$</td><td>$39.36(2) = +78.72$ '
              '(tension bottom)</td><td>$39.36x - 100(x-2) = 0 \\implies x = 3.30\\text{ m}$ from $A$</td></tr>\n'
              '        <tr><td>Support $B$ ($x=4\\text{ m}$)</td><td>$-60.64 \\to +27.70$</td><td>$-42.56$ (tension '
              'top)</td><td>—</td></tr>\n'
              '        <tr><td>$BC$ max ($x=2.31\\text{ m}$ from $B$)</td><td>$0$ (zero-SF)</td><td>$-42.56 + '
              '\\frac{27.70^2}{2(12)} = -10.59$ (tension top)</td><td>None (entire span $BC$ in hogging)</td></tr>\n'
              '        <tr><td>Support $C$ ($x=8\\text{ m}$)</td><td>$-20.30 \\to +31.29$</td><td>$-27.75$ (tension '
              'top)</td><td>—</td></tr>\n'
              '        <tr><td>$CD$ load ($2\\text{ m}$ from $C$)</td><td>$+31.29 \\to -8.71$</td><td>$8.71(4) = '
              '+34.83$ (tension bottom)</td><td>$-27.75 + 31.29u = 0 \\implies u = 0.89\\text{ m}$ from $C$</td></tr>\n'
              '        <tr><td>Support $D$ ($x=14\\text{ m}$)</td><td>$-8.71$</td><td>$0$</td><td>—</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_B = -42.56, M_C = '
              '-27.75\\text{ kN}\\cdot\\text{m}$; $R_A = 39.36, R_B = 88.34, R_C = 51.59, R_D = 8.71\\text{ kN}$; '
              'Contraflexure at $3.30\\text{ m}$ from $A$ &amp; $0.89\\text{ m}$ from $C$</span></li>\n'
              '</ul>',
  'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
  'type': 'Numerical',
  'unit': 3,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2024 Q.2 OR (a))',
  'figure_image': '/images/sa-1/snippets/2024-Q2_OR_a.png',
  'id': '2024-Q2_OR_a',
  'marks': 4,
  'pi': '1.2.1',
  'q_no': 'Q.2 OR (a)',
  'question': 'Write notes on "Castigliano\'s Theorms".',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Statement & Derivation of Castigliano\'s Two Theorems (S. '
              'Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              "  <li><strong>Castigliano's First Theorem:</strong> In any elastic structure (linear or nonlinear) in "
              'equilibrium under independent generalized displacements $\\Delta_1, \\Delta_2, \\dots, \\Delta_n$, the '
              'partial derivative of total strain energy $U$ with respect to any displacement $\\Delta_i$ equals the '
              'corresponding external force $P_i$ acting in the direction of $\\Delta_i$:<br>$$\\frac{\\partial '
              'U}{\\partial \\Delta_i} = P_i$$<br>&bull; <em>Basis:</em> When $\\Delta_i$ increases by $\\delta '
              '\\Delta_i$ while all other displacements remain fixed, only force $P_i$ performs virtual work '
              '$P_i\\,\\delta \\Delta_i = \\delta U$.</li>\n'
              "  <li><strong>Castigliano's Second Theorem:</strong> For a <em>linearly elastic</em> structure "
              'supported on rigid supports under constant temperature and small deformations, the partial derivative '
              'of total strain energy $U$ with respect to any external load $P_i$ (force or couple) gives the linear '
              'displacement (or rotation) $\\Delta_i$ at that point in the direction of $P_i$:<br>$$\\Delta_i = '
              '\\frac{\\partial U}{\\partial P_i} = \\int \\frac{M}{EI}\\left(\\frac{\\partial M}{\\partial '
              'P_i}\\right)dx + \\sum \\frac{P L}{AE}\\left(\\frac{\\partial P}{\\partial P_i}\\right)$$<br>&bull; '
              '<em>Proof (Work Increment):</em> If $P_i$ is increased first by $\\delta P_i$, additional strain energy '
              'is $\\left(\\frac{\\partial U}{\\partial P_i}\\right)\\delta P_i$. Applying $\\delta P_i$ before all '
              'loads $P_1 \\dots P_n$ gives $\\delta U = \\Delta_i\\,\\delta P_i$ (by superposition); equating both '
              'proves $\\Delta_i = \\frac{\\partial U}{\\partial P_i}$.</li>\n'
              '</ul><div class="sol-heading">2. Corollary (Principle of Least Work) & Limitations:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Principle of Least Work (for Indeterminate Structures):</strong> For an unyielding '
              "redundant support reaction $R_j$ where actual displacement $\\Delta_j = 0$, Castigliano's Second "
              'Theorem gives $\\frac{\\partial U}{\\partial R_j} = 0$, meaning redundant forces adjust themselves so '
              'internal strain energy $U$ is minimized.</li>\n'
              '  <li class="sol-item-final"><strong>Assumptions &amp; Applicability:</strong> Hooke\'s law must hold '
              '(linear load–displacement relationship), supports must be unyielding (unless modified as '
              '$\\frac{\\partial U}{\\partial R_j} = -\\delta_s$), temperature must remain uniform, and deformations '
              'must remain small. If displacement at an unloaded point is required, apply a dummy load $P_i$ there and '
              'set $P_i = 0$ after differentiating.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Four-Line Proof of Minimum Strain Energy ($W_i$) &amp; Dummy Load '
              'Rule:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Proof of $\\frac{\\partial^2 U}{\\partial R_j^2} &gt; 0$:</strong> Since $M$ is linear in '
              'redundant $R_j$, $\\frac{\\partial^2 M}{\\partial R_j^2} = 0$, giving $\\frac{\\partial^2 U}{\\partial '
              'R_j^2} = \\sum \\int \\frac{1}{EI}\\left(\\frac{\\partial M}{\\partial R_j}\\right)^2 ds &gt; 0$, '
              'confirming that redundant values render total strain energy an absolute minimum.</li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Theory',
  'unit': 2,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2024 Q.2 OR (b))',
  'figure_image': '/images/sa-1/snippets/2024-Q2_OR_b.png',
  'id': '2024-Q2_OR_b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.2 OR (b)',
  'question': 'Analyse the frame shown in Figure-04, by Consistent deformation method. Determine all the reaction '
              'components and draw bending moment diagram on tension side.',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q2_beam_sfd_bmd.png" '
              'alt="Continuous Beam ABCD — SFD &amp; Tension-Side Bending Moment Diagram — Nov 2024 Q.2(b) OR" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Continuous Beam ABCD — SFD '
              '&amp; Tension-Side Bending Moment Diagram — Nov 2024 Q.2(b) OR</span></div>\n'
              '<div class="sol-heading">1. Primary Determinate Beam & Coordinate Setup (Figure-04):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Structure &amp; Indeterminacy:</strong> Figure-04 is the three-span continuous beam '
              '$ABCD$ ($AB = 4\\text{ m}$ with $100\\text{ kN}$ at $x=2\\text{ m}$; $BC = 4\\text{ m}$ with UDL '
              '$12\\text{ kN/m}$; $CD = 6\\text{ m}$ with $40\\text{ kN}$ at $x=10\\text{ m}$; total span $L = '
              '14\\text{ m}$, $EI = \\text{Const.}$). $D_s = 4 - 2 = 2$.</li>\n'
              '  <li><strong>Select Redundants:</strong> Release interior supports $B$ ($x = 4\\text{ m}$) and $C$ ($x '
              '= 8\\text{ m}$) by replacing them with upward redundant forces $R_B$ and $R_C$ on the simply supported '
              'primary beam $AD$ ($L = 14\\text{ m}$).</li>\n'
              '  <li><strong>Primary Free Reactions ($M_0$ on $14\\text{ m}$ SS beam):</strong><br>&bull; $\\sum M_D = '
              '0 \\implies R_{A,0} L = W_1(L - x_1) + (w_2 L_2)(L - \\bar{x}_2) + W_3(L - x_3) \\implies 14 R_{A,0} = 100(12) + 48(8) + 40(4) = 1744 \\implies R_{A,0} = 124.571\\text{ kN}$; '
              '$R_{D,0} = \\sum W - R_{A,0} = 188 - 124.571 = 63.429\\text{ kN}$.</li>\n'
              '</ul><div class="sol-heading">2. Load Deflections ($\\Delta_L = \\int \\frac{M_0 m}{EI} dx$) & '
              'Flexibility Coefficients:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Unit Load Moment Diagrams ($m_B$ at $a_B=4, b_B=10$, $m_C$ at $a_C=8, b_C=6$):</strong> Using $m_i(x) = \\frac{b_i}{L}x$ on $[0, a_i]$ and $\\frac{a_i}{L}(L - x)$ on $[a_i, L]$:<br>&bull; Unit $R_B = 1$ (at $x=4$): $m_B(x) = '
              '\\frac{10}{14}x$ on $[0, 4]$ and $\\frac{4}{14}(14 - x)$ on $[4, 14]$.<br>&bull; Unit $R_C = 1$ (at $x=8$): $m_C(x) = '
              '\\frac{6}{14}x$ on $[0, 8]$ and $\\frac{8}{14}(14 - x)$ on $[8, 14]$.</li>\n'
              '  <li><strong>Segment-by-Segment Integrals for $\\Delta_{BL}$ &amp; $\\Delta_{CL}$ ($M_0(x)$ from '
              '$A$):</strong><br>&bull; $[0, 2]$ ($M_0 = 124.571x$): $\\int_0^2 M_0 m_B\\,dx = 237.28$, $\\int_0^2 M_0 '
              'm_C\\,dx = 142.37$.<br>&bull; $[2, 4]$ ($M_0 = 24.571x + 200$): $\\int_2^4 M_0 m_B\\,dx = 1132.11$, '
              '$\\int_2^4 M_0 m_C\\,dx = 679.27$.<br>&bull; $[4, 8]$ ($M_0 = 24.571x + 200 - 6(x-4)^2$): $\\int_4^8 '
              'M_0 m_B\\,dx = 2663.62$, $\\int_4^8 M_0 m_C\\,dx = 3424.98$.<br>&bull; $[8, 10]$ ($M_0 = 24.571x + 200 '
              '- 48(x-6)$): $\\int_8^{10} M_0 m_B\\,dx = 656.60$, $\\int_8^{10} M_0 m_C\\,dx = 967.25$.<br>&bull; '
              '$[10, 14]$ ($M_0 = 63.429(14-x)$): $\\int_{10}^{14} M_0 m_B\\,dx = 798.39$, $\\int_{10}^{14} M_0 '
              'm_C\\,dx = 1250.89$.<br>&bull; Totals: $\\Delta_{BL} = \\frac{5488.00}{EI}$ (downward), $\\Delta_{CL} = '
              '\\frac{6464.76}{EI}$ (downward).</li>\n'
              '  <li><strong>Flexibility Coefficients ($\\delta_{ij} = \\int_0^{14} \\frac{m_i '
              'm_j}{EI}\\,dx$):</strong><br>&bull; $\\delta_{BB} = \\frac{a_B^2 b_B^2}{3 EI L} = \\frac{4^2 \\cdot '
              '10^2}{3 EI (14)} = \\frac{1600}{42 EI} = \\frac{38.095}{EI}$.<br>&bull; $\\delta_{CC} = \\frac{a_C^2 '
              'b_C^2}{3 EI L} = \\frac{8^2 \\cdot 6^2}{3 EI (14)} = \\frac{2304}{42 EI} = '
              '\\frac{54.857}{EI}$.<br>&bull; $\\delta_{BC} = \\delta_{CB} = \\frac{a_B b_C}{6 EI L}(L^2 - a_B^2 - '
              'b_C^2) = \\frac{4(6)}{84 EI}(196 - 16 - 36) = \\frac{3456}{84 EI} = \\frac{41.143}{EI}$.</li>\n'
              '</ul><div class="sol-heading">3. Compatibility Equations, Reactions & Tension-Side BMD:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Simultaneous Compatibility System ($\\delta_{BB} R_B + \\delta_{BC} R_C = \\Delta_{BL}$ and $\\delta_{CB} R_B + \\delta_{CC} R_C = \\Delta_{CL}$):</strong><br>$$38.095 R_B + 41.143 R_C = 5488.00 \\quad \\text{--- (i)}$$<br>$$41.143 R_B + 54.857 '
              'R_C = 6464.76 \\quad \\text{--- (ii)}$$<br>&bull; Solving by determinants ($\\det = \\delta_{BB}\\delta_{CC} - \\delta_{BC}^2 = 38.095(54.857) - '
              '41.143^2 = 397.04$):<br>$$R_B = \\frac{\\Delta_{BL}\\delta_{CC} - \\Delta_{CL}\\delta_{BC}}{\\det} = \\frac{5488.00(54.857) - 6464.76(41.143)}{397.04} = 88.34\\text{ kN}, '
              '\\quad R_C = \\frac{\\delta_{BB}\\Delta_{CL} - \\delta_{BC}\\Delta_{BL}}{\\det} = \\frac{38.095(6464.76) - 41.143(5488.00)}{397.04} = 51.59\\text{ kN}$$</li>\n'
              '  <li><strong>End Reactions &amp; Tension-Side Bending Moments:</strong><br>&bull; $\\sum M_D = 0 '
              '\\implies R_A L + R_B(L - a_B) + R_C(L - a_C) = 1744 \\implies R_A(14) + 88.34(10) + 51.59(6) = 1744 \\implies R_A = 39.36\\text{ kN}$; $R_D = \\sum W - (R_A + R_B + R_C) = 188 - 179.29 '
              '= 8.71\\text{ kN}$ ($H_A = 0$).<br>&bull; BMD values (tension side): $M_A = 0$, $M_{mid,AB} = '
              '+78.72\\text{ kN}\\cdot\\text{m}$ (bottom), $M_B = -42.56\\text{ kN}\\cdot\\text{m}$ (top), $M_{C} = '
              '-27.75\\text{ kN}\\cdot\\text{m}$ (top), $M_{40,CD} = +34.83\\text{ kN}\\cdot\\text{m}$ (bottom), $M_D '
              '= 0$.</li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = 39.36\\text{ kN}, R_B = '
              '88.34\\text{ kN}, R_C = 51.59\\text{ kN}, R_D = 8.71\\text{ kN}$; $M_B = -42.56, M_C = -27.75\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_rolling_point_loads_wheel_trains',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2024 Q.3 (a))',
  'figure_image': '/images/sa-1/snippets/2024-Q3a.png',
  'id': '2024-Q3a',
  'marks': 7,
  'pi': '1.4.1',
  'q_no': 'Q.3 (a)',
  'question': 'The system of two concentrated loads of magnitude 10 kN each and 4m apart, rolls from left to right '
              'across a beam simply supported over a span of 16 m. for a section 6m from the left hand support, '
              'determine: (i) Maximum bending moment. (ii) Maximum shearing force.',
  'rep_frequency': '60% High Probability (3/5 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Influence Line Diagrams for Section $X$ ($x = 6\\text{ m}, L = 16\\text{ '
              'm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Load Train &amp; Span:</strong> Two $10\\text{ kN}$ wheel loads spaced $4\\text{ '
              'm}$ apart crossing SS beam $L = 16\\text{ m}$ ($a = 6\\text{ m}, b = 10\\text{ m}$).</li>\n'
              '  <li><strong>ILD for Bending Moment ($M_X$):</strong> Triangle with apex at $z = a = 6\\text{ '
              'm}$:<br>&bull; Peak ordinate: $y_{\\max} = \\frac{a b}{L} = \\frac{6(10)}{16} = 3.75\\text{ '
              'm}$.<br>&bull; Left slope ($0 \\le z \\le a$): $s_1 = \\frac{y_{\\max}}{a} = \\frac{b}{L} = \\frac{3.75}{6} = 0.625$; Right slope ($a \\le z \\le '
              'L$): $s_2 = \\frac{y_{\\max}}{b} = \\frac{a}{L} = \\frac{3.75}{10} = 0.375$.</li>\n'
              '  <li><strong>ILD for Shear Force ($V_X$):</strong><br>&bull; Negative triangle ($0 \\le z < 6$): drops '
              'linearly from $0$ at $A$ to $-\\frac{a}{L} = -\\frac{6}{16} = -0.375$ at $X^-$.<br>&bull; Positive '
              'triangle ($6 < z \\le 16$): jumps to $+\\frac{b}{L} = +\\frac{10}{16} = +0.625$ at $X^+$ and drops to '
              '$0$ at $B$.</li>\n'
              '</ul><div class="sol-heading">2. Critical Placements for Maximum BM & Maximum SF:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) Maximum Bending Moment at $X$ ($M_X = \\sum W_i y_i$):</strong> Since both loads equal $W = 10\\text{ kN}$, '
              'evaluate both candidate placements with one wheel on the apex $z = a = 6\\text{ m}$:<br>&bull; <em>Case 1 '
              '(Trailing wheel at $z = 6\\text{ m}$, leading wheel at $z = 10\\text{ m}$ on flatter right '
              'slope):</em><br>$y(6) = y_{\\max} = 3.75\\text{ m}$, $y(10) = s_2(L - z) = 0.375(16 - 10) = 2.25\\text{ m}$.<br>$$M_{X,1} = W_1 y(6) + W_2 y(10) = '
              '10(3.75) + 10(2.25) = 60.0\\text{ kN}\\cdot\\text{m}$$<br>&bull; <em>Case 2 (Leading wheel at $z = '
              '6\\text{ m}$, trailing wheel at $z = 2\\text{ m}$ on steeper left slope):</em><br>$y(2) = s_1 z = 0.625(2) = '
              '1.25\\text{ m}$, $y(6) = 3.75\\text{ m}$. $M_{X,2} = W_1 y(2) + W_2 y(6) = 10(1.25 + 3.75) = 50.0\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; Governing Maximum BM $= 60.0\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><strong>(ii) Maximum Positive &amp; Negative Shear Force at $X$ ($V_X = \\sum W_i y_i$):</strong><br>&bull; <em>Max '
              'Positive SF:</em> Place trailing wheel at $z = 6^+\\text{ m}$ ($y = +\\frac{b}{L} = +0.625$) and leading wheel at $z = '
              '10\\text{ m}$ ($y = \\frac{L - z}{L} = \\frac{16-10}{16} = +0.375$):<br>$$V_{X,\\max}^+ = W_1 y(6^+) + W_2 y(10) = 10(0.625 + 0.375) = +10.0\\text{ '
              'kN}$$<br>&bull; <em>Max Negative SF:</em> Place leading wheel at $z = 6^-\\text{ m}$ ($y = -\\frac{a}{L} = -0.375$) and '
              'trailing wheel at $z = 2\\text{ m}$ ($y = -\\frac{z}{L} = -\\frac{2}{16} = -0.125$):<br>$$V_{X,\\max}^- = W_1 y(2) + W_2 y(6^-) = 10(-0.375 - '
              '0.125) = -5.0\\text{ kN}$$</li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_{X,\\max} = 60.0\\text{ '
              'kN}\\cdot\\text{m}$; $V_{X,\\max}^+ = +10.0\\text{ kN}$, $V_{X,\\max}^- = -5.0\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_beams_girders',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2024 Q.3 (b))',
  'figure_image': '/images/sa-1/snippets/2024-Q3b.png',
  'id': '2024-Q3b',
  'marks': 7,
  'pi': '1.4.2',
  'q_no': 'Q.3 (b)',
  'question': 'For the beam shown in Figure-05 construct the influence line diagrams for: (i) Reactions at A and C. '
              '(ii) B.M. and SF at B.',
  'rep_frequency': '60% High Probability (3/5 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Beam Geometry & ILD Equations for Reactions $R_A$ and $R_C$ '
              '(Figure-05):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Overhanging Beam Layout:</strong> Pin support at $A$ ($x = 0$), target section $B$ ($x = '
              '3\\text{ m}$), roller support at $C$ ($x = 6\\text{ m}$), free overhanging tip $D$ ($x = 7.5\\text{ '
              'm}$).</li>\n'
              '  <li><strong>(i) ILD for $R_A$ &amp; $R_C$:</strong> Place unit downward load $1$ at arbitrary '
              'distance $x$ from $A$ ($0 \\le x \\le 7.5\\text{ m}$, span $L_{AC} = 6\\text{ m}$):<br>&bull; $\\sum M_A = 0 \\implies R_C L_{AC} - 1\\cdot x = 0 \\implies R_C(6) - 1(x) '
              '= 0 \\implies R_C = \\frac{x}{L_{AC}} = \\frac{x}{6}$ ($0$ at $A$, $+0.50$ at $B$, $+1.00$ at $C$, $+1.25$ at '
              '$D$).<br>&bull; $\\sum M_C = 0 \\implies R_A L_{AC} - 1\\cdot (L_{AC} - x) = 0 \\implies R_A(6) - 1(6 - x) = 0 \\implies R_A = \\frac{L_{AC} - x}{L_{AC}} = \\frac{6 - x}{6}$ '
              '($+1.00$ at $A$, $+0.50$ at $B$, $0$ at $C$, $-0.25$ at $D$).</li>\n'
              '</ul><div class="sol-heading">2. ILD Equations for $M_B$ and $V_B$ & Complete Ordinate Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(ii) ILD for Bending Moment at $B$ ($x_B = 3\\text{ m}$):</strong><br>&bull; Unit load in '
              '$AB$ ($0 \\le x \\le 3$): take free body right of $B \\implies M_B = R_C (L_{AC} - x_B) = '
              '3\\left(\\frac{x}{6}\\right) = 0.50x$ ($0$ at $A$ to $+1.50\\text{ m}$ at $B$).<br>&bull; Unit load in '
              '$BCD$ ($3 \\le x \\le 7.5$): take free body left of $B \\implies M_B = R_A x_B = '
              '3\\left(\\frac{6-x}{6}\\right) = \\frac{6-x}{2}$ ($+1.50\\text{ m}$ at $B$, $0$ at $C$, $-0.75\\text{ '
              'm}$ at $D$).</li>\n'
              '  <li><strong>(ii) ILD for Shear Force at $B$ ($x_B = 3\\text{ m}$):</strong><br>&bull; Unit load in '
              '$AB$ ($0 \\le x < 3$): right segment has no load $\\implies V_B = -R_C = -\\frac{x}{6}$ ($0$ at $A$ to '
              '$-0.50$ at $B^-$).<br>&bull; Unit load in $BCD$ ($3 < x \\le 7.5$): left segment has only $R_A '
              '\\implies V_B = +R_A = \\frac{6-x}{6}$ ($+0.50$ at $B^+$, $0$ at $C$, $-0.25$ at $D$).</li>\n'
              '  <li><strong>Consolidated ILD Ordinate Table:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Load Position $x$</th><th>$A$ ($0\\text{ m}$)</th><th>$B^-$ ($3^-\\text{ '
              'm}$)</th><th>$B^+$ ($3^+\\text{ m}$)</th><th>$C$ ($6\\text{ m}$)</th><th>$D$ ($7.5\\text{ '
              'm}$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$R_A$ '
              '(kN/kN)</td><td>$+1.00$</td><td>$+0.50$</td><td>$+0.50$</td><td>$0$</td><td>$-0.25$</td></tr>\n'
              '        <tr><td>$R_C$ '
              '(kN/kN)</td><td>$0$</td><td>$+0.50$</td><td>$+0.50$</td><td>$+1.00$</td><td>$+1.25$</td></tr>\n'
              '        <tr><td>$M_B$ '
              '(m)</td><td>$0$</td><td>$+1.50$</td><td>$+1.50$</td><td>$0$</td><td>$-0.75$</td></tr>\n'
              '        <tr><td>$V_B$ '
              '(kN/kN)</td><td>$0$</td><td>$-0.50$</td><td>$+0.50$</td><td>$0$</td><td>$-0.25$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Key ILD Summary:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A$: $+1.0 \\to -0.25$; $R_C$: '
              '$0 \\to +1.25$; $M_B$: $+1.50\\text{ m}$ at $B, -0.75\\text{ m}$ at $D$; $V_B$: $-0.50/+0.50$ at $B, '
              '-0.25$ at $D$</span></li>\n'
              '</ul>',
  'topic': 'Influence Lines for Reactions, Shear Force & BM in Girders',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_trusses',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2024 Q.3 (c))',
  'figure_image': '/images/sa-1/snippets/2024-Q3c.png',
  'id': '2024-Q3c',
  'marks': 7,
  'pi': '1.4.2',
  'q_no': 'Q.3 (c)',
  'question': 'Draw the influence line diagram for members CD and CB of the bridge truss shown in Figure-06. Assume '
              'that load moves along the bottom chord. Also determine maximum force in CB due to moving uniformly '
              'distributed load of intensity 6 kN/m and 2m long.',
  'rep_frequency': '80% High Probability (4/5 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Truss Properties & Method of Sections ILD (Figure-06):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Geometry:</strong> 6 bottom panels of $4\\text{ m}$ each ($L = 24\\text{ m}$), '
              'height $h = 3\\text{ m}$, load moves along bottom chord. Panel $AB$ spans $x = 12\\text{ m}$ ($A$) to '
              '$x = 16\\text{ m}$ ($B$).<br>&bull; Diagonal $CB$ connects top joint $C(12, 3)$ to bottom joint $B(16, '
              '0)$: $L_{CB} = \\sqrt{4^2 + 3^2} = 5\\text{ m}$, $\\sin\\theta = \\frac{3}{5} = 0.60$.</li>\n'
              '  <li><strong>ILD for Top Chord $CD$:</strong> Pass vertical section cutting $CD, CB, AB$. Take moment '
              'about bottom joint $B(16, 0)$ where $CB$ and $AB$ intersect: $F_{CD} \\cdot h + M_B = 0 \\implies F_{CD} = '
              '-\\frac{M_B}{h} = -\\frac{M_B}{3}$ (compression).<br>&bull; Triangular negative ILD spanning $0$ to $L = 24\\text{ m}$ with '
              'apex under $B$ ($x = a = 16\\text{ m}, b = 8\\text{ m}$):<br>$$y_{\\max} = -\\frac{a b}{L h} = -\\frac{16(24 - 16)}{24(3)} = -\\frac{128}{72} = '
              '-1.778\\text{ (Compression)}$$</li>\n'
              '  <li><strong>ILD for Diagonal $CB$ (Cut through $CD, CB, AB$; $F_{CB}$ upward-left on right cut / '
              'downward-right on left cut when tensile):</strong><br>&bull; <em>Load in $[0, 12\\text{ m}]$ (left of '
              '$A$):</em> Right FBD vertical equilibrium gives $F_{CB}\\sin\\theta + R_R = 0 \\implies F_{CB} = -\\frac{R_R}{\\sin\\theta} = '
              '-\\frac{x}{L\\sin\\theta} = -\\frac{x}{14.4}$. At $x = 12\\text{ m}$ ($A$): $y_A = -\\frac{12}{14.4} = -0.833$ '
              '(Compression).<br>&bull; <em>Load in $[16, 24\\text{ m}]$ (right of $B$):</em> Left FBD vertical '
              'equilibrium gives $R_L - F_{CB}\\sin\\theta = 0 \\implies F_{CB} = +\\frac{R_L}{\\sin\\theta} = +\\frac{L - x}{L\\sin\\theta} = +\\frac{24 - '
              'x}{14.4}$. At $x = 16\\text{ m}$ ($B$): $y_B = +\\frac{8}{14.4} = +0.556$ (Tension).<br>&bull; <em>Zero '
              'Crossing in Loaded Panel $AB$ ($12 \\le x \\le 16$):</em> $\\frac{x_0 - x_A}{x_B - x_0} = \\frac{|y_A|}{y_B} \\implies \\frac{x_0 - 12}{16 - x_0} = '
              '\\frac{0.8333}{0.5556} = 1.5 \\implies x_0 - 12 = 2.4\\text{ m} \\implies x_0 = 14.4\\text{ m}$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Forces in $CB$ for $6\\text{ kN/m}$ UDL ($a = 2\\text{ m}$ '
              'Long):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Max Compressive Force (Straddling Negative Apex $A$ at $x = 12\\text{ '
              'm}$):</strong><br>&bull; Negative triangle spans $[0, 14.4\\text{ m}]$: left segment $L_1 = 12\\text{ m}$, '
              'right segment $L_2 = 2.4\\text{ m}$. Equal-ordinate rule ($\\frac{x_1}{L_1} = \\frac{a - x_1}{L_2}$):<br>$$\\frac{x_1}{12} = \\frac{2 - x_1}{2.4} '
              '\\implies 2.4 x_1 = 24 - 12 x_1 \\implies x_1 = \\frac{24}{14.4} = 1.667\\text{ m (left of } '
              'A\\text{)}, \\quad x_2 = 0.333\\text{ m (right of } A\\text{)}$$<br>&bull; End ordinate: '
              '$y_{\\text{edge}} = y_A\\left(\\frac{L_1 - x_1}{L_1}\\right) = -0.8333\\left(\\frac{12 - 1.667}{12}\\right) = -0.7176$.<br>&bull; Loaded area $A^- '
              '= \\frac{1}{2}(|y_A| + |y_{\\text{edge}}|) a = \\frac{1}{2}(0.8333 + 0.7176)(2) = 1.5509\\text{ m} \\implies F_{CB,\\max}^- = w \\cdot (-A^-) = -6(1.5509) = '
              '-9.31\\text{ kN (Comp.)}$.</li>\n'
              '  <li class="sol-item-final"><strong>Max Tensile Force (Straddling Positive Apex $B$ at $x = 16\\text{ '
              'm}$):</strong><br>&bull; Positive triangle spans $[14.4, 24\\text{ m}]$: left segment $L_1 = 1.6\\text{ '
              'm}$, right segment $L_2 = 8.0\\text{ m}$. Equal-ordinate rule ($\\frac{x_1}{L_1} = \\frac{a - x_1}{L_2}$):<br>$$\\frac{x_1}{1.6} = \\frac{2 - x_1}{8.0} '
              '\\implies 8 x_1 = 3.2 - 1.6 x_1 \\implies x_1 = \\frac{3.2}{9.6} = 0.333\\text{ m (left of } '
              'B\\text{)}, \\quad x_2 = 1.667\\text{ m (right of } B\\text{)}$$<br>&bull; End ordinate: '
              '$y_{\\text{edge}} = y_B\\left(\\frac{L_2 - x_2}{L_2}\\right) = +0.5556\\left(\\frac{8 - 1.667}{8}\\right) = +0.4398$.<br>&bull; Loaded area $A^+ = '
              '\\frac{1}{2}(y_B + y_{\\text{edge}}) a = \\frac{1}{2}(0.5556 + 0.4398)(2) = 0.9954\\text{ m} \\implies F_{CB,\\max}^+ = w \\cdot A^+ = +6(0.9954) = '
              '+5.97\\text{ kN (Tens.)}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
              '<span class="sol-badge-safe">$CD_{\\max} = -1.78$; $CB$ peaks $-0.833/+0.556$ (zero at $14.4\\text{ '
              'm}$); Max Force in $CB = 9.31\\text{ kN (C)}, 5.97\\text{ kN (T)}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2024 Q.4 (a))',
  'figure_image': '/images/sa-1/snippets/2024-Q4a.png',
  'id': '2024-Q4a',
  'marks': 4,
  'pi': '1.5.1',
  'q_no': 'Q.4 (a)',
  'question': 'A three hinged parabolic arch of length L and rise r, is subjected to full udl of intensity w. Justify '
              'with derivation that no bending moment will act in any part of the arch.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Parabolic Arch Profile & Equilibrium Reactions (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Equation of Parabolic Arch Axis:</strong> Taking left springing $A$ as origin $(0,0)$, '
              'central rise $r$ at crown $C(L/2, r)$, and right springing at $B(L, 0)$:<br>$$y = \\frac{4r}{L^2} x (L '
              '- x)$$</li>\n'
              '  <li><strong>Support Reactions Under Full-Span UDL ($w$ per unit length):</strong><br>&bull; Vertical '
              'reactions by symmetry: $V_A = V_B = \\frac{wL}{2}$.<br>&bull; Horizontal thrust $H$ from zero moment at '
              'crown hinge ($M_C = 0$ at $x = L/2, y = r$):<br>$$V_A\\left(\\frac{L}{2}\\right) - '
              'w\\left(\\frac{L}{2}\\right)\\left(\\frac{L}{4}\\right) - H \\cdot r = 0 \\implies \\frac{wL^2}{4} - '
              '\\frac{wL^2}{8} = H \\cdot r \\implies H = \\frac{wL^2}{8r}$$</li>\n'
              '</ul><div class="sol-heading">2. Proof of Zero Bending Moment at Every Section:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Simple Beam (Free) Sagging Moment at Section $x$:</strong><br>$$M_{0,x} = V_A x - '
              '\\frac{w x^2}{2} = \\frac{wL}{2}x - \\frac{wx^2}{2} = \\frac{w x (L - x)}{2}$$</li>\n'
              '  <li><strong>Counteracting Moment Due to Horizontal Thrust $H$:</strong><br>$$H \\cdot y = '
              '\\left(\\frac{wL^2}{8r}\\right)\\left(\\frac{4r}{L^2} x (L - x)\\right) = \\frac{w x (L - '
              'x)}{2}$$</li>\n'
              '  <li class="sol-item-final"><strong>Net Bending Moment at Any Section $x \\in [0, '
              'L]$:</strong><br>$$M_x = M_{0,x} - H \\cdot y = \\frac{w x (L - x)}{2} - \\frac{w x (L - x)}{2} = '
              '0$$<br>Furthermore, radial shear $S_x = V_{0,x}\\cos\\theta - H\\sin\\theta = 0$ because '
              '$\\frac{V_{0,x}}{H} = \\frac{w(\\frac{L}{2} - x)}{wL^2/(8r)} = \\frac{4r}{L^2}(L - 2x) = \\frac{dy}{dx} '
              '= \\tan\\theta$. Thus a 3-hinged parabolic arch under full UDL carries pure axial compression with zero '
              'BM and zero radial shear everywhere.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Proved: $M_x = 0$ and $S_x = 0$ '
              'everywhere (parabolic arch is funicular for UDL)</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Derivation',
  'unit': 5,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2024 Q.4 (b))',
  'figure_image': '/images/sa-1/snippets/2024-Q4b.png',
  'id': '2024-Q4b',
  'marks': 10,
  'pi': '1.5.1',
  'q_no': 'Q.4 (b)',
  'question': 'A parabolic arch hinged at the springing and crown has a span of 20 m. The central rise of the arch is '
              '4 m. It is loaded with a uniformly distributed load of intensity 2 kN/m on the right 10 m length. '
              'Calculate: (i) The direction and magnitude of reaction at the hinges, (ii) The bending moment, normal '
              'thrust and shear at 5 m from left end. (iii) Maximum positive and negative bending moment.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q4b_arch_bmd.png" '
              'alt="Three-Hinged Parabolic Arch — Support Reactions, Section Forces &amp; BMD — Nov 2024 Q.4(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Three-Hinged Parabolic Arch '
              '— Support Reactions, Section Forces &amp; BMD — Nov 2024 Q.4(b)</span></div>\n'
              '<div class="sol-heading">1. (i) Magnitude & Direction of Reactions at Supports $A$ and $B$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Arch Geometry &amp; Loading:</strong> Span $L = 20\\text{ m}$, rise $r = 4\\text{ m}$, '
              'UDL $w = 2\\text{ kN/m}$ on right half ($10 \\le x \\le 20\\text{ m}$). Total load $W = w(L/2) = 2(10) = 20\\text{ '
              'kN}$ acting at $\\bar{x} = \\frac{3L}{4} = 15\\text{ m}$.<br>&bull; Arch equation: $y = \\frac{4r}{L^2}x(L - x) = \\frac{4(4)}{20^2}x(20 - x) = 0.04x(20 '
              '- x) = 0.8x - 0.04x^2$.</li>\n'
              '  <li><strong>Vertical &amp; Horizontal Reactions:</strong><br>&bull; $\\sum M_A = 0 \\implies V_B L = W\\bar{x} \\implies V_B(20) '
              '= 20(15) = 300 \\implies V_B = 15.0\\text{ kN}\\;(\\uparrow)$; $V_A = W - V_B = 20 - 15 = 5.0\\text{ '
              'kN}\\;(\\uparrow)$.<br>&bull; Crown hinge condition ($M_C = 0$ on unloaded left half $AC$): $V_A\\left(\\frac{L}{2}\\right) - H r = 0 \\implies V_A(10) - '
              'H(4) = 0 \\implies 50 = 4H \\implies H = 12.5\\text{ kN}$ (inward).</li>\n'
              '  <li><strong>Resultant Hinge Reactions:</strong><br>&bull; At $A$: $R_A = \\sqrt{V_A^2 + H^2} = '
              '\\sqrt{5^2 + 12.5^2} = \\sqrt{181.25} = 13.46\\text{ kN}$, angle $\\alpha_A = '
              '\\tan^{-1}\\!\\left(\\frac{5}{12.5}\\right) = 21.80^\\circ$ above horizontal.<br>&bull; At $B$: $R_B = '
              '\\sqrt{V_B^2 + H^2} = \\sqrt{15^2 + 12.5^2} = \\sqrt{381.25} = 19.53\\text{ kN}$, angle $\\alpha_B = '
              '\\tan^{-1}\\!\\left(\\frac{15}{12.5}\\right) = 50.19^\\circ$ above horizontal.</li>\n'
              '</ul><div class="sol-heading">2. (ii) Forces at $x = 5\\text{ m}$ & (iii) Maximum Positive & Negative '
              'BM:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(ii) Section at $x = 5\\text{ m}$ from Left Springing $A$:</strong><br>&bull; Arch '
              'ordinate: $y_5 = \\frac{4r}{L^2}x(L - x) = 0.04(5)(15) = 3.0\\text{ m}$.<br>&bull; Arch slope: $\\tan\\theta = '
              '\\frac{dy}{dx}\\big|_{x=5} = \\frac{4r}{L^2}(L - 2x) = 0.8 - 0.08(5) = 0.40 \\implies \\theta = 21.80^\\circ$ ($\\cos\\theta = '
              '\\frac{1}{\\sqrt{1.16}} = 0.9285$, $\\sin\\theta = \\frac{0.4}{\\sqrt{1.16}} = 0.3714$).<br>&bull; '
              'Bending moment: $M_5 = V_A x - H y_5 = 5(5) - 12.5(3.0) = 25 - 37.5 = -12.5\\text{ kN}\\cdot\\text{m}$ '
              '(hogging).<br>&bull; Vertical shear at $x = 5\\text{ m}$: $V_5 = V_A = 5.0\\text{ kN}$.<br>&bull; '
              'Normal thrust: $N_5 = H\\cos\\theta + V_5\\sin\\theta = 12.5(0.9285) + 5.0(0.3714) = 11.61 + 1.86 = '
              '13.46\\text{ kN}$ (compression).<br>&bull; Radial shear: $S_5 = V_5\\cos\\theta - H\\sin\\theta = '
              '5.0(0.9285) - 12.5(0.3714) = 4.64 - 4.64 = 0.0\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>(iii) Maximum Negative &amp; Positive Bending '
              'Moments:</strong><br>&bull; <em>Left half ($0 \\le x \\le 10\\text{ m}$):</em> $M(x) = V_A x - H y(x) = 5x - 12.5(0.8x - '
              '0.04x^2) = -5x + 0.5x^2$.<br>Setting $\\frac{dM}{dx} = -5 + x = 0 \\implies x = 5.0\\text{ m} \\implies '
              'M_{\\max}^- = -5(5) + 0.5(25) = -12.5\\text{ kN}\\cdot\\text{m}$.<br>&bull; <em>Right half ($u = L - '
              'x = 20 - x$ from $B$, $0 \\le u \\le 10\\text{ m}$):</em> $M(u) = V_B u - \\frac{w u^2}{2} - H y(u) = 15u - \\frac{2u^2}{2} - 12.5(0.8u - 0.04u^2) = '
              '5u - 0.5u^2$.<br>Setting $\\frac{dM}{du} = 5 - u = 0 \\implies u = 5.0\\text{ m}$ ($x = 15\\text{ m}$) '
              '$\\implies M_{\\max}^+ = +12.5\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = 13.46\\text{ kN} \\angle '
              '21.80^\\circ, R_B = 19.53\\text{ kN} \\angle 50.19^\\circ$; At $5\\text{ m}$: $M = -12.5\\text{ '
              'kN}\\cdot\\text{m}, N = 13.46\\text{ kN}, S = 0$; $M_{\\max} = \\pm 12.5\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL1',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2024 Q.5 (a))',
  'figure_image': '/images/sa-1/snippets/2024-Q5a.png',
  'id': '2024-Q5a',
  'marks': 4,
  'pi': '1.5.2',
  'q_no': 'Q.5 (a)',
  'question': 'Draw a neat sketch of a cable suspension bridge showing all components.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_suspension_bridge_components.png" '
              'alt="Component Layout of a Three-Hinged Stiffened Cable Suspension Bridge — Nov 2024 Q.5(a)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Component Layout of a '
              'Three-Hinged Stiffened Cable Suspension Bridge — Nov 2024 Q.5(a)</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_suspension_fbd_eqns.png" '
              'alt="Free-Body Diagrams Showing Load Transfer Between Main Cable and Three-Hinged Girder" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Free-Body Diagrams Showing '
              'Load Transfer Between Main Cable and Three-Hinged Girder</span></div>\n'
              '<div class="sol-heading">1. Structural Components & Load-Transfer Path:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Main Parabolic Cable:</strong> Primary high-tensile wire cable curved in a parabola ($y = '
              '\\frac{4h}{L^2}x(L-x)$), resisting total dead and live loads solely through axial tension ($H$ '
              'horizontal component + vertical reaction at towers).</li>\n'
              '  <li><strong>Vertical Suspenders (Hangers):</strong> Closely spaced vertical wire ropes transmitting '
              'deck loads upward to the parabolic cable with an equal and uniform pull $q = \\frac{8 H h}{L^2}$.</li>\n'
              '  <li><strong>Stiffening Girder &amp; Hinges:</strong> Longitudinal truss or plate girder (commonly '
              'hinged at ends $A, B$ and crown $C$ to remain statically determinate and stress-free under dead '
              'load/temperature) that distributes concentrated wheel loads uniformly to hangers and prevents '
              'distortion of the flexible cable.</li>\n'
              '  <li><strong>Towers (Pylons) &amp; Saddles / Pulleys:</strong> Tall piers carrying the main cables at '
              'elevation $h$; roller saddles equalize horizontal thrust ($H_1 = H_2$) so the pier experiences pure '
              'axial vertical compression.</li>\n'
              '  <li class="sol-item-final"><strong>Anchor Cables (Backstays) &amp; Anchor Blocks:</strong> Side '
              'cables transferring main cable tension down into massive concrete/rock anchorages.</li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2024 Q.5 (b))',
  'figure_image': '/images/sa-1/snippets/2024-Q5b.png',
  'id': '2024-Q5b',
  'marks': 10,
  'pi': '1.5.2',
  'q_no': 'Q.5 (b)',
  'question': 'The cable of a suspension bridge of span 100 m has a dip of 10 m. The cable is stiffened by a '
              'three-hinged girder. The dead load of the girder is 10 kN/m. Find the greatest bending moment for the '
              'girder due to passage of a 200kN load. Find also the maximum tension in the cable.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_suspension_bridge_fbd.png" '
              'alt="Three-Hinged Stiffening Girder &amp; Cable Free-Body Interaction — Nov 2024 Q.5(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Three-Hinged Stiffening '
              'Girder &amp; Cable Free-Body Interaction — Nov 2024 Q.5(b)</span></div>\n'
              '<div class="sol-heading">1. Greatest Bending Moment in the Three-Hinged Stiffening Girder:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Data:</strong> Span $L = 100\\text{ m}$, dip $h = 10\\text{ m}$, dead load $w_d = '
              '10\\text{ kN/m}$, moving point load $W = 200\\text{ kN}$. Because the dead load is uniform over the '
              'entire span and the cable is parabolic, dead load induces zero BM and zero SF in the stiffening '
              'girder.</li>\n'
              '  <li><strong>Live Load Horizontal Thrust ($H_L$) &amp; Girder Moment Function:</strong> Placing $W = '
              '200\\text{ kN}$ on the left half at $x$ ($0 \\le x \\le L/2 = 50\\text{ m}$), taking $M_C = 0$ at crown '
              'gives $H_L = \\frac{M_{0,C}}{h}$:<br>&bull; $V_{A,0} = \\frac{W(L - x)}{L}$, $V_{B,0} = \\frac{Wx}{L}$, '
              'so $M_{0,C} = V_{B,0}\\left(\\frac{L}{2}\\right) = \\frac{Wx}{2} \\implies H_L = '
              '\\frac{Wx}{2h}$.<br>&bull; Girder BM directly under the moving load at $x$:<br>$$M(x) = \\frac{Wx(L - '
              'x)}{L} - H_L y(x) = \\frac{Wx(L - x)}{L} - \\left(\\frac{Wx}{2h}\\right)\\left(\\frac{4h}{L^2}x(L - '
              'x)\\right) = \\frac{W}{L^2}x(L - x)(L - 2x)$$</li>\n'
              '  <li><strong>Maximize $M(x) = \\frac{W}{L^2}(L^2 x - 3Lx^2 + 2x^3)$:</strong><br>$$\\frac{dM}{dx} = '
              '\\frac{W}{L^2}(L^2 - 6Lx + 6x^2) = 0 \\implies x = \\frac{6L \\pm \\sqrt{36L^2 - 24L^2}}{12} = '
              '\\frac{L}{2}\\left(1 - \\frac{1}{\\sqrt{3}}\\right) = 0.21132 L = 21.13\\text{ m}$$<br>&bull; '
              'Substituting $x = \\frac{L}{2}\\left(1 - \\frac{1}{\\sqrt{3}}\\right)$ into $M(x)$ yields $M_{\\max}^+ '
              '= \\frac{W L}{6\\sqrt{3}}$:<br>$$M_{\\max}^+ = \\frac{200 \\times 100}{6\\sqrt{3}} = '
              '\\frac{20000}{10.3923} = 1924.50\\text{ kN}\\cdot\\text{m}$$<br>&bull; <em>Check negative BM:</em> '
              'Maximum hogging occurs at $x = 0.75L = 75\\text{ m}$ when $W$ stands at crown $L/2$: $M_{\\max}^- = '
              '-\\frac{WL}{16} = -\\frac{200(100)}{16} = -1250\\text{ kN}\\cdot\\text{m}$. Thus greatest girder BM is '
              '$+1924.50\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Tension in the Suspension Cable ($T_{\\max}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Horizontal Thrust Components:</strong><br>&bull; Dead load horizontal thrust: $H_D = '
              '\\frac{w_d L^2}{8 h} = \\frac{10(100)^2}{8(10)} = \\frac{100000}{80} = 1250.0\\text{ kN}$.<br>&bull; '
              'Max live load thrust (occurs when $W = 200\\text{ kN}$ reaches crown $x = L/2 = 50\\text{ m}$): '
              '$H_{L,\\max} = \\frac{W L}{4 h} = \\frac{200(100)}{4(10)} = 500.0\\text{ kN}$.<br>&bull; Total maximum '
              'horizontal tension: $H_{\\max} = H_D + H_{L,\\max} = 1250.0 + 500.0 = 1750.0\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Cable Tension ($T_{\\max}$ at Tower '
              'Supports):</strong><br>&bull; Maximum slope at support: $\\tan\\theta_{\\text{sup}} = \\frac{4h}{L} = '
              '\\frac{4(10)}{100} = 0.40$ ($\\sec\\theta = \\sqrt{1 + 0.16} = 1.07703$).<br>&bull; Alternatively '
              '$V_{\\max} = H_{\\max}\\tan\\theta = 1750(0.4) = 700.0\\text{ kN}$:<br>$$T_{\\max} = \\sqrt{H_{\\max}^2 '
              '+ V_{\\max}^2} = \\sqrt{1750^2 + 700^2} = 1750\\sqrt{1.16} = 1884.81\\text{ kN}$$<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">Greatest Girder BM $= 1924.50\\text{ kN}\\cdot\\text{m}$ (at $21.13\\text{ m}$); '
              'Max Cable Tension $T_{\\max} = 1884.81\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2024 Q.5 (b) OR)',
  'figure_image': '/images/sa-1/snippets/2024-Q5b_OR.png',
  'id': '2024-Q5b_OR',
  'marks': 10,
  'pi': '1.5.2',
  'q_no': 'Q.5 (b) OR',
  'question': 'A suspension cable of 60 m span and 6 m dip is stiffened by a three-hinged girder. The dead load of the '
              'girder and the deck is 8 kN/m. Find Shear force and bending moment in the girder at a section 10 m from '
              'left hand hinge when a concentrated load of 100 kN is placed at 8 m from the left end. Also find the '
              'maximum tension in the cable.',
  'rep_frequency': '100% Guaranteed (5/5 Papers)',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2024_q5b_or_cable.png" alt="Elevation '
              '&amp; Loading Diagram for 60 m Span Suspension Bridge — Nov 2024 Q.5(b) OR" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Elevation &amp; Loading Diagram for 60 m Span '
              'Suspension Bridge — Nov 2024 Q.5(b) OR</span></div>\n'
              '<div class="sol-heading">1. Cable Horizontal Thrust & Simple Beam Responses:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Bridge Data:</strong> Span $L = 60\\text{ m}$, dip $h = 6\\text{ m}$, dead load $w_d = '
              '8\\text{ kN/m}$. Moving point load $W = 100\\text{ kN}$ at $x_1 = 8\\text{ m}$ from left hinge; target '
              'section at $x = 10\\text{ m}$.</li>\n'
              '  <li><strong>Horizontal Thrust in Cable:</strong><br>&bull; Dead load thrust: $H_D = \\frac{w_d L^2}{8 '
              'h} = \\frac{8(60)^2}{8(6)} = 600.0\\text{ kN}$ (carried purely by cable; zero girder BM/SF).<br>&bull; '
              'Live load simple beam reaction: $V_{B,0} = \\frac{W x_1}{L} = \\frac{100(8)}{60} = 13.333\\text{ kN} \\implies M_{0,C} = V_{B,0}\\left(\\frac{L}{2}\\right) = '
              '13.333(30) = 400.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Live load thrust ($M_C = 0$): $H_L = '
              '\\frac{M_{0,C}}{h} = \\frac{400.0}{6} = 66.667\\text{ kN}$ (Formula check: $\\frac{W x_1}{2h} = '
              '\\frac{100(8)}{12} = 66.67\\text{ kN}$).<br>&bull; Total horizontal thrust: $H = H_D + H_L = 600.0 + '
              '66.67 = 666.67\\text{ kN}$.</li>\n'
              '  <li><strong>Simple Beam BM ($M_0$) &amp; SF ($V_0$) at Section $x = 10\\text{ m}$:</strong><br>&bull; '
              'Left reaction $V_{A,0} = \\frac{W(L - x_1)}{L} = \\frac{100(60 - 8)}{60} = 86.667\\text{ kN}$.<br>&bull; $M_0 = V_{A,0} x - W(x - x_1) = V_{A,0}(10) - '
              '100(10 - 8) = 866.67 - 200 = +666.67\\text{ kN}\\cdot\\text{m}$.<br>&bull; $V_0 = V_{A,0} - W = 86.67 - 100 = '
              '-13.333\\text{ kN}$.</li>\n'
              '</ul><div class="sol-heading">2. Girder BM, SF at $x = 10\\text{ m}$ & Maximum Cable Tension:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Cable Dip &amp; Slope at $x = 10\\text{ m}$:</strong><br>&bull; $y_{10} = \\frac{4h}{L^2} x(L - x) = '
              '\\frac{4(6)}{60^2}(10)(50) = \\frac{24(500)}{3600} = 3.333\\text{ m}$.<br>&bull; $\\tan\\theta_{10} = '
              '\\frac{4h}{L^2}(L - 2x) = \\frac{24}{3600}(60 - 20) = \\frac{960}{3600} = 0.2667$.</li>\n'
              '  <li><strong>Net Girder Bending Moment &amp; Shear Force at $x = 10\\text{ m}$:</strong><br>&bull; '
              '$M_{10} = M_0 - H_L y_{10} = 666.67 - 66.67(3.333) = 666.67 - 222.22 = +444.44\\text{ '
              'kN}\\cdot\\text{m}$ (sagging).<br>&bull; Uniform upward hanger pull due to $H_L$: $q = \\frac{8 H_L '
              'h}{L^2} = \\frac{8(66.67)(6)}{3600} = 0.8889\\text{ kN/m}$ (reduces girder end reactions by '
              '$\\frac{qL}{2} = 26.67\\text{ kN}$).<br>&bull; $V_{10} = V_0 - H_L \\tan\\theta_{10} = -13.33 - '
              '66.67(0.2667) = -13.33 - 17.78 = -31.11\\text{ kN}$ (Check via hanger pull: $-13.33 - 26.67 + '
              '0.8889(10) = -31.11\\text{ kN}$).</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Cable Tension ($T_{\\max}$ at '
              'Supports):</strong><br>&bull; $\\tan\\theta_{\\text{sup}} = \\frac{4h}{L} = \\frac{24}{60} = 0.40 '
              '\\implies V_{\\max} = H\\tan\\theta_{\\text{sup}} = 666.67(0.40) = 266.67\\text{ kN}$.<br>$$T_{\\max} = '
              'H\\sqrt{1 + \\tan^2\\theta_{\\text{sup}}} = 666.67\\sqrt{1 + 0.16} = 666.67 \\times 1.07703 = '
              '718.02\\text{ kN}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$M_{10} = +444.44\\text{ kN}\\cdot\\text{m}, V_{10} = -31.11\\text{ kN}$; '
              '$T_{\\max} = 718.02\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2024'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_static_kinematic_indeterminacy',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2023 Q.1 (a))',
  'figure_image': '/images/sa-1/snippets/2023-Q1a.png',
  'id': '2023-Q1a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.1 (a)',
  'question': 'Determine static and kinematic indeterminacy of structures Figure 01: Figure 1(a) plane truss, Figure '
              '1(b) portal frame.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2023_q1a_indet.png" alt="Exam '
              'Geometry &amp; Closed-Loop Identification — Nov 2023 Q.1(a)" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Exam Geometry &amp; Closed-Loop Identification — Nov 2023 '
              'Q.1(a)</span></div>\n'
              '<div class="sol-heading">1. Static Indeterminacy ($D_s$) Assessment (Figure-01, S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Pin-Jointed Truss with Two X-Braced Panels:</strong><br>&bull; Joints: $5$ '
              'bottom chord joints $+ 3$ top chord joints $= j = 8$.<br>&bull; Members: $4$ bottom + $2$ top + $3$ '
              'verticals + $2$ outer inclined + $4$ crossing diagonals $= m = 15$ (no pin joint at the X '
              'intersections).<br>&bull; Supports: Left hinge ($r_L = 2$) and right hinge ($r_R = 2$) shown $\\implies '
              'r = 4$ (note: if the right support is treated as a roller, $r = 3$).<br>&bull; With $r = 4$: $D_{se} = '
              'r - 3 = 1$, $D_{si} = m + 3 - 2j = 15 + 3 - 16 = 2 \\implies D_s = m + r - 2j = 15 + 4 - 16 = '
              '3$.<br>&bull; (If right support is taken as a roller with $r = 3$: $D_{se} = 0, D_{si} = 2 \\implies '
              'D_s = 2$.)</li>\n'
              '  <li><strong>Figure 1(b) Two-Story Portal Frame (2-Bay Upper Story):</strong><br>&bull; Supports: Left '
              'base fixed ($r_A = 3$), right base hinged ($r_B = 2$) $\\implies r = 3 + 2 = 5$.<br>&bull; Members '
              '&amp; Joints: $2$ lower columns + $2$ first-floor beam segments + $3$ upper columns + $2$ roof beam '
              'segments $= m = 9$; joints $j = 2 + 3 + 3 = 8$; closed loops $C = 2$; internal hinges $R_r = '
              '0$.<br>&bull; External indeterminacy: $D_{se} = r - 3 = 5 - 3 = 2$. Internal indeterminacy: $D_{si} = '
              '3C = 3(2) = 6$.<br>&bull; Total $D_s = 3m + r - 3j = 3(9) + 5 - 3(8) = 27 + 5 - 24 = 8$.</li>\n'
              '</ul><div class="sol-heading">2. Kinematic Indeterminacy ($D_k$) Assessment:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Plane Truss:</strong> Each unrestrained joint has $2$ translational '
              'DOFs:<br>&bull; With $r = 4$ (both hinged): $D_k = 2j - r = 2(8) - 4 = 12$. (With $r = 3$: $D_k = 16 - '
              '3 = 13$.)</li>\n'
              '  <li class="sol-item-final"><strong>Figure 1(b) Two-Story Portal Frame:</strong><br>&bull; Neglecting '
              'axial deformations: $D_k = 3j - r - m = 3(8) - 5 - 9 = 10$ ($1$ hinged base rotation + $6$ upper joint '
              'rotations + $2$ horizontal story sways + $1$ vertical translation of the central upper column '
              'line).<br>&bull; Considering axial deformations: $D_k = 3j - r = 3(8) - 5 = 19$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">1(a) '
              'Truss: $D_s = 3, D_k = 12$ ($r=4$) [or $D_s = 2, D_k = 13$ if $r=3$]; 1(b) Frame: $D_s = 8, D_k = 10$ '
              '(inext.)</span></li>\n'
              '</ul>',
  'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
  'type': 'Theory',
  'unit': 1,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2023 Q.1 (b))',
  'figure_image': '/images/sa-1/snippets/2023-Q1b.png',
  'id': '2023-Q1b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.1 (b)',
  'question': 'Determine all the reaction components and draw shear and moment diagrams for the beam shown in '
              'Figure-02, using Consistent deformation method. E and I are constant.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Static Indeterminacy & Primary Cantilever Structure (Figure-02):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Geometry &amp; Loading:</strong> Two-span beam $ABC$ fixed at $A$, with rollers at $B$ '
              'and $C$.<br>&bull; Span $AB = 2 + 2 = 4\\text{ m}$ carrying $W_1 = 20\\text{ kN}$ at $2\\text{ m}$ from '
              '$A$.<br>&bull; Span $BC = 2 + 3 = 5\\text{ m}$ carrying $W_2 = 10\\text{ kN}$ at $2\\text{ m}$ from $B$ '
              '($x = 6\\text{ m}$ from $A$, $3\\text{ m}$ from $C$). Total length $L = 9\\text{ m}$, $EI = '
              '\\text{Const.}$</li>\n'
              '  <li><strong>Redundant Selection:</strong> For vertical loads, unknowns are $M_A, R_A, R_B, R_C$ ($4$ '
              'unknowns vs $2$ equations $\\implies D_s = 2$). Release upward roller reactions $R_B$ and $R_C$ to get '
              'cantilever $ABC$ fixed at $A$.</li>\n'
              '  <li><strong>Downward Load Deflections on Cantilever $ABC$ (Using $\\Delta(x) = \\sum \\frac{W_i a_i^2}{6EI}(3x - a_i)$):</strong><br>&bull; Load $M_L(x)$ ($0 \\le x \\le 9\\text{ m}$ from $A$): $M_L(x) = '
              '-20\\langle 2 - x \\rangle - 10\\langle 6 - x \\rangle$.<br>&bull; At $B$ ($x = L_{AB} = 4\\text{ '
              'm}$):<br>$$\\Delta_{BL} = \\frac{20(2)^2}{6EI}[3(4) - 2] + \\frac{10(4)^2}{6EI}[3(6) - 4] = '
              '\\frac{80(10)}{6EI} + \\frac{160(14)}{6EI} = \\frac{800 + 2240}{6EI} = \\frac{3040}{6EI} = '
              '\\frac{506.67}{EI}\\;(\\downarrow)$$<br>&bull; At $C$ ($x = L_{AC} = 9\\text{ m}$):<br>$$\\Delta_{CL} = '
              '\\frac{20(2)^2}{6EI}[3(9) - 2] + \\frac{10(6)^2}{6EI}[3(9) - 6] = \\frac{80(25)}{6EI} + '
              '\\frac{360(21)}{6EI} = \\frac{2000 + 7560}{6EI} = \\frac{9560}{6EI} = '
              '\\frac{1593.33}{EI}\\;(\\downarrow)$$</li>\n'
              '</ul><div class="sol-heading">2. Flexibility Coefficients & Compatibility Equations:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Flexibility Coefficients (upward unit loads at $B$ and $C$):</strong><br>&bull; $f_{BB} = '
              '\\frac{L_{AB}^3}{3EI} = \\frac{4^3}{3EI} = \\frac{64}{3EI} = \\frac{21.333}{EI}$.<br>&bull; $f_{BC} = '
              'f_{CB} = \\frac{L_{AB}^2}{6EI}(3 L_{AC} - L_{AB}) = \\frac{16}{6EI}[3(9) - 4] = \\frac{368}{6EI} = '
              '\\frac{61.333}{EI}$.<br>&bull; $f_{CC} = \\frac{L_{AC}^3}{3EI} = \\frac{9^3}{3EI} = \\frac{729}{3EI} = '
              '\\frac{243.000}{EI}$.</li>\n'
              '  <li><strong>Simultaneous Compatibility Equations ($f_{BB} R_B + f_{BC} R_C = \\Delta_{BL}$ and $f_{CB} R_B + f_{CC} R_C = \\Delta_{CL}$):</strong><br>$$21.333 R_B + 61.333 R_C = 506.667 \\quad \\text{--- (i)}$$<br>$$61.333 '
              'R_B + 243.000 R_C = 1593.333 \\quad \\text{--- (ii)}$$<br>&bull; $\\det = f_{BB} f_{CC} - f_{BC}^2 = 21.333(243) - 61.333^2 = 5184 '
              '- 3761.778 = 1422.222$.<br>&bull; $R_B = \\frac{\\Delta_{BL} f_{CC} - \\Delta_{CL} f_{BC}}{\\det} = \\frac{506.667(243) - 1593.333(61.333)}{1422.222} = '
              '\\frac{25395.56}{1422.222} = 17.856\\text{ kN}\\;(\\uparrow)$.<br>&bull; $R_C = \\frac{f_{BB} \\Delta_{CL} - f_{BC} \\Delta_{BL}}{\\det} = \\frac{21.333(1593.333) '
              '- 61.333(506.667)}{1422.222} = \\frac{2915.56}{1422.222} = 2.050\\text{ kN}\\;(\\uparrow)$.</li>\n'
              '</ul><div class="sol-heading">3. Remaining Reactions, SFD, BMD & Contraflexure:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Equilibrium Reactions &amp; Support Moments:</strong><br>&bull; $R_A = (W_1 + W_2) - (R_B + R_C) = (20 + 10) - '
              '(17.856 + 2.050) = 10.094\\text{ kN}\\;(\\uparrow)$, $H_A = 0$.<br>&bull; $M_A = R_B L_{AB} + R_C L_{AC} - W_1 a_1 - W_2 a_2 = R_B(4) + R_C(9) - '
              '20(2) - 10(6) = 71.425 + 18.450 - 40 - 60 = -10.125\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; '
              '$M_B = R_C L_{BC} - W_2(a_2 - L_{AB}) = R_C(5) - 10(2) = 10.250 - 20 = -9.750\\text{ kN}\\cdot\\text{m}$ (hogging); $M_C = 0$.<br>&bull; '
              '<em>Three-Moment Check:</em> $8M_A + 4M_B = 8(-10.125) + 4(-9.75) = -120 = -\\frac{3(20)(4)^2}{8}$ '
              '(Verified).</li>\n'
              '  <li><strong>Salient SFD, BMD &amp; Contraflexure Values:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Location ($x$ from $A$)</th><th>Shear Force $V$ (kN)</th><th>Bending Moment $M$ '
              '($\\text{kN}\\cdot\\text{m}$)</th><th>Contraflexure ($M=0$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$A$ ($x = 0$)</td><td>$+10.094$</td><td>$-10.125$</td><td>—</td></tr>\n'
              '        <tr><td>Load $20\\text{ kN}$ ($x = 2\\text{ m}$)</td><td>$+10.094 \\to -9.906$</td><td>$-10.125 '
              '+ 10.094(2) = +10.063$</td><td>$1.003\\text{ m}$ &amp; $3.016\\text{ m}$ from $A$</td></tr>\n'
              '        <tr><td>$B$ ($x = 4\\text{ m}$)</td><td>$-9.906 \\to '
              '+7.950$</td><td>$-9.750$</td><td>—</td></tr>\n'
              '        <tr><td>Load $10\\text{ kN}$ ($x = 6\\text{ m}$)</td><td>$+7.950 \\to -2.050$</td><td>$2.050(3) '
              '= +6.150$</td><td>$5.226\\text{ m}$ from $A$ ($1.226\\text{ m}$ right of $B$)</td></tr>\n'
              '        <tr><td>$C$ ($x = 9\\text{ m}$)</td><td>$-2.050$</td><td>$0$</td><td>—</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = 10.09\\text{ kN}, R_B = '
              '17.86\\text{ kN}, R_C = 2.05\\text{ kN}$; $M_A = -10.13, M_B = -9.75\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_consistent_deformation_beams_frames',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2023 Q.1 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2023-Q1c_OR.png',
  'id': '2023-Q1c_OR',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.1 (c) OR',
  'question': 'Analyze the frame shown in Figure 03 by Consistent deformation method. Determine all the reaction '
              'components and draw bending moment diagram on tension side.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Frame Geometry, Indeterminacy & Primary Cantilever Frame '
              '(Figure-03):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Frame Parameters:</strong> Portal frame $ABCD$ with fixed base $A(0,0)$, columns $AB = CD '
              '= 4\\text{ m}$, horizontal beam $BC = 4\\text{ m}$, hinged base $D(4,0)$, uniform $EI$. Vertical point '
              'load $W = 20\\text{ kN}$ downward on beam $BC$ at $1\\text{ m}$ from $B$ ($3\\text{ m}$ from '
              '$C$).</li>\n'
              '  <li><strong>Redundants &amp; Sign Convention:</strong> $r = 3 + 2 = 5 \\implies D_s = 5 - 3 = 2$. '
              'Release hinged base $D$, taking $H_D$ (acting leftward, resisting outward spread) and $V_D$ (upward) as '
              'redundants.<br>&bull; Let moments producing tension on the <em>inside</em> face of the frame (right of '
              '$AB$, bottom of $BC$, left of $CD$) be positive ($+$).</li>\n'
              '  <li><strong>Bending Moment Equations ($M_0$, $m_H$, $m_V$):</strong><br>&bull; Column $CD$ ($y$ from '
              '$D=0$ to $h=4$): $M_0 = 0$, $m_H = -y$ (outside tension), $m_V = 0$.<br>&bull; Beam $BC$ ($u$ from '
              '$C=0$ to $L=4$): $M_0 = 0$ for $0 \\le u \\le 3$ and $M_0 = -W(u - b) = -20(u - 3)$ for $3 \\le u \\le 4$ (tension '
              'top/outside); $m_H = -h = -4$, $m_V = +u$ (sagging).<br>&bull; Column $AB$ ($s$ from $B=0$ to $h=4$): $M_0 = '
              '-W a = -20(1) = -20$ (tension left/outside); $m_H = -(h - s) = -(4 - s)$, $m_V = +L = +4$.</li>\n'
              '</ul><div class="sol-heading">2. Load Displacements & Flexibility Matrix ($\\int \\frac{M_i '
              'm_j}{EI}\\,ds$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Load Displacements at $D$ ($\\Delta_{HL} = \\int \\frac{M_0 m_H}{EI}\\,ds$, $\\Delta_{VL} '
              '= \\int \\frac{M_0 m_V}{EI}\\,ds$):</strong><br>&bull; $\\Delta_{HL} = \\frac{1}{EI}\\left[\\int_3^4 '
              '(-20(u-3))(-4)\\,du + \\int_0^4 (-20)(-(4-s))\\,ds\\right] = '
              '\\frac{1}{EI}\\left[80\\left(\\frac{1}{2}\\right) + 20\\left(\\frac{16}{2}\\right)\\right] = \\frac{40 '
              '+ 160}{EI} = \\frac{200.0}{EI}$.<br>&bull; $\\Delta_{VL} = \\frac{1}{EI}\\left[\\int_3^4 '
              '(-20(u-3))(u)\\,du + \\int_0^4 (-20)(4)\\,ds\\right] = \\frac{1}{EI}\\left[-20\\left(\\frac{u^3}{3} - '
              '\\frac{3u^2}{2}\\right)_3^4 - 320\\right] = \\frac{-36.667 - 320}{EI} = -\\frac{356.667}{EI}$.</li>\n'
              '  <li><strong>Flexibility Coefficients ($f_{ij} = \\int \\frac{m_i m_j}{EI}\\,ds$):</strong><br>&bull; '
              '$f_{HH} = \\frac{1}{EI}\\left[\\int_0^4 (-y)^2\\,dy + \\int_0^4 (-4)^2\\,du + \\int_0^4 '
              '(-(4-s))^2\\,ds\\right] = \\frac{21.333 + 64 + 21.333}{EI} = \\frac{106.667}{EI}$.<br>&bull; $f_{HV} = '
              'f_{VH} = \\frac{1}{EI}\\left[0 + \\int_0^4 (-4)(u)\\,du + \\int_0^4 (-(4-s))(4)\\,ds\\right] = '
              '\\frac{-32 - 32}{EI} = -\\frac{64.0}{EI}$.<br>&bull; $f_{VV} = \\frac{1}{EI}\\left[0 + \\int_0^4 '
              'u^2\\,du + \\int_0^4 4^2\\,ds\\right] = \\frac{21.333 + 64}{EI} = \\frac{85.333}{EI}$.</li>\n'
              '  <li><strong>Solve Compatibility Equations ($f_{HH} H_D + f_{HV} V_D = -\\Delta_{HL}$ and $f_{VH} H_D + f_{VV} V_D = -\\Delta_{VL}$):</strong><br>$$106.667 H_D - 64.0 V_D = -200.0 \\quad \\text{--- (i)}$$<br>$$-64.0 H_D + 85.333 V_D '
              '= +356.667 \\quad \\text{--- (ii)}$$<br>&bull; Determinant $D = f_{HH} f_{VV} - f_{HV}^2 = 106.667(85.333) - (-64)^2 = 9102.222 - '
              "4096 = 5006.222$. Solving by Cramer's rule:<br>$$H_D = \\frac{(-\\Delta_{HL}) f_{VV} - (-\\Delta_{VL}) f_{HV}}{D} = \\frac{(-200)(85.333) - "
              '(356.667)(-64)}{5006.222} = \\frac{5760}{5006.222} = +1.151\\text{ kN (leftward)}$$<br>$$V_D = '
              '\\frac{f_{HH}(-\\Delta_{VL}) - f_{HV}(-\\Delta_{HL})}{D} = \\frac{106.667(356.667) - (-64)(-200)}{5006.222} = \\frac{25244.44}{5006.222} = +5.043\\text{ kN '
              '(upward)}$$</li>\n'
              '</ul><div class="sol-heading">3. All Support Reactions & Bending Moments (Tension Side):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Reactions at $A$:</strong> $H_A = H_D = 1.151\\text{ kN}$ (rightward, balancing $H_D$ '
              'leftward); $V_A = W - V_D = 20 - 5.043 = 14.957\\text{ kN}$ (upward).</li>\n'
              '  <li><strong>Final Bending Moments (Inside-Tension Positive / Outside-Tension '
              'Indicated):</strong><br>&bull; At hinged base $D$: $M_D = 0$.<br>&bull; At corner $C$: $M_C = H_D h = '
              '1.151(4) = 4.602\\text{ kN}\\cdot\\text{m}$ (tension on outer face of frame: right of $CD$ / top of '
              '$BC$).<br>&bull; Under $20\\text{ kN}$ load ($u = b = 3\\text{ m}$ from $C$): $M_{\\text{load}} = V_D b - '
              'H_D h = 5.043(3) - 1.151(4) = 15.128 - 4.602 = 10.526\\text{ kN}\\cdot\\text{m}$ (sagging, tension bottom/inside of '
              '$BC$).<br>&bull; At corner $B$: $M_B = H_D h + W a - V_D L = 4.602 + 20 - 20.170 = 4.432\\text{ '
              'kN}\\cdot\\text{m}$ (tension outside: top of $BC$ / left of $AB$).<br>&bull; At fixed base $A$: $M_A = '
              'W a - V_D L = 20(1) - 5.043(4) = 20 - 20.170 = -0.170\\text{ kN}\\cdot\\text{m}$ (tension inside/right of $AB$).</li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H_D = 1.15\\text{ '
              'kN}\\;(\\leftarrow), H_A = 1.15\\text{ kN}\\;(\\rightarrow), V_D = 5.04\\text{ kN}\\;(\\uparrow), V_A = '
              '14.96\\text{ kN}\\;(\\uparrow)$; $M_A = -0.17, M_B = +4.43, M_{\\text{load}} = -10.53, M_C = '
              '+4.60\\text{ kN}\\cdot\\text{m}$ (outside $+$)</span></li>\n'
              '</ul>',
  'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2023 Q.2 (a))',
  'figure_image': '/images/sa-1/snippets/2023-Q2a.png',
  'id': '2023-Q2a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.2 (a)',
  'question': 'Explain with example on "consideration of Lack of fit, Sinking of support and Temperature effect in '
              'truss".',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Governing Compatibility Concepts (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) Lack of Fit in Indeterminate Trusses:</strong> If a redundant member $j$ is '
              'fabricated longer by $+\\Delta L$ (or shorter by $-\\Delta L$) than its theoretical geometric length '
              '$L$, forcing it into the truss induces self-straining forces even without external loads.<br>&bull; '
              'Compatibility equation: $\\sum \\frac{P k L}{AE} + X \\sum \\frac{k^2 L}{AE} + \\Delta L = 0 \\implies '
              'X = -\\frac{\\Delta L}{\\sum \\frac{k^2 L}{AE}}$ (when external loads $P = 0$).</li>\n'
              '  <li><strong>(ii) Sinking (Settlement) of Support:</strong> When a redundant support yields downward '
              'by a prescribed amount $\\delta_s$, the net displacement at that support equals $\\delta_s$ instead of '
              'zero.<br>&bull; Compatibility equation: $\\Delta_{jL} + R_j \\delta_{jj} = -\\delta_s$ (with upward '
              'positive) $\\implies \\sum \\frac{P k L}{AE} + R_j \\sum \\frac{k^2 L}{AE} = \\delta_s$ (when positive '
              'unit load acts in the settlement direction).</li>\n'
              '  <li><strong>(iii) Temperature Variation in Trusses:</strong> A uniform temperature rise $+\\Delta T$ '
              '(or drop $-\\Delta T$) produces free thermal strain $\\Delta L_t = \\alpha\\,\\Delta T\\,L$ in affected '
              'members ($\\alpha =$ coefficient of thermal expansion).<br>&bull; In a <em>determinate</em> truss, '
              'thermal expansion produces displacements without stresses; in an <em>indeterminate</em> truss, '
              'restraints induce locked-in forces:<br>$$\\sum k (\\alpha\\,\\Delta T\\,L) + X \\sum \\frac{k^2 L}{AE} '
              '= 0 \\implies X = -\\frac{\\sum k\\,\\alpha\\,\\Delta T\\,L}{\\sum \\frac{k^2 L}{AE}}$$</li>\n'
              '</ul><div class="sol-heading">2. Illustrative Numerical Example (1st-Degree Indeterminate '
              'Truss):</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><strong>Worked Mini-Example:</strong> Consider the 1-bay cross-braced '
              'truss ($4\\text{ m} \\times 3\\text{ m}$, $AE = 20000\\text{ kN}$, $\\sum k^2 L = 17.28\\text{ m}$, '
              '$k_{BD} = +1$) subjected to (a) diagonal $BD$ made $2\\text{ mm}$ too short ($\\Delta L = -0.002\\text{ '
              'm}$) and (b) temperature rise $\\Delta T = +30^\\circ\\text{C}$ ($\\alpha = 12\\times '
              '10^{-6}/^\\circ\\text{C}$) in $BD$ ($L = 5\\text{ m}$):<br>&bull; <em>Lack of fit force:</em> '
              '$X_{\\text{fit}} = -\\frac{(-0.002) \\times 20000}{17.28} = +2.31\\text{ kN}$ (tension in '
              '$BD$).<br>&bull; <em>Temperature force:</em> $\\Delta L_t = (12\\times 10^{-6})(30)(5) = +0.0018\\text{ '
              'm} \\implies X_{\\text{temp}} = -\\frac{(+0.0018)\\times 20000}{17.28} = -2.08\\text{ kN}$ (compression '
              'in $BD$).<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">Compatibility handles $\\Delta L$, $\\delta_s$, and $\\alpha\\Delta T L$ in the '
              'single consistent deformation framework</span></li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. S. Ramamrutham Ch. 3 Square Frame Benchmark Example:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Textbook Square Frame Check:</strong> In a pin-jointed square frame $ABCD$ with crossing '
              'diagonals $AC$ and $BD$ ($D_{si} = 1$), if diagonal $AC$ is fabricated short by $\\delta$ and forced '
              'into place under tensile force $+X$, opposite diagonal $BD$ also develops tensile force $+X$, while all '
              'four perimeter bars carry compressive forces $-X/\\sqrt{2}$.</li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Theory',
  'unit': 2,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_moment_equation',
  'co': 'CO3',
  'figure_caption': 'Original Question Paper (2023 Q.2 (b))',
  'figure_image': '/images/sa-1/snippets/2023-Q2b.png',
  'id': '2023-Q2b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.2 (b)',
  'question': 'Analyze the simply supported continuous beam shown in Figure-04. Draw Shear Force diagram and Bending '
              'moment diagram. EI is constant. Length of span AB=BC=CD=4m and BE=2m. Use Three Moment Equation method.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2023_q2b_beam_sfd_bmd.png" '
              'alt="Equal-Span Continuous Beam ABCD — Loading, SFD &amp; Tension-Side BMD — Nov 2023 Q.2(b)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Equal-Span Continuous Beam '
              'ABCD — Loading, SFD &amp; Tension-Side BMD — Nov 2023 Q.2(b)</span></div>\n'
              '<div class="sol-heading">1. Continuous Beam Geometry & Loading Terms (Figure-04):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Span Configuration:</strong> Three-span continuous beam $ABCD$ on four simple/roller '
              'supports ($M_A = 0, M_D = 0$, $EI = \\text{Constant}$).<br>&bull; Span $AB = L_1 = 4\\text{ m}$ '
              'carrying UDL $w_1 = 4\\text{ kN/m}$ ($M_{0,AB} = \\frac{w_1 L_1^2}{8} = \\frac{4(4)^2}{8} = +8.0\\text{ '
              'kN}\\cdot\\text{m}$).<br>&bull; Span $BC = L_2 = 4\\text{ m}$ carrying central point load $W = '
              '20\\text{ kN}$ at $E$ ($BE = 2\\text{ m}$, $M_{0,BC} = \\frac{W L_2}{4} = \\frac{20(4)}{4} = +20.0\\text{ '
              'kN}\\cdot\\text{m}$).<br>&bull; Span $CD = L_3 = 4\\text{ m}$ carrying UDL $w_3 = 2\\text{ kN/m}$ '
              '($M_{0,CD} = \\frac{w_3 L_3^2}{8} = \\frac{2(4)^2}{8} = +4.0\\text{ kN}\\cdot\\text{m}$).</li>\n'
              '  <li><strong>Elastic Weight ($\\frac{6a\\bar{x}}{L}$) Terms:</strong><br>&bull; Span $AB$: '
              '$\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{w_1 L_1^3}{4} = \\frac{4(4)^3}{4} = 64.0$.<br>&bull; Span $BC$: '
              '$\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{3 W L_2^2}{8} = \\frac{3(20)(4)^2}{8} = 120.0$.<br>&bull; Span '
              '$CD$: $\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{w_3 L_3^3}{4} = \\frac{2(4)^3}{4} = 32.0$.</li>\n'
              '</ul><div class="sol-heading">2. Three Moment Equations & Support Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>For Spans $AB$ &amp; $BC$ ($M_A = 0$):</strong><br>$$M_A L_1 + 2 M_B(L_1 + L_2) + M_C L_2 = -\\left(\\frac{6a_1\\bar{x}_1}{L_1} + \\frac{6a_2\\bar{x}_2}{L_2}\\right)$$<br>$$0 + 2 M_B (4 + 4) + M_C (4) = -(64 + '
              '120) \\implies 16 M_B + 4 M_C = -184 \\implies 4 M_B + M_C = -46.0 \\quad \\text{--- (i)}$$</li>\n'
              '  <li><strong>For Spans $BC$ &amp; $CD$ ($M_D = 0$):</strong><br>$$M_B L_2 + 2 M_C(L_2 + L_3) + M_D L_3 = -\\left(\\frac{6a_2\\bar{x}_2}{L_2} + \\frac{6a_3\\bar{x}_3}{L_3}\\right)$$<br>$$M_B(4) + 2 M_C (4 + 4) + 0 = -(120 + '
              '32) \\implies 4 M_B + 16 M_C = -152 \\implies M_B + 4 M_C = -38.0 \\quad \\text{--- (ii)}$$</li>\n'
              '  <li><strong>Solving Simultaneous Equations:</strong> Multiply (ii) by 4 ($4M_B + 16M_C = -152$) and '
              'subtract (i):<br>$$15 M_C = -106.0 \\implies M_C = -7.067\\text{ kN}\\cdot\\text{m}$$<br>$$M_B = -38.0 '
              '- 4(-7.067) = -9.733\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '</ul><div class="sol-heading">3. Support Reactions, SFD, BMD & Contraflexure:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Support Reactions (Using $V_{\\text{left}} = V_{\\text{left},0} + \\frac{M_R - M_L}{L}$):</strong><br>&bull; Span $AB$: $R_A = \\frac{w_1 L_1}{2} + \\frac{M_B - M_A}{L_1} = \\frac{4(4)}{2} + '
              '\\frac{-9.733 - 0}{4} = 8 - 2.433 = 5.567\\text{ kN}$; $V_{BL} = w_1 L_1 - R_A = 16 - 5.567 = 10.433\\text{ kN}$.<br>&bull; '
              'Span $BC$: $V_{BR} = \\frac{W}{2} + \\frac{M_C - M_B}{L_2} = 10 + \\frac{-7.067 - (-9.733)}{4} = 10.667\\text{ kN}$; $V_{CL} = W - V_{BR} = 20 - 10.667 = '
              '9.333\\text{ kN} \\implies R_B = V_{BL} + V_{BR} = 21.100\\text{ kN}$.<br>&bull; Span $CD$: $V_{CR} = \\frac{w_3 L_3}{2} + \\frac{M_D - M_C}{L_3} = \\frac{2(4)}{2} + '
              '\\frac{0 - (-7.067)}{4} = 5.767\\text{ kN}$; $R_D = w_3 L_3 - V_{CR} = 8 - 5.767 = 2.233\\text{ kN} \\implies R_C = V_{CL} + V_{CR} = '
              '15.100\\text{ kN}$.<br>&bull; Check: $\\sum R = 5.567 + 21.100 + 15.100 + 2.233 = 44.000\\text{ kN} = '
              '16 + 20 + 8$ (Exact).</li>\n'
              '  <li><strong>Salient SFD, BMD &amp; Contraflexure Summary:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Span / Section</th><th>Shear Force (kN)</th><th>Bending Moment '
              '($\\text{kN}\\cdot\\text{m}$)</th><th>Contraflexure ($M=0$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$AB$ peak ($x = 1.39\\text{ m}$ from $A$)</td><td>$0$</td><td>$\\frac{5.567^2}{2(4)} = '
              '+3.87$</td><td>$x = 2.78\\text{ m}$ from $A$</td></tr>\n'
              '        <tr><td>Support $B$</td><td>$-10.43 \\to +10.67$</td><td>$-9.73$</td><td>—</td></tr>\n'
              '        <tr><td>$BC$ load $E$ ($x = 2\\text{ m}$ from $B$)</td><td>$+10.67 \\to -9.33$</td><td>$-9.73 + '
              '10.67(2) = +11.60$</td><td>$0.91\\text{ m}$ right of $B$, $0.76\\text{ m}$ left of $C$</td></tr>\n'
              '        <tr><td>Support $C$</td><td>$-9.33 \\to +5.77$</td><td>$-7.07$</td><td>—</td></tr>\n'
              '        <tr><td>$CD$ peak ($u = 1.12\\text{ m}$ from $D$)</td><td>$0$</td><td>$\\frac{2.233^2}{2(2)} = '
              '+1.25$</td><td>$u = 2.23\\text{ m}$ from $D$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_B = -9.73, M_C = -7.07\\text{ '
              'kN}\\cdot\\text{m}$; $R_A = 5.57, R_B = 21.10, R_C = 15.10, R_D = 2.23\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
  'type': 'Numerical',
  'unit': 3,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2023 Q.2 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2023-Q2c_OR.png',
  'id': '2023-Q2c_OR',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.2 (c) OR',
  'question': 'Find axial force in the members of a truss shown in Figure-5. A and E is constant. AB=CD=AC=BD=DE=4m.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Static Indeterminacy & Support Reactions (Figure-05):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Geometry ($AE = \\text{Constant}$):</strong> Cantilever truss projecting from wall '
              'hinge $A(0,4)$ and vertical wall roller $C(0,0)$. Members of $4\\text{ m}$ length: $AB, CD, DE, AC, '
              'BD$; diagonal members of length $4\\sqrt{2} = 5.657\\text{ m}$ ($\\sin 45^\\circ = \\cos 45^\\circ = '
              '0.7071$): $AD, BC, BE$. Vertical load $16\\text{ kN}$ acts downward at $E(8,0)$.</li>\n'
              '  <li><strong>Static Indeterminacy &amp; Support Reactions:</strong> Joints $j = 5$ ($A, B, C, D, E$), '
              'members $m = 8$, external support reactions $r = 3$ ($A_x, A_y$ at hinge $A$; $C_x$ at roller '
              '$C$).<br>&bull; $D_s = m + r - 2j = 8 + 3 - 2(5) = 1$ (internally indeterminate to 1st degree due to '
              'cross-bracing $AD, BC$).<br>&bull; $\\sum M_C = 0 \\implies A_x h = W L \\implies A_x(4) = 16(8) \\implies A_x = 32.0\\text{ '
              'kN}\\;(\\leftarrow)$, $C_x = A_x = 32.0\\text{ kN}\\;(\\rightarrow)$, and $A_y = W = 16.0\\text{ '
              'kN}\\;(\\uparrow)$.</li>\n'
              '</ul><div class="sol-heading">2. Primary Truss ($P$-Forces) & Unit Load ($k$-Forces) Table (Redundant '
              '$AD$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Primary Truss $P$-Forces (Cutting Diagonal $AD$, Tension $+$):</strong><br>&bull; Joint '
              '$E$: $P_{BE}\\sin 45^\\circ = W = 16 \\implies P_{BE} = +16\\sqrt{2} = +22.627\\text{ kN}$ (T); $P_{DE} = -P_{BE}\\cos 45^\\circ = '
              '-16.0\\text{ kN}$ (C).<br>&bull; Joint $D$ ($AD$ cut): $P_{BD} = 0$, $P_{CD} = P_{DE} = -16.0\\text{ '
              'kN}$ (C).<br>&bull; Joint $B$: $P_{BC}\\sin 45^\\circ + P_{BE}\\sin 45^\\circ = 0 \\implies P_{BC} = '
              '-16\\sqrt{2} = -22.627\\text{ kN}$ (C); $P_{AB} = -P_{BC}\\cos 45^\\circ + P_{BE}\\cos 45^\\circ = 16 + 16 = +32.0\\text{ kN}$ (T).<br>&bull; Joint $C$: '
              '$P_{AC} + P_{BC}\\sin 45^\\circ = 0 \\implies P_{AC} = +16.0\\text{ kN}$ (T).</li>\n'
              '  <li><strong>Virtual Unit Load $k$-Forces ($X = F_{AD} = +1$ in $AD$):</strong> Self-equilibrating '
              'within square $ABDC$:<br>&bull; $k_{AD} = k_{BC} = +1.0$; $k_{AB} = k_{CD} = k_{BD} = k_{AC} = '
              '-\\frac{1}{\\sqrt{2}} = -0.7071$; tip members $k_{DE} = k_{BE} = 0$.</li>\n'
              '  <li><strong>Consistent Deformation Table ($F = P + k X$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Member</th><th>Length $L$ (m)</th><th>$P$ (kN)</th><th>$k$</th><th>$P k '
              'L$</th><th>$k^2 L$</th><th>Final Force $F$ (kN)</th></tr></thead>\n'
              '      <tbody>\n'
              '        '
              '<tr><td>$AB$</td><td>$4$</td><td>$+32.0$</td><td>$-0.7071$</td><td>$-90.510$</td><td>$2.00$</td><td>$+24.00$ '
              '(T)</td></tr>\n'
              '        '
              '<tr><td>$CD$</td><td>$4$</td><td>$-16.0$</td><td>$-0.7071$</td><td>$+45.255$</td><td>$2.00$</td><td>$-24.00$ '
              '(C)</td></tr>\n'
              '        '
              '<tr><td>$AC$</td><td>$4$</td><td>$+16.0$</td><td>$-0.7071$</td><td>$-45.255$</td><td>$2.00$</td><td>$+8.00$ '
              '(T)</td></tr>\n'
              '        '
              '<tr><td>$BD$</td><td>$4$</td><td>$0$</td><td>$-0.7071$</td><td>$0$</td><td>$2.00$</td><td>$-8.00$ '
              '(C)</td></tr>\n'
              '        '
              '<tr><td>$AD$</td><td>$4\\sqrt{2}$</td><td>$0$</td><td>$+1.0$</td><td>$0$</td><td>$5.657$</td><td>$+11.31$ '
              '(T)</td></tr>\n'
              '        '
              '<tr><td>$BC$</td><td>$4\\sqrt{2}$</td><td>$-22.627$</td><td>$+1.0$</td><td>$-128.000$</td><td>$5.657$</td><td>$-11.31$ '
              '(C)</td></tr>\n'
              '        <tr><td>$DE$</td><td>$4$</td><td>$-16.0$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$-16.00$ '
              '(C)</td></tr>\n'
              '        '
              '<tr><td>$BE$</td><td>$4\\sqrt{2}$</td><td>$+22.627$</td><td>$0$</td><td>$0$</td><td>$0$</td><td>$+22.63$ '
              '(T)</td></tr>\n'
              '        '
              '<tr><td><strong>Sum</strong></td><td>—</td><td>—</td><td>—</td><td><strong>$-218.510$</strong></td><td><strong>$19.314$</strong></td><td>—</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Compatibility Solution ($\\sum \\frac{PkL}{AE} + X\\sum \\frac{k^2 '
              'L}{AE} = 0$):</strong><br>$$X = F_{AD} = -\\frac{-218.510}{19.3137} = \\frac{64(2 + \\sqrt{2})}{8(1 + '
              '\\sqrt{2})} = +8\\sqrt{2} = +11.31\\text{ kN (Tension)}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$F_{AD} = +11.31\\text{ kN (T)}, '
              'F_{BC} = -11.31\\text{ kN (C)}, F_{AB} = +24\\text{ kN (T)}, F_{CD} = -24\\text{ kN (C)}, F_{AC} = '
              '+8\\text{ kN (T)}, F_{BD} = -8\\text{ kN (C)}, F_{DE} = -16\\text{ kN (C)}, F_{BE} = +22.63\\text{ kN '
              '(T)}$</span></li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_trusses',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2023 Q.3 (a))',
  'figure_image': '/images/sa-1/snippets/2023-Q3a.png',
  'id': '2023-Q3a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.3 (a)',
  'question': 'Draw the ILD for forces in the members AD and AC of the truss shown in Figure-6. Find the maximum '
              'forces developed in AC and AD, when udl of intensity 10 kN/m, 30m long moves from left to right on top '
              'chord.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2023_q3a_truss_ild.png" '
              'alt="Influence Line Diagrams for Top Chord AC &amp; Diagonal AD — Nov 2023 Q.3(a)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Influence Line Diagrams for '
              'Top Chord AC &amp; Diagonal AD — Nov 2023 Q.3(a)</span></div>\n'
              '<div class="sol-heading">1. Truss Geometry & Influence Lines for $AC$ and $AD$ (Figure-06):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Properties:</strong> 6 bottom panels of $4\\text{ m}$ each ($L = 24\\text{ m}$), '
              'height $h = 3\\text{ m}$. Moving UDL $w = 10\\text{ kN/m}$ of length $30\\text{ m}$ ($> 24\\text{ m}$, '
              'covers entire span) moves along the <em>top chord</em>. Top joint $A$ is at $x = 4\\text{ m}$, $C$ at '
              '$x = 8\\text{ m}$, bottom joint $D$ at $x = 8\\text{ m}$. Diagonal $AD$ has $\\sin\\theta = '
              '\\frac{3}{5} = 0.60$.</li>\n'
              '  <li><strong>ILD for Top Chord $AC$ (Section cutting $AC, AD, BD$):</strong> Take moment about bottom '
              'joint $D(8, 0)$:<br>$$F_{AC} \\cdot h + M_D = 0 \\implies F_{AC} = -\\frac{M_D}{h} = -\\frac{M_D}{3}\\text{ '
              '(Compression)}$$<br>&bull; Negative triangle from $0$ to $L = 24\\text{ m}$ with apex under $D$ ($x = a = '
              '8\\text{ m}, b = 16\\text{ m}$):<br>$$y_{\\max} = -\\frac{a b}{L h} = -\\frac{8(24 - 8)}{24 \\times 3} = -\\frac{128}{72} = -1.778$$</li>\n'
              '  <li><strong>ILD for Diagonal $AD$ (Top Chord Loaded at $A(4,3)$ and $C(8,3)$):</strong><br>&bull; '
              'Unit load in $[0, 4\\text{ m}]$ (left of $A$): Consider right FBD; diagonal $AD$ slopes down-right so '
              'on right FBD $F_{AD}$ pulls up-left $\\implies F_{AD}\\sin\\theta + R_R = 0 \\implies F_{AD} = -\\frac{R_R}{\\sin\\theta} = '
              '-\\frac{x}{L\\sin\\theta} = -\\frac{x}{24(0.6)}$. At $x = 4\\text{ m}$ ($A$): $y_A = -\\frac{4}{14.4} = -0.278$ (Comp.).<br>&bull; '
              'Unit load in $[8, 24\\text{ m}]$ (right of $C$): Left FBD vertical balance gives $R_L - '
              'F_{AD}\\sin\\theta = 0 \\implies F_{AD} = +\\frac{R_L}{\\sin\\theta} = +\\frac{L - x}{L\\sin\\theta} = +\\frac{24 - x}{14.4}$. At $x = 8\\text{ m}$ ($C$): $y_C = '
              '+\\frac{16}{14.4} = +1.111$ (Tens.).<br>&bull; Zero crossing in loaded panel $AC$ ($4 \\le x \\le '
              '8\\text{ m}$): $x_0 = x_A + p\\left(\\frac{|y_A|}{|y_A| + y_C}\\right) = 4 + 4\\left(\\frac{0.2778}{0.2778 + 1.1111}\\right) = 4.80\\text{ m}$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Forces Under $10\\text{ kN/m}$ UDL ($30\\text{ m}$ '
              'Long):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Max Force in Top Chord $AC$:</strong> Since UDL ($30\\text{ m}$) exceeds span ($L = 24\\text{ '
              'm}$), load entire span ($F_{\\max} = w \\cdot A_{\\text{ILD}}$):<br>$$F_{AC,\\max} = w \\cdot \\left(\\frac{1}{2} L y_{\\max}\\right) = 10 \\times \\left(\\frac{1}{2} \\times 24 \\times '
              '(-1.7778)\\right) = 10 \\times (-21.333) = -213.33\\text{ kN (Compression)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Max Tensile &amp; Compressive Forces in Diagonal $AD$:</strong> '
              'Because the $30\\text{ m}$ UDL is longer than both ILD loops, load each loop individually ($F = w \\cdot \\frac{1}{2} L_{\\text{loop}} y_{\\text{peak}}$):<br>&bull; '
              '<em>Max Tension (load positive loop from $x = 4.8\\text{ m}$ to $24\\text{ m}$, base $L_+ = 19.2\\text{ '
              'm}$):</em><br>$$F_{AD,\\max}^+ = w \\cdot \\left(\\frac{1}{2} L_+ y_C\\right) = 10 \\times \\left(\\frac{1}{2} \\times 19.2 \\times 1.1111\\right) = '
              '10 \\times 10.667 = +106.67\\text{ kN (Tension)}$$<br>&bull; <em>Max Compression (load negative loop '
              'from $0$ to $4.8\\text{ m}$, base $L_- = 4.8\\text{ m}$):</em><br>$$F_{AD,\\max}^- = w \\cdot \\left(\\frac{1}{2} L_- y_A\\right) = 10 \\times '
              '\\left(\\frac{1}{2} \\times 4.8 \\times (-0.2778)\\right) = 10 \\times (-0.667) = -6.67\\text{ kN '
              '(Compression)}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$F_{AC,\\max} = -213.33\\text{ kN (C)}$; $F_{AD,\\max}^+ = +106.67\\text{ kN '
              '(T)}$, $F_{AD,\\max}^- = -6.67\\text{ kN (C)}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_moving_loads_max_bm_derivation',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2023 Q.3 (b))',
  'figure_image': '/images/sa-1/snippets/2023-Q3b.png',
  'id': '2023-Q3b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.3 (b)',
  'question': 'A load of 10 kN/m of length 3m moves from left-to-right on a simply supported beam of 12 m span. Draw '
              'Influence line for RB and SF at section X 3m from left support. Also determine maximum BM and maximum '
              'shear forces at a section X.',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2023_q3b_udl_ild.png" alt="BM ILD '
              '&amp; SF ILD with Shaded Critical UDL Zones — Nov 2023 Q.3(b)" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">BM ILD &amp; SF ILD with Shaded Critical UDL Zones — Nov 2023 '
              'Q.3(b)</span></div>\n'
              '<div class="sol-heading">1. Influence Line Diagrams for $R_B$, $V_X$ and $M_X$ ($L = 12\\text{ m}, x = '
              '3\\text{ m}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Beam &amp; Moving Load Data:</strong> SS beam $AB$ of span $L = 12\\text{ m}$, target '
              'section $X$ at $a = 3\\text{ m}$ from left support $A$ ($b = 9\\text{ m}$ from $B$). Moving UDL $w = '
              '10\\text{ kN/m}$ of length $c = 3\\text{ m}$.</li>\n'
              '  <li><strong>ILD Ordinates Table:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Load Position $z$</th><th>$A$ ($0\\text{ m}$)</th><th>$X^-$ ($3^-\\text{ '
              'm}$)</th><th>$X^+$ ($3^+\\text{ m}$)</th><th>$B$ ($12\\text{ m}$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$R_B$ (kN/kN)</td><td>$0$</td><td>$+0.25$</td><td>$+0.25$</td><td>$+1.00$</td></tr>\n'
              '        <tr><td>$V_X$ (kN/kN)</td><td>$0$</td><td>$-0.25$</td><td>$+0.75$</td><td>$0$</td></tr>\n'
              '        <tr><td>$M_X$ (m)</td><td>$0$</td><td>$+2.25$</td><td>$+2.25$</td><td>$0$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '    &bull; $y_{M_X,\\max} = \\frac{ab}{L} = \\frac{3(9)}{12} = 2.25\\text{ m}$; left slope $= 0.75$, '
              'right slope $= 0.25$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Shear Force & Maximum Bending Moment at Section $X$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Max Positive Shear Force ($V_{X,\\max}^+$):</strong> Place the $c = 3\\text{ m}$ UDL '
              'immediately to the right of $X$ ($z = 3\\text{ m}$ to $6\\text{ m}$):<br>&bull; Ordinates: at $z = '
              '3^+\\text{ m}$, $y_1 = +\\frac{b}{L} = +0.75$; at $z = 6\\text{ m}$, $y_2 = +y_1 \\cdot \\frac{L - (a + c)}{b} = +0.75 \\times \\frac{12 - 6}{9} = '
              '+0.50$.<br>&bull; Area $A_V^+ = \\frac{1}{2}(y_1 + y_2) c = \\frac{1}{2}(0.75 + 0.50)(3) = 1.875\\text{ m} \\implies V_{X,\\max}^+ = w \\cdot A_V^+ = '
              '10(1.875) = +18.75\\text{ kN}$.</li>\n'
              '  <li><strong>Max Negative Shear Force ($V_{X,\\max}^-$):</strong> Place the $3\\text{ m}$ UDL '
              'completely over the left negative loop ($z = 0$ to $3^-\\text{ m}$):<br>&bull; Triangle area $A_V^- = '
              '\\frac{1}{2}\\left(-\\frac{a}{L}\\right) a = \\frac{1}{2}(-0.25)(3) = -0.375\\text{ m} \\implies V_{X,\\max}^- = w \\cdot A_V^- = 10(-0.375) = -3.75\\text{ '
              'kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Bending Moment at $X$ ($M_{X,\\max}$):</strong> Divide the '
              '$c = 3\\text{ m}$ load across $X$ in the span ratio ($\\frac{x_1}{c} = \\frac{a}{L}$, $x_1 : x_2 = 3 : 9$):<br>&bull; $x_1 = '
              'c\\left(\\frac{a}{L}\\right) = 3\\left(\\frac{3}{12}\\right) = 0.75\\text{ m}$ left of $X$ ($z = 2.25\\text{ m}$), $x_2 = c - x_1 = 2.25\\text{ '
              'm}$ right of $X$ ($z = 5.25\\text{ m}$).<br>&bull; Equal edge ordinates: $y_{\\text{edge}} = y_{M_X,\\max}\\left(\\frac{a - x_1}{a}\\right) = '
              '2.25\\left(\\frac{3 - 0.75}{3}\\right) = 1.6875\\text{ m}$.<br>&bull; Loaded area $A_M = '
              '\\frac{1}{2}(y_{\\text{edge}} + y_{M_X,\\max}) c = \\frac{1}{2}(1.6875 + 2.25)(0.75) + \\frac{1}{2}(2.25 + 1.6875)(2.25) = \\frac{1}{2}(1.6875 + 2.25)(3) '
              '= 5.90625\\text{ m}^2$.<br>$$M_{X,\\max} = w \\cdot A_M = 10 \\times 5.90625 = 59.06\\text{ '
              'kN}\\cdot\\text{m}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$M_{X,\\max} = 59.06\\text{ kN}\\cdot\\text{m}$; $V_{X,\\max}^+ = +18.75\\text{ '
              'kN}$, $V_{X,\\max}^- = -3.75\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_rolling_point_loads_wheel_trains',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2023 Q.3 (c))',
  'figure_image': '/images/sa-1/snippets/2023-Q3c.png',
  'id': '2023-Q3c',
  'marks': 7,
  'pi': '1.1.1',
  'q_no': 'Q.3 (c)',
  'question': 'A simply supported beam is subjected to Moving multiple point loads. Explain all conditions with neat '
              'sketch to calculate maximum BM and SF at a section X at distance x from left support. Also explain '
              'conditions to obtained absolute maximum values of BM and SF.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2023_q3c_wheel_criteria.png" '
              'alt="Governing Conditions for Maximum BM &amp; Absolute Max BM Under Moving Load Train — Nov 2023 '
              'Q.3(c)" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Governing Conditions '
              'for Maximum BM &amp; Absolute Max BM Under Moving Load Train — Nov 2023 Q.3(c)</span></div>\n'
              '<div class="sol-heading">1. Maximum BM and SF at Fixed Section $X$ ($x$ from $A$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Maximum Bending Moment at $X$ (S. Ramamrutham Derivation):</strong> Let $W_L$ be the '
              'total load to the left of $X$ and $W_R$ the total load to the right ($W = W_L + W_R$). When the train '
              'shifts right by $\\delta x$:<br>&bull; Left loads descend on left ILD slope '
              '$\\left(+\\frac{L-x}{L}\\right)$, right loads ascend/drop on right ILD slope '
              '$\\left(-\\frac{x}{L}\\right)$:<br>$$\\delta M_X = \\left[W_L\\left(\\frac{L-x}{L}\\right) - '
              "W_R\\left(\\frac{x}{L}\\right)\\right]\\delta x \\implies \\frac{dM_X}{dx'} = W_L - \\frac{x}{L}(W_L + "
              'W_R) = W_L - \\frac{x}{L}W$$<br>&bull; Maximum $M_X$ occurs under a load $W_k$ whose crossing reverses '
              'the sign of $\\left(\\frac{W_L}{x} - \\frac{W}{L}\\right)$, i.e.:<br>$$\\frac{W_{\\text{left}}}{x} '
              '\\approx \\frac{W_{\\text{right}}}{L - x} \\approx \\frac{W_{\\text{total}}}{L}$$</li>\n'
              '  <li><strong>Maximum Positive &amp; Negative Shear Force at $X$:</strong> Moving train from right to '
              'left (or left to right), as load $W_k$ crosses $X$ from $X^+$ to $X^-$ ($y$ drops by $1$), shear '
              'changes by $\\Delta V_X = \\frac{W \\cdot \\Delta x}{L} - W_k$. Place consecutive wheels at $X^+$ until '
              '$\\frac{W_{\\text{total}} \\cdot s_k}{L} - W_k$ turns negative.</li>\n'
              '</ul><div class="sol-heading">2. Absolute Maximum BM and SF Across the Entire Span:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Absolute Maximum Bending Moment:</strong> Let the resultant $R$ of all loads on the span '
              'lie at fixed distance $d$ to the right of a critical heavy wheel $W_k$. Place $W_k$ at distance $z$ to '
              'the left of midspan ($x = \\frac{L}{2} - z$), so $R$ is at distance $\\left(\\frac{L}{2} + z - '
              'd\\right)$ from right support $B$:<br>&bull; Left reaction: $R_A = \\frac{R}{L}\\left(\\frac{L}{2} + z '
              '- d\\right)$.<br>&bull; Bending moment directly under $W_k$: $M_k = \\frac{R}{L}\\left(\\frac{L}{2} + z '
              '- d\\right)\\left(\\frac{L}{2} - z\\right) - M_{\\text{left}}$ (constant internal lever moment of loads '
              'left of $W_k$).<br>&bull; Setting $\\frac{dM_k}{dz} = 0$ gives $\\left(\\frac{L}{2} - z\\right) - '
              '\\left(\\frac{L}{2} + z - d\\right) = 0 \\implies z = \\frac{d}{2}$.<br>&bull; Thus <em>the center of '
              'the span must bisect the distance $d$ between critical wheel $W_k$ and resultant $R$</em>.</li>\n'
              '  <li class="sol-item-final"><strong>Absolute Maximum Shear Force:</strong> Occurs adjacent to a '
              'support ($A$ or $B$) with the heaviest end of the load train positioned over the support ($x = 0^+$ or '
              '$L^-$) such that as many heavy wheels as possible remain on the span.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">Section $X$: $\\frac{W_L}{x} = \\frac{W}{L}$; Absolute Max BM: midpoint bisects '
              'distance $d$ between $W_k$ and $R$</span></li>\n'
              '</ul>',
  'topic': 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
  'type': 'Theory',
  'unit': 4,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_general_cable_theorem_behavior',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2023 Q.4 (a))',
  'figure_image': '/images/sa-1/snippets/2023-Q4a.png',
  'id': '2023-Q4a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.4 (a)',
  'question': 'Explain any one: (i) General Cable Theorem (ii) Pulley and saddle.',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_pulley_vs_saddle.png" alt="Tower Top '
              'Equilibrium — Guide Pulley vs Roller-Mounted Saddle — Nov 2023 Q.4(a)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Tower Top Equilibrium — Guide Pulley vs '
              'Roller-Mounted Saddle — Nov 2023 Q.4(a)</span></div>\n'
              '<div class="sol-heading">1. (i) General Cable Theorem (Statement & Equilibrium Proof):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Statement:</strong> For any flexible weightless cable hanging between two supports and '
              'subjected to any arbitrary system of vertical loads, at every horizontal coordinate $x$, the product of '
              'the horizontal thrust $H$ and vertical cable dip $y$ (measured downward from the chord line joining '
              'supports) equals the free simply supported beam bending moment $M_{0,x}$ at that section:<br>$$H \\cdot '
              'y = M_{0,x}$$</li>\n'
              '  <li><strong>Equilibrium Proof (S. Ramamrutham):</strong> Let supports $A(0, 0)$ and $B(L, h_B)$ carry '
              'vertical reactions $V_A, V_B$ and horizontal pull $H$. Taking moments about any cable point $P(x, y_P)$ '
              'on the free body to the left:<br>&bull; For level supports ($h_B = 0$): $V_A x - \\sum W_i(x - x_i) - H '
              '\\cdot y = 0 \\implies H \\cdot y = M_{0,x}$.<br>&bull; For unequal support levels ($B$ higher by '
              '$h_B$): $V_A = V_{A,0} - \\frac{H h_B}{L}$, so $\\left(V_{A,0} - \\frac{H h_B}{L}\\right)x - \\sum '
              'W_i(x - x_i) - H y_P = 0 \\implies H\\left(y_P + \\frac{h_B x}{L}\\right) = M_{0,x} \\implies H \\cdot '
              'y_{\\text{chord}} = M_{0,x}$. Thus the funicular polygon of the cable is geometrically similar to the '
              'SS beam BMD!</li>\n'
              '</ul><div class="sol-heading">2. (ii) Guide Pulley vs Saddle Support on Tower Piers:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Guide Pulley Support:</strong> Main cable (tension $T_1$, angle $\\theta_1$) passes over '
              'a frictionless pulley into the backstay (tension $T_2$, angle $\\theta_2$).<br>&bull; Frictionless '
              'condition requires $T_1 = T_2 = T$.<br>&bull; Vertical load on tower: $V_{\\text{pier}} = '
              'T(\\sin\\theta_1 + \\sin\\theta_2)$.<br>&bull; Unbalanced horizontal force on tower: $H_{\\text{pier}} '
              '= T(\\cos\\theta_1 - \\cos\\theta_2)$ (zero only if $\\theta_1 = \\theta_2$; otherwise induces bending '
              'moment $H_{\\text{pier}} \\times h_{\\text{tower}}$).</li>\n'
              '  <li class="sol-item-final"><strong>Roller Saddle Support:</strong> Cable is clamped to a cast saddle '
              'mounted on frictionless steel rollers at the tower top.<br>&bull; Free horizontal sliding equalizes '
              'horizontal tension components ($H_1 = H_2 = H$, though $T_1 = H\\sec\\theta_1 \\ne T_2 = '
              'H\\sec\\theta_2$).<br>&bull; Unbalanced horizontal thrust is eliminated ($H_{\\text{pier}} = 0$), '
              'subjecting the tall tower solely to concentric vertical compression $V_{\\text{pier}} = '
              'H(\\tan\\theta_1 + \\tan\\theta_2)$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Differential Equation Proof &amp; Comparison Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Calculus Proof of General Cable Theorem ($Hy = M_{0,x}$):</strong> For cable element $dx$ '
              'with $T\\cos\\theta = H = \\text{const.}$ and $\\frac{d}{dx}(T\\sin\\theta) = -w(x) \\implies '
              'H\\frac{d^2y}{dx^2} = -w(x) = \\frac{d^2M_0}{dx^2}$. Double integration with $y = 0, M_0 = 0$ at '
              'supports gives $H y = M_{0,x}$.</li>\n'
              '</ul>',
  'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2023 Q.4 (b))',
  'figure_image': '/images/sa-1/snippets/2023-Q4b.png',
  'id': '2023-Q4b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.4 (b)',
  'question': 'A parabolic arch hinged at the springings and crown has a span of 20 m. The central rise of the arch is '
              '4 m. It is loaded with a uniformly distributed load of intensity 8 kN/m on the right 10 m length. '
              'Calculate: (i) The direction and magnitude of reactions at the hinged supports, (ii) The Bending '
              'moment, Normal thrust and Shear at 5 m left end, (iii) Maximum positive and negative bending moment.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. (i) Magnitude & Direction of Reactions at Hinged Supports:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Arch Profile &amp; Loading:</strong> Span $L = 20\\text{ m}$, central rise $r = 4\\text{ '
              'm}$, UDL $w = 8\\text{ kN/m}$ on right half ($10 \\le x \\le 20\\text{ m}$, total load $W = w\\frac{L}{2} = 80\\text{ kN}$ '
              'at $\\bar{x} = \\frac{3L}{4} = 15\\text{ m}$).<br>&bull; Parabolic equation: $y = \\frac{4r}{L^2}x(L - x) = \\frac{4(4)}{20^2}x(20 - x) = 0.8x - '
              '0.04x^2$.</li>\n'
              '  <li><strong>Vertical &amp; Horizontal Reactions:</strong><br>&bull; $\\sum M_A = 0 \\implies V_B L = W\\bar{x} \\implies V_B(20) '
              '= 8(10)(15) = 1200 \\implies V_B = 60.0\\text{ kN}\\;(\\uparrow)$; $V_A = W - V_B = 80 - 60 = 20.0\\text{ '
              'kN}\\;(\\uparrow)$.<br>&bull; Crown hinge condition ($M_C = 0$ from unloaded left half): $V_A\\left(\\frac{L}{2}\\right) - H r = 0 \\implies V_A(10) - '
              'H(4) = 0 \\implies 200 - 4H = 0 \\implies H = 50.0\\text{ kN}$.</li>\n'
              '  <li><strong>Resultant Reactions:</strong><br>&bull; At $A$: $R_A = \\sqrt{V_A^2 + H^2} = \\sqrt{20^2 + 50^2} = \\sqrt{2900} '
              '= 53.85\\text{ kN}$, inclined at $\\alpha_A = \\tan^{-1}\\!\\left(\\frac{V_A}{H}\\right) = \\tan^{-1}\\!\\left(\\frac{20}{50}\\right) = '
              '21.80^\\circ$ to horizontal.<br>&bull; At $B$: $R_B = \\sqrt{V_B^2 + H^2} = \\sqrt{60^2 + 50^2} = \\sqrt{6100} = 78.10\\text{ '
              'kN}$, inclined at $\\alpha_B = \\tan^{-1}\\!\\left(\\frac{V_B}{H}\\right) = \\tan^{-1}\\!\\left(\\frac{60}{50}\\right) = 50.19^\\circ$ to '
              'horizontal.</li>\n'
              '</ul><div class="sol-heading">2. (ii) Section Forces at $x = 5\\text{ m}$ & (iii) Maximum Positive & '
              'Negative BM:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(ii) At Section $x = 5\\text{ m}$ from Left Support $A$:</strong><br>&bull; Arch rise: '
              '$y_5 = \\frac{4r}{L^2}x(L - x) = 0.04(5)(15) = 3.0\\text{ m}$.<br>&bull; Slope: $\\tan\\theta = \\frac{4r}{L^2}(L - 2x) = 0.8 - 0.08(5) = 0.40 \\implies '
              '\\theta = 21.80^\\circ$ ($\\cos\\theta = 0.9285$, $\\sin\\theta = 0.3714$).<br>&bull; Bending moment: '
              '$M_5 = V_A x - H y_5 = 20(5) - 50(3.0) = 100 - 150 = -50.0\\text{ kN}\\cdot\\text{m}$ '
              '(hogging).<br>&bull; Vertical shear: $V_5 = V_A = 20.0\\text{ kN}$.<br>&bull; Normal thrust: $N_5 = '
              'H\\cos\\theta + V_5\\sin\\theta = 50(0.9285) + 20(0.3714) = 46.42 + 7.43 = 53.85\\text{ kN}$ '
              '(compression).<br>&bull; Radial shear: $S_5 = V_5\\cos\\theta - H\\sin\\theta = 20(0.9285) - 50(0.3714) '
              '= 18.57 - 18.57 = 0.0\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>(iii) Maximum Positive &amp; Negative Bending '
              'Moments:</strong><br>&bull; <em>Left half ($0 \\le x \\le 10\\text{ m}$):</em> $M(x) = V_A x - H y(x) = 20x - 50(0.8x - '
              '0.04x^2) = -20x + 2x^2$.<br>Setting $\\frac{dM}{dx} = -20 + 4x = 0 \\implies x = 5.0\\text{ m}$ '
              '(quarter-span) $\\implies M_{\\max}^- = -20(5) + 2(5)^2 = -50.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; '
              '<em>Right half ($u = L - x = 20 - x$ from $B$, $0 \\le u \\le 10\\text{ m}$):</em> $M(u) = V_B u - \\frac{w u^2}{2} - H y(u) = 60u - 4u^2 - 50(0.8u '
              '- 0.04u^2) = 20u - 2u^2$.<br>Setting $\\frac{dM}{du} = 20 - 4u = 0 \\implies u = 5.0\\text{ m}$ ($x = '
              '15\\text{ m}$) $\\implies M_{\\max}^+ = 20(5) - 2(5)^2 = +50.0\\text{ kN}\\cdot\\text{m}$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = '
              '53.85\\text{ kN} \\angle 21.80^\\circ, R_B = 78.10\\text{ kN} \\angle 50.19^\\circ$; At $5\\text{ m}$: '
              '$M = -50\\text{ kN}\\cdot\\text{m}, N = 53.85\\text{ kN}, S = 0$; $M_{\\max} = \\pm 50.0\\text{ '
              'kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2023 Q.5 (a))',
  'figure_image': '/images/sa-1/snippets/2023-Q5a.png',
  'id': '2023-Q5a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.5 (a)',
  'question': 'Draw a neat sketch of a three hinged cable suspension bridge showing all components. Also explain its '
              'behavior with the help of free body diagram.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_suspension_bridge_components.png" '
              'alt="Principal Components of a Three-Hinged Cable Suspension Bridge — Nov 2023 Q.5(a)" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Principal Components of a '
              'Three-Hinged Cable Suspension Bridge — Nov 2023 Q.5(a)</span></div>\n'
              '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_suspension_fbd_eqns.png" '
              'alt="Free-Body Diagrams Explaining Cable &amp; Three-Hinged Girder Load Transfer" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Free-Body Diagrams '
              'Explaining Cable &amp; Three-Hinged Girder Load Transfer</span></div>\n'
              '<div class="sol-heading">1. Structural Components & Free Body Behavior (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Main Components:</strong> (1) <em>Main parabolic suspension cable</em>, (2) <em>Towers / '
              'pylons with roller saddles</em>, (3) <em>Closely spaced vertical suspenders (hangers)</em>, (4) '
              '<em>Three-hinged stiffening girder</em> ($A, B$ end hinges + central hinge $C$), and (5) <em>Anchor '
              'cables (backstays) &amp; concrete anchor blocks</em>.</li>\n'
              '  <li><strong>FBD Behavior Under Dead Load ($w_d$):</strong> The cable hangs in a parabola matching the '
              'dead load funicular shape; suspenders pull upward with $q_d = w_d$, so the girder transmits the entire '
              'dead load directly into the cable with zero BM and zero SF in the girder.</li>\n'
              '  <li class="sol-item-final"><strong>FBD Behavior Under Moving Live Load:</strong> Because the '
              'stiffening girder holds the cable parabolic, live loads induce a uniform upward suspender pull $q = '
              '\\frac{8 H_L h}{L^2}$ along the entire span.<br>&bull; From the free body diagram of the girder: net '
              'girder BM is $M_x = M_{0,x} - H_L y$, and net SF is $V_x = V_{0,x} - H_L \\tan\\theta_x$ (using $H_L = '
              '\\frac{M_{0,C}}{h}$ from the crown hinge condition $M_C = 0$).</li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_cable_supports_different_levels',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2023 Q.5 (b))',
  'figure_image': '/images/sa-1/snippets/2023-Q5b.png',
  'id': '2023-Q5b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.5 (b)',
  'question': 'A uniform cable carrying udl of 4 kN/m, is supported at two levels A and B. Horizontal and vertical '
              'Coordinates of A and B are (0,6) and (80,10). Vertical distance between A and lowest point of cable is '
              '6m below A. Determine: (i) Vertical and horizontal components of reactions at A and B, (ii) Maximum and '
              'Minimum tension in cable, (iii) Length of Cable.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Support Geometry & Lowest Point Location (Cable at Unequal Levels):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Coordinates &amp; Dips:</strong> Left support $A(0, 6)$, right support $B(80, 10)$, '
              'horizontal span $L = 80\\text{ m}$, UDL $w = 4\\text{ kN/m}$.<br>&bull; Lowest point $O$ lies $h_1 = '
              '6\\text{ m}$ vertically below $A$ ($y_O = 0$). Since $B$ is $10 - 6 = 4\\text{ m}$ above $A$, dip of '
              '$O$ below $B$ is $h_2 = 6 + 4 = 10\\text{ m}$.</li>\n'
              '  <li><strong>Horizontal Distances $l_1, l_2$ from Lowest Point $O$ to $A$ and $B$:</strong> Since both '
              'segments share equal horizontal thrust $H = \\frac{w l_1^2}{2 h_1} = \\frac{w l_2^2}{2 '
              'h_2}$:<br>$$\\frac{l_1}{l_2} = \\sqrt{\\frac{h_1}{h_2}} \\implies l_1 = '
              '\\frac{L\\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{80\\sqrt{6}}{\\sqrt{6} + \\sqrt{10}} = '
              '\\frac{80(2.44949)}{2.44949 + 3.16228} = \\frac{195.959}{5.61177} = 34.92\\text{ m}$$<br>$$l_2 = L - '
              'l_1 = 80 - 34.92 = 45.08\\text{ m}$$</li>\n'
              '</ul><div class="sol-heading">2. (i) Reaction Components, (ii) Max/Min Tensions & (iii) Cable '
              'Length:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) Horizontal &amp; Vertical Reactions at $A$ and $B$:</strong><br>&bull; Horizontal '
              'tension component: $H = \\frac{w l_1^2}{2 h_1} = \\frac{4(34.919)^2}{2(6)} = \\frac{4877.38}{12} = '
              '406.45\\text{ kN}$ (Check with $B$: $\\frac{4(45.081)^2}{20} = 406.46\\text{ kN}$).<br>&bull; Vertical '
              'reaction at $A$: $V_A = w l_1 = 4(34.919) = 139.68\\text{ kN}\\;(\\uparrow)$.<br>&bull; Vertical '
              'reaction at $B$: $V_B = w l_2 = 4(45.081) = 180.32\\text{ kN}\\;(\\uparrow)$ (Check: $V_A + V_B = '
              '320.00\\text{ kN} = 4 \\times 80$).</li>\n'
              '  <li><strong>(ii) Maximum &amp; Minimum Tension in Cable:</strong><br>&bull; Tension at $A$: $T_A = '
              '\\sqrt{H^2 + V_A^2} = \\sqrt{406.45^2 + 139.68^2} = 429.78\\text{ kN}$.<br>&bull; Maximum tension (at '
              'higher support $B$): $T_{\\max} = T_B = \\sqrt{406.45^2 + 180.32^2} = \\sqrt{165201 + 32515} = '
              '444.65\\text{ kN}$.<br>&bull; Minimum tension (at lowest point $O$ where slope $= 0$): $T_{\\min} = H = '
              '406.45\\text{ kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>(iii) Total Length of Cable ($S$):</strong> Summing parabolic '
              'half-lengths from $O$:<br>$$S = l_1 + \\frac{2}{3}\\frac{h_1^2}{l_1} + l_2 + '
              '\\frac{2}{3}\\frac{h_2^2}{l_2} = 80 + \\frac{2(6)^2}{3(34.92)} + \\frac{2(10)^2}{3(45.08)} = 80 + 0.687 '
              '+ 1.479 = 82.17\\text{ m}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H = 406.45\\text{ kN}, V_A = '
              '139.68\\text{ kN}, V_B = 180.32\\text{ kN}$; $T_{\\max} = 444.65\\text{ kN}, T_{\\min} = 406.45\\text{ '
              'kN}$; $S = 82.17\\text{ m}$</span></li>\n'
              '</ul>',
  'topic': 'Cables Supported at Different Elevations',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2023 Q.5 (c) OR)',
  'figure_image': '/images/sa-1/snippets/2023-Q5c_OR.png',
  'id': '2023-Q5c_OR',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.5 (c) OR',
  'question': 'A suspension cable of 50 m span and 5 m dip is stiffened by a three-hinged girder. The dead load of the '
              'girder and the deck is 8 kN/m. Find Shear force and Bending moment in the girder at a section 10 m from '
              'left hand hinge when a concentrated load of 100 kN is placed at 8 m from the left end. Also find the '
              'maximum tension in the cable.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Cable Horizontal Thrusts ($H_D$ and $H_L$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Bridge Data:</strong> Span $L = 50\\text{ m}$, central dip $h = 5\\text{ m}$, dead load '
              '$w_d = 8\\text{ kN/m}$. Concentrated live load $W = 100\\text{ kN}$ at $x_1 = 8\\text{ m}$ from left '
              'hinge; target section at $x = 10\\text{ m}$.</li>\n'
              '  <li><strong>Dead Load &amp; Live Load Thrust:</strong><br>&bull; Dead load horizontal thrust: $H_D = '
              '\\frac{w_d L^2}{8 h} = \\frac{8(50)^2}{8(5)} = 500.0\\text{ kN}$ (carried solely by cable; zero girder '
              'BM/SF).<br>&bull; Simple beam reaction due to $W = 100\\text{ kN}$: $V_{B,0} = \\frac{W x_1}{L} = \\frac{100(8)}{50} = '
              '16.0\\text{ kN} \\implies M_{0,C} = V_{B,0}\\left(\\frac{L}{2}\\right) = 16.0(25) = 400.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Live load '
              'thrust ($M_C = 0$): $H_L = \\frac{M_{0,C}}{h} = \\frac{400.0}{5} = 80.0\\text{ kN}$ (Check: '
              '$\\frac{Wx_1}{2h} = \\frac{100(8)}{10} = 80.0\\text{ kN}$).<br>&bull; Total horizontal thrust in cable: '
              '$H = H_D + H_L = 500.0 + 80.0 = 580.0\\text{ kN}$.</li>\n'
              '</ul><div class="sol-heading">2. Girder BM, SF at $x = 10\\text{ m}$ & Maximum Cable Tension:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Simple Beam Responses at $x = 10\\text{ m}$:</strong><br>&bull; $V_{A,0} = W - V_{B,0} = 100 - 16 = '
              '84.0\\text{ kN}$.<br>&bull; $M_0 = V_{A,0} x - W(x - x_1) = 84(10) - 100(10 - 8) = 840 - 200 = +640.0\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; $V_0 = V_{A,0} - W = 84 - 100 = -16.0\\text{ kN}$ (load $100\\text{ kN}$ at $8\\text{ '
              'm}$ is left of $x = 10\\text{ m}$).</li>\n'
              '  <li><strong>Net Girder Bending Moment &amp; Shear Force at $x = 10\\text{ m}$:</strong><br>&bull; '
              'Cable dip at $x = 10\\text{ m}$: $y_{10} = \\frac{4h}{L^2} x(L - x) = \\frac{4(5)}{50^2}(10)(40) = \\frac{20(400)}{2500} = '
              '3.20\\text{ m}$.<br>&bull; Cable slope at $x = 10\\text{ m}$: $\\tan\\theta_{10} = \\frac{4h}{L^2}(L - 2x) = '
              '\\frac{4(5)}{50^2}(50 - 20) = \\frac{600}{2500} = 0.24$.<br>&bull; Net Girder BM: $M_{10} = M_0 - H_L '
              'y_{10} = 640.0 - 80.0(3.20) = 640 - 256 = +384.0\\text{ kN}\\cdot\\text{m}$ (sagging).<br>&bull; Upward '
              'hanger pull due to $H_L$: $q = \\frac{8 H_L h}{L^2} = \\frac{8(80)(5)}{2500} = 1.28\\text{ kN/m}$, '
              'reducing girder support reactions by $\\frac{qL}{2} = 1.28(25) = 32.0\\text{ kN}$.<br>&bull; Net Girder '
              'SF: $V_{10} = V_0 - H_L \\tan\\theta_{10} = -16.0 - 80.0(0.24) = -16.0 - 19.2 = -35.20\\text{ kN}$ '
              '(Check via FBD: $V_{10} = (84.0 - 100) - 32.0 + 1.28(10) = -35.20\\text{ kN}$).</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Tension in Cable ($T_{\\max}$ at '
              'Supports):</strong><br>&bull; $\\tan\\theta_{\\text{sup}} = \\frac{4h}{L} = \\frac{20}{50} = 0.40 '
              '\\implies V_{\\max} = H\\tan\\theta_{\\text{sup}} = 580(0.40) = 232.0\\text{ kN}$.<br>$$T_{\\max} = '
              'H\\sqrt{1 + \\tan^2\\theta_{\\text{sup}}} = 580\\sqrt{1 + 0.16} = 580(1.07703) = 624.68\\text{ '
              'kN}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">$M_{10} = +384.0\\text{ kN}\\cdot\\text{m}, V_{10} = -35.20\\text{ kN}$; '
              '$T_{\\max} = 624.68\\text{ kN}$</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2023'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_static_kinematic_indeterminacy',
  'co': 'CO1',
  'figure_caption': 'Original Question Paper (2022 Q.1 (a))',
  'figure_image': '/images/sa-1/snippets/2022-Q1a.png',
  'id': '2022-Q1a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.1 (a)',
  'question': 'Determine degree of static indeterminacy and kinematics indeterminacy of structures (any Two) shown in '
              'Figure-1(a),1(b),1(c)',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Formulas Applied (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Plane Frame:</strong> $D_s = 3m + r - 3j - R_r$; Inextensible $D_k = 3j - r - m + R_r$ '
              '(Extensible $D_k = 3j - r + R_r$).</li>\n'
              '  <li><strong>Plane Truss:</strong> $D_s = m + r - 2j$; $D_k = 2j - r$.</li>\n'
              '</ul><div class="sol-heading">2. Solution for All Three Structures Shown in Figure 1 (Any Two '
              'Asked):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Figure 1(a) Two-Bay Single-Story Portal Frame (Hinged–Fixed–Hinged '
              'Bases):</strong><br>&bull; Supports: Left hinge ($2$) + middle fixed ($3$) + right hinge ($2$) '
              '$\\implies r = 7$.<br>&bull; Joints $j = 6$ ($3$ base + $3$ roof), members $m = 5$ ($3$ columns + $2$ '
              'beams), closed loops $C = 0$ (tree frame), hinges $R_r = 0$.<br>&bull; Static indeterminacy: $D_s = 3m '
              '+ r - 3j = 3(5) + 7 - 3(6) = 15 + 7 - 18 = 4$ (all external: $D_{se} = r - 3 = 4, D_{si} = '
              '0$).<br>&bull; Kinematic indeterminacy: Inextensible $D_k = 3j - r - m = 3(6) - 7 - 5 = 6$ ($2$ hinged '
              'base rotations + $3$ roof joint rotations + $1$ horizontal sidesway). Extensible $D_k = 18 - 7 = '
              '11$.</li>\n'
              '  <li><strong>Figure 1(b) Wall-Supported Pin-Jointed Plane Truss:</strong><br>&bull; Supports: Two wall '
              'pins ($2 + 2 = r = 4$); free + support joints $j = 5$; members $m = 8$.<br>&bull; Static indeterminacy: '
              '$D_s = m + r - 2j = 8 + 4 - 2(5) = 12 - 10 = 2$ ($D_{se} = 1, D_{si} = 1$).<br>&bull; Kinematic '
              'indeterminacy: $D_k = 2j - r = 2(5) - 4 = 6$ (two translations at each of the $3$ free joints).</li>\n'
              '  <li class="sol-item-final"><strong>Figure 1(c) Fixed–Roller–Hinged Continuous Beam ($0$ Internal '
              'Hinges):</strong><br>&bull; Supports: Left fixed ($3$) + interior roller ($1$) + right hinge ($2$) '
              '$\\implies r = 6$, $R_r = 0$.<br>&bull; Static indeterminacy: General 2D $D_s = r - 3 = 6 - 3 = 3$ '
              '(flexural-only vertical loading: $r_v = 4 \\implies D_s = 4 - 2 = 2$).<br>&bull; Kinematic '
              'indeterminacy: Neglecting axial deformation, $D_k = 2$ (rotations $\\theta_B$ at roller and $\\theta_C$ '
              'at right hinge; $\\theta_A = 0$ at fixed end). Extensible $D_k = 3(3) - 6 = 3$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">1(a) '
              '$D_s = 4, D_k = 6$; 1(b) $D_s = 2, D_k = 6$; 1(c) $D_s = 3$ (flexural $2$), $D_k = 2$</span></li>\n'
              '</ul>',
  'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
  'type': 'Theory',
  'unit': 1,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_deflection_frames_lamp_post',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2022 Q.1 (b))',
  'figure_image': '/images/sa-1/snippets/2022-Q1b.png',
  'id': '2022-Q1b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.1 (b)',
  'question': 'A lamp post column AB is 6m vertical is fixed at base A and connecting horizontal beam BC 4m long '
              'carrying 4 kN vertical load at free end C due to lamp. Find the vertical and horizontal deflection at C '
              'of a lamp post of uniform cross section. E= 2x10^5 MPa, Uniform M.I. I=80x10^6 mm4.',
  'rep_frequency': '50% Repeated (2/4 Papers)',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Flexural Rigidity & Bending Moment Functions (Unit Load Method):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Data:</strong> Vertical lamp-post column $AB$ ($H = 6\\text{ m}$, fixed at $A$), '
              'horizontal arm $BC$ ($L = 4\\text{ m}$), vertical load $W = 4\\text{ kN}$ at free tip $C$.<br>&bull; $E '
              '= 2 \\times 10^5\\text{ MPa} = 2 \\times 10^8\\text{ kN/m}^2$, $I = 80 \\times 10^6\\text{ mm}^4 = 8 '
              '\\times 10^{-5}\\text{ m}^4$.<br>$$EI = (2 \\times 10^8)(8 \\times 10^{-5}) = 16000\\text{ '
              'kN}\\cdot\\text{m}^2$$</li>\n'
              '  <li><strong>External Bending Moment Equations ($M$, hogging $+$):</strong><br>&bull; Horizontal arm '
              '$BC$ ($0 \\le x \\le L = 4\\text{ m}$ from free tip $C$): $M_{BC}(x) = W x = 4x$.<br>&bull; Vertical column $AB$ '
              '($0 \\le y \\le H = 6\\text{ m}$ from top $B$, tension right): $M_{AB}(y) = W L = 4(4) = 16.0\\text{ '
              'kN}\\cdot\\text{m}$ (constant).</li>\n'
              '</ul><div class="sol-heading">2. Vertical & Horizontal Deflections at Tip $C$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) Vertical Deflection ($\\Delta_{Cv}$, Unit Downward Load $1\\text{ kN}$ at '
              '$C$):</strong><br>&bull; Virtual moments: $m_v(x) = x$ on $BC$, $m_v(y) = 4$ on $AB$.<br>$$\\Delta_{Cv} '
              '= \\int_0^4 \\frac{M_{BC} m_v}{EI}\\,dx + \\int_0^6 \\frac{M_{AB} m_v}{EI}\\,dy = '
              '\\frac{1}{EI}\\left[\\int_0^4 4x^2\\,dx + \\int_0^6 16(4)\\,dy\\right]$$<br>$$= '
              '\\frac{1}{16000}\\left(\\left[\\frac{4x^3}{3}\\right]_0^4 + 64(6)\\right) = \\frac{85.333 + '
              '384.0}{16000} = \\frac{469.333}{16000} = 0.029333\\text{ m} = 29.33\\text{ mm (downward)}$$</li>\n'
              '  <li class="sol-item-final"><strong>(ii) Horizontal Deflection ($\\Delta_{Ch}$, Unit Horizontal Load '
              '$1\\text{ kN}$ Toward $B\\text{–}C$ Direction at $C$):</strong><br>&bull; Virtual moments: $m_h(x) = 0$ '
              'on $BC$, $m_h(y) = y$ on $AB$ (measured downward from $B$):<br>$$\\Delta_{Ch} = \\int_0^6 \\frac{M_{AB} '
              'm_h}{EI}\\,dy = \\frac{1}{16000}\\int_0^6 16y\\,dy = \\frac{1}{16000}\\left[8y^2\\right]_0^6 = '
              '\\frac{288.0}{16000} = 0.01800\\text{ m} = 18.00\\text{ mm}$$<br>&bull; <em>Direction:</em> Positive '
              'value confirms column bends concave toward the arm side ($C$ sways $18.0\\text{ mm}$ away from $A$, '
              'toward overhang side).<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
              '<span class="sol-badge-safe">$\\Delta_{Cv} = 29.33\\text{ mm}$ (downward), $\\Delta_{Ch} = 18.00\\text{ '
              'mm}$ (outward sway)</span></li>\n'
              '</ul>',
  'topic': 'Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_strain_energy_least_work',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2022 Q.2)',
  'figure_image': '/images/sa-1/snippets/2022-Q2.png',
  'id': '2022-Q2',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.2',
  'question': 'Analyse the portal frame shown in Figure-2. Size of all members uniform as shown in figure. Draw '
              'detailed bending moment and shear force diagram.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Portal Frame Geometry, Indeterminacy & Section Properties '
              '(Figure-2):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Frame Parameters:</strong> Square portal frame $ABCD$ of column height $H = 8\\text{ m}$ '
              '($AB, CD$) and beam span $L = 8\\text{ m}$ ($BC$). Fixed support at base $A$, roller support at base '
              '$D$ ($H_D = 0, M_D = 0$). Horizontal load $W = 100\\text{ kN}$ acting rightward at corner '
              '$B$.<br>&bull; Member size $b \\times d = 200 \\times 200\\text{ mm}$, $E = 25000\\text{ MPa} = 2.5\\times '
              '10^7\\text{ kN/m}^2$:<br>$$I = \\frac{b d^3}{12} = \\frac{200(200)^3}{12} = 1.3333\\times 10^8\\text{ mm}^4 = 1.3333\\times '
              '10^{-4}\\text{ m}^4 \\implies EI = 3333.33\\text{ kN}\\cdot\\text{m}^2\\text{ (uniform)}$$</li>\n'
              '  <li><strong>Static Indeterminacy &amp; Redundant Selection:</strong> Support reactions $= '
              '3\\;(\\text{fixed } A) + 1\\;(\\text{roller } D) = 4 \\implies D_s = 4 - 3 = 1$.<br>&bull; Select '
              'upward vertical reaction $V_D$ at roller $D$ as redundant. Releasing $V_D$ leaves a primary cantilever '
              'frame $ABC$ fixed at $A$ (column $CD$ becomes unstressed).</li>\n'
              '</ul><div class="sol-heading">2. Consistent Deformation / Castigliano Analysis ($EI = '
              '\\text{Constant}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Moment Expressions (Tension on Outside Face of Frame Positive: Left of $AB$, Top of $BC$, '
              'Right of $CD$):</strong><br>&bull; Column $CD$ ($0 \\le y \\le H = 8$ from $D$): $M_0 = 0$, $m = '
              '0$.<br>&bull; Beam $BC$ ($u = L - x$ from $C$, $0 \\le u \\le L = 8$): $M_0 = 0$, $m = -u$ (tension '
              'bottom/inside).<br>&bull; Column $AB$ ($y$ from $A=0$ to $H=8$): $M_0 = +W(H - y) = +100(8 - y)$ (tension '
              'left/outside), $m = -L = -8$ (unit $V_D$ curves column concave left $\\implies$ tension right/inside).</li>\n'
              '  <li><strong>Load Deflection &amp; Flexibility Coefficient at $D$:</strong><br>$$\\Delta_{DL} = \\int_0^H \\frac{M_0 m}{EI}\\,dy = '
              '\\int_0^8 \\frac{[+100(8 - y)](-8)}{EI}\\,dy = -\\frac{800}{EI}\\left[8y - \\frac{y^2}{2}\\right]_0^8 = '
              '-\\frac{800(32)}{EI} = -\\frac{25600}{EI}\\text{ (downward)}$$<br>$$\\delta_{DD} = \\int_0^L \\frac{m^2}{EI}\\,du + \\int_0^H \\frac{m^2}{EI}\\,dy = \\int_0^8 '
              '\\frac{(-u)^2}{EI}\\,du + \\int_0^8 \\frac{(-8)^2}{EI}\\,dy = \\frac{1}{EI}\\left(\\frac{8^3}{3} + '
              '64(8)\\right) = \\frac{170.667 + 512.0}{EI} = \\frac{682.667}{EI}$$</li>\n'
              '  <li><strong>Compatibility ($\\Delta_D = \\Delta_{DL} + V_D \\delta_{DD} = 0$):</strong><br>$$V_D = -\\frac{\\Delta_{DL}}{\\delta_{DD}} = '
              '\\frac{25600}{682.667} = 37.50\\text{ kN (upward)}$$<br>&bull; Equilibrium reactions at $A$: $V_A = '
              '-V_D = -37.50\\text{ kN}$ ($37.50\\text{ kN}$ downward), $H_A = W = 100.0\\text{ kN}$ (leftward), $H_D = '
              '0$.</li>\n'
              '</ul><div class="sol-heading">3. Detailed Shear Force & Bending Moment Values (Tension Side):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Member-by-Member SFD &amp; BMD Summary:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Member / Node</th><th>Shear Force $V$ (kN)</th><th>Bending Moment $M$ '
              '($\\text{kN}\\cdot\\text{m}$)</th><th>Tension Side</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Base $A$ ($y = 0$)</td><td>$100.0$</td><td>$100(8) - 37.5(8) = +500.0$</td><td>Left '
              '(Outside) of $AB$</td></tr>\n'
              '        <tr><td>Contraflexure on $AB$ ($y = 5.0\\text{ m}$)</td><td>$100.0$</td><td>$500 - 100(5) = '
              '0$</td><td>Moment reversal</td></tr>\n'
              '        <tr><td>Corner $B$ ($AB$ &amp; $BC$)</td><td>$V_{AB} = 100.0$, $V_{BC} = '
              '37.5$</td><td>$-37.5(8) = -300.0$</td><td>Right (Inside) of $AB$ / Bottom (Inside) of $BC$</td></tr>\n'
              '        <tr><td>Corner $C$ ($BC$ &amp; $CD$)</td><td>$V_{BC} = 37.5$, $V_{CD} = '
              '0$</td><td>$0$</td><td>—</td></tr>\n'
              '        <tr><td>Roller Base $D$</td><td>$0$</td><td>$0$</td><td>(Column $CD$ has $37.5\\text{ kN}$ pure '
              'axial compression)</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_D = 37.5\\text{ '
              'kN}\\;(\\uparrow), V_A = 37.5\\text{ kN}\\;(\\downarrow), H_A = 100\\text{ kN}\\;(\\leftarrow), H_D = '
              '0$; $M_A = 500\\text{ kN}\\cdot\\text{m}, M_B = -300\\text{ kN}\\cdot\\text{m}, M_C = M_D = 0$; $V_{AB} '
              '= 100\\text{ kN}, V_{BC} = 37.5\\text{ kN}, V_{CD} = 0$</span></li>\n'
              '</ul>',
  'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_truss_deflection_strain_energy',
  'co': 'CO2',
  'figure_caption': 'Original Question Paper (2022 Q.3)',
  'figure_image': '/images/sa-1/snippets/2022-Q3.png',
  'id': '2022-Q3',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.3',
  'question': 'Determine the vertical displacement at A of a truss shown in Figure-3. The cross section of all members '
              'is 120 mm2. Take E equal to 200 kN/mm2.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Truss Geometry, Stiffness & Support Reactions (Figure-03):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Parameters:</strong> Three-panel simply supported trapezoidal truss of total span '
              '$L = 3 \\times 4 = 12\\text{ m}$ and height $h = 4\\text{ m}$, supported at $B(0,0)$ and $C(12,0)$. '
              'Bottom joints $B(0,0), D(4,0), E(8,0), C(12,0)$; top joints $A(4,4), F(8,4)$. Downward load $40\\text{ '
              'kN}$ acts at joint $A(4,4)$.<br>&bull; Axial rigidity: $A = 120\\text{ mm}^2$, $E = 200\\text{ kN/mm}^2 '
              '\\implies AE = 120 \\times 200 = 24000\\text{ kN}$.<br>&bull; All inclined members ($BA, AE, FC$) have '
              '$L = \\sqrt{4^2 + 4^2} = 4\\sqrt{2} = 5.657\\text{ m}$ ($\\sin 45^\\circ = \\cos 45^\\circ = '
              '0.7071$).</li>\n'
              '  <li><strong>Support Reactions:</strong> $\\sum M_B = 0 \\implies R_C L = W x_A \\implies R_C(12) = 40(4) \\implies R_C = '
              '\\frac{40}{3} = 13.333\\text{ kN}\\;(\\uparrow)$; $R_B = W - R_C = 40 - 13.333 = \\frac{80}{3} = 26.667\\text{ '
              'kN}\\;(\\uparrow)$.</li>\n'
              '</ul><div class="sol-heading">2. Joint-by-Joint Member Forces ($P$) & Virtual Unit Load Forces ($k = '
              'P/40$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Method of Joints Resolution (Tension $+$, Compression $-$):</strong><br>&bull; <em>Joint '
              '$B(0,0)$:</em> $P_{BA}\\sin 45^\\circ + R_B = 0 \\implies P_{BA}\\sin 45^\\circ + 26.667 = 0 \\implies P_{BA} = -26.667\\sqrt{2} = -37.712\\text{ '
              'kN}$ (C); $P_{BD} = -P_{BA}\\cos 45^\\circ = +26.667\\text{ kN}$ (T).<br>&bull; <em>Joint '
              '$D(4,0)$:</em> Unloaded $D$ connects collinear chords $BD, DE$ and vertical $DA \\implies P_{DA} = 0$, '
              '$P_{DE} = P_{BD} = +26.667\\text{ kN}$ (T).<br>&bull; <em>Joint $C(12,0)$:</em> $P_{FC}\\sin 45^\\circ + R_C = 0 \\implies P_{FC}\\sin 45^\\circ '
              '+ 13.333 = 0 \\implies P_{FC} = -13.333\\sqrt{2} = -18.856\\text{ kN}$ (C); $P_{EC} = -P_{FC}\\cos 45^\\circ = +13.333\\text{ kN}$ (T).<br>&bull; <em>Joint $F(8,4)$:</em> $\\sum F_x = 0 \\implies P_{AF} = P_{FC}\\cos 45^\\circ = '
              '-13.333\\text{ kN}$ (C); $\\sum F_y = 0 \\implies P_{FE} = +13.333\\text{ kN}$ (T, pulling downward at '
              '$F$).<br>&bull; <em>Joint $E(8,0)$:</em> $\\sum F_y = 0 \\implies P_{FE} + P_{AE}\\sin 45^\\circ = 0 '
              '\\implies P_{AE} = -13.333\\sqrt{2} = -18.856\\text{ kN}$ (C); $\\sum F_x = 0$ check: $-26.667 + 13.333 '
              '- (-13.333) = 0$ (Verified).<br>&bull; <em>Joint $A(4,4)$ Equilibrium Check:</em> $\\sum F_y = 26.667 - '
              '40 + 13.333 = 0$; $\\sum F_x = 26.667 - 13.333 - 13.333 = 0$ (Verified).</li>\n'
              '  <li><strong>Unit Load Summation Table ($\\Delta_A = \\sum \\frac{P k L}{AE}$, with $k = P / 40$, $L$ '
              'in $\\text{mm}$ or $\\text{m}$):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Member</th><th>Length $L$ (mm)</th><th>$P$ (kN)</th><th>$k = P/40$</th><th>$P k L '
              '/ AE$ (mm)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$BA$</td><td>$5656.85$</td><td>$-37.712$</td><td>$-0.9428$</td><td>$8.377$</td></tr>\n'
              '        <tr><td>$BD$</td><td>$4000$</td><td>$+26.667$</td><td>$+0.6667$</td><td>$2.963$</td></tr>\n'
              '        <tr><td>$DA$</td><td>$4000$</td><td>$0$</td><td>$0$</td><td>$0$</td></tr>\n'
              '        <tr><td>$DE$</td><td>$4000$</td><td>$+26.667$</td><td>$+0.6667$</td><td>$2.963$</td></tr>\n'
              '        <tr><td>$AF$</td><td>$4000$</td><td>$-13.333$</td><td>$-0.3333$</td><td>$0.741$</td></tr>\n'
              '        <tr><td>$AE$</td><td>$5656.85$</td><td>$-18.856$</td><td>$-0.4714$</td><td>$2.094$</td></tr>\n'
              '        <tr><td>$FE$</td><td>$4000$</td><td>$+13.333$</td><td>$+0.3333$</td><td>$0.741$</td></tr>\n'
              '        <tr><td>$EC$</td><td>$4000$</td><td>$+13.333$</td><td>$+0.3333$</td><td>$0.741$</td></tr>\n'
              '        <tr><td>$FC$</td><td>$5656.85$</td><td>$-18.856$</td><td>$-0.4714$</td><td>$2.094$</td></tr>\n'
              '        <tr><td><strong>Total '
              '$\\Delta_A$</strong></td><td>—</td><td>—</td><td>—</td><td><strong>$20.714 \\approx 20.72\\text{ '
              'mm}$</strong></td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>Final Answer:</strong><br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Vertical Displacement at Joint '
              '$A$, $\\Delta_A = 20.72\\text{ mm}$ (downward)</span></li>\n'
              '</ul>',
  'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_moving_loads_max_bm_derivation',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2022 Q.4 (a))',
  'figure_image': '/images/sa-1/snippets/2022-Q4a.png',
  'id': '2022-Q4a',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (a)',
  'question': 'A beam AB is simply supported at A and B. Derive condition to obtained maximum BM at section X at x '
              'distance from A support due to moving udl of intensity "w" length "a" shorter then span "L".',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_moving_udl_ild.png" alt="BM ILD &amp; '
              'Optimal Moving UDL Placement ($x_1/x = x_2/(L-x) = a/L$) — Dec 2022 Q.4(a)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">BM ILD &amp; Optimal Moving UDL Placement ($x_1/x = '
              'x_2/(L-x) = a/L$) — Dec 2022 Q.4(a)</span></div>\n'
              '<div class="sol-heading">1. Setup & Influence Line Geometry for Section $X$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Definitions:</strong> Simply supported beam $AB$ of span $L$, target section $X$ at '
              'distance $x$ from left support $A$ (and $L - x$ from $B$). A moving UDL of intensity $w$ and length $a$ '
              '($a < L$) travels across the span.<br>&bull; At any position, let $x_1$ be the portion of the UDL lying '
              'to the left of $X$ (from $z_1 = x - x_1$ to $x$), and $x_2 = a - x_1$ be the portion to the right of '
              '$X$ (from $x$ to $z_2 = x + a - x_1$).</li>\n'
              '  <li><strong>ILD for Bending Moment at $X$ ($M_X$):</strong> Triangle with apex $y_X = \\frac{x(L - '
              'x)}{L}$ at $X$:<br>&bull; Left slope ($0 \\le z \\le x$): $s_L = \\frac{y_X}{x} = \\frac{L - '
              'x}{L}$.<br>&bull; Right slope ($x \\le z \\le L$): $s_R = \\frac{y_X}{L - x} = \\frac{x}{L}$.<br>&bull; '
              'Under-load edge ordinates: $y_1 = \\frac{(x - x_1)(L - x)}{L}$, $y_2 = \\frac{x(L - x - (a - '
              'x_1))}{L}$.</li>\n'
              '</ul><div class="sol-heading">2. Calculus Derivation & Closed-Form $M_{X,\\max}$:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Bending Moment as a Function of $x_1$:</strong> $M_X(x_1) = w \\times (\\text{Area of ILD '
              'under load})$:<br>$$M_X(x_1) = \\frac{w}{2}(y_1 + y_X) x_1 + \\frac{w}{2}(y_X + y_2)(a - '
              "x_1)$$<br>&bull; Shifting the UDL rightward by $dx'$ decreases left overlap ($dx_1 = -dx'$):<br>$$dM_X "
              "= w(y_2 - y_1)\\,dx' \\implies \\frac{dM_X}{dx'} = 0 \\implies y_1 = y_2$$</li>\n"
              '  <li><strong>Solve Equal-Ordinates Condition ($y_1 = y_2$):</strong><br>$$\\frac{(x - x_1)(L - x)}{L} '
              '= \\frac{x(L - x - a + x_1)}{L}$$<br>$$x(L - x) - x_1(L - x) = x(L - x) - xa + xx_1 \\implies x_1(L - x '
              '+ x) = a x \\implies \\frac{x_1}{a} = \\frac{x}{L}$$<br>&bull; Equivalently $\\frac{x_1}{x_2} = '
              '\\frac{x}{L - x}$: <em>Section $X$ must divide the UDL in the same ratio in which $X$ divides the total '
              'span</em>. (Second derivative $\\frac{d^2M_X}{dx_1^2} = -w\\left(\\frac{L-x}{L} + \\frac{x}{L}\\right) '
              '= -w < 0$ confirms a true maximum.)</li>\n'
              '  <li class="sol-item-final"><strong>Closed-Form Expression for $M_{X,\\max}$:</strong> Substituting '
              '$x_1 = \\frac{ax}{L}$, $y_1 = y_2 = y_X\\left(1 - \\frac{a}{L}\\right)$:<br>$$M_{X,\\max} = w \\cdot '
              '\\frac{y_X + y_X(1 - \\frac{a}{L})}{2} \\cdot a = \\frac{w a x (L - x)}{L}\\left(1 - '
              '\\frac{a}{2L}\\right)$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
              '<span class="sol-badge-safe">Condition: $\\frac{x_1}{a} = \\frac{x}{L}$ (equal ILD edge ordinates $y_1 '
              '= y_2$)</span></li>\n'
              '</ul>',
  'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
  'type': 'Derivation',
  'unit': 4,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_beams_girders',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2022 Q.4 (b))',
  'figure_image': '/images/sa-1/snippets/2022-Q4b.png',
  'id': '2022-Q4b',
  'marks': 7,
  'pi': '1.1.2',
  'q_no': 'Q.4 (b)',
  'question': 'Draw influence line diagram for reaction at B, and BM at D point in a simply supported beam ADBEC as '
              'shown in Figure-4. Also calculate Max BM at D, if a udl of 10 kN/m intensity and 4m length moving on '
              'the girder. Point E is hinged.',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Compound Girder $ADBEC$ Geometry & ILD for Reaction $R_B$ '
              '(Figure-4):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Girder Layout:</strong> Hinge at $A$ ($x = 0$), target point $D$ ($x = 4\\text{ m}$), '
              'roller support $B$ ($x = 8\\text{ m}$), internal hinge $E$ ($x = 12\\text{ m}$, $4\\text{ m}$ from $B$ '
              'and $4\\text{ m}$ from $C$), roller support $C$ ($x = 16\\text{ m}$). Segment $ABE$ acts as overhanging '
              'cantilever supporting simply supported drop-in span $EC$ ($4\\text{ m}$).</li>\n'
              '  <li><strong>(i) ILD for Reaction at $B$ ($R_B$):</strong><br>&bull; <em>Load in $ABE$ ($0 \\le x \\le '
              '12\\text{ m}$):</em> Segment $EC$ carries no load ($M_E = 0$). Taking $\\sum M_A = 0$ on $ABE$: $R_B L_{AB} '
              '- 1\\cdot x = 0 \\implies R_B = \\frac{x}{L_{AB}} = \\frac{x}{8}$.<br>Ordinates: $0$ at $A$, $+0.50$ at $D$, $+1.00$ at $B$, '
              '$+1.50$ at hinge $E$.<br>&bull; <em>Load in $EC$ ($12 \\le x \\le 16\\text{ m}$):</em> Reaction on $EC$ '
              'transferred downward to hinge $E$ is $F_E = \\frac{L - x}{L_{EC}} = \\frac{16 - x}{4}$. Taking $\\sum M_A = 0$ on $ABE$: '
              '$R_B L_{AB} = F_E L_{AE} \\implies R_B = \\frac{L_{AE}}{L_{AB}} F_E = 1.5\\left(\\frac{16 - x}{4}\\right) = \\frac{3(16 - x)}{8}$ ($+1.50$ '
              'at $E$ tapering linearly to $0$ at $C$).</li>\n'
              '</ul><div class="sol-heading">2. ILD for $M_D$ ($x_D = 4\\text{ m}$) & Max BM Under $10\\text{ kN/m}$ '
              'UDL ($4\\text{ m}$ Long):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(ii) ILD for Bending Moment at $D$ ($x_D = 4\\text{ m}$):</strong> First find $R_A$ ($R_A '
              '= 1 - \\frac{x}{8}$ on $ABE$, $R_A = -\\frac{16-x}{8}$ on $EC$):<br>&bull; <em>Load in $AD$ ($0 \\le x '
              '\\le 4\\text{ m}$):</em> $M_D = R_A x_D - 1(x_D - x) = R_A(4) - 1(4 - x) = 0.5 x$ ($0$ at $A$ to $+2.00\\text{ m}$ at '
              '$D$).<br>&bull; <em>Load in $DBE$ ($4 \\le x \\le 12\\text{ m}$):</em> $M_D = R_A x_D = 4\\left(1 - '
              '\\frac{x}{8}\\right) = 4 - 0.5x$ ($+2.00\\text{ m}$ at $D$, $0$ at $B$, $-2.00\\text{ m}$ at '
              '$E$).<br>&bull; <em>Load in $EC$ ($12 \\le x \\le 16\\text{ m}$):</em> $M_D = R_A x_D = -\\frac{16 - '
              'x}{2}$ ($-2.00\\text{ m}$ at $E$ to $0$ at $C$).</li>\n'
              '  <li><strong>ILD Ordinate Table:</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Position $x$</th><th>$A$ ($0\\text{ m}$)</th><th>$D$ ($4\\text{ m}$)</th><th>$B$ '
              '($8\\text{ m}$)</th><th>$E$ ($12\\text{ m}$)</th><th>$C$ ($16\\text{ m}$)</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>$R_B$ '
              '(kN/kN)</td><td>$0$</td><td>$+0.50$</td><td>$+1.00$</td><td>$+1.50$</td><td>$0$</td></tr>\n'
              '        <tr><td>$M_D$ '
              '(m)</td><td>$0$</td><td>$+2.00$</td><td>$0$</td><td>$-2.00$</td><td>$0$</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '  <li class="sol-item-final"><strong>(iii) Maximum Positive &amp; Negative BM at $D$ ($w = 10\\text{ '
              'kN/m}, a = 4\\text{ m}$):</strong> Using $M_{D,\\max} = w \\cdot A_{\\text{ILD}} = w \\cdot \\left[2 \\cdot \\frac{1}{2}(y_{\\text{edge}} + y_{\\text{peak}})\\left(\\frac{a}{2}\\right)\\right]$:<br>&bull; <em>Max Sagging BM:</em> Place $4\\text{ m}$ UDL '
              'symmetrically on positive triangle $ADB$ ($x = 2\\text{ m}$ to $6\\text{ m}$, $y_1 = y_2 = 1.0\\text{ '
              'm}$, peak $2.0\\text{ m}$):<br>$$M_{D,\\max}^+ = 10 \\times \\left[2 \\times \\frac{1}{2}(1.0 + '
              '2.0)(2)\\right] = 10(6.0) = +60.0\\text{ kN}\\cdot\\text{m}$$<br>&bull; <em>Max Hogging BM:</em> Place '
              '$4\\text{ m}$ UDL symmetrically over negative triangle $BEC$ at hinge $E$ ($x = 10\\text{ m}$ to '
              '$14\\text{ m}$, $y_1 = y_2 = -1.0\\text{ m}$, peak $-2.0\\text{ m}$):<br>$$M_{D,\\max}^- = w \\cdot A_{\\text{ILD}}^- = 10 \\times '
              '(-6.0) = -60.0\\text{ kN}\\cdot\\text{m}$$<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_B$ peak $+1.50$ at $E$; $M_D$ '
              'peaks $\\pm 2.00\\text{ m}$ at $D, E$; Max BM at $D = \\pm 60.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Lines for Reactions, Shear Force & BM in Girders',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_influence_line_diagrams_trusses',
  'co': 'CO4',
  'figure_caption': 'Original Question Paper (2022 Q.5)',
  'figure_image': '/images/sa-1/snippets/2022-Q5.png',
  'id': '2022-Q5',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.5',
  'question': 'Draw influence line diagram for member forces AB, BC, CD, AC of a truss shown in Figure-5. Also '
              'calculate maximum forces in members BC and CD, if a 10 kN/m udl of length 4m is moving on the bottom '
              'chord of truss.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_2022_q5_truss_ild.png" alt="Influence '
              'Line Diagrams for Truss Members AC, AB, BC &amp; CD — Dec 2022 Q.5" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Influence Line Diagrams for Truss Members AC, AB, BC '
              '&amp; CD — Dec 2022 Q.5</span></div>\n'
              '<div class="sol-heading">1. Truss Properties & Influence Lines for $AB, AC, BC, CD$ (Figure-5):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Truss Geometry:</strong> Pratt/N-type truss with $8$ bottom panels of $4\\text{ m}$ each '
              '($L = 32\\text{ m}$), constant height $h = 4\\text{ m}$, load moves along the <em>bottom chord</em>. '
              'Center bay spans $D(12\\text{ m})$ to $B(16\\text{ m})$ on the bottom chord ($C$ and $A$ above them on '
              'the top chord):<br>&bull; Top chord $AC$ (section cut about opposite bottom joint $B$ at $x = a = 16\\text{ '
              'm}, b = 16\\text{ m}$): $F_{AC} = -\\frac{M_B}{h} \\implies y_{\\max} = -\\frac{a b}{L h} = -\\frac{16(16)}{32(4)} = -2.00$ (negative '
              'triangle, apex at $B(16\\text{ m})$).<br>&bull; Vertical hanger $AB$ (isolating unloaded top/bottom '
              'joint $A$ or $B$): for bottom-chord moving loads, joint $A$ carries zero vertical load outside panel '
              '$AB$, and resolving vertically gives $F_{AB} = 0$ identically.<br>&bull; Diagonal $BC$ ($\\theta = '
              '45^\\circ, \\sin 45^\\circ = \\frac{1}{\\sqrt{2}} = 0.7071$) in panel $D(12)\\text{–}B(16)$:<br>Unit '
              'load in $[0, 12\\text{ m}]$ (left of $D$): $F_{BC} = -\\frac{R_R}{\\sin 45^\\circ} = -\\frac{x}{L\\sin 45^\\circ} = '
              '-\\frac{x\\sqrt{2}}{32}$. At $x = 12\\text{ m}$ ($D$): $y_D = -\\frac{12\\sqrt{2}}{32} = -0.5303$ '
              '(Comp.).<br>Unit load in $[16, 32\\text{ m}]$ (right of $B$): $F_{BC} = +\\frac{R_L}{\\sin 45^\\circ} = +\\frac{L - x}{L\\sin 45^\\circ} = '
              '+\\frac{(32 - x)\\sqrt{2}}{32}$. At $x = 16\\text{ m}$ ($B$): $y_B = +\\frac{16\\sqrt{2}}{32} = '
              '+0.7071$ (Tens.).<br>Zero crossing in panel $DB$ ($12 \\le x \\le 16\\text{ m}$): $x_0 = x_D + p\\left(\\frac{|y_D|}{|y_D| + y_B}\\right) = 12 + '
              '4\\left(\\frac{0.5303}{0.5303 + 0.7071}\\right) = 12 + 4\\left(\\frac{3}{7}\\right) = 13.714\\text{ '
              'm}$.<br>&bull; Vertical post $CD$ (section cutting $AC, CD$, and next bottom chord): vertical '
              'equilibrium gives $F_{CD} = -F_{BC}\\sin 45^\\circ$.<br>At $D(12\\text{ m})$: $y_D = +0.375$ (Tens.); '
              'at $B(16\\text{ m})$: $y_B = -0.500$ (Comp.); zero crossing at $x_0 = 13.714\\text{ m}$.</li>\n'
              '</ul><div class="sol-heading">2. Maximum Forces in $BC$ & $CD$ for $10\\text{ kN/m}$ UDL ($a = 4\\text{ '
              'm}$ Long):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Maximum Tensile Force in Diagonal $BC$ (Straddling Positive Apex $B$ at $x = 16\\text{ '
              'm}$):</strong><br>&bull; Left segment $L_1 = 16 - 13.714 = 2.286\\text{ m}$, right segment $L_2 = 16\\text{ '
              'm}$. Equal-ordinate rule ($\\frac{x_1}{L_1} = \\frac{a - x_1}{L_2}$):<br>$$\\frac{x_1}{2.286} = \\frac{4 - x_1}{16} \\implies 16 x_1 = 9.143 - '
              '2.286 x_1 \\implies x_1 = 0.500\\text{ m (left of } B\\text{)}, \\quad x_2 = 3.500\\text{ m (right of } '
              'B\\text{)}$$<br>&bull; Edge ordinate $y_{\\text{edge}} = y_B\\left(\\frac{L_2 - x_2}{L_2}\\right) = 0.7071\\left(\\frac{16 - 3.5}{16}\\right) = '
              '0.5524$. Area $A^+ = \\frac{1}{2}(y_B + y_{\\text{edge}}) a = \\frac{1}{2}(0.7071 + 0.5524)(4) = 2.519\\text{ m}$.<br>$$F_{BC,\\max}^+ = w \\cdot A^+ = 10 '
              '\\times 2.519 = +25.19\\text{ kN (Tension)}$$</li>\n'
              '  <li><strong>Maximum Compressive Force in Diagonal $BC$ (Straddling Negative Apex $D$ at $x = '
              '12\\text{ m}$):</strong><br>&bull; Left segment $L_1 = 12\\text{ m}$, right segment $L_2 = 13.714 - 12 = '
              '1.714\\text{ m}$. Equal-ordinate rule ($\\frac{x_1}{L_1} = \\frac{a - x_1}{L_2}$):<br>$$\\frac{x_1}{12} = \\frac{4 - x_1}{1.714} \\implies x_1 = '
              '3.500\\text{ m (left of } D\\text{)}, \\quad x_2 = 0.500\\text{ m (right of } D\\text{)}$$<br>&bull; '
              'Edge ordinate $y_{\\text{edge}} = y_D\\left(\\frac{L_1 - x_1}{L_1}\\right) = -0.5303\\left(\\frac{12 - 3.5}{12}\\right) = -0.3756$. Area $A^- = '
              '\\frac{1}{2}(y_D + y_{\\text{edge}}) a = \\frac{1}{2}(-0.5303 - 0.3756)(4) = -1.812\\text{ m}$.<br>$$F_{BC,\\max}^- = w \\cdot A^- = 10(-1.812) = -18.12\\text{ '
              'kN (Compression)}$$</li>\n'
              '  <li class="sol-item-final"><strong>Maximum Forces in Vertical $CD$ ($F_{CD} = -F_{BC}\\sin '
              '45^\\circ$):</strong> Since its zero-crossing ($13.714\\text{ m}$) and apex positions are '
              'identical:<br>&bull; <em>Max Compression (UDL straddling $B$):</em> $F_{CD,\\max}^- = -25.19 \\times '
              '0.7071 = -17.81\\text{ kN (Comp.)}$.<br>&bull; <em>Max Tension (UDL straddling $D$):</em> '
              '$F_{CD,\\max}^+ = +18.12 \\times 0.7071 = +12.81\\text{ kN (Tens.)}$.<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$AB = '
              '0$, $AC$ peak $-2.0$; $F_{BC}: +25.19\\text{ kN (T)} / -18.12\\text{ kN (C)}$; $F_{CD}: -17.81\\text{ '
              'kN (C)} / +12.81\\text{ kN (T)}$</span></li>\n'
              '</ul>',
  'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_pulley_saddle_anchor_cables',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2022 Q.6 (a))',
  'figure_image': '/images/sa-1/snippets/2022-Q6a.png',
  'id': '2022-Q6a',
  'marks': 4,
  'pi': '1.1.1',
  'q_no': 'Q.6 (a)',
  'question': 'Write notes on "Analysis of Pulley and Saddle supports".',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_pulley_vs_saddle.png" alt="Force '
              'Equilibrium at Tower Top — Guide Pulley vs Roller Saddle — Dec 2022 Q.6(a)" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Force Equilibrium at Tower Top — Guide Pulley vs '
              'Roller Saddle — Dec 2022 Q.6(a)</span></div>\n'
              '<div class="sol-heading">1. Tower Saddle vs Guide Pulley Support Analysis (S. Ramamrutham):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Purpose:</strong> At tower tops of suspension bridges, the main cable changes inclination '
              'from $\\theta_1$ (main span side) to $\\theta_2$ (anchor backstay side). Two arrangements transfer this '
              'load to the tower piers:</li>\n'
              '  <li><strong>(i) Guide Pulley Arrangement:</strong><br>&bull; The main cable runs continuously over a '
              'frictionless circular pulley fixed to a pin at the tower top.<br>&bull; Frictionless pin equality keeps '
              'cable tension identical on both sides: $T_1 = T_2 = T$.<br>&bull; Resolving forces at tower '
              'top:<br>Vertical downward reaction on tower: $V_{\\text{pier}} = T(\\sin\\theta_1 + '
              '\\sin\\theta_2)$.<br>Horizontal force exerted on tower (toward main span): $H_{\\text{pier}} = '
              'T(\\cos\\theta_1 - \\cos\\theta_2)$.<br>&bull; Unless $\\theta_1 = \\theta_2$, a net unbalanced '
              'horizontal shear $H_{\\text{pier}}$ bends the tall pier with moment $H_{\\text{pier}} \\times '
              '(\\text{tower height})$.</li>\n'
              '  <li class="sol-item-final"><strong>(ii) Saddle on Rollers Arrangement:</strong><br>&bull; The cable '
              'rests on a curved steel saddle mounted over cylindrical rollers on the tower cap.<br>&bull; Because '
              'rollers resist zero horizontal thrust, the saddle moves slightly until the horizontal components of '
              'cable tension balance identically: $H_1 = H_2 = H$ (whereas $T_1 = H\\sec\\theta_1 \\ne T_2 = '
              'H\\sec\\theta_2$).<br>&bull; Unbalanced horizontal thrust vanishes ($H_{\\text{pier}} = 0$), and the '
              'tower carries purely concentric vertical compression $V_{\\text{pier}} = H(\\tan\\theta_1 + '
              '\\tan\\theta_2)$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Tower Support Comparison Table:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Summary Comparison (S. Ramamrutham):</strong>\n'
              '    <table class="sol-table">\n'
              '      <thead><tr><th>Criterion</th><th>(i) Guide Pulley Support</th><th>(ii) Roller Saddle '
              'Support</th></tr></thead>\n'
              '      <tbody>\n'
              '        <tr><td>Cable Tensions</td><td>$T_1 = T_2 = T$</td><td>$T_1\\cos\\theta_1 = T_2\\cos\\theta_2 = '
              'H$</td></tr>\n'
              '        <tr><td>Vertical Load on Pier</td><td>$T(\\sin\\theta_1 + '
              '\\sin\\theta_2)$</td><td>$H(\\tan\\theta_1 + \\tan\\theta_2)$</td></tr>\n'
              '        <tr><td>Horizontal Shear on Pier</td><td>$T(\\cos\\theta_1 - \\cos\\theta_2) \\ne '
              '0$</td><td>$0$ (pure axial compression)</td></tr>\n'
              '      </tbody>\n'
              '    </table>\n'
              '  </li>\n'
              '</ul>',
  'topic': 'Pulley and Saddle Supports for Suspension Bridge Towers',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2022 Q.6 (b))',
  'figure_image': '/images/sa-1/snippets/2022-Q6b.png',
  'id': '2022-Q6b',
  'marks': 10,
  'pi': '1.1.2',
  'q_no': 'Q.6 (b)',
  'question': 'A suspension cable 40m span supported at same level. The central dip is 4m. It is carrying a UDL of 10 '
              'kN/m including its own weight. Calculate maximum axial tension in cable.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Cable Parameters, Horizontal Thrust & Support Reactions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Given Data:</strong> Parabolic suspension cable supported at the same level over span $L '
              '= 40\\text{ m}$, central dip $h = 4\\text{ m}$, UDL $w = 10\\text{ kN/m}$ over entire horizontal span '
              '(including self-weight).</li>\n'
              '  <li><strong>Vertical Support Reactions ($V_A, V_B$):</strong> By symmetry:<br>$$V_A = V_B = '
              '\\frac{wL}{2} = \\frac{10 \\times 40}{2} = 200.0\\text{ kN}$$</li>\n'
              '  <li><strong>Horizontal Tension Component ($H$):</strong> Equating bending moment at lowest central '
              'point ($x = 20\\text{ m}, y = 4\\text{ m}$) to zero:<br>$$V_A\\left(\\frac{L}{2}\\right) - '
              'w\\left(\\frac{L}{2}\\right)\\left(\\frac{L}{4}\\right) - H \\cdot h = 0 \\implies H = \\frac{w '
              'L^2}{8h} = \\frac{10(40)^2}{8(4)} = \\frac{16000}{32} = 500.0\\text{ kN}$$</li>\n'
              '</ul><div class="sol-heading">2. Maximum Axial Tension, Support Inclination & Cable Length:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Support Slope Check ($\\theta_{\\max}$):</strong> At $x = 0$ and $x = L$, slope '
              '$\\tan\\theta_{\\max} = \\frac{4h}{L} = \\frac{4(4)}{40} = 0.40 \\implies \\theta_{\\max} = '
              '\\tan^{-1}(0.40) = 21.80^\\circ$ (Check: $\\frac{V_A}{H} = \\frac{200}{500} = 0.40$).</li>\n'
              '  <li><strong>Maximum Axial Tension ($T_{\\max}$ at Supports):</strong><br>$$T_{\\max} = \\sqrt{H^2 + '
              'V_A^2} = \\sqrt{500^2 + 200^2} = \\sqrt{250000 + 40000} = \\sqrt{290000} = 538.52\\text{ '
              'kN}$$<br>&bull; Minimum axial tension (at midspan lowest point): $T_{\\min} = H = 500.0\\text{ '
              'kN}$.</li>\n'
              '  <li class="sol-item-final"><strong>Length of Cable ($S$, parabolic formula):</strong><br>$$S = L + '
              '\\frac{8h^2}{3L} = 40 + \\frac{8(4)^2}{3(40)} = 40 + \\frac{128}{120} = 41.07\\text{ m}$$<br><span '
              'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
              'class="sol-badge-safe">Maximum Axial Tension $T_{\\max} = 538.52\\text{ kN}$ ($\\theta_{\\max} = '
              '21.80^\\circ, T_{\\min} = 500\\text{ kN}, S = 41.07\\text{ m}$)</span></li>\n'
              '</ul>',
  'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL3',
  'cluster_id': 'sa1_three_hinged_parabolic_arches',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2022 Q.7)',
  'figure_image': '/images/sa-1/snippets/2022-Q7.png',
  'id': '2022-Q7',
  'marks': 14,
  'pi': '1.1.2',
  'q_no': 'Q.7',
  'question': 'A three hinged parabolic arch of 100 m span and 20 m central rise carries a uniformly distributed load '
              'of 2 kN/m length on the right hand portion. Determine the maximum bending moment in the arch.',
  'rep_frequency': '100% Guaranteed (4/4 Papers)',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-heading">1. Arch Geometry, Reactions & Horizontal Thrust ($H$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Arch Profile &amp; Loading:</strong> 3-hinged parabolic arch of span $L = 100\\text{ m}$, '
              'central rise $r = 20\\text{ m}$, carrying UDL $w = 2\\text{ kN/m}$ on right half ($50 \\le x \\le '
              '100\\text{ m}$). Total load $W = w\\frac{L}{2} = 2(50) = 100\\text{ kN}$ acting at $\\bar{x} = \\frac{3L}{4} = 75\\text{ m}$.<br>&bull; '
              'Parabolic arch ordinate: $y = \\frac{4r}{L^2}x(L - x) = \\frac{4(20)}{100^2}x(100 - x) = 0.8x - '
              '0.008x^2$.</li>\n'
              '  <li><strong>Vertical &amp; Horizontal Support Reactions:</strong><br>&bull; $\\sum M_A = 0 \\implies V_B L = W\\bar{x} \\implies '
              'V_B(100) = 100(75) = 7500 \\implies V_B = 75.0\\text{ kN}\\;(\\uparrow)$; $V_A = W - V_B = 100 - 75 = 25.0\\text{ '
              'kN}\\;(\\uparrow)$.<br>&bull; Crown hinge condition ($M_C = 0$ on unloaded left half): $V_A\\left(\\frac{L}{2}\\right) - H r = 0 \\implies V_A(50) - H(20) '
              '= 0 \\implies 25(50) = 20H \\implies H = 62.5\\text{ kN}$.</li>\n'
              '</ul><div class="sol-heading">2. Calculus Maximization on Both Halves of the Arch:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>Left Half ($0 \\le x \\le 50\\text{ m}$, unloaded):</strong><br>&bull; Bending moment: '
              '$M(x) = V_A x - H y(x) = 25x - 62.5(0.8x - 0.008x^2) = 25x - 50x + 0.5x^2 = -25x + 0.5x^2$.<br>&bull; '
              'Critical point: $\\frac{dM}{dx} = -25 + x = 0 \\implies x = 25.0\\text{ m}$ (quarter-span). Second '
              'derivative $\\frac{d^2M}{dx^2} = +1 > 0$ (local minimum / max hogging).<br>&bull; Maximum Hogging BM: '
              '$M_{\\max}^- = -25(25) + 0.5(25)^2 = -625 + 312.5 = -312.5\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li class="sol-item-final"><strong>Right Half ($u = L - x = 100 - x$ from $B$, $0 \\le u \\le 50\\text{ m}$, '
              'loaded with $w = 2\\text{ kN/m}$):</strong><br>&bull; Bending moment: $M(u) = V_B u - \\frac{w u^2}{2} - H '
              'y(u) = 75u - u^2 - 62.5(0.8u - 0.008u^2) = 25u - 0.5u^2$.<br>&bull; Critical point: $\\frac{dM}{du} = '
              '25 - u = 0 \\implies u = 25.0\\text{ m}$ ($x = 75.0\\text{ m}$). Second derivative $\\frac{d^2M}{du^2} '
              '= -1 < 0$ (max sagging).<br>&bull; Maximum Sagging BM: $M_{\\max}^+ = 25(25) - 0.5(25)^2 = 625 - 312.5 '
              '= +312.5\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
              'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = 25\\text{ kN}, V_B = '
              '75\\text{ kN}, H = 62.5\\text{ kN}$; Maximum BM $= +312.5\\text{ kN}\\cdot\\text{m}$ (at $75\\text{ '
              'm}$) &amp; $-312.5\\text{ kN}\\cdot\\text{m}$ (at $25\\text{ m}$)</span></li>\n'
              '</ul>',
  'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': '',
  'year': '2022'},
 {'bl': 'BL2',
  'cluster_id': 'sa1_general_cable_theorem_behavior',
  'co': 'CO5',
  'figure_caption': 'Original Question Paper (2022 Q.8)',
  'figure_image': '/images/sa-1/snippets/2022-Q8.png',
  'id': '2022-Q8',
  'marks': 14,
  'pi': '1.1.1',
  'q_no': 'Q.8',
  'question': 'Write notes on: i. Temperature stresses in cable ii. General Cable theorm iii. Lack of fit and support '
              'movement in indeterminate structures iv. Three moment theorm',
  'rep_frequency': '75% High Probability (3/4 Papers)',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/sa-1/solutions/sol_three_moment_superposition.png" '
              'alt="Clapeyron\'s Three-Moment Superposition of Free &amp; Hogging Moments (Part iv) — Dec 2022 Q.8" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Clapeyron\'s Three-Moment '
              'Superposition of Free &amp; Hogging Moments (Part iv) — Dec 2022 Q.8</span></div>\n'
              '<div class="sol-heading">1. (i) Temperature Stresses in Cable & (ii) General Cable Theorem:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(i) Temperature Stresses in a Parabolic Cable:</strong><br>&bull; Parabolic cable length '
              '$S \\approx L + \\frac{8h^2}{3L}$. Differentiating w.r.t. central dip $h$ gives $\\frac{dS}{dh} = '
              '\\frac{16h}{3L} \\implies \\Delta h = \\frac{3L}{16h}\\Delta S$.<br>&bull; A uniform temperature rise '
              '$+\\Delta T$ increases cable length by $\\Delta S = \\alpha\\,\\Delta T\\,S$, increasing central dip '
              'by:<br>$$\\Delta h = \\frac{3L}{16h}\\,\\alpha\\,\\Delta T\\,S$$<br>&bull; Because $H = '
              '\\frac{wL^2}{8h}$, logarithmic differentiation gives fractional thrust change $\\frac{\\Delta H}{H} = '
              '-\\frac{\\Delta h}{h} \\implies \\Delta H = -H\\frac{\\Delta h}{h} = -\\frac{3 w L^3}{128 '
              'h^3}\\alpha\\,\\Delta T\\,S$ (a temperature rise decreases horizontal tension; a drop increases '
              'it).</li>\n'
              '  <li><strong>(ii) General Cable Theorem:</strong><br>&bull; For any flexible cable under arbitrary '
              'vertical loads, the product of horizontal tension $H$ and vertical cable dip $y$ (measured below the '
              'chord joining supports $A$ and $B$) at any section equals the simply supported beam moment $M_{0,x}$ at '
              'that section:<br>$$H \\cdot y = M_{0,x}$$<br>&bull; <em>Significance:</em> The cable profile mirrors '
              'the SS beam BMD inverted and scaled by $1/H$.</li>\n'
              '</ul><div class="sol-heading">2. (iii) Lack of Fit / Support Movement & (iv) Three Moment '
              'Theorem:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><strong>(iii) Lack of Fit &amp; Support Movement in Indeterminate Structures:</strong><br>&bull; '
              'Unlike determinate systems (which adjust geometrically without stress), indeterminate systems develop '
              'internal locked-in stresses when a redundant member has length error $\\Delta L$ or a redundant support '
              'settles by $\\delta_s$.<br>&bull; Compatibility for 1st-degree redundant $X$: $\\sum \\frac{PkL}{AE} + '
              'X\\sum \\frac{k^2L}{AE} + \\Delta L = 0$ (lack of fit) or $\\Delta_{jL} + R_j\\delta_{jj} = -\\delta_s$ '
              '(support settlement).<br>&bull; <em>Example:</em> If a propped cantilever ($L$) settles by $\\delta_s$ '
              'at the prop, $R_B = \\frac{3EI}{L^3}(\\Delta_{BL} - \\delta_s)$.</li>\n'
              '  <li class="sol-item-final"><strong>(iv) Three Moment Theorem (Clapeyron\'s Equation):</strong> '
              'Relates bending moments at three consecutive supports $A, B, C$ of spans $L_1, L_2$ using slope '
              'continuity ($\\theta_{B,L} = \\theta_{B,R}$):<br>$$M_A L_1 + 2M_B(L_1 + L_2) + M_C L_2 + '
              '\\frac{6a_1\\bar{x}_{1,L}}{L_1} + \\frac{6a_2\\bar{x}_{2,R}}{L_2} = 0$$<br>(For unequal flexural '
              'rigidities $I_1, I_2$: divide each span length and loading term by $I_1$ and $I_2$ respectively; for '
              'support settlements $\\delta_A, \\delta_B, \\delta_C$: equate RHS to $-6E\\left(\\frac{\\delta_A - '
              '\\delta_B}{L_1} + \\frac{\\delta_C - \\delta_B}{L_2}\\right)$.)<br>&bull; <em>Common '
              '$\\frac{6a\\bar{x}}{L}$ Terms:</em> Full UDL $w \\implies \\frac{wL^3}{4}$; central load $W \\implies '
              '\\frac{3WL^2}{8}$; eccentric load $W$ at $a, b \\implies \\frac{Wab(L+a)}{L}$ (about left) / '
              '$\\frac{Wab(L+b)}{L}$ (about right).</li>\n'
              '</ul>',
  'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
  'type': 'Theory',
  'unit': 5,
  'unit_name': '',
  'year': '2022'}]

verified_questions = questions
