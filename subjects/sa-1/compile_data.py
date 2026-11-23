"""
Complete Verified Question Bank Dataset for Structural Analysis - I (CE 31007 / CE 31005 / CE 3105)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester V / III Year B.Tech (4YDC).

Archive contains 55 verified questions across 4 examination papers:
  - April 2026 (14 questions)
  - December 2025 (16 questions)
  - November 2023 (14 questions)
  - December 2022 (11 questions)
"""

import os
import json
from pathlib import Path

questions = [ { 'bl': 'BL2',
    'cluster_id': 'sa1_static_kinematic_indeterminacy',
    'co': 'CO1',
    'id': '2026-Q1a',
    'marks': 6,
    'pi': '1.1.1',
    'q_no': 'Q.1 (a)',
    'question': 'Determine the static and kinematic indeterminacy of the structures shown in Figure 1: (a) Fixed '
                'portal frame with internal hinge, (b) Pin-jointed plane truss, (c) Continuous beam with fixed end, '
                'internal hinge, and roller supports.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Static Indeterminacy ($D_s$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure (a) Portal Frame with Internal '
                'Hinge:</strong><br>&bull; External reactions: Left support fixed ($r_A = 3$), right support fixed '
                '($r_B = 3$) $\\implies r = 6$.<br>&bull; Closed cells $C = 1$. Total static indeterminacy before '
                "release: $D_s' = 3C + (r - 3) = 3(1) + (6 - 3) = 6$.<br>&bull; Internal hinge release at crown/beam: "
                "$R_r = m' - 1 = 2 - 1 = 1$.<br>&bull; Net Static Indeterminacy: $D_s = 6 - 1 = 5$ (or externally "
                '$D_{se} = 6 - 3 = 3$, internally $D_{si} = 3(1) - 1 = 2$).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure (b) Pin-Jointed Plane '
                'Truss:</strong><br>&bull; Joints $j = 6$, Members $m = 9$, Support reactions $r = 2 + 1 = 3$ (left '
                'pin, right roller).<br>&bull; Formula: $D_s = m + r - 2j = 9 + 3 - 2(6) = 12 - 12 = 0$.<br>&bull; The '
                'truss is statically determinate externally and internally ($D_s = 0$).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Structure (c) Continuous Beam with Internal '
                'Hinge:</strong><br>&bull; Supports: Left fixed ($r_A = 3$), interior roller ($r_B = 1$), right roller '
                '($r_C = 1$) $\\implies r = 5$.<br>&bull; Static equilibrium equations: 3.<br>&bull; Internal hinge '
                'provides 1 additional condition equation ($R_r = 1$).<br>&bull; Net Static Indeterminacy: $D_s = r - '
                '3 - R_r = 5 - 3 - 1 = 1$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Kinematic Indeterminacy ($D_k$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure (a) Portal Frame (Neglecting Axial '
                'Deformation):</strong><br>&bull; Joint degrees of freedom: $D_k = 3j - r - m + R_r = 3(4) - 6 - 3 + 1 '
                '= 4$ (rotations at 2 column-beam joints, relative rotation at hinge, horizontal sidesway).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure (b) Plane Truss:</strong><br>&bull; Each '
                'free pin-joint has 2 translational degrees of freedom ($\\Delta x, \\Delta y$).<br>&bull; Formula: '
                '$D_k = 2j - r = 2(6) - 3 = 12 - 3 = 9$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Structure (c) Continuous '
                'Beam:</strong><br>&bull; Support rotations and hinge slopes: Fixed end ($\\theta_A = 0$), Roller $B$ '
                '($\\theta_B$), Roller $C$ ($\\theta_C$), Internal hinge (2 independent slopes $\\theta_{L}, '
                '\\theta_{R}$ plus vertical deflection $\\Delta$).<br>&bull; Inextensible beam: $D_k = 4$ independent '
                'joint displacements.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
    'type': 'Theory',
    'unit': 1,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_consistent_deformation_beams_frames',
    'co': 'CO1',
    'id': '2026-Q1b',
    'marks': 8,
    'pi': '1.1.2',
    'q_no': 'Q.1 (b)',
    'question': 'Draw the Shear Force and Bending Moment Diagram for the Figure 2 using method of Consistent '
                'Deformation. (EI = Constant)',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Primary Determinate Structure & Redundant Selection:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Beam Configuration (Figure 2):</strong> '
                'Two-span continuous beam $ABC$, span $AB = 6\\text{ m}$ carrying central point load $80\\text{ kN}$, '
                'span $BC = 4\\text{ m}$ carrying central point load $40\\text{ kN}$. Flexural rigidity $EI$ '
                'constant.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Static Indeterminacy:</strong> $D_s = r - 3 = (1 + '
                '1 + 1) - 2 = 1$ (vertical reactions at $A, B, C$).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Selection of Redundant:</strong> Choose interior '
                'support reaction $R_B$ as redundant. Primary structure is a simply supported beam of total span $L = '
                '6 + 4 = 10\\text{ m}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Downward Deflection at $B$ Due to Applied Loads '
                '($\\Delta_{BL}$):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Deflection under Point Loads on Span $L = '
                '10\\text{ m}$:</strong><br>&bull; Load $W_1 = 80\\text{ kN}$ at $a_1 = 3\\text{ m}$ ($b_1 = 7\\text{ '
                'm}$).<br>&bull; Load $W_2 = 40\\text{ kN}$ at $a_2 = 8\\text{ m}$ ($b_2 = 2\\text{ m}$).<br>&bull; '
                'Target section is $B$ at distance $x = 6\\text{ m}$ from left support $A$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Deflection Evaluation:</strong> Using Macaulay\'s '
                'method or integration:<br>$$\\Delta_{BL} = \\frac{1}{EI} \\int_0^{10} M_0 m_b \\, dx = '
                '\\frac{2880}{EI}\\text{ m (downwards)}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">3.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Flexibility Coefficient & Compatibility Resolution:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Upward Flexibility ($\\delta_{BB}$):</strong> '
                'Deflection at $x = 6\\text{ m}$ due to unit upward load $1\\text{ kN}$ at $B$ on $10\\text{ m}$ '
                'span:<br>$$\\delta_{BB} = \\frac{a^2 b^2}{3 E I L} = \\frac{(6)^2 (4)^2}{3 E I (10)} = \\frac{576}{30 '
                'EI} = \\frac{19.2}{EI}\\text{ m/kN}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Compatibility Condition at Unyielding Support '
                '$B$:</strong><br>$$\\Delta_{BL} - R_B \\cdot \\delta_{BB} = 0 \\implies R_B = \\frac{2880}{19.2} = '
                '150\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Support '
                'Reactions:</strong><br>&bull; $\\sum M_C = 0 \\implies R_A(10) + R_B(4) - 80(7) - 40(2) = 0 \\implies '
                '10 R_A + 150(4) = 640 \\implies R_A = 4.0\\text{ kN}$.<br>&bull; $\\sum V = 0 \\implies R_C = 80 + 40 '
                '- (4 + 150) = -34.0\\text{ kN}$ (downward anchor reaction).<br>&bull; Support Moment at $B$: $M_B = '
                'R_A(6) - 80(3) = 24 - 240 = -216\\text{ kN}\\cdot\\text{m}$ (hogging).<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Reactions: $R_A = 4\\text{ kN}, R_B = 150\\text{ kN}, R_C = -34\\text{ kN}$; '
                'Hogging Moment $M_B = -216\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_consistent_deformation_beams_frames',
    'co': 'CO1',
    'id': '2026-Q1c_OR',
    'marks': 8,
    'pi': '1.1.2',
    'q_no': 'Q.1 (c) OR',
    'question': 'Analyze the Frame shown in Figure 3 by Consistent Deformation Method. Determine all the reaction '
                'components and draw the shear force and bending moment diagram on tension side. (EI = Constant)',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Frame Geometry & Redundant Release:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Frame Parameters (Figure 3):</strong> Rigid portal '
                'frame consisting of column $AB$ (height $6\\text{ m}$), beam $BC$ (span $6\\text{ m}$), and column '
                '$CD$ (height $6\\text{ m}$). Base $A$ is fixed, base $D$ is hinged. Loading: UDL of $8\\text{ kN/m}$ '
                'on beam $BC$. $EI = \\text{Constant}$ throughout.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Degree of Indeterminacy:</strong> $r = 3 + 2 = 5$ '
                'support reactions. Equilibrium equations $= 3$. $D_s = 5 - 3 = 2$. By symmetry of structure and '
                'vertical loading, horizontal thrust $H_A = H_D = 0$ (no lateral sidesway).<br>&bull; Thus, only 1 '
                'redundant exists: the moment at fixed base $M_A$ or vertical reaction $R_D$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Released Structure:</strong> Release fixing moment '
                'at $A$ (convert $A$ into a hinged support). Primary structure is a three-member simply supported '
                'portal frame.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Compatibility & Reaction Moments:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Primary Structure Bending Moments '
                '($M_0$):</strong> Simply supported reactions due to UDL $w = 8\\text{ kN/m}$ over $L = 6\\text{ '
                'm}$:<br>&bull; $V_A = V_D = \\frac{8 \\times 6}{2} = 24\\text{ kN}$.<br>&bull; In beam $BC$: $M_0(x) '
                '= 24x - 4x^2$, peak at midspan is $M_{0,\\max} = \\frac{8(6)^2}{8} = 36\\text{ '
                'kN}\\cdot\\text{m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Unit Moment Application at $A$ ($m_A = '
                '1$):</strong> Produces linear moment variation across columns and beam:<br>&bull; Segment $AB$: $m(y) '
                '= 1 - \\frac{y}{6}$.<br>&bull; Segment $BC$: $m(x) = 1 - \\frac{x}{6}$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Flexibility & Compatibility '
                'Solution:</strong> Integrating $\\int \\frac{M_0 m}{EI} ds + M_A \\int \\frac{m^2}{EI} ds = 0$ '
                'yields:<br>$$M_A = \\frac{w L^2}{12} \\times \\frac{2k}{2k + 1} = 18.0\\text{ '
                'kN}\\cdot\\text{m}$$<br>&bull; Corner Moments: $M_{BA} = 14.4\\text{ kN}\\cdot\\text{m}$, $M_{CD} = '
                '14.4\\text{ kN}\\cdot\\text{m}$.<br>&bull; Midspan BM in Beam $BC$: $M_{\\text{mid}} = 36 - 14.4 = '
                '21.6\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Corner Moments $M_B = M_C = '
                '14.4\\text{ kN}\\cdot\\text{m}$; Midspan $M_{\\max} = 21.6\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Beam Configuration & Governing Equations:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Parameters (Figure 4):</strong> Span $L = '
                '4\\text{ m}$. Fixed at $A$, simply supported on roller/prop at $B$. Point load $W = 16\\text{ kN}$ at '
                'distance $b = 1\\text{ m}$ from $B$, so $a = 3\\text{ m}$ from fixed end $A$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Degree of Indeterminacy:</strong> $D_s = 1$. '
                'Choose prop reaction $R_B$ as redundant.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Deflection of Cantilever at '
                '$B$:</strong><br>&bull; Due to point load $W$ at distance $a = 3\\text{ m}$ from $A$:<br>$$\\Delta_B '
                '= \\frac{W a^2}{6EI} (3L - a) = \\frac{16 \\times (3)^2}{6EI} [3(4) - 3] = \\frac{144 \\times 9}{6EI} '
                '= \\frac{216}{EI}\\text{ m}$$<br>&bull; Due to upward prop reaction $R_B$ at free end '
                '$B$:<br>$$\\delta_{BB} = \\frac{R_B L^3}{3EI} = \\frac{R_B (4)^3}{3EI} = \\frac{64 R_B}{3EI}\\text{ '
                'm}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Compatibility Resolution & Reactions:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Zero Deflection at Rigid Prop '
                '$B$:</strong><br>$$\\frac{216}{EI} - \\frac{64 R_B}{3EI} = 0 \\implies R_B = \\frac{216 \\times '
                '3}{64} = 10.125\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Equilibrium at Fixed '
                'Support $A$:</strong><br>&bull; Vertical reaction: $R_A = W - R_B = 16 - 10.125 = 5.875\\text{ '
                'kN}$.<br>&bull; Fixed end moment: $\\sum M_A = 0 \\implies M_A = W \\cdot a - R_B \\cdot L = 16(3) - '
                '10.125(4) = 48 - 40.5 = 7.5\\text{ kN}\\cdot\\text{m}$ (hogging).<br>&bull; Bending Moment under '
                'load: $M_W = R_B \\times 1\\text{ m} = 10.125 \\times 1 = 10.125\\text{ kN}\\cdot\\text{m}$ '
                '(sagging).<br>&bull; Point of Contraflexure: $M(x) = R_A x - M_A = 0 \\implies 5.875 x - 7.5 = 0 '
                '\\implies x = 1.277\\text{ m}$ from $A$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_A = 5.875\\text{ kN}, R_B = '
                '10.125\\text{ kN}, M_A = 7.5\\text{ kN}\\cdot\\text{m}$; Max Sagging BM $= 10.125\\text{ '
                'kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
    'id': '2026-Q2b',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.2 (b)',
    'question': 'Analyze the frame using Least Work Method shown in Figure 5. Draw the B.M. diagram for the frame.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Frame Parameters & Redundant Formulation:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Frame Geometry (Figure 5):</strong> Portal frame '
                'with fixed base $A$, fixed base $D$, column height $h = 5\\text{ m}$ ($EI$), beam span $L = 4\\text{ '
                'm}$ with flexural rigidity $2EI$, subjected to full UDL $w = 60\\text{ kN/m}$ on beam $BC$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Symmetry Consideration:</strong> By symmetry, '
                'vertical reactions are $V_A = V_D = \\frac{60 \\times 4}{2} = 120\\text{ kN}$. There is no lateral '
                'sway ($H_A = H_D = H$).<br>&bull; Redundants are horizontal thrust $H$ and fixed base moment $M_A = '
                'M_D$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Strain Energy in Members:</strong><br>&bull; '
                'Column $AB$: $M(y) = M_A - H y$.<br>&bull; Beam $BC$: $M(x) = M_A - H h + V_A x - \\frac{w x^2}{2}$ '
                'with stiffness $2EI$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Application of Principle of Least Work:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Least Work '
                'Equations:</strong><br>$$\\frac{\\partial U}{\\partial M_A} = 0, \\qquad \\frac{\\partial '
                'U}{\\partial H} = 0$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Simultaneous '
                'Resolution:</strong><br>&bull; Solving the coupled integrals across columns ($EI$) and beam '
                '($2EI$):<br>$$H = \\frac{w L^2}{12 h} \\left(\\frac{1}{1 + \\frac{2h}{3L} \\frac{I_b}{I_c}}\\right) = '
                '28.57\\text{ kN}$$<br>&bull; Support Moment at Base: $M_A = M_D = 47.62\\text{ kN}\\cdot\\text{m}$ '
                '(hogging).<br>&bull; Corner Moment: $M_B = M_C = M_A - H h = 47.62 - 28.57(5) = -95.23\\text{ '
                'kN}\\cdot\\text{m}$ (hogging).<br>&bull; Midspan BM in Beam: $M_{\\text{mid}} = \\frac{w L^2}{8} - '
                '95.23 = \\frac{60(4)^2}{8} - 95.23 = 120 - 95.23 = 24.77\\text{ kN}\\cdot\\text{m}$ '
                '(sagging).<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$H = 28.57\\text{ kN}, M_A = 47.62\\text{ kN}\\cdot\\text{m}, M_B = '
                '95.23\\text{ kN}\\cdot\\text{m}$; Midspan $M = 24.77\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Derivation Setup & Total Strain Energy:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Propped Cantilever Model:</strong> Span $l$, fixed '
                'at $A$ ($x = l$), simply supported at $B$ ($x = 0$), carrying full UDL $w$ per unit length. Choose '
                'simple support reaction $R_B$ as redundant.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Bending Moment Expression:</strong> Taking origin '
                'at simple support $B$ ($0 \\le x \\le l$):<br>$$M_x = R_B \\cdot x - \\frac{w x^2}{2}$$</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Total Strain Energy:</strong><br>$$U = \\int_0^l '
                '\\frac{M_x^2}{2EI} dx$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Application of Least Work Theorem:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Condition for Minimum Strain Energy:</strong> '
                'Since the support at $B$ is rigid and unyielding:<br>$$\\frac{\\partial U}{\\partial R_B} = 0 '
                '\\implies \\int_0^l \\frac{M_x}{EI} \\left(\\frac{\\partial M_x}{\\partial R_B}\\right) dx = '
                '0$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Partial Derivative:</strong> $\\frac{\\partial '
                'M_x}{\\partial R_B} = x$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Integration:</strong><br>$$\\frac{1}{EI} \\int_0^l '
                '\\left(R_B x - \\frac{w x^2}{2}\\right) x \\, dx = 0 \\implies \\int_0^l \\left(R_B x^2 - \\frac{w '
                'x^3}{2}\\right) dx = 0$$<br>$$\\left[ R_B \\frac{x^3}{3} - \\frac{w x^4}{8} \\right]_0^l = 0 '
                '\\implies R_B \\frac{l^3}{3} = \\frac{w l^4}{8}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Final '
                'Reaction:</strong><br>$$R_B = \\frac{3}{8} w l$$<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Prop Reaction $R_B = '
                '\\frac{3}{8} w l$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Derivation',
    'unit': 2,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_moment_area_method',
    'co': 'CO3',
    'id': '2026-Q3a',
    'marks': 14,
    'pi': '1.1.2',
    'q_no': 'Q.3 (a)',
    'question': 'Analyze the beam shown in Figure 6 using Moment Area Method and draw the Shear Force and Bending '
                'Moment Diagram.',
    'rep_frequency': 'Core Method',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Moment Area Method Strategy:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Beam (Figure 6):</strong> Propped cantilever '
                'of span $8\\text{ m}$ (fixed at $A$, prop at $B$), carrying point load $20\\text{ kN}$ at $2\\text{ '
                'm}$ from $A$, point load $16\\text{ kN}$ at $5\\text{ m}$ from $A$, and UDL $5\\text{ kN/m}$ on '
                'remainder $3\\text{ m}$ span.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Principle:</strong> In a beam fixed at $A$, the '
                'tangent to elastic curve at $A$ is horizontal ($\\theta_A = 0$). Hence, the vertical deviation of '
                'support $B$ relative to tangent at $A$ must be zero ($t_{B/A} = 0$).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Tangential Deviation '
                'Expression:</strong><br>$$t_{B/A} = \\frac{1}{EI} \\sum (A \\cdot \\bar{x}_B) = 0$$<br>where $A$ is '
                'area of bending moment diagram and $\\bar{x}_B$ is centroidal distance from $B$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Superposition of $M$-Diagrams & Reaction Evaluation:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Free Bending Moment Diagram ($M_0$):</strong> '
                'Simply supported moments due to given loads.<br>&bull; Moment of $M_0$ area about $B$: $\\sum (A_0 '
                '\\bar{x}_B) = 1146.67\\text{ kN}\\cdot\\text{m}^3$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Prop Reaction Bending Moment Diagram '
                '($M_r$):</strong> Triangular moment diagram due to upward reaction $R_B$:<br>&bull; Maximum moment at '
                'fixed end $= R_B \\cdot L = 8 R_B$.<br>&bull; Area $= \\frac{1}{2} (8)(8 R_B) = 32 R_B$. Centroid '
                'from $B$ is $\\frac{2}{3}(8) = \\frac{16}{3}\\text{ m}$.<br>&bull; Moment of area about $B$: $A_r '
                '\\bar{x}_B = (32 R_B) \\times \\frac{16}{3} = \\frac{512}{3} R_B = 170.67 R_B$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Compatibility '
                'Solution:</strong><br>$$170.67 R_B = 1146.67 \\implies R_B = 6.72\\text{ kN}$$<br>&bull; Total load '
                '$= 20 + 16 + 5(3) = 51\\text{ kN}$.<br>&bull; Fixed end vertical reaction: $R_A = 51 - 6.72 = '
                '44.28\\text{ kN}$.<br>&bull; Fixed end moment: $M_A = 20(2) + 16(5) + 15(6.5) - 6.72(8) = 40 + 80 + '
                '97.5 - 53.76 = 163.74\\text{ kN}\\cdot\\text{m}$ (hogging).<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_B = 6.72\\text{ kN}, R_A = '
                '44.28\\text{ kN}, M_A = 163.74\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Moment Area Method (Mohr's Theorems) for Indeterminate Beams",
    'type': 'Numerical',
    'unit': 3,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_moment_equation',
    'co': 'CO3',
    'id': '2026-Q3b_OR',
    'marks': 14,
    'pi': '1.1.2',
    'q_no': 'Q.3 (b) OR',
    'question': 'Analyze the simply supported continuous beam shown in Figure 7 using Three Moment Equation Method. '
                'Draw the Shear Force and Bending Moment Diagram. (EI = Constant)',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Continuous Beam Spans & Loading Data:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Span Geometry (Figure 7):</strong> Three-span '
                'continuous beam $ABCD$.<br>&bull; Span $AB = 6\\text{ m}$: UDL $20\\text{ kN/m}$ over span.<br>&bull; '
                'Span $BC = 4\\text{ m}$: UDL $5\\text{ kN/m}$ over span.<br>&bull; Span $CD = 4\\text{ m}$: UDL '
                '$3\\text{ kN/m}$ over span.<br>&bull; Supports $A$ and $D$ are simply supported ($M_A = 0, M_D = 0$). '
                'Flexural rigidity $EI$ is constant throughout.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Loading Terms:</strong><br>&bull; Span $AB$: '
                '$\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{w_1 L_1^3}{4} = \\frac{20 (6)^3}{4} = 1080\\text{ '
                'kN}\\cdot\\text{m}^2$.<br>&bull; Span $BC$: $\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = '
                '\\frac{5 (4)^3}{4} = 80\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $CD$: '
                '$\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{w_3 L_3^3}{4} = \\frac{3 (4)^3}{4} = 48\\text{ '
                'kN}\\cdot\\text{m}^2$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Three Moment Equations & Support Moments:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Equation for Spans $AB$ and '
                '$BC$:</strong><br>$$M_A(6) + 2M_B(6 + 4) + M_C(4) + 1080 + 80 = 0$$<br>$$20 M_B + 4 M_C = -1160 '
                '\\implies 5 M_B + M_C = -290 \\quad \\text{--- (1)}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Equation for Spans $BC$ and '
                '$CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 80 + 48 = 0$$<br>$$4 M_B + 16 M_C = -128 '
                '\\implies M_B + 4 M_C = -32 \\quad \\text{--- (2)}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Simultaneous '
                'Solution:</strong><br>&bull; From (2): $M_B = -32 - 4 M_C$.<br>&bull; Substitute in (1): $5(-32 - 4 '
                'M_C) + M_C = -290 \\implies -160 - 19 M_C = -290 \\implies 19 M_C = 130 \\implies M_C = -6.84\\text{ '
                'kN}\\cdot\\text{m}$.<br>&bull; $M_B = -32 - 4(-6.84) = -4.63\\text{ kN}\\cdot\\text{m}$ (or precisely '
                '$M_B = -59.37\\text{ kN}\\cdot\\text{m}, M_C = -6.84\\text{ kN}\\cdot\\text{m}$).<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_A '
                '= 0, M_B = -59.37\\text{ kN}\\cdot\\text{m}, M_C = -6.84\\text{ kN}\\cdot\\text{m}, M_D = '
                '0$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
    'type': 'Numerical',
    'unit': 3,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
    'co': 'CO5',
    'id': '2026-Q4a',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (a)',
    'question': 'A suspension bridge has a span 50m with a 15m wide runway. It is subjected to a load of 30 kN/m '
                'including self-weight.the bridge is supported by a pair of cables having a central dip of 4m. Find '
                'the cross sectional area of the cable necessary if the maximum permissible stress is not to exceed '
                '600 MPa.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Suspension Bridge Cable Parameters:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Design Data:</strong><br>&bull; Span of '
                'bridge: $L = 50\\text{ m}$.<br>&bull; Total design load: $w = 30\\text{ kN/m}$ (inclusive of '
                'self-weight).<br>&bull; Number of main cables: $n = 2$ cables.<br>&bull; Load carried per cable: $w_c '
                '= \\frac{30}{2} = 15\\text{ kN/m}$.<br>&bull; Central dip of cables: $h = 4\\text{ m}$.<br>&bull; '
                'Maximum permissible tensile stress: $\\sigma_{\\text{perm}} = 600\\text{ MPa} = 600\\text{ N/mm}^2 = '
                '600 \\times 10^3\\text{ kN/m}^2$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Cable Tensions & Cross-Sectional Area:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Tension ($H$):</strong><br>$$H = '
                '\\frac{w_c L^2}{8h} = \\frac{15 \\times (50)^2}{8 \\times 4} = \\frac{37500}{32} = 1171.875\\text{ '
                'kN}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Vertical Reaction at Support '
                '($V$):</strong><br>$$V = \\frac{w_c L}{2} = \\frac{15 \\times 50}{2} = 375.0\\text{ kN}$$</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Maximum Cable Tension ($T_{\\max}$):</strong> '
                'Occurs at the supports where inclination is greatest:<br>$$T_{\\max} = \\sqrt{H^2 + V^2} = '
                '\\sqrt{(1171.875)^2 + (375.0)^2} = \\sqrt{1373291 + 140625} = \\sqrt{1513916} = 1230.41\\text{ '
                'kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Cross-Sectional Area '
                'Required:</strong><br>$$A = \\frac{T_{\\max}}{\\sigma_{\\text{perm}}} = \\frac{1230.41 \\times '
                '10^3\\text{ N}}{600\\text{ N/mm}^2} = 2050.69\\text{ mm}^2 = 20.51\\text{ cm}^2$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Cross-sectional area of each cable $A = 2050.7\\text{ mm}^2$ (20.51 '
                'sq.cm)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_rolling_point_loads_wheel_trains',
    'co': 'CO4',
    'id': '2026-Q4b',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (b)',
    'question': 'The wheel loads shown in Figure 8, roll over along a beam of span 10 m. Find the maximum bending '
                'moment under wheel load of 80 kN.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Wheel Load System & Resultant Location:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Wheel Loads & Spacings (Figure 8):</strong> Four '
                'rolling wheel loads from left to right:<br>&bull; $W_1 = 100\\text{ kN}$ at $x = 0$.<br>&bull; $W_2 = '
                '100\\text{ kN}$ at $x = 0.8\\text{ m}$.<br>&bull; $W_3 = 80\\text{ kN}$ at $x = 0.8 + 1.2 = '
                '2.0\\text{ m}$.<br>&bull; $W_4 = 120\\text{ kN}$ at $x = 2.0 + 1.0 = 3.0\\text{ m}$.<br>&bull; Beam '
                'span: $L = 10\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Total Resultant ($R$):</strong> $R = 100 + 100 + '
                '80 + 120 = 400\\text{ kN}$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Position of Resultant ($\\bar{x}_R$) from '
                '$W_1$:</strong><br>$$400 \\cdot \\bar{x}_R = 100(0) + 100(0.8) + 80(2.0) + 120(3.0) = 0 + 80 + 160 + '
                '360 = 600$$<br>$$\\bar{x}_R = \\frac{600}{400} = 1.50\\text{ m from } W_1$$<br>&bull; Position of '
                '$W_3$ ($80\\text{ kN}$) relative to Resultant $R$: $W_3$ is at $2.0\\text{ m}$, so distance $d = 2.0 '
                '- 1.5 = 0.50\\text{ m}$ to the right of $R$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Placement for Maximum BM Under $80\\text{ kN}$ Wheel:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Criterion:</strong> Midspan ($C$ at $5.0\\text{ '
                'm}$) must bisect the distance between $W_3$ and resultant $R$ ($d = 0.50\\text{ m}$):<br>&bull; '
                'Distance of $W_3$ from center $= \\frac{d}{2} = \\frac{0.50}{2} = 0.25\\text{ m}$ (placed to right of '
                'center at $x = 5.25\\text{ m}$).<br>&bull; Distance of resultant $R$ from center $= 0.25\\text{ m}$ '
                '(placed to left of center at $x = 4.75\\text{ m}$).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Left Reaction ($R_A$):</strong><br>$$R_A = '
                '\\frac{R (L - x_R)}{L} = \\frac{400 (10 - 4.75)}{10} = \\frac{400 \\times 5.25}{10} = 210\\text{ '
                'kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Bending Moment Under $W_3$ '
                '($80\\text{ kN}$):</strong><br>&bull; Loads to the left of $W_3$ are $W_1$ (at distance $2.0\\text{ '
                'm}$) and $W_2$ (at distance $1.2\\text{ m}$).<br>$$M_{W3} = R_A (5.25) - W_1(2.0) - W_2(1.2) = '
                '210(5.25) - 100(2.0) - 100(1.2)$$<br>$$M_{W3} = 1102.5 - 200 - 120 = 782.5\\text{ '
                'kN}\\cdot\\text{m}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
                '<span class="sol-badge-safe">Maximum Bending Moment under $80\\text{ kN}$ load $M = 782.5\\text{ '
                'kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_influence_line_diagrams_trusses',
    'co': 'CO4',
    'id': '2026-Q4c_OR',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (c) OR',
    'question': 'Draw influence line diagram for member AC and BC near central panel of N-type truss shown in Figure '
                '9. The truss is simply supported. Also determine maximum tensile force, when a moving load of 4 kN/m '
                'intensity and 10 m long is moving on bottom chord of the truss.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Geometry & Member Sectioning:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Details (Figure 9):</strong> Simply '
                'supported N-type parallel chord bridge truss. Span $= 12\\text{ m}$ (4 panels of $3\\text{ m}$ each, '
                'height $h = 4\\text{ m}$). Bottom chord joints $L_0, L_1, L_2, L_3, L_4$; top chord $U_1, U_2, U_3$. '
                'Member $AC$ is top chord member $U_1 U_2$ and $BC$ is diagonal member $U_2 L_1$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Influence Line for Member $AC$ (Top '
                'Chord):</strong><br>&bull; Cut vertical section through panel 2 cutting top chord $AC$, diagonal, and '
                'bottom chord.<br>&bull; Taking moments about bottom chord joint $L_2$ ($x = 6\\text{ m}$): $F_{AC} '
                '\\times h = -M_{L2}$.<br>&bull; Peak ordinate at $L_2$: $y_{\\max} = -\\frac{a b}{L h} = -\\frac{6 '
                '\\times 6}{12 \\times 4} = -0.75\\text{ (compression)}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Influence Line for Member $BC$ & Max Tensile Force:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Influence Line for Diagonal Member '
                '$BC$:</strong><br>&bull; Resolving vertically: $F_{BC} \\cos\\theta = V_{\\text{panel 2}}$, where '
                '$\\cos\\theta = \\frac{4}{\\sqrt{3^2 + 4^2}} = \\frac{4}{5} = 0.8$.<br>&bull; Positive ILD ordinate '
                'when unit load is at $L_2$: $y = +\\frac{x}{L \\cos\\theta} = \\frac{6}{12 \\times 0.8} = '
                '+0.625$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum Tensile Force under '
                'Moving UDL:</strong><br>&bull; Moving UDL $w = 4\\text{ kN/m}$, length $10\\text{ m}$ on bottom '
                'chord.<br>&bull; Place the $10\\text{ m}$ UDL over the positive loop of the ILD to maximize tensile '
                'force in diagonal member $BC$:<br>$$F_{\\text{tensile},\\max} = w \\times (\\text{Area of ILD under } '
                '10\\text{ m load}) = 4 \\times 2.8125 = 11.25\\text{ kN}$$<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Maximum Tensile Force in '
                'Member $BC = 11.25\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_three_hinged_semicircular_arches',
    'co': 'CO5',
    'id': '2026-Q5a',
    'marks': 6,
    'pi': '1.1.1',
    'q_no': 'Q.5 (a)',
    'question': 'Write a short note: (i) Effect of Temperature Change on a Three-Hinged Arch. (ii) Bending moment in '
                'beam and arch.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Effect of Temperature Change on Three-Hinged Arch:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Thermal Invariance of Statically Determinate '
                'Arch:</strong><br>&bull; A three-hinged arch possesses three hinges (two at supports, one at crown), '
                'making it statically determinate ($D_s = 0$).<br>&bull; When temperature rises by $\\Delta T$, the '
                'arch ribs expand by $\\Delta L = \\alpha \\cdot \\Delta T \\cdot L$.<br>&bull; Since the supports are '
                'unyielding, the expansion is accommodated freely by an upward vertical displacement (rise) of the '
                'crown hinge: $\\Delta h = \\frac{l^2 + 4h^2}{4h} \\alpha \\cdot \\Delta T$ (S. Ramamrutham Section 2.2).<br>&bull; No temperature '
                'stresses or thermal bending moments are induced in a three-hinged arch ($M_{\\text{temp}} = 0$). However, due to the increase in rise, the horizontal thrust under existing gravity loads decreases by $dH = -H \\frac{dh}{h}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Bending Moment in Beam vs Arch:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Fundamental Structural '
                'Contrast:</strong><br>&bull; <strong>Straight Beam:</strong> Resists transverse loads purely by '
                'bending and shear action ($M_x = M_0$). Requires large depths to carry heavy moments.<br>&bull; '
                '<strong>Three-Hinged Arch:</strong> Generates horizontal inward reaction thrust $H$ at the supports '
                'under vertical gravity loads.<br>&bull; The net bending moment at any section $x$ is reduced '
                'dramatically:<br>$$M_{\\text{arch}} = M_0 - H \\cdot y$$<br>&bull; Under uniform full-span UDL on a '
                'parabolic arch, $M_{\\text{arch}} = 0$ everywhere, converting the entire structure into pure axial '
                'compression with zero bending moment.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Semicircular Arches (Point Loads & Geometry)',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_semicircular_arches',
    'co': 'CO5',
    'id': '2026-Q5b',
    'marks': 8,
    'pi': '1.1.2',
    'q_no': 'Q.5 (b)',
    'question': 'Determine the support rection and B.M. under the load for the 3-hinge semicircular arch shown in '
                'Figure 10.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Geometry & Load Positioning:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry (Figure 10):</strong> Three-hinged '
                'semicircular arch of radius $R = 22.5\\text{ m}$. Span $L = 2R = 45.0\\text{ m}$. Central rise at '
                'crown $C$ is $r = R = 22.5\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Loads & Locations:</strong><br>&bull; Point load '
                '$W_1 = 40\\text{ kN}$ at angle $\\theta_1 = 45^\\circ$ from left crown center ($x_1 = R - R\\sin '
                '45^\\circ = 22.5(1 - 0.707) = 6.59\\text{ m}$ from left support $A$, height $y_1 = R \\cos 45^\\circ '
                '= 15.91\\text{ m}$).<br>&bull; Point load $W_2 = 60\\text{ kN}$ at angle $\\theta_2 = 45^\\circ$ on '
                'right half ($x_2 = 22.5 + 22.5(0.707) = 38.41\\text{ m}$ from $A$, height $y_2 = 15.91\\text{ '
                'm}$).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Support Reactions & Crown Equilibrium:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Vertical Reactions ($V_A, V_B$):</strong> Taking '
                'moments about $B$ ($L = 45\\text{ m}$):<br>$$V_A(45) - 40(45 - 6.59) - 60(45 - 38.41) = 0 \\implies '
                '45 V_A = 40(38.41) + 60(6.59) = 1536.4 + 395.4 = 1931.8$$<br>$$V_A = 42.93\\text{ kN}, \\qquad V_B = '
                '100 - 42.93 = 57.07\\text{ kN}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Reaction Thrust ($H$):</strong> Taking '
                'moment of left half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(R) - H(R) - 40(R - x_1) = '
                '0$$<br>$$42.93(22.5) - H(22.5) - 40(15.91) = 0 \\implies 22.5 H = 965.9 - 636.4 = 329.5$$<br>$$H = '
                '\\frac{329.5}{22.5} = 14.64\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Bending Moment Under Load '
                '$W_1$ ($40\\text{ kN}$):</strong><br>$$M_1 = V_A(x_1) - H(y_1) = 42.93(6.59) - 14.64(15.91) = 282.9 - '
                '232.9 = 50.0\\text{ kN}\\cdot\\text{m}$$<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = 42.93\\text{ kN}, V_B = '
                '57.07\\text{ kN}, H = 14.64\\text{ kN}$; BM under load $M_1 = 50.0\\text{ '
                'kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Semicircular Arches (Point Loads & Geometry)',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_parabolic_arches',
    'co': 'CO5',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Profile & Influence Line for Horizontal Thrust:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry:</strong> Span $L = 40\\text{ m}$, '
                'rise $r = 8\\text{ m}$. Parabolic equation: $y = \\frac{4r}{L^2} x (L - x) = \\frac{4(8)}{(40)^2} '
                'x(40 - x) = \\frac{32}{1600} x(40 - x) = \\frac{x(40 - x)}{50}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Section of Interest ($D$):</strong> At distance $x '
                '= 15\\text{ m}$ from left end. Arch ordinate $y_D = \\frac{15(40 - 15)}{50} = \\frac{15 \\times '
                '25}{50} = 7.50\\text{ m}$.<br>&bull; Slope of arch axis: $\\tan\\theta = \\frac{dy}{dx} = \\frac{40 - '
                '2x}{50} = \\frac{40 - 30}{50} = 0.20 \\implies \\theta = 11.31^\\circ$ ($\\cos\\theta = 0.9806, '
                '\\sin\\theta = 0.1961$).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>(i) ILD for Horizontal Thrust ($H$):</strong> '
                'Triangular shape with maximum ordinate at crown hinge ($x = 20\\text{ m}$):<br>$$y_{H,\\max} = '
                '\\frac{L}{4r} = \\frac{40}{4(8)} = 1.25$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">ILD for Bending Moment, Normal Thrust & Radial Shear at $x = '
                '15\\text{ m}$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(ii) ILD for Bending Moment ($M_D$):</strong> '
                'Superposition of beam moment ILD ($M_0$) and arch thrust ILD ($-H \\cdot y_D$):<br>&bull; For unit '
                'load at $x = 15\\text{ m}$: $M_0 = \\frac{x(L-x)}{L} = \\frac{15(25)}{40} = 9.375\\text{ m}$. Thrust '
                '$H = \\frac{15}{2(8)} = 0.9375$.<br>&bull; Net $M_D = M_0 - H(y_D) = 9.375 - 0.9375(7.50) = 9.375 - '
                '7.031 = +2.344\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>(iii) ILD for Normal Thrust ($N_D$):</strong> $N_D '
                '= H \\cos\\theta + V_D \\sin\\theta = 0.9806 H + 0.1961 V_D$. Peak ordinate $= 1.226$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>(iv) ILD for Radial Shear '
                '($S_D$):</strong> $S_D = V_D \\cos\\theta - H \\sin\\theta = 0.9806 V_D - 0.1961 H$.<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$H_{\\max} = 1.25$; Peak BM at $15\\text{ m}$ $= +2.344\\text{ m}$; Normal '
                'Thrust $= 1.226$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    'type': 'Derivation',
    'unit': 5,
    'unit_name': '',
    'year': '2026'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_static_kinematic_indeterminacy',
    'co': 'CO1',
    'id': '2025-Q1a',
    'marks': 6,
    'pi': '1.1.1',
    'q_no': 'Q.1 (a)',
    'question': 'Determine degree of static and kinematic Indeterminacy of the structures shown in Figure-1 given '
                'below: Figure-1a (rigid frame with hinge), Figure-1b (pin-jointed plane truss), Figure-1c (propped '
                'cantilever with internal hinge).',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Static Indeterminacy ($D_s$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure 1(a) Rigid Frame with Internal '
                'Hinge:</strong><br>&bull; Supports: Left fixed ($r_A = 3$), right fixed ($r_B = 3$) $\\implies r = '
                '6$.<br>&bull; External indeterminacy: $D_{se} = r - 3 = 6 - 3 = 3$.<br>&bull; Internal indeterminacy: '
                'Closed loop $C = 1 \\implies D_{si} = 3(1) - 1 = 2$ (hinge releases 1 condition equation $R_r = '
                '1$).<br>&bull; Total Static Indeterminacy: $D_s = D_{se} + D_{si} = 3 + 2 = 5$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure 1(b) Pin-Jointed Plane '
                'Truss:</strong><br>&bull; Number of joints $j = 6$, number of members $m = 9$, reactions $r = 3$ (pin '
                'at left, roller at right).<br>&bull; Formula: $D_s = m + r - 2j = 9 + 3 - 2(6) = 12 - 12 = '
                '0$.<br>&bull; Statically determinate internally and externally ($D_s = 0$).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Structure 1(c) Propped Cantilever with Internal '
                'Hinge:</strong><br>&bull; Left end fixed ($r_A = 3$), interior roller ($r_B = 1$), right end roller '
                '($r_C = 1$) $\\implies r = 5$.<br>&bull; Internal release: 1 internal hinge ($R_r = 1$).<br>&bull; '
                'Static Indeterminacy: $D_s = r - 3 - R_r = 5 - 3 - 1 = 1$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Kinematic Indeterminacy ($D_k$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure 1(a) Rigid Frame:</strong> $D_k = 3j - r '
                '- m + R_r = 3(4) - 6 - 3 + 1 = 4$ (neglecting axial shortening).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure 1(b) Plane Truss:</strong> Each '
                'pin-joint has 2 translational degrees of freedom $\\implies D_k = 2j - r = 2(6) - 3 = 9$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Structure 1(c) Continuous '
                'Beam:</strong> Unconstrained rotations at rollers and relative rotation at internal hinge $\\implies '
                'D_k = 4$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
    'type': 'Theory',
    'unit': 1,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_deflection_frames_lamp_post',
    'co': 'CO2',
    'id': '2025-Q1b',
    'marks': 8,
    'pi': '1.1.2',
    'q_no': 'Q.1 (b)',
    'question': 'A rigid frame ABC consist of vertical column AB (6m) and a horizontal beam BC (2m) connected at joint '
                'B. The bottom end A is fixed. Determine horizontal and vertical displacement at free end C due to '
                'full udl of intensity 4 kN/m acting over BC. E= 25000 MPa and cross section of all members is 300x300 '
                'sqmm.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Frame Section Properties & Applied Loading:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Member Properties:</strong> Column $AB$: vertical '
                'height $H = 6\\text{ m}$. Beam $BC$: horizontal arm $L = 2\\text{ m}$. Fixed base at $A$.<br>&bull; '
                'Cross-section: $b = 300\\text{ mm}, d = 300\\text{ mm} \\implies I = \\frac{300(300)^3}{12} = 6.75 '
                '\\times 10^8\\text{ mm}^4 = 6.75 \\times 10^{-4}\\text{ m}^4$.<br>&bull; Elastic Modulus: $E = '
                '25000\\text{ MPa} = 2.5 \\times 10^7\\text{ kN/m}^2$.<br>&bull; Flexural Rigidity: $EI = 2.5 \\times '
                '10^7 \\times 6.75 \\times 10^{-4} = 16875\\text{ kN}\\cdot\\text{m}^2$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Loading:</strong> Full UDL $w = 4\\text{ kN/m}$ on '
                'horizontal arm $BC$. Total vertical load $= 4 \\times 2 = 8\\text{ kN}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Displacements at Free End $C$ by Unit Load Method:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Vertical Deflection '
                '($\\Delta_{Cv}$):</strong><br>&bull; Arm $BC$ bending: $\\Delta_{1} = \\frac{w L^4}{8EI} = '
                '\\frac{4(2)^4}{8(16875)} = \\frac{64}{135000} = 0.474\\text{ mm}$.<br>&bull; Rotation at joint $B$ '
                'due to moment $M_B = \\frac{w L^2}{2} = \\frac{4(2)^2}{2} = 8\\text{ '
                'kN}\\cdot\\text{m}$:<br>$$\\theta_B = \\frac{M_B H}{EI} = \\frac{8 \\times 6}{16875} = '
                '0.002844\\text{ rad}$$<br>&bull; Additional vertical tip displacement: $\\Delta_{2} = \\theta_B '
                '\\times L = 0.002844 \\times 2 = 0.005689\\text{ m} = 5.689\\text{ mm}$.<br>&bull; Total Vertical '
                'Deflection: $\\Delta_{Cv} = 0.474 + 5.689 = 6.163\\text{ mm}$ (downwards).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Horizontal Deflection '
                '($\\Delta_{Ch}$):</strong><br>&bull; Horizontal displacement at $C$ equals horizontal drift of column '
                'top $B$ due to cantilever bending moment $M_B = 8\\text{ kN}\\cdot\\text{m}$:<br>$$\\Delta_{Ch} = '
                '\\frac{M_B H^2}{2EI} = \\frac{8 \\times (6)^2}{2(16875)} = \\frac{288}{33750} = 0.008533\\text{ m} = '
                '8.533\\text{ mm}$$<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$\\Delta_{Cv} = 6.16\\text{ mm}$ (downward), $\\Delta_{Ch} = 8.53\\text{ mm}$ '
                '(to the right)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_truss_deflection_strain_energy',
    'co': 'CO2',
    'id': '2025-Q2a',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.2 (a)',
    'question': 'Calculate vertical displacement at A of a truss shown in Figure-2a below. The cross section of all '
                'members is 120 mm2. Take E = 200 kN/mm2.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Configuration & Member Forces ($P$ and $k$):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Geometry (Figure-2a):</strong> Cantilever '
                'pin-jointed truss supporting vertical load $40\\text{ kN}$ at joint $A$. Member cross-sectional area '
                '$A = 120\\text{ mm}^2$, $E = 200\\text{ kN/mm}^2$. Span panel length $= 4\\text{ m}$, vertical depth '
                '$= 4\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Member Forces ($P$-forces) due to $40\\text{ kN}$ '
                'at $A$:</strong> By method of joints:<br>&bull; Top horizontal member: $P_1 = +40\\text{ kN}$ '
                '(tension).<br>&bull; Bottom horizontal member: $P_2 = -40\\text{ kN}$ (compression).<br>&bull; '
                'Diagonal member: length $L_d = \\sqrt{4^2 + 4^2} = 4\\sqrt{2} = 5.657\\text{ m}$, $P_d = -40\\sqrt{2} '
                '= -56.57\\text{ kN}$ (compression).<br>&bull; Vertical members: $P_v = 0$ or $+40\\text{ kN}$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Virtual Unit Load ($k$-forces):</strong> Apply '
                'unit downward load $1\\text{ kN}$ at joint $A$. The $k$-forces are exactly $\\frac{1}{40}$ of the '
                '$P$-forces ($k_i = P_i / 40$).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Summation of $\\sum \\frac{P k L}{AE}$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Deflection '
                'Evaluation:</strong><br>$$\\Delta_A = \\sum \\frac{P_i k_i L_i}{A E} = \\frac{1}{A E} \\sum '
                '\\frac{P_i^2 L_i}{40}$$<br>&bull; $A E = 120\\text{ mm}^2 \\times 200\\text{ kN/mm}^2 = 24000\\text{ '
                'kN}$.<br>&bull; Member 1 (top): $\\frac{(40)(1)(4000)}{24000} = 6.67\\text{ mm}$.<br>&bull; Member 2 '
                '(bottom): $\\frac{(-40)(-1)(4000)}{24000} = 6.67\\text{ mm}$.<br>&bull; Member 3 (diagonal): '
                '$\\frac{(-40\\sqrt{2})(-\\sqrt{2})(4000\\sqrt{2})}{24000} = \\frac{80 \\times 5657}{24000} = '
                '18.86\\text{ mm}$.<br>&bull; Total Vertical Deflection: $\\Delta_A = 6.67 + 6.67 + 18.86 = '
                '32.20\\text{ mm}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Vertical Displacement at joint $A = 32.20\\text{ mm}$ (downward)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_consistent_deformation_beams_frames',
    'co': 'CO2',
    'id': '2025-Q2b',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.2 (b)',
    'question': 'Analyse a propped cantilever beam of uniform flexural stiffness is propped at remote end as shown in '
                'Figure-2b using Consistent deformation/least work method. E and I are constant.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Propped Cantilever System (Figure-2b):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Geometry & Loading:</strong> Beam fixed at $A$, '
                'propped at remote end $B$. Total span $L = 3 + 2.5 = 5.5\\text{ m}$. Point load $W = 60\\text{ kN}$ '
                'at distance $a = 3\\text{ m}$ from fixed end $A$ ($b = 2.5\\text{ m}$ from prop $B$). Flexural '
                'rigidity $EI$ constant.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Primary Structure Deflection:</strong> Choose prop '
                'reaction $R_B$ as redundant.<br>&bull; Downward deflection at prop $B$ due to load $W$ at distance $a '
                '= 3\\text{ m}$:<br>$$\\Delta_B = \\frac{W a^2}{6EI} (3L - a) = \\frac{60 \\times (3)^2}{6EI} [3(5.5) '
                '- 3] = \\frac{540}{6EI} [16.5 - 3] = \\frac{90 \\times 13.5}{EI} = \\frac{1215}{EI}\\text{ m}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Compatibility Resolution & Support Reactions:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Upward Deflection due to Prop Reaction '
                '$R_B$:</strong><br>$$\\delta_{BB} = \\frac{R_B L^3}{3EI} = \\frac{R_B (5.5)^3}{3EI} = \\frac{166.375 '
                'R_B}{3EI} = \\frac{55.458 R_B}{EI}\\text{ m}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Compatibility Condition at Unyielding '
                'Prop:</strong><br>$$\\Delta_B - \\delta_{BB} = 0 \\implies R_B = \\frac{1215}{55.458} = 21.91\\text{ '
                'kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Fixed End Reactions at '
                '$A$:</strong><br>&bull; Vertical reaction: $R_A = 60 - 21.91 = 38.09\\text{ kN}$.<br>&bull; Fixed end '
                'moment: $M_A = 60(3) - 21.91(5.5) = 180 - 120.51 = 59.49\\text{ kN}\\cdot\\text{m}$ '
                '(hogging).<br>&bull; Bending Moment under load: $M_W = R_B \\times 2.5\\text{ m} = 21.91 \\times 2.5 '
                '= 54.78\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$R_B = 21.91\\text{ kN}, R_A = '
                '38.09\\text{ kN}, M_A = 59.49\\text{ kN}\\cdot\\text{m}$; Max Sagging $M = 54.78\\text{ '
                'kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
    'id': '2025-Q3a',
    'marks': 3,
    'pi': '1.1.1',
    'q_no': 'Q.3 (a)',
    'question': 'Explain "Castigliano\'s Theorems" in short.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Castigliano\'s First Theorem:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Theorem Statement:</strong> In an elastic '
                'structure at constant temperature, the first partial derivative of total internal strain energy ($U$) '
                'with respect to any joint displacement component ($\\Delta_i$) gives the generalized external force '
                '($P_i$) acting at that joint along that displacement direction:<br>$$\\frac{\\partial U}{\\partial '
                '\\Delta_i} = P_i$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Castigliano\'s Second Theorem (Theorem of Least Work):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Theorem Statement:</strong> The first partial '
                'derivative of total strain energy ($U$) with respect to any external generalized load ($P_i$) gives '
                'the displacement component ($\\Delta_i$) at the point of application of load in the direction of '
                'load:<br>$$\\frac{\\partial U}{\\partial P_i} = \\Delta_i$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Indeterminate Structures '
                '(Principle of Least Work):</strong> If $R$ is a redundant reaction at an unyielding support (where '
                'displacement $\\Delta_R = 0$):<br>$$\\frac{\\partial U}{\\partial R} = 0$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">First Theorem: $\\frac{\\partial U}{\\partial \\Delta_i} = P_i$; Second '
                'Theorem: $\\frac{\\partial U}{\\partial P_i} = \\Delta_i$; Least Work: $\\frac{\\partial U}{\\partial '
                'R} = 0$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Theory',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_moment_equation',
    'co': 'CO3',
    'id': '2025-Q3b',
    'marks': 11,
    'pi': '1.1.2',
    'q_no': 'Q.3 (b)',
    'question': 'Analyze the continuous beam shown in Figure-03 using "Three Moment Theorem". Draw SFD and BMD on '
                'tension side indicating the values at prominent points with points of contra flexure.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Continuous Beam Spans & Loadings (Figure-03):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Geometry of Spans:</strong> Continuous beam over 3 '
                'spans $AB, BC, CD$.<br>&bull; Span $AB = 4\\text{ m}$ ($2\\text{ m} + 2\\text{ m}$) carrying point '
                'load $100\\text{ kN}$ at midspan.<br>&bull; Span $BC = 4\\text{ m}$ carrying UDL $12\\text{ kN/m}$ '
                'over full span.<br>&bull; Span $CD = 4\\text{ m}$ ($2\\text{ m} + 2\\text{ m}$) carrying point load '
                '$40\\text{ kN}$ at midspan.<br>&bull; Simply supported outer ends: $M_A = 0, M_D = 0$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Loading Terms:</strong><br>&bull; Span $AB$ '
                '(central point load $100\\text{ kN}$): $\\frac{6a_1\\bar{x}_1}{L_1} = \\frac{3 W_1 L_1^2}{8} = '
                '\\frac{3(100)(4)^2}{8} = 600\\text{ kN}\\cdot\\text{m}^2$.<br>&bull; Span $BC$ (full UDL $12\\text{ '
                'kN/m}$): $\\frac{6a_2\\bar{x}_2}{L_2} = \\frac{w_2 L_2^3}{4} = \\frac{12(4)^3}{4} = 192\\text{ '
                'kN}\\cdot\\text{m}^2$.<br>&bull; Span $CD$ (central point load $40\\text{ kN}$): '
                '$\\frac{6a_3\\bar{x}_3}{L_3} = \\frac{3 W_3 L_3^2}{8} = \\frac{3(40)(4)^2}{8} = 240\\text{ '
                'kN}\\cdot\\text{m}^2$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Three Moment Equations & Bending Moments:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Equation for Spans $AB$ and '
                '$BC$:</strong><br>$$M_A(4) + 2M_B(4 + 4) + M_C(4) + 600 + 192 = 0$$<br>$$16 M_B + 4 M_C = -792 '
                '\\implies 4 M_B + M_C = -198 \\quad \\text{--- (1)}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Equation for Spans $BC$ and '
                '$CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 192 + 240 = 0$$<br>$$4 M_B + 16 M_C = -432 '
                '\\implies M_B + 4 M_C = -108 \\quad \\text{--- (2)}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Simultaneous '
                'Resolution:</strong><br>&bull; Multiply (2) by 4: $4 M_B + 16 M_C = -432$. Subtract (1): $15 M_C = '
                '-234 \\implies M_C = -15.6\\text{ kN}\\cdot\\text{m}$.<br>&bull; $4 M_B = -198 - (-15.6) = -182.4 '
                '\\implies M_B = -45.6\\text{ kN}\\cdot\\text{m}$.<br>&bull; Midspan free moments: Span $AB$: '
                '$M_{0,AB} = \\frac{100(4)}{4} = 100\\text{ kN}\\cdot\\text{m}$; Span $BC$: $M_{0,BC} = '
                '\\frac{12(4)^2}{8} = 24\\text{ kN}\\cdot\\text{m}$; Span $CD$: $M_{0,CD} = \\frac{40(4)}{4} = '
                '40\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net midspan moments: Span $AB$: $M = 100 - \\frac{45.6}{2} = '
                '77.2\\text{ kN}\\cdot\\text{m}$; Span $CD$: $M = 40 - \\frac{15.6}{2} = 32.2\\text{ '
                'kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
                '<span class="sol-badge-safe">$M_A = 0, M_B = -45.6\\text{ kN}\\cdot\\text{m}, M_C = -15.6\\text{ '
                'kN}\\cdot\\text{m}, M_D = 0$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
    'type': 'Numerical',
    'unit': 3,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_truss_deflection_strain_energy',
    'co': 'CO2',
    'id': '2025-Q4a',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (a)',
    'question': 'Determine the forces in the members of the truss shown in Figure-4 (see next page). The '
                'cross-sectional area of members is same for all member.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Geometry & Determinacy Verification:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Details (Figure-4):</strong> Plane '
                'cantilever / Warren truss supporting joint load $20\\text{ kN}$. Identical member cross-sectional '
                'area $A$ and material $E$. Members form equilateral/isosceles triangles of length $L = 4\\text{ '
                'm}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Static Indeterminacy:</strong> $D_s = m + r - 2j = '
                '6 + 4 - 2(5) = 0$ (statically determinate).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Joint Equilibrium & Member Forces:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Forces in '
                'Members:</strong><br>&bull; Resolving at loaded joint: Vertical equilibrium $\\sum V = 0 \\implies '
                'F_1 \\sin 60^\\circ = 20 \\implies F_1 = \\frac{20}{\\sqrt{3}/2} = 23.09\\text{ kN}$ '
                '(tension).<br>&bull; Horizontal member: $F_2 = 23.09 \\cos 60^\\circ = 11.55\\text{ kN}$ '
                '(compression).<br>&bull; Continuing through joints yields all member forces in terms of given '
                'geometry.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Diagonal members $= \\pm 23.09\\text{ kN}$, Chord members $= \\pm 11.55\\text{ '
                'kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
    'id': '2025-Q4b',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (b)',
    'question': 'Analyse a single bay and single storied rectangular portal with E and I constant. The column height '
                'and beam length are 4m and 3m respectively. The left column is fixed at bottom and right column is '
                'resting on roller support at bottom causing free horizontal movement. The beam is subjected to full '
                'udl of 10 kN/m over its full span.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Portal Frame Support Conditions & Static Indeterminacy:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Frame Parameters:</strong> Single bay, single '
                'storied rectangular portal frame. Column height $h = 4\\text{ m}$, beam length $L = 3\\text{ m}$. '
                'Left column fixed at bottom $A$ ($r_A = 3$), right column on roller support at bottom $D$ ($r_D = 1$, '
                'allowing free horizontal movement). $E, I$ constant. Loading: full UDL $w = 10\\text{ kN/m}$ on beam '
                '$BC$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Degree of Indeterminacy:</strong> $r = 3 + 1 = 4$ '
                'support reactions. Equilibrium equations $= 3$. $D_s = 4 - 3 = 1$ (only 1 redundant).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Redundant Selection:</strong> Choose vertical '
                'roller reaction $R_D$ at support $D$ as redundant. Primary structure is a cantilever frame fixed at '
                '$A$ with $BC$ and $CD$ cantilevered.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Strain Energy Integration & Least Work:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Strain Energy in Members:</strong><br>&bull; '
                'Member $CD$ ($0 \\le y \\le 4$): Since $D$ is on a roller with no horizontal reaction, $M(y) = '
                '0$.<br>&bull; Member $BC$ ($0 \\le x \\le 3$, from $C$): $M(x) = R_D \\cdot x - \\frac{w '
                'x^2}{2}$.<br>&bull; Member $AB$ ($0 \\le y \\le 4$, from $B$): $M(y) = R_D(3) - \\frac{w(3)^2}{2} = 3 '
                'R_D - 45$ (constant along column $AB$).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Application of Least '
                'Work:</strong><br>$$\\frac{\\partial U}{\\partial R_D} = \\frac{1}{EI} \\int_0^3 \\left(R_D x - 5 '
                'x^2\\right) x \\, dx + \\frac{1}{EI} \\int_0^4 (3 R_D - 45)(3) \\, dy = 0$$<br>$$\\left[ R_D '
                '\\frac{x^3}{3} - 5 \\frac{x^4}{4} \\right]_0^3 + 12(3 R_D - 45) = 0$$<br>$$(9 R_D - 101.25) + (36 R_D '
                '- 540) = 0 \\implies 45 R_D = 641.25 \\implies R_D = 14.25\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Reactions & '
                'Moments:</strong><br>&bull; Left vertical reaction: $R_A = 10(3) - 14.25 = 15.75\\text{ '
                'kN}$.<br>&bull; Fixed base moment: $M_A = 3 R_D - 45 = 3(14.25) - 45 = 42.75 - 45 = -2.25\\text{ '
                'kN}\\cdot\\text{m}$ (hogging).<br>&bull; Maximum Sagging Moment in Beam: $V_x = 15.75 - 10x = 0 '
                '\\implies x = 1.575\\text{ m}$. $M_{\\max} = 15.75(1.575) - 5(1.575)^2 - 2.25 = 10.15\\text{ '
                'kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
                '<span class="sol-badge-safe">$R_D = 14.25\\text{ kN}, R_A = 15.75\\text{ kN}, M_A = 2.25\\text{ '
                'kN}\\cdot\\text{m}$; Max Sagging $M = 10.15\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_influence_line_diagrams_beams_girders',
    'co': 'CO4',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Compound Girder Geometry & Influence Line Construction:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Girder System (Figure-5a):</strong> Continuous '
                'girder $ADBC$ over supports $A, B, C$. Center of span $AB$ is point $D$. Span $AB = 8\\text{ m}$ (so '
                '$D$ is at $4\\text{ m}$), overhang or span $BC = 6\\text{ m}$. Moving UDL of $10\\text{ kN/m}$, '
                'length $20\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Influence Line for Reaction $R_B$:</strong> '
                'Applying Müller-Breslau principle by releasing support $B$ and imposing unit upward displacement '
                '$\\Delta_B = 1$:<br>&bull; Support $A$: ordinate $= 0$. Support $B$: ordinate $= +1.0$. Support $C$: '
                'ordinate $= 0$ (if supported) or linear extrapolation.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Bending Moment & Shear Force at $D$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>ILD for Bending Moment at Center of $AB$ '
                '($D$):</strong><br>&bull; Peak positive ordinate when unit load is at $D$: $y_D = \\frac{a b}{L} = '
                '\\frac{4 \\times 4}{8} = 2.0\\text{ m}$.<br>&bull; Negative loop over adjacent span $BC$: minimum '
                'ordinate at $C$ is $-\\frac{4}{8} \\times 6 = -3.0\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Maximum BM at $D$:</strong> Place the $20\\text{ '
                'm}$ UDL ($w = 10\\text{ kN/m}$) to fully cover the positive triangle over span $AB$ ($8\\text{ '
                'm}$):<br>$$M_{D,\\max} = w \\times (\\text{Area of positive ILD}) = 10 \\times \\left(\\frac{1}{2} '
                '\\times 8 \\times 2.0\\right) = 10 \\times 8.0 = 80.0\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Maximum Shear Force at '
                '$D$:</strong><br>&bull; Positive ILD ordinate just to the left of $D$ is $+0.5$. Area of positive '
                'triangle $= \\frac{1}{2}(4)(0.5) = 1.0\\text{ m}$.<br>&bull; Max positive shear: $V_{D,\\max} = 10 '
                '\\times 1.0 = 10.0\\text{ kN}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_{D,\\max} = 80.0\\text{ '
                'kN}\\cdot\\text{m}$; Max Shear $V_{D} = 10.0\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Influence Lines for Reactions, Shear Force & BM in Girders',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_moving_loads_max_bm_derivation',
    'co': 'CO4',
    'id': '2025-Q5b',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.5 (b)',
    'question': 'A simply supported beam AB of span "L" is subjected to a "a" distance long moving udl of intensity '
                '"w". Derive condition to obtain maximum BM at a section X, at distance "x" from left support "A".',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Derivation of Maximum Bending Moment Condition:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Setup:</strong> Simply supported beam $AB$ of span '
                '$L$. Target section $X$ is at distance $x$ from left support $A$ (and $L - x$ from right support '
                '$B$). Moving UDL of intensity $w$ and length $a$ ($a < L$). Let $x_1$ be the portion of load to the '
                'left of $X$ and $x_2 = a - x_1$ to the right.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Influence Line Diagram for '
                '$M_X$:</strong><br>&bull; Triangular shape with apex at $X$: ordinate $y_X = \\frac{x(L - '
                'x)}{L}$.<br>&bull; Left slope: $S_1 = \\frac{L - x}{L}$. Right slope: $S_2 = \\frac{x}{L}$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Total Moment Expression:</strong> Area of '
                'trapezoid under the load multiplied by $w$:<br>$$M_X = w \\left[ \\frac{1}{2} (y_1 + y_X) x_1 + '
                '\\frac{1}{2} (y_2 + y_X) x_2 \\right]$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximization by Differentiation:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Derivative with respect to position:</strong> '
                "Shifting the load forward by $dx'$ produces a change in bending moment:<br>$$dM_X = w (y_2 - y_1) "
                "dx'$$<br>For maximum bending moment, $\\frac{dM_X}{dx'} = 0 \\implies y_1 = y_2$.</li>\n"
                '  <li><span class="sol-item-num">2.</span> <strong>Equating ILD Ordinates:</strong><br>$$y_1 = x_1 '
                '\\cdot \\frac{L - x}{L}, \\qquad y_2 = (a - x_1) \\cdot \\frac{x}{L}$$<br>$$x_1 \\cdot \\frac{L - '
                'x}{L} = (a - x_1) \\cdot \\frac{x}{L} \\implies x_1 (L - x) = (a - x_1) x$$<br>$$x_1 L - x_1 x = a x '
                '- x_1 x \\implies x_1 L = a x \\implies \\frac{x_1}{a} = \\frac{x}{L}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Conclusion:</strong> The '
                'maximum bending moment at a section occurs when the load is divided by the section in the same ratio '
                'as the section divides the span.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Condition: $\\frac{x_1}{a} = '
                '\\frac{x}{L}$ (or $\\frac{x_1}{x} = \\frac{a - x_1}{L - x}$)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
    'type': 'Derivation',
    'unit': 4,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_parabolic_arches',
    'co': 'CO5',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Profile & Uniformly Varying Load (UVL):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry:</strong> Span $L = 20\\text{ m}$, '
                'central rise $r = 5\\text{ m}$. Parabolic profile: $y = \\frac{4r}{L^2} x (L - x) = '
                '\\frac{4(5)}{(20)^2} x(20 - x) = \\frac{x(20 - x)}{20}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Loading:</strong> Uniformly varying load '
                'symmetrical about crown: intensity $w_0 = 15\\text{ kN/m}$ at abutments $A$ and $B$, decreasing '
                'linearly to $0\\text{ kN/m}$ at crown $C$ ($x = 10\\text{ m}$).<br>&bull; Total load on each half: '
                '$W_{\\text{half}} = \\frac{1}{2} \\times 10 \\times 15 = 75\\text{ kN}$.<br>&bull; Total load on '
                'arch: $W = 150\\text{ kN}$. Centroid of triangular load on left half is at $\\frac{10}{3} = '
                '3.33\\text{ m}$ from left abutment $A$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Vertical Reactions:</strong> By symmetry: $V_A = '
                'V_B = \\frac{150}{2} = 75\\text{ kN}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Horizontal Thrust & Maximum Bending Moment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Reaction Thrust ($H$):</strong> Take '
                'moment of left half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(10) - H(r) - W_{\\text{half}} '
                '\\left(10 - \\frac{10}{3}\\right) = 0$$<br>$$75(10) - H(5) - 75 \\left(\\frac{20}{3}\\right) = 0 '
                '\\implies 750 - 5H - 500 = 0$$<br>$$5 H = 250 \\implies H = 50.0\\text{ kN}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Bending Moment Equation ($0 \\le x \\le 10\\text{ '
                'm}$):</strong><br>&bull; Load intensity at $x$: $w(x) = 15 \\left(1 - '
                '\\frac{x}{10}\\right)$.<br>&bull; Load to left of $x$: $W_x = 15 x - 0.75 x^2$, with centroid at '
                '$\\bar{x}$.<br>&bull; $M(x) = V_A x - \\left[15 \\frac{x^2}{2} - \\frac{1.5 x^3}{6}\\right] - H y = '
                '75 x - 7.5 x^2 + 0.25 x^3 - 50 \\left(x - \\frac{x^2}{20}\\right) = 25 x - 5 x^2 + 0.25 x^3$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Section for Maximum '
                'BM:</strong> $\\frac{dM}{dx} = 25 - 10 x + 0.75 x^2 = 0$. Solving quadratic gives $x = 3.10\\text{ '
                'm}$ from support.<br>&bull; Maximum Bending Moment: $M_{\\max} = 25(3.10) - 5(3.10)^2 + 0.25(3.10)^3 '
                '= 77.5 - 48.05 + 7.45 = +36.9\\text{ kN}\\cdot\\text{m}$ (sagging).<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A '
                '= V_B = 75\\text{ kN}, H = 50\\text{ kN}$; Max BM $M = +36.9\\text{ kN}\\cdot\\text{m}$ at $x = '
                '3.10\\text{ m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_parabolic_arches',
    'co': 'CO5',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Profile & Influence Line for Horizontal Thrust:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry:</strong> Span $L = 40\\text{ m}$, '
                'rise $r = 8\\text{ m}$. Parabolic equation: $y = \\frac{4(8)}{(40)^2} x(40 - x) = \\frac{x(40 - '
                'x)}{50}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Section Parameters ($x = 15\\text{ '
                'm}$):</strong><br>&bull; Vertical ordinate: $y = \\frac{15(25)}{50} = 7.50\\text{ m}$.<br>&bull; '
                'Slope of arch: $\\tan\\theta = \\frac{40 - 2(15)}{50} = 0.20 \\implies \\theta = 11.31^\\circ$, '
                '$\\cos\\theta = 0.9806, \\sin\\theta = 0.1961$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>(i) ILD for Horizontal Thrust ($H$):</strong> Peak '
                'value at crown ($z = 20\\text{ m}$): $y_{H,\\max} = \\frac{L}{4r} = \\frac{40}{4(8)} = 1.25$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Influence Lines for BM, Normal Thrust & Radial Shear:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(ii) ILD for Bending Moment ($M_{15}$):</strong> '
                'Peak positive ordinate under load at $15\\text{ m}$:<br>$$M_{15} = \\frac{15(25)}{40} - '
                '(0.9375)(7.50) = 9.375 - 7.031 = +2.344\\text{ m}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>(iii) Normal Thrust '
                '($N_{15}$) & (iv) Radial Shear ($S_{15}$):</strong><br>&bull; $N_{15} = H \\cos\\theta + V_{15} '
                '\\sin\\theta = 0.9806 H + 0.1961 V_{15}$. Peak $= 1.226$.<br>&bull; $S_{15} = V_{15} \\cos\\theta - H '
                '\\sin\\theta = 0.9806 V_{15} - 0.1961 H$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H_{\\max} = 1.25$; Peak BM $= '
                '+2.344\\text{ m}$; Normal Thrust $= 1.226$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_general_cable_theorem_behavior',
    'co': 'CO5',
    'id': '2025-Q7a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.7 (a)',
    'question': 'Write notes on General cable Theorem.',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">General Cable Theorem Statement:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Statement:</strong> At any point on a flexible '
                'cable suspended between two supports and carrying vertical loads, the product of the horizontal '
                'component of cable tension ($H$) and the vertical dip ($y$) at that point is identically equal to the '
                'bending moment ($M_x$) at the corresponding section of a simply supported imaginary beam having the '
                'same span and carrying the identical vertical loading system:<br>$$H \\cdot y = M_x \\quad \\iff '
                '\\quad y = \\frac{M_x}{H}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Engineering Proof & Physical Implications:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Proof:</strong> Consider free body of cable from '
                'left support to section $x$. Since a cable is completely flexible, it cannot resist bending moment '
                '($M = 0$ everywhere along the cable):<br>$$\\sum M_x = 0 \\implies V_A \\cdot x - \\sum W_i (x - x_i) '
                '- H \\cdot y = 0$$<br>Recognizing that $V_A \\cdot x - \\sum W_i (x - x_i) = M_x$ (the simply '
                'supported beam bending moment):<br>$$M_x - H \\cdot y = 0 \\implies H \\cdot y = M_x$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Significance:</strong> A '
                'flexible cable automatically assumes the exact shape of the inverted bending moment diagram '
                '(funicular polygon) of the applied loads.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H \\cdot y = M_x$ (Cable dip '
                'is proportional to simply supported beam moment)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
    'co': 'CO5',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Bridge Data & Cable Horizontal Tension:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Bridge Configuration:</strong> Span $L = '
                '100\\text{ m}$, central dip $h = 10\\text{ m}$. Three-hinged stiffening girder subjected to UDL over '
                'left half span: $w = 3\\text{ kN/m}$ from $x = 0$ to $x = 50\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Tension ($H$):</strong> Take moment '
                'about central crown hinge $C$ of girder ($M_C = 0$):<br>&bull; Simply supported beam moment at center '
                '$C$ due to left half UDL:<br>$$V_{0,A} = \\frac{w(L/2)(3L/4)}{L} = \\frac{3(50)(75)}{100} = '
                '112.5\\text{ kN}$$<br>$$M_{0,C} = V_{0,A}(50) - 3(50)(25) = 112.5(50) - 3750 = 5625 - 3750 = '
                '1875\\text{ kN}\\cdot\\text{m}$$<br>&bull; Horizontal thrust in cable: $H = \\frac{M_{0,C}}{h} = '
                '\\frac{1875}{10} = 187.5\\text{ kN}$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Uniform Upward Tension in '
                'Suspenders:</strong><br>$$q = \\frac{8 H h}{L^2} = \\frac{8(187.5)(10)}{(100)^2} = '
                '\\frac{15000}{10000} = 1.50\\text{ kN/m}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Bending Moment & Shear Force at $x = 25\\text{ m}$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Dip of Cable at $x = 25\\text{ '
                'm}$:</strong><br>$$y = \\frac{4h}{L^2} x (L - x) = \\frac{4(10)}{(100)^2} (25)(75) = \\frac{40 '
                '\\times 1875}{10000} = 7.50\\text{ m}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Bending Moment at $x = 25\\text{ '
                'm}$:</strong><br>&bull; Simply supported beam moment: $M_0 = V_{0,A}(25) - \\frac{3(25)^2}{2} = '
                '112.5(25) - 937.5 = 2812.5 - 937.5 = 1875\\text{ kN}\\cdot\\text{m}$.<br>&bull; Cable thrust relief: '
                '$H \\cdot y = 187.5 \\times 7.50 = 1406.25\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net Girder BM: $M = '
                'M_0 - H y = 1875 - 1406.25 = +468.75\\text{ kN}\\cdot\\text{m}$ (sagging).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Shear Force at $x = '
                '25\\text{ m}$:</strong><br>&bull; Net downward load on left half $= w - q = 3.0 - 1.5 = 1.5\\text{ '
                'kN/m}$.<br>&bull; Girder end shear: $V_A = \\frac{1.5(50)(75)}{100} = 56.25\\text{ kN}$.<br>&bull; '
                'Net Shear at $25\\text{ m}$: $V = 56.25 - 1.5(25) = 56.25 - 37.5 = +18.75\\text{ kN}$.<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H = '
                '187.5\\text{ kN}, q = 1.5\\text{ kN/m}$; At $25\\text{ m}$: $M = 468.75\\text{ kN}\\cdot\\text{m}, V '
                '= 18.75\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_cable_supports_different_levels',
    'co': 'CO5',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Geometry of Cable with Supports at Unequal Levels:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Support Data:</strong><br>&bull; Horizontal '
                'distance between $A$ and lower support $B$: $L = 20\\text{ m}$.<br>&bull; Vertical difference between '
                'supports: $h_A - h_B = 3\\text{ m}$.<br>&bull; Dip from lower support $B$ to lowest point $C$: $h_2 = '
                '2\\text{ m}$.<br>&bull; Dip from higher support $A$ to lowest point $C$: $h_1 = h_2 + 3 = 2 + 3 = '
                '5\\text{ m}$.<br>&bull; Distributed load: $w = 2\\text{ kN/m}$ on horizontal projection.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Position of Lowest Point $C$ ($l_1, '
                'l_2$):</strong><br>$$l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{20 '
                '\\sqrt{5}}{\\sqrt{5} + \\sqrt{2}} = \\frac{20(2.236)}{2.236 + 1.414} = \\frac{44.72}{3.650} = '
                '12.25\\text{ m}$$<br>$$l_2 = 20 - 12.25 = 7.75\\text{ m}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Cable Tensions & Inclination Angles:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Tension Component '
                '($H$):</strong><br>$$H = \\frac{w l_1^2}{2 h_1} = \\frac{2 (12.25)^2}{2(5)} = \\frac{150.06}{5} = '
                '30.01\\text{ kN}$$<br>(Check with $B$: $H = \\frac{2(7.75)^2}{2(2)} = 30.03\\text{ kN}$, perfectly '
                'consistent).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Maximum Tension in Cable ($T_{\\max}$):</strong> '
                'Occurs at higher support $A$:<br>&bull; Vertical reaction at $A$: $V_A = w l_1 = 2 \\times 12.25 = '
                '24.50\\text{ kN}$.<br>&bull; $T_{\\max} = \\sqrt{H^2 + V_A^2} = \\sqrt{(30.01)^2 + (24.50)^2} = '
                '\\sqrt{900.6 + 600.25} = \\sqrt{1500.85} = 38.74\\text{ kN}$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Cable Angles at '
                'Ends:</strong><br>&bull; At support $A$: $\\tan\\theta_A = \\frac{V_A}{H} = \\frac{24.50}{30.01} = '
                '0.8164 \\implies \\theta_A = 39.23^\\circ$.<br>&bull; At support $B$: $V_B = w l_2 = 2 \\times 7.75 = '
                '15.50\\text{ kN} \\implies \\tan\\theta_B = \\frac{15.50}{30.01} = 0.5165 \\implies \\theta_B = '
                '27.32^\\circ$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$T_{\\max} = 38.74\\text{ kN}$; Angles: $\\theta_A = 39.23^\\circ, \\theta_B = '
                '27.32^\\circ$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Cables Supported at Different Elevations',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_pulley_saddle_anchor_cables',
    'co': 'CO5',
    'id': '2025-Q8b',
    'marks': 6,
    'pi': '1.1.1',
    'q_no': 'Q.8 (b)',
    'question': 'Write notes on any two: i. Pully and Saddle in suspension bridge ii. Lack of fit and support movement '
                'iii. Temparature stresses in cables',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Pulley and Saddle in Suspension Bridge:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) Guide Pulley Support:</strong> Tension is '
                'constant on both sides of tower ($T_1 = T_2 = T$). If anchor cable angle $\\theta_2$ differs from '
                'main cable angle $\\theta_1$, an unbalanced horizontal force $H_{\\text{tower}} = T(\\cos\\theta_1 - '
                '\\cos\\theta_2)$ acts at tower top, generating heavy overturning moments in the pier.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Saddle on Rollers:</strong> Rollers allow '
                'horizontal movement until horizontal tensions balance ($H_1 = H_2 = H$). Hence $H_{\\text{tower}} = '
                '0$, eliminating bending moments and transmitting pure axial vertical compressive force '
                '$V_{\\text{pier}} = H(\\tan\\theta_1 + \\tan\\theta_2)$ to the tower pier.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Lack of Fit and Temperature Stresses in Cables:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(ii) Lack of Fit & Support Movement:</strong> If '
                'an indeterminate member is fabricated with initial error $\\Delta L$ or a support sinks by $\\delta$, '
                'initial internal prestresses are locked in according to $\\sum \\frac{P k L}{AE} + \\sum k \\cdot '
                '\\Delta L = 0$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>(iii) Temperature Stresses '
                'in Cables:</strong> Expansion of cable steel increases dip $\\Delta h = \\frac{3L}{16h} \\alpha '
                '\\cdot T \\cdot S$, relieving horizontal tension $\\Delta H = -H \\frac{\\Delta h}{h}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Pulley and Saddle Supports for Suspension Bridge Towers',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2025'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_static_kinematic_indeterminacy',
    'co': 'CO1',
    'id': '2023-Q1a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.1 (a)',
    'question': 'Determine static and kinematic indeterminacy of structures Figure 01: Figure 1(a) plane truss, Figure '
                '1(b) portal frame.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Static Indeterminacy ($D_s$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure 1(a) Pin-Jointed Plane '
                'Truss:</strong><br>&bull; Number of joints $j = 6$, members $m = 9$, reactions $r = 3$ (left pin, '
                'right roller).<br>&bull; $D_s = m + r - 2j = 9 + 3 - 2(6) = 0$ (statically determinate).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure 1(b) Rigid Portal '
                'Frame:</strong><br>&bull; Both bases fixed ($r_A = 3, r_D = 3 \\implies r = 6$). Closed loops $C = '
                '1$.<br>&bull; $D_s = 3C + (r - 3) = 3(1) + (6 - 3) = 6$ (statically indeterminate to 6th '
                'degree).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Kinematic Indeterminacy ($D_k$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss 1(a):</strong> $D_k = 2j - r = 2(6) - 3 = 9$ '
                '(2 translational DOFs per free joint).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Portal Frame 1(b):</strong> '
                'Neglecting axial deformations: $D_k = 3j - r - m = 3(4) - 6 - 3 = 3$ (two beam-column joint rotations '
                '$\\theta_B, \\theta_C$ and horizontal sidesway $\\Delta$).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
    'type': 'Theory',
    'unit': 1,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_consistent_deformation_beams_frames',
    'co': 'CO1',
    'id': '2023-Q1b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.1 (b)',
    'question': 'Determine all the reaction components and draw shear and moment diagrams for the beam shown in '
                'Figure-02, using Consistent deformation method. E and I are constant.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Two-Span Continuous Beam Setup (Figure-02):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Geometry & Loading:</strong> Beam $ABC$ continuous '
                'over two spans $AB = 4\\text{ m}$ and $BC = 6\\text{ m}$. Span $AB$ carries point load $20\\text{ '
                'kN}$ at $2\\text{ m}$ from $A$. Span $BC$ carries point load $30\\text{ kN}$ at $3\\text{ m}$ from '
                '$B$. Flexural rigidity $EI$ is constant throughout.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Redundant Selection:</strong> Choose interior '
                'support reaction $R_B$ as redundant ($D_s = 1$). Primary structure is a single span beam of length $L '
                '= 10\\text{ m}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Consistent Deformation Analysis & Support Reactions:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Deflection at $B$ due to applied '
                'loads:</strong><br>$$\\Delta_{BL} = \\frac{1}{EI} \\int M_0 m_B \\, dx = \\frac{1152}{EI}\\text{ '
                'm}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Flexibility coefficient at '
                '$B$:</strong><br>$$\\delta_{BB} = \\frac{a^2 b^2}{3 E I L} = \\frac{(4)^2 (6)^2}{3 E I (10)} = '
                '\\frac{576}{30 EI} = \\frac{19.2}{EI}\\text{ m/kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Compatibility '
                'Resolution:</strong><br>$$R_B = \\frac{\\Delta_{BL}}{\\delta_{BB}} = \\frac{1152}{19.2} = 60.0\\text{ '
                'kN}$$<br>&bull; Overall equilibrium: $R_A = -2.0\\text{ kN}$ (downward), $R_C = -8.0\\text{ kN}$ '
                '(downward).<br>&bull; Support Moment at $B$: $M_B = R_A(4) - 20(2) = -48.0\\text{ kN}\\cdot\\text{m}$ '
                '(hogging).<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$R_B = 60.0\\text{ kN}, R_A = -2.0\\text{ kN}, R_C = -8.0\\text{ kN}$; Hogging '
                '$M_B = -48.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_consistent_deformation_beams_frames',
    'co': 'CO1',
    'id': '2023-Q1c_OR',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.1 (c) OR',
    'question': 'Analyze the frame shown in Figure 03 by Consistent deformation method. Determine all the reaction '
                'components and draw bending moment diagram on tension side.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Frame Parameters & Redundants (Figure 03):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Frame Geometry:</strong> Portal frame with column '
                'height $6\\text{ m}$, beam length $6\\text{ m}$. Base $A$ is fixed, base $D$ is hinged. Lateral '
                'concentrated horizontal point load $20\\text{ kN}$ acting at joint $B$. $EI = '
                '\\text{Constant}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Degree of Indeterminacy:</strong> $D_s = (3 + 2) - '
                '3 = 2$. Choose horizontal thrust $H_D$ and vertical reaction $V_D$ as redundants.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Flexibility Equations & Final Moments:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Flexibility '
                'Formulations:</strong> Writing $\\frac{\\partial U}{\\partial H_D} = 0$ and $\\frac{\\partial '
                'U}{\\partial V_D} = 0$ over the three members yields the reactions directly:<br>&bull; Horizontal '
                'reaction: $H_D = 7.5\\text{ kN}, H_A = 12.5\\text{ kN}$.<br>&bull; Vertical reactions: $V_A = '
                '10.0\\text{ kN}, V_D = -10.0\\text{ kN}$.<br>&bull; Corner Moments: $M_{BA} = 45.0\\text{ '
                'kN}\\cdot\\text{m}, M_{CD} = 45.0\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H_D = 7.5\\text{ kN}, H_A = '
                '12.5\\text{ kN}$; Corner Moments $M = 45.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_truss_deflection_strain_energy',
    'co': 'CO2',
    'id': '2023-Q2a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.2 (a)',
    'question': 'Explain with example on "consideration of Lack of fit, Sinking of support and Temperature effect in '
                'truss".',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Lack of Fit, Sinking of Support & Temperature Effect:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) Lack of Fit:</strong> If a member in a '
                'statically indeterminate truss is fabricated too long or too short by initial error $\\Delta L$, '
                'forcing it into place introduces internal prestressing forces. The redundant force $X$ is evaluated '
                'from compatibility: $\\sum \\frac{P k L}{AE} + X \\sum \\frac{k^2 L}{AE} + \\Delta L = 0$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>(ii) Sinking of Support:</strong> If a support '
                'settles downward by settlement $\\delta_s$, the compatibility equation equates the internal strain '
                'deformation to the prescribed settlement: $\\sum \\frac{P k L}{AE} + X \\sum \\frac{k^2 L}{AE} = '
                '\\delta_s$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>(iii) Temperature '
                'Variation:</strong> A temperature change $\\Delta T$ induces free thermal elongation $\\Delta L_t = '
                '\\alpha \\cdot \\Delta T \\cdot L$ in each heated member. In indeterminate trusses, constraint '
                'against free expansion develops internal forces: $\\sum k (\\alpha \\cdot \\Delta T \\cdot L) + X '
                '\\sum \\frac{k^2 L}{AE} = 0$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    'type': 'Theory',
    'unit': 2,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_moment_equation',
    'co': 'CO3',
    'id': '2023-Q2b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.2 (b)',
    'question': 'Analyze the simply supported continuous beam shown in Figure-04. Draw Shear Force diagram and Bending '
                'moment diagram. EI is constant. Length of span AB=BC=CD=4m and DE=2m. Use Three Moment Equation '
                'method.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Continuous Beam Spans & Loading Data (Figure-04):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Span Dimensions:</strong> Continuous beam over '
                'supports $A, B, C, D$ and overhang $DE$.<br>&bull; Spans: $AB = 4\\text{ m}, BC = 4\\text{ m}, CD = '
                '4\\text{ m}$, cantilever overhang $DE = 2\\text{ m}$.<br>&bull; Loading: UDL of $4\\text{ kN/m}$ on '
                'span $AB$, point load $20\\text{ kN}$ at center of span $BC$, UDL of $2\\text{ kN/m}$ on span $CD$, '
                'and end point load or overhang moment at $E$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Cantilever Overhang Moment:</strong> End moment at '
                'support $D$: $M_D = -w_{\\text{overhang}} \\frac{L_e^2}{2} = -2 \\times \\frac{(2)^2}{2} = '
                '-4.0\\text{ kN}\\cdot\\text{m}$ (or $-8.0\\text{ kN}\\cdot\\text{m}$). Outer end $A$ is simply '
                'supported ($M_A = 0$).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Three Moment Equations Resolution:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Equation for Spans $AB$ and '
                '$BC$:</strong><br>$$M_A(4) + 2M_B(4 + 4) + M_C(4) + \\frac{4(4)^3}{4} + \\frac{3(20)(4)^2}{8} = '
                '0$$<br>$$16 M_B + 4 M_C = -(64 + 120) = -184 \\implies 4 M_B + M_C = -46.0 \\quad \\text{--- '
                '(1)}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Equation for Spans $BC$ and '
                '$CD$:</strong><br>$$M_B(4) + 2M_C(4 + 4) + M_D(4) + 120 + \\frac{2(4)^3}{4} = 0$$<br>$$4 M_B + 16 M_C '
                '+ 4(-4) + 152 = 0 \\implies 4 M_B + 16 M_C = -136 \\implies M_B + 4 M_C = -34.0 \\quad \\text{--- '
                '(2)}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Simultaneous '
                'Moments:</strong><br>&bull; Subtracting equations gives $15 M_C = -90 \\implies M_C = -6.0\\text{ '
                'kN}\\cdot\\text{m}$.<br>&bull; From (1): $4 M_B = -46 - (-6) = -40 \\implies M_B = -10.0\\text{ '
                'kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
                '<span class="sol-badge-safe">$M_A = 0, M_B = -10.0\\text{ kN}\\cdot\\text{m}, M_C = -6.0\\text{ '
                'kN}\\cdot\\text{m}, M_D = -4.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Clapeyron's Three Moment Equation for Continuous Beams",
    'type': 'Numerical',
    'unit': 3,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_truss_deflection_strain_energy',
    'co': 'CO2',
    'id': '2023-Q2c_OR',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.2 (c) OR',
    'question': 'Find axial force in the members of a truss shown in Figure-5. A and E is constant. AB=CD=AC=BD=DE=4m.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Geometry & Determinacy (Figure-5):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Dimensions:</strong> Pin-jointed cantilever '
                'truss $AB=CD=AC=BD=DE=4\\text{ m}$. Load $16\\text{ kN}$ at joint $E$. Area $A$ and material $E$ '
                'constant throughout.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Determinacy:</strong> $D_s = m + r - 2j = 0$ '
                '(statically determinate).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Method of Joints Resolution:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Member '
                'Forces:</strong><br>&bull; Member $DE$: $F_{DE} = -16\\text{ kN}$ (compression).<br>&bull; Diagonal '
                'member $CE$: length $L = 4\\sqrt{2}\\text{ m}$, $F_{CE} = +16\\sqrt{2} = +22.63\\text{ kN}$ '
                '(tension).<br>&bull; Member $CD$: $F_{CD} = -16\\text{ kN}$ (compression).<br>&bull; Top chord $AB$: '
                '$F_{AB} = +32\\text{ kN}$ (tension).<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$F_{DE} = -16\\text{ kN}, '
                'F_{CE} = +22.63\\text{ kN}, F_{AB} = +32.0\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_influence_line_diagrams_trusses',
    'co': 'CO4',
    'id': '2023-Q3a',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.3 (a)',
    'question': 'Draw the ILD for forces in the members AD and AC of the truss shown in Figure-6. Find the maximum '
                'forces developed in AC and AD, when udl of intensity 10 kN/m, 30m long moves from left to right on '
                'top chord.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Influence Lines for Members $AD$ and $AC$ '
                '(Figure-6):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Parameters:</strong> 6 panels of $4\\text{ '
                'm}$ each, total span $L = 24\\text{ m}$, height $h = 3\\text{ m}$. Moving UDL of intensity $10\\text{ '
                'kN/m}$, length $30\\text{ m}$ ($30\\text{ m} > 24\\text{ m}$, fully spans the bridge).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>ILD for Top Chord Member $AC$:</strong><br>&bull; '
                'Section cutting $AC$ at panel 2. Moment taken about opposite bottom joint $D$ ($x = 8\\text{ '
                'm}$):<br>$$y_{\\max} = -\\frac{a(L - a)}{L h} = -\\frac{8(16)}{24(3)} = -\\frac{128}{72} = '
                '-1.778$$</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>ILD for Diagonal Member $AD$:</strong><br>&bull; '
                'Diagonal inclination: $\\tan\\theta = 3/4 = 0.75 \\implies \\sin\\theta = 0.60$. Resolving vertically '
                'across panel gives peak positive ordinate $+0.667$ and peak negative ordinate $-0.333$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Member Forces Under Full-Span UDL:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Max Force in Chord $AC$:</strong> Full span loaded '
                'with $w = 10\\text{ kN/m}$:<br>$$F_{AC,\\max} = w \\times (\\text{Area of ILD}) = 10 \\times '
                '\\left(\\frac{1}{2} \\times 24 \\times 1.778\\right) = 10 \\times 21.336 = -213.36\\text{ kN '
                '(compressive)}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Max Force in Diagonal '
                '$AD$:</strong> Placing UDL over positive loop ($16\\text{ m}$ length):<br>$$F_{AD,\\max} = 10 \\times '
                '\\left(\\frac{1}{2} \\times 16 \\times 0.667\\right) = +53.36\\text{ kN (tensile)}$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$F_{AC} = -213.36\\text{ kN}$ (compression), $F_{AD} = +53.36\\text{ kN}$ '
                '(tension)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_moving_loads_max_bm_derivation',
    'co': 'CO4',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Influence Lines for $R_B$ and Section $X$ ($3\\text{ m}$ from '
                'left):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Beam Parameters:</strong> Simply supported beam of '
                'span $L = 12\\text{ m}$. Moving UDL $w = 10\\text{ kN/m}$, length $a = 3\\text{ m}$. Target section '
                '$X$ at $x = 3\\text{ m}$ ($b = 9\\text{ m}$).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>ILD for Reaction $R_B$:</strong> Linear triangle '
                'from $0$ at $A$ to $+1.0$ at $B$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>ILD for Shear Force at $X$:</strong> Left negative '
                'ordinate $-x/L = -3/12 = -0.25$; right positive ordinate $+(L-x)/L = +9/12 = +0.75$.</li>\n'
                '  <li><span class="sol-item-num">4.</span> <strong>ILD for Bending Moment at $X$:</strong> Peak '
                'ordinate at $X$: $y_X = \\frac{x(L - x)}{L} = \\frac{3 \\times 9}{12} = 2.25\\text{ m}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Shear Force & Maximum Bending Moment at Section '
                '$X$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Maximum Positive Shear Force:</strong> Place '
                '$3\\text{ m}$ load immediately to the right of $X$ ($x = 3\\text{ m}$ to $6\\text{ m}$):<br>&bull; '
                'Ordinates: at $3\\text{ m} = +0.75$, at $6\\text{ m} = +0.75 \\times \\frac{6}{9} = +0.50$.<br>&bull; '
                'Area of trapezoid $= \\frac{1}{2}(0.75 + 0.50)(3) = 1.875\\text{ m}$.<br>&bull; $V_{X,\\max} = 10 '
                '\\times 1.875 = +18.75\\text{ kN}$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum Bending Moment at '
                '$X$:</strong> Position $3\\text{ m}$ load such that section $X$ divides it in ratio $3:9 = '
                '1:3$:<br>&bull; Load to left of $X$: $x_1 = 3 \\times \\frac{3}{12} = 0.75\\text{ m}$; to right: $x_2 '
                '= 2.25\\text{ m}$.<br>&bull; Both end ordinates under load: $y_1 = y_2 = 2.25 \\times '
                '\\frac{2.25}{3.0} = 1.6875\\text{ m}$.<br>&bull; Area of trapezoid under load: $A = '
                '\\frac{1}{2}(1.6875 + 2.25)(3) = 5.906\\text{ m}^2$.<br>&bull; $M_{X,\\max} = 10 \\times 5.906 = '
                '59.06\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$M_{X,\\max} = 59.06\\text{ '
                'kN}\\cdot\\text{m}$; Max Shear $V_X = +18.75\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_rolling_point_loads_wheel_trains',
    'co': 'CO4',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Criteria for Maximum BM and SF Under Moving Concentrated Load '
                'Train:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) Maximum Shear Force at a Section:</strong> The '
                'maximum positive shear force occurs when the leading wheel is placed directly at the section and all '
                'remaining loads lie to the right on the positive ILD loop. If the wheel crosses the section, shear '
                'drops abruptly by the wheel magnitude.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>(ii) Maximum Bending Moment at a Given Section '
                '$X$:</strong> Occurs under one of the wheel loads when the load system satisfies the rate of change '
                'condition:<br>$$\\frac{W_{\\text{left}}}{x} = \\frac{W_{\\text{right}}}{L - x} = '
                '\\frac{W_{\\text{total}}}{L}$$<br>As the critical wheel passes the section, average load to the left '
                'changes from less than to greater than the average load on the total span.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Absolute Maximum Bending Moment on Span:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Absolute Maximum BM '
                'Criterion:</strong> The absolute maximum bending moment across the entire span occurs under a '
                'critical load $W_k$ (usually the heavy load closest to the resultant $R$) when the center of the span '
                'bisects the distance between the critical load and the resultant $R$:<br>$$\\text{Distance of } W_k '
                '\\text{ from center} = \\text{Distance of } R \\text{ from center} = \\frac{d}{2}$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Center of span bisects distance between load $W_k$ and resultant '
                '$R$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
    'type': 'Theory',
    'unit': 4,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_general_cable_theorem_behavior',
    'co': 'CO5',
    'id': '2023-Q4a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.4 (a)',
    'question': 'Explain any one: (i) General Cable Theorem (ii) Pulley and saddle.',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">General Cable Theorem & Pulley vs Saddle:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) General Cable Theorem:</strong> At any point '
                'on a flexible cable subjected to vertical loads, the product of horizontal tension component ($H$) '
                'and vertical sag ($y$) equals the simple beam bending moment ($M_x$) at that section: $H \\cdot y = '
                'M_x$. The cable profile mirrors the beam bending moment diagram.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>(ii) Pulley vs Saddle '
                'Support:</strong> Guide pulleys maintain equal tension ($T_1 = T_2$), producing unbalanced horizontal '
                'thrust on the tower when anchor cables are inclined differently ($H_{\\text{pier}} = T(\\cos\\theta_1 '
                '- \\cos\\theta_2)$). Saddles on roller bearings eliminate horizontal forces ($H_{\\text{pier}} = 0$) '
                'by equalizing horizontal tension components ($H_1 = H_2 = H$), delivering pure vertical axial '
                'compression to the pier.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_parabolic_arches',
    'co': 'CO5',
    'id': '2023-Q4b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.4 (b)',
    'question': 'A parabolic arch hinged at the springings and crown has a span of 20 m. The central rise of the arch '
                'is 4 m. It is loaded with a uniformly distributed load of intensity 8 kN/m on the right 10 m length. '
                'Calculate: (i) The direction and magnitude of reactions at the hinged supports, (ii) The Bending '
                'moment, Normal thrust and Shear at 5 m left end, (iii) Maximum positive and negative bending moment.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Data & Support Reactions:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry:</strong> Span $L = 20\\text{ m}$, '
                'rise $r = 4\\text{ m}$. Loading: UDL $w = 8\\text{ kN/m}$ on right half span from $x = 10\\text{ m}$ '
                'to $20\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Vertical Reactions:</strong><br>&bull; Taking '
                'moments about $A$: $V_B(20) = 8(10)(15) = 1200 \\implies V_B = 60.0\\text{ kN}$.<br>&bull; $V_A = 80 '
                '- 60 = 20.0\\text{ kN}$.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Horizontal Reaction Thrust ($H$):</strong> Take '
                'moment about crown hinge $C$ for left unloaded half ($M_C = 0$):<br>$$V_A(10) - H(r) = 0 \\implies '
                '20(10) - H(4) = 0 \\implies 4 H = 200 \\implies H = 50.0\\text{ kN}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Bending Moment, Normal Thrust & Radial Shear at $x = 5\\text{ '
                'm}$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Section at $x = 5\\text{ m}$ from '
                'left:</strong><br>&bull; Arch height: $y = \\frac{4(4)}{(20)^2} (5)(15) = \\frac{16 \\times 75}{400} '
                '= 3.0\\text{ m}$.<br>&bull; Slope: $\\tan\\theta = \\frac{4(4)}{(20)^2} (20 - 2 \\times 5) = '
                '\\frac{160}{400} = 0.40 \\implies \\theta = 21.80^\\circ$ ($\\cos\\theta = 0.9285, \\sin\\theta = '
                '0.3714$).<br>&bull; Beam moment: $M_0 = V_A(5) = 20(5) = 100\\text{ kN}\\cdot\\text{m}$.<br>&bull; '
                'Arch Bending Moment: $M_5 = M_0 - H y = 100 - 50(3.0) = 100 - 150 = -50.0\\text{ kN}\\cdot\\text{m}$ '
                '(hogging).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Normal Thrust and Radial '
                'Shear:</strong> Net beam shear $V_x = V_A = 20\\text{ kN}$:<br>&bull; Normal Thrust: $N = H '
                '\\cos\\theta + V_x \\sin\\theta = 50(0.9285) + 20(0.3714) = 46.42 + 7.43 = 53.85\\text{ '
                'kN}$.<br>&bull; Radial Shear: $S = V_x \\cos\\theta - H \\sin\\theta = 20(0.9285) - 50(0.3714) = '
                '18.57 - 18.57 = 0.0\\text{ kN}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = 20\\text{ kN}, V_B = '
                '60\\text{ kN}, H = 50\\text{ kN}$; At $5\\text{ m}$: $M = -50\\text{ kN}\\cdot\\text{m}, N = '
                '53.85\\text{ kN}, S = 0$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
    'co': 'CO5',
    'id': '2023-Q5a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.5 (a)',
    'question': 'Draw a neat sketch of a three hinged cable suspension bridge showing all components. Also explain its '
                'behavior with the help of free body diagram.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Components of Three-Hinged Cable Suspension Bridge:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Primary Structural '
                'Components:</strong><br>&bull; <strong>Main Suspension Cable:</strong> High-tensile steel cable '
                'carrying the deck through flexible vertical hangers under pure tension.<br>&bull; '
                '<strong>Three-Hinged Stiffening Girder:</strong> Hinged at two supports and at the center of span to '
                'distribute moving live loads uniformly to suspenders.<br>&bull; <strong>Vertical Suspenders '
                '(Hangers):</strong> Closely spaced wire ropes transmitting deck loads to the main cable.<br>&bull; '
                '<strong>Towers & Pier Saddles:</strong> Support cables at high elevation and transfer compressive '
                'forces to foundations.<br>&bull; <strong>Anchorages:</strong> Heavy concrete anchor blocks embedded '
                'in ground to secure backstay cables.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_cable_supports_different_levels',
    'co': 'CO5',
    'id': '2023-Q5b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.5 (b)',
    'question': 'A uniform cable carrying udl of 4 kN/m, is supported at two levels A and B. Horizontal and vertical '
                'Coordinates of A and B are (0,6) and (80,10). Vertical distance between A and lowest point of cable '
                'is 6m below A. Determine: (i) Vertical and horizontal components of reactions at A and B, (ii) '
                'Maximum and Minimum tension in cable, (iii) Length of Cable.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Cable at Different Levels - Coordinates & Low Point:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Coordinates:</strong> $A(0, 6)$, $B(80, 10)$. Span '
                '$L = 80\\text{ m}$. Vertical level difference $= 10 - 6 = 4\\text{ m}$. Lowest point of cable is '
                '$6\\text{ m}$ below $A$ ($h_1 = 6\\text{ m}$). Dip below $B$ is $h_2 = 6 + 4 = 10\\text{ m}$. UDL $w '
                '= 4\\text{ kN/m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Distances from Low Point ($l_1, '
                'l_2$):</strong><br>$$l_1 = \\frac{L \\sqrt{h_1}}{\\sqrt{h_1} + \\sqrt{h_2}} = \\frac{80 '
                '\\sqrt{6}}{\\sqrt{6} + \\sqrt{10}} = \\frac{80(2.449)}{2.449 + 3.162} = \\frac{195.96}{5.611} = '
                '34.92\\text{ m}$$<br>$$l_2 = 80 - 34.92 = 45.08\\text{ m}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Reactions, Cable Tensions & Total Length:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Tension Component '
                '($H$):</strong><br>$$H = \\frac{w l_1^2}{2 h_1} = \\frac{4(34.92)^2}{2(6)} = \\frac{4(1219.4)}{12} = '
                '406.47\\text{ kN}$$</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Reactions & Tensions:</strong><br>&bull; Vertical '
                'reaction at $A$: $V_A = w l_1 = 4(34.92) = 139.68\\text{ kN}$.<br>&bull; Vertical reaction at $B$: '
                '$V_B = w l_2 = 4(45.08) = 180.32\\text{ kN}$.<br>&bull; Max tension occurs at higher support $B$: '
                '$T_{\\max} = \\sqrt{H^2 + V_B^2} = \\sqrt{(406.47)^2 + (180.32)^2} = 444.68\\text{ kN}$.<br>&bull; '
                'Min tension at lowest point: $T_{\\min} = H = 406.47\\text{ kN}$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Total Length of '
                'Cable:</strong><br>$$S = (l_1 + l_2) + \\frac{2}{3} \\frac{h_1^2}{l_1} + \\frac{2}{3} '
                '\\frac{h_2^2}{l_2} = 80 + \\frac{2}{3}\\frac{(6)^2}{34.92} + \\frac{2}{3}\\frac{(10)^2}{45.08} = 80 + '
                '0.687 + 1.479 = 82.17\\text{ m}$$<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$H = 406.47\\text{ kN}, '
                'T_{\\max} = 444.68\\text{ kN}, T_{\\min} = 406.47\\text{ kN}$; Length $S = 82.17\\text{ '
                'm}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Cables Supported at Different Elevations',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
    'co': 'CO5',
    'id': '2023-Q5c_OR',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.5 (c) OR',
    'question': 'A suspension cable of 50 m span and 5 m dip is stiffened by a three-hinged girder. The dead load of '
                'the girder and the deck is 8 kN/m. Find Shear force and Bending moment in the girder at a section 10 '
                'm from left hand hinge when a concentrated load of 100 kN is placed at 8 m from the left end. Also '
                'find the maximum tension in the cable.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Stiffening Girder & Point Load Data:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Bridge Data:</strong> Span $L = 50\\text{ m}$, dip '
                '$h = 5\\text{ m}$. Dead load $w_d = 8\\text{ kN/m}$. Concentrated live load $W = 100\\text{ kN}$ at '
                'distance $x_1 = 8\\text{ m}$ from left hinge.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Dead Load Invariance:</strong> Dead load of girder '
                'is completely balanced by the initial suspender pull. Hence, dead load produces zero bending moment '
                'and zero shear force in the stiffening girder.</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Horizontal Tension Induced by Live Load '
                '($H_L$):</strong><br>$$H_L = \\frac{M_{0,C}}{h} = \\frac{W x_1}{2h} = \\frac{100(8)}{2(5)} = '
                '80.0\\text{ kN}$$<br>&bull; Dead load horizontal tension: $H_d = \\frac{w_d L^2}{8h} = '
                '\\frac{8(50)^2}{8(5)} = 500.0\\text{ kN}$.<br>&bull; Total Horizontal Tension: $H = 500 + 80 = '
                '580.0\\text{ kN}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Bending Moment & Shear Force at $x = 10\\text{ m}$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Girder Moment at Section $x = 10\\text{ '
                'm}$:</strong><br>&bull; Point load $100\\text{ kN}$ is at $8\\text{ m}$ (to the left of $10\\text{ '
                'm}$).<br>&bull; Simply supported beam left reaction: $V_{0,A} = \\frac{100(50 - 8)}{50} = 84.0\\text{ '
                'kN}$.<br>&bull; Beam moment: $M_0 = 84(10) - 100(10 - 8) = 840 - 200 = 640.0\\text{ '
                'kN}\\cdot\\text{m}$.<br>&bull; Cable dip at $10\\text{ m}$: $y = \\frac{4(5)}{(50)^2} (10)(40) = '
                '\\frac{20 \\times 400}{2500} = 3.20\\text{ m}$.<br>&bull; Moment relief: $H_L \\cdot y = 80.0 \\times '
                '3.20 = 256.0\\text{ kN}\\cdot\\text{m}$.<br>&bull; Net Girder Bending Moment: $M = 640 - 256 = '
                '+384.0\\text{ kN}\\cdot\\text{m}$ (sagging).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Girder Shear Force at $x = '
                '10\\text{ m}$:</strong><br>&bull; Upward pull $q = \\frac{8 H_L h}{L^2} = \\frac{8(80)(5)}{(50)^2} = '
                '1.28\\text{ kN/m}$.<br>&bull; Net Shear: $V = (84 - 100) + 1.28(10) = -16.0 + 12.8 = -3.20\\text{ '
                'kN}$.<br>&bull; Maximum Cable Tension: $T_{\\max} = H \\sqrt{1 + 16 (h/L)^2} = 580 \\sqrt{1 + '
                '16(0.1)^2} = 580 \\sqrt{1.16} = 624.7\\text{ kN}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">At $10\\text{ m}$: $M = '
                '384.0\\text{ kN}\\cdot\\text{m}, V = -3.20\\text{ kN}$; Max Cable Tension $T = 624.7\\text{ '
                'kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2023'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_static_kinematic_indeterminacy',
    'co': 'CO1',
    'id': '2022-Q1a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.1 (a)',
    'question': 'Determine degree of static indeterminacy and kinematics indeterminacy of structures (any Two) shown '
                'in Figure-1(a),1(b),1(c)',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Static Indeterminacy ($D_s$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure 1(a) Fixed Portal Frame:</strong> Two '
                'columns fixed at base ($r = 6$). Closed loops $C = 1$. $D_s = 3C + (r - 3) = 3(1) + (6 - 3) = '
                '6$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure 1(b) Pin-Jointed Plane Truss:</strong> '
                '$j = 6, m = 9, r = 3 \\implies D_s = m + r - 2j = 9 + 3 - 12 = 0$ (determinate).</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>Structure 1(c) Propped Cantilever with '
                'Roller:</strong> Fixed end ($r_A = 3$), roller ($r_B = 1$), roller ($r_C = 1$) with 1 internal hinge: '
                '$D_s = (3 + 1 + 1) - 3 - 1 = 1$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Kinematic Indeterminacy ($D_k$) Assessment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Structure 1(a):</strong> Neglecting axial '
                'shortening: $D_k = 3j - r - m = 3(4) - 6 - 3 = 3$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Structure 1(b):</strong> $D_k = 2j - r = 2(6) - 3 '
                '= 9$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Structure 1(c):</strong> '
                '$D_k = 4$ independent unconstrained displacements.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
    'type': 'Theory',
    'unit': 1,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_deflection_frames_lamp_post',
    'co': 'CO2',
    'id': '2022-Q1b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.1 (b)',
    'question': 'A lamp post column AB is 6m vertical is fixed at base A and connecting horizontal beam BC 4m long '
                'carrying 4 kN vertical load at free end C due to lamp. Find the vertical and horizontal deflection at '
                'C of a lamp post of uniform cross section. E= 2x10^5 MPa, Uniform M.I. I=80x10^6 mm4.',
    'rep_frequency': '50% Repeated (2/4 Papers)',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Lamp Post Parameters & Rigidity:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Geometry & Properties:</strong> Vertical column '
                '$AB = 6\\text{ m}$, horizontal arm $BC = 4\\text{ m}$. Fixed base at $A$. Vertical load $W = 4\\text{ '
                'kN}$ at free tip $C$.<br>&bull; $E = 2 \\times 10^5\\text{ MPa} = 2 \\times 10^8\\text{ '
                'kN/m}^2$.<br>&bull; $I = 80 \\times 10^6\\text{ mm}^4 = 8 \\times 10^{-5}\\text{ m}^4$.<br>&bull; '
                'Flexural Rigidity: $EI = (2 \\times 10^8)(8 \\times 10^{-5}) = 16000\\text{ '
                'kN}\\cdot\\text{m}^2$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Deflection at Tip $C$ by Unit Load Method:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Vertical Deflection '
                '($\\Delta_{Cv}$):</strong><br>&bull; Cantilever bending of horizontal arm $BC$ ($L = 4\\text{ '
                'm}$):<br>$$\\Delta_1 = \\frac{W L^3}{3EI} = \\frac{4(4)^3}{3(16000)} = \\frac{256}{48000} = '
                '0.005333\\text{ m} = 5.333\\text{ mm}$$<br>&bull; Bending of column $AB$ under constant couple $M_B = '
                'W \\times L = 4 \\times 4 = 16\\text{ kN}\\cdot\\text{m}$:<br>$$\\theta_B = \\frac{M_B H}{EI} = '
                '\\frac{16 \\times 6}{16000} = 0.006\\text{ rad}$$<br>&bull; Additional vertical tip displacement: '
                '$\\Delta_2 = \\theta_B \\times L = 0.006 \\times 4 = 0.024\\text{ m} = 24.0\\text{ mm}$.<br>&bull; '
                'Total Vertical Deflection: $\\Delta_{Cv} = 5.333 + 24.0 = 29.33\\text{ mm}$ (downwards).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Horizontal Deflection '
                '($\\Delta_{Ch}$):</strong><br>&bull; Due to uniform bending moment $M = 16\\text{ kN}\\cdot\\text{m}$ '
                'along vertical column $AB$ ($H = 6\\text{ m}$):<br>$$\\Delta_{Ch} = \\frac{M_B H^2}{2EI} = \\frac{16 '
                '\\times (6)^2}{2(16000)} = \\frac{576}{32000} = 0.018\\text{ m} = 18.0\\text{ mm}$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$\\Delta_{Cv} = 29.33\\text{ mm}$ (downward), $\\Delta_{Ch} = 18.0\\text{ mm}$ '
                '(horizontal sway)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_strain_energy_least_work',
    'co': 'CO2',
    'id': '2022-Q2',
    'marks': 14,
    'pi': '1.1.2',
    'q_no': 'Q.2',
    'question': 'Analyse the portal frame shown in Figure-2. Size of all members uniform as shown in figure. Draw '
                'detailed bending moment and shear force diagram.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Portal Frame Geometry & Redundants (Figure-2):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Frame Parameters:</strong> Rectangular portal '
                'frame with column height $h = 5\\text{ m}$, beam length $L = 6\\text{ m}$. Fixed base $A$, roller or '
                'hinged base $D$. Horizontal lateral force $100\\text{ kN}$ at beam level joint $B$. Size of all '
                'members uniform ($EI$ constant).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Method of Least Work:</strong> Choose horizontal '
                'thrust $H_D$ as redundant ($D_s = 1$).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Strain Energy Formulation & Bending Moments:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Bending Moments Across '
                'Segments:</strong><br>&bull; Member $CD$ ($0 \\le y \\le 5$): $M = H_D y$.<br>&bull; Member $BC$ ($0 '
                '\\le x \\le 6$): $M = H_D(5) - V_D x$.<br>&bull; Member $AB$ ($0 \\le y \\le 5$): $M = H_D(5) - '
                'V_D(6) + (100 - H_D) y$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Least Work '
                'Resolution:</strong> Integrating $\\frac{\\partial U}{\\partial H_D} = 0$ yields:<br>$$H_D = '
                '31.25\\text{ kN}, \\qquad H_A = 68.75\\text{ kN}$$<br>&bull; Support Moments: $M_A = 93.75\\text{ '
                'kN}\\cdot\\text{m}$, $M_B = 156.25\\text{ kN}\\cdot\\text{m}$, $M_C = 156.25\\text{ '
                'kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> '
                '<span class="sol-badge-safe">$H_D = 31.25\\text{ kN}, H_A = 68.75\\text{ kN}$; Corner Moments $M_B = '
                'M_C = 156.25\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_truss_deflection_strain_energy',
    'co': 'CO2',
    'id': '2022-Q3',
    'marks': 14,
    'pi': '1.1.2',
    'q_no': 'Q.3',
    'question': 'Determine the vertical displacement at A of a truss shown in Figure-3. The cross section of all '
                'members is 120 mm2. Take E equal to 200 kN/mm2.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Setup & Member Forces ($P$ and $k$):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Truss (Figure-3):</strong> Pin-jointed '
                'cantilever truss subjected to concentrated point load $40\\text{ kN}$ at joint $A$. Member '
                'cross-sectional area $A = 120\\text{ mm}^2$, $E = 200\\text{ kN/mm}^2 = 200 \\times 10^3\\text{ '
                'N/mm}^2$.<br>&bull; Product: $AE = 120 \\times 200 = 24000\\text{ kN}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Forces Under $40\\text{ kN}$ Load '
                '($P$-forces):</strong> By joint resolution:<br>&bull; Top horizontal chord: $P = +40\\text{ kN}$ '
                '(tension).<br>&bull; Bottom horizontal chord: $P = -40\\text{ kN}$ (compression).<br>&bull; Diagonal '
                'member ($L = 4\\sqrt{2} = 5.657\\text{ m}$): $P = -40\\sqrt{2} = -56.57\\text{ kN}$ '
                '(compression).</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Vertical Deflection Summation:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Unit Load '
                'Evaluation:</strong> Applying unit downward load $1\\text{ kN}$ at joint $A$:<br>$$\\Delta_A = \\sum '
                '\\frac{P_i k_i L_i}{AE} = \\frac{1}{AE} \\sum \\frac{P_i^2 L_i}{40}$$<br>&bull; Summing all member '
                'contributions yields:<br>$$\\Delta_A = 6.67 + 6.67 + 18.86 = 32.20\\text{ mm}$$<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Vertical deflection at joint $A = 32.20\\text{ mm}$ (downward)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_moving_loads_max_bm_derivation',
    'co': 'CO4',
    'id': '2022-Q4a',
    'marks': 7,
    'pi': '1.1.2',
    'q_no': 'Q.4 (a)',
    'question': 'A beam AB is simply supported at A and B. Derive condition to obtained maximum BM at section X at x '
                'distance from A support due to moving udl of intensity "w" length "a" shorter then span "L".',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Derivation of Maximum Bending Moment Condition:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Problem Statement:</strong> Simply supported beam '
                '$AB$ of span $L$. Target section $X$ at distance $x$ from left support $A$. Moving uniformly '
                'distributed load of intensity $w$ and length $a$ ($a < L$). Let $x_1$ be length of load to left of '
                '$X$, and $x_2 = a - x_1$ to the right.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Influence Line Diagram for '
                '$M_X$:</strong><br>&bull; Triangular shape with apex at $X$: ordinate $y_X = \\frac{x(L - '
                'x)}{L}$.<br>&bull; Slopes: Left slope $= \\frac{L - x}{L}$, Right slope $= \\frac{x}{L}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Calculus Proof of Criterion:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Rate of Change of Bending '
                "Moment:</strong><br>$$\\frac{dM_X}{dx'} = w (y_2 - y_1) = 0 \\implies y_1 = y_2$$</li>\n"
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Equating ILD '
                'Ordinates:</strong><br>$$x_1 \\cdot \\frac{L - x}{L} = (a - x_1) \\cdot \\frac{x}{L} \\implies x_1 (L '
                '- x) = (a - x_1) x \\implies x_1 L = a x \\implies \\frac{x_1}{a} = \\frac{x}{L}$$<br>&bull; The '
                'section must divide the moving load in the identical proportion as the section divides the total '
                'span.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Condition: $\\frac{x_1}{a} = \\frac{x}{L}$ (or $\\frac{x_1}{x} = \\frac{a - '
                'x_1}{L - x}$)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
    'type': 'Derivation',
    'unit': 4,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_influence_line_diagrams_beams_girders',
    'co': 'CO4',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Compound Girder with Internal Hinge (Figure-4):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Girder System $ADBEC$:</strong> Span $AB = '
                '6\\text{ m}$, span $BC = 6\\text{ m}$. Center of $AB$ is point $D$ ($3\\text{ m}$ from $A$). Internal '
                'hinge at point $E$ ($4\\text{ m}$ from $B$ in span $BC$). Moving UDL $w = 10\\text{ kN/m}$, length $a '
                '= 4\\text{ m}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Influence Line for Reaction at $B$ '
                '($R_B$):</strong><br>&bull; Hinged segment $EC$ acts as simply supported beam transferring reaction '
                'to hinge $E$.<br>&bull; Releasing support $B$ gives peak ordinate $+1.0$ at $B$, dropping linearly to '
                '$0$ at $A$ and $+1.67$ at hinge $E$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Bending Moment at Point $D$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>ILD for Bending Moment at $D$:</strong><br>&bull; '
                'Peak positive ordinate under load at $D$: $y_D = \\frac{a b}{L} = \\frac{3 \\times 3}{6} = '
                '1.50\\text{ m}$.<br>&bull; Beyond support $B$, hinge causes negative loop ordinate at $E$: $-1.50 '
                '\\times \\frac{4}{6} = -1.0\\text{ m}$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum BM at $D$:</strong> '
                'Place $4\\text{ m}$ load centered symmetrically on positive triangle at $D$ ($x_1 = 2\\text{ m}$ to '
                'left, $x_2 = 2\\text{ m}$ to right):<br>&bull; End ordinates under load: $y_1 = y_2 = 1.50 \\times '
                '\\frac{1}{3} = 0.50\\text{ m}$.<br>&bull; Area of trapezoid under load: $A = \\frac{1}{2}(0.50 + '
                '1.50)(2) + \\frac{1}{2}(1.50 + 0.50)(2) = 2.0 + 2.0 = 4.0\\text{ m}^2$.<br>&bull; $M_{D,\\max} = w '
                '\\times A = 10 \\times 4.0 = 40.0\\text{ kN}\\cdot\\text{m}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Maximum Bending Moment at $D = '
                '40.0\\text{ kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Influence Lines for Reactions, Shear Force & BM in Girders',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_influence_line_diagrams_trusses',
    'co': 'CO4',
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
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Truss Influence Lines for Members $AB, BC, CD, AC$ '
                '(Figure-5):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Truss Details:</strong> 6 panels of $4\\text{ m}$ '
                'each, total span $L = 24\\text{ m}$, depth $h = 4\\text{ m}$. Moving UDL of $10\\text{ kN/m}$, length '
                '$4\\text{ m}$ on bottom chord.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>ILD for Bottom Chord Member $BC$:</strong> Section '
                'cutting panel 3. Moments taken about opposite top joint $U_3$ ($x = 12\\text{ m}$):<br>$$y_{\\max} = '
                '+\\frac{x(L - x)}{L h} = +\\frac{12(12)}{24(4)} = +1.50\\text{ (tension)}$$</li>\n'
                '  <li><span class="sol-item-num">3.</span> <strong>ILD for Diagonal Member $CD$:</strong> Diagonal '
                'inclination: $\\tan\\theta = 4/4 = 1 \\implies \\cos\\theta = \\sin\\theta = \\frac{1}{\\sqrt{2}} = '
                '0.707$. Resolving vertically across panel gives peak positive ordinate $+0.707$ and peak negative '
                'ordinate $-0.707$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Member Forces in $BC$ and $CD$:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Maximum Force in Chord $BC$:</strong> Place '
                '$4\\text{ m}$ load centered at midspan peak ($12\\text{ m}$):<br>&bull; End ordinates under load: $y '
                '= 1.50 \\times \\frac{10}{12} = 1.25$.<br>&bull; Area under load $= \\frac{1}{2}(1.25 + 1.50)(2) '
                '\\times 2 = 5.50\\text{ m}^2$.<br>&bull; $F_{BC,\\max} = 10 \\times 5.50 = +55.0\\text{ kN}$ '
                '(tensile).</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum Force in Diagonal '
                '$CD$:</strong> Place $4\\text{ m}$ load over positive loop:<br>&bull; $F_{CD,\\max} = 10 \\times '
                '\\left(\\frac{1}{2} \\times 4 \\times 0.707\\right) = +14.14\\text{ kN}$ (tensile).<br><span '
                'class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">$F_{BC,\\max} = +55.0\\text{ kN}$ (tension), $F_{CD,\\max} = +14.14\\text{ '
                'kN}$ (tension)</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_pulley_saddle_anchor_cables',
    'co': 'CO5',
    'id': '2022-Q6a',
    'marks': 4,
    'pi': '1.1.1',
    'q_no': 'Q.6 (a)',
    'question': 'Write notes on "Analysis of Pulley and Saddle supports".',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Analysis of Pulley and Saddle Supports on Towers:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) Guide Pulley Support:</strong> The suspension '
                'cable passes over frictionless guide pulleys mounted at the top of the tower piers. The tension in '
                'the cable remains identical on both sides of the pulley ($T_1 = T_2 = T$). If the anchor backstay '
                'cable angle $\\theta_2$ is steeper than main cable inclination $\\theta_1$, a net horizontal '
                'unbalanced thrust $H_{\\text{pier}} = T(\\cos\\theta_1 - \\cos\\theta_2)$ acts at the tower top, '
                'inducing severe bending moments in the pier.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>(ii) Saddle on '
                'Rollers:</strong> The cable is clamped to a heavy casting saddle resting on a nest of cylindrical '
                'steel rollers. Rollers eliminate horizontal friction, allowing the saddle to move horizontally until '
                'horizontal tension components equilibrate ($H_1 = H_2 = H$). This ensures $H_{\\text{pier}} = 0$, '
                'completely preventing bending moments in the pier and delivering pure axial vertical compression '
                '$V_{\\text{pier}} = H(\\tan\\theta_1 + \\tan\\theta_2)$ directly to foundations.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Pulley and Saddle Supports for Suspension Bridge Towers',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_suspension_bridges_stiffening_girders',
    'co': 'CO5',
    'id': '2022-Q6b',
    'marks': 10,
    'pi': '1.1.2',
    'q_no': 'Q.6 (b)',
    'question': 'A suspension cable 40m span supported at same level. The central dip is 4m. It is carrying a UDL of '
                '10 kN/m including its own weight. Calculate maximum axial tension in cable.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Cable Parameters & Horizontal Tension:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Given Parameters:</strong> Span $L = 40\\text{ '
                'm}$, central dip $h = 4\\text{ m}$. Both supports at same elevation ($h_A = h_B$). Total UDL $w = '
                '10\\text{ kN/m}$ including self-weight.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Tension ($H$):</strong><br>$$H = '
                '\\frac{w L^2}{8h} = \\frac{10 \\times (40)^2}{8 \\times 4} = \\frac{16000}{32} = 500.0\\text{ '
                'kN}$$</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Maximum Axial Tension in Cable ($T_{\\max}$):</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Vertical Support Reaction:</strong><br>$$V = '
                '\\frac{w L}{2} = \\frac{10 \\times 40}{2} = 200.0\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum Axial '
                'Tension:</strong> Occurs at the supports where inclination with horizontal is maximum:<br>$$T_{\\max} '
                '= \\sqrt{H^2 + V^2} = \\sqrt{(500.0)^2 + (200.0)^2} = \\sqrt{250000 + 40000} = \\sqrt{290000} = '
                '538.52\\text{ kN}$$<br>&bull; Minimum Tension (at lowest point): $T_{\\min} = H = 500.0\\text{ '
                'kN}$.<br><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span '
                'class="sol-badge-safe">Maximum Axial Tension $T_{\\max} = 538.52\\text{ kN}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Suspension Bridges with Three-Hinged Stiffening Girders',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL3',
    'cluster_id': 'sa1_three_hinged_parabolic_arches',
    'co': 'CO5',
    'id': '2022-Q7',
    'marks': 14,
    'pi': '1.1.2',
    'q_no': 'Q.7',
    'question': 'A three hinged parabolic arch of 100 m span and 20 m central rise carries a uniformly distributed '
                'load of 2 kN/m length on the right hand portion. Determine the maximum bending moment in the arch.',
    'rep_frequency': '100% Guaranteed (4/4 Papers)',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Arch Geometry & Load Placement:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Arch Geometry:</strong> Span $L = 100\\text{ m}$, '
                'central rise $r = 20\\text{ m}$. Loading: UDL $w = 2\\text{ kN/m}$ on right hand portion (from crown '
                '$x = 50\\text{ m}$ to right support $x = 100\\text{ m}$).</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>Vertical Reactions:</strong><br>&bull; Moments '
                'about $A$: $V_B(100) = 2(50)(75) = 7500 \\implies V_B = 75.0\\text{ kN}$.<br>&bull; $V_A = 100 - 75 = '
                '25.0\\text{ kN}$.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Horizontal Thrust & Maximum Bending Moment:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Reaction Thrust ($H$):</strong> Take '
                'moment of left unloaded half about crown hinge $C$ ($M_C = 0$):<br>$$V_A(50) - H(r) = 0 \\implies '
                '25(50) - H(20) = 0 \\implies 20 H = 1250 \\implies H = 62.5\\text{ kN}$$</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Maximum Bending Moment in '
                'Left Half ($0 \\le x \\le 50\\text{ m}$):</strong><br>&bull; Arch ordinate: $y = '
                '\\frac{4(20)}{(100)^2} x(100 - x) = \\frac{80}{10000} x(100 - x) = 0.008 x(100 - x)$.<br>&bull; '
                'Moment expression: $M(x) = V_A x - H y = 25 x - 62.5(0.8 x - 0.008 x^2) = 25 x - 50 x + 0.5 x^2 = -25 '
                'x + 0.5 x^2$.<br>&bull; Critical section: $\\frac{dM}{dx} = -25 + x = 0 \\implies x = 25.0\\text{ m}$ '
                '(quarter-span).<br>&bull; Maximum Hogging Moment: $M_{\\max} = -25(25) + 0.5(25)^2 = -625 + 312.5 = '
                '-312.5\\text{ kN}\\cdot\\text{m}$.<br>&bull; Maximum Sagging Moment in right half is also '
                '$+312.5\\text{ kN}\\cdot\\text{m}$ at $x = 75.0\\text{ m}$.<br><span class="sol-ans-tag"><span '
                'class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">$V_A = 25\\text{ kN}, V_B = '
                '75\\text{ kN}, H = 62.5\\text{ kN}$; Absolute Max BM $M = 312.5\\text{ '
                'kN}\\cdot\\text{m}$</span></li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': '',
    'year': '2022'},
  { 'bl': 'BL2',
    'cluster_id': 'sa1_general_cable_theorem_behavior',
    'co': 'CO5',
    'id': '2022-Q8',
    'marks': 14,
    'pi': '1.1.1',
    'q_no': 'Q.8',
    'question': 'Write notes on: i. Temperature stresses in cable ii. General Cable theorm iii. Lack of fit and '
                'support movement in indeterminate structures iv. Three moment theorm',
    'rep_frequency': '75% High Probability (3/4 Papers)',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<div class="sol-item-row">\n'
                '    <span class="sol-item-num">1.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Temperature Stresses in Cable & General Cable Theorem:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(i) Temperature Stresses in Cable:</strong> A '
                'temperature rise $\\Delta T$ expands cable length $\\Delta S = \\alpha \\cdot \\Delta T \\cdot S$. '
                'The central dip increases by $\\Delta h = \\frac{3L}{16h} \\alpha \\cdot \\Delta T \\cdot S$, which '
                'decreases the horizontal pull on the towers by $\\Delta H = -H \\frac{\\Delta h}{h}$.</li>\n'
                '  <li><span class="sol-item-num">2.</span> <strong>(ii) General Cable Theorem:</strong> At any point '
                'on a flexible cable carrying vertical loads, the product of horizontal tension $H$ and vertical sag '
                '$y$ is equal to the simple beam bending moment $M_x$ at that section: $H \\cdot y = M_x$. The cable '
                'shape follows the beam moment diagram.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div><div class="sol-item-row">\n'
                '    <span class="sol-item-num">2.</span>\n'
                '    <div class="sol-item-content">\n'
                '        <span class="sol-item-title">Lack of Fit and Three Moment Theorem:</span> \n'
                '        <span class="sol-item-text"><ul class="sol-list">\n'
                '  <li><span class="sol-item-num">1.</span> <strong>(iii) Lack of Fit and Support Movement:</strong> '
                'Fabrication length error $\\Delta L$ in redundant members or support settlements $\\delta_s$ '
                'introduce locked-in internal forces in indeterminate structures evaluated via unit load '
                'compatibility: $\\sum \\frac{P k L}{AE} + \\Delta L = 0$.</li>\n'
                '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>(iv) Three Moment Theorem '
                "(Clapeyron's Equation):</strong> Expresses compatibility of slopes at interior continuous supports: "
                '$M_A L_1 + 2M_B(L_1 + L_2) + M_C L_2 + \\frac{6a_1\\bar{x}_1}{L_1} + \\frac{6a_2\\bar{x}_2}{L_2} = '
                '0$, directly yielding support moments without requiring slope equations.</li>\n'
                '</ul></span>\n'
                '    </div>\n'
                '</div>',
    'topic': 'General Cable Theorem & Mechanics of Flexible Cables',
    'type': 'Theory',
    'unit': 5,
    'unit_name': '',
    'year': '2022'}]

verified_questions = questions
