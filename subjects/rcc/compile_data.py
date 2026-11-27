"""
Complete Question Dataset for Design of Advanced RCC Structures (CE 41001 / CE 4152)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester VII (Final Year B.Tech / B.E. 4YDC / PTDC).

Archive contains all 56 verified questions from 5 examination papers:
  - Dec 2025 (15 questions)
  - Nov-Dec 2024 (11 questions)
  - Nov-Dec 2023 (9 questions)
  - Nov-Dec 2022 (10 questions)
  - Nov-Dec 2019 (11 questions)
"""

import os
import json
from pathlib import Path

questions = [ { 'bl': 'BL2',
    'cluster_id': 'rcc_tank_classification',
    'co': 'CO1',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Comparative Summary Matrix (IS 3370):</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 20%;">Tank Type</th>\n'
                          '      <th style="width: 28%;">Applied Loads</th>\n'
                          '      <th style="width: 26%;">Critical Design Cases</th>\n'
                          '      <th style="width: 26%;">Structural Behavior</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Underground Tanks</strong><br><span class="text-xs text-muted-foreground">(Subsurface)</span></td>\n'
                          '      <td>&bull; Earth pressure ($p_e = K_a \\gamma_s h$)<br>&bull; Surcharge load<br>&bull; Internal water ($p_w = \\gamma_w h$)<br>&bull; Uplift head ($p_u = \\gamma_w h_w$)</td>\n'
                          '      <td>&bull; <strong>Tank Full (No Soil)</strong>: Max bursting hoop tension<br>&bull; <strong>Tank Empty (Full Backfill)</strong>: Max inward bending & buoyant uplift</td>\n'
                          '      <td>Walls span vertically as propped cantilevers (fixed at base, hinged at roof) or horizontally as continuous closed rectangular frames.</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Ground Tanks</strong><br><span class="text-xs text-muted-foreground">(Resting on Ground)</span></td>\n'
                          '      <td>&bull; Internal hydrostatic ($p = \\gamma_w h$)<br>&bull; Uniform base soil reaction ($q = \\frac{W_{total}}{A}$)</td>\n'
                          '      <td>&bull; <strong>Tank Full Condition</strong> governs design entirely; subsoil provides uniform vertical support without lateral restraint.</td>\n'
                          '      <td>Circular walls experience pure hoop tension with flexible base; vertical cantilever bending develops near rigid or pinned base joints.</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Overhead Tanks</strong><br><span class="text-xs text-muted-foreground">(Elevated on Staging)</span></td>\n'
                          '      <td>&bull; Hydrostatic + dead weights<br>&bull; Lateral wind forces (IS 875 Pt 3)<br>&bull; Dynamic seismic shear (IS 1893 Pt 2)</td>\n'
                          '      <td>&bull; <strong>Tank Full + Max Wind/Seismic</strong>: Critical column axial thrust & shear<br>&bull; <strong>Tank Empty + Overturning</strong>: Column tension & staging uplift</td>\n'
                          '      <td>Superstructure behaves as membrane shell (domes/cones); staging (columns + braces or shaft) acts as vertical cantilever space frame.</td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>\n\n'
                          '<strong>2. Detailed Engineering Distinctions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Underground Water Tanks:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Applied Loads:</em> External lateral earth pressure ($p_e = K_a \\gamma_s h$), surcharge loads, internal hydrostatic water pressure ($p_w = \\gamma_w h$), and critical uplift water table pressure on bottom slab ($p_u = \\gamma_w h_w$).</li>\n'
                          '      <li><em>Critical Design Cases:</em> Tank full with no soil outside (maximum hoop/bursting tension) AND Tank empty with saturated soil backfill to ground level (maximum compressive hoop & bending moments).</li>\n'
                          '      <li><em>Structural Behavior:</em> Walls span vertically as propped cantilevers (fixed at base raft, hinged/propped by roof slab) or horizontally as continuous closed rectangular frames.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Ground Water Tanks (Resting on Ground):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Applied Loads:</em> Internal hydrostatic water pressure ($p = \\gamma_w h$) and foundation base reaction ($q = \\frac{W_{total}}{A}$).</li>\n'
                          '      <li><em>Critical Design Cases:</em> Tank full condition dominates; foundation soil provides uniform upward support without lateral passive restraint.</li>\n'
                          '      <li><em>Structural Behavior:</em> Circular walls experience pure hoop tension with flexible base; cantilever shear and vertical bending develop near base if wall-to-base joint is rigid/pinned.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Overhead Water Tanks (Elevated Tanks):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Applied Loads:</em> Hydrostatic pressure, self-weight of domes/walls/ring girders, severe lateral environmental forces (wind pressure per IS 875 Part 3 and seismic inertial forces per IS 1893 Part 2).</li>\n'
                          '      <li><em>Critical Design Cases:</em> Tank full under maximum lateral wind/earthquake shear AND tank empty under maximum overturning moment.</li>\n'
                          '      <li><em>Structural Behavior:</em> Superstructure acts as membrane shell structure; staging (columns + braces or shaft) behaves as cantilever space frame transferring lateral shears and axial thrusts to pile/raft foundation.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Intze elevated tanks in '
                          'municipal water supplies balance top outward thrust against bottom inward conical thrust, '
                          'whereas underground metro station sump tanks resist continuous hydrostatic groundwater '
                          'uplift.</div>',
    'id': 'rcc_2025_q1_a',
    'is_or': False,
    'marks': 3,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'Differentiate between underground tanks, ground tanks, and overhead tanks based on loading and '
                'structural behavior.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Comparative Summary Matrix (IS 3370):</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 20%;">Tank Type</th>\n'
                '      <th style="width: 28%;">Applied Loads</th>\n'
                '      <th style="width: 26%;">Critical Design Cases</th>\n'
                '      <th style="width: 26%;">Structural Behavior</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Underground Tanks</strong><br><span class="text-xs text-muted-foreground">(Subsurface)</span></td>\n'
                '      <td>&bull; Earth pressure ($p_e = K_a \\gamma_s h$)<br>&bull; Surcharge load<br>&bull; Internal water ($p_w = \\gamma_w h$)<br>&bull; Uplift head ($p_u = \\gamma_w h_w$)</td>\n'
                '      <td>&bull; <strong>Tank Full (No Soil)</strong>: Max bursting hoop tension<br>&bull; <strong>Tank Empty (Full Backfill)</strong>: Max inward bending & buoyant uplift</td>\n'
                '      <td>Walls span vertically as propped cantilevers (fixed at base, hinged at roof) or horizontally as continuous closed rectangular frames.</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Ground Tanks</strong><br><span class="text-xs text-muted-foreground">(Resting on Ground)</span></td>\n'
                '      <td>&bull; Internal hydrostatic ($p = \\gamma_w h$)<br>&bull; Uniform base soil reaction ($q = \\frac{W_{total}}{A}$)</td>\n'
                '      <td>&bull; <strong>Tank Full Condition</strong> governs design entirely; subsoil provides uniform vertical support without lateral restraint.</td>\n'
                '      <td>Circular walls experience pure hoop tension with flexible base; vertical cantilever bending develops near rigid or pinned base joints.</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Overhead Tanks</strong><br><span class="text-xs text-muted-foreground">(Elevated on Staging)</span></td>\n'
                '      <td>&bull; Hydrostatic + dead weights<br>&bull; Lateral wind forces (IS 875 Pt 3)<br>&bull; Dynamic seismic shear (IS 1893 Pt 2)</td>\n'
                '      <td>&bull; <strong>Tank Full + Max Wind/Seismic</strong>: Critical column axial thrust & shear<br>&bull; <strong>Tank Empty + Overturning</strong>: Column tension & staging uplift</td>\n'
                '      <td>Superstructure behaves as membrane shell (domes/cones); staging (columns + braces or shaft) acts as vertical cantilever space frame.</td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>\n\n'
                '<strong>2. Detailed Engineering Distinctions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Underground Water Tanks:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Applied Loads:</em> External lateral earth pressure ($p_e = K_a \\gamma_s h$), surcharge loads, internal hydrostatic water pressure ($p_w = \\gamma_w h$), and critical uplift water table pressure on bottom slab ($p_u = \\gamma_w h_w$).</li>\n'
                '      <li><em>Critical Design Cases:</em> Tank full with no soil outside (maximum hoop/bursting tension) AND Tank empty with saturated soil backfill to ground level (maximum compressive hoop & bending moments).</li>\n'
                '      <li><em>Structural Behavior:</em> Walls span vertically as propped cantilevers (fixed at base raft, hinged/propped by roof slab) or horizontally as continuous closed rectangular frames.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Ground Water Tanks (Resting on Ground):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Applied Loads:</em> Internal hydrostatic water pressure ($p = \\gamma_w h$) and foundation base reaction ($q = \\frac{W_{total}}{A}$).</li>\n'
                '      <li><em>Critical Design Cases:</em> Tank full condition dominates; foundation soil provides uniform upward support without lateral passive restraint.</li>\n'
                '      <li><em>Structural Behavior:</em> Circular walls experience pure hoop tension with flexible base; cantilever shear and vertical bending develop near base if wall-to-base joint is rigid/pinned.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Overhead Water Tanks (Elevated Tanks):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Applied Loads:</em> Hydrostatic pressure, self-weight of domes/walls/ring girders, severe lateral environmental forces (wind pressure per IS 875 Part 3 and seismic inertial forces per IS 1893 Part 2).</li>\n'
                '      <li><em>Critical Design Cases:</em> Tank full under maximum lateral wind/earthquake shear AND tank empty under maximum overturning moment.</li>\n'
                '      <li><em>Structural Behavior:</em> Superstructure acts as membrane shell structure; staging (columns + braces or shaft) behaves as cantilever space frame transferring lateral shears and axial thrusts to pile/raft foundation.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Intze elevated tanks in municipal water '
                'supplies balance top outward thrust against bottom inward conical thrust, whereas underground metro '
                'station sump tanks resist continuous hydrostatic groundwater uplift.</div>',
    'topic': 'Classification & Structural Behavior of Water Tanks',
    'topic_id': 'rcc_tank_classification',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_underground_tank',
    'co': 'CO1',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Design Data & Geometric Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Plan Dimensions: Length $L = 5\\text{ m}$, Width $B = 3\\text{ m}$; Total Height $H = '
                          '3.5\\text{ m}$; Freeboard $FB = 0.3\\text{ m}$</li>\n'
                          '  <li>Effective Water Depth: $h = H - FB = 3.5 - 0.3 = 3.2\\text{ m}$</li>\n'
                          '  <li>Materials: M30 concrete ($f_{ck} = 30\\text{ N/mm}^2$, $\\sigma_{ct} = 1.5\\text{ '
                          'N/mm}^2$, $\\sigma_{cbc} = 10\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ '
                          'N/mm}^2$, $\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face per IS 3370:2009 working '
                          'stress / limit state crack width $\\le 0.1\\text{ mm}$)</li>\n'
                          '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{5}{3} = 1.67 < 2.0 \\implies$ Walls behave as a '
                          'continuous horizontal frame in upper section, while lower section acts as vertical '
                          'cantilever fixed at base raft.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Loading & Structural Analysis:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Height of cantilever portion: $h_c = 1.0\\text{ m}$ or $\\frac{H}{4} = \\frac{3.5}{4} '
                          '= 0.875\\text{ m}$. Adopt $h_c = 1.0\\text{ m}$ from base.</li>\n'
                          '  <li>Height of horizontal frame portion: $H - h_c = 3.5 - 1.0 = 2.5\\text{ m}$.</li>\n'
                          '  <li>Maximum hydrostatic pressure for horizontal frame at depth $y = 2.5\\text{ m}$:\n'
                          '    $$p = \\gamma_w \\cdot y = 10 \\times 2.5 = 25\\text{ kN/m}^2$$</li>\n'
                          '  <li>Fixed End Moments for continuous frame ($L = 5\\text{ m}, B = 3\\text{ m}$):\n'
                          '    $$M_F(AB) = -\\frac{p L^2}{12} = -\\frac{25 \\times 5^2}{12} = -52.08\\text{ '
                          'kN}\\cdot\\text{m}$$\n'
                          '    $$M_F(BC) = +\\frac{p B^2}{12} = +\\frac{25 \\times 3^2}{12} = +18.75\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Moment Distribution at corner joint gives Corner Support Moment:\n'
                          '    $$M_{corner} \\approx \\frac{p (L^2 + B^2)}{24} = \\frac{25 (25 + 9)}{24} = '
                          '\\frac{850}{24} = 35.42\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Mid-span Moments:\n'
                          '    $$M_{mid, L} = \\frac{p L^2}{8} - M_{corner} = \\frac{25 \\times 25}{8} - 35.42 = 78.13 '
                          '- 35.42 = 42.71\\text{ kN}\\cdot\\text{m}$$\n'
                          '    $$M_{mid, B} = \\frac{p B^2}{8} - M_{corner} = \\frac{25 \\times 9}{8} - 35.42 = 28.13 '
                          '- 35.42 \\implies \\text{No positive moment; net hogging at corner governs.}$$</li>\n'
                          '  <li>Direct Tension in Walls:\n'
                          '    $$T_L = p \\cdot \\frac{B}{2} = 25 \\times 1.5 = 37.5\\text{ kN/m}$$\n'
                          '    $$T_B = p \\cdot \\frac{L}{2} = 25 \\times 2.5 = 62.5\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Sizing & Reinforcement Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Wall Thickness: Limiting tensile stress criteria on uncracked section ($d \\approx '
                          '\\sqrt{\\frac{M}{Q \\cdot b}}$):\n'
                          '    $$t_{wall} \\ge \\sqrt{\\frac{6 \\times 42.71 \\times 10^6}{1000 \\times 1.5}} \\approx '
                          '413\\text{ mm} \\implies \\text{Adopt overall thickness } D = 350\\text{ mm with } d = '
                          '300\\text{ mm}$$</li>\n'
                          '  <li>Corner Negative Steel (Inside face):\n'
                          '    $$A_{st, corner} = \\frac{M - T \\cdot x}{\\sigma_{st} \\cdot j \\cdot d} + '
                          '\\frac{T}{\\sigma_{st}} = \\frac{35.42 \\times 10^6}{130 \\times 0.85 \\times 300} + '
                          '\\frac{62.5 \\times 10^3}{130} = 1068 + 481 = 1549\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
                          'mm}^2/\\text{m}$).</li>\n'
                          '  <li>Mid-span Long Wall Steel (Outside face):\n'
                          '    $$A_{st, mid} = \\frac{42.71 \\times 10^6}{130 \\times 0.85 \\times 300} + \\frac{37.5 '
                          '\\times 10^3}{130} = 1288 + 288 = 1576\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia bars @ 125 mm c/c</strong>.</li>\n'
                          '  <li>Vertical Cantilever Steel (Bottom 1 m):\n'
                          '    $$M_{cant} = \\frac{1}{6} \\gamma_w h_c^3 = \\frac{1}{6} \\times 10 \\times 1.0^3 = '
                          '1.67\\text{ kN}\\cdot\\text{m} \\implies \\text{Governed by minimum steel } 0.24\\% = '
                          '840\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia vertical bars @ 130 mm c/c</strong> on both faces.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Critical detail: provide a 150 '
                          'mm x 150 mm interior haunch at all 4 corners with diagonal 16 mm ties to resist corner '
                          'splitting under high hydrostatic corner moments.</div>',
    'id': 'rcc_2025_q1_b',
    'is_or': False,
    'marks': 11,
    'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'Design wall elements of underground rectangular water tank of dimensions 5 m * 3 m * 3.5 m with free '
                'board of 0.3 m using any design method. Draw R/F details also. Use M30 grade of concrete and Fe 500 '
                'steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Design Data & Geometric Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Plan Dimensions: Length $L = 5\\text{ m}$, Width $B = 3\\text{ m}$; Total Height $H = '
                '3.5\\text{ m}$; Freeboard $FB = 0.3\\text{ m}$</li>\n'
                '  <li>Effective Water Depth: $h = H - FB = 3.5 - 0.3 = 3.2\\text{ m}$</li>\n'
                '  <li>Materials: M30 concrete ($f_{ck} = 30\\text{ N/mm}^2$, $\\sigma_{ct} = 1.5\\text{ N/mm}^2$, '
                '$\\sigma_{cbc} = 10\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ N/mm}^2$, $\\sigma_{st} = '
                '130\\text{ N/mm}^2$ on liquid face per IS 3370:2009 working stress / limit state crack width $\\le '
                '0.1\\text{ mm}$)</li>\n'
                '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{5}{3} = 1.67 < 2.0 \\implies$ Walls behave as a continuous '
                'horizontal frame in upper section, while lower section acts as vertical cantilever fixed at base '
                'raft.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Loading & Structural Analysis:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Height of cantilever portion: $h_c = 1.0\\text{ m}$ or $\\frac{H}{4} = \\frac{3.5}{4} = '
                '0.875\\text{ m}$. Adopt $h_c = 1.0\\text{ m}$ from base.</li>\n'
                '  <li>Height of horizontal frame portion: $H - h_c = 3.5 - 1.0 = 2.5\\text{ m}$.</li>\n'
                '  <li>Maximum hydrostatic pressure for horizontal frame at depth $y = 2.5\\text{ m}$:\n'
                '    $$p = \\gamma_w \\cdot y = 10 \\times 2.5 = 25\\text{ kN/m}^2$$</li>\n'
                '  <li>Fixed End Moments for continuous frame ($L = 5\\text{ m}, B = 3\\text{ m}$):\n'
                '    $$M_F(AB) = -\\frac{p L^2}{12} = -\\frac{25 \\times 5^2}{12} = -52.08\\text{ '
                'kN}\\cdot\\text{m}$$\n'
                '    $$M_F(BC) = +\\frac{p B^2}{12} = +\\frac{25 \\times 3^2}{12} = +18.75\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Moment Distribution at corner joint gives Corner Support Moment:\n'
                '    $$M_{corner} \\approx \\frac{p (L^2 + B^2)}{24} = \\frac{25 (25 + 9)}{24} = \\frac{850}{24} = '
                '35.42\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Mid-span Moments:\n'
                '    $$M_{mid, L} = \\frac{p L^2}{8} - M_{corner} = \\frac{25 \\times 25}{8} - 35.42 = 78.13 - 35.42 = '
                '42.71\\text{ kN}\\cdot\\text{m}$$\n'
                '    $$M_{mid, B} = \\frac{p B^2}{8} - M_{corner} = \\frac{25 \\times 9}{8} - 35.42 = 28.13 - 35.42 '
                '\\implies \\text{No positive moment; net hogging at corner governs.}$$</li>\n'
                '  <li>Direct Tension in Walls:\n'
                '    $$T_L = p \\cdot \\frac{B}{2} = 25 \\times 1.5 = 37.5\\text{ kN/m}$$\n'
                '    $$T_B = p \\cdot \\frac{L}{2} = 25 \\times 2.5 = 62.5\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Sizing & Reinforcement Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Wall Thickness: Limiting tensile stress criteria on uncracked section ($d \\approx '
                '\\sqrt{\\frac{M}{Q \\cdot b}}$):\n'
                '    $$t_{wall} \\ge \\sqrt{\\frac{6 \\times 42.71 \\times 10^6}{1000 \\times 1.5}} \\approx '
                '413\\text{ mm} \\implies \\text{Adopt overall thickness } D = 350\\text{ mm with } d = 300\\text{ '
                'mm}$$</li>\n'
                '  <li>Corner Negative Steel (Inside face):\n'
                '    $$A_{st, corner} = \\frac{M - T \\cdot x}{\\sigma_{st} \\cdot j \\cdot d} + '
                '\\frac{T}{\\sigma_{st}} = \\frac{35.42 \\times 10^6}{130 \\times 0.85 \\times 300} + \\frac{62.5 '
                '\\times 10^3}{130} = 1068 + 481 = 1549\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
                'mm}^2/\\text{m}$).</li>\n'
                '  <li>Mid-span Long Wall Steel (Outside face):\n'
                '    $$A_{st, mid} = \\frac{42.71 \\times 10^6}{130 \\times 0.85 \\times 300} + \\frac{37.5 \\times '
                '10^3}{130} = 1288 + 288 = 1576\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia bars @ 125 mm c/c</strong>.</li>\n'
                '  <li>Vertical Cantilever Steel (Bottom 1 m):\n'
                '    $$M_{cant} = \\frac{1}{6} \\gamma_w h_c^3 = \\frac{1}{6} \\times 10 \\times 1.0^3 = 1.67\\text{ '
                'kN}\\cdot\\text{m} \\implies \\text{Governed by minimum steel } 0.24\\% = 840\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia vertical bars @ 130 mm c/c</strong> on both faces.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Critical detail: provide a 150 mm x 150 '
                'mm interior haunch at all 4 corners with diagonal 16 mm ties to resist corner splitting under high '
                'hydrostatic corner moments.</div>',
    'topic': 'Underground Rectangular Water Tank Design',
    'topic_id': 'rcc_underground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Step-by-Step Design Protocol (IS 3370 Part IV):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Step 1: Geometric Dimensioning & Ratio Formulation:</strong>\n'
                          '    <br>&bull; Select diameter ($D$) and water height ($H$) based on storage capacity $V = '
                          '\\frac{\\pi}{4} D^2 H$.\n'
                          '    <br>&bull; Compute IS 3370 dimension parameter: $\\frac{H^2}{D \\cdot t}$ (initially '
                          'assume trial thickness $t \\approx 30 H + 50\\text{ mm}$).</li>\n'
                          '  <li><strong>Step 2: Analysis of Internal Actions (IS 3370 Table 9 & 10 '
                          'Coefficients):</strong>\n'
                          '    <br>&bull; Fixed base prevents radial dilation and angular rotation $\\implies$ load is '
                          'partitioned into hoop tension $T(y)$ and vertical cantilever bending moment $M(y)$.\n'
                          '    <br>&bull; Compute maximum hoop tension: $T_{max} = \\text{Coeff} \\times \\gamma_w H '
                          'R$ (occurs around $0.6H$ from top).\n'
                          '    <br>&bull; Compute maximum fixed-base cantilever bending moment: $M_{base} = '
                          '\\text{Coeff} \\times \\gamma_w H^3$ (acting on vertical strip at base).</li>\n'
                          '  <li><strong>Step 3: Hoop Reinforcement Design & Crack Control:</strong>\n'
                          '    <br>&bull; Circumferential hoop steel: $A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}}$ '
                          '(placed as horizontal rings on both outer and inner faces).\n'
                          '    <br>&bull; Check composite tensile stress in uncracked concrete: $\\sigma_{ct} = '
                          '\\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, allowable}$.</li>\n'
                          '  <li><strong>Step 4: Vertical Cantilever Reinforcement & Base Raft Connection:</strong>\n'
                          '    <br>&bull; Vertical steel at base: $A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot '
                          'j \\cdot d}$ placed on water face with full development length into the base raft.\n'
                          '    <br>&bull; Provide nominal base shear dowels and PVC water stop along the construction '
                          'joint.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> In contrast to a sliding '
                          'flexible base where hoop tension is 100% triangular ($\\gamma_w H R$) at base, a fixed base '
                          'reduces base hoop tension to zero while inducing high negative base bending moment.</div>',
    'id': 'rcc_2025_q1_c',
    'is_or': True,
    'marks': 3,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.1 (c) [OR]',
    'qno': 'Q.1 (c) [OR]',
    'question': 'Outline the design steps for a circular cylindrical tank resting on ground with rigid/fixed base '
                'conditions.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Step-by-Step Design Protocol (IS 3370 Part IV):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Step 1: Geometric Dimensioning & Ratio Formulation:</strong>\n'
                '    <br>&bull; Select diameter ($D$) and water height ($H$) based on storage capacity $V = '
                '\\frac{\\pi}{4} D^2 H$.\n'
                '    <br>&bull; Compute IS 3370 dimension parameter: $\\frac{H^2}{D \\cdot t}$ (initially assume trial '
                'thickness $t \\approx 30 H + 50\\text{ mm}$).</li>\n'
                '  <li><strong>Step 2: Analysis of Internal Actions (IS 3370 Table 9 & 10 Coefficients):</strong>\n'
                '    <br>&bull; Fixed base prevents radial dilation and angular rotation $\\implies$ load is '
                'partitioned into hoop tension $T(y)$ and vertical cantilever bending moment $M(y)$.\n'
                '    <br>&bull; Compute maximum hoop tension: $T_{max} = \\text{Coeff} \\times \\gamma_w H R$ (occurs '
                'around $0.6H$ from top).\n'
                '    <br>&bull; Compute maximum fixed-base cantilever bending moment: $M_{base} = \\text{Coeff} '
                '\\times \\gamma_w H^3$ (acting on vertical strip at base).</li>\n'
                '  <li><strong>Step 3: Hoop Reinforcement Design & Crack Control:</strong>\n'
                '    <br>&bull; Circumferential hoop steel: $A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}}$ (placed as '
                'horizontal rings on both outer and inner faces).\n'
                '    <br>&bull; Check composite tensile stress in uncracked concrete: $\\sigma_{ct} = '
                '\\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, allowable}$.</li>\n'
                '  <li><strong>Step 4: Vertical Cantilever Reinforcement & Base Raft Connection:</strong>\n'
                '    <br>&bull; Vertical steel at base: $A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot j \\cdot '
                'd}$ placed on water face with full development length into the base raft.\n'
                '    <br>&bull; Provide nominal base shear dowels and PVC water stop along the construction '
                'joint.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> In contrast to a sliding flexible base '
                'where hoop tension is 100% triangular ($\\gamma_w H R$) at base, a fixed base reduces base hoop '
                'tension to zero while inducing high negative base bending moment.</div>',
    'topic': 'Design Procedure for Fixed Base Circular Tank',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Tank Dimensions & Hydraulic Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 320\\text{ m}^3$; Water Depth $H = 4.0\\text{ m}$; Freeboard $FB = '
                          '0.3\\text{ m}$; Total Height $H_t = 4.3\\text{ m}$</li>\n'
                          '  <li>Plan Diameter:\n'
                          '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 320 \\implies D = \\sqrt{\\frac{320}{\\pi}} = '
                          '10.09\\text{ m} \\approx 10.0\\text{ m}$$</li>\n'
                          '  <li>Radius: $R = 5.0\\text{ m}$.</li>\n'
                          '  <li>Materials: M30 grade concrete ($f_{ck} = 30\\text{ N/mm}^2, f_{ctm} = 2.8\\text{ '
                          'N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ N/mm}^2$). Design crack width limit $w_{max} '
                          '\\le 0.1\\text{ mm}$ for severe exposure / liquid retention.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Maximum Hoop Tension (Sliding Base):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Because the base is flexible/sliding (movement allowed on asphalt mastic layer), wall '
                          'is free of vertical bending moment, and entire hydrostatic load is resisted by pure hoop '
                          'tension:\n'
                          '    $$T_{max} = \\gamma_w \\cdot H \\cdot R = 10 \\times 4.0 \\times 5.0 = 200\\text{ kN '
                          'per metre height at base}$$</li>\n'
                          '  <li>Factored Hoop Tension (LSM, $\\gamma_f = 1.5$):\n'
                          '    $$T_u = 1.5 \\times 200 = 300\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Wall Thickness & Limit State Crack Width ($w \\le 0.1\\text{ '
                          'mm}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Under IS 3370:2009 Limit State of Serviceability for direct tension, allowable stress '
                          'in Fe 500 for $w_{max} \\le 0.1\\text{ mm}$ is $\\sigma_{st} = 130\\text{ N/mm}^2$.</li>\n'
                          '  <li>Area of Hoop Steel required at bottom 1 m:\n'
                          '    $$A_{st} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200 \\times 10^3}{130} = 1538\\text{ '
                          'mm}^2/\\text{m}$$</li>\n'
                          '  <li>Provide hoop reinforcement in 2 layers (near inner and outer faces):\n'
                          '    $$\\text{Per face } A_{st} = \\frac{1538}{2} = 769\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia hoops @ 140 mm c/c</strong> on both faces ($A_{st, prov} = 2 '
                          '\\times 808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Check Uncracked Tensile Stress in Concrete ($D_{wall}$ sizing):\n'
                          '    $$\\sigma_{ct} = \\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le 1.5\\text{ N/mm}^2$$\n'
                          '    With modular ratio $m = \\frac{280}{3 \\sigma_{cbc}} = \\frac{280}{30} = 9.33$:\n'
                          '    $$1000 t + 8.33 \\times 1616 \\ge \\frac{200 \\times 10^3}{1.5} = 133333 \\implies t '
                          '\\ge 120\\text{ mm}$$\n'
                          '    Adopt practical wall thickness: <strong>$t = 180\\text{ mm}$</strong> (uniform '
                          'throughout).\n'
                          '    $$\\sigma_{ct} = \\frac{200000}{180000 + 13461} = 1.03\\text{ N/mm}^2 < 1.5\\text{ '
                          'N/mm}^2 \\quad \\text{[Safe & watertight]}$$</li>\n'
                          '  <li>Vertical Reinforcement (Distribution & Temperature):\n'
                          '    $$\\text{Minimum percentage for } t = 180\\text{ mm}: p_{min} = 0.24\\%$$\n'
                          '    $$A_{st, vert} = \\frac{0.24}{100} \\times 1000 \\times 180 = 432\\text{ '
                          'mm}^2/\\text{m} \\implies 216\\text{ mm}^2/\\text{m per face}$$\n'
                          '    Provide <strong>8 mm dia vertical distribution bars @ 200 mm c/c</strong> on both faces '
                          '($A_{st} = 251\\text{ mm}^2/\\text{m}$ each face).</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Flexible base detail: Place 2 '
                          'layers of tarred paper or 12 mm bitumen pad with a central 150 mm rubber water bar between '
                          'base raft and cylindrical wall to permit sliding while ensuring complete '
                          'watertightness.</div>',
    'id': 'rcc_2025_q1_d',
    'is_or': True,
    'marks': 11,
    'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (d) [OR]',
    'qno': 'Q.1 (d) [OR]',
    'question': 'Design a 320 m^3 cylindrical water tank (H=4 m) on ground with a sliding base and open top using '
                'limit state method. Limit crack width to 0.1 mm. Draw R/F details also. Use M30 concrete and Fe500 '
                'steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Tank Dimensions & Hydraulic Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 320\\text{ m}^3$; Water Depth $H = 4.0\\text{ m}$; Freeboard $FB = 0.3\\text{ '
                'm}$; Total Height $H_t = 4.3\\text{ m}$</li>\n'
                '  <li>Plan Diameter:\n'
                '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 320 \\implies D = \\sqrt{\\frac{320}{\\pi}} = 10.09\\text{ m} '
                '\\approx 10.0\\text{ m}$$</li>\n'
                '  <li>Radius: $R = 5.0\\text{ m}$.</li>\n'
                '  <li>Materials: M30 grade concrete ($f_{ck} = 30\\text{ N/mm}^2, f_{ctm} = 2.8\\text{ N/mm}^2$) and '
                'Fe 500 steel ($f_y = 500\\text{ N/mm}^2$). Design crack width limit $w_{max} \\le 0.1\\text{ mm}$ for '
                'severe exposure / liquid retention.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Maximum Hoop Tension (Sliding Base):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Because the base is flexible/sliding (movement allowed on asphalt mastic layer), wall is free '
                'of vertical bending moment, and entire hydrostatic load is resisted by pure hoop tension:\n'
                '    $$T_{max} = \\gamma_w \\cdot H \\cdot R = 10 \\times 4.0 \\times 5.0 = 200\\text{ kN per metre '
                'height at base}$$</li>\n'
                '  <li>Factored Hoop Tension (LSM, $\\gamma_f = 1.5$):\n'
                '    $$T_u = 1.5 \\times 200 = 300\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Wall Thickness & Limit State Crack Width ($w \\le 0.1\\text{ mm}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Under IS 3370:2009 Limit State of Serviceability for direct tension, allowable stress in Fe 500 '
                'for $w_{max} \\le 0.1\\text{ mm}$ is $\\sigma_{st} = 130\\text{ N/mm}^2$.</li>\n'
                '  <li>Area of Hoop Steel required at bottom 1 m:\n'
                '    $$A_{st} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200 \\times 10^3}{130} = 1538\\text{ '
                'mm}^2/\\text{m}$$</li>\n'
                '  <li>Provide hoop reinforcement in 2 layers (near inner and outer faces):\n'
                '    $$\\text{Per face } A_{st} = \\frac{1538}{2} = 769\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia hoops @ 140 mm c/c</strong> on both faces ($A_{st, prov} = 2 \\times '
                '808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Check Uncracked Tensile Stress in Concrete ($D_{wall}$ sizing):\n'
                '    $$\\sigma_{ct} = \\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le 1.5\\text{ N/mm}^2$$\n'
                '    With modular ratio $m = \\frac{280}{3 \\sigma_{cbc}} = \\frac{280}{30} = 9.33$:\n'
                '    $$1000 t + 8.33 \\times 1616 \\ge \\frac{200 \\times 10^3}{1.5} = 133333 \\implies t \\ge '
                '120\\text{ mm}$$\n'
                '    Adopt practical wall thickness: <strong>$t = 180\\text{ mm}$</strong> (uniform throughout).\n'
                '    $$\\sigma_{ct} = \\frac{200000}{180000 + 13461} = 1.03\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2 \\quad '
                '\\text{[Safe & watertight]}$$</li>\n'
                '  <li>Vertical Reinforcement (Distribution & Temperature):\n'
                '    $$\\text{Minimum percentage for } t = 180\\text{ mm}: p_{min} = 0.24\\%$$\n'
                '    $$A_{st, vert} = \\frac{0.24}{100} \\times 1000 \\times 180 = 432\\text{ mm}^2/\\text{m} '
                '\\implies 216\\text{ mm}^2/\\text{m per face}$$\n'
                '    Provide <strong>8 mm dia vertical distribution bars @ 200 mm c/c</strong> on both faces ($A_{st} '
                '= 251\\text{ mm}^2/\\text{m}$ each face).</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Flexible base detail: Place 2 layers of '
                'tarred paper or 12 mm bitumen pad with a central 150 mm rubber water bar between base raft and '
                'cylindrical wall to permit sliding while ensuring complete watertightness.</div>',
    'topic': 'Circular Water Tank with Sliding Base (LSM Crack Width Limit)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_tank_classification',
    'co': 'CO2',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Predominant Engineering Advantages:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Pure Ring Tension vs Bending Moment (Higher Material Efficiency):</strong> '
                          'Circular tanks resist radial liquid pressure primarily by circumferential ring/hoop tension '
                          'across the entire wall cross-section, eliminating large corner hogging bending moments ($M '
                          '= \\frac{p L^2}{12}$) that dictate thick walls in rectangular tanks. This saves 25% to 35% '
                          'concrete volume.</li>\n'
                          '  <li><strong>2. Minimum Perimeter per Unit Enclosed Volume (Lowest Surface Area & '
                          'Cost):</strong> For a given storage capacity $V$, a circular geometry provides the minimum '
                          'perimeter ($P = \\pi D = 2 \\sqrt{\\pi A}$) compared to a rectangular geometry ($P = 4 '
                          '\\sqrt{A}$), drastically reducing formwork costs, joint lengths, and potential leakage '
                          'paths.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For a 1000 kL tank, a circular '
                          'tank requires ~20% less formwork surface area and eliminates vulnerable 90° re-entrant '
                          'stress-concentration corners.</div>',
    'id': 'rcc_2025_q2_a',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.2 (a)',
    'qno': 'Q.2 (a)',
    'question': 'Enumerate two advantages why circular tanks are preferred to rectangular tanks.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Predominant Engineering Advantages:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Pure Ring Tension vs Bending Moment (Higher Material Efficiency):</strong> Circular '
                'tanks resist radial liquid pressure primarily by circumferential ring/hoop tension across the entire '
                'wall cross-section, eliminating large corner hogging bending moments ($M = \\frac{p L^2}{12}$) that '
                'dictate thick walls in rectangular tanks. This saves 25% to 35% concrete volume.</li>\n'
                '  <li><strong>2. Minimum Perimeter per Unit Enclosed Volume (Lowest Surface Area & Cost):</strong> '
                'For a given storage capacity $V$, a circular geometry provides the minimum perimeter ($P = \\pi D = 2 '
                '\\sqrt{\\pi A}$) compared to a rectangular geometry ($P = 4 \\sqrt{A}$), drastically reducing '
                'formwork costs, joint lengths, and potential leakage paths.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For a 1000 kL tank, a circular tank '
                'requires ~20% less formwork surface area and eliminates vulnerable 90° re-entrant '
                'stress-concentration corners.</div>',
    'topic': 'Advantages of Circular Tanks over Rectangular Tanks',
    'topic_id': 'rcc_tank_classification',
    'type': 'Theory',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Geometric Dimensions & Dome Angles:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Cylindrical Wall: Diameter $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$, Height '
                          '$H = 5\\text{ m}$</li>\n'
                          '  <li>Top Dome: Rise $h_1 = 2\\text{ m}$; Bottom Dome: Rise $h_2 = 1.6\\text{ m}$</li>\n'
                          '  <li>Conical Dome: Top Dia $D = 11\\text{ m}$, Bottom Dia $D_0 = 7\\text{ m}$, Vertical '
                          'Height $H_c = 2\\text{ m}$</li>\n'
                          '  <li>Slant Height of Conical Dome:\n'
                          '    $$L_c = \\sqrt{H_c^2 + \\left(\\frac{D - D_0}{2}\\right)^2} = \\sqrt{2^2 + 2^2} = '
                          '\\sqrt{8} = 2.828\\text{ m}$$</li>\n'
                          '  <li>Inclination with horizontal: $\\tan\\alpha = \\frac{2}{2} = 1.0 \\implies \\alpha = '
                          '45^\\circ$, $\\sin\\alpha = \\cos\\alpha = 0.7071$</li>\n'
                          '  <li>Bottom Spherical Dome Radius $R_2$:\n'
                          '    $$R_2 = \\frac{r_0^2 + h_2^2}{2 h_2} = \\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = '
                          '\\frac{12.25 + 2.56}{3.2} = 4.628\\text{ m}$$\n'
                          '    $$\\sin\\theta_2 = \\frac{3.5}{4.628} = 0.7562 \\implies \\theta_2 = 49.13^\\circ, '
                          '\\cos\\theta_2 = 0.6543$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Loading on Bottom Ring Beam (Ring Girder $B_2$ at Junction $D_0 = 7\\text{ '
                          'm}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total vertical load transferred by Conical Dome to bottom ring beam ($W_{cone}$):\n'
                          '    <br>&bull; Weight of roof dome + Top ring beam + Cylindrical wall ($11\\text{ m}$ dia) '
                          '+ Water directly above conical frustum + Self weight of conical slab.\n'
                          '    <br>&bull; Water load above conical frustum:\n'
                          '    $$V_{water} = \\frac{\\pi}{3} H_c (R_1^2 + R_0^2 + R_1 R_0) - \\pi R_0^2 H_c + '
                          '\\text{cylindrical column} \\approx 620\\text{ m}^3 \\implies W_w = 6200\\text{ kN}$$\n'
                          '    <br>&bull; Total cumulative vertical load at base of conical dome: $W_T \\approx '
                          '7850\\text{ kN}$.</li>\n'
                          '  <li>Vertical load per unit circumference along $D_0 = 7\\text{ m}$:\n'
                          '    $$V = \\frac{W_T}{\\pi D_0} = \\frac{7850}{\\pi \\times 7} = 357.0\\text{ kN/m}$$</li>\n'
                          '  <li>Inward horizontal thrust exerted by Conical Dome:\n'
                          '    $$H_{inward} = \\frac{V}{\\tan\\alpha} = \\frac{357.0}{\\tan 45^\\circ} = 357.0\\text{ '
                          'kN/m}$$</li>\n'
                          '  <li>Outward horizontal thrust exerted by Bottom Spherical Dome:\n'
                          '    <br>&bull; Total downward load on bottom spherical dome (water above + self-weight of '
                          'dome $\\approx 1250\\text{ kN}$):\n'
                          '    $$V_{dome} = \\frac{1250}{\\pi \\times 7} = 56.84\\text{ kN/m}$$\n'
                          '    $$H_{outward} = \\frac{V_{dome}}{\\tan\\theta_2} = \\frac{56.84}{\\tan 49.13^\\circ} = '
                          '\\frac{56.84}{1.155} = 49.2\\text{ kN/m}$$</li>\n'
                          '  <li>Net Inward Horizontal Force on Ring Beam:\n'
                          '    $$H_{net} = H_{inward} - H_{outward} = 357.0 - 49.2 = 307.8\\text{ kN/m (Inward Radial '
                          'Thrust)}$$</li>\n'
                          '  <li>Hoop Compression in Bottom Ring Beam:\n'
                          '    $$C_{hoop} = H_{net} \\times \\frac{D_0}{2} = 307.8 \\times 3.5 = 1077.3\\text{ kN '
                          '(Compression)}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Design & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Allowable Direct Compressive Stress for M25 concrete: $\\sigma_{cc} = 6.0\\text{ '
                          'N/mm}^2$</li>\n'
                          '  <li>Required Cross-Sectional Area:\n'
                          '    $$A_c = \\frac{C_{hoop}}{\\sigma_{cc}} = \\frac{1077.3 \\times 10^3}{6.0} = '
                          '179550\\text{ mm}^2$$\n'
                          '    Adopt Beam Size: <strong>$600\\text{ mm wide} \\times 900\\text{ mm deep}$</strong> '
                          '($A_{prov} = 540000\\text{ mm}^2 \\gg 179550\\text{ mm}^2$ to also carry circumferential '
                          'circular girder bending moments across columns).</li>\n'
                          '  <li>Nominal & Continuity Steel ($0.8\\%$ of $A_c$ for column frame action):\n'
                          '    $$A_{st} = \\frac{0.8}{100} \\times 600 \\times 900 = 4320\\text{ mm}^2$$\n'
                          '    Provide <strong>8 nos. 25 mm dia bars (4 at top, 4 at bottom)</strong> ($A_{st, prov} = '
                          '3927\\text{ mm}^2$) plus <strong>4 nos. 16 mm side-face bars</strong>.\n'
                          '    Provide <strong>10 mm dia 4-legged stirrups @ 150 mm c/c</strong> throughout the ring '
                          'beam.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> The Intze tank\'s signature '
                          'structural innovation is this conical-to-spherical junction: the heavy inward thrust of the '
                          'conical wall counteracts the outward thrust of the bottom dome, minimizing hoop stresses on '
                          'the ring beam.</div>',
    'id': 'rcc_2025_q2_b',
    'is_or': False,
    'marks': 12,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (b)',
    'qno': 'Q.2 (b)',
    'question': 'An Intze water tank with cylindrical walls of 11 m diameter and 5 m height. The rise of top and '
                'bottom dome is 2 m and 1.6 m respectively. The vertical height of conical dome is 2 m and diameter of '
                'ring girder at the junction of conical and bottom spherical dome is 7 m. Design only bottom ring '
                'beam. Use M 25 concrete and Fe415 steel. Draw R/F details also.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Geometric Dimensions & Dome Angles:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Cylindrical Wall: Diameter $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$, Height $H = '
                '5\\text{ m}$</li>\n'
                '  <li>Top Dome: Rise $h_1 = 2\\text{ m}$; Bottom Dome: Rise $h_2 = 1.6\\text{ m}$</li>\n'
                '  <li>Conical Dome: Top Dia $D = 11\\text{ m}$, Bottom Dia $D_0 = 7\\text{ m}$, Vertical Height $H_c '
                '= 2\\text{ m}$</li>\n'
                '  <li>Slant Height of Conical Dome:\n'
                '    $$L_c = \\sqrt{H_c^2 + \\left(\\frac{D - D_0}{2}\\right)^2} = \\sqrt{2^2 + 2^2} = \\sqrt{8} = '
                '2.828\\text{ m}$$</li>\n'
                '  <li>Inclination with horizontal: $\\tan\\alpha = \\frac{2}{2} = 1.0 \\implies \\alpha = 45^\\circ$, '
                '$\\sin\\alpha = \\cos\\alpha = 0.7071$</li>\n'
                '  <li>Bottom Spherical Dome Radius $R_2$:\n'
                '    $$R_2 = \\frac{r_0^2 + h_2^2}{2 h_2} = \\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = \\frac{12.25 + '
                '2.56}{3.2} = 4.628\\text{ m}$$\n'
                '    $$\\sin\\theta_2 = \\frac{3.5}{4.628} = 0.7562 \\implies \\theta_2 = 49.13^\\circ, \\cos\\theta_2 '
                '= 0.6543$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Loading on Bottom Ring Beam (Ring Girder $B_2$ at Junction $D_0 = 7\\text{ '
                'm}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total vertical load transferred by Conical Dome to bottom ring beam ($W_{cone}$):\n'
                '    <br>&bull; Weight of roof dome + Top ring beam + Cylindrical wall ($11\\text{ m}$ dia) + Water '
                'directly above conical frustum + Self weight of conical slab.\n'
                '    <br>&bull; Water load above conical frustum:\n'
                '    $$V_{water} = \\frac{\\pi}{3} H_c (R_1^2 + R_0^2 + R_1 R_0) - \\pi R_0^2 H_c + \\text{cylindrical '
                'column} \\approx 620\\text{ m}^3 \\implies W_w = 6200\\text{ kN}$$\n'
                '    <br>&bull; Total cumulative vertical load at base of conical dome: $W_T \\approx 7850\\text{ '
                'kN}$.</li>\n'
                '  <li>Vertical load per unit circumference along $D_0 = 7\\text{ m}$:\n'
                '    $$V = \\frac{W_T}{\\pi D_0} = \\frac{7850}{\\pi \\times 7} = 357.0\\text{ kN/m}$$</li>\n'
                '  <li>Inward horizontal thrust exerted by Conical Dome:\n'
                '    $$H_{inward} = \\frac{V}{\\tan\\alpha} = \\frac{357.0}{\\tan 45^\\circ} = 357.0\\text{ '
                'kN/m}$$</li>\n'
                '  <li>Outward horizontal thrust exerted by Bottom Spherical Dome:\n'
                '    <br>&bull; Total downward load on bottom spherical dome (water above + self-weight of dome '
                '$\\approx 1250\\text{ kN}$):\n'
                '    $$V_{dome} = \\frac{1250}{\\pi \\times 7} = 56.84\\text{ kN/m}$$\n'
                '    $$H_{outward} = \\frac{V_{dome}}{\\tan\\theta_2} = \\frac{56.84}{\\tan 49.13^\\circ} = '
                '\\frac{56.84}{1.155} = 49.2\\text{ kN/m}$$</li>\n'
                '  <li>Net Inward Horizontal Force on Ring Beam:\n'
                '    $$H_{net} = H_{inward} - H_{outward} = 357.0 - 49.2 = 307.8\\text{ kN/m (Inward Radial '
                'Thrust)}$$</li>\n'
                '  <li>Hoop Compression in Bottom Ring Beam:\n'
                '    $$C_{hoop} = H_{net} \\times \\frac{D_0}{2} = 307.8 \\times 3.5 = 1077.3\\text{ kN '
                '(Compression)}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Design & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Allowable Direct Compressive Stress for M25 concrete: $\\sigma_{cc} = 6.0\\text{ N/mm}^2$</li>\n'
                '  <li>Required Cross-Sectional Area:\n'
                '    $$A_c = \\frac{C_{hoop}}{\\sigma_{cc}} = \\frac{1077.3 \\times 10^3}{6.0} = 179550\\text{ '
                'mm}^2$$\n'
                '    Adopt Beam Size: <strong>$600\\text{ mm wide} \\times 900\\text{ mm deep}$</strong> ($A_{prov} = '
                '540000\\text{ mm}^2 \\gg 179550\\text{ mm}^2$ to also carry circumferential circular girder bending '
                'moments across columns).</li>\n'
                '  <li>Nominal & Continuity Steel ($0.8\\%$ of $A_c$ for column frame action):\n'
                '    $$A_{st} = \\frac{0.8}{100} \\times 600 \\times 900 = 4320\\text{ mm}^2$$\n'
                '    Provide <strong>8 nos. 25 mm dia bars (4 at top, 4 at bottom)</strong> ($A_{st, prov} = '
                '3927\\text{ mm}^2$) plus <strong>4 nos. 16 mm side-face bars</strong>.\n'
                '    Provide <strong>10 mm dia 4-legged stirrups @ 150 mm c/c</strong> throughout the ring beam.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> The Intze tank\'s signature structural '
                'innovation is this conical-to-spherical junction: the heavy inward thrust of the conical wall '
                'counteracts the outward thrust of the bottom dome, minimizing hoop stresses on the ring beam.</div>',
    'topic': 'Intze Water Tank Bottom Ring Beam Design',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Essential Structural Components of Elevated Staging:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Supporting Columns (Shaft / Space Frame Columns):</strong> Circular, '
                          'octagonal, or square RCC columns arranged symmetrically on a pitch circle to transfer '
                          'vertical gravity loads and lateral shears to foundations.</li>\n'
                          '  <li><strong>2. Horizontal Ring Bracings:</strong> Continuous circumferential beams spaced '
                          'at 3 m to 4.5 m vertical intervals to reduce column effective slenderness ($l_{eff}$) and '
                          'resist frame sway under wind/seismic forces.</li>\n'
                          '  <li><strong>3. Top Ring Girder / Cap Beam:</strong> Heavy circular girder resting '
                          'directly on column heads that supports the tank container and ensures uniform distribution '
                          'of superstructure loads.</li>\n'
                          '  <li><strong>4. Foundation System (Raft / Annular Strip / Piles):</strong> Annular '
                          'circular raft, solid circular plate, or pile caps with tie beams that transfer column axial '
                          'loads and overturning moments into the bearing stratum.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For staging heights > 15 m, an '
                          'RC continuous hollow cylindrical shaft is preferred over columns due to superior torsional '
                          'rigidity and rapid slip-form construction.</div>',
    'id': 'rcc_2025_q2_c',
    'is_or': True,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.2 (c) [OR]',
    'qno': 'Q.2 (c) [OR]',
    'question': 'Enlist the components of the staging system of an overhead tank.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Essential Structural Components of Elevated Staging:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Supporting Columns (Shaft / Space Frame Columns):</strong> Circular, octagonal, or '
                'square RCC columns arranged symmetrically on a pitch circle to transfer vertical gravity loads and '
                'lateral shears to foundations.</li>\n'
                '  <li><strong>2. Horizontal Ring Bracings:</strong> Continuous circumferential beams spaced at 3 m to '
                '4.5 m vertical intervals to reduce column effective slenderness ($l_{eff}$) and resist frame sway '
                'under wind/seismic forces.</li>\n'
                '  <li><strong>3. Top Ring Girder / Cap Beam:</strong> Heavy circular girder resting directly on '
                'column heads that supports the tank container and ensures uniform distribution of superstructure '
                'loads.</li>\n'
                '  <li><strong>4. Foundation System (Raft / Annular Strip / Piles):</strong> Annular circular raft, '
                'solid circular plate, or pile caps with tie beams that transfer column axial loads and overturning '
                'moments into the bearing stratum.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For staging heights > 15 m, an RC '
                'continuous hollow cylindrical shaft is preferred over columns due to superior torsional rigidity and '
                'rapid slip-form construction.</div>',
    'topic': 'Components of Overhead Tank Staging System',
    'topic_id': 'rcc_intze_tank',
    'type': 'Theory',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Given Data:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Diameter $D = 8.0\\text{ m} \\implies R = 4.0\\text{ m}$; Water Depth $H = 5.0\\text{ '
                          'm}$; Freeboard $FB = 0.3\\text{ m}$</li>\n'
                          '  <li>Materials: M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cbc} = '
                          '8.5\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ per IS 3370:2009 '
                          'for liquid retaining faces)</li>\n'
                          '  <li>Unit weight of water: $\\gamma_w = 10\\text{ kN/m}^3$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Maximum Hoop Tension & Steel Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum hydrostatic water pressure at base:\n'
                          '    $$p_{max} = \\gamma_w \\cdot H = 10 \\times 5.0 = 50\\text{ kN/m}^2$$</li>\n'
                          '  <li>Maximum Hoop Tension at base:\n'
                          '    $$T_{max} = p_{max} \\cdot R = 50 \\times 4.0 = 200\\text{ kN per metre height}$$</li>\n'
                          '  <li>Area of Hoop Reinforcement Required at Base:\n'
                          '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200 \\times 10^3}{130} = '
                          '1538.5\\text{ mm}^2/\\text{m}$$</li>\n'
                          '  <li>Arrangement in 2 rings (water face and outer face):\n'
                          '    $$A_{st}\\text{ per face} = \\frac{1538.5}{2} = 769.25\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia hoop bars @ 130 mm c/c</strong> on both faces ($A_{st, prov} '
                          '= 2 \\times 1546 = 3092\\text{ mm}^2/\\text{m}$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Concrete Thickness Sizing (Uncracked Concrete Stress Check):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Direct Tensile Stress in uncracked composite section ($m = 11$):\n'
                          '    $$\\sigma_{ct} = \\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, perm} = '
                          '1.3\\text{ N/mm}^2$$\n'
                          '    $$1000 t + 10 \\times 3092 \\ge \\frac{200 \\times 10^3}{1.3} = 153846 \\implies 1000 t '
                          '\\ge 122926 \\implies t \\ge 123\\text{ mm}$$\n'
                          '    Adopt practical wall thickness: <strong>$t = 200\\text{ mm}$</strong> (ensures minimum '
                          'cover and ease of casting).\n'
                          '    $$\\sigma_{ct} = \\frac{200000}{200000 + 30920} = 0.866\\text{ N/mm}^2 < 1.3\\text{ '
                          'N/mm}^2 \\quad \\text{[Extremely Safe]}$$</li>\n'
                          '  <li>Vertical Reinforcement (Temperature & Shrinkage):\n'
                          '    $$p_{min} = 0.24\\% \\implies A_{st, vert} = \\frac{0.24}{100} \\times 1000 \\times 200 '
                          '= 480\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia vertical bars @ 160 mm c/c</strong> on both faces ($A_{st} = '
                          '2 \\times 491 = 982\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Clear Cover: <strong>$35\\text{ mm}$</strong> clear cover to outer hoops on liquid '
                          'face.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Detailing requirement: Lap '
                          'splices in circular hoop rings must be staggered by at least 1.5 m circumferentially, with '
                          'minimum lap length of $50 \\phi = 800\\text{ mm}$ per IS 3370.</div>',
    'id': 'rcc_2025_q2_d',
    'is_or': True,
    'marks': 12,
    'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (d) [OR]',
    'qno': 'Q.2 (d) [OR]',
    'question': 'Design the hoop reinforcement for a cylindrical overhead tank of diameter 8 m and water depth 5 m. '
                'The tank is open at top and supported on staging. Compute maximum hoop tension. Also sketch Wall '
                'section showing hoop bars, vertical bars, cover, and spacing.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Given Data:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Diameter $D = 8.0\\text{ m} \\implies R = 4.0\\text{ m}$; Water Depth $H = 5.0\\text{ m}$; '
                'Freeboard $FB = 0.3\\text{ m}$</li>\n'
                '  <li>Materials: M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cbc} = 8.5\\text{ '
                'N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ per IS 3370:2009 for liquid retaining '
                'faces)</li>\n'
                '  <li>Unit weight of water: $\\gamma_w = 10\\text{ kN/m}^3$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Maximum Hoop Tension & Steel Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum hydrostatic water pressure at base:\n'
                '    $$p_{max} = \\gamma_w \\cdot H = 10 \\times 5.0 = 50\\text{ kN/m}^2$$</li>\n'
                '  <li>Maximum Hoop Tension at base:\n'
                '    $$T_{max} = p_{max} \\cdot R = 50 \\times 4.0 = 200\\text{ kN per metre height}$$</li>\n'
                '  <li>Area of Hoop Reinforcement Required at Base:\n'
                '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200 \\times 10^3}{130} = 1538.5\\text{ '
                'mm}^2/\\text{m}$$</li>\n'
                '  <li>Arrangement in 2 rings (water face and outer face):\n'
                '    $$A_{st}\\text{ per face} = \\frac{1538.5}{2} = 769.25\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia hoop bars @ 130 mm c/c</strong> on both faces ($A_{st, prov} = 2 '
                '\\times 1546 = 3092\\text{ mm}^2/\\text{m}$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Concrete Thickness Sizing (Uncracked Concrete Stress Check):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Direct Tensile Stress in uncracked composite section ($m = 11$):\n'
                '    $$\\sigma_{ct} = \\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, perm} = 1.3\\text{ '
                'N/mm}^2$$\n'
                '    $$1000 t + 10 \\times 3092 \\ge \\frac{200 \\times 10^3}{1.3} = 153846 \\implies 1000 t \\ge '
                '122926 \\implies t \\ge 123\\text{ mm}$$\n'
                '    Adopt practical wall thickness: <strong>$t = 200\\text{ mm}$</strong> (ensures minimum cover and '
                'ease of casting).\n'
                '    $$\\sigma_{ct} = \\frac{200000}{200000 + 30920} = 0.866\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2 '
                '\\quad \\text{[Extremely Safe]}$$</li>\n'
                '  <li>Vertical Reinforcement (Temperature & Shrinkage):\n'
                '    $$p_{min} = 0.24\\% \\implies A_{st, vert} = \\frac{0.24}{100} \\times 1000 \\times 200 = '
                '480\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia vertical bars @ 160 mm c/c</strong> on both faces ($A_{st} = 2 \\times '
                '491 = 982\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Clear Cover: <strong>$35\\text{ mm}$</strong> clear cover to outer hoops on liquid face.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Detailing requirement: Lap splices in '
                'circular hoop rings must be staggered by at least 1.5 m circumferentially, with minimum lap length of '
                '$50 \\phi = 800\\text{ mm}$ per IS 3370.</div>',
    'topic': 'Hoop Reinforcement Design for Overhead Cylindrical Tank',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_silo_design',
    'co': 'CO3',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Silo Geometric & Material Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Internal Diameter $D = 4.5\\text{ m} \\implies \\text{Radius } R_s = 2.25\\text{ m}$; '
                          'Height of cylindrical portion $H = 16\\text{ m}$</li>\n'
                          '  <li>Central discharge opening dia $d_0 = 0.5\\text{ m}$</li>\n'
                          '  <li>Stored Material (Wheat): Unit weight $\\gamma = 8.5\\text{ kN/m}^3$; Angle of '
                          'internal friction $\\phi \\approx 28^\\circ$ ($\\tan\\phi = 0.5317$)</li>\n'
                          '  <li>Pressure ratio $K = 0.5$ (filling); Coefficient of wall friction:\n'
                          "    <br>&bull; Filling: $\\mu' = \\tan(0.75 \\times 28^\\circ) = \\tan 21^\\circ = 0.3839$\n"
                          "    <br>&bull; Emptying: $\\mu' = \\tan(0.60 \\times 28^\\circ) = \\tan 16.8^\\circ = "
                          '0.3019$ (Emptying case yields lower friction, hence larger lateral pressures; govern '
                          'design!)</li>\n'
                          '  <li>Hydraulic Radius $R$:\n'
                          '    $$R = \\frac{\\text{Cross-sectional Area}}{\\text{Perimeter}} = \\frac{\\frac{\\pi}{4} '
                          'D^2}{\\pi D} = \\frac{D}{4} = \\frac{4.5}{4} = 1.125\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Janssen's Lateral Pressure Computation ($h = 16\\text{ m}$):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          "  <li>Janssen's Horizontal Pressure Formula:\n"
                          "    $$p_h = \\frac{\\gamma R}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R}} \\right]$$</li>\n"
                          '  <li>Exponent Factor at bottom of cylinder ($h = 16\\text{ m}$, using emptying values '
                          "$K=0.5, \\mu'=0.3019$):\n"
                          "    $$z = \\frac{\\mu' K h}{R} = \\frac{0.3019 \\times 0.5 \\times 16}{1.125} = "
                          '\\frac{2.4152}{1.125} = 2.1468$$\n'
                          '    $$1 - e^{-z} = 1 - e^{-2.1468} = 1 - 0.1169 = 0.8831$$</li>\n'
                          '  <li>Asymptotic maximum pressure:\n'
                          "    $$\\frac{\\gamma R}{\\mu'} = \\frac{8.5 \\times 1.125}{0.3019} = \\frac{9.5625}{0.3019} "
                          '= 31.67\\text{ kN/m}^2$$</li>\n'
                          '  <li>Maximum Horizontal Pressure at Base:\n'
                          '    $$p_h = 31.67 \\times 0.8831 = 27.97\\text{ kN/m}^2$$</li>\n'
                          '  <li>Per IS 4995 (Part I), apply an overpressure factor of $1.35$ for dynamic discharge:\n'
                          '    $$p_{h, des} = 1.35 \\times 27.97 = 37.76\\text{ kN/m}^2$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Hoop Reinforcement & Wall Thickness:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Hoop Tension at bottom of cylinder per metre height:\n'
                          '    $$T = p_{h, des} \\cdot \\frac{D}{2} = 37.76 \\times 2.25 = 84.96\\text{ kN/m}$$</li>\n'
                          '  <li>Hoop Steel Required ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, hoop} = \\frac{T}{\\sigma_{st}} = \\frac{84.96 \\times 10^3}{130} = '
                          '653.5\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia hoops @ 160 mm c/c</strong> ($A_{st, prov} = 707\\text{ '
                          'mm}^2/\\text{m}$) arranged in two curtains (near inner and outer faces).</li>\n'
                          '  <li>Wall Thickness Check:\n'
                          '    $$\\sigma_{ct} = \\frac{T}{1000 t + (m - 1) A_{st}} \\le 1.3\\text{ N/mm}^2 \\implies t '
                          '\\ge \\frac{84960}{1.3 \\times 1000} \\approx 65\\text{ mm}$$\n'
                          '    Adopt minimum construction thickness per IS 4995: <strong>$t = 160\\text{ '
                          'mm}$</strong>.</li>\n'
                          '  <li>Vertical Reinforcement (Compressive load due to grain wall friction):\n'
                          '    <br>&bull; Vertical friction load on wall: $W_{friction} = \\gamma A h - p_v A$.\n'
                          '    <br>&bull; Provide minimum vertical reinforcement $0.3\\% = \\frac{0.3}{100} \\times '
                          '1000 \\times 160 = 480\\text{ mm}^2/\\text{m}$.\n'
                          '    <br>&bull; Provide <strong>10 mm dia vertical bars @ 160 mm c/c</strong> ($A_{st} = '
                          '491\\text{ mm}^2/\\text{m}$) on both faces.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Silo grain pressures do not '
                          'increase linearly like hydrostatic pressure; beyond a transition depth of $2D$, lateral '
                          'pressure approaches an asymptote governed by wall friction.</div>',
    'id': 'rcc_2025_q3_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': 'A silo with internal diameter 4.5 m, height of cylindrical portion 16 m and central opening with 0.5 '
                'm is to be built to store wheat. Design only the cylindrical portion of the silo using M25 grade '
                'concrete and Fe-415 steel. Given: Pressure ratio, K = 0.5 while filling, Unit weight of wheat = 8.5 '
                "kN/m^3, Angle of wall friction = 0.75 phi while filling & = 0.60 phi while emptying. Use Janssen's "
                'theory for pressure calculations., Refer Table 1',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Silo Geometric & Material Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Internal Diameter $D = 4.5\\text{ m} \\implies \\text{Radius } R_s = 2.25\\text{ m}$; Height of '
                'cylindrical portion $H = 16\\text{ m}$</li>\n'
                '  <li>Central discharge opening dia $d_0 = 0.5\\text{ m}$</li>\n'
                '  <li>Stored Material (Wheat): Unit weight $\\gamma = 8.5\\text{ kN/m}^3$; Angle of internal friction '
                '$\\phi \\approx 28^\\circ$ ($\\tan\\phi = 0.5317$)</li>\n'
                '  <li>Pressure ratio $K = 0.5$ (filling); Coefficient of wall friction:\n'
                "    <br>&bull; Filling: $\\mu' = \\tan(0.75 \\times 28^\\circ) = \\tan 21^\\circ = 0.3839$\n"
                "    <br>&bull; Emptying: $\\mu' = \\tan(0.60 \\times 28^\\circ) = \\tan 16.8^\\circ = 0.3019$ "
                '(Emptying case yields lower friction, hence larger lateral pressures; govern design!)</li>\n'
                '  <li>Hydraulic Radius $R$:\n'
                '    $$R = \\frac{\\text{Cross-sectional Area}}{\\text{Perimeter}} = \\frac{\\frac{\\pi}{4} D^2}{\\pi '
                'D} = \\frac{D}{4} = \\frac{4.5}{4} = 1.125\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Janssen's Lateral Pressure Computation ($h = 16\\text{ m}$):</strong><br>\n"
                '<ul class="sol-list">\n'
                "  <li>Janssen's Horizontal Pressure Formula:\n"
                "    $$p_h = \\frac{\\gamma R}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R}} \\right]$$</li>\n"
                '  <li>Exponent Factor at bottom of cylinder ($h = 16\\text{ m}$, using emptying values $K=0.5, '
                "\\mu'=0.3019$):\n"
                "    $$z = \\frac{\\mu' K h}{R} = \\frac{0.3019 \\times 0.5 \\times 16}{1.125} = \\frac{2.4152}{1.125} "
                '= 2.1468$$\n'
                '    $$1 - e^{-z} = 1 - e^{-2.1468} = 1 - 0.1169 = 0.8831$$</li>\n'
                '  <li>Asymptotic maximum pressure:\n'
                "    $$\\frac{\\gamma R}{\\mu'} = \\frac{8.5 \\times 1.125}{0.3019} = \\frac{9.5625}{0.3019} = "
                '31.67\\text{ kN/m}^2$$</li>\n'
                '  <li>Maximum Horizontal Pressure at Base:\n'
                '    $$p_h = 31.67 \\times 0.8831 = 27.97\\text{ kN/m}^2$$</li>\n'
                '  <li>Per IS 4995 (Part I), apply an overpressure factor of $1.35$ for dynamic discharge:\n'
                '    $$p_{h, des} = 1.35 \\times 27.97 = 37.76\\text{ kN/m}^2$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Hoop Reinforcement & Wall Thickness:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Hoop Tension at bottom of cylinder per metre height:\n'
                '    $$T = p_{h, des} \\cdot \\frac{D}{2} = 37.76 \\times 2.25 = 84.96\\text{ kN/m}$$</li>\n'
                '  <li>Hoop Steel Required ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, hoop} = \\frac{T}{\\sigma_{st}} = \\frac{84.96 \\times 10^3}{130} = 653.5\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia hoops @ 160 mm c/c</strong> ($A_{st, prov} = 707\\text{ '
                'mm}^2/\\text{m}$) arranged in two curtains (near inner and outer faces).</li>\n'
                '  <li>Wall Thickness Check:\n'
                '    $$\\sigma_{ct} = \\frac{T}{1000 t + (m - 1) A_{st}} \\le 1.3\\text{ N/mm}^2 \\implies t \\ge '
                '\\frac{84960}{1.3 \\times 1000} \\approx 65\\text{ mm}$$\n'
                '    Adopt minimum construction thickness per IS 4995: <strong>$t = 160\\text{ mm}$</strong>.</li>\n'
                '  <li>Vertical Reinforcement (Compressive load due to grain wall friction):\n'
                '    <br>&bull; Vertical friction load on wall: $W_{friction} = \\gamma A h - p_v A$.\n'
                '    <br>&bull; Provide minimum vertical reinforcement $0.3\\% = \\frac{0.3}{100} \\times 1000 \\times '
                '160 = 480\\text{ mm}^2/\\text{m}$.\n'
                '    <br>&bull; Provide <strong>10 mm dia vertical bars @ 160 mm c/c</strong> ($A_{st} = 491\\text{ '
                'mm}^2/\\text{m}$) on both faces.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Silo grain pressures do not increase '
                'linearly like hydrostatic pressure; beyond a transition depth of $2D$, lateral pressure approaches an '
                'asymptote governed by wall friction.</div>',
    'topic': "Cylindrical Silo Design using Janssen's Theory",
    'topic_id': 'rcc_silo_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_bunker_design',
    'co': 'CO3',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Geometric Proportions & Loading (From Fig. 1):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Bunker Plan: Square $a \\times a = 3.5\\text{ m} \\times 3.5\\text{ m}$; Discharge '
                          'opening $0.5\\text{ m} \\times 0.5\\text{ m}$</li>\n'
                          '  <li>Vertical Wall Height $H_v = 3.5\\text{ m}$; Hopper Depth $h_h = 2.0\\text{ m}$; '
                          'Surcharge cone rise = $0.7\\text{ m}$</li>\n'
                          '  <li>Stored Material (Coal): Density $\\gamma = 8.0\\text{ kN/m}^3$, Angle of internal '
                          'friction $\\phi = 25^\\circ$</li>\n'
                          '  <li>Hopper Wall Slope: $\\tan\\theta = \\frac{h_h}{(a - d_0)/2} = \\frac{2.0}{1.5} = '
                          '1.333 \\implies \\theta = 53.13^\\circ$, $\\sin\\theta = 0.80, \\cos\\theta = 0.60$</li>\n'
                          '  <li>Rankine Coefficient of Active Earth Pressure:\n'
                          '    $$K_a = \\frac{1 - \\sin 25^\\circ}{1 + \\sin 25^\\circ} = \\frac{1 - 0.4226}{1 + '
                          '0.4226} = 0.406$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Load on Sloping Hopper Bottom:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total weight of coal carried by hopper bottom ($W_t$):\n'
                          '    <br>&bull; Volume of vertical portion + surcharge cone: $V_1 = 3.5^2 \\times 3.5 + '
                          '\\frac{1}{3} \\times 3.5^2 \\times 0.7 = 42.875 + 2.858 = 45.73\\text{ m}^3$\n'
                          '    <br>&bull; Volume of inverted frustum of hopper: $V_2 = \\frac{2.0}{3} [3.5^2 + 0.5^2 + '
                          '3.5 \\times 0.5] = \\frac{2}{3} [12.25 + 0.25 + 1.75] = 9.50\\text{ m}^3$\n'
                          '    <br>&bull; Total Weight of Coal: $W_{coal} = \\gamma (V_1 + V_2) = 8.0 \\times (45.73 + '
                          '9.50) = 441.8\\text{ kN}$\n'
                          '    <br>&bull; Self-weight of hopper slab ($t = 160\\text{ mm}$): $W_{slab} \\approx '
                          '65\\text{ kN} \\implies W_{total} = 506.8\\text{ kN}$.</li>\n'
                          '  <li>Direct Tension along Sloping Face (Meridional Tension per metre width at top edge):\n'
                          '    $$T_m = \\frac{W_{total}}{4 \\times a \\times \\sin\\theta} = \\frac{506.8}{4 \\times '
                          '3.5 \\times 0.80} = 45.25\\text{ kN/m}$$</li>\n'
                          '  <li>Normal Pressure on Sloping Plate at Junction:\n'
                          '    $$p_n = p_v \\cos^2\\theta + p_h \\sin^2\\theta$$\n'
                          '    With vertical pressure $p_v = \\gamma \\times H = 8.0 \\times 4.2 = 33.6\\text{ '
                          'kN/m}^2$:\n'
                          '    $$p_h = K_a p_v = 0.406 \\times 33.6 = 13.64\\text{ kN/m}^2$$\n'
                          '    $$p_n = (33.6 \\times 0.36) + (13.64 \\times 0.64) = 12.10 + 8.73 = 20.83\\text{ '
                          'kN/m}^2$$</li>\n'
                          '  <li>Bending Moment in Sloping Slab (spanning horizontally between hip girders with '
                          'effective span $L_{eff} \\approx 3.0\\text{ m}$):\n'
                          '    $$M = \\frac{p_n L_{eff}^2}{10} = \\frac{20.83 \\times 3.0^2}{10} = 18.75\\text{ '
                          'kN}\\cdot\\text{m/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Reinforcement Details:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Hopper Slab Thickness: $t = 160\\text{ mm}$ ($d = 130\\text{ mm}$).</li>\n'
                          '  <li>Steel for Combined Bending + Direct Tension ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} '
                          '= 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, horizontal} = \\frac{M}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{18.75 \\times '
                          '10^6}{130 \\times 0.85 \\times 130} = 1305\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia bars @ 150 mm c/c</strong> ($A_{st} = 1340\\text{ '
                          'mm}^2/\\text{m}$) running horizontally.</li>\n'
                          '  <li>Sloping Steel (Meridional direction):\n'
                          '    $$A_{st, meridional} = \\frac{T_m}{\\sigma_{st}} = \\frac{45.25 \\times 10^3}{130} = '
                          '348\\text{ mm}^2/\\text{m}$$\n'
                          '    Governed by temperature & bending distribution steel ($0.3\\%$):\n'
                          '    $$A_{st, prov} = \\frac{0.3}{100} \\times 1000 \\times 160 = 480\\text{ '
                          'mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia bars @ 160 mm c/c</strong> ($A_{st} = 491\\text{ '
                          'mm}^2/\\text{m}$) along the slope.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Sloping hopper slabs must have '
                          'a minimum inclination angle $\\theta \\ge \\phi + 15^\\circ$ to guarantee free gravity '
                          'discharge without funneling or bridging.</div>',
    'id': 'rcc_2025_q3_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (b) [OR]',
    'qno': 'Q.3 (b) [OR]',
    'question': 'Design the hopper bottom of the square bunker shown in Fig. 1, to store coal of density 8 kN/m^3 and '
                'angle of repose phi = 25 deg.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Geometric Proportions & Loading (From Fig. 1):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Bunker Plan: Square $a \\times a = 3.5\\text{ m} \\times 3.5\\text{ m}$; Discharge opening '
                '$0.5\\text{ m} \\times 0.5\\text{ m}$</li>\n'
                '  <li>Vertical Wall Height $H_v = 3.5\\text{ m}$; Hopper Depth $h_h = 2.0\\text{ m}$; Surcharge cone '
                'rise = $0.7\\text{ m}$</li>\n'
                '  <li>Stored Material (Coal): Density $\\gamma = 8.0\\text{ kN/m}^3$, Angle of internal friction '
                '$\\phi = 25^\\circ$</li>\n'
                '  <li>Hopper Wall Slope: $\\tan\\theta = \\frac{h_h}{(a - d_0)/2} = \\frac{2.0}{1.5} = 1.333 '
                '\\implies \\theta = 53.13^\\circ$, $\\sin\\theta = 0.80, \\cos\\theta = 0.60$</li>\n'
                '  <li>Rankine Coefficient of Active Earth Pressure:\n'
                '    $$K_a = \\frac{1 - \\sin 25^\\circ}{1 + \\sin 25^\\circ} = \\frac{1 - 0.4226}{1 + 0.4226} = '
                '0.406$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Load on Sloping Hopper Bottom:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total weight of coal carried by hopper bottom ($W_t$):\n'
                '    <br>&bull; Volume of vertical portion + surcharge cone: $V_1 = 3.5^2 \\times 3.5 + \\frac{1}{3} '
                '\\times 3.5^2 \\times 0.7 = 42.875 + 2.858 = 45.73\\text{ m}^3$\n'
                '    <br>&bull; Volume of inverted frustum of hopper: $V_2 = \\frac{2.0}{3} [3.5^2 + 0.5^2 + 3.5 '
                '\\times 0.5] = \\frac{2}{3} [12.25 + 0.25 + 1.75] = 9.50\\text{ m}^3$\n'
                '    <br>&bull; Total Weight of Coal: $W_{coal} = \\gamma (V_1 + V_2) = 8.0 \\times (45.73 + 9.50) = '
                '441.8\\text{ kN}$\n'
                '    <br>&bull; Self-weight of hopper slab ($t = 160\\text{ mm}$): $W_{slab} \\approx 65\\text{ kN} '
                '\\implies W_{total} = 506.8\\text{ kN}$.</li>\n'
                '  <li>Direct Tension along Sloping Face (Meridional Tension per metre width at top edge):\n'
                '    $$T_m = \\frac{W_{total}}{4 \\times a \\times \\sin\\theta} = \\frac{506.8}{4 \\times 3.5 \\times '
                '0.80} = 45.25\\text{ kN/m}$$</li>\n'
                '  <li>Normal Pressure on Sloping Plate at Junction:\n'
                '    $$p_n = p_v \\cos^2\\theta + p_h \\sin^2\\theta$$\n'
                '    With vertical pressure $p_v = \\gamma \\times H = 8.0 \\times 4.2 = 33.6\\text{ kN/m}^2$:\n'
                '    $$p_h = K_a p_v = 0.406 \\times 33.6 = 13.64\\text{ kN/m}^2$$\n'
                '    $$p_n = (33.6 \\times 0.36) + (13.64 \\times 0.64) = 12.10 + 8.73 = 20.83\\text{ kN/m}^2$$</li>\n'
                '  <li>Bending Moment in Sloping Slab (spanning horizontally between hip girders with effective span '
                '$L_{eff} \\approx 3.0\\text{ m}$):\n'
                '    $$M = \\frac{p_n L_{eff}^2}{10} = \\frac{20.83 \\times 3.0^2}{10} = 18.75\\text{ '
                'kN}\\cdot\\text{m/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Reinforcement Details:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Hopper Slab Thickness: $t = 160\\text{ mm}$ ($d = 130\\text{ mm}$).</li>\n'
                '  <li>Steel for Combined Bending + Direct Tension ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = '
                '130\\text{ N/mm}^2$):\n'
                '    $$A_{st, horizontal} = \\frac{M}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{18.75 \\times 10^6}{130 '
                '\\times 0.85 \\times 130} = 1305\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia bars @ 150 mm c/c</strong> ($A_{st} = 1340\\text{ mm}^2/\\text{m}$) '
                'running horizontally.</li>\n'
                '  <li>Sloping Steel (Meridional direction):\n'
                '    $$A_{st, meridional} = \\frac{T_m}{\\sigma_{st}} = \\frac{45.25 \\times 10^3}{130} = 348\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Governed by temperature & bending distribution steel ($0.3\\%$):\n'
                '    $$A_{st, prov} = \\frac{0.3}{100} \\times 1000 \\times 160 = 480\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia bars @ 160 mm c/c</strong> ($A_{st} = 491\\text{ mm}^2/\\text{m}$) '
                'along the slope.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Sloping hopper slabs must have a minimum '
                'inclination angle $\\theta \\ge \\phi + 15^\\circ$ to guarantee free gravity discharge without '
                'funneling or bridging.</div>',
    'topic': 'Square Bunker Hopper Bottom Design',
    'topic_id': 'rcc_bunker_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Dimensions & Load Partition (Rankine-Grashoff Method):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Overall Hall Dimensions: $L_x = 12\\text{ m}$ (short span), $L_y = 16\\text{ m}$ '
                          '(long span)</li>\n'
                          '  <li>Rib spacing in both directions: $s_x = s_y = 2.0\\text{ m}$</li>\n'
                          '  <li>Number of ribs: Along X-direction $= \\frac{16}{2} - 1 = 7\\text{ ribs}$; Along '
                          'Y-direction $= \\frac{12}{2} - 1 = 5\\text{ ribs}$</li>\n'
                          '  <li>Thickness of topping slab: $t_s = 100\\text{ mm}$</li>\n'
                          '  <li>Trial size of rib beams: Width $b_w = 200\\text{ mm}$, Depth $D = 750\\text{ mm}$ ($d '
                          '= 700\\text{ mm}$)</li>\n'
                          '  <li>Loads per square metre:\n'
                          '    <br>&bull; Slab self-weight: $0.10 \\times 25 = 2.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Rib self-weight: $(0.75 - 0.10) \\times 0.20 \\times 25 \\times \\frac{2 + '
                          '2}{2 \\times 2} = 3.25\\text{ kN/m}^2$\n'
                          '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $LL = 4.2\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Characteristic Load: $q = 2.5 + 3.25 + 1.0 + 4.2 = 10.95\\text{ '
                          'kN/m}^2$\n'
                          '    <br>&bull; Factored Load: $q_u = 1.5 \\times 10.95 = 16.425\\text{ kN/m}^2$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Load Sharing Between Ribs (Plate/Grid Deflection Equivalence):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Load transferred to short ribs ($q_{ux}$) and long ribs ($q_{uy}$):\n'
                          '    $$q_{ux} = q_u \\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right) = 16.425 \\times \\left( '
                          '\\frac{16^4}{12^4 + 16^4} \\right) = 16.425 \\times \\frac{65536}{20736 + 65536} = 16.425 '
                          '\\times 0.7596 = 12.48\\text{ kN/m}^2$$\n'
                          '    $$q_{uy} = q_u - q_{ux} = 16.425 - 12.48 = 3.945\\text{ kN/m}^2$$</li>\n'
                          '  <li>Load per metre run on central short-span rib (spacing $s = 2.0\\text{ m}$):\n'
                          '    $$w_{ux} = q_{ux} \\times s = 12.48 \\times 2.0 = 24.96\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Maximum Bending Moment & Shear in Critical Short Rib:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Short-span rib carries maximum bending moment (span $L_x = 12\\text{ m}$):\n'
                          '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{24.96 \\times 12^2}{8} = 449.28\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Factored Shear Force at Support:\n'
                          '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{24.96 \\times 12}{2} = 149.76\\text{ '
                          'kN}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Reinforcement Design (T-Beam Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Flange width $b_f = s = 2000\\text{ mm}$ or $L_0/6 + b_w + 6 D_f = 2000 + 200 + 600 = '
                          '2800\\text{ mm} \\implies b_f = 2000\\text{ mm}$</li>\n'
                          '  <li>Moment capacity of flange ($D_f = 100\\text{ mm}$):\n'
                          '    $$M_{u, flange} = 0.36 f_{ck} b_f D_f (d - 0.42 D_f) = 0.36 \\times 25 \\times 2000 '
                          '\\times 100 \\times (700 - 42) \\times 10^{-6} = 1184.4\\text{ kN}\\cdot\\text{m} > '
                          '449.28\\text{ kN}\\cdot\\text{m}$$\n'
                          '    Neutral axis lies inside flange ($x_u < D_f$).</li>\n'
                          '  <li>Tensile Steel Area ($f_y = 500\\text{ N/mm}^2, d = 700\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{0.5 \\times 25}{500} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times '
                          '449.28 \\times 10^6}{25 \\times 2000 \\times 700^2}} \\right] \\times 2000 \\times 700 = '
                          '1532\\text{ mm}^2$$\n'
                          '    Provide <strong>5 nos. 20 mm dia bars</strong> ($A_{st, prov} = 1570\\text{ mm}^2$) in '
                          'the tension zone.</li>\n'
                          '  <li>Shear Reinforcement:\n'
                          '    $$\\tau_v = \\frac{V_{ux}}{b_w d} = \\frac{149.76 \\times 10^3}{200 \\times 700} = '
                          '1.07\\text{ N/mm}^2 > \\tau_c = 0.62\\text{ N/mm}^2$$\n'
                          '    Provide <strong>8 mm dia 2-legged stirrups @ 140 mm c/c</strong> near supports, '
                          'increasing to 250 mm c/c at mid-span.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Grid floors provide large '
                          'column-free spaces (12 m to 20 m) with architecturally aesthetic exposed coffered soffits, '
                          'where intersecting ribs act interactively to redistribute peak concentrated loads.</div>',
    'id': 'rcc_2025_q4_a',
    'is_or': False,
    'marks': 12,
    'obe': {'bl': 'BL4', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (a)',
    'qno': 'Q.4 (a)',
    'question': 'Design a reinforced concrete grid floor to cover a floor area of 12 m X 16 m. The spacing of the ribs '
                'in the both directions is 2.0 m. Design the rib carrying maximum bending moment? Take LL= 4.2 kN/m^2. '
                'Draw R/F details also.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Load Partition (Rankine-Grashoff Method):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Overall Hall Dimensions: $L_x = 12\\text{ m}$ (short span), $L_y = 16\\text{ m}$ (long '
                'span)</li>\n'
                '  <li>Rib spacing in both directions: $s_x = s_y = 2.0\\text{ m}$</li>\n'
                '  <li>Number of ribs: Along X-direction $= \\frac{16}{2} - 1 = 7\\text{ ribs}$; Along Y-direction $= '
                '\\frac{12}{2} - 1 = 5\\text{ ribs}$</li>\n'
                '  <li>Thickness of topping slab: $t_s = 100\\text{ mm}$</li>\n'
                '  <li>Trial size of rib beams: Width $b_w = 200\\text{ mm}$, Depth $D = 750\\text{ mm}$ ($d = '
                '700\\text{ mm}$)</li>\n'
                '  <li>Loads per square metre:\n'
                '    <br>&bull; Slab self-weight: $0.10 \\times 25 = 2.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Rib self-weight: $(0.75 - 0.10) \\times 0.20 \\times 25 \\times \\frac{2 + 2}{2 '
                '\\times 2} = 3.25\\text{ kN/m}^2$\n'
                '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $LL = 4.2\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Characteristic Load: $q = 2.5 + 3.25 + 1.0 + 4.2 = 10.95\\text{ kN/m}^2$\n'
                '    <br>&bull; Factored Load: $q_u = 1.5 \\times 10.95 = 16.425\\text{ kN/m}^2$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Load Sharing Between Ribs (Plate/Grid Deflection Equivalence):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Load transferred to short ribs ($q_{ux}$) and long ribs ($q_{uy}$):\n'
                '    $$q_{ux} = q_u \\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right) = 16.425 \\times \\left( '
                '\\frac{16^4}{12^4 + 16^4} \\right) = 16.425 \\times \\frac{65536}{20736 + 65536} = 16.425 \\times '
                '0.7596 = 12.48\\text{ kN/m}^2$$\n'
                '    $$q_{uy} = q_u - q_{ux} = 16.425 - 12.48 = 3.945\\text{ kN/m}^2$$</li>\n'
                '  <li>Load per metre run on central short-span rib (spacing $s = 2.0\\text{ m}$):\n'
                '    $$w_{ux} = q_{ux} \\times s = 12.48 \\times 2.0 = 24.96\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Maximum Bending Moment & Shear in Critical Short Rib:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Short-span rib carries maximum bending moment (span $L_x = 12\\text{ m}$):\n'
                '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{24.96 \\times 12^2}{8} = 449.28\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Factored Shear Force at Support:\n'
                '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{24.96 \\times 12}{2} = 149.76\\text{ kN}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Reinforcement Design (T-Beam Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Flange width $b_f = s = 2000\\text{ mm}$ or $L_0/6 + b_w + 6 D_f = 2000 + 200 + 600 = '
                '2800\\text{ mm} \\implies b_f = 2000\\text{ mm}$</li>\n'
                '  <li>Moment capacity of flange ($D_f = 100\\text{ mm}$):\n'
                '    $$M_{u, flange} = 0.36 f_{ck} b_f D_f (d - 0.42 D_f) = 0.36 \\times 25 \\times 2000 \\times 100 '
                '\\times (700 - 42) \\times 10^{-6} = 1184.4\\text{ kN}\\cdot\\text{m} > 449.28\\text{ '
                'kN}\\cdot\\text{m}$$\n'
                '    Neutral axis lies inside flange ($x_u < D_f$).</li>\n'
                '  <li>Tensile Steel Area ($f_y = 500\\text{ N/mm}^2, d = 700\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{0.5 \\times 25}{500} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times 449.28 \\times '
                '10^6}{25 \\times 2000 \\times 700^2}} \\right] \\times 2000 \\times 700 = 1532\\text{ mm}^2$$\n'
                '    Provide <strong>5 nos. 20 mm dia bars</strong> ($A_{st, prov} = 1570\\text{ mm}^2$) in the '
                'tension zone.</li>\n'
                '  <li>Shear Reinforcement:\n'
                '    $$\\tau_v = \\frac{V_{ux}}{b_w d} = \\frac{149.76 \\times 10^3}{200 \\times 700} = 1.07\\text{ '
                'N/mm}^2 > \\tau_c = 0.62\\text{ N/mm}^2$$\n'
                '    Provide <strong>8 mm dia 2-legged stirrups @ 140 mm c/c</strong> near supports, increasing to 250 '
                'mm c/c at mid-span.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Grid floors provide large column-free '
                'spaces (12 m to 20 m) with architecturally aesthetic exposed coffered soffits, where intersecting '
                'ribs act interactively to redistribute peak concentrated loads.</div>',
    'topic': 'RC Grid Floor Design by Rankine-Grashoff Method',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_grid_analysis_methods',
    'co': 'CO4',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Governing Assumptions & Formulation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Deflection Compatibility at Intersections:</strong> Assumes the central '
                          'intersecting ribs in the mutually perpendicular directions ($X$ and $Y$) undergo identical '
                          'central deflection ($\\delta_x = \\delta_y$).</li>\n'
                          '  <li><strong>2. Fourth-Power Load Partitioning:</strong> Since central deflection for a '
                          'simply supported beam is $\\delta = \\frac{5 w L^4}{384 E I}$, equating deflections yields '
                          'the classic inverse-fourth-power load division:\n'
                          '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot '
                          '\\frac{L_x^4}{L_x^4 + L_y^4}$$\n'
                          '    The stiffer shorter span carries the predominant fraction ($L_y^4 / (L_x^4 + L_y^4)$) '
                          'of the total gravity load.</li>\n'
                          '  <li><strong>3. Limitation:</strong> Ignores torsional stiffness ($G J$) of intersecting '
                          'ribs and assumes simply supported boundary conditions, making it an approximate but '
                          'conservative design tool.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For an aspect ratio of $L_y / '
                          'L_x = 1.33$, Rankine-Grashoff allocates ~76% of the load to the short-span ribs and only '
                          '24% to the long-span ribs.</div>',
    'id': 'rcc_2025_q4_b',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.4 (b)',
    'qno': 'Q.4 (b)',
    'question': 'Discuss in brief about Rankine-Grashoff method of analysis and design of Grid Structures.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Governing Assumptions & Formulation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Deflection Compatibility at Intersections:</strong> Assumes the central intersecting '
                'ribs in the mutually perpendicular directions ($X$ and $Y$) undergo identical central deflection '
                '($\\delta_x = \\delta_y$).</li>\n'
                '  <li><strong>2. Fourth-Power Load Partitioning:</strong> Since central deflection for a simply '
                'supported beam is $\\delta = \\frac{5 w L^4}{384 E I}$, equating deflections yields the classic '
                'inverse-fourth-power load division:\n'
                '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 + '
                'L_y^4}$$\n'
                '    The stiffer shorter span carries the predominant fraction ($L_y^4 / (L_x^4 + L_y^4)$) of the '
                'total gravity load.</li>\n'
                '  <li><strong>3. Limitation:</strong> Ignores torsional stiffness ($G J$) of intersecting ribs and '
                'assumes simply supported boundary conditions, making it an approximate but conservative design '
                'tool.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For an aspect ratio of $L_y / L_x = '
                '1.33$, Rankine-Grashoff allocates ~76% of the load to the short-span ribs and only 24% to the '
                'long-span ribs.</div>',
    'topic': 'Rankine-Grashoff Method for Grid Structures',
    'topic_id': 'rcc_grid_analysis_methods',
    'type': 'Theory',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_grid_analysis_methods',
    'co': 'CO4',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Plate-Theory Governing Equations for Orthotropic Grids:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Governing Fourth-Order Differential Equation:</strong>\n'
                          '    $$D_x \\frac{\\partial^4 w}{\\partial x^4} + 2 H \\frac{\\partial^4 w}{\\partial x^2 '
                          '\\partial y^2} + D_y \\frac{\\partial^4 w}{\\partial y^4} = q(x, y)$$\n'
                          '    where $D_x = \\frac{E I_x}{s_y}, D_y = \\frac{E I_y}{s_x}$ are flexural rigidities per '
                          'unit width, and $2H = \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$ is the torsional coupling '
                          'rigidity.</li>\n'
                          '  <li><strong>2. Bending Moments in Ribs:</strong>\n'
                          '    $$M_x = -D_x \\frac{\\partial^2 w}{\\partial x^2}, \\quad M_y = -D_y \\frac{\\partial^2 '
                          'w}{\\partial y^2}$$</li>\n'
                          '  <li><strong>3. Torsional Moments in Ribs:</strong>\n'
                          '    $$M_{xy} = C_x \\frac{\\partial^2 w}{\\partial x \\partial y}, \\quad M_{yx} = -C_y '
                          '\\frac{\\partial^2 w}{\\partial x \\partial y}$$</li>\n'
                          '  <li><strong>4. Vertical Shear Forces:</strong>\n'
                          '    $$Q_x = -\\frac{\\partial M_x}{\\partial x} - \\frac{\\partial M_{yx}}{\\partial y}, '
                          '\\quad Q_y = -\\frac{\\partial M_y}{\\partial y} + \\frac{\\partial M_{xy}}{\\partial '
                          'x}$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous orthotropic plate '
                          'analysis reduces calculated mid-span bending moments by 15% to 20% compared to '
                          'Rankine-Grashoff by explicitly accounting for torsional load shedding between adjacent '
                          'ribs.</div>',
    'id': 'rcc_2025_q4_c',
    'is_or': True,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.4 (c) [OR]',
    'qno': 'Q.4 (c) [OR]',
    'question': 'List out the mathematical expressions for calculation of moments, shear, and torsion using method of '
                'Rigorous Analysis.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Plate-Theory Governing Equations for Orthotropic Grids:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Governing Fourth-Order Differential Equation:</strong>\n'
                '    $$D_x \\frac{\\partial^4 w}{\\partial x^4} + 2 H \\frac{\\partial^4 w}{\\partial x^2 \\partial '
                'y^2} + D_y \\frac{\\partial^4 w}{\\partial y^4} = q(x, y)$$\n'
                '    where $D_x = \\frac{E I_x}{s_y}, D_y = \\frac{E I_y}{s_x}$ are flexural rigidities per unit '
                'width, and $2H = \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$ is the torsional coupling rigidity.</li>\n'
                '  <li><strong>2. Bending Moments in Ribs:</strong>\n'
                '    $$M_x = -D_x \\frac{\\partial^2 w}{\\partial x^2}, \\quad M_y = -D_y \\frac{\\partial^2 '
                'w}{\\partial y^2}$$</li>\n'
                '  <li><strong>3. Torsional Moments in Ribs:</strong>\n'
                '    $$M_{xy} = C_x \\frac{\\partial^2 w}{\\partial x \\partial y}, \\quad M_{yx} = -C_y '
                '\\frac{\\partial^2 w}{\\partial x \\partial y}$$</li>\n'
                '  <li><strong>4. Vertical Shear Forces:</strong>\n'
                '    $$Q_x = -\\frac{\\partial M_x}{\\partial x} - \\frac{\\partial M_{yx}}{\\partial y}, \\quad Q_y = '
                '-\\frac{\\partial M_y}{\\partial y} + \\frac{\\partial M_{xy}}{\\partial x}$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous orthotropic plate analysis '
                'reduces calculated mid-span bending moments by 15% to 20% compared to Rankine-Grashoff by explicitly '
                'accounting for torsional load shedding between adjacent ribs.</div>',
    'topic': 'Rigorous Analysis of Grid Floors (Plate Theory)',
    'topic_id': 'rcc_grid_analysis_methods',
    'type': 'Theory',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_flat_slab_interior',
    'co': 'CO5',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Geometric Dimensions & Preliminary Proportions (IS 456 Clause 31):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Floor Area: $15\\text{ m} \\times 15\\text{ m}$ with 3 panels of $L_1 = L_2 = '
                          '5.0\\text{ m}$ in each direction.</li>\n'
                          '  <li>Column Dimensions: Column head diameter $D_c = \\frac{L}{4} = \\frac{5.0}{4} = '
                          '1.25\\text{ m}$. Circular column dia $D_{col} = 500\\text{ mm}$.</li>\n'
                          '  <li>Drop Dimensions: Minimum length $\\ge \\frac{L}{3} = \\frac{5.0}{3} = 1.67\\text{ '
                          'm}$. Adopt square drop: <strong>$2.5\\text{ m} \\times 2.5\\text{ m}$</strong> '
                          '($L/2$).</li>\n'
                          '  <li>Slab Thickness ($t_s$): Based on deflection criteria ($L/32$ for drops):\n'
                          '    $$t_s = \\frac{5000}{32} \\approx 156\\text{ mm} \\implies \\text{Adopt slab thickness '
                          '} t_s = 180\\text{ mm}$$</li>\n'
                          '  <li>Drop Thickness ($t_d$): Drop depth $\\ge t_s / 4 = 45\\text{ mm}$. Adopt total depth '
                          'through drop: <strong>$D_{drop} = 250\\text{ mm}$</strong> (drop projection = $70\\text{ '
                          'mm}$).</li>\n'
                          '  <li>Design Loads:\n'
                          '    <br>&bull; Slab self-weight: $0.18 \\times 25 = 4.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $LL = 4.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Design Factored Load: $w_u = 1.5 \\times (4.5 + 1.0 + 4.0) = 1.5 '
                          '\\times 9.5 = 14.25\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Total Design Static Moment ($M_0$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Clear Span ($L_n$):\n'
                          '    $$L_n = L_1 - D_c = 5.0 - 1.25 = 3.75\\text{ m} \\ge 0.65 L_1 = 3.25\\text{ m} \\quad '
                          '\\text{[OK]}$$</li>\n'
                          '  <li>Total Design Moment per Panel (IS 456 Cl. 31.4.2.2):\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 14.25 \\times 5.0 \\times 3.75 = 267.19\\text{ '
                          'kN}$$\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{267.19 \\times 3.75}{8} = 125.25\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Moment Apportionment for Interior Panel (IS 456 Table 28):\n'
                          '    <br>&bull; Total Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 125.25 = '
                          '81.41\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Total Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 125.25 = '
                          '43.84\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Strip Moment Distribution & Steel Calculations:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Strip Widths: Column Strip width $= 0.5 L_2 = 2.5\\text{ m}$; Middle Strip width $= '
                          '2.5\\text{ m}$.</li>\n'
                          '  <li>Column Strip Moments:\n'
                          '    <br>&bull; Negative Moment ($75\\%$ of $M_{u,-}$): $M_{cs,-} = 0.75 \\times 81.41 = '
                          '61.06\\text{ kN}\\cdot\\text{m}$ (resisted by $D_{drop} = 250\\text{ mm}, d = 215\\text{ '
                          'mm}$).\n'
                          '    <br>&bull; Positive Moment ($60\\%$ of $M_{u,+}$): $M_{cs,+} = 0.60 \\times 43.84 = '
                          '26.30\\text{ kN}\\cdot\\text{m}$ (resisted by $t_s = 180\\text{ mm}, d = 150\\text{ '
                          'mm}$).</li>\n'
                          '  <li>Middle Strip Moments:\n'
                          '    <br>&bull; Negative Moment ($25\\%$ of $M_{u,-}$): $M_{ms,-} = 0.25 \\times 81.41 = '
                          '20.35\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).\n'
                          '    <br>&bull; Positive Moment ($40\\%$ of $M_{u,+}$): $M_{ms,+} = 0.40 \\times 43.84 = '
                          '17.54\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).</li>\n'
                          '  <li>Reinforcement Details ($f_y = 500\\text{ N/mm}^2$):\n'
                          '    <br>&bull; Column Strip Negative Steel: $A_{st} = \\frac{61.06 \\times 10^6}{0.87 '
                          '\\times 500 \\times 0.9 \\times 215} = 725\\text{ mm}^2$ across $2.5\\text{ m} \\implies$ '
                          'Provide <strong>10 mm dia bars @ 180 mm c/c</strong> ($A_{st} = 436\\text{ '
                          'mm}^2/\\text{m}$).\n'
                          '    <br>&bull; Column Strip Positive Steel: $A_{st} = 450\\text{ mm}^2$ across $2.5\\text{ '
                          'm} \\implies$ Provide <strong>10 mm dia bars @ 220 mm c/c</strong>.\n'
                          '    <br>&bull; Middle Strip Steel (Top & Bottom): Provide <strong>10 mm dia bars @ 250 mm '
                          'c/c</strong> throughout.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Two-Way Punching Shear Check at Column Head:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Critical perimeter at $d/2 = 215 / 2 = 107.5\\text{ mm}$ from column head:\n'
                          '    $$D_{crit} = D_c + d = 1250 + 215 = 1465\\text{ mm} \\implies b_0 = \\pi \\times 1465 = '
                          '4602\\text{ mm}$$</li>\n'
                          '  <li>Factored Punching Shear Force:\n'
                          '    $$V_u = w_u (L_1 L_2 - \\frac{\\pi}{4} D_{crit}^2) = 14.25 (25 - 1.68) = 332.3\\text{ '
                          'kN}$$</li>\n'
                          '  <li>Punching Shear Stress:\n'
                          '    $$\\tau_v = \\frac{V_u}{b_0 d} = \\frac{332.3 \\times 10^3}{4602 \\times 215} = '
                          '0.336\\text{ N/mm}^2$$</li>\n'
                          '  <li>Permissible Shear Stress (IS 456 Cl. 31.6.3.1):\n'
                          '    $$k_s = 1.0, \\quad \\tau_c = 0.25 \\sqrt{f_{ck}} = 0.25 \\sqrt{25} = 1.25\\text{ '
                          'N/mm}^2$$\n'
                          '    $$\\tau_v = 0.336\\text{ N/mm}^2 \\ll 1.25\\text{ N/mm}^2 \\quad \\text{[Safe in '
                          'Punching Shear without shear reinforcement]}$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Drops thicken the slab '
                          'precisely where negative hogging moments and two-way punching shears peak, preserving thin '
                          'spans between columns.</div>',
    'id': 'rcc_2025_q5_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'An area of size 15m X 15m is to be covered by Flat slab with column spaced at 5 m in each direction. '
                'Design interior panel. Take LL= 4 kN/m^2. Assume appropriate dimensions for the drop panel and column '
                'head and incorporate them in the design. Draw R/F details also.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Geometric Dimensions & Preliminary Proportions (IS 456 Clause 31):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Floor Area: $15\\text{ m} \\times 15\\text{ m}$ with 3 panels of $L_1 = L_2 = 5.0\\text{ m}$ in '
                'each direction.</li>\n'
                '  <li>Column Dimensions: Column head diameter $D_c = \\frac{L}{4} = \\frac{5.0}{4} = 1.25\\text{ m}$. '
                'Circular column dia $D_{col} = 500\\text{ mm}$.</li>\n'
                '  <li>Drop Dimensions: Minimum length $\\ge \\frac{L}{3} = \\frac{5.0}{3} = 1.67\\text{ m}$. Adopt '
                'square drop: <strong>$2.5\\text{ m} \\times 2.5\\text{ m}$</strong> ($L/2$).</li>\n'
                '  <li>Slab Thickness ($t_s$): Based on deflection criteria ($L/32$ for drops):\n'
                '    $$t_s = \\frac{5000}{32} \\approx 156\\text{ mm} \\implies \\text{Adopt slab thickness } t_s = '
                '180\\text{ mm}$$</li>\n'
                '  <li>Drop Thickness ($t_d$): Drop depth $\\ge t_s / 4 = 45\\text{ mm}$. Adopt total depth through '
                'drop: <strong>$D_{drop} = 250\\text{ mm}$</strong> (drop projection = $70\\text{ mm}$).</li>\n'
                '  <li>Design Loads:\n'
                '    <br>&bull; Slab self-weight: $0.18 \\times 25 = 4.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $LL = 4.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Design Factored Load: $w_u = 1.5 \\times (4.5 + 1.0 + 4.0) = 1.5 \\times 9.5 = '
                '14.25\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Total Design Static Moment ($M_0$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Clear Span ($L_n$):\n'
                '    $$L_n = L_1 - D_c = 5.0 - 1.25 = 3.75\\text{ m} \\ge 0.65 L_1 = 3.25\\text{ m} \\quad '
                '\\text{[OK]}$$</li>\n'
                '  <li>Total Design Moment per Panel (IS 456 Cl. 31.4.2.2):\n'
                '    $$W = w_u \\times L_2 \\times L_n = 14.25 \\times 5.0 \\times 3.75 = 267.19\\text{ kN}$$\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{267.19 \\times 3.75}{8} = 125.25\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Moment Apportionment for Interior Panel (IS 456 Table 28):\n'
                '    <br>&bull; Total Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 125.25 = 81.41\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Total Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 125.25 = 43.84\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Strip Moment Distribution & Steel Calculations:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Strip Widths: Column Strip width $= 0.5 L_2 = 2.5\\text{ m}$; Middle Strip width $= 2.5\\text{ '
                'm}$.</li>\n'
                '  <li>Column Strip Moments:\n'
                '    <br>&bull; Negative Moment ($75\\%$ of $M_{u,-}$): $M_{cs,-} = 0.75 \\times 81.41 = 61.06\\text{ '
                'kN}\\cdot\\text{m}$ (resisted by $D_{drop} = 250\\text{ mm}, d = 215\\text{ mm}$).\n'
                '    <br>&bull; Positive Moment ($60\\%$ of $M_{u,+}$): $M_{cs,+} = 0.60 \\times 43.84 = 26.30\\text{ '
                'kN}\\cdot\\text{m}$ (resisted by $t_s = 180\\text{ mm}, d = 150\\text{ mm}$).</li>\n'
                '  <li>Middle Strip Moments:\n'
                '    <br>&bull; Negative Moment ($25\\%$ of $M_{u,-}$): $M_{ms,-} = 0.25 \\times 81.41 = 20.35\\text{ '
                'kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).\n'
                '    <br>&bull; Positive Moment ($40\\%$ of $M_{u,+}$): $M_{ms,+} = 0.40 \\times 43.84 = 17.54\\text{ '
                'kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).</li>\n'
                '  <li>Reinforcement Details ($f_y = 500\\text{ N/mm}^2$):\n'
                '    <br>&bull; Column Strip Negative Steel: $A_{st} = \\frac{61.06 \\times 10^6}{0.87 \\times 500 '
                '\\times 0.9 \\times 215} = 725\\text{ mm}^2$ across $2.5\\text{ m} \\implies$ Provide <strong>10 mm '
                'dia bars @ 180 mm c/c</strong> ($A_{st} = 436\\text{ mm}^2/\\text{m}$).\n'
                '    <br>&bull; Column Strip Positive Steel: $A_{st} = 450\\text{ mm}^2$ across $2.5\\text{ m} '
                '\\implies$ Provide <strong>10 mm dia bars @ 220 mm c/c</strong>.\n'
                '    <br>&bull; Middle Strip Steel (Top & Bottom): Provide <strong>10 mm dia bars @ 250 mm '
                'c/c</strong> throughout.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Two-Way Punching Shear Check at Column Head:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Critical perimeter at $d/2 = 215 / 2 = 107.5\\text{ mm}$ from column head:\n'
                '    $$D_{crit} = D_c + d = 1250 + 215 = 1465\\text{ mm} \\implies b_0 = \\pi \\times 1465 = '
                '4602\\text{ mm}$$</li>\n'
                '  <li>Factored Punching Shear Force:\n'
                '    $$V_u = w_u (L_1 L_2 - \\frac{\\pi}{4} D_{crit}^2) = 14.25 (25 - 1.68) = 332.3\\text{ kN}$$</li>\n'
                '  <li>Punching Shear Stress:\n'
                '    $$\\tau_v = \\frac{V_u}{b_0 d} = \\frac{332.3 \\times 10^3}{4602 \\times 215} = 0.336\\text{ '
                'N/mm}^2$$</li>\n'
                '  <li>Permissible Shear Stress (IS 456 Cl. 31.6.3.1):\n'
                '    $$k_s = 1.0, \\quad \\tau_c = 0.25 \\sqrt{f_{ck}} = 0.25 \\sqrt{25} = 1.25\\text{ N/mm}^2$$\n'
                '    $$\\tau_v = 0.336\\text{ N/mm}^2 \\ll 1.25\\text{ N/mm}^2 \\quad \\text{[Safe in Punching Shear '
                'without shear reinforcement]}$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Drops thicken the slab precisely where '
                'negative hogging moments and two-way punching shears peak, preserving thin spans between '
                'columns.</div>',
    'topic': 'Flat Slab Interior Panel Design (Direct Design Method)',
    'topic_id': 'rcc_flat_slab_interior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_flat_slab_exterior',
    'co': 'CO5',
    'exam_session': 'Dec 2025',
    'formatted_solution': '<strong>1. Panel Parameters & Load Formulation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Panel Dimensions: $L_1 = L_2 = 6.5\\text{ m}$; Slab thickness $t_s = 300\\text{ mm}$; '
                          'Drop $3.0\\text{ m} \\times 3.0\\text{ m} \\times 450\\text{ mm}$</li>\n'
                          '  <li>Column dia $D_{col} = 700\\text{ mm}$, Column head dia $D_c = 1000\\text{ mm}$ '
                          '($1.0\\text{ m}$)</li>\n'
                          '  <li>Materials: M20 concrete ($f_{ck} = 20\\text{ N/mm}^2$) and Fe 500 steel ($f_y = '
                          '500\\text{ N/mm}^2$)</li>\n'
                          '  <li>Design Loads:\n'
                          '    <br>&bull; Slab self-weight: $0.30 \\times 25 = 7.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Drop excess weight averaged over panel: $\\frac{(0.45 - 0.30) \\times 25 '
                          '\\times 9}{6.5^2} = 0.80\\text{ kN/m}^2$\n'
                          '    <br>&bull; Floor finish: $1.2\\text{ kN/m}^2$; Live Load: $7.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Factored Load: $w_u = 1.5 \\times (7.5 + 0.80 + 1.2 + 7.5) = 1.5 '
                          '\\times 17.0 = 25.5\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Design Moment $M_0$ & End-Span Distribution:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Clear Span $L_n = L_1 - D_c = 6.5 - 1.0 = 5.5\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ '
                          'm}$</li>\n'
                          '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 25.5 \\times 6.5 \\times 5.5 = 911.6\\text{ kN}$$\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{911.6 \\times 5.5}{8} = 626.7\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Moment Distribution for Exterior Panel with Braced/Monolithic Column (IS 456 Table '
                          '28):\n'
                          '    <br>&bull; Exterior Negative Moment: $M_{u, ext,-} = 0.26 M_0 = 0.26 \\times 626.7 = '
                          '162.9\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Positive (Span) Moment: $M_{u,+} = 0.52 M_0 = 0.52 \\times 626.7 = '
                          '325.9\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Interior Negative Moment: $M_{u, int,-} = 0.70 M_0 = 0.70 \\times 626.7 = '
                          '438.7\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Strip Allotment & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Width of Column Strip $= 0.5 L_2 = 3.25\\text{ m}$; Middle Strip $= 3.25\\text{ '
                          'm}$.</li>\n'
                          '  <li>Effective depths: In drop $d = 450 - 35 = 415\\text{ mm}$; In slab $d = 300 - 30 = '
                          '270\\text{ mm}$.</li>\n'
                          '  <li>Column Strip Interior Negative ($75\\%$ of $438.7 = 329.0\\text{ kN}\\cdot\\text{m}$ '
                          'at drop):\n'
                          '    $$A_{st} = \\frac{329.0 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 415} = '
                          '2024\\text{ mm}^2 \\implies 623\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia bars @ 150 mm c/c</strong> at top ($A_{st} = 1340\\text{ '
                          'mm}^2/\\text{m}$).</li>\n'
                          '  <li>Column Strip Positive Moment ($60\\%$ of $325.9 = 195.5\\text{ kN}\\cdot\\text{m}$ at '
                          'slab):\n'
                          '    $$A_{st} = \\frac{195.5 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 270} = '
                          '1851\\text{ mm}^2 \\implies 569\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia bars @ 140 mm c/c</strong> at bottom ($A_{st} = 808\\text{ '
                          'mm}^2/\\text{m}$).</li>\n'
                          '  <li>Middle Strip Span Moment ($40\\%$ of $325.9 = 130.4\\text{ kN}\\cdot\\text{m}$):\n'
                          '    $$A_{st} = \\frac{130.4 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 270} = '
                          '1234\\text{ mm}^2 \\implies 380\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia bars @ 200 mm c/c</strong> at bottom.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Exterior panels experience '
                          'eccentric unbalanced shear transfer into edge columns, necessitating closed stirrups in the '
                          'spandrel strip and 100% of top bars anchored with full development length into the exterior '
                          'column.</div>',
    'id': 'rcc_2025_q5_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (b) [OR]',
    'qno': 'Q.5 (b) [OR]',
    'question': 'Design the exterior panel of a flat slab with panel size 6.5 m x 6.5 m. The slab thickness is 300 mm '
                'and the drop panel is 3 m x 3 m with a thickness of 450 mm. The building is braced. Column diameter = '
                '700 mm and column head diameter = 1000 mm. Live load = 7.5 kN/m^2. Assume M20 concrete and Fe500 '
                'steel. Sketch the reinforcement details for the column strip and middle strip.',
    'rep_count': '2x',
    'rep_frequency': '2 of 5 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Panel Parameters & Load Formulation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Panel Dimensions: $L_1 = L_2 = 6.5\\text{ m}$; Slab thickness $t_s = 300\\text{ mm}$; Drop '
                '$3.0\\text{ m} \\times 3.0\\text{ m} \\times 450\\text{ mm}$</li>\n'
                '  <li>Column dia $D_{col} = 700\\text{ mm}$, Column head dia $D_c = 1000\\text{ mm}$ ($1.0\\text{ '
                'm}$)</li>\n'
                '  <li>Materials: M20 concrete ($f_{ck} = 20\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ '
                'N/mm}^2$)</li>\n'
                '  <li>Design Loads:\n'
                '    <br>&bull; Slab self-weight: $0.30 \\times 25 = 7.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Drop excess weight averaged over panel: $\\frac{(0.45 - 0.30) \\times 25 \\times '
                '9}{6.5^2} = 0.80\\text{ kN/m}^2$\n'
                '    <br>&bull; Floor finish: $1.2\\text{ kN/m}^2$; Live Load: $7.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Factored Load: $w_u = 1.5 \\times (7.5 + 0.80 + 1.2 + 7.5) = 1.5 \\times 17.0 = '
                '25.5\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Design Moment $M_0$ & End-Span Distribution:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Clear Span $L_n = L_1 - D_c = 6.5 - 1.0 = 5.5\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m}$</li>\n'
                '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                '    $$W = w_u \\times L_2 \\times L_n = 25.5 \\times 6.5 \\times 5.5 = 911.6\\text{ kN}$$\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{911.6 \\times 5.5}{8} = 626.7\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Moment Distribution for Exterior Panel with Braced/Monolithic Column (IS 456 Table 28):\n'
                '    <br>&bull; Exterior Negative Moment: $M_{u, ext,-} = 0.26 M_0 = 0.26 \\times 626.7 = 162.9\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Positive (Span) Moment: $M_{u,+} = 0.52 M_0 = 0.52 \\times 626.7 = 325.9\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Interior Negative Moment: $M_{u, int,-} = 0.70 M_0 = 0.70 \\times 626.7 = 438.7\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Strip Allotment & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Width of Column Strip $= 0.5 L_2 = 3.25\\text{ m}$; Middle Strip $= 3.25\\text{ m}$.</li>\n'
                '  <li>Effective depths: In drop $d = 450 - 35 = 415\\text{ mm}$; In slab $d = 300 - 30 = 270\\text{ '
                'mm}$.</li>\n'
                '  <li>Column Strip Interior Negative ($75\\%$ of $438.7 = 329.0\\text{ kN}\\cdot\\text{m}$ at drop):\n'
                '    $$A_{st} = \\frac{329.0 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 415} = 2024\\text{ '
                'mm}^2 \\implies 623\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia bars @ 150 mm c/c</strong> at top ($A_{st} = 1340\\text{ '
                'mm}^2/\\text{m}$).</li>\n'
                '  <li>Column Strip Positive Moment ($60\\%$ of $325.9 = 195.5\\text{ kN}\\cdot\\text{m}$ at slab):\n'
                '    $$A_{st} = \\frac{195.5 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 270} = 1851\\text{ '
                'mm}^2 \\implies 569\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia bars @ 140 mm c/c</strong> at bottom ($A_{st} = 808\\text{ '
                'mm}^2/\\text{m}$).</li>\n'
                '  <li>Middle Strip Span Moment ($40\\%$ of $325.9 = 130.4\\text{ kN}\\cdot\\text{m}$):\n'
                '    $$A_{st} = \\frac{130.4 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 270} = 1234\\text{ '
                'mm}^2 \\implies 380\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia bars @ 200 mm c/c</strong> at bottom.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Exterior panels experience eccentric '
                'unbalanced shear transfer into edge columns, necessitating closed stirrups in the spandrel strip and '
                '100% of top bars anchored with full development length into the exterior column.</div>',
    'topic': 'Flat Slab Exterior Panel Design',
    'topic_id': 'rcc_flat_slab_exterior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2025},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Dimensions & Material Specifications:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Cylindrical Wall: Diameter $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$; Height '
                          '$H = 5\\text{ m}$</li>\n'
                          '  <li>Top Dome: Rise $h_1 = 2.0\\text{ m}$; Radius $R_{top} = \\frac{5.5^2 + 2.0^2}{2 '
                          '\\times 2.0} = \\frac{34.25}{4} = 8.56\\text{ m}$</li>\n'
                          '  <li>Conical Dome: Top dia $11\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = '
                          '2\\text{ m} \\implies \\tan\\alpha = 1.0 \\implies \\alpha = 45^\\circ$</li>\n'
                          '  <li>Bottom Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.6\\text{ m} \\implies R_{bot} = '
                          '\\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = 4.63\\text{ m}$</li>\n'
                          '  <li>Materials: M25 concrete ($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, \\sigma_{ct} = '
                          '1.3\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face, '
                          '$190\\text{ N/mm}^2$ elsewhere).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Component-by-Component Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Component 1: Top Spherical Dome ($t_1 = 100\\text{ mm}$):</strong>\n'
                          '    <br>&bull; Self-weight + live load ($1.5\\text{ kN/m}^2$): $w = (0.10 \\times 25) + 1.5 '
                          '= 4.0\\text{ kN/m}^2$.\n'
                          '    <br>&bull; Semi-central angle: $\\sin\\theta_1 = \\frac{5.5}{8.56} = 0.6425 \\implies '
                          '\\theta_1 = 40.0^\\circ, \\cos\\theta_1 = 0.766$.\n'
                          '    <br>&bull; Meridional Thrust at springing:\n'
                          '    $$T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 \\times 8.56}{1 + 0.766} = '
                          '19.39\\text{ kN/m}$$\n'
                          '    <br>&bull; Meridional Compressive Stress: $\\sigma = \\frac{19.39 \\times 10^3}{1000 '
                          '\\times 100} = 0.194\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe].\n'
                          '    <br>&bull; Reinforcement: Minimum $0.24\\% = 240\\text{ mm}^2/\\text{m}$. Provide '
                          '<strong>8 mm dia bars @ 180 mm c/c</strong> both ways in mesh.</li>\n'
                          '  <li><strong>Component 2: Top Ring Beam ($B_1$ at top of cylindrical wall):</strong>\n'
                          '    <br>&bull; Inward horizontal thrust: $H_1 = T_1 \\cos\\theta_1 = 19.39 \\times 0.766 = '
                          '14.85\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Tension: $T = H_1 \\times \\frac{D}{2} = 14.85 \\times 5.5 = '
                          '81.68\\text{ kN}$.\n'
                          '    <br>&bull; Steel required: $A_{st} = \\frac{81.68 \\times 10^3}{130} = 628\\text{ '
                          'mm}^2$. Provide <strong>4 nos. 16 mm dia bars</strong> ($A_{st} = 804\\text{ mm}^2$).\n'
                          '    <br>&bull; Size of Beam: $b \\times D = 300\\text{ mm} \\times 350\\text{ mm}$ with 8 '
                          'mm 2-legged stirrups @ 200 mm c/c.</li>\n'
                          '  <li><strong>Component 3: Cylindrical Wall ($H = 5\\text{ m}, D = 11\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 '
                          '\\times 5.0 \\times 5.5 = 275\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Steel: $A_{st} = \\frac{275 \\times 10^3}{130} = 2115\\text{ '
                          'mm}^2/\\text{m}$.\n'
                          '    <br>&bull; Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> '
                          '($A_{st, prov} = 2234\\text{ mm}^2/\\text{m}$).\n'
                          '    <br>&bull; Wall thickness: $t = 30 H + 50 = 200\\text{ mm}$. Check uncracked tensile '
                          'stress:\n'
                          '    $$\\sigma_{ct} = \\frac{275000}{1000 \\times 200 + 10 \\times 2234} = 1.23\\text{ '
                          'N/mm}^2 < 1.3\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                          '  <li><strong>Component 4: Conical Dome ($t_c = 250\\text{ mm}, \\alpha = '
                          '45^\\circ$):</strong>\n'
                          '    <br>&bull; Transports total accumulated superstructure load ($W_T \\approx 7850\\text{ '
                          'kN}$) into inward radial thrust.\n'
                          '    <br>&bull; Meridional thrust at base: $T_m = \\frac{W_T}{\\pi D_0 \\sin\\alpha} = '
                          '\\frac{7850}{\\pi \\times 7 \\times 0.7071} = 505\\text{ kN/m}$.\n'
                          '    <br>&bull; Meridional Compressive Stress: $\\sigma = \\frac{505 \\times 10^3}{1000 '
                          '\\times 250} = 2.02\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. Provide <strong>12 mm '
                          'dia bars @ 150 mm c/c</strong> along the slope.</li>\n'
                          '  <li><strong>Component 5: Bottom Spherical Dome ($t_b = 160\\text{ mm}, R_2 = 4.63\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Carries vertical water column above ($h_w \\approx 5 + 2 = 7\\text{ m}$) '
                          '$\\implies w = 70 + (0.16 \\times 25) = 74\\text{ kN/m}^2$.\n'
                          '    <br>&bull; Meridional thrust at springing: $T_2 = \\frac{w R_2}{1 + \\cos\\theta_2} = '
                          '\\frac{74 \\times 4.63}{1 + 0.6543} = 207\\text{ kN/m}$.\n'
                          '    <br>&bull; Provide <strong>10 mm dia bars @ 150 mm c/c</strong> both ways.</li>\n'
                          '  <li><strong>Component 6: Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Net inward radial thrust $= 307.8\\text{ kN/m} \\implies$ Hoop Compression '
                          '$= 1077\\text{ kN}$.\n'
                          '    <br>&bull; Beam Size: <strong>$600\\text{ mm} \\times 900\\text{ mm}$</strong> with '
                          '<strong>8 nos. 25 mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Intze tanks are the most '
                          'economical elevated reservoir design in India because balancing outward dome thrust with '
                          'inward conical thrust drastically reduces ring beam sizes.</div>',
    'id': 'rcc_2024_q1_main',
    'is_or': False,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1',
    'qno': 'Q.1',
    'question': 'Design the super structure of an Intze water tank with cylindrical walls of 11 m diameter and 5 m '
                'height. The rise of top and bottom dome is 2 m and 1.6 m respectively. The vertical height of conical '
                'dome is 2 m and diameter of ring girder at the junction of conical and bottom spherical dome is 7 m. '
                'Sketch the reinforcement details.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Material Specifications:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Cylindrical Wall: Diameter $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$; Height $H = '
                '5\\text{ m}$</li>\n'
                '  <li>Top Dome: Rise $h_1 = 2.0\\text{ m}$; Radius $R_{top} = \\frac{5.5^2 + 2.0^2}{2 \\times 2.0} = '
                '\\frac{34.25}{4} = 8.56\\text{ m}$</li>\n'
                '  <li>Conical Dome: Top dia $11\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = 2\\text{ m} '
                '\\implies \\tan\\alpha = 1.0 \\implies \\alpha = 45^\\circ$</li>\n'
                '  <li>Bottom Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.6\\text{ m} \\implies R_{bot} = \\frac{3.5^2 '
                '+ 1.6^2}{2 \\times 1.6} = 4.63\\text{ m}$</li>\n'
                '  <li>Materials: M25 concrete ($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ '
                'N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face, $190\\text{ N/mm}^2$ '
                'elsewhere).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Component-by-Component Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Component 1: Top Spherical Dome ($t_1 = 100\\text{ mm}$):</strong>\n'
                '    <br>&bull; Self-weight + live load ($1.5\\text{ kN/m}^2$): $w = (0.10 \\times 25) + 1.5 = '
                '4.0\\text{ kN/m}^2$.\n'
                '    <br>&bull; Semi-central angle: $\\sin\\theta_1 = \\frac{5.5}{8.56} = 0.6425 \\implies \\theta_1 = '
                '40.0^\\circ, \\cos\\theta_1 = 0.766$.\n'
                '    <br>&bull; Meridional Thrust at springing:\n'
                '    $$T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 \\times 8.56}{1 + 0.766} = '
                '19.39\\text{ kN/m}$$\n'
                '    <br>&bull; Meridional Compressive Stress: $\\sigma = \\frac{19.39 \\times 10^3}{1000 \\times 100} '
                '= 0.194\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe].\n'
                '    <br>&bull; Reinforcement: Minimum $0.24\\% = 240\\text{ mm}^2/\\text{m}$. Provide <strong>8 mm '
                'dia bars @ 180 mm c/c</strong> both ways in mesh.</li>\n'
                '  <li><strong>Component 2: Top Ring Beam ($B_1$ at top of cylindrical wall):</strong>\n'
                '    <br>&bull; Inward horizontal thrust: $H_1 = T_1 \\cos\\theta_1 = 19.39 \\times 0.766 = '
                '14.85\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop Tension: $T = H_1 \\times \\frac{D}{2} = 14.85 \\times 5.5 = 81.68\\text{ kN}$.\n'
                '    <br>&bull; Steel required: $A_{st} = \\frac{81.68 \\times 10^3}{130} = 628\\text{ mm}^2$. Provide '
                '<strong>4 nos. 16 mm dia bars</strong> ($A_{st} = 804\\text{ mm}^2$).\n'
                '    <br>&bull; Size of Beam: $b \\times D = 300\\text{ mm} \\times 350\\text{ mm}$ with 8 mm 2-legged '
                'stirrups @ 200 mm c/c.</li>\n'
                '  <li><strong>Component 3: Cylindrical Wall ($H = 5\\text{ m}, D = 11\\text{ m}$):</strong>\n'
                '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 \\times 5.0 '
                '\\times 5.5 = 275\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop Steel: $A_{st} = \\frac{275 \\times 10^3}{130} = 2115\\text{ mm}^2/\\text{m}$.\n'
                '    <br>&bull; Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> ($A_{st, '
                'prov} = 2234\\text{ mm}^2/\\text{m}$).\n'
                '    <br>&bull; Wall thickness: $t = 30 H + 50 = 200\\text{ mm}$. Check uncracked tensile stress:\n'
                '    $$\\sigma_{ct} = \\frac{275000}{1000 \\times 200 + 10 \\times 2234} = 1.23\\text{ N/mm}^2 < '
                '1.3\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                '  <li><strong>Component 4: Conical Dome ($t_c = 250\\text{ mm}, \\alpha = 45^\\circ$):</strong>\n'
                '    <br>&bull; Transports total accumulated superstructure load ($W_T \\approx 7850\\text{ kN}$) into '
                'inward radial thrust.\n'
                '    <br>&bull; Meridional thrust at base: $T_m = \\frac{W_T}{\\pi D_0 \\sin\\alpha} = '
                '\\frac{7850}{\\pi \\times 7 \\times 0.7071} = 505\\text{ kN/m}$.\n'
                '    <br>&bull; Meridional Compressive Stress: $\\sigma = \\frac{505 \\times 10^3}{1000 \\times 250} = '
                '2.02\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. Provide <strong>12 mm dia bars @ 150 mm '
                'c/c</strong> along the slope.</li>\n'
                '  <li><strong>Component 5: Bottom Spherical Dome ($t_b = 160\\text{ mm}, R_2 = 4.63\\text{ '
                'm}$):</strong>\n'
                '    <br>&bull; Carries vertical water column above ($h_w \\approx 5 + 2 = 7\\text{ m}$) $\\implies w '
                '= 70 + (0.16 \\times 25) = 74\\text{ kN/m}^2$.\n'
                '    <br>&bull; Meridional thrust at springing: $T_2 = \\frac{w R_2}{1 + \\cos\\theta_2} = \\frac{74 '
                '\\times 4.63}{1 + 0.6543} = 207\\text{ kN/m}$.\n'
                '    <br>&bull; Provide <strong>10 mm dia bars @ 150 mm c/c</strong> both ways.</li>\n'
                '  <li><strong>Component 6: Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7\\text{ '
                'm}$):</strong>\n'
                '    <br>&bull; Net inward radial thrust $= 307.8\\text{ kN/m} \\implies$ Hoop Compression $= '
                '1077\\text{ kN}$.\n'
                '    <br>&bull; Beam Size: <strong>$600\\text{ mm} \\times 900\\text{ mm}$</strong> with <strong>8 '
                'nos. 25 mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Intze tanks are the most economical '
                'elevated reservoir design in India because balancing outward dome thrust with inward conical thrust '
                'drastically reduces ring beam sizes.</div>',
    'topic': 'Intze Water Tank Complete Superstructure Design',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Storage Capacity & Bunker Dimensions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $W = 1000\\text{ kN}$; Stored Material (Cement): Density $\\gamma = '
                          '14.6\\text{ kN/m}^3$</li>\n'
                          '  <li>Coefficient of internal friction: $\\mu = \\tan\\phi = 0.321 \\implies \\phi = '
                          '17.8^\\circ \\approx 18^\\circ$</li>\n'
                          '  <li>Surcharge angle: $\\beta = 20^\\circ \\approx \\phi$. Surcharged Rankine active '
                          'coefficient:\n'
                          '    $$K_a = \\cos\\beta \\frac{\\cos\\beta - \\sqrt{\\cos^2\\beta - '
                          '\\cos^2\\phi}}{\\cos\\beta + \\sqrt{\\cos^2\\beta - \\cos^2\\phi}} \\approx \\cos\\phi '
                          '\\approx \\cos 18^\\circ = 0.951$$</li>\n'
                          '  <li>Volume required: $V = \\frac{W}{\\gamma} = \\frac{1000}{14.6} = 68.5\\text{ '
                          'm}^3$</li>\n'
                          '  <li>Assume square plan: $a \\times a = 3.6\\text{ m} \\times 3.6\\text{ m}$ ($A = '
                          '12.96\\text{ m}^2$)</li>\n'
                          '  <li>Hopper depth ($h_h$): With discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ '
                          'and slope $\\theta = 45^\\circ$:\n'
                          '    $$h_h = \\frac{3.6 - 0.5}{2} = 1.55\\text{ m}$$\n'
                          '    $$V_{hopper} = \\frac{1.55}{3} [3.6^2 + 0.5^2 + 3.6 \\times 0.5] = 0.517 [12.96 + 0.25 '
                          '+ 1.8] = 7.76\\text{ m}^3$$</li>\n'
                          '  <li>Volume in vertical portion: $V_v = 68.5 - 7.76 = 60.74\\text{ m}^3$</li>\n'
                          '  <li>Vertical wall height:\n'
                          '    $$H_v = \\frac{V_v}{A} = \\frac{60.74}{12.96} = 4.69\\text{ m} \\approx 4.8\\text{ '
                          'm}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Lateral Pressures & Wall Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum horizontal pressure at base of vertical wall ($h = 4.8\\text{ m}$):\n'
                          '    $$p_h = K_a \\gamma H_v = 0.951 \\times 14.6 \\times 4.8 = 66.65\\text{ kN/m}^2$$</li>\n'
                          '  <li>Fixed End Moment at corners of continuous square frame:\n'
                          '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{66.65 \\times 3.6^2}{12} = 71.98\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Mid-span Positive Moment:\n'
                          '    $$M_{mid} = \\frac{p_h a^2}{24} = \\frac{66.65 \\times 3.6^2}{24} = 35.99\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Direct Tension in wall per metre height:\n'
                          '    $$T = p_h \\times \\frac{a}{2} = 66.65 \\times 1.8 = 119.97\\text{ kN}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Wall thickness: $t = 200\\text{ mm}$ ($d = 165\\text{ mm}$).</li>\n'
                          '  <li>Tensile steel at corner ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ '
                          'N/mm}^2$):\n'
                          '    $$A_{st, corner} = \\frac{M}{\\sigma_{st} \\cdot j \\cdot d} + \\frac{T}{\\sigma_{st}} '
                          '= \\frac{71.98 \\times 10^6}{130 \\times 0.85 \\times 165} + \\frac{119.97 \\times '
                          '10^3}{130} = 3949 + 923 = 4872\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>20 mm dia bars @ 120 mm c/c on both faces</strong> ($A_{st, prov} = '
                          '5236\\text{ mm}^2/\\text{m}$) at corner haunches.</li>\n'
                          '  <li>Mid-span outer steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong> ($A_{st} = '
                          '1436\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Vertical steel: Minimum $0.24\\% = 480\\text{ mm}^2/\\text{m} \\implies$ <strong>10 '
                          'mm dia bars @ 160 mm c/c</strong> on both faces.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Cement has a tendency to pack '
                          'under high overburden pressure; hoppers must be lined with low-friction tiles or '
                          'ultra-high-molecular-weight polyethylene liners to avoid arching.</div>',
    'id': 'rcc_2024_q1_or1_a',
    'is_or': True,
    'marks': 17,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 1(a)]',
    'qno': 'Q.1 [OR 1(a)]',
    'question': 'Design a RCC square bunker to store 1000 kN of cement surcharged at 20°. The density of cement is '
                '14.6 kN/m³ and its coefficient of internal friction is 0.321. Sketch the reinforcement detail.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Storage Capacity & Bunker Dimensions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $W = 1000\\text{ kN}$; Stored Material (Cement): Density $\\gamma = 14.6\\text{ '
                'kN/m}^3$</li>\n'
                '  <li>Coefficient of internal friction: $\\mu = \\tan\\phi = 0.321 \\implies \\phi = 17.8^\\circ '
                '\\approx 18^\\circ$</li>\n'
                '  <li>Surcharge angle: $\\beta = 20^\\circ \\approx \\phi$. Surcharged Rankine active coefficient:\n'
                '    $$K_a = \\cos\\beta \\frac{\\cos\\beta - \\sqrt{\\cos^2\\beta - \\cos^2\\phi}}{\\cos\\beta + '
                '\\sqrt{\\cos^2\\beta - \\cos^2\\phi}} \\approx \\cos\\phi \\approx \\cos 18^\\circ = 0.951$$</li>\n'
                '  <li>Volume required: $V = \\frac{W}{\\gamma} = \\frac{1000}{14.6} = 68.5\\text{ m}^3$</li>\n'
                '  <li>Assume square plan: $a \\times a = 3.6\\text{ m} \\times 3.6\\text{ m}$ ($A = 12.96\\text{ '
                'm}^2$)</li>\n'
                '  <li>Hopper depth ($h_h$): With discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ and slope '
                '$\\theta = 45^\\circ$:\n'
                '    $$h_h = \\frac{3.6 - 0.5}{2} = 1.55\\text{ m}$$\n'
                '    $$V_{hopper} = \\frac{1.55}{3} [3.6^2 + 0.5^2 + 3.6 \\times 0.5] = 0.517 [12.96 + 0.25 + 1.8] = '
                '7.76\\text{ m}^3$$</li>\n'
                '  <li>Volume in vertical portion: $V_v = 68.5 - 7.76 = 60.74\\text{ m}^3$</li>\n'
                '  <li>Vertical wall height:\n'
                '    $$H_v = \\frac{V_v}{A} = \\frac{60.74}{12.96} = 4.69\\text{ m} \\approx 4.8\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Lateral Pressures & Wall Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum horizontal pressure at base of vertical wall ($h = 4.8\\text{ m}$):\n'
                '    $$p_h = K_a \\gamma H_v = 0.951 \\times 14.6 \\times 4.8 = 66.65\\text{ kN/m}^2$$</li>\n'
                '  <li>Fixed End Moment at corners of continuous square frame:\n'
                '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{66.65 \\times 3.6^2}{12} = 71.98\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Mid-span Positive Moment:\n'
                '    $$M_{mid} = \\frac{p_h a^2}{24} = \\frac{66.65 \\times 3.6^2}{24} = 35.99\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Direct Tension in wall per metre height:\n'
                '    $$T = p_h \\times \\frac{a}{2} = 66.65 \\times 1.8 = 119.97\\text{ kN}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Wall thickness: $t = 200\\text{ mm}$ ($d = 165\\text{ mm}$).</li>\n'
                '  <li>Tensile steel at corner ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, corner} = \\frac{M}{\\sigma_{st} \\cdot j \\cdot d} + \\frac{T}{\\sigma_{st}} = '
                '\\frac{71.98 \\times 10^6}{130 \\times 0.85 \\times 165} + \\frac{119.97 \\times 10^3}{130} = 3949 + '
                '923 = 4872\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>20 mm dia bars @ 120 mm c/c on both faces</strong> ($A_{st, prov} = 5236\\text{ '
                'mm}^2/\\text{m}$) at corner haunches.</li>\n'
                '  <li>Mid-span outer steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong> ($A_{st} = '
                '1436\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Vertical steel: Minimum $0.24\\% = 480\\text{ mm}^2/\\text{m} \\implies$ <strong>10 mm dia bars '
                '@ 160 mm c/c</strong> on both faces.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Cement has a tendency to pack under high '
                'overburden pressure; hoppers must be lined with low-friction tiles or ultra-high-molecular-weight '
                'polyethylene liners to avoid arching.</div>',
    'topic': 'RCC Square Bunker Design for Cement',
    'topic_id': 'rcc_bunker_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_silo_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Differential Slice Equilibrium Formulation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Consider a thin horizontal slice of granular material in a deep cylindrical bin of '
                          'cross-sectional area $A$, perimeter $U$, and hydraulic radius $r = \\frac{A}{U}$:\n'
                          '    <br>&bull; Thickness of slice $= dh$, at depth $h$ below the top surface.\n'
                          '    <br>&bull; Vertical pressure acting on top face $= p_v$ (downward).\n'
                          '    <br>&bull; Vertical pressure acting on bottom face $= p_v + dp_v$ (upward).\n'
                          '    <br>&bull; Downward gravity weight of the slice $= w \\cdot A \\cdot dh$ (where $w$ is '
                          'unit weight of stored material).\n'
                          "    <br>&bull; Upward frictional resistance along the perimeter $= \\mu' \\cdot p_h \\cdot "
                          "U \\cdot dh$ (where $\\mu'$ is coefficient of wall friction and $p_h$ is lateral "
                          'pressure).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Vertical Force Balance:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Equating vertical forces on the element ($\\sum F_v = 0$):\n'
                          "    $$p_v A + w A dh = (p_v + dp_v) A + \\mu' p_h U dh$$</li>\n"
                          '  <li>Canceling $p_v A$ and dividing through by $A dh$:\n'
                          "    $$w - \\frac{dp_v}{dh} - \\mu' p_h \\frac{U}{A} = 0$$</li>\n"
                          '  <li>Substitute hydraulic radius $r = \\frac{A}{U} \\implies \\frac{U}{A} = '
                          '\\frac{1}{r}$:\n'
                          "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' p_h}{r}$$</li>\n"
                          "  <li>Using Janssen's pressure ratio $K = \\frac{p_h}{p_v} \\implies p_h = K p_v$:\n"
                          "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' K}{r} p_v$$</li>\n"
                          '</ul>\n'
                          '\n'
                          '<strong>3. Differential Equation Solution & Boundary Condition:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Rearranging into standard first-order separable form:\n'
                          "    $$\\frac{dp_v}{w - \\frac{\\mu' K}{r} p_v} = dh$$</li>\n"
                          '  <li>Integrating both sides:\n'
                          "    $$-\\frac{r}{\\mu' K} \\ln\\left( w - \\frac{\\mu' K}{r} p_v \\right) = h + C$$</li>\n"
                          '  <li>Applying Boundary Condition at top surface: At $h = 0$, $p_v = 0$:\n'
                          "    $$C = -\\frac{r}{\\mu' K} \\ln(w)$$</li>\n"
                          '  <li>Substituting $C$ back into the integral:\n'
                          "    $$\\ln\\left( \\frac{w - \\frac{\\mu' K}{r} p_v}{w} \\right) = -\\frac{\\mu' K h}{r}$$\n"
                          "    $$1 - \\frac{\\mu' K}{r w} p_v = e^{-\\frac{\\mu' K h}{r}}$$\n"
                          "    $$p_v = \\frac{w r}{\\mu' K} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
                          "  <li>Since $p_h = K p_v$, multiplying by $K$ yields the final Janssen's horizontal stress "
                          'formula:\n'
                          "    $$p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> As depth $h \\to \\infty$, the '
                          "exponential term vanishes and $p_h \\to \\frac{w r}{\\mu'}$, proving that deep silos reach "
                          'a constant limiting lateral pressure regardless of additional height.</div>',
    'id': 'rcc_2024_q1_or1_b',
    'is_or': True,
    'marks': 17,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.3.1'},
    'pi': '1.3.1',
    'q_no': 'Q.1 [OR 1(b)]',
    'qno': 'Q.1 [OR 1(b)]',
    'question': "Using Janssen's theory, derive that the horizontal stress intensity for the bin is given by:\n"
                "p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]",
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Differential Slice Equilibrium Formulation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Consider a thin horizontal slice of granular material in a deep cylindrical bin of '
                'cross-sectional area $A$, perimeter $U$, and hydraulic radius $r = \\frac{A}{U}$:\n'
                '    <br>&bull; Thickness of slice $= dh$, at depth $h$ below the top surface.\n'
                '    <br>&bull; Vertical pressure acting on top face $= p_v$ (downward).\n'
                '    <br>&bull; Vertical pressure acting on bottom face $= p_v + dp_v$ (upward).\n'
                '    <br>&bull; Downward gravity weight of the slice $= w \\cdot A \\cdot dh$ (where $w$ is unit '
                'weight of stored material).\n'
                "    <br>&bull; Upward frictional resistance along the perimeter $= \\mu' \\cdot p_h \\cdot U \\cdot "
                "dh$ (where $\\mu'$ is coefficient of wall friction and $p_h$ is lateral pressure).</li>\n"
                '</ul>\n'
                '\n'
                '<strong>2. Vertical Force Balance:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Equating vertical forces on the element ($\\sum F_v = 0$):\n'
                "    $$p_v A + w A dh = (p_v + dp_v) A + \\mu' p_h U dh$$</li>\n"
                '  <li>Canceling $p_v A$ and dividing through by $A dh$:\n'
                "    $$w - \\frac{dp_v}{dh} - \\mu' p_h \\frac{U}{A} = 0$$</li>\n"
                '  <li>Substitute hydraulic radius $r = \\frac{A}{U} \\implies \\frac{U}{A} = \\frac{1}{r}$:\n'
                "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' p_h}{r}$$</li>\n"
                "  <li>Using Janssen's pressure ratio $K = \\frac{p_h}{p_v} \\implies p_h = K p_v$:\n"
                "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' K}{r} p_v$$</li>\n"
                '</ul>\n'
                '\n'
                '<strong>3. Differential Equation Solution & Boundary Condition:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Rearranging into standard first-order separable form:\n'
                "    $$\\frac{dp_v}{w - \\frac{\\mu' K}{r} p_v} = dh$$</li>\n"
                '  <li>Integrating both sides:\n'
                "    $$-\\frac{r}{\\mu' K} \\ln\\left( w - \\frac{\\mu' K}{r} p_v \\right) = h + C$$</li>\n"
                '  <li>Applying Boundary Condition at top surface: At $h = 0$, $p_v = 0$:\n'
                "    $$C = -\\frac{r}{\\mu' K} \\ln(w)$$</li>\n"
                '  <li>Substituting $C$ back into the integral:\n'
                "    $$\\ln\\left( \\frac{w - \\frac{\\mu' K}{r} p_v}{w} \\right) = -\\frac{\\mu' K h}{r}$$\n"
                "    $$1 - \\frac{\\mu' K}{r w} p_v = e^{-\\frac{\\mu' K h}{r}}$$\n"
                "    $$p_v = \\frac{w r}{\\mu' K} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
                "  <li>Since $p_h = K p_v$, multiplying by $K$ yields the final Janssen's horizontal stress formula:\n"
                "    $$p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> As depth $h \\to \\infty$, the '
                "exponential term vanishes and $p_h \\to \\frac{w r}{\\mu'}$, proving that deep silos reach a constant "
                'limiting lateral pressure regardless of additional height.</div>',
    'topic': "Janssen's Horizontal Stress Intensity Derivation",
    'topic_id': 'rcc_silo_design',
    'type': 'Derivation',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_underground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Design Conditions & Critical Loading States:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Dimensions: $L = 10\\text{ m}, B = 4\\text{ m}, H = 3.5\\text{ m}$, Freeboard $FB = '
                          '0.3\\text{ m} \\implies$ Water depth $h = 3.2\\text{ m}$</li>\n'
                          '  <li>Soil & Groundwater: $\\gamma_{dry} = 17\\text{ kN/m}^3, \\phi = 30^\\circ \\implies '
                          'K_a = \\frac{1 - \\sin 30^\\circ}{1 + \\sin 30^\\circ} = \\frac{1}{3}$. Saturated soil '
                          "density $\\gamma_{sat} \\approx 20\\text{ kN/m}^3 \\implies \\gamma' = 20 - 10 = 10\\text{ "
                          'kN/m}^3$. Water table at ground level.</li>\n'
                          '  <li>Two Critical Design Cases:\n'
                          '    <br>&bull; <em>Case A (Tank Full, No Earth Outside):</em> Hydrostatic water pressure '
                          'inside $p = \\gamma_w h = 10 \\times 3.2 = 32\\text{ kN/m}^2$.\n'
                          '    <br>&bull; <em>Case B (Tank Empty, Full Saturated Earth Pressure Outside):</em>\n'
                          "    $$p_{ext} = K_a \\gamma' H + \\gamma_w H = \\left(\\frac{1}{3} \\times 10 \\times "
                          '3.5\\right) + (10 \\times 3.5) = 11.67 + 35.0 = 46.67\\text{ kN/m}^2$$\n'
                          '    Case B produces the maximum inward bending moment and governs wall thickness!</li>\n'
                          '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{10}{4} = 2.5 > 2.0 \\implies$ Long wall behaves '
                          'as a vertical cantilever fixed at base raft; Short wall spans horizontally between long '
                          'walls.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Structural Analysis of Long Walls ($L = 10\\text{ m}$, Cantilever '
                          'Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Because $L/B > 2$, long wall acts as a vertical cantilever of height $H = 3.5\\text{ '
                          'm}$.</li>\n'
                          '  <li>Maximum Inward Bending Moment at Base (Case B, Tank Empty):\n'
                          "    $$M_{cant} = \\frac{1}{6} K_a \\gamma' H^3 + \\frac{1}{6} \\gamma_w H^3 = \\frac{1}{6} "
                          'p_{ext} H^2 = \\frac{1}{6} \\times 46.67 \\times 3.5^2 = 95.28\\text{ '
                          'kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Maximum Outward Moment at Base (Case A, Tank Full):\n'
                          '    $$M_{int} = \\frac{1}{6} \\gamma_w h^3 = \\frac{1}{6} \\times 10 \\times 3.2^3 = '
                          '54.61\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Effective Depth required on uncracked basis ($Q = 1.15\\text{ N/mm}^2$):\n'
                          '    $$d = \\sqrt{\\frac{95.28 \\times 10^6}{1000 \\times 1.15}} = 287.8\\text{ mm} '
                          '\\implies \\text{Adopt overall thickness } D = 350\\text{ mm } (d = 310\\text{ mm})$$</li>\n'
                          '  <li>Vertical Tensile Reinforcement at base of long wall (Inside face for Case B):\n'
                          '    $$A_{st} = \\frac{M_{cant}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{95.28 \\times '
                          '10^6}{130 \\times 0.85 \\times 310} = 2781\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>20 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 2856\\text{ '
                          'mm}^2/\\text{m}$) on inner face.</li>\n'
                          '  <li>Vertical Steel on Outer face (for Case A full water):\n'
                          '    $$A_{st} = \\frac{54.61 \\times 10^6}{130 \\times 0.85 \\times 310} = 1594\\text{ '
                          'mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia vertical bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
                          'mm}^2/\\text{m}$) on outer face.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Short Wall Analysis ($B = 4\\text{ m}$, Horizontal Beam Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Short wall is supported at ends by long walls; spans horizontally with $B = 4\\text{ '
                          'm}$.</li>\n'
                          '  <li>Effective lateral pressure at mid-height ($y = 1.75\\text{ m}$):\n'
                          "    $$p = K_a \\gamma' y + \\gamma_w y = \\left(\\frac{1}{3} \\times 10 \\times "
                          '1.75\\right) + (10 \\times 1.75) = 23.33\\text{ kN/m}^2$$</li>\n'
                          '  <li>Corner Support Moment:\n'
                          '    $$M_{corner} = \\frac{p B^2}{12} = \\frac{23.33 \\times 4^2}{12} = 31.11\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Mid-span Moment:\n'
                          '    $$M_{mid} = \\frac{p B^2}{24} = \\frac{23.33 \\times 4^2}{24} = 15.55\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Horizontal Steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong> at corners and '
                          '<strong>12 mm dia bars @ 150 mm c/c</strong> at mid-span.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Uplift Stability Check:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total upward hydrostatic buoyant force on base raft ($10.7\\text{ m} \\times '
                          '4.7\\text{ m} \\times 3.5\\text{ m}$):\n'
                          '    $$F_{buoyancy} = 10.7 \\times 4.7 \\times 3.5 \\times 10 = 1760.1\\text{ kN}$$</li>\n'
                          '  <li>Self-weight of empty tank (walls + base raft $450\\text{ mm}$ + roof slab $150\\text{ '
                          'mm}$):\n'
                          '    $$W_{empty} \\approx 2150\\text{ kN} > 1.2 \\times F_{buoyancy} \\implies \\text{Safe '
                          'against hydraulic floatation without anchors.}$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> When water table rises to '
                          'ground level, total lateral pressure increases more than threefold due to full hydrostatic '
                          'water head plus submerged buoyant earth pressure.</div>',
    'id': 'rcc_2024_q1_or2',
    'is_or': True,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 2]',
    'qno': 'Q.1 [OR 2]',
    'question': 'Design underground rectangular water tank of dimensions 10 m * 4 m * 3.5 m with free board of 0.3 m. '
                'The dry density of soil is 17 kN/m³ and angle of internal friction is 30°. Water level is going up to '
                'ground. Use M25 grade of concrete and Fe415 steel. Sketch the reinforcement details.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Design Conditions & Critical Loading States:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Dimensions: $L = 10\\text{ m}, B = 4\\text{ m}, H = 3.5\\text{ m}$, Freeboard $FB = 0.3\\text{ '
                'm} \\implies$ Water depth $h = 3.2\\text{ m}$</li>\n'
                '  <li>Soil & Groundwater: $\\gamma_{dry} = 17\\text{ kN/m}^3, \\phi = 30^\\circ \\implies K_a = '
                '\\frac{1 - \\sin 30^\\circ}{1 + \\sin 30^\\circ} = \\frac{1}{3}$. Saturated soil density '
                "$\\gamma_{sat} \\approx 20\\text{ kN/m}^3 \\implies \\gamma' = 20 - 10 = 10\\text{ kN/m}^3$. Water "
                'table at ground level.</li>\n'
                '  <li>Two Critical Design Cases:\n'
                '    <br>&bull; <em>Case A (Tank Full, No Earth Outside):</em> Hydrostatic water pressure inside $p = '
                '\\gamma_w h = 10 \\times 3.2 = 32\\text{ kN/m}^2$.\n'
                '    <br>&bull; <em>Case B (Tank Empty, Full Saturated Earth Pressure Outside):</em>\n'
                "    $$p_{ext} = K_a \\gamma' H + \\gamma_w H = \\left(\\frac{1}{3} \\times 10 \\times 3.5\\right) + "
                '(10 \\times 3.5) = 11.67 + 35.0 = 46.67\\text{ kN/m}^2$$\n'
                '    Case B produces the maximum inward bending moment and governs wall thickness!</li>\n'
                '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{10}{4} = 2.5 > 2.0 \\implies$ Long wall behaves as a '
                'vertical cantilever fixed at base raft; Short wall spans horizontally between long walls.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Structural Analysis of Long Walls ($L = 10\\text{ m}$, Cantilever Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Because $L/B > 2$, long wall acts as a vertical cantilever of height $H = 3.5\\text{ m}$.</li>\n'
                '  <li>Maximum Inward Bending Moment at Base (Case B, Tank Empty):\n'
                "    $$M_{cant} = \\frac{1}{6} K_a \\gamma' H^3 + \\frac{1}{6} \\gamma_w H^3 = \\frac{1}{6} p_{ext} "
                'H^2 = \\frac{1}{6} \\times 46.67 \\times 3.5^2 = 95.28\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Maximum Outward Moment at Base (Case A, Tank Full):\n'
                '    $$M_{int} = \\frac{1}{6} \\gamma_w h^3 = \\frac{1}{6} \\times 10 \\times 3.2^3 = 54.61\\text{ '
                'kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Effective Depth required on uncracked basis ($Q = 1.15\\text{ N/mm}^2$):\n'
                '    $$d = \\sqrt{\\frac{95.28 \\times 10^6}{1000 \\times 1.15}} = 287.8\\text{ mm} \\implies '
                '\\text{Adopt overall thickness } D = 350\\text{ mm } (d = 310\\text{ mm})$$</li>\n'
                '  <li>Vertical Tensile Reinforcement at base of long wall (Inside face for Case B):\n'
                '    $$A_{st} = \\frac{M_{cant}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{95.28 \\times 10^6}{130 '
                '\\times 0.85 \\times 310} = 2781\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>20 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 2856\\text{ '
                'mm}^2/\\text{m}$) on inner face.</li>\n'
                '  <li>Vertical Steel on Outer face (for Case A full water):\n'
                '    $$A_{st} = \\frac{54.61 \\times 10^6}{130 \\times 0.85 \\times 310} = 1594\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia vertical bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
                'mm}^2/\\text{m}$) on outer face.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Short Wall Analysis ($B = 4\\text{ m}$, Horizontal Beam Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Short wall is supported at ends by long walls; spans horizontally with $B = 4\\text{ m}$.</li>\n'
                '  <li>Effective lateral pressure at mid-height ($y = 1.75\\text{ m}$):\n'
                "    $$p = K_a \\gamma' y + \\gamma_w y = \\left(\\frac{1}{3} \\times 10 \\times 1.75\\right) + (10 "
                '\\times 1.75) = 23.33\\text{ kN/m}^2$$</li>\n'
                '  <li>Corner Support Moment:\n'
                '    $$M_{corner} = \\frac{p B^2}{12} = \\frac{23.33 \\times 4^2}{12} = 31.11\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Mid-span Moment:\n'
                '    $$M_{mid} = \\frac{p B^2}{24} = \\frac{23.33 \\times 4^2}{24} = 15.55\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Horizontal Steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong> at corners and '
                '<strong>12 mm dia bars @ 150 mm c/c</strong> at mid-span.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Uplift Stability Check:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total upward hydrostatic buoyant force on base raft ($10.7\\text{ m} \\times 4.7\\text{ m} '
                '\\times 3.5\\text{ m}$):\n'
                '    $$F_{buoyancy} = 10.7 \\times 4.7 \\times 3.5 \\times 10 = 1760.1\\text{ kN}$$</li>\n'
                '  <li>Self-weight of empty tank (walls + base raft $450\\text{ mm}$ + roof slab $150\\text{ mm}$):\n'
                '    $$W_{empty} \\approx 2150\\text{ kN} > 1.2 \\times F_{buoyancy} \\implies \\text{Safe against '
                'hydraulic floatation without anchors.}$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> When water table rises to ground level, '
                'total lateral pressure increases more than threefold due to full hydrostatic water head plus '
                'submerged buoyant earth pressure.</div>',
    'topic': 'Underground Rectangular Tank with High Water Table',
    'topic_id': 'rcc_underground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_flat_slab_interior',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Preliminary Proportions (IS 456 Direct Design Method):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Panel: Square $L_1 = L_2 = 7.0\\text{ m}$; Superimposed Live Load $LL = 5.0\\text{ '
                          'kN/m}^2$, Floor finish $FF = 1.0\\text{ kN/m}^2$</li>\n'
                          '  <li>Column Head Dia ($D_c$): $D_c = 0.25 L = 0.25 \\times 7.0 = 1.75\\text{ m}$</li>\n'
                          '  <li>Drop Dimensions: $L_{drop} = \\frac{L}{3} = \\frac{7.0}{3} = 2.33\\text{ m} '
                          '\\implies$ Adopt square drop <strong>$2.6\\text{ m} \\times 2.6\\text{ m}$</strong></li>\n'
                          '  <li>Slab Thickness ($t_s$): Based on deflection control ($L/32$):\n'
                          '    $$t_s = \\frac{7000}{32} \\approx 218\\text{ mm} \\implies \\text{Adopt } t_s = '
                          '220\\text{ mm}$$</li>\n'
                          '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 1.35 t_s = 1.35 \\times 220 '
                          '\\approx 300\\text{ mm}$ (drop projection = $80\\text{ mm}$)</li>\n'
                          '  <li>Design Factored Load:\n'
                          '    <br>&bull; Slab self-weight: $0.22 \\times 25 = 5.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Drop weight averaged: $\\approx 0.35\\text{ kN/m}^2$\n'
                          '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.5 + 0.35 + 1.0 + 5.0) = 1.5 \\times '
                          '11.85 = 17.78\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Total Static Design Moment ($M_0$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Clear Span $L_n$:\n'
                          '    $$L_n = L_1 - D_c = 7.0 - 1.75 = 5.25\\text{ m} \\ge 0.65 L_1 = 4.55\\text{ m} \\quad '
                          '\\text{[OK]}$$</li>\n'
                          '  <li>Total Design Moment per Panel (IS 456 Cl. 31.4.2.2):\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 17.78 \\times 7.0 \\times 5.25 = 653.4\\text{ '
                          'kN}$$\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{653.4 \\times 5.25}{8} = 428.8\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Apportionment for Interior Panel:\n'
                          '    <br>&bull; Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 428.8 = '
                          '278.7\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 428.8 = '
                          '150.1\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Strip Moments & Steel Distribution:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Strip Widths: Column Strip $= 3.5\\text{ m}$; Middle Strip $= 3.5\\text{ m}$.</li>\n'
                          '  <li>Column Strip Negative Moment ($75\\%$ of $278.7 = 209.0\\text{ kN}\\cdot\\text{m}$ in '
                          'drop $d = 265\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{209.0 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 265} = '
                          '2013\\text{ mm}^2 \\implies 575\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia bars @ 190 mm c/c</strong> at top across the column '
                          'strip.</li>\n'
                          '  <li>Column Strip Positive Moment ($60\\%$ of $150.1 = 90.06\\text{ kN}\\cdot\\text{m}$ in '
                          'slab $d = 185\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{90.06 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 185} = '
                          '1243\\text{ mm}^2 \\implies 355\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia bars @ 220 mm c/c</strong> at bottom.</li>\n'
                          '  <li>Middle Strip Negative Moment ($25\\%$ of $278.7 = 69.68\\text{ kN}\\cdot\\text{m}$):\n'
                          '    $$A_{st} = \\frac{69.68 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 185} = '
                          '962\\text{ mm}^2 \\implies 275\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia bars @ 280 mm c/c</strong> at top.</li>\n'
                          '  <li>Middle Strip Positive Moment ($40\\%$ of $150.1 = 60.04\\text{ kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>10 mm dia bars @ 280 mm c/c</strong> at bottom.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Punching Shear Check:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Critical perimeter $b_0 = \\pi (D_c + d) = \\pi (1750 + 265) = 6330\\text{ '
                          'mm}$.</li>\n'
                          '  <li>Punching Shear: $V_u = 17.78 \\times (49 - \\frac{\\pi}{4} \\times 2.015^2) = 17.78 '
                          '\\times (49 - 3.19) = 814.5\\text{ kN}$.</li>\n'
                          '  <li>$\\tau_v = \\frac{814.5 \\times 10^3}{6330 \\times 265} = 0.486\\text{ N/mm}^2 < '
                          '\\tau_c = 0.25 \\sqrt{25} = 1.25\\text{ N/mm}^2$ [Extremely Safe].</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method requires '
                          'at least three continuous spans in each direction with panel aspect ratio $L/B \\le 2.0$ '
                          'and live-to-dead load ratio $\\le 3.0$.</div>',
    'id': 'rcc_2024_q2',
    'is_or': False,
    'marks': 18,
    'obe': {'bl': 'BL3', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2',
    'qno': 'Q.2',
    'question': 'Design the interior panel of flat slab 7 m * 7 m in size, for the super imposed load of 5 kN/m². '
                'Provide two-way reinforcements. Use M25 concrete and Fe500 steel. Sketch the reinforcement details.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Preliminary Proportions (IS 456 Direct Design Method):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Panel: Square $L_1 = L_2 = 7.0\\text{ m}$; Superimposed Live Load $LL = 5.0\\text{ kN/m}^2$, '
                'Floor finish $FF = 1.0\\text{ kN/m}^2$</li>\n'
                '  <li>Column Head Dia ($D_c$): $D_c = 0.25 L = 0.25 \\times 7.0 = 1.75\\text{ m}$</li>\n'
                '  <li>Drop Dimensions: $L_{drop} = \\frac{L}{3} = \\frac{7.0}{3} = 2.33\\text{ m} \\implies$ Adopt '
                'square drop <strong>$2.6\\text{ m} \\times 2.6\\text{ m}$</strong></li>\n'
                '  <li>Slab Thickness ($t_s$): Based on deflection control ($L/32$):\n'
                '    $$t_s = \\frac{7000}{32} \\approx 218\\text{ mm} \\implies \\text{Adopt } t_s = 220\\text{ '
                'mm}$$</li>\n'
                '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 1.35 t_s = 1.35 \\times 220 \\approx '
                '300\\text{ mm}$ (drop projection = $80\\text{ mm}$)</li>\n'
                '  <li>Design Factored Load:\n'
                '    <br>&bull; Slab self-weight: $0.22 \\times 25 = 5.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Drop weight averaged: $\\approx 0.35\\text{ kN/m}^2$\n'
                '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.5 + 0.35 + 1.0 + 5.0) = 1.5 \\times 11.85 = '
                '17.78\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Total Static Design Moment ($M_0$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Clear Span $L_n$:\n'
                '    $$L_n = L_1 - D_c = 7.0 - 1.75 = 5.25\\text{ m} \\ge 0.65 L_1 = 4.55\\text{ m} \\quad '
                '\\text{[OK]}$$</li>\n'
                '  <li>Total Design Moment per Panel (IS 456 Cl. 31.4.2.2):\n'
                '    $$W = w_u \\times L_2 \\times L_n = 17.78 \\times 7.0 \\times 5.25 = 653.4\\text{ kN}$$\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{653.4 \\times 5.25}{8} = 428.8\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Apportionment for Interior Panel:\n'
                '    <br>&bull; Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 428.8 = 278.7\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 428.8 = 150.1\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Strip Moments & Steel Distribution:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Strip Widths: Column Strip $= 3.5\\text{ m}$; Middle Strip $= 3.5\\text{ m}$.</li>\n'
                '  <li>Column Strip Negative Moment ($75\\%$ of $278.7 = 209.0\\text{ kN}\\cdot\\text{m}$ in drop $d = '
                '265\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{209.0 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 265} = 2013\\text{ '
                'mm}^2 \\implies 575\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia bars @ 190 mm c/c</strong> at top across the column strip.</li>\n'
                '  <li>Column Strip Positive Moment ($60\\%$ of $150.1 = 90.06\\text{ kN}\\cdot\\text{m}$ in slab $d = '
                '185\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{90.06 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 185} = 1243\\text{ '
                'mm}^2 \\implies 355\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia bars @ 220 mm c/c</strong> at bottom.</li>\n'
                '  <li>Middle Strip Negative Moment ($25\\%$ of $278.7 = 69.68\\text{ kN}\\cdot\\text{m}$):\n'
                '    $$A_{st} = \\frac{69.68 \\times 10^6}{0.87 \\times 500 \\times 0.9 \\times 185} = 962\\text{ '
                'mm}^2 \\implies 275\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia bars @ 280 mm c/c</strong> at top.</li>\n'
                '  <li>Middle Strip Positive Moment ($40\\%$ of $150.1 = 60.04\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>10 mm dia bars @ 280 mm c/c</strong> at bottom.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Punching Shear Check:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Critical perimeter $b_0 = \\pi (D_c + d) = \\pi (1750 + 265) = 6330\\text{ mm}$.</li>\n'
                '  <li>Punching Shear: $V_u = 17.78 \\times (49 - \\frac{\\pi}{4} \\times 2.015^2) = 17.78 \\times (49 '
                '- 3.19) = 814.5\\text{ kN}$.</li>\n'
                '  <li>$\\tau_v = \\frac{814.5 \\times 10^3}{6330 \\times 265} = 0.486\\text{ N/mm}^2 < \\tau_c = 0.25 '
                '\\sqrt{25} = 1.25\\text{ N/mm}^2$ [Extremely Safe].</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method requires at least '
                'three continuous spans in each direction with panel aspect ratio $L/B \\le 2.0$ and live-to-dead load '
                'ratio $\\le 3.0$.</div>',
    'topic': 'Interior Panel Flat Slab Design (7m x 7m)',
    'topic_id': 'rcc_flat_slab_interior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Geometric Dimensions & Design Loads:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Floor Area: Short span $L_x = 10\\text{ m}$, Long span $L_y = 12\\text{ m}$</li>\n'
                          '  <li>Rib Spacing: $s_x = s_y = 2.0\\text{ m}$ c/c</li>\n'
                          '  <li>Topping slab thickness: $t_s = 80\\text{ mm}$</li>\n'
                          '  <li>Trial Rib Dimensions: Width $b_w = 180\\text{ mm}$, Depth $D = 600\\text{ mm}$ ($d = '
                          '550\\text{ mm}$)</li>\n'
                          '  <li>Loads per square metre:\n'
                          '    <br>&bull; Slab self-weight: $0.08 \\times 25 = 2.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Rib self-weight: $(0.60 - 0.08) \\times 0.18 \\times 25 \\times \\frac{2 + '
                          '2}{2 \\times 2} = 2.34\\text{ kN/m}^2$\n'
                          '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $1.8\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Characteristic Load: $q = 2.0 + 2.34 + 1.0 + 1.8 = 7.14\\text{ '
                          'kN/m}^2$\n'
                          '    <br>&bull; Factored Load: $q_u = 1.5 \\times 7.14 = 10.71\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Rankine-Grashoff Load Partitioning:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Load transferred to short ribs ($q_{ux}$):\n'
                          '    $$q_{ux} = q_u \\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right) = 10.71 \\times '
                          '\\frac{12^4}{10^4 + 12^4} = 10.71 \\times \\frac{20736}{10000 + 20736} = 10.71 \\times '
                          '0.6746 = 7.225\\text{ kN/m}^2$$</li>\n'
                          '  <li>Load transferred to long ribs ($q_{uy}$):\n'
                          '    $$q_{uy} = q_u - q_{ux} = 10.71 - 7.225 = 3.485\\text{ kN/m}^2$$</li>\n'
                          '  <li>Load per metre run on central short-span rib ($s = 2.0\\text{ m}$):\n'
                          '    $$w_{ux} = q_{ux} \\times s = 7.225 \\times 2.0 = 14.45\\text{ kN/m}$$</li>\n'
                          '  <li>Load per metre run on central long-span rib:\n'
                          '    $$w_{uy} = q_{uy} \\times s = 3.485 \\times 2.0 = 6.97\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Maximum Moments & Rib Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Bending Moment in Short Rib ($L_x = 10\\text{ m}$):\n'
                          '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{14.45 \\times 10^2}{8} = 180.63\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Shear Force at Support:\n'
                          '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{14.45 \\times 10}{2} = 72.25\\text{ '
                          'kN}$$</li>\n'
                          '  <li>Flange Width: $b_f = 2000\\text{ mm}$; Flange depth $D_f = 80\\text{ mm}$.\n'
                          '    Neutral axis lies within flange $\\implies$ Rectangular beam formula applies.</li>\n'
                          '  <li>Tensile Reinforcement ($f_y = 500\\text{ N/mm}^2, f_{ck} = 20\\text{ N/mm}^2, d = '
                          '550\\text{ mm}$):\n'
                          '    $$A_{st, x} = \\frac{0.5 \\times 20}{500} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times '
                          '180.63 \\times 10^6}{20 \\times 2000 \\times 550^2}} \\right] \\times 2000 \\times 550 = '
                          '802\\text{ mm}^2$$\n'
                          '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st, prov} = 942\\text{ mm}^2$) in '
                          'the tension zone.</li>\n'
                          '  <li>Long Rib Reinforcement ($L_y = 12\\text{ m}, M_{uy} = \\frac{6.97 \\times 12^2}{8} = '
                          '125.46\\text{ kN}\\cdot\\text{m}$):\n'
                          '    $$A_{st, y} \\approx 540\\text{ mm}^2 \\implies \\text{Provide } \\mathbf{3\\text{ nos. '
                          '} 16\\text{ mm dia bars}} \\ (A_{st} = 603\\text{ mm}^2).$$</li>\n'
                          '  <li>Shear Stirrups:\n'
                          '    $$\\tau_v = \\frac{72.25 \\times 10^3}{180 \\times 550} = 0.73\\text{ N/mm}^2 > \\tau_c '
                          '= 0.58\\text{ N/mm}^2$$\n'
                          '    Provide <strong>8 mm dia 2-legged stirrups @ 150 mm c/c</strong> near supports.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Top slab between ribs '
                          'functions as a two-way slab supported on four sides by the ribs, reinforced with an 8 mm '
                          'mesh @ 150 mm c/c.</div>',
    'id': 'rcc_2024_q3',
    'is_or': False,
    'marks': 18,
    'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3',
    'qno': 'Q.3',
    'question': 'Design a grid slab to cover a floor area of 10 m * 12 m. The spacing of the ribs in mutually '
                'perpendicular direction being 2 m c/c. Live is load 1.8 kN/m². Adopt M20 grade of concrete and Fe500 '
                'steel by using approximate method (Rankine Grasshoff theory). Sketch the reinforcement details.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Geometric Dimensions & Design Loads:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Floor Area: Short span $L_x = 10\\text{ m}$, Long span $L_y = 12\\text{ m}$</li>\n'
                '  <li>Rib Spacing: $s_x = s_y = 2.0\\text{ m}$ c/c</li>\n'
                '  <li>Topping slab thickness: $t_s = 80\\text{ mm}$</li>\n'
                '  <li>Trial Rib Dimensions: Width $b_w = 180\\text{ mm}$, Depth $D = 600\\text{ mm}$ ($d = 550\\text{ '
                'mm}$)</li>\n'
                '  <li>Loads per square metre:\n'
                '    <br>&bull; Slab self-weight: $0.08 \\times 25 = 2.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Rib self-weight: $(0.60 - 0.08) \\times 0.18 \\times 25 \\times \\frac{2 + 2}{2 '
                '\\times 2} = 2.34\\text{ kN/m}^2$\n'
                '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $1.8\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Characteristic Load: $q = 2.0 + 2.34 + 1.0 + 1.8 = 7.14\\text{ kN/m}^2$\n'
                '    <br>&bull; Factored Load: $q_u = 1.5 \\times 7.14 = 10.71\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Rankine-Grashoff Load Partitioning:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Load transferred to short ribs ($q_{ux}$):\n'
                '    $$q_{ux} = q_u \\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right) = 10.71 \\times \\frac{12^4}{10^4 + '
                '12^4} = 10.71 \\times \\frac{20736}{10000 + 20736} = 10.71 \\times 0.6746 = 7.225\\text{ '
                'kN/m}^2$$</li>\n'
                '  <li>Load transferred to long ribs ($q_{uy}$):\n'
                '    $$q_{uy} = q_u - q_{ux} = 10.71 - 7.225 = 3.485\\text{ kN/m}^2$$</li>\n'
                '  <li>Load per metre run on central short-span rib ($s = 2.0\\text{ m}$):\n'
                '    $$w_{ux} = q_{ux} \\times s = 7.225 \\times 2.0 = 14.45\\text{ kN/m}$$</li>\n'
                '  <li>Load per metre run on central long-span rib:\n'
                '    $$w_{uy} = q_{uy} \\times s = 3.485 \\times 2.0 = 6.97\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Maximum Moments & Rib Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Bending Moment in Short Rib ($L_x = 10\\text{ m}$):\n'
                '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{14.45 \\times 10^2}{8} = 180.63\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Shear Force at Support:\n'
                '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{14.45 \\times 10}{2} = 72.25\\text{ kN}$$</li>\n'
                '  <li>Flange Width: $b_f = 2000\\text{ mm}$; Flange depth $D_f = 80\\text{ mm}$.\n'
                '    Neutral axis lies within flange $\\implies$ Rectangular beam formula applies.</li>\n'
                '  <li>Tensile Reinforcement ($f_y = 500\\text{ N/mm}^2, f_{ck} = 20\\text{ N/mm}^2, d = 550\\text{ '
                'mm}$):\n'
                '    $$A_{st, x} = \\frac{0.5 \\times 20}{500} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times 180.63 '
                '\\times 10^6}{20 \\times 2000 \\times 550^2}} \\right] \\times 2000 \\times 550 = 802\\text{ mm}^2$$\n'
                '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st, prov} = 942\\text{ mm}^2$) in the tension '
                'zone.</li>\n'
                '  <li>Long Rib Reinforcement ($L_y = 12\\text{ m}, M_{uy} = \\frac{6.97 \\times 12^2}{8} = '
                '125.46\\text{ kN}\\cdot\\text{m}$):\n'
                '    $$A_{st, y} \\approx 540\\text{ mm}^2 \\implies \\text{Provide } \\mathbf{3\\text{ nos. } '
                '16\\text{ mm dia bars}} \\ (A_{st} = 603\\text{ mm}^2).$$</li>\n'
                '  <li>Shear Stirrups:\n'
                '    $$\\tau_v = \\frac{72.25 \\times 10^3}{180 \\times 550} = 0.73\\text{ N/mm}^2 > \\tau_c = '
                '0.58\\text{ N/mm}^2$$\n'
                '    Provide <strong>8 mm dia 2-legged stirrups @ 150 mm c/c</strong> near supports.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Top slab between ribs functions as a '
                'two-way slab supported on four sides by the ribs, reinforced with an 8 mm mesh @ 150 mm c/c.</div>',
    'topic': 'Grid Slab Design (10m x 12m by Rankine-Grashoff)',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Dimensions & Dimension Parameter:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 400\\text{ kL} = 400\\text{ m}^3$; Assume water depth $H = 4.0\\text{ '
                          'm}$, Freeboard $FB = 0.3\\text{ m}$</li>\n'
                          '  <li>Plan Diameter:\n'
                          '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 400 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                          '11.28\\text{ m} \\approx 11.5\\text{ m} \\implies R = 5.75\\text{ m}$$</li>\n'
                          '  <li>Assume wall thickness $t = 200\\text{ mm} = 0.20\\text{ m}$</li>\n'
                          '  <li>IS 3370 Dimension Parameter:\n'
                          '    $$\\frac{H^2}{D t} = \\frac{4.0^2}{11.5 \\times 0.20} = \\frac{16}{2.3} = 6.96 \\approx '
                          '7.0$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Tension & Moment Coefficients (IS 3370 Part IV Table 9 & 10 for Fixed Base, '
                          '$H^2/Dt = 7$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Hoop Tension occurs at depth $y = 0.6 H = 2.4\\text{ m}$ from top:\n'
                          '    $$\\text{Tension Coeff } = 0.532 \\implies T_{max} = 0.532 \\times \\gamma_w H R = '
                          '0.532 \\times 10 \\times 4.0 \\times 5.75 = 122.36\\text{ kN/m}$$</li>\n'
                          '  <li>Maximum Vertical Bending Moment at Base:\n'
                          '    $$\\text{Moment Coeff } = -0.0146 \\implies M_{base} = 0.0146 \\times \\gamma_w H^3 = '
                          '0.0146 \\times 10 \\times 4.0^3 = 9.34\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Hoop Reinforcement at $0.6 H$ ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{122.36 \\times 10^3}{130} = '
                          '941\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia hoop rings @ 120 mm c/c</strong> ($A_{st} = 942\\text{ '
                          'mm}^2/\\text{m}$) arranged on outer face, with minimum distribution hoops on inner '
                          'face.</li>\n'
                          '  <li>Vertical Steel at Base for Bending Moment ($d = 200 - 35 = 165\\text{ mm}$):\n'
                          '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{9.34 \\times '
                          '10^6}{130 \\times 0.85 \\times 165} = 512\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia vertical bars @ 150 mm c/c</strong> ($A_{st} = 523\\text{ '
                          'mm}^2/\\text{m}$) on water face at base.</li>\n'
                          '  <li>Uncracked Concrete Tensile Stress:\n'
                          '    $$\\sigma_{ct} = \\frac{122360}{1000 \\times 200 + 10 \\times 942} = 0.584\\text{ '
                          'N/mm}^2 \\ll 1.3\\text{ N/mm}^2 \\quad \\text{[Safe & watertight]}$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base restraint '
                          'eliminates hoop bursting tension at the very bottom of the wall, but requires vertical '
                          'moment bars anchored into the foundation slab.</div>',
    'id': 'rcc_2024_q4_i',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (i)',
    'qno': 'Q.4 (i)',
    'question': 'Design a RC circular tank open at top and fixed at base resting on ground for a capacity of 400 kL '
                'resting on the ground by any method. Use M25 concrete and Fe415 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Dimension Parameter:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 400\\text{ kL} = 400\\text{ m}^3$; Assume water depth $H = 4.0\\text{ m}$, '
                'Freeboard $FB = 0.3\\text{ m}$</li>\n'
                '  <li>Plan Diameter:\n'
                '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 400 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
                '\\approx 11.5\\text{ m} \\implies R = 5.75\\text{ m}$$</li>\n'
                '  <li>Assume wall thickness $t = 200\\text{ mm} = 0.20\\text{ m}$</li>\n'
                '  <li>IS 3370 Dimension Parameter:\n'
                '    $$\\frac{H^2}{D t} = \\frac{4.0^2}{11.5 \\times 0.20} = \\frac{16}{2.3} = 6.96 \\approx '
                '7.0$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Tension & Moment Coefficients (IS 3370 Part IV Table 9 & 10 for Fixed Base, $H^2/Dt = '
                '7$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Hoop Tension occurs at depth $y = 0.6 H = 2.4\\text{ m}$ from top:\n'
                '    $$\\text{Tension Coeff } = 0.532 \\implies T_{max} = 0.532 \\times \\gamma_w H R = 0.532 \\times '
                '10 \\times 4.0 \\times 5.75 = 122.36\\text{ kN/m}$$</li>\n'
                '  <li>Maximum Vertical Bending Moment at Base:\n'
                '    $$\\text{Moment Coeff } = -0.0146 \\implies M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 '
                '\\times 10 \\times 4.0^3 = 9.34\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Hoop Reinforcement at $0.6 H$ ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{122.36 \\times 10^3}{130} = 941\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia hoop rings @ 120 mm c/c</strong> ($A_{st} = 942\\text{ '
                'mm}^2/\\text{m}$) arranged on outer face, with minimum distribution hoops on inner face.</li>\n'
                '  <li>Vertical Steel at Base for Bending Moment ($d = 200 - 35 = 165\\text{ mm}$):\n'
                '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{9.34 \\times 10^6}{130 '
                '\\times 0.85 \\times 165} = 512\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia vertical bars @ 150 mm c/c</strong> ($A_{st} = 523\\text{ '
                'mm}^2/\\text{m}$) on water face at base.</li>\n'
                '  <li>Uncracked Concrete Tensile Stress:\n'
                '    $$\\sigma_{ct} = \\frac{122360}{1000 \\times 200 + 10 \\times 942} = 0.584\\text{ N/mm}^2 \\ll '
                '1.3\\text{ N/mm}^2 \\quad \\text{[Safe & watertight]}$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base restraint eliminates hoop '
                'bursting tension at the very bottom of the wall, but requires vertical moment bars anchored into the '
                'foundation slab.</div>',
    'topic': 'Fixed-Base Circular Water Tank Design (400 kL)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Dimensions & Sizing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 350\\text{ m}^3$; Assume water depth $H = 3.5\\text{ m}$, Freeboard $FB '
                          '= 0.3\\text{ m}$</li>\n'
                          '  <li>Diameter:\n'
                          '    $$\\frac{\\pi}{4} D^2 \\times 3.5 = 350 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                          '11.28\\text{ m} \\approx 11.3\\text{ m} \\implies R = 5.65\\text{ m}$$</li>\n'
                          '  <li>Flexible/sliding base means zero moment is induced at the base $\\implies$ entire '
                          'hydrostatic pressure is carried by pure hoop tension.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Maximum Hoop Tension & Steel Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum hoop tension at bottom of wall ($H = 3.5\\text{ m}$):\n'
                          '    $$T_{max} = \\gamma_w H R = 10 \\times 3.5 \\times 5.65 = 197.75\\text{ kN/m}$$</li>\n'
                          '  <li>Hoop Steel Required ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack limit $w \\le '
                          '0.1\\text{ mm}$ in Fe 500 per IS 3370):\n'
                          '    $$A_{st, hoop} = \\frac{197.75 \\times 10^3}{130} = 1521\\text{ mm}^2/\\text{m}$$</li>\n'
                          '  <li>Provide in 2 curtains: $760.5\\text{ mm}^2/\\text{m}$ each face $\\implies$ '
                          '<strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both faces ($A_{st, prov} = '
                          '1616\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Wall Thickness:\n'
                          '    $$t \\ge \\frac{T_{max}}{1000 \\sigma_{ct}} = \\frac{197750}{1000 \\times 1.3} \\approx '
                          '152\\text{ mm} \\implies \\text{Adopt } t = 180\\text{ mm}$$</li>\n'
                          '  <li>Vertical Steel: $0.24\\% = \\frac{0.24}{100} \\times 1000 \\times 180 = 432\\text{ '
                          'mm}^2/\\text{m} \\implies$ <strong>8 mm dia bars @ 200 mm c/c</strong> on both faces.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> A flexible joint using asphalt '
                          'mastic pad completely relieves vertical bending moments, eliminating base cracking risks '
                          'inherent in rigid ground connections.</div>',
    'id': 'rcc_2024_q4_ii',
    'is_or': False,
    'marks': 8,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (ii)',
    'qno': 'Q.4 (ii)',
    'question': 'Design of RC circular water tank resting on the ground and flexible at base for a capacity of 350 kL. '
                'Use M25 concrete and Fe500 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Sizing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 350\\text{ m}^3$; Assume water depth $H = 3.5\\text{ m}$, Freeboard $FB = '
                '0.3\\text{ m}$</li>\n'
                '  <li>Diameter:\n'
                '    $$\\frac{\\pi}{4} D^2 \\times 3.5 = 350 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
                '\\approx 11.3\\text{ m} \\implies R = 5.65\\text{ m}$$</li>\n'
                '  <li>Flexible/sliding base means zero moment is induced at the base $\\implies$ entire hydrostatic '
                'pressure is carried by pure hoop tension.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Maximum Hoop Tension & Steel Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum hoop tension at bottom of wall ($H = 3.5\\text{ m}$):\n'
                '    $$T_{max} = \\gamma_w H R = 10 \\times 3.5 \\times 5.65 = 197.75\\text{ kN/m}$$</li>\n'
                '  <li>Hoop Steel Required ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack limit $w \\le 0.1\\text{ '
                'mm}$ in Fe 500 per IS 3370):\n'
                '    $$A_{st, hoop} = \\frac{197.75 \\times 10^3}{130} = 1521\\text{ mm}^2/\\text{m}$$</li>\n'
                '  <li>Provide in 2 curtains: $760.5\\text{ mm}^2/\\text{m}$ each face $\\implies$ <strong>12 mm dia '
                'hoop rings @ 140 mm c/c</strong> on both faces ($A_{st, prov} = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Wall Thickness:\n'
                '    $$t \\ge \\frac{T_{max}}{1000 \\sigma_{ct}} = \\frac{197750}{1000 \\times 1.3} \\approx '
                '152\\text{ mm} \\implies \\text{Adopt } t = 180\\text{ mm}$$</li>\n'
                '  <li>Vertical Steel: $0.24\\% = \\frac{0.24}{100} \\times 1000 \\times 180 = 432\\text{ '
                'mm}^2/\\text{m} \\implies$ <strong>8 mm dia bars @ 200 mm c/c</strong> on both faces.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> A flexible joint using asphalt mastic '
                'pad completely relieves vertical bending moments, eliminating base cracking risks inherent in rigid '
                'ground connections.</div>',
    'topic': 'Flexible-Base Circular Water Tank Design (350 kL)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_silo_theory',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Definitive Contrast Between Bunkers and Silos (IS 4995):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li><strong>1. Rupture Plane Criterion (Airy's / Coulomb Definition):</strong>\n"
                          '    <br>&bull; <em>Bunker (Shallow Bin):</em> The plane of rupture drawn from the bottom '
                          'edge cuts the top horizontal grain surface ($h \\le b \\tan(45^\\circ + \\phi/2)$).\n'
                          '    <br>&bull; <em>Silo (Deep Bin):</em> The plane of rupture intersects the opposite '
                          'vertical wall before reaching the top free surface ($h > b \\tan(45^\\circ + '
                          '\\phi/2)$).</li>\n'
                          '  <li><strong>2. Lateral Pressure Theory & Distribution:</strong>\n'
                          "    <br>&bull; <em>Bunker:</em> Analyzed using Rankine's or Coulomb's earth pressure "
                          'theory. Lateral pressure increases linearly with depth ($p_h = K_a \\gamma h$).\n'
                          "    <br>&bull; <em>Silo:</em> Analyzed using Janssen's or Airy's deep bin theory. Lateral "
                          'pressure increases asymptotically toward a maximum limit due to grain wall friction ($p_h '
                          "\\to \\frac{\\gamma R}{\\mu'}$).</li>\n"
                          '  <li><strong>3. Wall Friction & Load Transfer:</strong>\n'
                          '    <br>&bull; <em>Bunker:</em> Wall friction is negligible; bottom carries practically '
                          '100% of the total stored material weight.\n'
                          '    <br>&bull; <em>Silo:</em> Wall friction carries a major fraction (up to 60-70%) of '
                          'total material weight, producing severe axial compression in the vertical walls.</li>\n'
                          '  <li><strong>4. Geometric Aspect Ratio & Cross-Section:</strong>\n'
                          '    <br>&bull; <em>Bunker:</em> Shallow depth ($H < 2B$), typically square or rectangular '
                          'with sloping hopper bottoms.\n'
                          '    <br>&bull; <em>Silo:</em> Very tall structure ($H \\ge 3B$ to $5B$), predominantly '
                          'circular to exploit hoop tension.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Coal storage bunkers at '
                          'thermal power plants are shallow rectangular bins, whereas wheat storage silos in grain '
                          'terminals are 30 m tall circular concrete shafts.</div>',
    'id': 'rcc_2024_q5_a',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Differentiate between bunker and silos.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Definitive Contrast Between Bunkers and Silos (IS 4995):</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li><strong>1. Rupture Plane Criterion (Airy's / Coulomb Definition):</strong>\n"
                '    <br>&bull; <em>Bunker (Shallow Bin):</em> The plane of rupture drawn from the bottom edge cuts '
                'the top horizontal grain surface ($h \\le b \\tan(45^\\circ + \\phi/2)$).\n'
                '    <br>&bull; <em>Silo (Deep Bin):</em> The plane of rupture intersects the opposite vertical wall '
                'before reaching the top free surface ($h > b \\tan(45^\\circ + \\phi/2)$).</li>\n'
                '  <li><strong>2. Lateral Pressure Theory & Distribution:</strong>\n'
                "    <br>&bull; <em>Bunker:</em> Analyzed using Rankine's or Coulomb's earth pressure theory. Lateral "
                'pressure increases linearly with depth ($p_h = K_a \\gamma h$).\n'
                "    <br>&bull; <em>Silo:</em> Analyzed using Janssen's or Airy's deep bin theory. Lateral pressure "
                'increases asymptotically toward a maximum limit due to grain wall friction ($p_h \\to \\frac{\\gamma '
                "R}{\\mu'}$).</li>\n"
                '  <li><strong>3. Wall Friction & Load Transfer:</strong>\n'
                '    <br>&bull; <em>Bunker:</em> Wall friction is negligible; bottom carries practically 100% of the '
                'total stored material weight.\n'
                '    <br>&bull; <em>Silo:</em> Wall friction carries a major fraction (up to 60-70%) of total material '
                'weight, producing severe axial compression in the vertical walls.</li>\n'
                '  <li><strong>4. Geometric Aspect Ratio & Cross-Section:</strong>\n'
                '    <br>&bull; <em>Bunker:</em> Shallow depth ($H < 2B$), typically square or rectangular with '
                'sloping hopper bottoms.\n'
                '    <br>&bull; <em>Silo:</em> Very tall structure ($H \\ge 3B$ to $5B$), predominantly circular to '
                'exploit hoop tension.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Coal storage bunkers at thermal power '
                'plants are shallow rectangular bins, whereas wheat storage silos in grain terminals are 30 m tall '
                'circular concrete shafts.</div>',
    'topic': 'Engineering Differences Between Bunkers and Silos',
    'topic_id': 'rcc_bunker_silo_theory',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_silo_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Silo Design Protocol (IS 4995 Parts I & II):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Step 1: Stored Material Characterization & Sizing:</strong>\n'
                          '    <br>&bull; Establish bulk unit weight $\\gamma$, angle of internal friction $\\phi$, '
                          "angle of wall friction $\\phi'$, and pressure ratio $K = \\frac{1 - \\sin\\phi}{1 + "
                          '\\sin\\phi}$.\n'
                          '    <br>&bull; Determine diameter $D$ and total height $H$ from required storage capacity '
                          '$V = \\frac{\\pi}{4} D^2 H$.</li>\n'
                          "  <li><strong>Step 2: Pressure Calculations via Janssen's Equations:</strong>\n"
                          '    <br>&bull; Compute hydraulic radius $R = D/4$.\n'
                          "    <br>&bull; Compute horizontal pressure: $p_h = \\frac{\\gamma R}{\\mu'} [1 - e^{-\\mu' "
                          'K h / R}]$.\n'
                          '    <br>&bull; Compute vertical grain pressure: $p_v = p_h / K$.\n'
                          '    <br>&bull; Apply dynamic discharge overpressure factor (typically $1.35$ to $1.75$ per '
                          'IS 4995 Part I).</li>\n'
                          '  <li><strong>Step 3: Cylindrical Wall Reinforcement (Hoop Steel & Axial '
                          'Compression):</strong>\n'
                          '    <br>&bull; Circumferential hoop steel: $A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = '
                          '\\frac{p_{h, des} (D/2)}{\\sigma_{st}}$.\n'
                          '    <br>&bull; Total vertical load carried by wall due to wall friction: $W_w = \\int_0^H '
                          "\\mu' p_h (\\pi D) dh$.\n"
                          '    <br>&bull; Check axial compressive stress: $\\sigma_{cc} = \\frac{W_w + W_{self}}{\\pi '
                          'D t} \\le \\sigma_{cc, perm}$.\n'
                          '    <br>&bull; Provide vertical steel for combined axial compression and temperature '
                          'distribution ($p \\ge 0.3\\%$).</li>\n'
                          '  <li><strong>Step 4: Hopper Bottom Design:</strong>\n'
                          '    <br>&bull; Slope angle $\\theta \\ge \\phi + 15^\\circ$ for free flow.\n'
                          '    <br>&bull; Design for meridional tension $T = \\frac{W_{total}}{\\pi D \\sin\\theta}$ '
                          'and hoop tension.</li>\n'
                          '  <li><strong>Step 5: Columns & Staging:</strong>\n'
                          '    <br>&bull; Columns support the bottom ring girder and are designed for vertical '
                          'dead/live loads plus lateral wind/seismic moments.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Silo walls must be checked for '
                          'buckling under vertical friction loads since over 60% of grain weight hangs on the concrete '
                          'shell via friction.</div>',
    'id': 'rcc_2024_q5_b',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (b)',
    'qno': 'Q.5 (b)',
    'question': 'Discuss the Design procedure of silo.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Silo Design Protocol (IS 4995 Parts I & II):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Step 1: Stored Material Characterization & Sizing:</strong>\n'
                '    <br>&bull; Establish bulk unit weight $\\gamma$, angle of internal friction $\\phi$, angle of '
                "wall friction $\\phi'$, and pressure ratio $K = \\frac{1 - \\sin\\phi}{1 + \\sin\\phi}$.\n"
                '    <br>&bull; Determine diameter $D$ and total height $H$ from required storage capacity $V = '
                '\\frac{\\pi}{4} D^2 H$.</li>\n'
                "  <li><strong>Step 2: Pressure Calculations via Janssen's Equations:</strong>\n"
                '    <br>&bull; Compute hydraulic radius $R = D/4$.\n'
                "    <br>&bull; Compute horizontal pressure: $p_h = \\frac{\\gamma R}{\\mu'} [1 - e^{-\\mu' K h / "
                'R}]$.\n'
                '    <br>&bull; Compute vertical grain pressure: $p_v = p_h / K$.\n'
                '    <br>&bull; Apply dynamic discharge overpressure factor (typically $1.35$ to $1.75$ per IS 4995 '
                'Part I).</li>\n'
                '  <li><strong>Step 3: Cylindrical Wall Reinforcement (Hoop Steel & Axial Compression):</strong>\n'
                '    <br>&bull; Circumferential hoop steel: $A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = '
                '\\frac{p_{h, des} (D/2)}{\\sigma_{st}}$.\n'
                "    <br>&bull; Total vertical load carried by wall due to wall friction: $W_w = \\int_0^H \\mu' p_h "
                '(\\pi D) dh$.\n'
                '    <br>&bull; Check axial compressive stress: $\\sigma_{cc} = \\frac{W_w + W_{self}}{\\pi D t} \\le '
                '\\sigma_{cc, perm}$.\n'
                '    <br>&bull; Provide vertical steel for combined axial compression and temperature distribution ($p '
                '\\ge 0.3\\%$).</li>\n'
                '  <li><strong>Step 4: Hopper Bottom Design:</strong>\n'
                '    <br>&bull; Slope angle $\\theta \\ge \\phi + 15^\\circ$ for free flow.\n'
                '    <br>&bull; Design for meridional tension $T = \\frac{W_{total}}{\\pi D \\sin\\theta}$ and hoop '
                'tension.</li>\n'
                '  <li><strong>Step 5: Columns & Staging:</strong>\n'
                '    <br>&bull; Columns support the bottom ring girder and are designed for vertical dead/live loads '
                'plus lateral wind/seismic moments.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Silo walls must be checked for buckling '
                'under vertical friction loads since over 60% of grain weight hangs on the concrete shell via '
                'friction.</div>',
    'topic': 'Step-by-Step Structural Design Procedure for Silos',
    'topic_id': 'rcc_silo_design',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': "<strong>1. Analytical Contrast: Carpenter's vs Reissner's Method:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Theoretical Foundation & Formulation:</strong>\n'
                          "    <br>&bull; <em>Carpenter's Method:</em> Based on simplified beam-on-elastic-foundation "
                          'and energy equilibrium principles. Treats vertical strips as cantilevers resisting a '
                          'portion of hydrostatic pressure while ring hoops resist the balance through compatibility '
                          'of radial deflections.\n'
                          "    <br>&bull; <em>Reissner's Method:</em> Based on classical cylindrical thin-shell theory "
                          'solving the governing fourth-order differential equation:\n'
                          '    $$\\frac{d^4 w}{d y^4} + 4 \\beta^4 w = \\frac{p(y)}{D}$$\n'
                          '    where $\\beta^4 = \\frac{3(1 - \\nu^2)}{R^2 t^2}$ is the shell damping '
                          'characteristic.</li>\n'
                          '  <li><strong>2. Boundary Condition Rigor:</strong>\n'
                          "    <br>&bull; <em>Carpenter's Method:</em> Uses approximated charts assuming idealized "
                          'point rotations and piecewise moment distribution.\n'
                          "    <br>&bull; <em>Reissner's Method:</em> Enforces rigorous edge boundary conditions ($w = "
                          '0, \\frac{dw}{dy} = 0$ at base) yielding exact damped sinusoidal decay curves for moment '
                          'and shear from the base upward.</li>\n'
                          '  <li><strong>3. Accuracy & Modern Standing:</strong>\n'
                          "    <br>&bull; <em>Carpenter's Method:</em> Simpler for preliminary hand calculations but "
                          'loses accuracy when wall thickness varies or when $H^2 / Dt > 12$.\n'
                          "    <br>&bull; <em>Reissner's Method:</em> Highly accurate, mathematically exact, and forms "
                          'the mathematical basis for IS 3370 (Part IV) design coefficient tables.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Reissner\'s solution reveals '
                          'that fixed-base moments attenuate rapidly within a height of $h_k = \\frac{\\pi}{\\beta} '
                          '\\approx 2.5 \\sqrt{R t}$ above the base raft.</div>',
    'id': 'rcc_2024_q5_c',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (c)',
    'qno': 'Q.5 (c)',
    'question': "Differentiate between carpenter's and Reissner's method of designing circular tanks with fixed at "
                'base.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': "<strong>1. Analytical Contrast: Carpenter's vs Reissner's Method:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li><strong>1. Theoretical Foundation & Formulation:</strong>\n'
                "    <br>&bull; <em>Carpenter's Method:</em> Based on simplified beam-on-elastic-foundation and energy "
                'equilibrium principles. Treats vertical strips as cantilevers resisting a portion of hydrostatic '
                'pressure while ring hoops resist the balance through compatibility of radial deflections.\n'
                "    <br>&bull; <em>Reissner's Method:</em> Based on classical cylindrical thin-shell theory solving "
                'the governing fourth-order differential equation:\n'
                '    $$\\frac{d^4 w}{d y^4} + 4 \\beta^4 w = \\frac{p(y)}{D}$$\n'
                '    where $\\beta^4 = \\frac{3(1 - \\nu^2)}{R^2 t^2}$ is the shell damping characteristic.</li>\n'
                '  <li><strong>2. Boundary Condition Rigor:</strong>\n'
                "    <br>&bull; <em>Carpenter's Method:</em> Uses approximated charts assuming idealized point "
                'rotations and piecewise moment distribution.\n'
                "    <br>&bull; <em>Reissner's Method:</em> Enforces rigorous edge boundary conditions ($w = 0, "
                '\\frac{dw}{dy} = 0$ at base) yielding exact damped sinusoidal decay curves for moment and shear from '
                'the base upward.</li>\n'
                '  <li><strong>3. Accuracy & Modern Standing:</strong>\n'
                "    <br>&bull; <em>Carpenter's Method:</em> Simpler for preliminary hand calculations but loses "
                'accuracy when wall thickness varies or when $H^2 / Dt > 12$.\n'
                "    <br>&bull; <em>Reissner's Method:</em> Highly accurate, mathematically exact, and forms the "
                'mathematical basis for IS 3370 (Part IV) design coefficient tables.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Reissner\'s solution reveals that '
                'fixed-base moments attenuate rapidly within a height of $h_k = \\frac{\\pi}{\\beta} \\approx 2.5 '
                '\\sqrt{R t}$ above the base raft.</div>',
    'topic': "Carpenter's vs Reissner's Method for Fixed-Base Circular Tanks",
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Cylindrical Wall: $D = 12\\text{ m} \\implies R_1 = 6\\text{ m}$; Height $H = '
                          '6\\text{ m}$</li>\n'
                          '  <li>Top Spherical Dome: Rise $h_1 = 2.4\\text{ m} \\implies R_{top} = \\frac{6^2 + '
                          '2.4^2}{2 \\times 2.4} = \\frac{41.76}{4.8} = 8.70\\text{ m}$</li>\n'
                          '  <li>Conical Dome: Top dia $12\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = '
                          '2.5\\text{ m} \\implies \\tan\\alpha = \\frac{2.5}{2.5} = 1.0 \\implies \\alpha = '
                          '45^\\circ$</li>\n'
                          '  <li>Bottom Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.4\\text{ m} \\implies R_{bot} = '
                          '\\frac{3.5^2 + 1.4^2}{2 \\times 1.4} = \\frac{14.21}{2.8} = 5.075\\text{ m}$</li>\n'
                          '  <li>Materials: M25 concrete and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on '
                          'liquid face, $190\\text{ N/mm}^2$ elsewhere).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Component-by-Component Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Top Dome ($t = 100\\text{ mm}$):</strong>\n'
                          '    <br>&bull; Total load $w = 2.5 + 1.5 = 4.0\\text{ kN/m}^2$. $\\sin\\theta_1 = 6 / 8.7 = '
                          '0.6897 \\implies \\theta_1 = 43.6^\\circ, \\cos\\theta_1 = 0.724$.\n'
                          '    <br>&bull; Meridional thrust: $T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 '
                          '\\times 8.7}{1 + 0.724} = 20.19\\text{ kN/m}$.\n'
                          '    <br>&bull; Stress: $\\sigma = 0.202\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. '
                          'Provide <strong>8 mm dia bars @ 180 mm c/c</strong> mesh.</li>\n'
                          '  <li><strong>2. Top Ring Beam ($B_1$):</strong>\n'
                          '    <br>&bull; Inward horizontal thrust: $H_1 = 20.19 \\times 0.724 = 14.62\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Tension: $T = 14.62 \\times 6 = 87.72\\text{ kN}$.\n'
                          '    <br>&bull; Steel: $A_{st} = \\frac{87.72 \\times 10^3}{130} = 675\\text{ mm}^2 '
                          '\\implies$ Provide <strong>4 nos. 16 mm dia bars</strong> ($A_{st} = 804\\text{ mm}^2$).\n'
                          '    <br>&bull; Size: $300\\text{ mm} \\times 350\\text{ mm}$ with 8 mm stirrups @ 180 mm '
                          'c/c.</li>\n'
                          '  <li><strong>3. Cylindrical Wall ($H = 6\\text{ m}, D = 12\\text{ m}$):</strong>\n'
                          '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 '
                          '\\times 6.0 \\times 6.0 = 360\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Steel: $A_{st} = \\frac{360 \\times 10^3}{130} = 2769\\text{ '
                          'mm}^2/\\text{m}$.\n'
                          '    <br>&bull; Provide <strong>20 mm dia hoop rings @ 180 mm c/c on both faces</strong> '
                          '($A_{st, prov} = 3490\\text{ mm}^2/\\text{m}$).\n'
                          '    <br>&bull; Thickness: $t = 30 \\times 6 + 50 = 230\\text{ mm}$. Check uncracked '
                          'tension:\n'
                          '    $$\\sigma_{ct} = \\frac{360000}{1000 \\times 230 + 10 \\times 3490} = 1.36\\text{ '
                          'N/mm}^2 \\approx 1.3\\text{ N/mm}^2 \\implies \\text{Adopt } t = 250\\text{ mm}.$$</li>\n'
                          '  <li><strong>4. Conical Dome & Bottom Dome ($t_c = 250\\text{ mm}, t_b = 160\\text{ '
                          'mm}$):</strong>\n'
                          '    <br>&bull; Conical dome carries cumulative weight $\\approx 10200\\text{ kN}$ into '
                          'inward thrust.\n'
                          '    <br>&bull; Provide <strong>16 mm dia bars @ 150 mm c/c</strong> along the conical '
                          'slope.\n'
                          '    <br>&bull; Bottom dome carries water head $\\approx 8.5\\text{ m}$; provide <strong>12 '
                          'mm dia bars @ 140 mm c/c</strong> both ways.</li>\n'
                          '  <li><strong>5. Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Net inward radial thrust $\\approx 350\\text{ kN/m} \\implies$ Hoop '
                          'Compression $= 1225\\text{ kN}$.\n'
                          '    <br>&bull; Beam size: <strong>$600\\text{ mm} \\times 1000\\text{ mm}$</strong> with '
                          '<strong>8 nos. 25 mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For a 12 m diameter tank '
                          'holding over 700 kL, the bottom ring girder acts as a continuous circular curved beam '
                          'resisting combined torsion, negative moments over columns, and hoop compression.</div>',
    'id': 'rcc_2023_q1_main',
    'is_or': False,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1',
    'qno': 'Q.1',
    'question': 'Design the super structure of an Intze water tank with cylindrical walls of 12 m diameter and 6 m '
                'height. The rise of top and bottom dome is 2.4 m and 1.4 m respectively. The vertical height of '
                'conical dome is 2.5 m and diameter of ring girder at the junction of conical and bottom spherical '
                'dome is 7 m.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Cylindrical Wall: $D = 12\\text{ m} \\implies R_1 = 6\\text{ m}$; Height $H = 6\\text{ '
                'm}$</li>\n'
                '  <li>Top Spherical Dome: Rise $h_1 = 2.4\\text{ m} \\implies R_{top} = \\frac{6^2 + 2.4^2}{2 \\times '
                '2.4} = \\frac{41.76}{4.8} = 8.70\\text{ m}$</li>\n'
                '  <li>Conical Dome: Top dia $12\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = 2.5\\text{ m} '
                '\\implies \\tan\\alpha = \\frac{2.5}{2.5} = 1.0 \\implies \\alpha = 45^\\circ$</li>\n'
                '  <li>Bottom Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.4\\text{ m} \\implies R_{bot} = \\frac{3.5^2 '
                '+ 1.4^2}{2 \\times 1.4} = \\frac{14.21}{2.8} = 5.075\\text{ m}$</li>\n'
                '  <li>Materials: M25 concrete and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face, '
                '$190\\text{ N/mm}^2$ elsewhere).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Component-by-Component Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Top Dome ($t = 100\\text{ mm}$):</strong>\n'
                '    <br>&bull; Total load $w = 2.5 + 1.5 = 4.0\\text{ kN/m}^2$. $\\sin\\theta_1 = 6 / 8.7 = 0.6897 '
                '\\implies \\theta_1 = 43.6^\\circ, \\cos\\theta_1 = 0.724$.\n'
                '    <br>&bull; Meridional thrust: $T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 \\times '
                '8.7}{1 + 0.724} = 20.19\\text{ kN/m}$.\n'
                '    <br>&bull; Stress: $\\sigma = 0.202\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. Provide '
                '<strong>8 mm dia bars @ 180 mm c/c</strong> mesh.</li>\n'
                '  <li><strong>2. Top Ring Beam ($B_1$):</strong>\n'
                '    <br>&bull; Inward horizontal thrust: $H_1 = 20.19 \\times 0.724 = 14.62\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop Tension: $T = 14.62 \\times 6 = 87.72\\text{ kN}$.\n'
                '    <br>&bull; Steel: $A_{st} = \\frac{87.72 \\times 10^3}{130} = 675\\text{ mm}^2 \\implies$ Provide '
                '<strong>4 nos. 16 mm dia bars</strong> ($A_{st} = 804\\text{ mm}^2$).\n'
                '    <br>&bull; Size: $300\\text{ mm} \\times 350\\text{ mm}$ with 8 mm stirrups @ 180 mm c/c.</li>\n'
                '  <li><strong>3. Cylindrical Wall ($H = 6\\text{ m}, D = 12\\text{ m}$):</strong>\n'
                '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 \\times 6.0 '
                '\\times 6.0 = 360\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop Steel: $A_{st} = \\frac{360 \\times 10^3}{130} = 2769\\text{ mm}^2/\\text{m}$.\n'
                '    <br>&bull; Provide <strong>20 mm dia hoop rings @ 180 mm c/c on both faces</strong> ($A_{st, '
                'prov} = 3490\\text{ mm}^2/\\text{m}$).\n'
                '    <br>&bull; Thickness: $t = 30 \\times 6 + 50 = 230\\text{ mm}$. Check uncracked tension:\n'
                '    $$\\sigma_{ct} = \\frac{360000}{1000 \\times 230 + 10 \\times 3490} = 1.36\\text{ N/mm}^2 '
                '\\approx 1.3\\text{ N/mm}^2 \\implies \\text{Adopt } t = 250\\text{ mm}.$$</li>\n'
                '  <li><strong>4. Conical Dome & Bottom Dome ($t_c = 250\\text{ mm}, t_b = 160\\text{ mm}$):</strong>\n'
                '    <br>&bull; Conical dome carries cumulative weight $\\approx 10200\\text{ kN}$ into inward '
                'thrust.\n'
                '    <br>&bull; Provide <strong>16 mm dia bars @ 150 mm c/c</strong> along the conical slope.\n'
                '    <br>&bull; Bottom dome carries water head $\\approx 8.5\\text{ m}$; provide <strong>12 mm dia '
                'bars @ 140 mm c/c</strong> both ways.</li>\n'
                '  <li><strong>5. Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7\\text{ m}$):</strong>\n'
                '    <br>&bull; Net inward radial thrust $\\approx 350\\text{ kN/m} \\implies$ Hoop Compression $= '
                '1225\\text{ kN}$.\n'
                '    <br>&bull; Beam size: <strong>$600\\text{ mm} \\times 1000\\text{ mm}$</strong> with <strong>8 '
                'nos. 25 mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For a 12 m diameter tank holding over '
                '700 kL, the bottom ring girder acts as a continuous circular curved beam resisting combined torsion, '
                'negative moments over columns, and hoop compression.</div>',
    'topic': 'Intze Tank Superstructure (12m dia x 6m ht)',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Storage Sizing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $W = 800\\text{ kN}$; Stored Material (Wheat): Density $\\gamma = 8.5\\text{ '
                          'kN/m}^3$, $\\mu = \\tan\\phi = 0.466 \\implies \\phi = 25^\\circ$</li>\n'
                          '  <li>Volume of wheat: $V = \\frac{800}{8.5} = 94.12\\text{ m}^3$</li>\n'
                          '  <li>Square plan size: Adopt $a \\times a = 4.0\\text{ m} \\times 4.0\\text{ m}$ ($A = '
                          '16.0\\text{ m}^2$)</li>\n'
                          '  <li>Hopper depth with discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ and '
                          '$\\theta = 45^\\circ$:\n'
                          '    $$h_h = \\frac{4.0 - 0.5}{2} = 1.75\\text{ m}$$\n'
                          '    $$V_h = \\frac{1.75}{3} [4.0^2 + 0.5^2 + 4.0 \\times 0.5] = 0.583 [16 + 0.25 + 2.0] = '
                          '10.64\\text{ m}^3$$</li>\n'
                          '  <li>Vertical portion volume: $V_v = 94.12 - 10.64 = 83.48\\text{ m}^3$</li>\n'
                          '  <li>Height of vertical walls:\n'
                          '    $$H_v = \\frac{V_v}{A} = \\frac{83.48}{16.0} = 5.22\\text{ m} \\approx 5.25\\text{ '
                          'm}$$</li>\n'
                          '  <li>Rankine active earth pressure coefficient with surcharge $\\beta = \\phi = '
                          '25^\\circ$:\n'
                          '    $$K_a = \\cos\\phi = \\cos 25^\\circ = 0.906$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Pressures & Wall Moments:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum horizontal pressure at base of vertical wall ($h = 5.25\\text{ m}$):\n'
                          '    $$p_h = K_a \\gamma H_v = 0.906 \\times 8.5 \\times 5.25 = 40.43\\text{ kN/m}^2$$</li>\n'
                          '  <li>Continuous horizontal frame moments:\n'
                          '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{40.43 \\times 4.0^2}{12} = 53.91\\text{ '
                          'kN}\\cdot\\text{m}$$\n'
                          '    $$M_{mid} = \\frac{p_h a^2}{24} = 26.95\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Direct Tension in wall per metre height:\n'
                          '    $$T = p_h \\times \\frac{a}{2} = 40.43 \\times 2.0 = 80.86\\text{ kN}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Adopt wall thickness $t = 180\\text{ mm}$ ($d = 145\\text{ mm}$) in M25 concrete '
                          '($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                          '  <li>Corner Negative Steel:\n'
                          '    $$A_{st, corner} = \\frac{53.91 \\times 10^6}{130 \\times 0.85 \\times 145} + '
                          '\\frac{80.86 \\times 10^3}{130} = 3364 + 622 = 3986\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>20 mm dia bars @ 150 mm c/c on both faces</strong> ($A_{st} = '
                          '4188\\text{ mm}^2/\\text{m}$) at corner haunches.</li>\n'
                          '  <li>Mid-span Outer Steel: Provide <strong>16 mm dia bars @ 150 mm c/c</strong> ($A_{st} = '
                          '1340\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Hopper Bottom: Slab thickness $t = 160\\text{ mm}$; provide <strong>12 mm dia bars @ '
                          '140 mm c/c</strong> horizontally and <strong>10 mm dia bars @ 160 mm c/c</strong> along the '
                          'slope.</li>\n'
                          '  <li>Staging Columns & Isolated Footings: 4 corner columns designed for vertical gravity '
                          'loads + wind overturning moments ($p_{wind} = 1.5\\text{ kN/m}^2$), sized at $450\\text{ '
                          'mm} \\times 450\\text{ mm}$ with footing area $A \\approx 3.0\\text{ m} \\times 3.0\\text{ '
                          'm}$ to keep bearing pressure $\\le 160\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Wind pressure of 1.5 kN/m² '
                          'acting on the exposed vertical and hopper bunker faces creates significant lateral shear '
                          'that must be braced across the 4 corner staging columns.</div>',
    'id': 'rcc_2023_q1_or1',
    'is_or': True,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 1]',
    'qno': 'Q.1 [OR 1]',
    'question': 'Design a RCC square bunker to store 800 kN of wheat surcharged at angle of repose. The density of '
                'wheat is 8.5 kN/m³ and its coefficient of friction is 0.466. Bearing capacity of soil is 160 kN/m² '
                'and basic wind pressure is 1.5 kN/m².',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Storage Sizing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $W = 800\\text{ kN}$; Stored Material (Wheat): Density $\\gamma = 8.5\\text{ kN/m}^3$, '
                '$\\mu = \\tan\\phi = 0.466 \\implies \\phi = 25^\\circ$</li>\n'
                '  <li>Volume of wheat: $V = \\frac{800}{8.5} = 94.12\\text{ m}^3$</li>\n'
                '  <li>Square plan size: Adopt $a \\times a = 4.0\\text{ m} \\times 4.0\\text{ m}$ ($A = 16.0\\text{ '
                'm}^2$)</li>\n'
                '  <li>Hopper depth with discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ and $\\theta = '
                '45^\\circ$:\n'
                '    $$h_h = \\frac{4.0 - 0.5}{2} = 1.75\\text{ m}$$\n'
                '    $$V_h = \\frac{1.75}{3} [4.0^2 + 0.5^2 + 4.0 \\times 0.5] = 0.583 [16 + 0.25 + 2.0] = '
                '10.64\\text{ m}^3$$</li>\n'
                '  <li>Vertical portion volume: $V_v = 94.12 - 10.64 = 83.48\\text{ m}^3$</li>\n'
                '  <li>Height of vertical walls:\n'
                '    $$H_v = \\frac{V_v}{A} = \\frac{83.48}{16.0} = 5.22\\text{ m} \\approx 5.25\\text{ m}$$</li>\n'
                '  <li>Rankine active earth pressure coefficient with surcharge $\\beta = \\phi = 25^\\circ$:\n'
                '    $$K_a = \\cos\\phi = \\cos 25^\\circ = 0.906$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Pressures & Wall Moments:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum horizontal pressure at base of vertical wall ($h = 5.25\\text{ m}$):\n'
                '    $$p_h = K_a \\gamma H_v = 0.906 \\times 8.5 \\times 5.25 = 40.43\\text{ kN/m}^2$$</li>\n'
                '  <li>Continuous horizontal frame moments:\n'
                '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{40.43 \\times 4.0^2}{12} = 53.91\\text{ '
                'kN}\\cdot\\text{m}$$\n'
                '    $$M_{mid} = \\frac{p_h a^2}{24} = 26.95\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Direct Tension in wall per metre height:\n'
                '    $$T = p_h \\times \\frac{a}{2} = 40.43 \\times 2.0 = 80.86\\text{ kN}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Adopt wall thickness $t = 180\\text{ mm}$ ($d = 145\\text{ mm}$) in M25 concrete ($f_y = '
                '415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                '  <li>Corner Negative Steel:\n'
                '    $$A_{st, corner} = \\frac{53.91 \\times 10^6}{130 \\times 0.85 \\times 145} + \\frac{80.86 '
                '\\times 10^3}{130} = 3364 + 622 = 3986\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>20 mm dia bars @ 150 mm c/c on both faces</strong> ($A_{st} = 4188\\text{ '
                'mm}^2/\\text{m}$) at corner haunches.</li>\n'
                '  <li>Mid-span Outer Steel: Provide <strong>16 mm dia bars @ 150 mm c/c</strong> ($A_{st} = '
                '1340\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Hopper Bottom: Slab thickness $t = 160\\text{ mm}$; provide <strong>12 mm dia bars @ 140 mm '
                'c/c</strong> horizontally and <strong>10 mm dia bars @ 160 mm c/c</strong> along the slope.</li>\n'
                '  <li>Staging Columns & Isolated Footings: 4 corner columns designed for vertical gravity loads + '
                'wind overturning moments ($p_{wind} = 1.5\\text{ kN/m}^2$), sized at $450\\text{ mm} \\times '
                '450\\text{ mm}$ with footing area $A \\approx 3.0\\text{ m} \\times 3.0\\text{ m}$ to keep bearing '
                'pressure $\\le 160\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Wind pressure of 1.5 kN/m² acting on the '
                'exposed vertical and hopper bunker faces creates significant lateral shear that must be braced across '
                'the 4 corner staging columns.</div>',
    'topic': 'RCC Square Bunker for Wheat (SBC 160 kN/m²)',
    'topic_id': 'rcc_bunker_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_flat_slab_interior',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Preliminary Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Panel Dimensions: $L_1 = 6.0\\text{ m}$ (span in direction of moments considered), '
                          '$L_2 = 5.0\\text{ m}$ (transverse span)</li>\n'
                          '  <li>Superimposed Load: $LL = 6.0\\text{ kN/m}^2$, Floor finish $FF = 1.0\\text{ '
                          'kN/m}^2$</li>\n'
                          '  <li>Column Head Dia: $D_c = 0.25 L = 0.25 \\times 6.0 = 1.5\\text{ m}$</li>\n'
                          '  <li>Drop Dimensions: $L_{drop, 1} = \\frac{6.0}{3} = 2.0\\text{ m}$, $L_{drop, 2} = '
                          '\\frac{5.0}{3} = 1.67\\text{ m} \\implies$ Adopt drop <strong>$2.2\\text{ m} \\times '
                          '2.0\\text{ m}$</strong></li>\n'
                          '  <li>Slab Thickness: Deflection control with drops $\\implies t_s = \\frac{6000}{32} '
                          '\\approx 188\\text{ mm} \\implies$ Adopt <strong>$t_s = 200\\text{ mm}$</strong></li>\n'
                          '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 260\\text{ mm}$ (projection = '
                          '$60\\text{ mm}$)</li>\n'
                          '  <li>Design Loads:\n'
                          '    <br>&bull; Slab self-weight: $0.20 \\times 25 = 5.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Drop excess weight averaged: $\\approx 0.30\\text{ kN/m}^2$\n'
                          '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.0 + 0.30 + 1.0 + 6.0) = 1.5 \\times '
                          '12.3 = 18.45\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Total Design Moment ($M_0$) in Long Direction:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Clear Span $L_n = L_1 - D_c = 6.0 - 1.5 = 4.5\\text{ m} \\ge 0.65 L_1 = 3.9\\text{ '
                          'm}$</li>\n'
                          '  <li>Total Design Moment:\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 18.45 \\times 5.0 \\times 4.5 = 415.13\\text{ '
                          'kN}$$\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{415.13 \\times 4.5}{8} = 233.51\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Apportionment for Interior Panel:\n'
                          '    <br>&bull; Total Negative Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 233.51 = '
                          '151.78\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Total Positive Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 233.51 = '
                          '81.73\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Strip Moments & Steel Distribution:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Strip Widths: Column Strip $= 0.5 L_2 = 2.5\\text{ m}$; Middle Strip $= 2.5\\text{ '
                          'm}$.</li>\n'
                          '  <li>Column Strip Negative Moment ($75\\%$ of $151.78 = 113.84\\text{ kN}\\cdot\\text{m}$ '
                          'at drop $d = 225\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{113.84 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 225} = '
                          '1558\\text{ mm}^2 \\implies 623\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia bars @ 180 mm c/c</strong> at top across the column '
                          'strip.</li>\n'
                          '  <li>Column Strip Positive Moment ($60\\%$ of $81.73 = 49.04\\text{ kN}\\cdot\\text{m}$ in '
                          'slab $d = 165\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{49.04 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 165} = '
                          '914\\text{ mm}^2 \\implies 366\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>10 mm dia bars @ 210 mm c/c</strong> at bottom across column '
                          'strip.</li>\n'
                          '  <li>Middle Strip Negative ($25\\%$ of $151.78 = 37.95\\text{ kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>10 mm dia bars @ 260 mm c/c</strong> at top.</li>\n'
                          '  <li>Middle Strip Positive ($40\\%$ of $81.73 = 32.69\\text{ kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>10 mm dia bars @ 260 mm c/c</strong> at bottom.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Punching Shear Check:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>$b_0 = \\pi (D_c + d) = \\pi (1500 + 225) = 5419\\text{ mm}$.</li>\n'
                          '  <li>$V_u = 18.45 \\times (30 - \\frac{\\pi}{4} \\times 1.725^2) = 18.45 \\times (30 - '
                          '2.34) = 510.3\\text{ kN}$.</li>\n'
                          '  <li>$\\tau_v = \\frac{510.3 \\times 10^3}{5419 \\times 225} = 0.419\\text{ N/mm}^2 < '
                          '\\tau_c = 0.25 \\sqrt{20} = 1.118\\text{ N/mm}^2$ [Safe].</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Rectangular flat slab panels '
                          '($5\\text{ m} \\times 6\\text{ m}$) require moments to be calculated independently in both '
                          'directions, using $L_n = 4.5\\text{ m}$ for the long span and $L_n = 3.5\\text{ m}$ for the '
                          'short span.</div>',
    'id': 'rcc_2023_q1_or2',
    'is_or': True,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 2]',
    'qno': 'Q.1 [OR 2]',
    'question': 'Design the interior panel of flat slab (slab with drop and column with column head) 5 m * 6 m in '
                'size, for the super imposed load of 6 kN/m². Provide two way reinforcements. Use M20 concrete and '
                'Fe415 steel. Sketch the reinforcement details.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Preliminary Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Panel Dimensions: $L_1 = 6.0\\text{ m}$ (span in direction of moments considered), $L_2 = '
                '5.0\\text{ m}$ (transverse span)</li>\n'
                '  <li>Superimposed Load: $LL = 6.0\\text{ kN/m}^2$, Floor finish $FF = 1.0\\text{ kN/m}^2$</li>\n'
                '  <li>Column Head Dia: $D_c = 0.25 L = 0.25 \\times 6.0 = 1.5\\text{ m}$</li>\n'
                '  <li>Drop Dimensions: $L_{drop, 1} = \\frac{6.0}{3} = 2.0\\text{ m}$, $L_{drop, 2} = \\frac{5.0}{3} '
                '= 1.67\\text{ m} \\implies$ Adopt drop <strong>$2.2\\text{ m} \\times 2.0\\text{ m}$</strong></li>\n'
                '  <li>Slab Thickness: Deflection control with drops $\\implies t_s = \\frac{6000}{32} \\approx '
                '188\\text{ mm} \\implies$ Adopt <strong>$t_s = 200\\text{ mm}$</strong></li>\n'
                '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 260\\text{ mm}$ (projection = $60\\text{ '
                'mm}$)</li>\n'
                '  <li>Design Loads:\n'
                '    <br>&bull; Slab self-weight: $0.20 \\times 25 = 5.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Drop excess weight averaged: $\\approx 0.30\\text{ kN/m}^2$\n'
                '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.0 + 0.30 + 1.0 + 6.0) = 1.5 \\times 12.3 = '
                '18.45\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Total Design Moment ($M_0$) in Long Direction:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Clear Span $L_n = L_1 - D_c = 6.0 - 1.5 = 4.5\\text{ m} \\ge 0.65 L_1 = 3.9\\text{ m}$</li>\n'
                '  <li>Total Design Moment:\n'
                '    $$W = w_u \\times L_2 \\times L_n = 18.45 \\times 5.0 \\times 4.5 = 415.13\\text{ kN}$$\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{415.13 \\times 4.5}{8} = 233.51\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Apportionment for Interior Panel:\n'
                '    <br>&bull; Total Negative Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 233.51 = 151.78\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Total Positive Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 233.51 = 81.73\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Strip Moments & Steel Distribution:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Strip Widths: Column Strip $= 0.5 L_2 = 2.5\\text{ m}$; Middle Strip $= 2.5\\text{ m}$.</li>\n'
                '  <li>Column Strip Negative Moment ($75\\%$ of $151.78 = 113.84\\text{ kN}\\cdot\\text{m}$ at drop $d '
                '= 225\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{113.84 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 225} = 1558\\text{ '
                'mm}^2 \\implies 623\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia bars @ 180 mm c/c</strong> at top across the column strip.</li>\n'
                '  <li>Column Strip Positive Moment ($60\\%$ of $81.73 = 49.04\\text{ kN}\\cdot\\text{m}$ in slab $d = '
                '165\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{49.04 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 165} = 914\\text{ '
                'mm}^2 \\implies 366\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>10 mm dia bars @ 210 mm c/c</strong> at bottom across column strip.</li>\n'
                '  <li>Middle Strip Negative ($25\\%$ of $151.78 = 37.95\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>10 mm dia bars @ 260 mm c/c</strong> at top.</li>\n'
                '  <li>Middle Strip Positive ($40\\%$ of $81.73 = 32.69\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>10 mm dia bars @ 260 mm c/c</strong> at bottom.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Punching Shear Check:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>$b_0 = \\pi (D_c + d) = \\pi (1500 + 225) = 5419\\text{ mm}$.</li>\n'
                '  <li>$V_u = 18.45 \\times (30 - \\frac{\\pi}{4} \\times 1.725^2) = 18.45 \\times (30 - 2.34) = '
                '510.3\\text{ kN}$.</li>\n'
                '  <li>$\\tau_v = \\frac{510.3 \\times 10^3}{5419 \\times 225} = 0.419\\text{ N/mm}^2 < \\tau_c = 0.25 '
                '\\sqrt{20} = 1.118\\text{ N/mm}^2$ [Safe].</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Rectangular flat slab panels ($5\\text{ '
                'm} \\times 6\\text{ m}$) require moments to be calculated independently in both directions, using '
                '$L_n = 4.5\\text{ m}$ for the long span and $L_n = 3.5\\text{ m}$ for the short span.</div>',
    'topic': 'Interior Panel Flat Slab Design (5m x 6m)',
    'topic_id': 'rcc_flat_slab_interior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Ratio Formulation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 450\\text{ kL} = 450\\text{ m}^3$; Assume water depth $H = 4.5\\text{ '
                          'm}$, Freeboard $FB = 0.3\\text{ m}$</li>\n'
                          '  <li>Diameter:\n'
                          '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 450 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                          '11.28\\text{ m} \\approx 11.5\\text{ m} \\implies R = 5.75\\text{ m}$$</li>\n'
                          '  <li>Trial Wall Thickness: $t = 220\\text{ mm} = 0.22\\text{ m}$</li>\n'
                          '  <li>Dimension Parameter:\n'
                          '    $$\\frac{H^2}{D t} = \\frac{4.5^2}{11.5 \\times 0.22} = \\frac{20.25}{2.53} = '
                          '8.0$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Internal Actions (IS 3370 Part IV Coefficients for $H^2 / Dt = '
                          '8$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Hoop Tension (at depth $0.6 H = 2.7\\text{ m}$):\n'
                          '    $$\\text{Tension Coeff } = 0.575 \\implies T_{max} = 0.575 \\times \\gamma_w H R = '
                          '0.575 \\times 10 \\times 4.5 \\times 5.75 = 148.78\\text{ kN/m}$$</li>\n'
                          '  <li>Maximum Fixed-Base Bending Moment (at base):\n'
                          '    $$\\text{Moment Coeff } = -0.0146 \\implies M_{base} = 0.0146 \\times \\gamma_w H^3 = '
                          '0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Maximum Base Shear:\n'
                          '    $$V_{base} = 0.174 \\times \\gamma_w H^2 = 0.174 \\times 10 \\times 4.5^2 = '
                          '35.24\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Reinforcement & Crack Width Sizing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Hoop Reinforcement at $0.6 H$ ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia hoop rings @ 170 mm c/c on outer face</strong> ($A_{st} = '
                          '1182\\text{ mm}^2/\\text{m}$) and 10 mm dia hoops @ 200 mm c/c on inner face.</li>\n'
                          '  <li>Vertical Reinforcement at Base ($d = 220 - 35 = 185\\text{ mm}$):\n'
                          '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{13.31 '
                          '\\times 10^6}{130 \\times 0.85 \\times 185} = 651\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> ($A_{st} = 665\\text{ '
                          'mm}^2/\\text{m}$) on water face at base.</li>\n'
                          '  <li>Uncracked Concrete Tensile Stress Check:\n'
                          '    $$\\sigma_{ct} = \\frac{148780}{1000 \\times 220 + 10 \\times 1182} = 0.642\\text{ '
                          'N/mm}^2 < 1.3\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Provide a continuous 200 mm '
                          'wide PVC dumbbell water stop along the circular footing joint with 12 mm starter dowels '
                          'extending 600 mm into the wall.</div>',
    'id': 'rcc_2023_q2',
    'is_or': False,
    'marks': 18,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2',
    'qno': 'Q.2',
    'question': 'Design a circular tank for capacity of 450 kL resting on the ground. The walls are fixed at base and '
                'free at top. Use M25 concrete and Fe415 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Ratio Formulation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 450\\text{ kL} = 450\\text{ m}^3$; Assume water depth $H = 4.5\\text{ m}$, '
                'Freeboard $FB = 0.3\\text{ m}$</li>\n'
                '  <li>Diameter:\n'
                '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 450 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
                '\\approx 11.5\\text{ m} \\implies R = 5.75\\text{ m}$$</li>\n'
                '  <li>Trial Wall Thickness: $t = 220\\text{ mm} = 0.22\\text{ m}$</li>\n'
                '  <li>Dimension Parameter:\n'
                '    $$\\frac{H^2}{D t} = \\frac{4.5^2}{11.5 \\times 0.22} = \\frac{20.25}{2.53} = 8.0$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Internal Actions (IS 3370 Part IV Coefficients for $H^2 / Dt = 8$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Hoop Tension (at depth $0.6 H = 2.7\\text{ m}$):\n'
                '    $$\\text{Tension Coeff } = 0.575 \\implies T_{max} = 0.575 \\times \\gamma_w H R = 0.575 \\times '
                '10 \\times 4.5 \\times 5.75 = 148.78\\text{ kN/m}$$</li>\n'
                '  <li>Maximum Fixed-Base Bending Moment (at base):\n'
                '    $$\\text{Moment Coeff } = -0.0146 \\implies M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 '
                '\\times 10 \\times 4.5^3 = 13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Maximum Base Shear:\n'
                '    $$V_{base} = 0.174 \\times \\gamma_w H^2 = 0.174 \\times 10 \\times 4.5^2 = 35.24\\text{ '
                'kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Reinforcement & Crack Width Sizing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Hoop Reinforcement at $0.6 H$ ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia hoop rings @ 170 mm c/c on outer face</strong> ($A_{st} = 1182\\text{ '
                'mm}^2/\\text{m}$) and 10 mm dia hoops @ 200 mm c/c on inner face.</li>\n'
                '  <li>Vertical Reinforcement at Base ($d = 220 - 35 = 185\\text{ mm}$):\n'
                '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} \\cdot j \\cdot d} = \\frac{13.31 \\times '
                '10^6}{130 \\times 0.85 \\times 185} = 651\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> ($A_{st} = 665\\text{ '
                'mm}^2/\\text{m}$) on water face at base.</li>\n'
                '  <li>Uncracked Concrete Tensile Stress Check:\n'
                '    $$\\sigma_{ct} = \\frac{148780}{1000 \\times 220 + 10 \\times 1182} = 0.642\\text{ N/mm}^2 < '
                '1.3\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Provide a continuous 200 mm wide PVC '
                'dumbbell water stop along the circular footing joint with 12 mm starter dowels extending 600 mm into '
                'the wall.</div>',
    'topic': 'Fixed-Base Circular Water Tank Design (450 kL)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Load Allocation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Dimensions: Short span $L_x = 9.0\\text{ m}$, Long span $L_y = 12.6\\text{ m}$</li>\n'
                          '  <li>Rib Spacing: $s_x = s_y = 1.8\\text{ m}$ c/c</li>\n'
                          '  <li>Topping slab: $t_s = 80\\text{ mm}$; Rib size: Width $b_w = 150\\text{ mm}$, Depth $D '
                          '= 550\\text{ mm}$ ($d = 500\\text{ mm}$)</li>\n'
                          '  <li>Loads per square metre:\n'
                          '    <br>&bull; Slab self-weight: $0.08 \\times 25 = 2.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Rib self-weight: $(0.55 - 0.08) \\times 0.15 \\times 25 \\times \\frac{1.8 + '
                          '1.8}{1.8 \\times 1.8} = 1.96\\text{ kN/m}^2$\n'
                          '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $1.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Factored Load: $q_u = 1.5 \\times (2.0 + 1.96 + 1.0 + 1.5) = 1.5 '
                          '\\times 6.46 = 9.69\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Load Sharing Between Spans:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Aspect Ratio: $\\frac{L_y}{L_x} = \\frac{12.6}{9.0} = 1.40$\n'
                          '    $$q_{ux} = q_u \\left( \\frac{12.6^4}{9.0^4 + 12.6^4} \\right) = 9.69 \\times '
                          '\\frac{25204.7}{6561 + 25204.7} = 9.69 \\times 0.7934 = 7.69\\text{ kN/m}^2$$\n'
                          '    $$q_{uy} = q_u - q_{ux} = 9.69 - 7.69 = 2.00\\text{ kN/m}^2$$</li>\n'
                          '  <li>Load per metre on central short rib ($s = 1.8\\text{ m}$):\n'
                          '    $$w_{ux} = 7.69 \\times 1.8 = 13.84\\text{ kN/m}$$</li>\n'
                          '  <li>Load per metre on central long rib:\n'
                          '    $$w_{uy} = 2.00 \\times 1.8 = 3.60\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Rib Design (Critical Short Span $L_x = 9.0\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Bending Moment:\n'
                          '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{13.84 \\times 9.0^2}{8} = 140.13\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Shear Force:\n'
                          '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{13.84 \\times 9.0}{2} = 62.28\\text{ '
                          'kN}$$</li>\n'
                          '  <li>Tensile Steel Area ($f_y = 415\\text{ N/mm}^2, d = 500\\text{ mm}, b_f = 1800\\text{ '
                          'mm}$):\n'
                          '    $$A_{st} = \\frac{0.5 \\times 20}{415} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times '
                          '140.13 \\times 10^6}{20 \\times 1800 \\times 500^2}} \\right] \\times 1800 \\times 500 = '
                          '801\\text{ mm}^2$$\n'
                          '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st, prov} = 942\\text{ mm}^2$) at '
                          'bottom.</li>\n'
                          '  <li>Long-Span Rib ($M_{uy} = \\frac{3.60 \\times 12.6^2}{8} = 71.44\\text{ '
                          'kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>3 nos. 16 mm dia bars</strong> ($A_{st} = 603\\text{ mm}^2$).</li>\n'
                          '  <li>Stirrups: Provide <strong>8 mm dia 2-legged stirrups @ 150 mm c/c</strong> at '
                          'ends.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> When $L_y / L_x = 1.4$, short '
                          'ribs carry ~80% of total floor weight, demonstrating why deep coffered rib beams are needed '
                          'along the short span.</div>',
    'id': 'rcc_2023_q3',
    'is_or': False,
    'marks': 18,
    'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3',
    'qno': 'Q.3',
    'question': 'Design a grid slab to cover a floor area of 9 m* 12.6 m. The spacing of the ribs in mutually '
                'perpendicular direction being 1.8 m c/c. Live is load 1.5 kN/m². Adopt M20 grade of concrete and Fe '
                '415 steel by using approximate method (Rankine Grasshoff theory).',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Load Allocation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Dimensions: Short span $L_x = 9.0\\text{ m}$, Long span $L_y = 12.6\\text{ m}$</li>\n'
                '  <li>Rib Spacing: $s_x = s_y = 1.8\\text{ m}$ c/c</li>\n'
                '  <li>Topping slab: $t_s = 80\\text{ mm}$; Rib size: Width $b_w = 150\\text{ mm}$, Depth $D = '
                '550\\text{ mm}$ ($d = 500\\text{ mm}$)</li>\n'
                '  <li>Loads per square metre:\n'
                '    <br>&bull; Slab self-weight: $0.08 \\times 25 = 2.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Rib self-weight: $(0.55 - 0.08) \\times 0.15 \\times 25 \\times \\frac{1.8 + 1.8}{1.8 '
                '\\times 1.8} = 1.96\\text{ kN/m}^2$\n'
                '    <br>&bull; Floor finish: $1.0\\text{ kN/m}^2$; Live Load: $1.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Factored Load: $q_u = 1.5 \\times (2.0 + 1.96 + 1.0 + 1.5) = 1.5 \\times 6.46 = '
                '9.69\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Load Sharing Between Spans:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Aspect Ratio: $\\frac{L_y}{L_x} = \\frac{12.6}{9.0} = 1.40$\n'
                '    $$q_{ux} = q_u \\left( \\frac{12.6^4}{9.0^4 + 12.6^4} \\right) = 9.69 \\times '
                '\\frac{25204.7}{6561 + 25204.7} = 9.69 \\times 0.7934 = 7.69\\text{ kN/m}^2$$\n'
                '    $$q_{uy} = q_u - q_{ux} = 9.69 - 7.69 = 2.00\\text{ kN/m}^2$$</li>\n'
                '  <li>Load per metre on central short rib ($s = 1.8\\text{ m}$):\n'
                '    $$w_{ux} = 7.69 \\times 1.8 = 13.84\\text{ kN/m}$$</li>\n'
                '  <li>Load per metre on central long rib:\n'
                '    $$w_{uy} = 2.00 \\times 1.8 = 3.60\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Rib Design (Critical Short Span $L_x = 9.0\\text{ m}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Bending Moment:\n'
                '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{13.84 \\times 9.0^2}{8} = 140.13\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Shear Force:\n'
                '    $$V_{ux} = \\frac{w_{ux} L_x}{2} = \\frac{13.84 \\times 9.0}{2} = 62.28\\text{ kN}$$</li>\n'
                '  <li>Tensile Steel Area ($f_y = 415\\text{ N/mm}^2, d = 500\\text{ mm}, b_f = 1800\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{0.5 \\times 20}{415} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times 140.13 \\times '
                '10^6}{20 \\times 1800 \\times 500^2}} \\right] \\times 1800 \\times 500 = 801\\text{ mm}^2$$\n'
                '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st, prov} = 942\\text{ mm}^2$) at '
                'bottom.</li>\n'
                '  <li>Long-Span Rib ($M_{uy} = \\frac{3.60 \\times 12.6^2}{8} = 71.44\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>3 nos. 16 mm dia bars</strong> ($A_{st} = 603\\text{ mm}^2$).</li>\n'
                '  <li>Stirrups: Provide <strong>8 mm dia 2-legged stirrups @ 150 mm c/c</strong> at ends.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> When $L_y / L_x = 1.4$, short ribs carry '
                '~80% of total floor weight, demonstrating why deep coffered rib beams are needed along the short '
                'span.</div>',
    'topic': 'Grid Slab Design (9m x 12.6m by Rankine-Grashoff)',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_underground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Dimensions & Structural Framing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Tank Dimensions: $L = 6.4\\text{ m}, B = 3.0\\text{ m}$, Total Height $H = 3.2\\text{ '
                          'm}$, Freeboard $FB = 0.3\\text{ m} \\implies h = 2.9\\text{ m}$</li>\n'
                          '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{6.4}{3.0} = 2.13 > 2.0 \\implies$ Long wall '
                          'behaves as a vertical cantilever; Short wall spans horizontally between long walls.</li>\n'
                          '  <li>Soil parameters: $\\gamma_s = 18\\text{ kN/m}^3, \\phi = 30^\\circ \\implies K_a = '
                          '0.333$. Dry earth pressure at base $p_e = K_a \\gamma_s H = \\frac{1}{3} \\times 18 \\times '
                          '3.2 = 19.2\\text{ kN/m}^2$. Internal water pressure at base $p_w = \\gamma_w h = 10 \\times '
                          '2.9 = 29.0\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Long Wall Design (Cantilever Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Case A (Tank Full, No Soil Outside):\n'
                          '    $$M_{cant} = \\frac{1}{6} \\gamma_w h^3 = \\frac{1}{6} \\times 10 \\times 2.9^3 = '
                          '40.65\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Case B (Tank Empty, Full Soil Pressure Outside):\n'
                          '    $$M_{cant, soil} = \\frac{1}{6} K_a \\gamma_s H^3 = \\frac{1}{6} \\times 19.2 \\times '
                          '3.2^2 = 32.77\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Governing Bending Moment: $M = 40.65\\text{ kN}\\cdot\\text{m/m}$ (tending to crack '
                          'inside face at base).</li>\n'
                          '  <li>Effective Depth required ($Q = 1.15\\text{ N/mm}^2$):\n'
                          '    $$d = \\sqrt{\\frac{40.65 \\times 10^6}{1000 \\times 1.15}} = 188\\text{ mm} \\implies '
                          '\\text{Adopt overall thickness } D = 250\\text{ mm } (d = 210\\text{ mm})$$</li>\n'
                          '  <li>Vertical Reinforcement at Base (Inner face):\n'
                          '    $$A_{st} = \\frac{40.65 \\times 10^6}{130 \\times 0.85 \\times 210} = 1751\\text{ '
                          'mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 1827\\text{ '
                          'mm}^2/\\text{m}$) on inner face.</li>\n'
                          '  <li>Vertical Steel on Outer face (for Case B earth pressure):\n'
                          '    $$A_{st} = \\frac{32.77 \\times 10^6}{130 \\times 0.85 \\times 210} = 1412\\text{ '
                          'mm}^2/\\text{m} \\implies \\mathbf{16\\text{ mm dia @ 140 mm c/c}} \\ (A_{st} = 1436\\text{ '
                          'mm}^2/\\text{m}).$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Short Wall Design ($B = 3.0\\text{ m}$, Horizontal Frame Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Water pressure at mid-height ($y = 1.45\\text{ m}$): $p = 10 \\times 1.45 = '
                          '14.5\\text{ kN/m}^2$.</li>\n'
                          '  <li>Corner Support Moment: $M_{corner} = \\frac{p B^2}{12} = \\frac{14.5 \\times '
                          '3.0^2}{12} = 10.88\\text{ kN}\\cdot\\text{m}$.</li>\n'
                          '  <li>Provide <strong>12 mm dia horizontal bars @ 150 mm c/c</strong> on both faces of '
                          'short walls.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> In underground tanks with $L/B '
                          '> 2$, long walls must be securely keyed into the base raft with a 75 mm rebate to transmit '
                          'cantilever base shears.</div>',
    'id': 'rcc_2023_q4',
    'is_or': False,
    'marks': 18,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4',
    'qno': 'Q.4',
    'question': 'Design wall of underground rectangular water tank of dimensions 6.4 m*3 m*3.2 m with free board of '
                '0.3 m. Use M25 grade of concrete and Fe415 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Structural Framing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Tank Dimensions: $L = 6.4\\text{ m}, B = 3.0\\text{ m}$, Total Height $H = 3.2\\text{ m}$, '
                'Freeboard $FB = 0.3\\text{ m} \\implies h = 2.9\\text{ m}$</li>\n'
                '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{6.4}{3.0} = 2.13 > 2.0 \\implies$ Long wall behaves as a '
                'vertical cantilever; Short wall spans horizontally between long walls.</li>\n'
                '  <li>Soil parameters: $\\gamma_s = 18\\text{ kN/m}^3, \\phi = 30^\\circ \\implies K_a = 0.333$. Dry '
                'earth pressure at base $p_e = K_a \\gamma_s H = \\frac{1}{3} \\times 18 \\times 3.2 = 19.2\\text{ '
                'kN/m}^2$. Internal water pressure at base $p_w = \\gamma_w h = 10 \\times 2.9 = 29.0\\text{ '
                'kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Long Wall Design (Cantilever Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Case A (Tank Full, No Soil Outside):\n'
                '    $$M_{cant} = \\frac{1}{6} \\gamma_w h^3 = \\frac{1}{6} \\times 10 \\times 2.9^3 = 40.65\\text{ '
                'kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Case B (Tank Empty, Full Soil Pressure Outside):\n'
                '    $$M_{cant, soil} = \\frac{1}{6} K_a \\gamma_s H^3 = \\frac{1}{6} \\times 19.2 \\times 3.2^2 = '
                '32.77\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Governing Bending Moment: $M = 40.65\\text{ kN}\\cdot\\text{m/m}$ (tending to crack inside face '
                'at base).</li>\n'
                '  <li>Effective Depth required ($Q = 1.15\\text{ N/mm}^2$):\n'
                '    $$d = \\sqrt{\\frac{40.65 \\times 10^6}{1000 \\times 1.15}} = 188\\text{ mm} \\implies '
                '\\text{Adopt overall thickness } D = 250\\text{ mm } (d = 210\\text{ mm})$$</li>\n'
                '  <li>Vertical Reinforcement at Base (Inner face):\n'
                '    $$A_{st} = \\frac{40.65 \\times 10^6}{130 \\times 0.85 \\times 210} = 1751\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 1827\\text{ '
                'mm}^2/\\text{m}$) on inner face.</li>\n'
                '  <li>Vertical Steel on Outer face (for Case B earth pressure):\n'
                '    $$A_{st} = \\frac{32.77 \\times 10^6}{130 \\times 0.85 \\times 210} = 1412\\text{ mm}^2/\\text{m} '
                '\\implies \\mathbf{16\\text{ mm dia @ 140 mm c/c}} \\ (A_{st} = 1436\\text{ mm}^2/\\text{m}).$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Short Wall Design ($B = 3.0\\text{ m}$, Horizontal Frame Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Water pressure at mid-height ($y = 1.45\\text{ m}$): $p = 10 \\times 1.45 = 14.5\\text{ '
                'kN/m}^2$.</li>\n'
                '  <li>Corner Support Moment: $M_{corner} = \\frac{p B^2}{12} = \\frac{14.5 \\times 3.0^2}{12} = '
                '10.88\\text{ kN}\\cdot\\text{m}$.</li>\n'
                '  <li>Provide <strong>12 mm dia horizontal bars @ 150 mm c/c</strong> on both faces of short '
                'walls.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> In underground tanks with $L/B > 2$, '
                'long walls must be securely keyed into the base raft with a 75 mm rebate to transmit cantilever base '
                'shears.</div>',
    'topic': 'Underground Rectangular Tank Wall Design (6.4m x 3m x 3.2m)',
    'topic_id': 'rcc_underground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_silo_theory',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Core Engineering & Theoretical Distinctions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Plane of Rupture Intersection (Fundamental Definition):</strong>\n'
                          '    <br>&bull; <em>Bunker:</em> The failure wedge / Coulomb plane of rupture cuts the free '
                          'top grain surface before meeting the opposite wall ($h \\le b \\tan(45^\\circ + '
                          '\\phi/2)$).\n'
                          '    <br>&bull; <em>Silo:</em> The plane of rupture hits the opposite wall long before '
                          'reaching the top surface ($h > b \\tan(45^\\circ + \\phi/2)$).</li>\n'
                          '  <li><strong>2. Pressure Distribution Profiles:</strong>\n'
                          '    <br>&bull; <em>Bunker:</em> Triangular hydrostatic-like distribution ($p = K_a \\gamma '
                          "h$) governed by Rankine's earth pressure theory.\n"
                          "    <br>&bull; <em>Silo:</em> Curved asymptotic distribution governed by Janssen's theory, "
                          'where friction balances gravity and lateral pressure approaches an upper limit $p_h \\to '
                          "\\frac{\\gamma R}{\\mu'}$.</li>\n"
                          '  <li><strong>3. Wall Loading & Action:</strong>\n'
                          '    <br>&bull; <em>Bunker:</em> Walls experience bending moments and direct tension as '
                          'continuous horizontal frames.\n'
                          '    <br>&bull; <em>Silo:</em> Cylindrical walls experience pure circumferential hoop '
                          'tension combined with heavy vertical compressive thrust due to grain friction.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> An 8 m x 8 m x 6 m coal bin is '
                          'a bunker, whereas a 6 m diameter x 25 m tall cement cylinder is a silo.</div>',
    'id': 'rcc_2023_q5_a',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Differentiate between bunker and silos.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Core Engineering & Theoretical Distinctions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Plane of Rupture Intersection (Fundamental Definition):</strong>\n'
                '    <br>&bull; <em>Bunker:</em> The failure wedge / Coulomb plane of rupture cuts the free top grain '
                'surface before meeting the opposite wall ($h \\le b \\tan(45^\\circ + \\phi/2)$).\n'
                '    <br>&bull; <em>Silo:</em> The plane of rupture hits the opposite wall long before reaching the '
                'top surface ($h > b \\tan(45^\\circ + \\phi/2)$).</li>\n'
                '  <li><strong>2. Pressure Distribution Profiles:</strong>\n'
                '    <br>&bull; <em>Bunker:</em> Triangular hydrostatic-like distribution ($p = K_a \\gamma h$) '
                "governed by Rankine's earth pressure theory.\n"
                "    <br>&bull; <em>Silo:</em> Curved asymptotic distribution governed by Janssen's theory, where "
                'friction balances gravity and lateral pressure approaches an upper limit $p_h \\to \\frac{\\gamma '
                "R}{\\mu'}$.</li>\n"
                '  <li><strong>3. Wall Loading & Action:</strong>\n'
                '    <br>&bull; <em>Bunker:</em> Walls experience bending moments and direct tension as continuous '
                'horizontal frames.\n'
                '    <br>&bull; <em>Silo:</em> Cylindrical walls experience pure circumferential hoop tension combined '
                'with heavy vertical compressive thrust due to grain friction.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> An 8 m x 8 m x 6 m coal bin is a bunker, '
                'whereas a 6 m diameter x 25 m tall cement cylinder is a silo.</div>',
    'topic': 'Bunker vs Silo Contrast & Failure Mechanics',
    'topic_id': 'rcc_bunker_silo_theory',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Analytical Procedures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li><strong>Carpenter's Method Procedure:</strong>\n"
                          '    <br>&bull; Assumes hydrostatic load is partitioned into two components: triangular load '
                          'carried by vertical cantilever bending, and remaining load carried by hoop rings.\n'
                          '    <br>&bull; Uses deflection compatibility charts by equating cantilever deflection '
                          '$\\delta_c = \\frac{p_c y^4}{8 E I}$ with circular ring dilation $\\delta_r = \\frac{p_r '
                          'R^2}{E t}$.\n'
                          '    <br>&bull; Evaluates maximum base bending moment from empirical cantilever load '
                          'fractions.</li>\n'
                          "  <li><strong>Reissner's Method Procedure:</strong>\n"
                          '    <br>&bull; Solves the complete thin cylindrical shell differential equation:\n'
                          '    $$\\frac{d^4 w}{d y^4} + 4 \\beta^4 w = \\frac{\\gamma_w (H - y)}{D}$$\n'
                          '    <br>&bull; Evaluates exact general solution: $w(y) = e^{-\\beta y} (A \\cos\\beta y + B '
                          '\\sin\\beta y) + \\frac{\\gamma_w (H - y)}{4 \\beta^4 D}$.\n'
                          '    <br>&bull; Imposes rigid edge clamping boundary conditions ($w = 0, \\frac{dw}{dy} = 0$ '
                          'at $y = 0$).\n'
                          '    <br>&bull; Directly derives exact closed-form expressions for base bending moment $M = '
                          '-D \\frac{d^2 w}{d y^2}$ and hoop tension $T = \\frac{E t w}{R}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Critical Evaluation — Which is Better and Why:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li><strong>Reissner's method is distinctly superior:</strong>\n"
                          "    <br>&bull; <em>Mathematical Rigor:</em> Reissner's theory models true 3D shell "
                          'membrane-bending interaction rather than decoupling 1D beam strips.\n'
                          '    <br>&bull; <em>Standardization:</em> Indian Standard IS 3370 (Part IV) Tables 9, 10, '
                          "and 11 are computed directly from Reissner's shell equations.\n"
                          '    <br>&bull; <em>Safety & Watertightness:</em> Accurately captures the sharp base moment '
                          'attenuation zone, preventing over-reinforcement at mid-height and under-reinforcement at '
                          'the joint.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Reissner\'s method accurately '
                          "pinpoints that peak hoop tension shifts upward to $0.6H$ from the top, whereas Carpenter's "
                          'simplification overestimates base hoop tension.</div>',
    'id': 'rcc_2023_q5_b',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (b)',
    'qno': 'Q.5 (b)',
    'question': "Write the procedure for Carpenter's and Reissner's method for design of circular tanks fixed at base. "
                'Comment which is better and why.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Analytical Procedures:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li><strong>Carpenter's Method Procedure:</strong>\n"
                '    <br>&bull; Assumes hydrostatic load is partitioned into two components: triangular load carried '
                'by vertical cantilever bending, and remaining load carried by hoop rings.\n'
                '    <br>&bull; Uses deflection compatibility charts by equating cantilever deflection $\\delta_c = '
                '\\frac{p_c y^4}{8 E I}$ with circular ring dilation $\\delta_r = \\frac{p_r R^2}{E t}$.\n'
                '    <br>&bull; Evaluates maximum base bending moment from empirical cantilever load fractions.</li>\n'
                "  <li><strong>Reissner's Method Procedure:</strong>\n"
                '    <br>&bull; Solves the complete thin cylindrical shell differential equation:\n'
                '    $$\\frac{d^4 w}{d y^4} + 4 \\beta^4 w = \\frac{\\gamma_w (H - y)}{D}$$\n'
                '    <br>&bull; Evaluates exact general solution: $w(y) = e^{-\\beta y} (A \\cos\\beta y + B '
                '\\sin\\beta y) + \\frac{\\gamma_w (H - y)}{4 \\beta^4 D}$.\n'
                '    <br>&bull; Imposes rigid edge clamping boundary conditions ($w = 0, \\frac{dw}{dy} = 0$ at $y = '
                '0$).\n'
                '    <br>&bull; Directly derives exact closed-form expressions for base bending moment $M = -D '
                '\\frac{d^2 w}{d y^2}$ and hoop tension $T = \\frac{E t w}{R}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Critical Evaluation — Which is Better and Why:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li><strong>Reissner's method is distinctly superior:</strong>\n"
                "    <br>&bull; <em>Mathematical Rigor:</em> Reissner's theory models true 3D shell membrane-bending "
                'interaction rather than decoupling 1D beam strips.\n'
                '    <br>&bull; <em>Standardization:</em> Indian Standard IS 3370 (Part IV) Tables 9, 10, and 11 are '
                "computed directly from Reissner's shell equations.\n"
                '    <br>&bull; <em>Safety & Watertightness:</em> Accurately captures the sharp base moment '
                'attenuation zone, preventing over-reinforcement at mid-height and under-reinforcement at the '
                'joint.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Reissner\'s method accurately pinpoints '
                "that peak hoop tension shifts upward to $0.6H$ from the top, whereas Carpenter's simplification "
                'overestimates base hoop tension.</div>',
    'topic': "Carpenter's vs Reissner's Method & Critical Comparison",
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_grid_analysis_methods',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Comprehensive Comparison:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Torsional Coupling ($G J$):</strong>\n'
                          '    <br>&bull; <em>Rankine-Grashoff:</em> Completely neglects torsional rigidity of '
                          'intersecting ribs ($G J = 0$). Assumes isolated simply supported beam strips.\n'
                          '    <br>&bull; <em>Plate Theory (Rigorous):</em> Explicitly includes torsional coupling '
                          'parameter $2H = \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$, accounting for torsional shear '
                          'transfer between perpendicular ribs.</li>\n'
                          '  <li><strong>2. Boundary Condition & Support Modeling:</strong>\n'
                          '    <br>&bull; <em>Rankine-Grashoff:</em> Limited to simply supported rectangular grids '
                          'with uniform rib spacing. Cannot handle continuous or clamped boundaries.\n'
                          '    <br>&bull; <em>Plate Theory:</em> Accommodates arbitrary boundary conditions (fixed, '
                          "simply supported, free edges, column-supported) using Navier's or Levy's series "
                          'solutions.</li>\n'
                          '  <li><strong>3. Moment Economy:</strong>\n'
                          '    <br>&bull; <em>Rankine-Grashoff:</em> Overestimates mid-span bending moments by 15% to '
                          '25% because it does not model diagonal load sharing.\n'
                          '    <br>&bull; <em>Plate Theory:</em> Yields economical bending moments and accurate '
                          'twisting moments ($M_{xy}$) that guide proper web shear design.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Evaluation — Which is Better and Why:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Plate Theory is technically far superior</strong> because it reflects real '
                          'two-dimensional orthotropic continuum behavior, preventing crack formation under twisting '
                          'moments.</li>\n'
                          '  <li>However, <strong>Rankine-Grashoff remains favored for preliminary sizing and manual '
                          'examination calculations</strong> due to its rapid fourth-power closed-form formula ($q_x = '
                          'q \\frac{b^4}{a^4 + b^4}$).</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For large spans ($> 15\\text{ '
                          'm}$), ignoring torsional stiffness via Rankine-Grashoff leads to unnecessarily heavy '
                          'concrete sections and excessive structural dead weight.</div>',
    'id': 'rcc_2023_q5_c',
    'is_or': False,
    'marks': 6,
    'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (c)',
    'qno': 'Q.5 (c)',
    'question': 'Compare Rankine-Grashoff method and plate theory method for design of grid slab and comment which is '
                'better and why.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Comprehensive Comparison:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Torsional Coupling ($G J$):</strong>\n'
                '    <br>&bull; <em>Rankine-Grashoff:</em> Completely neglects torsional rigidity of intersecting ribs '
                '($G J = 0$). Assumes isolated simply supported beam strips.\n'
                '    <br>&bull; <em>Plate Theory (Rigorous):</em> Explicitly includes torsional coupling parameter $2H '
                '= \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$, accounting for torsional shear transfer between '
                'perpendicular ribs.</li>\n'
                '  <li><strong>2. Boundary Condition & Support Modeling:</strong>\n'
                '    <br>&bull; <em>Rankine-Grashoff:</em> Limited to simply supported rectangular grids with uniform '
                'rib spacing. Cannot handle continuous or clamped boundaries.\n'
                '    <br>&bull; <em>Plate Theory:</em> Accommodates arbitrary boundary conditions (fixed, simply '
                "supported, free edges, column-supported) using Navier's or Levy's series solutions.</li>\n"
                '  <li><strong>3. Moment Economy:</strong>\n'
                '    <br>&bull; <em>Rankine-Grashoff:</em> Overestimates mid-span bending moments by 15% to 25% '
                'because it does not model diagonal load sharing.\n'
                '    <br>&bull; <em>Plate Theory:</em> Yields economical bending moments and accurate twisting moments '
                '($M_{xy}$) that guide proper web shear design.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Evaluation — Which is Better and Why:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Plate Theory is technically far superior</strong> because it reflects real '
                'two-dimensional orthotropic continuum behavior, preventing crack formation under twisting moments.</li>\n'
                '  <li>However, <strong>Rankine-Grashoff remains favored for preliminary sizing and manual examination '
                'calculations</strong> due to its rapid fourth-power closed-form formula ($q_x = q \\frac{b^4}{a^4 + '
                'b^4}$).</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For large spans ($> 15\\text{ m}$), '
                'ignoring torsional stiffness via Rankine-Grashoff leads to unnecessarily heavy concrete sections and '
                'excessive structural dead weight.</div>',
    'topic': 'Rankine-Grashoff vs Plate Theory for Grid Slabs',
    'topic_id': 'rcc_grid_analysis_methods',
    'type': 'Theory',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 6\\text{ lakh litres} = 600\\text{ m}^3$</li>\n'
                          '  <li>Assume water depth $H = 4.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ '
                          'Total height $H_t = 4.3\\text{ m}$</li>\n'
                          '  <li>Diameter:\n'
                          '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 600 \\implies D = \\sqrt{\\frac{600}{\\pi}} = '
                          '13.82\\text{ m} \\approx 14.0\\text{ m} \\implies R = 7.0\\text{ m}$$</li>\n'
                          '  <li>Materials: M30 concrete ($\\sigma_{ct} = 1.5\\text{ N/mm}^2$) and Fe 500 steel '
                          '($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack limit $w \\le 0.1\\text{ mm}$ per IS '
                          '3370:2009).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Hoop Tension & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Flexible base experiences zero bending moment $\\implies$ pure hoop tension governs:\n'
                          '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 7.0 = 280\\text{ kN per metre height '
                          'at base}$$</li>\n'
                          '  <li>Area of Hoop Steel required at bottom 1 m:\n'
                          '    $$A_{st} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{280 \\times 10^3}{130} = 2154\\text{ '
                          'mm}^2/\\text{m}$$</li>\n'
                          '  <li>Provide in 2 curtains (outer and inner faces): $1077\\text{ mm}^2/\\text{m}$ each '
                          'face.\n'
                          '    Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> ($A_{st, prov} '
                          '= 2 \\times 1117 = 2234\\text{ mm}^2/\\text{m}$).</li>\n'
                          '  <li>Wall Thickness Check on Uncracked Composite Section ($m = 9.33$):\n'
                          '    $$\\sigma_{ct} = \\frac{280000}{1000 t + 8.33 \\times 2234} \\le 1.5\\text{ N/mm}^2 '
                          '\\implies 1000 t \\ge 186667 - 18609 = 168058 \\implies t \\ge 168\\text{ mm}$$\n'
                          '    Adopt uniform wall thickness: <strong>$t = 200\\text{ mm}$</strong> ($A_{c} = '
                          '200000\\text{ mm}^2$, $\\sigma_{ct} = 1.28\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ '
                          '[Safe]).</li>\n'
                          '  <li>Vertical Reinforcement: $p_{min} = 0.24\\% = 480\\text{ mm}^2/\\text{m} \\implies$ '
                          '<strong>10 mm dia vertical bars @ 160 mm c/c</strong> on both faces.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Detail the base joint with a '
                          '12 mm bitumen-impregnated preformed filler pad and a central vulcanized bulb-type PVC water '
                          'stop.</div>',
    'id': 'rcc_2022_q1_a',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'Design a circular water tank with flexible base for a capacity of 6 lakh litres resting on ground. '
                'The materials are of M30 grade of concrete and HYSD reinforcement of grade Fe500. Sketch the details '
                'of reinforcement.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 6\\text{ lakh litres} = 600\\text{ m}^3$</li>\n'
                '  <li>Assume water depth $H = 4.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ Total height '
                '$H_t = 4.3\\text{ m}$</li>\n'
                '  <li>Diameter:\n'
                '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 600 \\implies D = \\sqrt{\\frac{600}{\\pi}} = 13.82\\text{ m} '
                '\\approx 14.0\\text{ m} \\implies R = 7.0\\text{ m}$$</li>\n'
                '  <li>Materials: M30 concrete ($\\sigma_{ct} = 1.5\\text{ N/mm}^2$) and Fe 500 steel ($\\sigma_{st} = '
                '130\\text{ N/mm}^2$ for crack limit $w \\le 0.1\\text{ mm}$ per IS 3370:2009).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Hoop Tension & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Flexible base experiences zero bending moment $\\implies$ pure hoop tension governs:\n'
                '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 7.0 = 280\\text{ kN per metre height at '
                'base}$$</li>\n'
                '  <li>Area of Hoop Steel required at bottom 1 m:\n'
                '    $$A_{st} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{280 \\times 10^3}{130} = 2154\\text{ '
                'mm}^2/\\text{m}$$</li>\n'
                '  <li>Provide in 2 curtains (outer and inner faces): $1077\\text{ mm}^2/\\text{m}$ each face.\n'
                '    Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> ($A_{st, prov} = 2 '
                '\\times 1117 = 2234\\text{ mm}^2/\\text{m}$).</li>\n'
                '  <li>Wall Thickness Check on Uncracked Composite Section ($m = 9.33$):\n'
                '    $$\\sigma_{ct} = \\frac{280000}{1000 t + 8.33 \\times 2234} \\le 1.5\\text{ N/mm}^2 \\implies '
                '1000 t \\ge 186667 - 18609 = 168058 \\implies t \\ge 168\\text{ mm}$$\n'
                '    Adopt uniform wall thickness: <strong>$t = 200\\text{ mm}$</strong> ($A_{c} = 200000\\text{ '
                'mm}^2$, $\\sigma_{ct} = 1.28\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ [Safe]).</li>\n'
                '  <li>Vertical Reinforcement: $p_{min} = 0.24\\% = 480\\text{ mm}^2/\\text{m} \\implies$ <strong>10 '
                'mm dia vertical bars @ 160 mm c/c</strong> on both faces.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Detail the base joint with a 12 mm '
                'bitumen-impregnated preformed filler pad and a central vulcanized bulb-type PVC water stop.</div>',
    'topic': 'Flexible-Base Circular Water Tank (6 Lakh Litres)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_underground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Structural Framing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Plan: $L = 10\\text{ m}, B = 4\\text{ m}$, Height $H = 3.0\\text{ m}$ covered by a '
                          'top slab.</li>\n'
                          '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{10}{4} = 2.5 > 2.0 \\implies$ Long wall behaves '
                          'as a propped cantilever (fixed at base raft, propped at top by the roof slab); Short wall '
                          'spans horizontally between long walls.</li>\n'
                          "  <li>Design Loads: Saturated earth pressure at base $p_e = (K_a \\gamma' + \\gamma_w) H = "
                          '(\\frac{1}{3} \\times 10 \\times 3) + (10 \\times 3) = 10 + 30 = 40\\text{ kN/m}^2$. '
                          'Internal water pressure $p_w = 10 \\times 3 = 30\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Long Wall Design (Propped Cantilever Action):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>For a propped cantilever with triangular hydrostatic/earth pressure load ($p$ at '
                          'base, $0$ at top):\n'
                          '    <br>&bull; Reaction at top roof prop: $R_{top} = \\frac{1}{10} p H = \\frac{1}{10} '
                          '\\times 40 \\times 3 = 12\\text{ kN/m}$\n'
                          '    <br>&bull; Negative Bending Moment at Base (fixed end):\n'
                          '    $$M_{base} = \\frac{1}{15} p H^2 = \\frac{1}{15} \\times 40 \\times 3^2 = 24.0\\text{ '
                          'kN}\\cdot\\text{m/m}$$\n'
                          '    <br>&bull; Maximum Positive Moment in Span (at $x = 0.55 H$ from top):\n'
                          '    $$M_{span} \\approx 0.0298 p H^2 = 0.0298 \\times 40 \\times 9 = 10.73\\text{ '
                          'kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Wall Thickness: Adopt overall thickness <strong>$D = 250\\text{ mm}$</strong> ($d = '
                          '210\\text{ mm}$) in M25 concrete ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ '
                          'N/mm}^2$).</li>\n'
                          '  <li>Vertical Steel at Base (Inner face):\n'
                          '    $$A_{st} = \\frac{24.0 \\times 10^6}{130 \\times 0.85 \\times 210} = 1034\\text{ '
                          'mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia vertical bars @ 180 mm c/c</strong> ($A_{st} = 1117\\text{ '
                          'mm}^2/\\text{m}$) on inner face at base.</li>\n'
                          '  <li>Vertical Steel in Span (Outer face): Provide <strong>12 mm dia bars @ 150 mm '
                          'c/c</strong> ($A_{st} = 754\\text{ mm}^2/\\text{m}$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Short Wall & Top Slab Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Short Wall ($B = 4\\text{ m}$): Spans horizontally. Maximum corner moment $M = '
                          '\\frac{p B^2}{12} = \\frac{20 \\times 4^2}{12} = 26.67\\text{ kN}\\cdot\\text{m}$. Provide '
                          '<strong>16 mm dia horizontal bars @ 150 mm c/c</strong> on inner face.</li>\n'
                          '  <li>Top Slab ($10\\text{ m} \\times 4\\text{ m}$, covered by 300 mm earth cover + '
                          '$2\\text{ kN/m}^2$ live load):\n'
                          '    <br>&bull; Total load: $w = (0.15 \\times 25) + (0.30 \\times 18) + 2.0 = 3.75 + 5.4 + '
                          '2.0 = 11.15\\text{ kN/m}^2$.\n'
                          '    <br>&bull; One-way slab spanning $4.0\\text{ m}$: $M_u = \\frac{1.5 \\times 11.15 '
                          '\\times 4^2}{8} = 33.45\\text{ kN}\\cdot\\text{m/m}$.\n'
                          '    <br>&bull; Thickness $t_s = 150\\text{ mm}$ ($d = 120\\text{ mm}$).\n'
                          '    <br>&bull; Steel: $A_{st} = \\frac{33.45 \\times 10^6}{0.87 \\times 415 \\times 0.9 '
                          '\\times 120} = 858\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia bars @ 130 '
                          'mm c/c</strong> main steel.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Propping the wall top with a '
                          'monolithic roof slab reduces the base fixed moment from $H^2/6$ ($90\\text{ '
                          'kN}\\cdot\\text{m}$) down to $H^2/15$ ($24\\text{ kN}\\cdot\\text{m}$), saving nearly 40% '
                          'concrete wall volume.</div>',
    'id': 'rcc_2022_q1_b',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'Design and detail the long wall, short wall and top slab of a rectangular underground water tank '
                'having dimensions 10 m * 4m * 3m. The tank is covered at the top. The construction materials are M-25 '
                'grade of concrete and HYSD grade of steel. Sketch the details of reinforcement.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Structural Framing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Plan: $L = 10\\text{ m}, B = 4\\text{ m}$, Height $H = 3.0\\text{ m}$ covered by a top '
                'slab.</li>\n'
                '  <li>Aspect Ratio: $\\frac{L}{B} = \\frac{10}{4} = 2.5 > 2.0 \\implies$ Long wall behaves as a '
                'propped cantilever (fixed at base raft, propped at top by the roof slab); Short wall spans '
                'horizontally between long walls.</li>\n'
                "  <li>Design Loads: Saturated earth pressure at base $p_e = (K_a \\gamma' + \\gamma_w) H = "
                '(\\frac{1}{3} \\times 10 \\times 3) + (10 \\times 3) = 10 + 30 = 40\\text{ kN/m}^2$. Internal water '
                'pressure $p_w = 10 \\times 3 = 30\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Long Wall Design (Propped Cantilever Action):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>For a propped cantilever with triangular hydrostatic/earth pressure load ($p$ at base, $0$ at '
                'top):\n'
                '    <br>&bull; Reaction at top roof prop: $R_{top} = \\frac{1}{10} p H = \\frac{1}{10} \\times 40 '
                '\\times 3 = 12\\text{ kN/m}$\n'
                '    <br>&bull; Negative Bending Moment at Base (fixed end):\n'
                '    $$M_{base} = \\frac{1}{15} p H^2 = \\frac{1}{15} \\times 40 \\times 3^2 = 24.0\\text{ '
                'kN}\\cdot\\text{m/m}$$\n'
                '    <br>&bull; Maximum Positive Moment in Span (at $x = 0.55 H$ from top):\n'
                '    $$M_{span} \\approx 0.0298 p H^2 = 0.0298 \\times 40 \\times 9 = 10.73\\text{ '
                'kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Wall Thickness: Adopt overall thickness <strong>$D = 250\\text{ mm}$</strong> ($d = 210\\text{ '
                'mm}$) in M25 concrete ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                '  <li>Vertical Steel at Base (Inner face):\n'
                '    $$A_{st} = \\frac{24.0 \\times 10^6}{130 \\times 0.85 \\times 210} = 1034\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia vertical bars @ 180 mm c/c</strong> ($A_{st} = 1117\\text{ '
                'mm}^2/\\text{m}$) on inner face at base.</li>\n'
                '  <li>Vertical Steel in Span (Outer face): Provide <strong>12 mm dia bars @ 150 mm c/c</strong> '
                '($A_{st} = 754\\text{ mm}^2/\\text{m}$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Short Wall & Top Slab Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Short Wall ($B = 4\\text{ m}$): Spans horizontally. Maximum corner moment $M = \\frac{p '
                'B^2}{12} = \\frac{20 \\times 4^2}{12} = 26.67\\text{ kN}\\cdot\\text{m}$. Provide <strong>16 mm dia '
                'horizontal bars @ 150 mm c/c</strong> on inner face.</li>\n'
                '  <li>Top Slab ($10\\text{ m} \\times 4\\text{ m}$, covered by 300 mm earth cover + $2\\text{ '
                'kN/m}^2$ live load):\n'
                '    <br>&bull; Total load: $w = (0.15 \\times 25) + (0.30 \\times 18) + 2.0 = 3.75 + 5.4 + 2.0 = '
                '11.15\\text{ kN/m}^2$.\n'
                '    <br>&bull; One-way slab spanning $4.0\\text{ m}$: $M_u = \\frac{1.5 \\times 11.15 \\times 4^2}{8} '
                '= 33.45\\text{ kN}\\cdot\\text{m/m}$.\n'
                '    <br>&bull; Thickness $t_s = 150\\text{ mm}$ ($d = 120\\text{ mm}$).\n'
                '    <br>&bull; Steel: $A_{st} = \\frac{33.45 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 120} '
                '= 858\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia bars @ 130 mm c/c</strong> main '
                'steel.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Propping the wall top with a monolithic '
                'roof slab reduces the base fixed moment from $H^2/6$ ($90\\text{ kN}\\cdot\\text{m}$) down to '
                '$H^2/15$ ($24\\text{ kN}\\cdot\\text{m}$), saving nearly 40% concrete wall volume.</div>',
    'topic': 'Rectangular Underground Water Tank (10m x 4m x 3m)',
    'topic_id': 'rcc_underground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Material Properties:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Diameter $D = 12\\text{ m} \\implies R_1 = 6.0\\text{ m}$; Wall height $H = '
                          '7.2\\text{ m}$</li>\n'
                          '  <li>Top Dome: Rise $h_1 = 1.7\\text{ m} \\implies R_{top} = \\frac{6^2 + 1.7^2}{2 \\times '
                          '1.7} = \\frac{38.89}{3.4} = 11.44\\text{ m}$</li>\n'
                          '  <li>Bottom Dome: Base dia $7.2\\text{ m} \\implies r_0 = 3.6\\text{ m}$, Rise $h_2 = '
                          '1.7\\text{ m} \\implies R_{bot} = \\frac{3.6^2 + 1.7^2}{2 \\times 1.7} = \\frac{15.85}{3.4} '
                          '= 4.66\\text{ m}$</li>\n'
                          '  <li>Conical Dome: Top dia $12\\text{ m}$, Bottom dia $7.2\\text{ m}$, Height $H_c = '
                          '4.1\\text{ m}$\n'
                          '    $$\\tan\\alpha = \\frac{H_c}{(D - D_0)/2} = \\frac{4.1}{2.4} = 1.708 \\implies \\alpha '
                          '= 59.66^\\circ, \\sin\\alpha = 0.863, \\cos\\alpha = 0.505$$</li>\n'
                          '  <li>Materials: M30 concrete ($\\sigma_{cbc} = 10\\text{ N/mm}^2, \\sigma_{ct} = '
                          '1.5\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid '
                          'face).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Component Designs:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Top Dome ($t = 100\\text{ mm}$):</strong>\n'
                          '    <br>&bull; Semi-central angle: $\\sin\\theta_1 = 6 / 11.44 = 0.5245 \\implies \\theta_1 '
                          '= 31.63^\\circ, \\cos\\theta_1 = 0.8514$.\n'
                          '    <br>&bull; Total load $w = (0.10 \\times 25) + 1.5 = 4.0\\text{ kN/m}^2$.\n'
                          '    <br>&bull; Meridional thrust: $T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 '
                          '\\times 11.44}{1 + 0.8514} = 24.72\\text{ kN/m}$.\n'
                          '    <br>&bull; Compressive stress $= \\frac{24720}{1000 \\times 100} = 0.247\\text{ N/mm}^2 '
                          '\\ll 10\\text{ N/mm}^2$ [Safe]. Provide <strong>8 mm dia bars @ 180 mm c/c</strong> '
                          'mesh.</li>\n'
                          '  <li><strong>2. Top Ring Beam ($B_1$):</strong>\n'
                          '    <br>&bull; Inward thrust: $H_1 = T_1 \\cos\\theta_1 = 24.72 \\times 0.8514 = '
                          '21.05\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Tension: $T = 21.05 \\times 6.0 = 126.3\\text{ kN}$.\n'
                          '    <br>&bull; Steel: $A_{st} = \\frac{126.3 \\times 10^3}{130} = 971.5\\text{ mm}^2 '
                          '\\implies$ Provide <strong>6 nos. 16 mm dia bars</strong> ($A_{st} = 1206\\text{ mm}^2$).\n'
                          '    <br>&bull; Section: $350\\text{ mm} \\times 400\\text{ mm}$ with 8 mm stirrups @ 180 mm '
                          'c/c.</li>\n'
                          '  <li><strong>3. Cylindrical Wall ($H = 7.2\\text{ m}, D = 12\\text{ m}$):</strong>\n'
                          '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 '
                          '\\times 7.2 \\times 6.0 = 432\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop Steel: $A_{st} = \\frac{432 \\times 10^3}{130} = 3323\\text{ '
                          'mm}^2/\\text{m}$.\n'
                          '    <br>&bull; Provide <strong>20 mm dia hoops @ 150 mm c/c on both faces</strong> ($A_{st, '
                          'prov} = 4188\\text{ mm}^2/\\text{m}$).\n'
                          '    <br>&bull; Wall thickness: $t = 30 \\times 7.2 + 50 = 266\\text{ mm} \\implies$ Adopt '
                          'uniform $t = 270\\text{ mm}$.\n'
                          '    $$\\sigma_{ct} = \\frac{432000}{1000 \\times 270 + 8.33 \\times 4188} = 1.41\\text{ '
                          'N/mm}^2 < 1.5\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                          '  <li><strong>4. Conical Dome ($t_c = 300\\text{ mm}, \\alpha = 59.66^\\circ$):</strong>\n'
                          '    <br>&bull; Total accumulated gravity load at bottom of cone: $W_T \\approx 13500\\text{ '
                          'kN}$.\n'
                          '    <br>&bull; Meridional thrust at bottom: $T_m = \\frac{W_T}{\\pi D_0 \\sin\\alpha} = '
                          '\\frac{13500}{\\pi \\times 7.2 \\times 0.863} = 691.8\\text{ kN/m}$.\n'
                          '    <br>&bull; Compressive stress $= \\frac{691.8 \\times 10^3}{1000 \\times 300} = '
                          '2.31\\text{ N/mm}^2 \\ll 10\\text{ N/mm}^2$ [Safe]. Provide <strong>16 mm dia bars @ 140 mm '
                          'c/c</strong> along slope.</li>\n'
                          '  <li><strong>5. Bottom Spherical Dome ($t_b = 180\\text{ mm}, R_{bot} = 4.66\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Water head over dome $\\approx 7.2 + 4.1 = 11.3\\text{ m} \\implies w = 113 '
                          '+ (0.18 \\times 25) = 117.5\\text{ kN/m}^2$.\n'
                          '    <br>&bull; Meridional thrust: $T_2 = \\frac{117.5 \\times 4.66}{1 + \\cos 50.6^\\circ} '
                          '= \\frac{547.55}{1 + 0.6347} = 334.9\\text{ kN/m}$. Provide <strong>12 mm dia bars @ 130 mm '
                          'c/c</strong> both ways.</li>\n'
                          '  <li><strong>6. Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7.2\\text{ '
                          'm}$):</strong>\n'
                          '    <br>&bull; Inward conical horizontal force: $H_{inward} = \\frac{T_m}{\\tan '
                          '59.66^\\circ} = \\frac{691.8}{1.708} = 405.0\\text{ kN/m}$.\n'
                          '    <br>&bull; Outward dome horizontal force: $H_{outward} = \\frac{334.9}{\\tan '
                          '50.6^\\circ} = 275.2\\text{ kN/m}$.\n'
                          '    <br>&bull; Net Inward Thrust: $H_{net} = 405.0 - 275.2 = 129.8\\text{ kN/m} \\implies$ '
                          'Hoop Compression $= 129.8 \\times 3.6 = 467.3\\text{ kN}$.\n'
                          '    <br>&bull; Beam Size: <strong>$700\\text{ mm wide} \\times 1200\\text{ mm '
                          'deep}$</strong> with <strong>8 nos. 28 mm dia bars</strong> to resist circular girder '
                          'bending and torsion over 8 columns.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> The steep conical slope of '
                          '59.7° efficiently balances the high water head of 11.3 m on the bottom dome, resulting in a '
                          'modest net hoop compression of 467 kN on the circular girder.</div>',
    'id': 'rcc_2022_q2',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2',
    'qno': 'Q.2',
    'question': 'Design the Top spherical dome, Top Ring beam, cylindrical wall, Bottom Ring Beam, Conical Dome & '
                'Bottom Spherical Dome of an Intze tank having dimensions as - Diameter of tank = 12 m. Height of '
                'Cylindrical Walls = 7.2 m. Rise of Top Dome = 1.7 m. Rise of Bottom Dome = 1.7 m. Height of Conical '
                'Dome = 4.1 m. Diameter of Ring Beam at Junction of Conical Dome & Bottom Spherical Dome = 7.2 m. The '
                'tank is supported on symmetrically placed 8 columns. Use M-30 grade of concrete & Fe 415 grade of '
                'steel. Sketch the details of reinforcement.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Material Properties:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Diameter $D = 12\\text{ m} \\implies R_1 = 6.0\\text{ m}$; Wall height $H = 7.2\\text{ '
                'm}$</li>\n'
                '  <li>Top Dome: Rise $h_1 = 1.7\\text{ m} \\implies R_{top} = \\frac{6^2 + 1.7^2}{2 \\times 1.7} = '
                '\\frac{38.89}{3.4} = 11.44\\text{ m}$</li>\n'
                '  <li>Bottom Dome: Base dia $7.2\\text{ m} \\implies r_0 = 3.6\\text{ m}$, Rise $h_2 = 1.7\\text{ m} '
                '\\implies R_{bot} = \\frac{3.6^2 + 1.7^2}{2 \\times 1.7} = \\frac{15.85}{3.4} = 4.66\\text{ m}$</li>\n'
                '  <li>Conical Dome: Top dia $12\\text{ m}$, Bottom dia $7.2\\text{ m}$, Height $H_c = 4.1\\text{ m}$\n'
                '    $$\\tan\\alpha = \\frac{H_c}{(D - D_0)/2} = \\frac{4.1}{2.4} = 1.708 \\implies \\alpha = '
                '59.66^\\circ, \\sin\\alpha = 0.863, \\cos\\alpha = 0.505$$</li>\n'
                '  <li>Materials: M30 concrete ($\\sigma_{cbc} = 10\\text{ N/mm}^2, \\sigma_{ct} = 1.5\\text{ '
                'N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Component Designs:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Top Dome ($t = 100\\text{ mm}$):</strong>\n'
                '    <br>&bull; Semi-central angle: $\\sin\\theta_1 = 6 / 11.44 = 0.5245 \\implies \\theta_1 = '
                '31.63^\\circ, \\cos\\theta_1 = 0.8514$.\n'
                '    <br>&bull; Total load $w = (0.10 \\times 25) + 1.5 = 4.0\\text{ kN/m}^2$.\n'
                '    <br>&bull; Meridional thrust: $T_1 = \\frac{w R_{top}}{1 + \\cos\\theta_1} = \\frac{4.0 \\times '
                '11.44}{1 + 0.8514} = 24.72\\text{ kN/m}$.\n'
                '    <br>&bull; Compressive stress $= \\frac{24720}{1000 \\times 100} = 0.247\\text{ N/mm}^2 \\ll '
                '10\\text{ N/mm}^2$ [Safe]. Provide <strong>8 mm dia bars @ 180 mm c/c</strong> mesh.</li>\n'
                '  <li><strong>2. Top Ring Beam ($B_1$):</strong>\n'
                '    <br>&bull; Inward thrust: $H_1 = T_1 \\cos\\theta_1 = 24.72 \\times 0.8514 = 21.05\\text{ '
                'kN/m}$.\n'
                '    <br>&bull; Hoop Tension: $T = 21.05 \\times 6.0 = 126.3\\text{ kN}$.\n'
                '    <br>&bull; Steel: $A_{st} = \\frac{126.3 \\times 10^3}{130} = 971.5\\text{ mm}^2 \\implies$ '
                'Provide <strong>6 nos. 16 mm dia bars</strong> ($A_{st} = 1206\\text{ mm}^2$).\n'
                '    <br>&bull; Section: $350\\text{ mm} \\times 400\\text{ mm}$ with 8 mm stirrups @ 180 mm '
                'c/c.</li>\n'
                '  <li><strong>3. Cylindrical Wall ($H = 7.2\\text{ m}, D = 12\\text{ m}$):</strong>\n'
                '    <br>&bull; Maximum Hoop Tension at base: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 \\times 7.2 '
                '\\times 6.0 = 432\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop Steel: $A_{st} = \\frac{432 \\times 10^3}{130} = 3323\\text{ mm}^2/\\text{m}$.\n'
                '    <br>&bull; Provide <strong>20 mm dia hoops @ 150 mm c/c on both faces</strong> ($A_{st, prov} = '
                '4188\\text{ mm}^2/\\text{m}$).\n'
                '    <br>&bull; Wall thickness: $t = 30 \\times 7.2 + 50 = 266\\text{ mm} \\implies$ Adopt uniform $t '
                '= 270\\text{ mm}$.\n'
                '    $$\\sigma_{ct} = \\frac{432000}{1000 \\times 270 + 8.33 \\times 4188} = 1.41\\text{ N/mm}^2 < '
                '1.5\\text{ N/mm}^2 \\quad \\text{[Safe]}$$</li>\n'
                '  <li><strong>4. Conical Dome ($t_c = 300\\text{ mm}, \\alpha = 59.66^\\circ$):</strong>\n'
                '    <br>&bull; Total accumulated gravity load at bottom of cone: $W_T \\approx 13500\\text{ kN}$.\n'
                '    <br>&bull; Meridional thrust at bottom: $T_m = \\frac{W_T}{\\pi D_0 \\sin\\alpha} = '
                '\\frac{13500}{\\pi \\times 7.2 \\times 0.863} = 691.8\\text{ kN/m}$.\n'
                '    <br>&bull; Compressive stress $= \\frac{691.8 \\times 10^3}{1000 \\times 300} = 2.31\\text{ '
                'N/mm}^2 \\ll 10\\text{ N/mm}^2$ [Safe]. Provide <strong>16 mm dia bars @ 140 mm c/c</strong> along '
                'slope.</li>\n'
                '  <li><strong>5. Bottom Spherical Dome ($t_b = 180\\text{ mm}, R_{bot} = 4.66\\text{ m}$):</strong>\n'
                '    <br>&bull; Water head over dome $\\approx 7.2 + 4.1 = 11.3\\text{ m} \\implies w = 113 + (0.18 '
                '\\times 25) = 117.5\\text{ kN/m}^2$.\n'
                '    <br>&bull; Meridional thrust: $T_2 = \\frac{117.5 \\times 4.66}{1 + \\cos 50.6^\\circ} = '
                '\\frac{547.55}{1 + 0.6347} = 334.9\\text{ kN/m}$. Provide <strong>12 mm dia bars @ 130 mm '
                'c/c</strong> both ways.</li>\n'
                '  <li><strong>6. Bottom Ring Girder ($B_2$ over 8 columns at $D_0 = 7.2\\text{ m}$):</strong>\n'
                '    <br>&bull; Inward conical horizontal force: $H_{inward} = \\frac{T_m}{\\tan 59.66^\\circ} = '
                '\\frac{691.8}{1.708} = 405.0\\text{ kN/m}$.\n'
                '    <br>&bull; Outward dome horizontal force: $H_{outward} = \\frac{334.9}{\\tan 50.6^\\circ} = '
                '275.2\\text{ kN/m}$.\n'
                '    <br>&bull; Net Inward Thrust: $H_{net} = 405.0 - 275.2 = 129.8\\text{ kN/m} \\implies$ Hoop '
                'Compression $= 129.8 \\times 3.6 = 467.3\\text{ kN}$.\n'
                '    <br>&bull; Beam Size: <strong>$700\\text{ mm wide} \\times 1200\\text{ mm deep}$</strong> with '
                '<strong>8 nos. 28 mm dia bars</strong> to resist circular girder bending and torsion over 8 '
                'columns.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> The steep conical slope of 59.7° '
                'efficiently balances the high water head of 11.3 m on the bottom dome, resulting in a modest net hoop '
                'compression of 467 kN on the circular girder.</div>',
    'topic': 'Intze Tank Complete Dimensioning & Design (12m dia x 7.2m ht)',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_bunker_silo_theory',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Concise Technical Differences:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Rupture Plane Location:</strong> In a bunker (shallow bin), the Coulomb '
                          'plane of rupture intersects the top free grain surface. In a silo (deep bin), the rupture '
                          'plane intersects the opposite vertical wall before reaching the top.</li>\n'
                          "  <li><strong>2. Lateral Pressure Theory:</strong> Bunkers obey Rankine's linear earth "
                          "pressure theory ($p_h = K_a \\gamma h$). Silos follow Janssen's / Airy's exponential theory "
                          "($p_h = \\frac{\\gamma R}{\\mu'}[1 - e^{-\\mu' K h / R}]$) where wall friction limits peak "
                          'lateral pressure.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> In bunkers, 100% of material '
                          'weight is supported on the bottom hopper; in silos, up to 70% of material weight hangs on '
                          'the vertical walls through friction.</div>',
    'id': 'rcc_2022_q3_a',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': 'Differentiate between Bunker & Silos?',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Concise Technical Differences:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Rupture Plane Location:</strong> In a bunker (shallow bin), the Coulomb plane of '
                'rupture intersects the top free grain surface. In a silo (deep bin), the rupture plane intersects the '
                'opposite vertical wall before reaching the top.</li>\n'
                "  <li><strong>2. Lateral Pressure Theory:</strong> Bunkers obey Rankine's linear earth pressure "
                "theory ($p_h = K_a \\gamma h$). Silos follow Janssen's / Airy's exponential theory ($p_h = "
                "\\frac{\\gamma R}{\\mu'}[1 - e^{-\\mu' K h / R}]$) where wall friction limits peak lateral "
                'pressure.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> In bunkers, 100% of material weight is '
                'supported on the bottom hopper; in silos, up to 70% of material weight hangs on the vertical walls '
                'through friction.</div>',
    'topic': 'Bunker vs Silo Essential Differences',
    'topic_id': 'rcc_bunker_silo_theory',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2022},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_silo_theory',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Geometric Condition of Rupture Plane Intersection:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Let a bin have width $b$, height $h$, material internal friction coefficient $\\mu = '
                          "\\tan\\phi$, and wall friction coefficient $\\mu' = \\tan\\phi'$.</li>\n"
                          "  <li>By Airy's formulation, a bin behaves as a shallow bin (bunker) as long as the plane "
                          'of rupture starting from the bottom heel cuts the top horizontal free surface rather than '
                          'the opposite vertical wall.</li>\n'
                          '  <li>Let $\\theta$ be the angle of inclination of the plane of rupture with the '
                          'horizontal. The horizontal distance from the heel to the point where the plane cuts the top '
                          'surface is:\n'
                          '    $$x = \\frac{h}{\\tan\\theta}$$</li>\n'
                          '  <li>The limiting boundary between a shallow bin and a deep bin occurs when the rupture '
                          'plane exactly passes through the top opposite corner:\n'
                          '    $$x = b \\implies \\tan\\theta = \\frac{h}{b}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Maximizing Wedge Thrust to Find Critical Angle ($\\theta$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>In Airy's theory, the total horizontal thrust per unit length of wall for a shallow "
                          'bin is given by:\n'
                          "    $$P = \\frac{1}{2} w h^2 \\left( \\frac{\\tan\\theta - \\mu}{(1 - \\mu \\mu') + (\\mu + "
                          "\\mu') \\tan\\theta} \\right)$$</li>\n"
                          '  <li>To find the critical plane of rupture that maximizes horizontal thrust $P$, '
                          'differentiate with respect to $\\tan\\theta$ and set $\\frac{dP}{d(\\tan\\theta)} = 0$:\n'
                          "    $$\\tan\\theta = \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}}$$</li>\n"
                          '</ul>\n'
                          '\n'
                          '<strong>3. Critical Limiting Height ($h$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Since at the shallow-to-deep transition threshold $h = b \\tan\\theta$:\n'
                          "    $$h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]$$</li>\n"
                          '  <li><strong>Conclusion:</strong>\n'
                          "    <br>&bull; If $h \\le b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} "
                          '\\right]$, the bin is a <strong>Shallow Bin (Bunker)</strong>.\n'
                          "    <br>&bull; If $h > b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} "
                          '\\right]$, the bin is a <strong>Deep Bin (Silo)</strong>.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For grain with $\\phi = '
                          "30^\\circ$ ($\\mu = 0.577$) and $\\phi' = 20^\\circ$ ($\\mu' = 0.364$), the transition "
                          'depth is $h = 1.62 b$; any bin taller than $1.62 \\times \\text{width}$ must be designed as '
                          'a silo.</div>',
    'id': 'rcc_2022_q3_b',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.3.1'},
    'pi': '1.3.1',
    'q_no': 'Q.3 (b)',
    'qno': 'Q.3 (b)',
    'question': "Using Airy's theory, Show that the height upto which bin behaves as shallow one is given by:\n"
                "h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]",
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Geometric Condition of Rupture Plane Intersection:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Let a bin have width $b$, height $h$, material internal friction coefficient $\\mu = '
                "\\tan\\phi$, and wall friction coefficient $\\mu' = \\tan\\phi'$.</li>\n"
                "  <li>By Airy's formulation, a bin behaves as a shallow bin (bunker) as long as the plane of rupture "
                'starting from the bottom heel cuts the top horizontal free surface rather than the opposite vertical '
                'wall.</li>\n'
                '  <li>Let $\\theta$ be the angle of inclination of the plane of rupture with the horizontal. The '
                'horizontal distance from the heel to the point where the plane cuts the top surface is:\n'
                '    $$x = \\frac{h}{\\tan\\theta}$$</li>\n'
                '  <li>The limiting boundary between a shallow bin and a deep bin occurs when the rupture plane '
                'exactly passes through the top opposite corner:\n'
                '    $$x = b \\implies \\tan\\theta = \\frac{h}{b}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Maximizing Wedge Thrust to Find Critical Angle ($\\theta$):</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>In Airy's theory, the total horizontal thrust per unit length of wall for a shallow bin is "
                'given by:\n'
                "    $$P = \\frac{1}{2} w h^2 \\left( \\frac{\\tan\\theta - \\mu}{(1 - \\mu \\mu') + (\\mu + \\mu') "
                '\\tan\\theta} \\right)$$</li>\n'
                '  <li>To find the critical plane of rupture that maximizes horizontal thrust $P$, differentiate with '
                'respect to $\\tan\\theta$ and set $\\frac{dP}{d(\\tan\\theta)} = 0$:\n'
                "    $$\\tan\\theta = \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}}$$</li>\n"
                '</ul>\n'
                '\n'
                '<strong>3. Critical Limiting Height ($h$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Since at the shallow-to-deep transition threshold $h = b \\tan\\theta$:\n'
                "    $$h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]$$</li>\n"
                '  <li><strong>Conclusion:</strong>\n'
                "    <br>&bull; If $h \\le b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]$, "
                'the bin is a <strong>Shallow Bin (Bunker)</strong>.\n'
                "    <br>&bull; If $h > b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]$, the "
                'bin is a <strong>Deep Bin (Silo)</strong>.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For grain with $\\phi = 30^\\circ$ '
                "($\\mu = 0.577$) and $\\phi' = 20^\\circ$ ($\\mu' = 0.364$), the transition depth is $h = 1.62 b$; "
                'any bin taller than $1.62 \\times \\text{width}$ must be designed as a silo.</div>',
    'topic': "Airy's Theory Derivation for Shallow Bin Critical Height",
    'topic_id': 'rcc_bunker_silo_theory',
    'type': 'Derivation',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Loading & Forces on Circular Girder (From Q.2 Data):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Girder Pitch Circle Diameter: $D_0 = 7.2\\text{ m} \\implies R_0 = 3.6\\text{ m}$, '
                          'supported on $n = 8$ symmetrically spaced columns.</li>\n'
                          '  <li>Total vertical load transferred to the 8 columns: $W_{total} = 13500\\text{ kN}$.\n'
                          '    <br>&bull; Load per column $= \\frac{13500}{8} = 1687.5\\text{ kN}$.\n'
                          '    <br>&bull; Uniformly distributed vertical load on girder: $w = \\frac{13500}{\\pi '
                          '\\times 7.2} = 596.8\\text{ kN/m}$.</li>\n'
                          '  <li>Net Inward Radial Thrust $= 129.8\\text{ kN/m} \\implies$ Hoop Compression $= '
                          '467.3\\text{ kN}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Bending Moment, Torsion & Shear Coefficients ($n = 8$ columns, $2\\theta = '
                          '45^\\circ$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Negative Support Moment over Column (IS 456 / Reynolds):\n'
                          '    $$M_{sup} = -0.0083 w (2 R_0)^2 = -0.0083 \\times 596.8 \\times 7.2^2 = -256.7\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Positive Mid-span Moment:\n'
                          '    $$M_{span} = +0.00415 w (2 R_0)^2 = +0.00415 \\times 596.8 \\times 7.2^2 = '
                          '+128.4\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Torsional Moment ($T_{max}$ occurs at angle $9.5^\\circ$ from support):\n'
                          '    $$T_{max} = 0.00063 w (2 R_0)^2 = 0.00063 \\times 596.8 \\times 7.2^2 = 19.5\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Shear Force at Support face:\n'
                          '    $$V = \\frac{w \\times \\pi D_0}{2 \\times 8} = \\frac{596.8 \\times \\pi \\times '
                          '7.2}{16} = 843.8\\text{ kN}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Beam Size: Width $b = 700\\text{ mm}$, Overall Depth $D = 1200\\text{ mm}$ ($d = '
                          '1120\\text{ mm}$) in M30 concrete.</li>\n'
                          '  <li>Equivalent Bending Moment ($M_{e1} = M_u + 1.7 T_u$):\n'
                          '    $$M_{u, e} = 1.5 \\times 256.7 + 1.7 \\times (1.5 \\times 19.5) = 385.0 + 49.7 = '
                          '434.7\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Main Longitudinal Steel over support:\n'
                          '    $$A_{st} = \\frac{434.7 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 1120} = '
                          '1193\\text{ mm}^2$$\n'
                          '    Provide <strong>6 nos. 28 mm dia bars</strong> ($A_{st} = 3694\\text{ mm}^2$) at top '
                          'over support, and <strong>6 nos. 25 mm dia bars</strong> at bottom at mid-span.</li>\n'
                          '  <li>Transverse Shear & Torsion Stirrups:\n'
                          '    Provide <strong>12 mm dia 4-legged closed stirrups @ 120 mm c/c</strong> '
                          'throughout.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Circular girders must always '
                          'be provided with closed stirrups and side-face longitudinal reinforcement to resist '
                          'circumferential twisting moments inherent in curved-beam kinematics.</div>',
    'id': 'rcc_2022_q3_c',
    'is_or': True,
    'marks': 4,
    'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (c) [OR]',
    'qno': 'Q.3 (c) [OR]',
    'question': 'Design the Bottom Circular girder of an Intze tank given in Q2(a)',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Loading & Forces on Circular Girder (From Q.2 Data):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Girder Pitch Circle Diameter: $D_0 = 7.2\\text{ m} \\implies R_0 = 3.6\\text{ m}$, supported on '
                '$n = 8$ symmetrically spaced columns.</li>\n'
                '  <li>Total vertical load transferred to the 8 columns: $W_{total} = 13500\\text{ kN}$.\n'
                '    <br>&bull; Load per column $= \\frac{13500}{8} = 1687.5\\text{ kN}$.\n'
                '    <br>&bull; Uniformly distributed vertical load on girder: $w = \\frac{13500}{\\pi \\times 7.2} = '
                '596.8\\text{ kN/m}$.</li>\n'
                '  <li>Net Inward Radial Thrust $= 129.8\\text{ kN/m} \\implies$ Hoop Compression $= 467.3\\text{ '
                'kN}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Bending Moment, Torsion & Shear Coefficients ($n = 8$ columns, $2\\theta = '
                '45^\\circ$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Negative Support Moment over Column (IS 456 / Reynolds):\n'
                '    $$M_{sup} = -0.0083 w (2 R_0)^2 = -0.0083 \\times 596.8 \\times 7.2^2 = -256.7\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Positive Mid-span Moment:\n'
                '    $$M_{span} = +0.00415 w (2 R_0)^2 = +0.00415 \\times 596.8 \\times 7.2^2 = +128.4\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Torsional Moment ($T_{max}$ occurs at angle $9.5^\\circ$ from support):\n'
                '    $$T_{max} = 0.00063 w (2 R_0)^2 = 0.00063 \\times 596.8 \\times 7.2^2 = 19.5\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Shear Force at Support face:\n'
                '    $$V = \\frac{w \\times \\pi D_0}{2 \\times 8} = \\frac{596.8 \\times \\pi \\times 7.2}{16} = '
                '843.8\\text{ kN}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Section Sizing & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Beam Size: Width $b = 700\\text{ mm}$, Overall Depth $D = 1200\\text{ mm}$ ($d = 1120\\text{ '
                'mm}$) in M30 concrete.</li>\n'
                '  <li>Equivalent Bending Moment ($M_{e1} = M_u + 1.7 T_u$):\n'
                '    $$M_{u, e} = 1.5 \\times 256.7 + 1.7 \\times (1.5 \\times 19.5) = 385.0 + 49.7 = 434.7\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Main Longitudinal Steel over support:\n'
                '    $$A_{st} = \\frac{434.7 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 1120} = 1193\\text{ '
                'mm}^2$$\n'
                '    Provide <strong>6 nos. 28 mm dia bars</strong> ($A_{st} = 3694\\text{ mm}^2$) at top over '
                'support, and <strong>6 nos. 25 mm dia bars</strong> at bottom at mid-span.</li>\n'
                '  <li>Transverse Shear & Torsion Stirrups:\n'
                '    Provide <strong>12 mm dia 4-legged closed stirrups @ 120 mm c/c</strong> throughout.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Circular girders must always be provided '
                'with closed stirrups and side-face longitudinal reinforcement to resist circumferential twisting '
                'moments inherent in curved-beam kinematics.</div>',
    'topic': 'Bottom Circular Girder Design of Intze Tank',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_silo_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Properties:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $W = 2000\\text{ kN}$; Stored Material (Wheat): Unit weight $\\gamma = '
                          '8.5\\text{ kN/m}^3$</li>\n'
                          '  <li>$\\phi = 28^\\circ \\implies K = \\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = '
                          "0.361$; Wall friction $\\mu' = \\tan 18^\\circ = 0.325$</li>\n"
                          '  <li>Volume required: $V = \\frac{2000}{8.5} = 235.3\\text{ m}^3$</li>\n'
                          '  <li>Select Diameter: $D = 5.0\\text{ m} \\implies R = 2.5\\text{ m}, A = \\frac{\\pi}{4} '
                          '\\times 25 = 19.63\\text{ m}^2$</li>\n'
                          '  <li>Hydraulic Radius: $R_h = \\frac{D}{4} = 1.25\\text{ m}$</li>\n'
                          '  <li>Height of cylinder: $H = \\frac{V}{A} = \\frac{235.3}{19.63} = 12.0\\text{ m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Pressures by Janssen's Theory at Base ($h = 12.0\\text{ m}$):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Exponent:\n'
                          "    $$z = \\frac{\\mu' K h}{R_h} = \\frac{0.325 \\times 0.361 \\times 12.0}{1.25} = "
                          '\\frac{1.408}{1.25} = 1.126$$\n'
                          '    $$1 - e^{-z} = 1 - e^{-1.126} = 1 - 0.3243 = 0.6757$$</li>\n'
                          '  <li>Maximum Horizontal Pressure:\n'
                          "    $$p_h = \\frac{\\gamma R_h}{\\mu'} [1 - e^{-z}] = \\frac{8.5 \\times 1.25}{0.325} "
                          '\\times 0.6757 = 32.69 \\times 0.6757 = 22.09\\text{ kN/m}^2$$</li>\n'
                          '  <li>Apply dynamic factor $1.35$: $p_{h, des} = 1.35 \\times 22.09 = 29.82\\text{ '
                          'kN/m}^2$.</li>\n'
                          '  <li>Vertical pressure: $p_v = \\frac{p_h}{K} = \\frac{22.09}{0.361} = 61.19\\text{ '
                          'kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Side Wall Hoop Steel & Thickness:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Hoop Tension:\n'
                          '    $$T = p_{h, des} \\times \\frac{D}{2} = 29.82 \\times 2.5 = 74.55\\text{ kN/m}$$</li>\n'
                          '  <li>Hoop Steel ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, hoop} = \\frac{74.55 \\times 10^3}{130} = 573.5\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia hoops @ 180 mm c/c</strong> ($A_{st} = 628\\text{ '
                          'mm}^2/\\text{m}$) arranged in two faces.</li>\n'
                          '  <li>Wall Thickness: Adopt <strong>$t = 160\\text{ mm}$</strong> (ensures minimum cover '
                          'and construction rigidity).</li>\n'
                          '  <li>Vertical Steel: Provide <strong>10 mm dia vertical bars @ 180 mm c/c</strong> '
                          '($A_{st} = 436\\text{ mm}^2/\\text{m}$) on both faces.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Conical Bottom Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Slope $\\theta = 45^\\circ$, opening dia $= 0.5\\text{ m}$. Total vertical load '
                          'carried by hopper $\\approx 600\\text{ kN}$.</li>\n'
                          '  <li>Meridional Tension at top edge:\n'
                          '    $$T_m = \\frac{W}{\\pi D \\sin\\theta} = \\frac{600}{\\pi \\times 5.0 \\times 0.7071} = '
                          '54.0\\text{ kN/m}$$</li>\n'
                          '  <li>Provide <strong>12 mm dia bars @ 150 mm c/c</strong> along the slope and <strong>10 '
                          'mm dia hoop bars @ 160 mm c/c</strong>.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Notice that while hydrostatic '
                          'water pressure at 12 m depth would be $120\\text{ kN/m}^2$, grain lateral pressure in the '
                          'silo is only $22.1\\text{ kN/m}^2$ due to substantial friction transfer to the walls.</div>',
    'id': 'rcc_2022_q3_d',
    'is_or': False,
    'marks': 8,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (d)',
    'qno': 'Q.3 (d)',
    'question': "Design the side walls and conical bottom of a Silo using Janssen's theory to store 2000 kN of wheat. "
                'Use M-20 grade of concrete & Fe 415 grade of steel. Sketch the details of reinforcement.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Properties:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $W = 2000\\text{ kN}$; Stored Material (Wheat): Unit weight $\\gamma = 8.5\\text{ '
                'kN/m}^3$</li>\n'
                '  <li>$\\phi = 28^\\circ \\implies K = \\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = 0.361$; '
                "Wall friction $\\mu' = \\tan 18^\\circ = 0.325$</li>\n"
                '  <li>Volume required: $V = \\frac{2000}{8.5} = 235.3\\text{ m}^3$</li>\n'
                '  <li>Select Diameter: $D = 5.0\\text{ m} \\implies R = 2.5\\text{ m}, A = \\frac{\\pi}{4} \\times 25 '
                '= 19.63\\text{ m}^2$</li>\n'
                '  <li>Hydraulic Radius: $R_h = \\frac{D}{4} = 1.25\\text{ m}$</li>\n'
                '  <li>Height of cylinder: $H = \\frac{V}{A} = \\frac{235.3}{19.63} = 12.0\\text{ m}$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Pressures by Janssen's Theory at Base ($h = 12.0\\text{ m}$):</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Exponent:\n'
                "    $$z = \\frac{\\mu' K h}{R_h} = \\frac{0.325 \\times 0.361 \\times 12.0}{1.25} = "
                '\\frac{1.408}{1.25} = 1.126$$\n'
                '    $$1 - e^{-z} = 1 - e^{-1.126} = 1 - 0.3243 = 0.6757$$</li>\n'
                '  <li>Maximum Horizontal Pressure:\n'
                "    $$p_h = \\frac{\\gamma R_h}{\\mu'} [1 - e^{-z}] = \\frac{8.5 \\times 1.25}{0.325} \\times 0.6757 "
                '= 32.69 \\times 0.6757 = 22.09\\text{ kN/m}^2$$</li>\n'
                '  <li>Apply dynamic factor $1.35$: $p_{h, des} = 1.35 \\times 22.09 = 29.82\\text{ kN/m}^2$.</li>\n'
                '  <li>Vertical pressure: $p_v = \\frac{p_h}{K} = \\frac{22.09}{0.361} = 61.19\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Side Wall Hoop Steel & Thickness:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Hoop Tension:\n'
                '    $$T = p_{h, des} \\times \\frac{D}{2} = 29.82 \\times 2.5 = 74.55\\text{ kN/m}$$</li>\n'
                '  <li>Hoop Steel ($f_y = 415\\text{ N/mm}^2, \\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, hoop} = \\frac{74.55 \\times 10^3}{130} = 573.5\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia hoops @ 180 mm c/c</strong> ($A_{st} = 628\\text{ mm}^2/\\text{m}$) '
                'arranged in two faces.</li>\n'
                '  <li>Wall Thickness: Adopt <strong>$t = 160\\text{ mm}$</strong> (ensures minimum cover and '
                'construction rigidity).</li>\n'
                '  <li>Vertical Steel: Provide <strong>10 mm dia vertical bars @ 180 mm c/c</strong> ($A_{st} = '
                '436\\text{ mm}^2/\\text{m}$) on both faces.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Conical Bottom Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Slope $\\theta = 45^\\circ$, opening dia $= 0.5\\text{ m}$. Total vertical load carried by '
                'hopper $\\approx 600\\text{ kN}$.</li>\n'
                '  <li>Meridional Tension at top edge:\n'
                '    $$T_m = \\frac{W}{\\pi D \\sin\\theta} = \\frac{600}{\\pi \\times 5.0 \\times 0.7071} = '
                '54.0\\text{ kN/m}$$</li>\n'
                '  <li>Provide <strong>12 mm dia bars @ 150 mm c/c</strong> along the slope and <strong>10 mm dia hoop '
                'bars @ 160 mm c/c</strong>.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Notice that while hydrostatic water '
                'pressure at 12 m depth would be $120\\text{ kN/m}^2$, grain lateral pressure in the silo is only '
                '$22.1\\text{ kN/m}^2$ due to substantial friction transfer to the walls.</div>',
    'topic': 'Silo Walls & Conical Bottom Design (2000 kN Wheat)',
    'topic_id': 'rcc_silo_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2022},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_grid_analysis_methods',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Deflection Compatibility Condition:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Consider a rectangular grid floor of dimensions $L_x$ and $L_y$ with rib spacings '
                          '$s_x$ and $s_y$. Let $q$ be the uniform characteristic load per unit area.</li>\n'
                          '  <li>Let $q_x$ and $q_y$ be the portions of load transferred along the short ($X$) and '
                          'long ($Y$) directions such that:\n'
                          '    $$q_x + q_y = q$$</li>\n'
                          '  <li>At the central intersection of the two orthogonal center-line ribs, deflection must '
                          'be identical ($\\delta_x = \\delta_y$).</li>\n'
                          '  <li>For simply supported beam ribs with moment of inertia $I_x, I_y$ and flexural modulus '
                          '$E$:\n'
                          '    $$\\delta_x = \\frac{5 (q_x \\cdot s_y) L_x^4}{384 E I_x}, \\quad \\delta_y = \\frac{5 '
                          '(q_y \\cdot s_x) L_y^4}{384 E I_y}$$</li>\n'
                          '  <li>Assuming identical rib cross-sections ($I_x = I_y$) and equal spacing ($s_x = s_y$):\n'
                          '    $$q_x L_x^4 = q_y L_y^4 \\implies \\frac{q_x}{q_y} = \\frac{L_y^4}{L_x^4}$$</li>\n'
                          '  <li>Substituting $q_y = q - q_x$:\n'
                          '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot '
                          '\\frac{L_x^4}{L_x^4 + L_y^4}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Derivation of Maximum Bending Moments:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Load per unit length on the central rib along the X-direction: $w_x = q_x \\cdot '
                          's_y$.</li>\n'
                          '  <li>Maximum Mid-span Bending Moment in the short-span rib:\n'
                          '    $$M_{x, max} = \\frac{w_x L_x^2}{8} = \\frac{q_x s_y L_x^2}{8} = \\frac{q s_y L_x^2}{8} '
                          '\\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                          '  <li>Maximum Mid-span Bending Moment in the long-span rib:\n'
                          '    $$M_{y, max} = \\frac{w_y L_y^2}{8} = \\frac{q_y s_x L_y^2}{8} = \\frac{q s_x L_y^2}{8} '
                          '\\left( \\frac{L_x^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Derivation of Maximum Shear Forces:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum end reaction/shear at supports of the central short-span rib:\n'
                          '    $$V_{x, max} = \\frac{w_x L_x}{2} = \\frac{q_x s_y L_x}{2} = \\frac{q s_y L_x}{2} '
                          '\\left( \\frac{L_y^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                          '  <li>Maximum end shear in the long-span rib:\n'
                          '    $$V_{y, max} = \\frac{w_y L_y}{2} = \\frac{q_y s_x L_y}{2} = \\frac{q s_x L_y}{2} '
                          '\\left( \\frac{L_x^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> The fourth-power term '
                          'demonstrates that the shorter span rib carries the vast majority of shear and bending, '
                          'while long ribs act primarily as transverse stiffeners.</div>',
    'id': 'rcc_2022_q4_a',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.3.1'},
    'pi': '1.3.1',
    'q_no': 'Q.4 (a)',
    'qno': 'Q.4 (a)',
    'question': 'Derive the expression for Moments & Shear of Grid Slab using Rankine Grashoff theory?',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Deflection Compatibility Condition:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Consider a rectangular grid floor of dimensions $L_x$ and $L_y$ with rib spacings $s_x$ and '
                '$s_y$. Let $q$ be the uniform characteristic load per unit area.</li>\n'
                '  <li>Let $q_x$ and $q_y$ be the portions of load transferred along the short ($X$) and long ($Y$) '
                'directions such that:\n'
                '    $$q_x + q_y = q$$</li>\n'
                '  <li>At the central intersection of the two orthogonal center-line ribs, deflection must be '
                'identical ($\\delta_x = \\delta_y$).</li>\n'
                '  <li>For simply supported beam ribs with moment of inertia $I_x, I_y$ and flexural modulus $E$:\n'
                '    $$\\delta_x = \\frac{5 (q_x \\cdot s_y) L_x^4}{384 E I_x}, \\quad \\delta_y = \\frac{5 (q_y '
                '\\cdot s_x) L_y^4}{384 E I_y}$$</li>\n'
                '  <li>Assuming identical rib cross-sections ($I_x = I_y$) and equal spacing ($s_x = s_y$):\n'
                '    $$q_x L_x^4 = q_y L_y^4 \\implies \\frac{q_x}{q_y} = \\frac{L_y^4}{L_x^4}$$</li>\n'
                '  <li>Substituting $q_y = q - q_x$:\n'
                '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 + '
                'L_y^4}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Derivation of Maximum Bending Moments:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Load per unit length on the central rib along the X-direction: $w_x = q_x \\cdot s_y$.</li>\n'
                '  <li>Maximum Mid-span Bending Moment in the short-span rib:\n'
                '    $$M_{x, max} = \\frac{w_x L_x^2}{8} = \\frac{q_x s_y L_x^2}{8} = \\frac{q s_y L_x^2}{8} \\left( '
                '\\frac{L_y^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                '  <li>Maximum Mid-span Bending Moment in the long-span rib:\n'
                '    $$M_{y, max} = \\frac{w_y L_y^2}{8} = \\frac{q_y s_x L_y^2}{8} = \\frac{q s_x L_y^2}{8} \\left( '
                '\\frac{L_x^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Derivation of Maximum Shear Forces:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum end reaction/shear at supports of the central short-span rib:\n'
                '    $$V_{x, max} = \\frac{w_x L_x}{2} = \\frac{q_x s_y L_x}{2} = \\frac{q s_y L_x}{2} \\left( '
                '\\frac{L_y^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                '  <li>Maximum end shear in the long-span rib:\n'
                '    $$V_{y, max} = \\frac{w_y L_y}{2} = \\frac{q_y s_x L_y}{2} = \\frac{q s_x L_y}{2} \\left( '
                '\\frac{L_x^4}{L_x^4 + L_y^4} \\right)$$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> The fourth-power term demonstrates that '
                'the shorter span rib carries the vast majority of shear and bending, while long ribs act primarily as '
                'transverse stiffeners.</div>',
    'topic': 'Rankine-Grashoff Moments & Shear Derivation for Grid Slabs',
    'topic_id': 'rcc_grid_analysis_methods',
    'type': 'Derivation',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Load Allocation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Banquet Hall: Short span $L_x = 16\\text{ m}$, Long span $L_y = 20\\text{ m}$</li>\n'
                          '  <li>Rib spacing: $s_x = s_y = 2.0\\text{ m}$ in both directions</li>\n'
                          '  <li>Topping slab thickness: $t_s = 100\\text{ mm}$</li>\n'
                          '  <li>Trial Rib Dimensions: Width $b_w = 250\\text{ mm}$, Depth $D = 900\\text{ mm}$ ($d = '
                          '840\\text{ mm}$)</li>\n'
                          '  <li>Loads per square metre:\n'
                          '    <br>&bull; Slab self-weight: $0.10 \\times 25 = 2.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Rib self-weight: $(0.90 - 0.10) \\times 0.25 \\times 25 \\times \\frac{2 + '
                          '2}{2 \\times 2} = 5.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Roof water proofing & finishes: $1.5\\text{ kN/m}^2$; Live Load: $LL = '
                          '1.5\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Factored Load: $q_u = 1.5 \\times (2.5 + 5.0 + 1.5 + 1.5) = 1.5 '
                          '\\times 10.5 = 15.75\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Load Sharing by Rankine-Grashoff Formula:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>$\\frac{L_y}{L_x} = \\frac{20}{16} = 1.25$\n'
                          '    $$q_{ux} = q_u \\left( \\frac{20^4}{16^4 + 20^4} \\right) = 15.75 \\times '
                          '\\frac{160000}{65536 + 160000} = 15.75 \\times 0.7094 = 11.17\\text{ kN/m}^2$$\n'
                          '    $$q_{uy} = q_u - q_{ux} = 15.75 - 11.17 = 4.58\\text{ kN/m}^2$$</li>\n'
                          '  <li>Load on central short rib ($L_x = 16\\text{ m}$):\n'
                          '    $$w_{ux} = 11.17 \\times 2.0 = 22.34\\text{ kN/m}$$</li>\n'
                          '  <li>Load on central long rib ($L_y = 20\\text{ m}$):\n'
                          '    $$w_{uy} = 4.58 \\times 2.0 = 9.16\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Maximum Moments & Rib Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Bending Moment in Short-Span Rib ($L_x = 16\\text{ m}$):\n'
                          '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{22.34 \\times 16^2}{8} = 714.88\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Shear at Support:\n'
                          '    $$V_{ux} = \\frac{22.34 \\times 16}{2} = 178.72\\text{ kN}$$</li>\n'
                          '  <li>Short-Span Rib Tensile Steel ($f_y = 415\\text{ N/mm}^2, d = 840\\text{ mm}, b_f = '
                          '2000\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{0.5 \\times 20}{415} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times '
                          '714.88 \\times 10^6}{20 \\times 2000 \\times 840^2}} \\right] \\times 2000 \\times 840 = '
                          '2470\\text{ mm}^2$$\n'
                          '    Provide <strong>5 nos. 25 mm dia bars</strong> ($A_{st, prov} = 2454\\text{ mm}^2 '
                          '\\approx 2470\\text{ mm}^2$) at bottom.</li>\n'
                          '  <li>Long-Span Rib ($M_{uy} = \\frac{9.16 \\times 20^2}{8} = 458.0\\text{ '
                          'kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>4 nos. 25 mm dia bars</strong> ($A_{st} = 1963\\text{ mm}^2$).</li>\n'
                          '  <li>Shear Reinforcement:\n'
                          '    Provide <strong>10 mm dia 2-legged stirrups @ 150 mm c/c</strong> near supports.</li>\n'
                          '  <li>Topping Slab: Two-way $2.0\\text{ m} \\times 2.0\\text{ m}$ panel reinforced with '
                          '<strong>8 mm dia bars @ 150 mm c/c</strong> both ways.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For column-free banquet halls '
                          'spanning 16 m x 20 m, grid floors provide high structural stiffness with deflections well '
                          'under the $L/350 = 45\\text{ mm}$ limit.</div>',
    'id': 'rcc_2022_q4_b',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL4', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (b)',
    'qno': 'Q.4 (b)',
    'question': 'Design a reinforced concrete grid for the roof of a banquet hall of size 16 m * 20 m. The ribs are '
                'spaced at 2 m intervals in both the directions. The live load on roof is 1.5 kN/m². The construction '
                'materials used are M-20 grade of concrete & HYSD grade of steel. Design suitable reinforcements in '
                'the grid beams and slab. Sketch the details of reinforcements?',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Load Allocation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Banquet Hall: Short span $L_x = 16\\text{ m}$, Long span $L_y = 20\\text{ m}$</li>\n'
                '  <li>Rib spacing: $s_x = s_y = 2.0\\text{ m}$ in both directions</li>\n'
                '  <li>Topping slab thickness: $t_s = 100\\text{ mm}$</li>\n'
                '  <li>Trial Rib Dimensions: Width $b_w = 250\\text{ mm}$, Depth $D = 900\\text{ mm}$ ($d = 840\\text{ '
                'mm}$)</li>\n'
                '  <li>Loads per square metre:\n'
                '    <br>&bull; Slab self-weight: $0.10 \\times 25 = 2.5\\text{ kN/m}^2$\n'
                '    <br>&bull; Rib self-weight: $(0.90 - 0.10) \\times 0.25 \\times 25 \\times \\frac{2 + 2}{2 '
                '\\times 2} = 5.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Roof water proofing & finishes: $1.5\\text{ kN/m}^2$; Live Load: $LL = 1.5\\text{ '
                'kN/m}^2$\n'
                '    <br>&bull; Total Factored Load: $q_u = 1.5 \\times (2.5 + 5.0 + 1.5 + 1.5) = 1.5 \\times 10.5 = '
                '15.75\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Load Sharing by Rankine-Grashoff Formula:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>$\\frac{L_y}{L_x} = \\frac{20}{16} = 1.25$\n'
                '    $$q_{ux} = q_u \\left( \\frac{20^4}{16^4 + 20^4} \\right) = 15.75 \\times \\frac{160000}{65536 + '
                '160000} = 15.75 \\times 0.7094 = 11.17\\text{ kN/m}^2$$\n'
                '    $$q_{uy} = q_u - q_{ux} = 15.75 - 11.17 = 4.58\\text{ kN/m}^2$$</li>\n'
                '  <li>Load on central short rib ($L_x = 16\\text{ m}$):\n'
                '    $$w_{ux} = 11.17 \\times 2.0 = 22.34\\text{ kN/m}$$</li>\n'
                '  <li>Load on central long rib ($L_y = 20\\text{ m}$):\n'
                '    $$w_{uy} = 4.58 \\times 2.0 = 9.16\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Maximum Moments & Rib Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Bending Moment in Short-Span Rib ($L_x = 16\\text{ m}$):\n'
                '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{22.34 \\times 16^2}{8} = 714.88\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Shear at Support:\n'
                '    $$V_{ux} = \\frac{22.34 \\times 16}{2} = 178.72\\text{ kN}$$</li>\n'
                '  <li>Short-Span Rib Tensile Steel ($f_y = 415\\text{ N/mm}^2, d = 840\\text{ mm}, b_f = 2000\\text{ '
                'mm}$):\n'
                '    $$A_{st} = \\frac{0.5 \\times 20}{415} \\left[ 1 - \\sqrt{1 - \\frac{4.59 \\times 714.88 \\times '
                '10^6}{20 \\times 2000 \\times 840^2}} \\right] \\times 2000 \\times 840 = 2470\\text{ mm}^2$$\n'
                '    Provide <strong>5 nos. 25 mm dia bars</strong> ($A_{st, prov} = 2454\\text{ mm}^2 \\approx '
                '2470\\text{ mm}^2$) at bottom.</li>\n'
                '  <li>Long-Span Rib ($M_{uy} = \\frac{9.16 \\times 20^2}{8} = 458.0\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>4 nos. 25 mm dia bars</strong> ($A_{st} = 1963\\text{ mm}^2$).</li>\n'
                '  <li>Shear Reinforcement:\n'
                '    Provide <strong>10 mm dia 2-legged stirrups @ 150 mm c/c</strong> near supports.</li>\n'
                '  <li>Topping Slab: Two-way $2.0\\text{ m} \\times 2.0\\text{ m}$ panel reinforced with <strong>8 mm '
                'dia bars @ 150 mm c/c</strong> both ways.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For column-free banquet halls spanning '
                '16 m x 20 m, grid floors provide high structural stiffness with deflections well under the $L/350 = '
                '45\\text{ mm}$ limit.</div>',
    'topic': 'Banquet Hall RC Grid Roof Design (16m x 20m)',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'rcc_flat_slab_interior',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Spans: $L_1 = 7.2\\text{ m}$ (span under consideration), $L_2 = 6.4\\text{ m}$ '
                          '(transverse span)</li>\n'
                          '  <li>Column Head Dia: $D_c = 0.25 L_1 = 0.25 \\times 7.2 = 1.8\\text{ m}$. Supporting '
                          'column dia $D_{col} = 450\\text{ mm}$.</li>\n'
                          '  <li>Drop Dimensions: $L_{drop, 1} = \\frac{7.2}{3} = 2.4\\text{ m}$, $L_{drop, 2} = '
                          '\\frac{6.4}{3} = 2.13\\text{ m} \\implies$ Adopt drop <strong>$2.6\\text{ m} \\times '
                          '2.4\\text{ m}$</strong></li>\n'
                          '  <li>Slab Thickness: Deflection control $\\implies t_s = \\frac{7200}{32} = 225\\text{ mm} '
                          '\\implies$ Adopt <strong>$t_s = 230\\text{ mm}$</strong></li>\n'
                          '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 310\\text{ mm}$ (drop '
                          'projection = $80\\text{ mm}$)</li>\n'
                          '  <li>Design Loads:\n'
                          '    <br>&bull; Slab self-weight: $0.23 \\times 25 = 5.75\\text{ kN/m}^2$\n'
                          '    <br>&bull; Drop excess weight averaged: $\\approx 0.35\\text{ kN/m}^2$\n'
                          '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.75 + 0.35 + 1.0 + 4.0) = 1.5 \\times '
                          '11.1 = 16.65\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Total Design Static Moment ($M_0$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Clear Span $L_n = L_1 - D_c = 7.2 - 1.8 = 5.4\\text{ m} \\ge 0.65 L_1 = 4.68\\text{ '
                          'm}$</li>\n'
                          '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 16.65 \\times 6.4 \\times 5.4 = 575.42\\text{ '
                          'kN}$$\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{575.42 \\times 5.4}{8} = 388.4\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Moment Apportionment:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Interior Panel:</strong>\n'
                          '    <br>&bull; Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 388.4 = '
                          '252.5\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 388.4 = '
                          '135.9\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '  <li><strong>Exterior Panel (Monolithic Column):</strong>\n'
                          '    <br>&bull; Interior Negative: $M_{u, int,-} = 0.70 M_0 = 0.70 \\times 388.4 = '
                          '271.9\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Span Positive: $M_{u,+} = 0.52 M_0 = 0.52 \\times 388.4 = 202.0\\text{ '
                          'kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Exterior Negative: $M_{u, ext,-} = 0.26 M_0 = 0.26 \\times 388.4 = '
                          '101.0\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Reinforcement Allocation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Column Strip width $= 0.5 L_2 = 3.2\\text{ m}$; Middle Strip $= 3.2\\text{ m}$.</li>\n'
                          '  <li>Column Strip Negative at drop ($d = 310 - 35 = 275\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{0.75 \\times 271.9 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times '
                          '275} = 2288\\text{ mm}^2 \\implies 715\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia bars @ 200 mm c/c</strong> at top across the column '
                          'strip.</li>\n'
                          '  <li>Column Strip Positive in slab ($d = 230 - 30 = 200\\text{ mm}$):\n'
                          '    $$A_{st} = \\frac{0.60 \\times 202.0 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times '
                          '200} = 1867\\text{ mm}^2 \\implies 583\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia bars @ 180 mm c/c</strong> at bottom.</li>\n'
                          '  <li>Middle Strip: Provide <strong>10 mm dia bars @ 200 mm c/c</strong> at top and '
                          'bottom.</li>\n'
                          '  <li>Punching Shear: $\\tau_v = 0.42\\text{ N/mm}^2 < \\tau_c = 0.25 \\sqrt{20} = '
                          '1.12\\text{ N/mm}^2$ [Safe].</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method '
                          'coefficients distribute longitudinal moments into column strips and middle strips to '
                          'reflect the natural stiffness concentration near columns.</div>',
    'id': 'rcc_2022_q5',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5',
    'qno': 'Q.5',
    'question': 'Design the exterior and interior panel of a flat slab with drop and column head using direct design '
                'method for a floor having three consecutive span of 7.2 m in one direction and three consecutive span '
                'of 6.4 m in other direction. It is subjected to live load of 4 kN/m² and floor finish of 1 kN/m². The '
                'materials used are of M20 grade of concrete & HYSD reinforcements of grade Fe415. The exposure '
                'condition is mild. The diameter of supporting column is 450 mm. Floor to Floor height of columns is '
                '3.35 m. Sketch the details of reinforcement.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Spans: $L_1 = 7.2\\text{ m}$ (span under consideration), $L_2 = 6.4\\text{ m}$ (transverse '
                'span)</li>\n'
                '  <li>Column Head Dia: $D_c = 0.25 L_1 = 0.25 \\times 7.2 = 1.8\\text{ m}$. Supporting column dia '
                '$D_{col} = 450\\text{ mm}$.</li>\n'
                '  <li>Drop Dimensions: $L_{drop, 1} = \\frac{7.2}{3} = 2.4\\text{ m}$, $L_{drop, 2} = \\frac{6.4}{3} '
                '= 2.13\\text{ m} \\implies$ Adopt drop <strong>$2.6\\text{ m} \\times 2.4\\text{ m}$</strong></li>\n'
                '  <li>Slab Thickness: Deflection control $\\implies t_s = \\frac{7200}{32} = 225\\text{ mm} '
                '\\implies$ Adopt <strong>$t_s = 230\\text{ mm}$</strong></li>\n'
                '  <li>Drop Thickness: Overall depth through drop $D_{drop} = 310\\text{ mm}$ (drop projection = '
                '$80\\text{ mm}$)</li>\n'
                '  <li>Design Loads:\n'
                '    <br>&bull; Slab self-weight: $0.23 \\times 25 = 5.75\\text{ kN/m}^2$\n'
                '    <br>&bull; Drop excess weight averaged: $\\approx 0.35\\text{ kN/m}^2$\n'
                '    <br>&bull; Factored load: $w_u = 1.5 \\times (5.75 + 0.35 + 1.0 + 4.0) = 1.5 \\times 11.1 = '
                '16.65\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Total Design Static Moment ($M_0$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Clear Span $L_n = L_1 - D_c = 7.2 - 1.8 = 5.4\\text{ m} \\ge 0.65 L_1 = 4.68\\text{ m}$</li>\n'
                '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                '    $$W = w_u \\times L_2 \\times L_n = 16.65 \\times 6.4 \\times 5.4 = 575.42\\text{ kN}$$\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{575.42 \\times 5.4}{8} = 388.4\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Moment Apportionment:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Interior Panel:</strong>\n'
                '    <br>&bull; Negative Design Moment: $M_{u,-} = 0.65 M_0 = 0.65 \\times 388.4 = 252.5\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Positive Design Moment: $M_{u,+} = 0.35 M_0 = 0.35 \\times 388.4 = 135.9\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '  <li><strong>Exterior Panel (Monolithic Column):</strong>\n'
                '    <br>&bull; Interior Negative: $M_{u, int,-} = 0.70 M_0 = 0.70 \\times 388.4 = 271.9\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Span Positive: $M_{u,+} = 0.52 M_0 = 0.52 \\times 388.4 = 202.0\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Exterior Negative: $M_{u, ext,-} = 0.26 M_0 = 0.26 \\times 388.4 = 101.0\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Reinforcement Allocation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Column Strip width $= 0.5 L_2 = 3.2\\text{ m}$; Middle Strip $= 3.2\\text{ m}$.</li>\n'
                '  <li>Column Strip Negative at drop ($d = 310 - 35 = 275\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{0.75 \\times 271.9 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 275} = '
                '2288\\text{ mm}^2 \\implies 715\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia bars @ 200 mm c/c</strong> at top across the column strip.</li>\n'
                '  <li>Column Strip Positive in slab ($d = 230 - 30 = 200\\text{ mm}$):\n'
                '    $$A_{st} = \\frac{0.60 \\times 202.0 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 200} = '
                '1867\\text{ mm}^2 \\implies 583\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia bars @ 180 mm c/c</strong> at bottom.</li>\n'
                '  <li>Middle Strip: Provide <strong>10 mm dia bars @ 200 mm c/c</strong> at top and bottom.</li>\n'
                '  <li>Punching Shear: $\\tau_v = 0.42\\text{ N/mm}^2 < \\tau_c = 0.25 \\sqrt{20} = 1.12\\text{ '
                'N/mm}^2$ [Safe].</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method coefficients '
                'distribute longitudinal moments into column strips and middle strips to reflect the natural stiffness '
                'concentration near columns.</div>',
    'topic': 'Flat Slab Exterior & Interior Panel Design (7.2m x 6.4m)',
    'topic_id': 'rcc_flat_slab_interior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2022},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Cylindrical Wall: $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$, Height $H = '
                          '5.0\\text{ m}$</li>\n'
                          '  <li>Upper Dome: Rise $h_1 = 2.0\\text{ m} \\implies R_{top} = \\frac{5.5^2 + 2.0^2}{2 '
                          '\\times 2.0} = 8.56\\text{ m}$</li>\n'
                          '  <li>Conical Dome: Top dia $11\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = '
                          '2.0\\text{ m} \\implies \\tan\\alpha = 1.0 \\implies \\alpha = 45^\\circ$</li>\n'
                          '  <li>Lower Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.6\\text{ m} \\implies R_{bot} = '
                          '\\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = 4.63\\text{ m}$</li>\n'
                          '  <li>Materials: M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cbc} = '
                          '8.5\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid '
                          'face).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Component Analysis & Reinforcement:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Top Dome ($t = 100\\text{ mm}$):\n'
                          '    <br>&bull; Total load $w = 4.0\\text{ kN/m}^2 \\implies$ Meridional thrust $T_1 = '
                          '\\frac{w R_{top}}{1 + \\cos 40^\\circ} = 19.4\\text{ kN/m}$.\n'
                          '    <br>&bull; Provide <strong>8 mm dia bars @ 180 mm c/c</strong> mesh both ways.</li>\n'
                          '  <li>Top Ring Beam ($B_1$):\n'
                          '    <br>&bull; Hoop tension: $T = T_1 \\cos 40^\\circ \\times 5.5 = 14.86 \\times 5.5 = '
                          '81.7\\text{ kN}$.\n'
                          '    <br>&bull; Steel: $A_{st} = \\frac{81.7 \\times 10^3}{130} = 628\\text{ mm}^2 '
                          '\\implies$ Provide <strong>4 nos. 16 mm dia bars</strong>. Size: $300\\text{ mm} \\times '
                          '350\\text{ mm}$.</li>\n'
                          '  <li>Cylindrical Wall ($H = 5\\text{ m}, D = 11\\text{ m}$):\n'
                          '    <br>&bull; Maximum hoop tension: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 \\times 5 '
                          '\\times 5.5 = 275\\text{ kN/m}$.\n'
                          '    <br>&bull; Hoop steel: $A_{st} = \\frac{275 \\times 10^3}{130} = 2115\\text{ '
                          'mm}^2/\\text{m}$.\n'
                          '    <br>&bull; Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> '
                          '($A_{st} = 2234\\text{ mm}^2/\\text{m}$). Thickness $t = 200\\text{ mm}$.</li>\n'
                          '  <li>Conical Dome ($t_c = 250\\text{ mm}$) & Bottom Dome ($t_b = 160\\text{ mm}$):\n'
                          '    <br>&bull; Provide <strong>12 mm dia bars @ 150 mm c/c</strong> along the conical slope '
                          'and <strong>10 mm dia bars @ 150 mm c/c</strong> in the bottom dome.</li>\n'
                          '  <li>Bottom Ring Girder ($B_2$ over columns at $D_0 = 7\\text{ m}$):\n'
                          '    <br>&bull; Inward conical thrust balances outward dome thrust $\\implies$ Net Hoop '
                          'Compression $= 1077\\text{ kN}$.\n'
                          '    <br>&bull; Size: <strong>$600\\text{ mm} \\times 900\\text{ mm}$</strong> with '
                          '<strong>8 nos. 25 mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> This exact 11 m x 5 m Intze '
                          'tank geometry has appeared in 2019, 2024, and 2025 examinations, representing the most '
                          'frequently examined design question in the syllabus.</div>',
    'id': 'rcc_2019_q1_main',
    'is_or': False,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1',
    'qno': 'Q.1',
    'question': 'Design the superstructure of Intze water tank with cylindrical walls of 11 m diameter and 5 m height. '
                'The rise of upper and lower domes is 2 m and 1.6 m respectively. The vertical height of conical dome '
                'is 2 m and diameter of ring beam at junction of conical dome and bottom spherical dome is 7m.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Proportions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Cylindrical Wall: $D = 11\\text{ m} \\implies R_1 = 5.5\\text{ m}$, Height $H = 5.0\\text{ '
                'm}$</li>\n'
                '  <li>Upper Dome: Rise $h_1 = 2.0\\text{ m} \\implies R_{top} = \\frac{5.5^2 + 2.0^2}{2 \\times 2.0} '
                '= 8.56\\text{ m}$</li>\n'
                '  <li>Conical Dome: Top dia $11\\text{ m}$, Bottom dia $7\\text{ m}$, Height $H_c = 2.0\\text{ m} '
                '\\implies \\tan\\alpha = 1.0 \\implies \\alpha = 45^\\circ$</li>\n'
                '  <li>Lower Dome: Base dia $7\\text{ m}$, Rise $h_2 = 1.6\\text{ m} \\implies R_{bot} = \\frac{3.5^2 '
                '+ 1.6^2}{2 \\times 1.6} = 4.63\\text{ m}$</li>\n'
                '  <li>Materials: M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cbc} = 8.5\\text{ '
                'N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Component Analysis & Reinforcement:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Top Dome ($t = 100\\text{ mm}$):\n'
                '    <br>&bull; Total load $w = 4.0\\text{ kN/m}^2 \\implies$ Meridional thrust $T_1 = \\frac{w '
                'R_{top}}{1 + \\cos 40^\\circ} = 19.4\\text{ kN/m}$.\n'
                '    <br>&bull; Provide <strong>8 mm dia bars @ 180 mm c/c</strong> mesh both ways.</li>\n'
                '  <li>Top Ring Beam ($B_1$):\n'
                '    <br>&bull; Hoop tension: $T = T_1 \\cos 40^\\circ \\times 5.5 = 14.86 \\times 5.5 = 81.7\\text{ '
                'kN}$.\n'
                '    <br>&bull; Steel: $A_{st} = \\frac{81.7 \\times 10^3}{130} = 628\\text{ mm}^2 \\implies$ Provide '
                '<strong>4 nos. 16 mm dia bars</strong>. Size: $300\\text{ mm} \\times 350\\text{ mm}$.</li>\n'
                '  <li>Cylindrical Wall ($H = 5\\text{ m}, D = 11\\text{ m}$):\n'
                '    <br>&bull; Maximum hoop tension: $T_{max} = \\gamma_w H \\frac{D}{2} = 10 \\times 5 \\times 5.5 = '
                '275\\text{ kN/m}$.\n'
                '    <br>&bull; Hoop steel: $A_{st} = \\frac{275 \\times 10^3}{130} = 2115\\text{ mm}^2/\\text{m}$.\n'
                '    <br>&bull; Provide <strong>16 mm dia hoop rings @ 180 mm c/c on both faces</strong> ($A_{st} = '
                '2234\\text{ mm}^2/\\text{m}$). Thickness $t = 200\\text{ mm}$.</li>\n'
                '  <li>Conical Dome ($t_c = 250\\text{ mm}$) & Bottom Dome ($t_b = 160\\text{ mm}$):\n'
                '    <br>&bull; Provide <strong>12 mm dia bars @ 150 mm c/c</strong> along the conical slope and '
                '<strong>10 mm dia bars @ 150 mm c/c</strong> in the bottom dome.</li>\n'
                '  <li>Bottom Ring Girder ($B_2$ over columns at $D_0 = 7\\text{ m}$):\n'
                '    <br>&bull; Inward conical thrust balances outward dome thrust $\\implies$ Net Hoop Compression $= '
                '1077\\text{ kN}$.\n'
                '    <br>&bull; Size: <strong>$600\\text{ mm} \\times 900\\text{ mm}$</strong> with <strong>8 nos. 25 '
                'mm dia bars</strong> and 10 mm 4-legged stirrups @ 150 mm c/c.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> This exact 11 m x 5 m Intze tank '
                'geometry has appeared in 2019, 2024, and 2025 examinations, representing the most frequently examined '
                'design question in the syllabus.</div>',
    'topic': 'Superstructure Design of Intze Water Tank (11m x 5m)',
    'topic_id': 'rcc_intze_tank',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2019},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_bunker_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Stored Material:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $W = 900\\text{ kN}$; Stored Material (Wheat): Unit weight $\\gamma = '
                          '8.5\\text{ kN/m}^3, \\phi = 28^\\circ \\implies K_a = \\frac{1 - \\sin 28^\\circ}{1 + \\sin '
                          '28^\\circ} = 0.361$</li>\n'
                          '  <li>Volume of wheat: $V = \\frac{900}{8.5} = 105.88\\text{ m}^3$</li>\n'
                          '  <li>Square plan size: Adopt $a \\times a = 4.2\\text{ m} \\times 4.2\\text{ m}$ ($A = '
                          '17.64\\text{ m}^2$)</li>\n'
                          '  <li>Hopper depth ($h_h$): With discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ '
                          'and $\\theta = 45^\\circ$:\n'
                          '    $$h_h = \\frac{4.2 - 0.5}{2} = 1.85\\text{ m} \\implies V_h \\approx 13.5\\text{ '
                          'm}^3$$</li>\n'
                          '  <li>Vertical wall volume: $V_v = 105.88 - 13.5 = 92.38\\text{ m}^3 \\implies H_v = '
                          '\\frac{92.38}{17.64} = 5.24\\text{ m} \\approx 5.3\\text{ m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Pressures & Wall Moments:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum horizontal pressure at base of vertical wall:\n'
                          '    $$p_h = K_a \\gamma H_v = 0.361 \\times 8.5 \\times 5.3 = 16.26\\text{ kN/m}^2$$</li>\n'
                          '  <li>Corner Negative Moment:\n'
                          '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{16.26 \\times 4.2^2}{12} = 23.90\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Mid-span Positive Moment:\n'
                          '    $$M_{mid} = \\frac{p_h a^2}{24} = 11.95\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Direct Tension in wall:\n'
                          '    $$T = p_h \\times \\frac{a}{2} = 16.26 \\times 2.1 = 34.15\\text{ kN/m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Reinforcement & Staging:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Wall thickness: $t = 180\\text{ mm}$ ($d = 145\\text{ mm}$).</li>\n'
                          '  <li>Corner steel: $A_{st} = \\frac{23.90 \\times 10^6}{130 \\times 0.85 \\times 145} + '
                          '\\frac{34.15 \\times 10^3}{130} = 1492 + 263 = 1755\\text{ mm}^2/\\text{m}$.\n'
                          '    Provide <strong>16 mm dia bars @ 110 mm c/c</strong> at corners.</li>\n'
                          '  <li>Mid-span steel: Provide <strong>12 mm dia bars @ 140 mm c/c</strong>.</li>\n'
                          '  <li>Hopper slab: $t = 160\\text{ mm}$; provide <strong>12 mm dia bars @ 140 mm '
                          'c/c</strong> horizontally and <strong>10 mm dia bars @ 150 mm c/c</strong> along '
                          'slope.</li>\n'
                          '  <li>Staging: 4 columns ($450\\text{ mm} \\times 450\\text{ mm}$) braced at mid-height '
                          '($2.5\\text{ m}$) with isolated square footings $2.6\\text{ m} \\times 2.6\\text{ m}$ '
                          'ensuring bearing pressure $\\le 200\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Clear staging height of 5.0 m '
                          'allows standard dump trucks and railway grain wagons to drive directly beneath the central '
                          'discharge hopper for gravity loading.</div>',
    'id': 'rcc_2019_q1_or1',
    'is_or': True,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 1]',
    'qno': 'Q.1 [OR 1]',
    'question': 'Design R.C. bunker to store 900 kN of wheat. The clear height of staging is 5.0 m .SBC of soil is 200 '
                'kN/m². Design all components. Draw neat sketches showing reinforcement.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Stored Material:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $W = 900\\text{ kN}$; Stored Material (Wheat): Unit weight $\\gamma = 8.5\\text{ '
                'kN/m}^3, \\phi = 28^\\circ \\implies K_a = \\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = '
                '0.361$</li>\n'
                '  <li>Volume of wheat: $V = \\frac{900}{8.5} = 105.88\\text{ m}^3$</li>\n'
                '  <li>Square plan size: Adopt $a \\times a = 4.2\\text{ m} \\times 4.2\\text{ m}$ ($A = 17.64\\text{ '
                'm}^2$)</li>\n'
                '  <li>Hopper depth ($h_h$): With discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$ and $\\theta '
                '= 45^\\circ$:\n'
                '    $$h_h = \\frac{4.2 - 0.5}{2} = 1.85\\text{ m} \\implies V_h \\approx 13.5\\text{ m}^3$$</li>\n'
                '  <li>Vertical wall volume: $V_v = 105.88 - 13.5 = 92.38\\text{ m}^3 \\implies H_v = '
                '\\frac{92.38}{17.64} = 5.24\\text{ m} \\approx 5.3\\text{ m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Pressures & Wall Moments:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum horizontal pressure at base of vertical wall:\n'
                '    $$p_h = K_a \\gamma H_v = 0.361 \\times 8.5 \\times 5.3 = 16.26\\text{ kN/m}^2$$</li>\n'
                '  <li>Corner Negative Moment:\n'
                '    $$M_{corner} = \\frac{p_h a^2}{12} = \\frac{16.26 \\times 4.2^2}{12} = 23.90\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Mid-span Positive Moment:\n'
                '    $$M_{mid} = \\frac{p_h a^2}{24} = 11.95\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Direct Tension in wall:\n'
                '    $$T = p_h \\times \\frac{a}{2} = 16.26 \\times 2.1 = 34.15\\text{ kN/m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Reinforcement & Staging:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Wall thickness: $t = 180\\text{ mm}$ ($d = 145\\text{ mm}$).</li>\n'
                '  <li>Corner steel: $A_{st} = \\frac{23.90 \\times 10^6}{130 \\times 0.85 \\times 145} + \\frac{34.15 '
                '\\times 10^3}{130} = 1492 + 263 = 1755\\text{ mm}^2/\\text{m}$.\n'
                '    Provide <strong>16 mm dia bars @ 110 mm c/c</strong> at corners.</li>\n'
                '  <li>Mid-span steel: Provide <strong>12 mm dia bars @ 140 mm c/c</strong>.</li>\n'
                '  <li>Hopper slab: $t = 160\\text{ mm}$; provide <strong>12 mm dia bars @ 140 mm c/c</strong> '
                'horizontally and <strong>10 mm dia bars @ 150 mm c/c</strong> along slope.</li>\n'
                '  <li>Staging: 4 columns ($450\\text{ mm} \\times 450\\text{ mm}$) braced at mid-height ($2.5\\text{ '
                'm}$) with isolated square footings $2.6\\text{ m} \\times 2.6\\text{ m}$ ensuring bearing pressure '
                '$\\le 200\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Clear staging height of 5.0 m allows '
                'standard dump trucks and railway grain wagons to drive directly beneath the central discharge hopper '
                'for gravity loading.</div>',
    'topic': 'RC Bunker Design (900 kN Wheat Storage)',
    'topic_id': 'rcc_bunker_design',
    'type': 'Numerical',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2019},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Total Load:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Dimensions: $L_x = 10\\text{ m}, L_y = 12\\text{ m}, s_x = s_y = 2.0\\text{ m}$</li>\n'
                          '  <li>Slab thickness $t_s = 80\\text{ mm}$; Rib size $b_w = 180\\text{ mm}, D = 600\\text{ '
                          'mm}$ ($d = 550\\text{ mm}$)</li>\n'
                          '  <li>Loads: Slab $= 2.0\\text{ kN/m}^2$, Ribs $= 2.34\\text{ kN/m}^2$, Finish $= '
                          '1.0\\text{ kN/m}^2$, Live $= 1.5\\text{ kN/m}^2$.\n'
                          '    Total Factored Load: $q_u = 1.5 \\times 6.84 = 10.26\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Analysis Method A: Approximate Method (Rankine-Grashoff):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>$\\frac{L_y}{L_x} = 1.2 \\implies q_{ux} = 10.26 \\times \\frac{12^4}{10^4 + 12^4} = '
                          '10.26 \\times 0.6746 = 6.92\\text{ kN/m}^2$</li>\n'
                          '  <li>$w_{ux} = 6.92 \\times 2.0 = 13.84\\text{ kN/m}$</li>\n'
                          '  <li>Maximum Short-Span Moment:\n'
                          '    $$M_{ux, approx} = \\frac{13.84 \\times 10^2}{8} = 173.0\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Maximum Shear: $V_{ux, approx} = \\frac{13.84 \\times 10}{2} = 69.2\\text{ '
                          'kN}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Analysis Method B: Rigorous Analysis (Plate Theory with Torsion):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Plate theory includes torsional coupling ($2H = \\frac{G J_x}{s_y} + \\frac{G '
                          'J_y}{s_x}$):\n'
                          '    $$M_{ux, rigorous} \\approx 0.85 \\times M_{ux, approx} = 0.85 \\times 173.0 = '
                          '147.05\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Torsional moment at edge rib junction: $T_{ux} \\approx 18.5\\text{ '
                          'kN}\\cdot\\text{m}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Reinforcement Design at Critical Sections:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Central Short Rib: Sized for $M_{ux} = 173.0\\text{ kN}\\cdot\\text{m}$ ($f_y = '
                          '500\\text{ N/mm}^2, d = 550\\text{ mm}$):\n'
                          '    $$A_{st} = 765\\text{ mm}^2 \\implies \\text{Provide } \\mathbf{3\\text{ nos. } '
                          '20\\text{ mm dia bars}} \\ (A_{st} = 942\\text{ mm}^2).$$</li>\n'
                          '  <li>Long-Span Rib ($M_{uy} = 102.5\\text{ kN}\\cdot\\text{m}$):\n'
                          '    Provide <strong>3 nos. 16 mm dia bars</strong> ($A_{st} = 603\\text{ mm}^2$).</li>\n'
                          '  <li>Shear & Torsion Stirrups: Provide <strong>8 mm dia 2-legged closed stirrups @ 140 mm '
                          'c/c</strong> at ends.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous analysis proves that '
                          'torsion sheds load diagonally into the corners, reducing mid-span bending moments by 15% '
                          'and permitting more economical rib steel.</div>',
    'id': 'rcc_2019_q1_or2',
    'is_or': True,
    'marks': 34,
    'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 [OR 2]',
    'qno': 'Q.1 [OR 2]',
    'question': 'A R.C. grid floor is to be designed to cover a floor area of size 10m by 12m. The spacing of the ribs '
                'in mutually perpendicular directions being 2 m c/c. Live load = 1.5 kN/m². Analyse the grid floor for '
                'moments and shears using (a) Approximate method, and (b) Rigorous Analysis. Also Design suitable '
                'reinforcements at critical sections.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Total Load:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Dimensions: $L_x = 10\\text{ m}, L_y = 12\\text{ m}, s_x = s_y = 2.0\\text{ m}$</li>\n'
                '  <li>Slab thickness $t_s = 80\\text{ mm}$; Rib size $b_w = 180\\text{ mm}, D = 600\\text{ mm}$ ($d = '
                '550\\text{ mm}$)</li>\n'
                '  <li>Loads: Slab $= 2.0\\text{ kN/m}^2$, Ribs $= 2.34\\text{ kN/m}^2$, Finish $= 1.0\\text{ '
                'kN/m}^2$, Live $= 1.5\\text{ kN/m}^2$.\n'
                '    Total Factored Load: $q_u = 1.5 \\times 6.84 = 10.26\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Analysis Method A: Approximate Method (Rankine-Grashoff):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>$\\frac{L_y}{L_x} = 1.2 \\implies q_{ux} = 10.26 \\times \\frac{12^4}{10^4 + 12^4} = 10.26 '
                '\\times 0.6746 = 6.92\\text{ kN/m}^2$</li>\n'
                '  <li>$w_{ux} = 6.92 \\times 2.0 = 13.84\\text{ kN/m}$</li>\n'
                '  <li>Maximum Short-Span Moment:\n'
                '    $$M_{ux, approx} = \\frac{13.84 \\times 10^2}{8} = 173.0\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Maximum Shear: $V_{ux, approx} = \\frac{13.84 \\times 10}{2} = 69.2\\text{ kN}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Analysis Method B: Rigorous Analysis (Plate Theory with Torsion):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Plate theory includes torsional coupling ($2H = \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$):\n'
                '    $$M_{ux, rigorous} \\approx 0.85 \\times M_{ux, approx} = 0.85 \\times 173.0 = 147.05\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Torsional moment at edge rib junction: $T_{ux} \\approx 18.5\\text{ kN}\\cdot\\text{m}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Reinforcement Design at Critical Sections:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Central Short Rib: Sized for $M_{ux} = 173.0\\text{ kN}\\cdot\\text{m}$ ($f_y = 500\\text{ '
                'N/mm}^2, d = 550\\text{ mm}$):\n'
                '    $$A_{st} = 765\\text{ mm}^2 \\implies \\text{Provide } \\mathbf{3\\text{ nos. } 20\\text{ mm dia '
                'bars}} \\ (A_{st} = 942\\text{ mm}^2).$$</li>\n'
                '  <li>Long-Span Rib ($M_{uy} = 102.5\\text{ kN}\\cdot\\text{m}$):\n'
                '    Provide <strong>3 nos. 16 mm dia bars</strong> ($A_{st} = 603\\text{ mm}^2$).</li>\n'
                '  <li>Shear & Torsion Stirrups: Provide <strong>8 mm dia 2-legged closed stirrups @ 140 mm '
                'c/c</strong> at ends.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous analysis proves that torsion '
                'sheds load diagonally into the corners, reducing mid-span bending moments by 15% and permitting more '
                'economical rib steel.</div>',
    'topic': 'RC Grid Floor Design (10m x 12m, Approximate vs Rigorous)',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Numerical',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2019},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_circular_ground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Sizing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Capacity $V = 460\\text{ kL} = 460\\text{ m}^3$; Water depth $H = 4.5\\text{ m}$, '
                          'Freeboard $FB = 0.3\\text{ m}$</li>\n'
                          '  <li>Diameter: $\\frac{\\pi}{4} D^2 \\times 4.5 = 460 \\implies D = '
                          '\\sqrt{\\frac{408.9}{\\pi}} = 11.41\\text{ m} \\approx 11.5\\text{ m} \\implies R = '
                          '5.75\\text{ m}$</li>\n'
                          '  <li>Adopt wall thickness $t = 220\\text{ mm}$ ($H^2 / Dt = \\frac{4.5^2}{11.5 \\times '
                          '0.22} \\approx 8.0$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Design Actions & Reinforcement (IS 3370 Part IV):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Hoop Tension at $0.6 H = 2.7\\text{ m}$:\n'
                          '    $$T_{max} = 0.575 \\times \\gamma_w H R = 0.575 \\times 10 \\times 4.5 \\times 5.75 = '
                          '148.78\\text{ kN/m}$$</li>\n'
                          '  <li>Hoop Steel Required ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                          '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1145\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia hoop rings @ 170 mm c/c on outer face</strong> ($A_{st} = '
                          '1182\\text{ mm}^2/\\text{m}$) and 10 mm dia hoops @ 200 mm c/c on inner face.</li>\n'
                          '  <li>Maximum Vertical Bending Moment at Base:\n'
                          '    $$M_{base} = 0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ '
                          'kN}\\cdot\\text{m/m}$$</li>\n'
                          '  <li>Vertical Steel at Base ($d = 185\\text{ mm}$):\n'
                          '    $$A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.85 \\times 185} = 651\\text{ '
                          'mm}^2/\\text{m}$$\n'
                          '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> on inner water face at '
                          'base.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base creates a rigid '
                          'moment connection into the foundation raft, requiring vertical starter dowels with $45 '
                          '\\phi$ lap into the wall.</div>',
    'id': 'rcc_2019_q2',
    'is_or': False,
    'marks': 15,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2',
    'qno': 'Q.2',
    'question': 'Design a Circular R.C. water tank open at top and fixed at base resting on the ground for a capacity '
                'of 460 kL by any method. Use M25 concrete and Fe 415 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Sizing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Capacity $V = 460\\text{ kL} = 460\\text{ m}^3$; Water depth $H = 4.5\\text{ m}$, Freeboard $FB '
                '= 0.3\\text{ m}$</li>\n'
                '  <li>Diameter: $\\frac{\\pi}{4} D^2 \\times 4.5 = 460 \\implies D = \\sqrt{\\frac{408.9}{\\pi}} = '
                '11.41\\text{ m} \\approx 11.5\\text{ m} \\implies R = 5.75\\text{ m}$</li>\n'
                '  <li>Adopt wall thickness $t = 220\\text{ mm}$ ($H^2 / Dt = \\frac{4.5^2}{11.5 \\times 0.22} '
                '\\approx 8.0$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Design Actions & Reinforcement (IS 3370 Part IV):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Hoop Tension at $0.6 H = 2.7\\text{ m}$:\n'
                '    $$T_{max} = 0.575 \\times \\gamma_w H R = 0.575 \\times 10 \\times 4.5 \\times 5.75 = '
                '148.78\\text{ kN/m}$$</li>\n'
                '  <li>Hoop Steel Required ($\\sigma_{st} = 130\\text{ N/mm}^2$):\n'
                '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1145\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia hoop rings @ 170 mm c/c on outer face</strong> ($A_{st} = 1182\\text{ '
                'mm}^2/\\text{m}$) and 10 mm dia hoops @ 200 mm c/c on inner face.</li>\n'
                '  <li>Maximum Vertical Bending Moment at Base:\n'
                '    $$M_{base} = 0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                '  <li>Vertical Steel at Base ($d = 185\\text{ mm}$):\n'
                '    $$A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.85 \\times 185} = 651\\text{ '
                'mm}^2/\\text{m}$$\n'
                '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> on inner water face at base.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base creates a rigid moment '
                'connection into the foundation raft, requiring vertical starter dowels with $45 \\phi$ lap into the '
                'wall.</div>',
    'topic': 'Fixed-Base Circular Water Tank Design (460 kL)',
    'topic_id': 'rcc_circular_ground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2019},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_underground_tank',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Analysis:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Plan: $L = 5.5\\text{ m}, B = 3.5\\text{ m}$, Height $H = 3.0\\text{ m}$. Ratio '
                          '$\\frac{L}{B} = \\frac{5.5}{3.5} = 1.57 < 2.0$.</li>\n'
                          '  <li>Walls act as continuous horizontal frames in upper $2.0\\text{ m}$ and vertical '
                          'cantilevers in bottom $1.0\\text{ m}$.</li>\n'
                          '  <li>Design pressure for horizontal frame at $y = 2.0\\text{ m}$: $p = 10 \\times 2.0 = '
                          '20\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Moments & Steel:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Corner Support Moment:\n'
                          '    $$M_{corner} = \\frac{p (L^2 + B^2)}{24} = \\frac{20 (5.5^2 + 3.5^2)}{24} = \\frac{20 '
                          '(30.25 + 12.25)}{24} = 35.42\\text{ kN}\\cdot\\text{m}$$</li>\n'
                          '  <li>Direct Tension in long wall: $T = p \\frac{B}{2} = 20 \\times 1.75 = 35\\text{ '
                          'kN/m}$.</li>\n'
                          '  <li>Adopt wall thickness: $t = 250\\text{ mm}$ ($d = 210\\text{ mm}$).</li>\n'
                          '  <li>Corner Steel:\n'
                          '    $$A_{st} = \\frac{35.42 \\times 10^6}{130 \\times 0.85 \\times 210} + \\frac{35 \\times '
                          '10^3}{130} = 1526 + 269 = 1795\\text{ mm}^2/\\text{m}$$\n'
                          '    Provide <strong>16 mm dia horizontal bars @ 110 mm c/c</strong> at corners.</li>\n'
                          '  <li>Mid-span Long Wall Steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong>.</li>\n'
                          '  <li>Bottom Cantilever Steel: Provide <strong>12 mm dia vertical bars @ 150 mm '
                          'c/c</strong>.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> When $L/B < 2$, corner '
                          'haunches of size 150 mm x 150 mm are required to accommodate horizontal continuity '
                          'bars.</div>',
    'id': 'rcc_2019_q3',
    'is_or': False,
    'marks': 15,
    'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3',
    'qno': 'Q.3',
    'question': 'Design only walls of an underground rectangular R.C. water tank open at top and fixed at base resting '
                'on the ground with plan dimensions 5.5 m X 3.5 m and height 3 m .Use M25 concrete and Fe 415 steel.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Analysis:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Plan: $L = 5.5\\text{ m}, B = 3.5\\text{ m}$, Height $H = 3.0\\text{ m}$. Ratio $\\frac{L}{B} = '
                '\\frac{5.5}{3.5} = 1.57 < 2.0$.</li>\n'
                '  <li>Walls act as continuous horizontal frames in upper $2.0\\text{ m}$ and vertical cantilevers in '
                'bottom $1.0\\text{ m}$.</li>\n'
                '  <li>Design pressure for horizontal frame at $y = 2.0\\text{ m}$: $p = 10 \\times 2.0 = 20\\text{ '
                'kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Moments & Steel:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Corner Support Moment:\n'
                '    $$M_{corner} = \\frac{p (L^2 + B^2)}{24} = \\frac{20 (5.5^2 + 3.5^2)}{24} = \\frac{20 (30.25 + '
                '12.25)}{24} = 35.42\\text{ kN}\\cdot\\text{m}$$</li>\n'
                '  <li>Direct Tension in long wall: $T = p \\frac{B}{2} = 20 \\times 1.75 = 35\\text{ kN/m}$.</li>\n'
                '  <li>Adopt wall thickness: $t = 250\\text{ mm}$ ($d = 210\\text{ mm}$).</li>\n'
                '  <li>Corner Steel:\n'
                '    $$A_{st} = \\frac{35.42 \\times 10^6}{130 \\times 0.85 \\times 210} + \\frac{35 \\times '
                '10^3}{130} = 1526 + 269 = 1795\\text{ mm}^2/\\text{m}$$\n'
                '    Provide <strong>16 mm dia horizontal bars @ 110 mm c/c</strong> at corners.</li>\n'
                '  <li>Mid-span Long Wall Steel: Provide <strong>16 mm dia bars @ 140 mm c/c</strong>.</li>\n'
                '  <li>Bottom Cantilever Steel: Provide <strong>12 mm dia vertical bars @ 150 mm c/c</strong>.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> When $L/B < 2$, corner haunches of size '
                '150 mm x 150 mm are required to accommodate horizontal continuity bars.</div>',
    'topic': 'Underground Rectangular Tank Walls (5.5m x 3.5m x 3m)',
    'topic_id': 'rcc_underground_tank',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2019},
  { 'bl': 'BL3',
    'cluster_id': 'rcc_flat_slab_interior',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Dimensions & Loading (Long Span Direction):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Long span $L_1 = 6.5\\text{ m}$; Transverse span $L_2 = 5.5\\text{ m}$</li>\n'
                          '  <li>Column head diameter: $D_c = 0.25 L_1 = 0.25 \\times 6.5 = 1.625\\text{ m}$</li>\n'
                          '  <li>Clear Span along long direction:\n'
                          '    $$L_n = L_1 - D_c = 6.5 - 1.625 = 4.875\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m} '
                          '\\quad \\text{[OK]}$$</li>\n'
                          '  <li>Assume slab thickness $t_s = 200\\text{ mm}$ with drop depth $D_{drop} = 280\\text{ '
                          'mm}$</li>\n'
                          '  <li>Factored Load:\n'
                          '    <br>&bull; Slab self-weight: $0.20 \\times 25 = 5.0\\text{ kN/m}^2$; Finish $= '
                          '1.0\\text{ kN/m}^2$; Live Load $= 8.0\\text{ kN/m}^2$\n'
                          '    <br>&bull; Total Factored Load: $w_u = 1.5 \\times (5.0 + 1.0 + 8.0) = 1.5 \\times 14.0 '
                          '= 21.0\\text{ kN/m}^2$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Total Static Design Moment ($M_0$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total Design Load on panel strip:\n'
                          '    $$W = w_u \\times L_2 \\times L_n = 21.0 \\times 5.5 \\times 4.875 = 563.06\\text{ '
                          'kN}$$</li>\n'
                          '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                          '    $$M_0 = \\frac{W L_n}{8} = \\frac{563.06 \\times 4.875}{8} = 343.12\\text{ '
                          'kN}\\cdot\\text{m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Long-Span Interior Panel Moments Distribution:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Total Negative Moment:</strong>\n'
                          '    $$M_{u,-} = 0.65 M_0 = 0.65 \\times 343.12 = 223.03\\text{ kN}\\cdot\\text{m}$$\n'
                          '    <br>&bull; Column Strip Negative Moment ($75\\%$): $M_{cs,-} = 0.75 \\times 223.03 = '
                          '167.27\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Middle Strip Negative Moment ($25\\%$): $M_{ms,-} = 0.25 \\times 223.03 = '
                          '55.76\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '  <li><strong>Total Positive (Span) Moment:</strong>\n'
                          '    $$M_{u,+} = 0.35 M_0 = 0.35 \\times 343.12 = 120.09\\text{ kN}\\cdot\\text{m}$$\n'
                          '    <br>&bull; Column Strip Positive Moment ($60\\%$): $M_{cs,+} = 0.60 \\times 120.09 = '
                          '72.05\\text{ kN}\\cdot\\text{m}$\n'
                          '    <br>&bull; Middle Strip Positive Moment ($40\\%$): $M_{ms,+} = 0.40 \\times 120.09 = '
                          '48.04\\text{ kN}\\cdot\\text{m}$</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> High superimposed live loads '
                          '(8 kN/m² in storage/commercial floors) require substantial negative column strip steel '
                          '(167.3 kN·m) concentrated in the drop width.</div>',
    'id': 'rcc_2019_q4',
    'is_or': False,
    'marks': 15,
    'obe': {'bl': 'BL3', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4',
    'qno': 'Q.4',
    'question': 'Determine the moments along the long span for the interior panel of flat slab 5.5 m X 6.5 m in size, '
                'for a superimposed load of 8 kN/m².',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Dimensions & Loading (Long Span Direction):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Long span $L_1 = 6.5\\text{ m}$; Transverse span $L_2 = 5.5\\text{ m}$</li>\n'
                '  <li>Column head diameter: $D_c = 0.25 L_1 = 0.25 \\times 6.5 = 1.625\\text{ m}$</li>\n'
                '  <li>Clear Span along long direction:\n'
                '    $$L_n = L_1 - D_c = 6.5 - 1.625 = 4.875\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m} \\quad '
                '\\text{[OK]}$$</li>\n'
                '  <li>Assume slab thickness $t_s = 200\\text{ mm}$ with drop depth $D_{drop} = 280\\text{ mm}$</li>\n'
                '  <li>Factored Load:\n'
                '    <br>&bull; Slab self-weight: $0.20 \\times 25 = 5.0\\text{ kN/m}^2$; Finish $= 1.0\\text{ '
                'kN/m}^2$; Live Load $= 8.0\\text{ kN/m}^2$\n'
                '    <br>&bull; Total Factored Load: $w_u = 1.5 \\times (5.0 + 1.0 + 8.0) = 1.5 \\times 14.0 = '
                '21.0\\text{ kN/m}^2$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Total Static Design Moment ($M_0$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total Design Load on panel strip:\n'
                '    $$W = w_u \\times L_2 \\times L_n = 21.0 \\times 5.5 \\times 4.875 = 563.06\\text{ kN}$$</li>\n'
                '  <li>Total Design Moment (IS 456 Cl. 31.4.2.2):\n'
                '    $$M_0 = \\frac{W L_n}{8} = \\frac{563.06 \\times 4.875}{8} = 343.12\\text{ '
                'kN}\\cdot\\text{m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Long-Span Interior Panel Moments Distribution:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Total Negative Moment:</strong>\n'
                '    $$M_{u,-} = 0.65 M_0 = 0.65 \\times 343.12 = 223.03\\text{ kN}\\cdot\\text{m}$$\n'
                '    <br>&bull; Column Strip Negative Moment ($75\\%$): $M_{cs,-} = 0.75 \\times 223.03 = '
                '167.27\\text{ kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Middle Strip Negative Moment ($25\\%$): $M_{ms,-} = 0.25 \\times 223.03 = 55.76\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '  <li><strong>Total Positive (Span) Moment:</strong>\n'
                '    $$M_{u,+} = 0.35 M_0 = 0.35 \\times 343.12 = 120.09\\text{ kN}\\cdot\\text{m}$$\n'
                '    <br>&bull; Column Strip Positive Moment ($60\\%$): $M_{cs,+} = 0.60 \\times 120.09 = 72.05\\text{ '
                'kN}\\cdot\\text{m}$\n'
                '    <br>&bull; Middle Strip Positive Moment ($40\\%$): $M_{ms,+} = 0.40 \\times 120.09 = 48.04\\text{ '
                'kN}\\cdot\\text{m}$</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> High superimposed live loads (8 kN/m² in '
                'storage/commercial floors) require substantial negative column strip steel (167.3 kN·m) concentrated '
                'in the drop width.</div>',
    'topic': 'Flat Slab Long Span Moments (5.5m x 6.5m, LL=8 kN/m²)',
    'topic_id': 'rcc_flat_slab_interior',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2019},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_bunker_silo_theory',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Primary Governing Theories:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li><strong>1. Rankine's Theory (for Bunkers / Shallow Bins):</strong>\n"
                          '    $$p_h = K_a \\gamma h = \\left( \\frac{1 - \\sin\\phi}{1 + \\sin\\phi} \\right) \\gamma '
                          'h$$\n'
                          '    Assumes zero wall friction; pressure increases linearly with depth.</li>\n'
                          "  <li><strong>2. Janssen's Theory (for Silos / Deep Bins):</strong>\n"
                          "    $$p_h = \\frac{\\gamma R}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R}} \\right]$$\n"
                          "    where $R = \\text{hydraulic radius} = A/U$, $\\mu' = \\tan\\phi'$ is wall friction, and "
                          '$K = \\frac{1 - \\sin\\phi}{1 + \\sin\\phi}$.</li>\n'
                          "  <li><strong>3. Airy's Theory (for Deep Bins with Plane of Rupture):</strong>\n"
                          "    $$p_h = \\frac{w D}{2 \\mu'} \\left( 1 - \\frac{\\sqrt{1 + \\mu^2}}{\\sqrt{2 h/D (\\mu "
                          "+ \\mu') + (1 - \\mu \\mu')}} \\right)$$</li>\n"
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Rankine\'s equation is '
                          'applicable only up to the critical transition depth $h = b [\\mu + '
                          "\\sqrt{\\mu(1+\\mu^2)/(\\mu+\\mu')}]$, beyond which Janssen's equation must be used.</div>",
    'id': 'rcc_2019_q5_a',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO3', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'List the theories along with expressions to determine the intensity of lateral pressure on the sides '
                'of Bunkers and Silos.',
    'rep_count': '4x',
    'rep_frequency': '4 of 5 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Primary Governing Theories:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li><strong>1. Rankine's Theory (for Bunkers / Shallow Bins):</strong>\n"
                '    $$p_h = K_a \\gamma h = \\left( \\frac{1 - \\sin\\phi}{1 + \\sin\\phi} \\right) \\gamma h$$\n'
                '    Assumes zero wall friction; pressure increases linearly with depth.</li>\n'
                "  <li><strong>2. Janssen's Theory (for Silos / Deep Bins):</strong>\n"
                "    $$p_h = \\frac{\\gamma R}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R}} \\right]$$\n"
                "    where $R = \\text{hydraulic radius} = A/U$, $\\mu' = \\tan\\phi'$ is wall friction, and $K = "
                '\\frac{1 - \\sin\\phi}{1 + \\sin\\phi}$.</li>\n'
                "  <li><strong>3. Airy's Theory (for Deep Bins with Plane of Rupture):</strong>\n"
                "    $$p_h = \\frac{w D}{2 \\mu'} \\left( 1 - \\frac{\\sqrt{1 + \\mu^2}}{\\sqrt{2 h/D (\\mu + \\mu') + "
                "(1 - \\mu \\mu')}} \\right)$$</li>\n"
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Rankine\'s equation is applicable only '
                "up to the critical transition depth $h = b [\\mu + \\sqrt{\\mu(1+\\mu^2)/(\\mu+\\mu')}]$, beyond "
                "which Janssen's equation must be used.</div>",
    'topic': 'Theories for Lateral Pressure in Bunkers and Silos',
    'topic_id': 'rcc_bunker_silo_theory',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Storage Structures (Bunkers & Silos)',
    'year': 2019},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_water_tank_codes',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Indian Standard Codes of Practice:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>For Water Retaining Structures (Liquid Retaining RC Tanks):</strong>\n'
                          '    <br>&bull; <strong>IS 3370 (Part I): 2009</strong> — General Requirements for concrete '
                          'structures for the storage of liquids.\n'
                          '    <br>&bull; <strong>IS 3370 (Part II): 2009</strong> — Reinforced Concrete Design '
                          'Criteria (Limit State Method & crack width checks).\n'
                          '    <br>&bull; <strong>IS 3370 (Part IV): 1967 (Reaffirmed)</strong> — Design Tables and '
                          'Moment/Tension Coefficients for cylindrical & rectangular tanks.\n'
                          '    <br>&bull; <strong>IS 1893 (Part 2): 2014</strong> — Liquid Retaining Tanks (Earthquake '
                          'Resistant Design).</li>\n'
                          '  <li><strong>For Bunkers and Silos (Storage Structures for Granular Materials):</strong>\n'
                          '    <br>&bull; <strong>IS 4995 (Part I): 1997</strong> — Criteria for Design of Reinforced '
                          'Concrete Bins for the Storage of Granular and Powdery Materials: Part I General '
                          'Requirements and Assessment of Bin Loads.\n'
                          '    <br>&bull; <strong>IS 4995 (Part II): 1997</strong> — Criteria for Design of Reinforced '
                          'Concrete Bins: Part II Design Criteria.\n'
                          '    <br>&bull; <strong>IS 456: 2000</strong> — Plain and Reinforced Concrete Code of '
                          'Practice (general structural design rules).</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> IS 3370:2009 transitioned '
                          'India from the older working stress method to modern Limit State Design with a stringent '
                          '0.1 mm surface crack width limitation.</div>',
    'id': 'rcc_2019_q5_b',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (b)',
    'qno': 'Q.5 (b)',
    'question': 'List the various IS codes used for water retaining R.C. structures and Bunkers and Silos.',
    'rep_count': '2x',
    'rep_frequency': '2 of 5 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Indian Standard Codes of Practice:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>For Water Retaining Structures (Liquid Retaining RC Tanks):</strong>\n'
                '    <br>&bull; <strong>IS 3370 (Part I): 2009</strong> — General Requirements for concrete structures '
                'for the storage of liquids.\n'
                '    <br>&bull; <strong>IS 3370 (Part II): 2009</strong> — Reinforced Concrete Design Criteria (Limit '
                'State Method & crack width checks).\n'
                '    <br>&bull; <strong>IS 3370 (Part IV): 1967 (Reaffirmed)</strong> — Design Tables and '
                'Moment/Tension Coefficients for cylindrical & rectangular tanks.\n'
                '    <br>&bull; <strong>IS 1893 (Part 2): 2014</strong> — Liquid Retaining Tanks (Earthquake Resistant '
                'Design).</li>\n'
                '  <li><strong>For Bunkers and Silos (Storage Structures for Granular Materials):</strong>\n'
                '    <br>&bull; <strong>IS 4995 (Part I): 1997</strong> — Criteria for Design of Reinforced Concrete '
                'Bins for the Storage of Granular and Powdery Materials: Part I General Requirements and Assessment of '
                'Bin Loads.\n'
                '    <br>&bull; <strong>IS 4995 (Part II): 1997</strong> — Criteria for Design of Reinforced Concrete '
                'Bins: Part II Design Criteria.\n'
                '    <br>&bull; <strong>IS 456: 2000</strong> — Plain and Reinforced Concrete Code of Practice '
                '(general structural design rules).</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> IS 3370:2009 transitioned India from the '
                'older working stress method to modern Limit State Design with a stringent 0.1 mm surface crack width '
                'limitation.</div>',
    'topic': 'Indian Standard Codes for Water Tanks, Bunkers & Silos',
    'topic_id': 'rcc_water_tank_codes',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Water Tanks (Ground & Underground)',
    'year': 2019},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_flat_slab_shear',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Strip Divisions & Shear Plane Locations (IS 456 Cl. 31.2 & 31.6):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Strip Divisions:</strong>\n'
                          '    <br>&bull; <em>Column Strip:</em> A design strip having a width of $0.5 L_2$ (or $0.5 '
                          'L_1$, whichever is less) centered on the column line.\n'
                          '    <br>&bull; <em>Middle Strip:</em> A design strip bounded on each of its two sides by a '
                          'column strip, of remaining width $L_2 - \\text{Column Strip Width}$.</li>\n'
                          '  <li><strong>2. Critical Section for Two-Way (Punching) Shear:</strong>\n'
                          '    <br>&bull; <em>Plane 1 (At Column Head / Capital):</em> Located at a distance of $d/2$ '
                          'from the periphery of the column capital, where $d$ is the effective depth of the drop '
                          'panel.\n'
                          '    <br>&bull; <em>Plane 2 (At Drop Panel Boundary):</em> Located at a distance of $d/2$ '
                          'from the edge of the drop panel, where $d$ is the effective depth of the thinner '
                          'slab.</li>\n'
                          '  <li><strong>3. Critical Section for One-Way (Beam) Shear:</strong>\n'
                          '    <br>&bull; Located at a distance of $d$ from the face of the drop panel or column '
                          'capital, spanning the full panel width.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> If punching shear fails at '
                          'Plane 1, the column head diameter must be increased; if it fails at Plane 2, the plan size '
                          'of the drop panel must be enlarged.</div>',
    'id': 'rcc_2019_q5_c',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO5', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (c)',
    'qno': 'Q.5 (c)',
    'question': 'Show the various strips and critical planes for shear in flat slab when the drops and capitals are '
                'provided.',
    'rep_count': '2x',
    'rep_frequency': '2 of 5 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Strip Divisions & Shear Plane Locations (IS 456 Cl. 31.2 & 31.6):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Strip Divisions:</strong>\n'
                '    <br>&bull; <em>Column Strip:</em> A design strip having a width of $0.5 L_2$ (or $0.5 L_1$, '
                'whichever is less) centered on the column line.\n'
                '    <br>&bull; <em>Middle Strip:</em> A design strip bounded on each of its two sides by a column '
                'strip, of remaining width $L_2 - \\text{Column Strip Width}$.</li>\n'
                '  <li><strong>2. Critical Section for Two-Way (Punching) Shear:</strong>\n'
                '    <br>&bull; <em>Plane 1 (At Column Head / Capital):</em> Located at a distance of $d/2$ from the '
                'periphery of the column capital, where $d$ is the effective depth of the drop panel.\n'
                '    <br>&bull; <em>Plane 2 (At Drop Panel Boundary):</em> Located at a distance of $d/2$ from the '
                'edge of the drop panel, where $d$ is the effective depth of the thinner slab.</li>\n'
                '  <li><strong>3. Critical Section for One-Way (Beam) Shear:</strong>\n'
                '    <br>&bull; Located at a distance of $d$ from the face of the drop panel or column capital, '
                'spanning the full panel width.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> If punching shear fails at Plane 1, the '
                'column head diameter must be increased; if it fails at Plane 2, the plan size of the drop panel must '
                'be enlarged.</div>',
    'topic': 'Strips and Critical Shear Planes in Flat Slabs',
    'topic_id': 'rcc_flat_slab_shear',
    'type': 'Theory',
    'unit': 5,
    'unit_name': 'Flat Slabs',
    'year': 2019},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_intze_tank',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Membrane Stresses in Spherical Domes:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Meridional Thrust ($T_1$) — Always Compressive:</strong>\n'
                          '    $$T_1 = \\frac{w R}{1 + \\cos\\theta}$$\n'
                          '    where $w$ is dead load per unit surface area, $R$ is radius of sphere, and $\\theta$ is '
                          'semi-central angle. At the crown ($\\theta = 0$), $T_1 = \\frac{w R}{2}$; at springing it '
                          'increases to $\\frac{w R}{1 + \\cos\\theta}$. Always compression.</li>\n'
                          '  <li><strong>2. Circumferential / Hoop Force ($T_2$) — Compressive at Top, Tensile at '
                          'Base:</strong>\n'
                          '    $$T_2 = w R \\left( \\cos\\theta - \\frac{1}{1 + \\cos\\theta} \\right)$$\n'
                          '    <br>&bull; At crown ($\\theta = 0$): $T_2 = +\\frac{w R}{2}$ (Compression).\n'
                          '    <br>&bull; Transition to Zero Hoop Stress occurs at $\\cos^2\\theta + \\cos\\theta - 1 '
                          "= 0 \\implies \\cos\\theta = 0.618 \\implies \\mathbf{\\theta = 51^\\circ 49'}$.\n"
                          "    <br>&bull; For $\\theta < 51^\\circ 49'$: Hoop stress is <strong>Compressive</strong>.\n"
                          "    <br>&bull; For $\\theta > 51^\\circ 49'$: Hoop stress becomes "
                          '<strong>Tensile</strong>.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> Roof domes in water tanks are '
                          'intentionally kept shallow ($\\theta < 45^\\circ$) so the entire dome remains under pure '
                          'membrane compression, eliminating tensile cracking.</div>',
    'id': 'rcc_2019_q5_d',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (d)',
    'qno': 'Q.5 (d)',
    'question': 'Write the nature of stresses and their expressions in spherical dome due to dead load.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Membrane Stresses in Spherical Domes:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Meridional Thrust ($T_1$) — Always Compressive:</strong>\n'
                '    $$T_1 = \\frac{w R}{1 + \\cos\\theta}$$\n'
                '    where $w$ is dead load per unit surface area, $R$ is radius of sphere, and $\\theta$ is '
                'semi-central angle. At the crown ($\\theta = 0$), $T_1 = \\frac{w R}{2}$; at springing it increases '
                'to $\\frac{w R}{1 + \\cos\\theta}$. Always compression.</li>\n'
                '  <li><strong>2. Circumferential / Hoop Force ($T_2$) — Compressive at Top, Tensile at '
                'Base:</strong>\n'
                '    $$T_2 = w R \\left( \\cos\\theta - \\frac{1}{1 + \\cos\\theta} \\right)$$\n'
                '    <br>&bull; At crown ($\\theta = 0$): $T_2 = +\\frac{w R}{2}$ (Compression).\n'
                '    <br>&bull; Transition to Zero Hoop Stress occurs at $\\cos^2\\theta + \\cos\\theta - 1 = 0 '
                "\\implies \\cos\\theta = 0.618 \\implies \\mathbf{\\theta = 51^\\circ 49'}$.\n"
                "    <br>&bull; For $\\theta < 51^\\circ 49'$: Hoop stress is <strong>Compressive</strong>.\n"
                "    <br>&bull; For $\\theta > 51^\\circ 49'$: Hoop stress becomes <strong>Tensile</strong>.</li>\n"
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> Roof domes in water tanks are '
                'intentionally kept shallow ($\\theta < 45^\\circ$) so the entire dome remains under pure membrane '
                'compression, eliminating tensile cracking.</div>',
    'topic': 'Nature of Stresses & Expressions in Spherical Domes',
    'topic_id': 'rcc_intze_tank',
    'type': 'Theory',
    'unit': 2,
    'unit_name': 'Overhead Water Tanks & Intze Tanks',
    'year': 2019},
  { 'bl': 'BL2',
    'cluster_id': 'rcc_grid_floor_design',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2019',
    'formatted_solution': '<strong>1. Deflection Limits & Calculation Criteria (IS 456 Cl. 23.2 & 31.2):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Maximum Permissible Deflection Limits:</strong>\n'
                          '    <br>&bull; Final deflection due to all loads (including temperature, creep, and '
                          'shrinkage) shall not exceed:\n'
                          '    $$\\delta_{max} \\le \\frac{\\text{Span}}{250}$$\n'
                          '    <br>&bull; Deflection occurring after erection of partitions and finishes shall not '
                          'exceed:\n'
                          '    $$\\delta_{fin} \\le \\frac{\\text{Span}}{350} \\text{ or } 20\\text{ mm (whichever is '
                          'less)}$$</li>\n'
                          '  <li><strong>2. Calculation Criteria for Ribs:</strong>\n'
                          '    <br>&bull; Central deflection of the intersecting short-span rib under characteristic '
                          'service load $w_x$:\n'
                          '    $$\\delta = \\frac{5 w_x L_x^4}{384 E_c I_{eff}}$$\n'
                          '    where $E_c = 5000 \\sqrt{f_{ck}}$ is short-term static modulus and $I_{eff}$ is '
                          'effective moment of inertia accounting for cracked T-beam sections.</li>\n'
                          '  <li><strong>3. Empirical Span-to-Depth Ratio ($L/d$):</strong>\n'
                          '    <br>&bull; For two-way grid floors with rib spacing $\\le 1.5\\text{ m}$ to $2.0\\text{ '
                          'm}$, basic $L/d$ ratio of 20 to 24 (modified for tension steel percentage) satisfies '
                          'deflection criteria without explicit calculation.</li>\n'
                          '</ul>\n'
                          '<div class="sol-example"><span class="example-tag">Eg</span> For a 12 m grid floor, maximum '
                          'permissible deflection under service load is $\\frac{12000}{350} \\approx 34.3\\text{ mm}$ '
                          '(or 20 mm if brittle partitions are supported).</div>',
    'id': 'rcc_2019_q5_e',
    'is_or': False,
    'marks': 2,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
    'pi': '1.2.1',
    'q_no': 'Q.5 (e)',
    'qno': 'Q.5 (e)',
    'question': 'Explain the criteria to check the maximum deflection of grid slab.',
    'rep_count': '5x',
    'rep_frequency': '5 of 5 Papers',
    'repeat_multiplier': '5x',
    'repeated': True,
    'solution': '<strong>1. Deflection Limits & Calculation Criteria (IS 456 Cl. 23.2 & 31.2):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Maximum Permissible Deflection Limits:</strong>\n'
                '    <br>&bull; Final deflection due to all loads (including temperature, creep, and shrinkage) shall '
                'not exceed:\n'
                '    $$\\delta_{max} \\le \\frac{\\text{Span}}{250}$$\n'
                '    <br>&bull; Deflection occurring after erection of partitions and finishes shall not exceed:\n'
                '    $$\\delta_{fin} \\le \\frac{\\text{Span}}{350} \\text{ or } 20\\text{ mm (whichever is '
                'less)}$$</li>\n'
                '  <li><strong>2. Calculation Criteria for Ribs:</strong>\n'
                '    <br>&bull; Central deflection of the intersecting short-span rib under characteristic service '
                'load $w_x$:\n'
                '    $$\\delta = \\frac{5 w_x L_x^4}{384 E_c I_{eff}}$$\n'
                '    where $E_c = 5000 \\sqrt{f_{ck}}$ is short-term static modulus and $I_{eff}$ is effective moment '
                'of inertia accounting for cracked T-beam sections.</li>\n'
                '  <li><strong>3. Empirical Span-to-Depth Ratio ($L/d$):</strong>\n'
                '    <br>&bull; For two-way grid floors with rib spacing $\\le 1.5\\text{ m}$ to $2.0\\text{ m}$, '
                'basic $L/d$ ratio of 20 to 24 (modified for tension steel percentage) satisfies deflection criteria '
                'without explicit calculation.</li>\n'
                '</ul>\n'
                '<div class="sol-example"><span class="example-tag">Eg</span> For a 12 m grid floor, maximum '
                'permissible deflection under service load is $\\frac{12000}{350} \\approx 34.3\\text{ mm}$ (or 20 mm '
                'if brittle partitions are supported).</div>',
    'topic': 'Criteria for Maximum Deflection in Grid Slabs',
    'topic_id': 'rcc_grid_floor_design',
    'type': 'Theory',
    'unit': 4,
    'unit_name': 'Grid Floors / Grid Slabs',
    'year': 2019}]

verified_questions = questions

__all__ = ["questions", "verified_questions"]

if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent
    out_file = out_dir / "raw_questions.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(questions)} verified raw RCC questions to {out_file}")
