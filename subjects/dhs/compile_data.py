"""
Complete Question Dataset for Design of Hydraulic Structures (CE 41006 / CE4105 / CE4106)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore / RGPV Bhopal.
Semester VII (Final Year B.Tech / B.E. 4YDC).

Archive contains all 57 verified questions from 4 final examination papers:
  - Nov.-Dec. 2025 (14 questions)
  - Nov.-Dec. 2024 (15 questions)
  - Nov.-Dec. 2023 (13 questions)
  - Nov.-Dec. 2022 (15 questions)
"""

import os
import json
from pathlib import Path

questions = [ { 'bl': 'BL3',
    'cluster_id': 'dhs_casagrande_phreatic_line',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Given Dam & Geometric Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Height of Dam ($H$) = $20\\text{ m}$; Freeboard ($FB$) = $2\\text{ m}$</li>\n'
                          '  <li>Water depth upstream ($h$) = $H - FB = 20 - 2 = 18\\text{ m}$</li>\n'
                          '  <li>Top width of dam ($b$) = $6\\text{ m}$</li>\n'
                          '  <li>Upstream slope ($m_1:1$) = $4\\text{H}:1\\text{V}$; Downstream slope ($m_2:1$) = '
                          '$3\\text{H}:1\\text{V}$</li>\n'
                          '  <li>Total base width of dam ($B$) = $(m_1 \\times H) + b + (m_2 \\times H) = (4 \\times '
                          '20) + 6 + (3 \\times 20) = 80 + 6 + 60 = 146\\text{ m}$</li>\n'
                          '  <li>Length of horizontal filter from d/s toe ($L_f$) = $20\\text{ m}$</li>\n'
                          '  <li>Coefficient of permeability ($k$) = $k_{\\text{cm/s}} \\times 10^{-2} = (6 \\times '
                          '10^{-4}) \\times 10^{-2} = 6 \\times 10^{-6}\\text{ m/s}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The focus ($F$) of the base parabola is at the upstream inner tip of the horizontal '
                          'toe filter.</li>\n'
                          '  <li>Distance of focus $F$ from the upstream heel:\n'
                          '    $$\\text{Dist}_{heel\\to F} = B - L_f = 146 - 20 = 126\\text{ m}$$</li>\n'
                          '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                          '    $$\\Delta = m_1 \\times h = 4 \\times 18 = 72\\text{ m}$$</li>\n'
                          "  <li>Casagrande's initial discharge point $A_0$ is shifted upstream from $A$ by "
                          '$0.3\\Delta$:\n'
                          '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 72 = 21.6\\text{ m}$$\n'
                          '    $$x_{A_0} = \\Delta - 0.3\\Delta = 0.7 \\Delta = 0.7 \\times 72 = 50.4\\text{ m from '
                          'heel}$$</li>\n'
                          '  <li>Horizontal distance $d$ between focus $F$ and starting point $A_0$:\n'
                          '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 126 - 50.4 = 75.6\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Basic Parabola Parameter & Focal Distance ($y_0$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>Using Casagrande's focal distance formula:\n"
                          '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(75.6)^2 + (18)^2} - 75.6 = \\sqrt{5715.36 + '
                          '324} - 75.6 = \\sqrt{6039.36} - 75.6 = 77.71 - 75.6 = 2.11\\text{ m}$$</li>\n'
                          '  <li>Equation of the base parabola with origin at focus $F$:\n'
                          '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.11)^2}{2(2.11)} = \\frac{y^2 - '
                          '4.45}{4.22}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Upstream Transition Correction & Seepage Discharge:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The base parabola is adjusted at the upstream face to start perpendicular to the '
                          'upstream slope at point $A$ ($y = h = 18\\text{ m}$).</li>\n'
                          '  <li>Seepage discharge per unit length of dam:\n'
                          '    $$q = k \\cdot y_0 = (6 \\times 10^{-6}\\text{ m/s}) \\times 2.11\\text{ m} = 1.266 '
                          '\\times 10^{-5}\\text{ m}^3/\\text{s per meter length}$$</li>\n'
                          '  <li>Unit conversions:\n'
                          '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.266 \\times 10^{-5}) \\times 10^3 = '
                          '0.01266\\text{ L/s/m}$$\n'
                          '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.01266 \\times 3600 \\approx '
                          '45.58\\text{ L/hr/m}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q1_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'A Homogenous Earthen Dam is constructed with a horizontal filter at the downstream toe:\n'
                '\n'
                '**Determine:**\n'
                "1. Plot the Phreatic Line using Casagrande's analytical and graphical method.\n"
                '2. Find the seepage discharge per unit length of the dam ($q$).\n'
                '\n'
                '**Given Dam Geometry & Soil Properties:**\n'
                '- Dam Height: $20\\text{ m}$ | Freeboard: $2\\text{ m}$ (Water depth $H = 18\\text{ m}$)\n'
                '- Top Width: $6\\text{ m}$\n'
                '- Upstream Slope: $4\\text{H} : 1\\text{V}$ | Downstream Slope: $3\\text{H} : 1\\text{V}$\n'
                '- Length of Horizontal Toe Filter: $20\\text{ m}$\n'
                '- Coefficient of Permeability: $k = 6 \\times 10^{-4}\\text{ cm/s}$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Given Dam & Geometric Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Height of Dam ($H$) = $20\\text{ m}$; Freeboard ($FB$) = $2\\text{ m}$</li>\n'
                '  <li>Water depth upstream ($h$) = $H - FB = 20 - 2 = 18\\text{ m}$</li>\n'
                '  <li>Top width of dam ($b$) = $6\\text{ m}$</li>\n'
                '  <li>Upstream slope ($m_1:1$) = $4\\text{H}:1\\text{V}$; Downstream slope ($m_2:1$) = '
                '$3\\text{H}:1\\text{V}$</li>\n'
                '  <li>Total base width of dam ($B$) = $(m_1 \\times H) + b + (m_2 \\times H) = (4 \\times 20) + 6 + '
                '(3 \\times 20) = 80 + 6 + 60 = 146\\text{ m}$</li>\n'
                '  <li>Length of horizontal filter from d/s toe ($L_f$) = $20\\text{ m}$</li>\n'
                '  <li>Coefficient of permeability ($k$) = $k_{\\text{cm/s}} \\times 10^{-2} = (6 \\times 10^{-4}) '
                '\\times 10^{-2} = 6 \\times 10^{-6}\\text{ m/s}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The focus ($F$) of the base parabola is at the upstream inner tip of the horizontal toe '
                'filter.</li>\n'
                '  <li>Distance of focus $F$ from the upstream heel:\n'
                '    $$\\text{Dist}_{heel\\to F} = B - L_f = 146 - 20 = 126\\text{ m}$$</li>\n'
                '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                '    $$\\Delta = m_1 \\times h = 4 \\times 18 = 72\\text{ m}$$</li>\n'
                "  <li>Casagrande's initial discharge point $A_0$ is shifted upstream from $A$ by $0.3\\Delta$:\n"
                '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 72 = 21.6\\text{ m}$$\n'
                '    $$x_{A_0} = \\Delta - 0.3\\Delta = 0.7 \\Delta = 0.7 \\times 72 = 50.4\\text{ m from '
                'heel}$$</li>\n'
                '  <li>Horizontal distance $d$ between focus $F$ and starting point $A_0$:\n'
                '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 126 - 50.4 = 75.6\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Basic Parabola Parameter & Focal Distance ($y_0$):</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>Using Casagrande's focal distance formula:\n"
                '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(75.6)^2 + (18)^2} - 75.6 = \\sqrt{5715.36 + 324} - 75.6 = '
                '\\sqrt{6039.36} - 75.6 = 77.71 - 75.6 = 2.11\\text{ m}$$</li>\n'
                '  <li>Equation of the base parabola with origin at focus $F$:\n'
                '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.11)^2}{2(2.11)} = \\frac{y^2 - '
                '4.45}{4.22}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Upstream Transition Correction & Seepage Discharge:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The base parabola is adjusted at the upstream face to start perpendicular to the upstream slope '
                'at point $A$ ($y = h = 18\\text{ m}$).</li>\n'
                '  <li>Seepage discharge per unit length of dam:\n'
                '    $$q = k \\cdot y_0 = (6 \\times 10^{-6}\\text{ m/s}) \\times 2.11\\text{ m} = 1.266 \\times '
                '10^{-5}\\text{ m}^3/\\text{s per meter length}$$</li>\n'
                '  <li>Unit conversions:\n'
                '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.266 \\times 10^{-5}) \\times 10^3 = 0.01266\\text{ '
                'L/s/m}$$\n'
                '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.01266 \\times 3600 \\approx '
                '45.58\\text{ L/hr/m}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate water depth h = 20 - 2 = 18 m and dam base width B = 146 m.',
                         'Locate focus F at upstream tip of filter: distance from heel = 126 m.',
                         'Find horizontal distance d = 75.6 m from entry point A0 to focus F.',
                         'Calculate focal parameter y0 = sqrt(d^2 + h^2) - d = 2.11 m.',
                         'Establish parabola equation x = (y^2 - y0^2)/(2 y0) and apply upstream normal entry '
                         'correction.',
                         'Compute seepage discharge per unit width q = k * y0 = 1.266 x 10^-5 m^3/s/m.'],
    'topic': "Earthen Dam Phreatic Line (Casagrande's Method) & Seepage",
    'topic_id': 'dhs_casagrande_phreatic_line',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_earth_dam_soil_suitability',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Grain Size Breakdown & Soil Classification:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Coarse-grained fraction:\n'
                          '    $$\\%\\text{ Coarse} = \\%\\text{ Gravel} + \\%\\text{ Sand} = 57\\% + 40\\% = 97\\% '
                          '\\quad (> 50\\% \\text{ retained on } 75\\,\\mu\\text{m IS sieve})$$</li>\n'
                          '  <li>Fine-grained fraction:\n'
                          '    $$\\%\\text{ Fines} = \\%\\text{ Silt} + \\%\\text{ Clay} = 2\\% + 1\\% = 3\\% \\quad '
                          '(< 5\\% \\text{ passing } 75\\,\\mu\\text{m sieve})$$</li>\n'
                          '  <li>Since $\\%\\text{ Gravel} = 57\\% > \\%\\text{ Sand} = 40\\%$, the coarse soil is a '
                          '<strong>Gravel (G)</strong>.</li>\n'
                          '  <li>Gradation Criteria for Well-Graded Gravel (GW):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Uniformity coefficient criterion: $C_u \\ge 4 \\implies C_u = 5 \\ge 4$ '
                          '(Satisfied)</li>\n'
                          '      <li>Curvature coefficient criterion: $1 \\le C_c \\le 3 \\implies C_c = 1.7$ '
                          '(Satisfied)</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Since fines $< 5\\%$ and gradation criteria are satisfied, the soil is classified as '
                          '<strong>GW (Well-Graded Gravel with Sand)</strong> under IS 1498 / USCS.</li>\n'
                          '  <li>Plasticity of Fines:\n'
                          '    $$I_p = w_L - w_p = 35\\% - 18\\% = 17\\%$$\n'
                          '    Since fines are negligible ($3\\%$), plasticity does not affect the primary '
                          'classification.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Suitability Evaluation for Earth Dam Construction:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Shell / Casing Zone (Highly Suitable):</strong> GW soil possesses a very high '
                          'internal angle of shearing resistance ($\\phi \\approx 36^\\circ\\text{--}42^\\circ$), '
                          'excellent compaction density, high permeability ($k \\approx 10^{-2}\\text{ to '
                          '}10^{-1}\\text{ cm/s}$), and free drainage characteristics. It is ideally suited for the '
                          'upstream and downstream shells to ensure structural slope stability during rapid drawdown '
                          'and steady seepage.</li>\n'
                          '  <li><strong>Core Zone (Unsuitable):</strong> Due to its extremely low clay/silt content '
                          '($3\\%$) and very high permeability, this material cannot serve as an impermeable water '
                          'barrier. A homogeneous dam constructed of this material would suffer excessive piping and '
                          'seepage loss.</li>\n'
                          '  <li><strong>Drainage Blanket & Toe Filter (Suitable with gradation check):</strong> GW '
                          'can be utilized as a protective transitional filter or rock toe component, provided '
                          "Terzaghi's filter criteria ($\\frac{D_{15}(F)}{D_{85}(B)} \\le 5$ and "
                          '$\\frac{D_{15}(F)}{D_{15}(B)} \\ge 5$) are satisfied relative to adjacent soil '
                          'layers.</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q1_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.3.1'},
    'pi': '1.3.1',
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'Laboratory test results obtained for a borrow-area soil to be used in Earth dam construction:\n'
                '\n'
                '**Tasks:**\n'
                '1. Classify the soil as per IS Soil Classification System (IS: 1498).\n'
                '2. Comment on its engineering suitability for use in Earthen Dam construction.\n'
                '\n'
                '**Given Soil Properties:**\n'
                '- Grain Size Distribution: Gravel: $57\\%$, Sand: $40\\%$, Silt: $2\\%$, Clay: $1\\%$\n'
                '- Atterberg Limits: Liquid Limit $w_L = 35\\%$, Plastic Limit $w_p = 18\\%$\n'
                '- Gradation Parameters: Uniformity Coefficient $C_u = 5$, Curvature Coefficient $C_c = 1.7$',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Grain Size Breakdown & Soil Classification:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Coarse-grained fraction:\n'
                '    $$\\%\\text{ Coarse} = \\%\\text{ Gravel} + \\%\\text{ Sand} = 57\\% + 40\\% = 97\\% \\quad (> '
                '50\\% \\text{ retained on } 75\\,\\mu\\text{m IS sieve})$$</li>\n'
                '  <li>Fine-grained fraction:\n'
                '    $$\\%\\text{ Fines} = \\%\\text{ Silt} + \\%\\text{ Clay} = 2\\% + 1\\% = 3\\% \\quad (< 5\\% '
                '\\text{ passing } 75\\,\\mu\\text{m sieve})$$</li>\n'
                '  <li>Since $\\%\\text{ Gravel} = 57\\% > \\%\\text{ Sand} = 40\\%$, the coarse soil is a '
                '<strong>Gravel (G)</strong>.</li>\n'
                '  <li>Gradation Criteria for Well-Graded Gravel (GW):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Uniformity coefficient criterion: $C_u \\ge 4 \\implies C_u = 5 \\ge 4$ (Satisfied)</li>\n'
                '      <li>Curvature coefficient criterion: $1 \\le C_c \\le 3 \\implies C_c = 1.7$ (Satisfied)</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Since fines $< 5\\%$ and gradation criteria are satisfied, the soil is classified as <strong>GW '
                '(Well-Graded Gravel with Sand)</strong> under IS 1498 / USCS.</li>\n'
                '  <li>Plasticity of Fines:\n'
                '    $$I_p = w_L - w_p = 35\\% - 18\\% = 17\\%$$\n'
                '    Since fines are negligible ($3\\%$), plasticity does not affect the primary classification.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Suitability Evaluation for Earth Dam Construction:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Shell / Casing Zone (Highly Suitable):</strong> GW soil possesses a very high internal '
                'angle of shearing resistance ($\\phi \\approx 36^\\circ\\text{--}42^\\circ$), excellent compaction '
                'density, high permeability ($k \\approx 10^{-2}\\text{ to }10^{-1}\\text{ cm/s}$), and free drainage '
                'characteristics. It is ideally suited for the upstream and downstream shells to ensure structural '
                'slope stability during rapid drawdown and steady seepage.</li>\n'
                '  <li><strong>Core Zone (Unsuitable):</strong> Due to its extremely low clay/silt content ($3\\%$) '
                'and very high permeability, this material cannot serve as an impermeable water barrier. A homogeneous '
                'dam constructed of this material would suffer excessive piping and seepage loss.</li>\n'
                '  <li><strong>Drainage Blanket & Toe Filter (Suitable with gradation check):</strong> GW can be '
                "utilized as a protective transitional filter or rock toe component, provided Terzaghi's filter "
                'criteria ($\\frac{D_{15}(F)}{D_{85}(B)} \\le 5$ and $\\frac{D_{15}(F)}{D_{15}(B)} \\ge 5$) are '
                'satisfied relative to adjacent soil layers.</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate coarse fraction (97%) and gravel fraction (57% > 40%), confirming gravel base.',
                         'Verify Cu = 5 >= 4 and Cc = 1.7 between 1 and 3 with fines < 5%, classifying soil as GW '
                         '(Well-Graded Gravel with Sand).',
                         'Evaluate suitability: ideal for outer casing/shells due to high friction angle and rapid '
                         'drainage.',
                         'Confirm unsuitability for central impermeable core due to high permeability.'],
    'topic': 'Borrow Soil Classification & Suitability for Earth Dam',
    'topic_id': 'dhs_earth_dam_soil_suitability',
    'type': 'Numerical / Analytical',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_earth_dam_failures_safety',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Three Principal Modes of Earth Dam Failures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Hydraulic Failures (~40% of historic dam failures):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Overtopping:</em> Inadequate spillway capacity or improper gate operation '
                          'causes water to flow over the crest, rapidly washing out the embankment.</li>\n'
                          '      <li><em>Wave Erosion:</em> Wind-generated waves scour and notch the upstream face of '
                          'the embankment.</li>\n'
                          '      <li><em>Toe Erosion:</em> Spillway discharge or tailwater flow cuts into the '
                          'downstream toe.</li>\n'
                          '      <li><em>Gully Erosion:</em> Heavy concentrated rainfall creates rills and gullies '
                          'along the downstream face.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Seepage Failures (~35% of failures):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Piping through Dam Body:</em> Progressive internal subsurface erosion creates '
                          'hollow channels along the phreatic line, leading to sudden collapse.</li>\n'
                          '      <li><em>Piping through Foundation:</em> Water seeping through permeable foundation '
                          'strata washes fine particles into downstream boils.</li>\n'
                          '      <li><em>Sloughing of Downstream Toe:</em> Saturation of the downstream toe reduces '
                          'effective stress to zero, causing localized sloughing that progressively migrates '
                          'inward.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Structural Failures (~25% of failures):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Upstream Slope Slide during Sudden Drawdown:</em> Rapid lowering of the '
                          'reservoir traps high pore water pressure inside the upstream shell, triggering a circular '
                          'slip failure.</li>\n'
                          '      <li><em>Downstream Slope Slide during Steady Seepage:</em> Full saturation of the '
                          'downstream shell mobilizes high pore pressure and causes rotational shear failure.</li>\n'
                          '      <li><em>Foundation Shear Failure:</em> Weak, soft clay seams in the foundation yield '
                          'under the embankment weight.</li>\n'
                          '      <li><em>Earthquake Liquefaction:</em> Seismic shaking causes saturated cohesionless '
                          'silts/sands to lose shear strength completely.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Engineering Safety Measures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Provide ample freeboard ($1.5\\text{ to }3.0\\text{ m}$) above MWL and design '
                          'spillway for PMF (Probable Maximum Flood).</li>\n'
                          '  <li>Place dumped riprap or hand-placed stone pitching over a graded gravel bedding layer '
                          'on the upstream face.</li>\n'
                          '  <li>Incorporate a central impermeable clay core flanked by zoned transition '
                          'filters.</li>\n'
                          '  <li>Install horizontal drainage blankets, chimney drains, and rock toes to keep the '
                          'phreatic line fully inside the embankment.</li>\n'
                          '  <li>Construct positive cutoff trenches down to impermeable bedrock, grout curtains, or '
                          'downstream relief wells.</li>\n'
                          '  <li>Adopt conservative slope inclinations ($3\\text{H}:1\\text{V}$ to '
                          '$4\\text{H}:1\\text{V}$) with berms at $10\\text{--}15\\text{ m}$ height intervals, and '
                          'compact soil to $\\ge 95\\%$ Standard Proctor Maximum Dry Density.</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q1_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (c) [OR]',
    'qno': 'Q.1 (c) [OR]',
    'question': 'Discuss the various types of failures in an Earth Dam:\n'
                '\n'
                '**Key Aspects to Cover:**\n'
                '1. Structural Failures (upstream/downstream slope slides, foundation shear, earthquake '
                'liquefaction).\n'
                '2. Seepage Failures (piping through body, foundation piping, sloughing).\n'
                '3. Hydraulic Failures (overtopping, wave erosion, gullying).\n'
                '4. Preventive design criteria and safety measures against each failure mechanism.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Three Principal Modes of Earth Dam Failures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Hydraulic Failures (~40% of historic dam failures):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Overtopping:</em> Inadequate spillway capacity or improper gate operation causes water '
                'to flow over the crest, rapidly washing out the embankment.</li>\n'
                '      <li><em>Wave Erosion:</em> Wind-generated waves scour and notch the upstream face of the '
                'embankment.</li>\n'
                '      <li><em>Toe Erosion:</em> Spillway discharge or tailwater flow cuts into the downstream '
                'toe.</li>\n'
                '      <li><em>Gully Erosion:</em> Heavy concentrated rainfall creates rills and gullies along the '
                'downstream face.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Seepage Failures (~35% of failures):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Piping through Dam Body:</em> Progressive internal subsurface erosion creates hollow '
                'channels along the phreatic line, leading to sudden collapse.</li>\n'
                '      <li><em>Piping through Foundation:</em> Water seeping through permeable foundation strata '
                'washes fine particles into downstream boils.</li>\n'
                '      <li><em>Sloughing of Downstream Toe:</em> Saturation of the downstream toe reduces effective '
                'stress to zero, causing localized sloughing that progressively migrates inward.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Structural Failures (~25% of failures):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Upstream Slope Slide during Sudden Drawdown:</em> Rapid lowering of the reservoir traps '
                'high pore water pressure inside the upstream shell, triggering a circular slip failure.</li>\n'
                '      <li><em>Downstream Slope Slide during Steady Seepage:</em> Full saturation of the downstream '
                'shell mobilizes high pore pressure and causes rotational shear failure.</li>\n'
                '      <li><em>Foundation Shear Failure:</em> Weak, soft clay seams in the foundation yield under the '
                'embankment weight.</li>\n'
                '      <li><em>Earthquake Liquefaction:</em> Seismic shaking causes saturated cohesionless silts/sands '
                'to lose shear strength completely.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Engineering Safety Measures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Provide ample freeboard ($1.5\\text{ to }3.0\\text{ m}$) above MWL and design spillway for PMF '
                '(Probable Maximum Flood).</li>\n'
                '  <li>Place dumped riprap or hand-placed stone pitching over a graded gravel bedding layer on the '
                'upstream face.</li>\n'
                '  <li>Incorporate a central impermeable clay core flanked by zoned transition filters.</li>\n'
                '  <li>Install horizontal drainage blankets, chimney drains, and rock toes to keep the phreatic line '
                'fully inside the embankment.</li>\n'
                '  <li>Construct positive cutoff trenches down to impermeable bedrock, grout curtains, or downstream '
                'relief wells.</li>\n'
                '  <li>Adopt conservative slope inclinations ($3\\text{H}:1\\text{V}$ to $4\\text{H}:1\\text{V}$) with '
                'berms at $10\\text{--}15\\text{ m}$ height intervals, and compact soil to $\\ge 95\\%$ Standard '
                'Proctor Maximum Dry Density.</li>\n'
                '</ul>',
    'solution_points': [ 'Detail hydraulic failure causes: overtopping, wave erosion, toe erosion, gully formation.',
                         'Detail seepage failure mechanisms: body piping, foundation piping, toe sloughing.',
                         'Detail structural failure modes: sudden drawdown u/s slide, steady seepage d/s slide, '
                         'foundation shear, seismic liquefaction.',
                         'List comprehensive safety countermeasures: PMF spillway, riprap, zoned clay core, '
                         'chimney/toe drains, cutoffs, and slope berms.'],
    'topic': 'Earth Dam Failures & Safety Measures',
    'topic_id': 'dhs_earth_dam_failures_safety',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2025},
  { 'bl': 'BL5',
    'cluster_id': 'dhs_barrage_waterways_crest',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Hydraulic Levels & Regime Waterway:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>High Flood Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Lacey's silt factor ($f$) "
                          '= $1.0$</li>\n'
                          '  <li>Average Bed Level = $400.00\\text{ m}$; Natural HFL = $405.50\\text{ m}$; Permissible '
                          'Afflux = $1.00\\text{ m}$</li>\n'
                          '  <li>HFL after construction (Affluxed HFL):\n'
                          '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 405.50 + 1.00 = '
                          '406.50\\text{ m}$$</li>\n'
                          '  <li>Pond Level ($PL$) = $403.50\\text{ m}$</li>\n'
                          "  <li>Lacey's regime wetted perimeter (waterway):\n"
                          '    $$P = 4.75 \\sqrt{Q} = 4.75 \\sqrt{10000} = 4.75 \\times 100 = 475.0\\text{ m}$$</li>\n'
                          '  <li>Adopt clear waterway $L = P = 475\\text{ m}$. With end piers, overall waterway '
                          'between abutments $\\approx 530\\text{ m}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Undersluice Waterway & Crest Level Fixing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Undersluice discharge capacity is provided for $15\\%\\text{ to }20\\%$ of maximum '
                          'flood discharge, or $2\\times$ canal full supply discharge:\n'
                          '    $$Q_{us} = 0.20 \\times Q = 0.20 \\times 10000 = 2000\\text{ m}^3/\\text{s}$$</li>\n'
                          '  <li>Undersluice Crest Level: Kept at or slightly below the average river bed level to '
                          'maintain a deep channel in front of the canal head regulator and facilitate silt scouring:\n'
                          '    $$\\text{Undersluice Crest Level} = \\text{Average River Bed Level} = 400.00\\text{ '
                          'm}$$</li>\n'
                          '  <li>Undersluice Waterway: Using $n_{us} = 8$ standard bays of width $W_{bay} = 10\\text{ '
                          'm}$ each with $2\\text{ m}$ thick piers:\n'
                          '    $$L_{us} = n_{us} \\times W_{bay} = 8 \\times 10 = 80\\text{ m clear waterway}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Barrage Bay Waterway & Crest Level Fixing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Remaining clear waterway for main barrage bays:\n'
                          '    $$L_{rem} = P - L_{us} = 475 - 80 = 395\\text{ m}$$</li>\n'
                          '  <li>Provide $n_b = 40$ bays of width $W_{bay} = 10\\text{ m}$ each:\n'
                          '    $$L_{barrage} = n_b \\times W_{bay} = 40 \\times 10 = 400\\text{ m clear '
                          'waterway}$$</li>\n'
                          '  <li>Barrage Crest Level: Kept $\\Delta Z = 1.0\\text{ m to }1.5\\text{ m}$ (adopt '
                          '$1.20\\text{ m}$) above the undersluice crest level:\n'
                          '    $$\\text{Barrage Crest Level} = \\text{Undersluice Crest Level} + \\Delta Z = 400.00 + '
                          '1.20 = 401.20\\text{ m}$$</li>\n'
                          '  <li>Check head over barrage crest at Pond Level ($PL = 403.50\\text{ m}$):\n'
                          '    $$H_{pond} = PL - \\text{Barrage Crest Level} = 403.50 - 401.20 = 2.30\\text{ m '
                          '(controlled by barrage gates)}$$</li>\n'
                          '  <li>Check head over barrage crest and undersluice crest at $\\text{HFL}_{affluxed}$ '
                          '($406.50\\text{ m}$):\n'
                          '    $$H_{flood} = \\text{HFL}_{affluxed} - \\text{Barrage Crest Level} = 406.50 - 401.20 = '
                          '5.30\\text{ m}$$\n'
                          '    $$H_{us} = \\text{HFL}_{affluxed} - \\text{Undersluice Crest Level} = 406.50 - 400.00 = '
                          '6.50\\text{ m}$$</li>\n'
                          '  <li>Discharge verification over weir crest with fully raised gates ($C_d = 1.7$):\n'
                          '    $$Q_{barrage} = C_d \\cdot L_{barrage} \\cdot H_{flood}^{3/2} = 1.7 \\times 400 \\times '
                          '(5.30)^{3/2} = 680 \\times 12.19 = 8289\\text{ m}^3/\\text{s}$$\n'
                          '    $$Q_{us,cap} = C_d \\cdot L_{us} \\cdot H_{us}^{3/2} = 1.7 \\times 80 \\times '
                          '(6.50)^{3/2} = 136 \\times 16.57 = 2253\\text{ m}^3/\\text{s}$$\n'
                          '    $$Q_{total} = Q_{barrage} + Q_{us,cap} = 8289 + 2253 = 10542\\text{ m}^3/\\text{s} > Q '
                          '= 10000\\text{ m}^3/\\text{s} \\quad (\\text{Safe})$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Summary of Design Results:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>U/S HFL (Affluxed) = $406.50\\text{ m}$; Pond Level = $403.50\\text{ m}$</li>\n'
                          '  <li>Undersluice: $8$ bays of $10\\text{ m}$, Crest Level = $400.00\\text{ m}$</li>\n'
                          '  <li>Barrage: $40$ bays of $10\\text{ m}$, Crest Level = $401.20\\text{ m}$</li>\n'
                          '  <li>Total Clear Waterway: $L_{total} = L_{us} + L_{barrage} = 80 + 400 = 480\\text{ m}$; '
                          'Total Length including piers $\\approx 580\\text{ m}$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q2_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL5', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (a)',
    'qno': 'Q.2 (a)',
    'question': 'Fix the crest levels and waterways for a Barrage as well as undersluice portion at the location of a '
                'Diversion Headwork:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Waterway and crest level for Barrage bays.\n'
                '2. Waterway and crest level for Undersluice bays.\n'
                '3. Draw a neat layout sketch with all computed levels and dimensions.\n'
                '\n'
                '**Given River & Hydraulic Data:**\n'
                '- High Flood Discharge: $Q = 10{,}000\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- Average River Bed Level = $400.00\\text{ m}$\n'
                '- High Flood Level (HFL) before construction = $405.50\\text{ m}$\n'
                '- Permissible Afflux = $1.00\\text{ m}$\n'
                '- Canal Pond Level = $403.50\\text{ m}$\n'
                "- Lacey's Silt Factor: $f = 1.0$",
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Levels & Regime Waterway:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>High Flood Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Lacey's silt factor ($f$) = "
                '$1.0$</li>\n'
                '  <li>Average Bed Level = $400.00\\text{ m}$; Natural HFL = $405.50\\text{ m}$; Permissible Afflux = '
                '$1.00\\text{ m}$</li>\n'
                '  <li>HFL after construction (Affluxed HFL):\n'
                '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 405.50 + 1.00 = 406.50\\text{ '
                'm}$$</li>\n'
                '  <li>Pond Level ($PL$) = $403.50\\text{ m}$</li>\n'
                "  <li>Lacey's regime wetted perimeter (waterway):\n"
                '    $$P = 4.75 \\sqrt{Q} = 4.75 \\sqrt{10000} = 4.75 \\times 100 = 475.0\\text{ m}$$</li>\n'
                '  <li>Adopt clear waterway $L = P = 475\\text{ m}$. With end piers, overall waterway between '
                'abutments $\\approx 530\\text{ m}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Undersluice Waterway & Crest Level Fixing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Undersluice discharge capacity is provided for $15\\%\\text{ to }20\\%$ of maximum flood '
                'discharge, or $2\\times$ canal full supply discharge:\n'
                '    $$Q_{us} = 0.20 \\times Q = 0.20 \\times 10000 = 2000\\text{ m}^3/\\text{s}$$</li>\n'
                '  <li>Undersluice Crest Level: Kept at or slightly below the average river bed level to maintain a '
                'deep channel in front of the canal head regulator and facilitate silt scouring:\n'
                '    $$\\text{Undersluice Crest Level} = \\text{Average River Bed Level} = 400.00\\text{ m}$$</li>\n'
                '  <li>Undersluice Waterway: Using $n_{us} = 8$ standard bays of width $W_{bay} = 10\\text{ m}$ each '
                'with $2\\text{ m}$ thick piers:\n'
                '    $$L_{us} = n_{us} \\times W_{bay} = 8 \\times 10 = 80\\text{ m clear waterway}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Barrage Bay Waterway & Crest Level Fixing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Remaining clear waterway for main barrage bays:\n'
                '    $$L_{rem} = P - L_{us} = 475 - 80 = 395\\text{ m}$$</li>\n'
                '  <li>Provide $n_b = 40$ bays of width $W_{bay} = 10\\text{ m}$ each:\n'
                '    $$L_{barrage} = n_b \\times W_{bay} = 40 \\times 10 = 400\\text{ m clear waterway}$$</li>\n'
                '  <li>Barrage Crest Level: Kept $\\Delta Z = 1.0\\text{ m to }1.5\\text{ m}$ (adopt $1.20\\text{ m}$) '
                'above the undersluice crest level:\n'
                '    $$\\text{Barrage Crest Level} = \\text{Undersluice Crest Level} + \\Delta Z = 400.00 + 1.20 = '
                '401.20\\text{ m}$$</li>\n'
                '  <li>Check head over barrage crest at Pond Level ($PL = 403.50\\text{ m}$):\n'
                '    $$H_{pond} = PL - \\text{Barrage Crest Level} = 403.50 - 401.20 = 2.30\\text{ m (controlled by '
                'barrage gates)}$$</li>\n'
                '  <li>Check head over barrage crest and undersluice crest at $\\text{HFL}_{affluxed}$ ($406.50\\text{ '
                'm}$):\n'
                '    $$H_{flood} = \\text{HFL}_{affluxed} - \\text{Barrage Crest Level} = 406.50 - 401.20 = '
                '5.30\\text{ m}$$\n'
                '    $$H_{us} = \\text{HFL}_{affluxed} - \\text{Undersluice Crest Level} = 406.50 - 400.00 = '
                '6.50\\text{ m}$$</li>\n'
                '  <li>Discharge verification over weir crest with fully raised gates ($C_d = 1.7$):\n'
                '    $$Q_{barrage} = C_d \\cdot L_{barrage} \\cdot H_{flood}^{3/2} = 1.7 \\times 400 \\times '
                '(5.30)^{3/2} = 680 \\times 12.19 = 8289\\text{ m}^3/\\text{s}$$\n'
                '    $$Q_{us,cap} = C_d \\cdot L_{us} \\cdot H_{us}^{3/2} = 1.7 \\times 80 \\times (6.50)^{3/2} = 136 '
                '\\times 16.57 = 2253\\text{ m}^3/\\text{s}$$\n'
                '    $$Q_{total} = Q_{barrage} + Q_{us,cap} = 8289 + 2253 = 10542\\text{ m}^3/\\text{s} > Q = '
                '10000\\text{ m}^3/\\text{s} \\quad (\\text{Safe})$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Summary of Design Results:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>U/S HFL (Affluxed) = $406.50\\text{ m}$; Pond Level = $403.50\\text{ m}$</li>\n'
                '  <li>Undersluice: $8$ bays of $10\\text{ m}$, Crest Level = $400.00\\text{ m}$</li>\n'
                '  <li>Barrage: $40$ bays of $10\\text{ m}$, Crest Level = $401.20\\text{ m}$</li>\n'
                '  <li>Total Clear Waterway: $L_{total} = L_{us} + L_{barrage} = 80 + 400 = 480\\text{ m}$; Total '
                'Length including piers $\\approx 580\\text{ m}$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute Lacey regime waterway P = 4.75 * sqrt(Q) = 475 m.',
                         'Determine affluxed HFL = 405.5 + 1.0 = 406.5 m and note pond level = 403.5 m.',
                         'Fix Undersluice: 8 bays of 10 m = 80 m, Crest at river bed level = 400.00 m.',
                         'Fix Barrage: 40 bays of 10 m = 400 m, Crest = 401.20 m (1.2 m above undersluice).',
                         'Verify total discharge capacity exceeds 10000 cumecs at affluxed HFL.'],
    'topic': 'Barrage Waterways & Crest Levels Design',
    'topic_id': 'dhs_barrage_waterways_crest',
    'type': 'Numerical / Design',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_vertical_drop_weir',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Hydraulic Parameters & Waterway:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum Flood Discharge ($Q$) = $2800\\text{ m}^3/\\text{s}$</li>\n'
                          '  <li>Natural HFL before obstruction = $305.00\\text{ m}$; Afflux = $1.00\\text{ m}$</li>\n'
                          '  <li>Affluxed HFL upstream:\n'
                          '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 305.00 + 1.00 = '
                          '306.00\\text{ m}$$</li>\n'
                          '  <li>Downstream River Bed Level = $293.00\\text{ m}$; Canal FSL = $299.00\\text{ m}$</li>\n'
                          "  <li>Lacey's regime wetted perimeter (crest length):\n"
                          '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{2800} = 4.75 \\times 52.915 = 251.35\\text{ m} '
                          '\\approx 252\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{2800}{252} = 11.11\\text{ m}^3/\\text{s per meter}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Pond Level & Crest Level Fixing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Pond Level:</strong> Must provide working head ($\\Delta h_w$) of $0.5\\text{ '
                          'm to }1.0\\text{ m}$ above Canal FSL to ensure full gravity feed across the head '
                          'regulator:\n'
                          '    $$\\text{Pond Level} = \\text{Canal FSL} + \\Delta h_w = 299.00 + 1.00 = 300.00\\text{ '
                          'm}$$</li>\n'
                          '  <li><strong>Crest Level:</strong> For a vertical drop weir with falling shutter gates '
                          '(shutter height $h_s = 1.00\\text{ m}$):\n'
                          '    $$\\text{Weir Crest Level} = \\text{Pond Level} - h_s = 300.00 - 1.00 = 299.00\\text{ '
                          'm}$$</li>\n'
                          '  <li>Head over weir crest at maximum flood:\n'
                          '    $$H_e = \\text{HFL}_{affluxed} - \\text{Weir Crest Level} = 306.00 - 299.00 = '
                          '7.00\\text{ m}$$</li>\n'
                          '  <li>Discharge check over crest ($C_d \\approx 1.7$):\n'
                          '    $$Q_{check} = C_d \\cdot L \\cdot H_e^{3/2} = 1.7 \\times 252 \\times (7.0)^{3/2} = '
                          '428.4 \\times 18.52 = 7934\\text{ m}^3/\\text{s} > Q = 2800\\text{ m}^3/\\text{s} \\quad '
                          '(\\text{Ample})$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>3. Lacey's Regime Scour Depth & Cutoff Depths:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          "  <li>Lacey's regime scour depth below HFL:\n"
                          '    $$R = 1.35 \\left(\\frac{q^2}{f}\\right)^{1/3} = 1.35 '
                          '\\left(\\frac{(11.11)^2}{1.0}\\right)^{1/3} = 1.35 (123.43)^{1/3} = 1.35 \\times 4.98 = '
                          '6.72\\text{ m}$$</li>\n'
                          '  <li>Maximum Scour Level downstream ($1.5 R$ check):\n'
                          '    $$\\text{Scour Level}_{1.5R} = \\text{Natural HFL} - 1.5 R = 305.00 - (1.5 \\times '
                          '6.72) = 305.00 - 10.08 = 294.92\\text{ m}$$\n'
                          '    $$\\text{At } 2.0 R \\text{ depth}: D_{2.0R} = 2.0 R = 2.0 \\times 6.72 = 13.44\\text{ '
                          'm} > (\\text{Natural HFL} - \\text{Bed Level} = 305.00 - 293.00 = 12.00\\text{ m}) '
                          '\\implies \\text{Adopt deeper cutoff}$$</li>\n'
                          '  <li><strong>D/S Cutoff Pile Level:</strong> Safe foundation against piping requires '
                          'downstream sheet pile to terminate at $2.0 R$ below Natural HFL:\n'
                          '    $$\\text{Bottom Level of D/S Cutoff Pile} = \\text{Natural HFL} - 2.0 R = 305.00 - (2.0 '
                          '\\times 6.72) = 305.00 - 13.44 = 291.56\\text{ m} \\approx 291.50\\text{ m}$$</li>\n'
                          '  <li><strong>U/S Cutoff Pile Level:</strong> Upstream pile provides cutoff protection '
                          'against normal scour ($1.25 R$ below Affluxed HFL):\n'
                          '    $$\\text{Bottom Level of U/S Cutoff Pile} = \\text{HFL}_{affluxed} - 1.25 R = 306.00 - '
                          '(1.25 \\times 6.72) = 306.00 - 8.40 = 297.60\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Summary of Design Results:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Weir Crest Level = $299.00\\text{ m}$; Pond Level = $300.00\\text{ m}$</li>\n'
                          '  <li>Bottom Level of U/S Cutoff Pile = $297.60\\text{ m}$</li>\n'
                          '  <li>Bottom Level of D/S Cutoff Pile = $291.50\\text{ m}$</li>\n'
                          '  <li>Weir Crest Length = $252\\text{ m}$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q2_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (b) [OR]',
    'qno': 'Q.2 (b) [OR]',
    'question': 'Design a Vertical Drop Weir and cutoff walls for the given river site:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Weir Crest Level and Canal Pond Level.\n'
                '2. Bottom elevation of Upstream and Downstream cutoff sheet piles.\n'
                '3. Draw a neat hydraulic cross-section sketch showing all computed levels.\n'
                '\n'
                '**Given Hydraulic Data:**\n'
                '- Maximum Flood Discharge: $Q = 2{,}800\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- HFL before obstruction = $305.00\\text{ m}$\n'
                '- Downstream River Bed Level = $293.00\\text{ m}$\n'
                '- Full Supply Level (FSL) of Canal = $299.00\\text{ m}$\n'
                '- Permissible Afflux = $1.00\\text{ m}$\n'
                "- Lacey's Silt Factor: $f = 1.0$",
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters & Waterway:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum Flood Discharge ($Q$) = $2800\\text{ m}^3/\\text{s}$</li>\n'
                '  <li>Natural HFL before obstruction = $305.00\\text{ m}$; Afflux = $1.00\\text{ m}$</li>\n'
                '  <li>Affluxed HFL upstream:\n'
                '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 305.00 + 1.00 = 306.00\\text{ '
                'm}$$</li>\n'
                '  <li>Downstream River Bed Level = $293.00\\text{ m}$; Canal FSL = $299.00\\text{ m}$</li>\n'
                "  <li>Lacey's regime wetted perimeter (crest length):\n"
                '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{2800} = 4.75 \\times 52.915 = 251.35\\text{ m} \\approx '
                '252\\text{ m}$$</li>\n'
                '  <li>Discharge intensity:\n'
                '    $$q = \\frac{Q}{L} = \\frac{2800}{252} = 11.11\\text{ m}^3/\\text{s per meter}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Pond Level & Crest Level Fixing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Pond Level:</strong> Must provide working head ($\\Delta h_w$) of $0.5\\text{ m to '
                '}1.0\\text{ m}$ above Canal FSL to ensure full gravity feed across the head regulator:\n'
                '    $$\\text{Pond Level} = \\text{Canal FSL} + \\Delta h_w = 299.00 + 1.00 = 300.00\\text{ m}$$</li>\n'
                '  <li><strong>Crest Level:</strong> For a vertical drop weir with falling shutter gates (shutter '
                'height $h_s = 1.00\\text{ m}$):\n'
                '    $$\\text{Weir Crest Level} = \\text{Pond Level} - h_s = 300.00 - 1.00 = 299.00\\text{ m}$$</li>\n'
                '  <li>Head over weir crest at maximum flood:\n'
                '    $$H_e = \\text{HFL}_{affluxed} - \\text{Weir Crest Level} = 306.00 - 299.00 = 7.00\\text{ '
                'm}$$</li>\n'
                '  <li>Discharge check over crest ($C_d \\approx 1.7$):\n'
                '    $$Q_{check} = C_d \\cdot L \\cdot H_e^{3/2} = 1.7 \\times 252 \\times (7.0)^{3/2} = 428.4 \\times '
                '18.52 = 7934\\text{ m}^3/\\text{s} > Q = 2800\\text{ m}^3/\\text{s} \\quad (\\text{Ample})$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>3. Lacey's Regime Scour Depth & Cutoff Depths:</strong><br>\n"
                '<ul class="sol-list">\n'
                "  <li>Lacey's regime scour depth below HFL:\n"
                '    $$R = 1.35 \\left(\\frac{q^2}{f}\\right)^{1/3} = 1.35 \\left(\\frac{(11.11)^2}{1.0}\\right)^{1/3} '
                '= 1.35 (123.43)^{1/3} = 1.35 \\times 4.98 = 6.72\\text{ m}$$</li>\n'
                '  <li>Maximum Scour Level downstream ($1.5 R$ check):\n'
                '    $$\\text{Scour Level}_{1.5R} = \\text{Natural HFL} - 1.5 R = 305.00 - (1.5 \\times 6.72) = 305.00 '
                '- 10.08 = 294.92\\text{ m}$$\n'
                '    $$\\text{At } 2.0 R \\text{ depth}: D_{2.0R} = 2.0 R = 2.0 \\times 6.72 = 13.44\\text{ m} > '
                '(\\text{Natural HFL} - \\text{Bed Level} = 305.00 - 293.00 = 12.00\\text{ m}) \\implies \\text{Adopt '
                'deeper cutoff}$$</li>\n'
                '  <li><strong>D/S Cutoff Pile Level:</strong> Safe foundation against piping requires downstream '
                'sheet pile to terminate at $2.0 R$ below Natural HFL:\n'
                '    $$\\text{Bottom Level of D/S Cutoff Pile} = \\text{Natural HFL} - 2.0 R = 305.00 - (2.0 \\times '
                '6.72) = 305.00 - 13.44 = 291.56\\text{ m} \\approx 291.50\\text{ m}$$</li>\n'
                '  <li><strong>U/S Cutoff Pile Level:</strong> Upstream pile provides cutoff protection against normal '
                'scour ($1.25 R$ below Affluxed HFL):\n'
                '    $$\\text{Bottom Level of U/S Cutoff Pile} = \\text{HFL}_{affluxed} - 1.25 R = 306.00 - (1.25 '
                '\\times 6.72) = 306.00 - 8.40 = 297.60\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Summary of Design Results:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Weir Crest Level = $299.00\\text{ m}$; Pond Level = $300.00\\text{ m}$</li>\n'
                '  <li>Bottom Level of U/S Cutoff Pile = $297.60\\text{ m}$</li>\n'
                '  <li>Bottom Level of D/S Cutoff Pile = $291.50\\text{ m}$</li>\n'
                '  <li>Weir Crest Length = $252\\text{ m}$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute regime crest length L = 4.75 * sqrt(2800) = 252 m and q = 11.11 cumecs/m.',
                         'Fix Pond Level = Canal FSL (299.0 m) + 1.0 m = 300.00 m.',
                         'Fix Crest Level = Pond Level - 1.0 m shutter = 299.00 m.',
                         'Calculate Lacey regime scour depth R = 1.35 * (q^2/f)^(1/3) = 6.72 m.',
                         'Fix U/S cutoff bottom level = 306.0 - 1.25*R = 297.60 m.',
                         'Fix D/S cutoff bottom level = 305.0 - 2.0*R = 291.50 m.'],
    'topic': "Vertical Drop Weir Design via Bligh's Creep Theory",
    'topic_id': 'dhs_vertical_drop_weir',
    'type': 'Numerical / Design',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_sarda_canal_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Crest Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $10\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed '
                          'width ($B$) = $23\\text{ m}$</li>\n'
                          '  <li>Length of crest ($L$): For Sarda fall, crest length equals channel bed width:\n'
                          '    $$L = B = 23.0\\text{ m}$$</li>\n'
                          '  <li>Discharge per unit length of crest:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{10}{23} = 0.435\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$): Using standard Sarda weir formula $Q = \\frac{2}{3} C_d '
                          '\\sqrt{2g} L H^{3/2} = 1.835 L H^{3/2}$:\n'
                          '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.435}{1.835}\\right)^{2/3} '
                          '= (0.237)^{2/3} = 0.383\\text{ m} \\approx 0.38\\text{ m}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.38 = 288.52\\text{ m}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($d$):\n'
                          '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 288.52 - 287.30 = 1.22\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Width: Since $H_L = 1.3\\text{ m} > 1.0\\text{ m}$, use trapezoidal crest with '
                          'vertical upstream face and downstream slope $1:8$:\n'
                          '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.38 + 1.22} = 0.55 '
                          '\\sqrt{1.60} = 0.55 \\times 1.265 = 0.70\\text{ m}$$\n'
                          '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.70 + \\frac{1.22}{8} = 0.70 + '
                          '0.153 = 0.853\\text{ m} \\approx 0.85\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Cistern Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>For a trapezoidal crest with drop $H_L = 1.3\\text{ m}$ and $y = 1.6\\text{ m}$:\n'
                          '    $$\\text{Length of Cistern } (L_c) = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} '
                          '= 5 \\sqrt{2.08} = 5 \\times 1.442 = 7.21\\text{ m} \\approx 7.25\\text{ m}$$</li>\n'
                          '  <li>Depression of cistern below downstream bed level ($x$):\n'
                          '    $$x = \\frac{1}{4} (H_L \\cdot y)^{2/3} = \\frac{1}{4} (1.3 \\times 1.6)^{2/3} = '
                          '\\frac{1}{4} (2.08)^{2/3} = 0.25 \\times 1.629 = 0.407\\text{ m} \\approx 0.41\\text{ '
                          'm}$$</li>\n'
                          '  <li>Cistern Bed Level:\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.41 = 285.59\\text{ '
                          'm}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>3. Impervious Floor Length (Bligh's Creep Theory):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          "  <li>Maximum static head across fall ($H_{max}$) = Drop $H_L = 1.3\\text{ m}$; Bligh's "
                          'coefficient of creep ($C$) = $10$</li>\n'
                          '  <li>Total creep length required:\n'
                          '    $$L_{creep} = C \\cdot H_L = 10 \\times 1.3 = 13.0\\text{ m}$$</li>\n'
                          '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.2\\text{ m}$):\n'
                          '    $$L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}, \\quad L_{v2} = 2 d_2 = 2 \\times 1.2 '
                          '= 2.4\\text{ m}$$\n'
                          '    $$L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2(1.0 + 1.2) = 4.4\\text{ m}$$</li>\n'
                          '  <li>Horizontal floor length required:\n'
                          '    $$L_{floor} = L_{creep} - L_{vertical} = 13.0 - 4.4 = 8.60\\text{ m}$$</li>\n'
                          '  <li>Distribution: Provide upstream floor length $L_{u/s} = 2.5\\text{ m}$ and cistern '
                          'floor length $L_c = 7.25\\text{ m}$:\n'
                          '    $$L_{provided} = L_{u/s} + L_c = 2.50 + 7.25 = 9.75\\text{ m} > L_{floor} = 8.60\\text{ '
                          'm} \\quad (\\text{Safe against Bligh creep})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q3_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': 'Design the components of a **Sarda Type Vertical Drop Fall**:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Crest Dimensions (length, top width, base width, crest level).\n'
                '2. Cistern Dimensions (length, depression depth, bed level).\n'
                "3. Total length of impervious floor required using Bligh's Creep Theory ($C = 10$).\n"
                '\n'
                '**Given Canal Data:**\n'
                '- Full Supply Discharge: $Q = 10\\text{ m}^3/\\text{s}$ (cumecs) | Drop: $H_L = 1.30\\text{ m}$\n'
                '- Full Supply Level (FSL): Upstream = $288.90\\text{ m}$, Downstream = $287.60\\text{ m}$\n'
                '- Full Supply Depth (FSD): Upstream = $1.60\\text{ m}$, Downstream = $1.60\\text{ m}$\n'
                '- Bed Width: Upstream = $23.00\\text{ m}$, Downstream = $23.00\\text{ m}$\n'
                '- Bed Level: Upstream = $287.30\\text{ m}$, Downstream = $286.00\\text{ m}$\n'
                "- Bligh's Creep Coefficient: $C = 10$",
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Crest Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $10\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed width ($B$) = '
                '$23\\text{ m}$</li>\n'
                '  <li>Length of crest ($L$): For Sarda fall, crest length equals channel bed width:\n'
                '    $$L = B = 23.0\\text{ m}$$</li>\n'
                '  <li>Discharge per unit length of crest:\n'
                '    $$q = \\frac{Q}{L} = \\frac{10}{23} = 0.435\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$): Using standard Sarda weir formula $Q = \\frac{2}{3} C_d \\sqrt{2g} L '
                'H^{3/2} = 1.835 L H^{3/2}$:\n'
                '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.435}{1.835}\\right)^{2/3} = '
                '(0.237)^{2/3} = 0.383\\text{ m} \\approx 0.38\\text{ m}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.38 = 288.52\\text{ m}$$</li>\n'
                '  <li>Height of crest above u/s bed ($d$):\n'
                '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 288.52 - 287.30 = 1.22\\text{ m}$$</li>\n'
                '  <li>Crest Width: Since $H_L = 1.3\\text{ m} > 1.0\\text{ m}$, use trapezoidal crest with vertical '
                'upstream face and downstream slope $1:8$:\n'
                '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.38 + 1.22} = 0.55 \\sqrt{1.60} = '
                '0.55 \\times 1.265 = 0.70\\text{ m}$$\n'
                '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.70 + \\frac{1.22}{8} = 0.70 + 0.153 = '
                '0.853\\text{ m} \\approx 0.85\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Cistern Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>For a trapezoidal crest with drop $H_L = 1.3\\text{ m}$ and $y = 1.6\\text{ m}$:\n'
                '    $$\\text{Length of Cistern } (L_c) = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} = 5 '
                '\\sqrt{2.08} = 5 \\times 1.442 = 7.21\\text{ m} \\approx 7.25\\text{ m}$$</li>\n'
                '  <li>Depression of cistern below downstream bed level ($x$):\n'
                '    $$x = \\frac{1}{4} (H_L \\cdot y)^{2/3} = \\frac{1}{4} (1.3 \\times 1.6)^{2/3} = \\frac{1}{4} '
                '(2.08)^{2/3} = 0.25 \\times 1.629 = 0.407\\text{ m} \\approx 0.41\\text{ m}$$</li>\n'
                '  <li>Cistern Bed Level:\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.41 = 285.59\\text{ '
                'm}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>3. Impervious Floor Length (Bligh's Creep Theory):</strong><br>\n"
                '<ul class="sol-list">\n'
                "  <li>Maximum static head across fall ($H_{max}$) = Drop $H_L = 1.3\\text{ m}$; Bligh's coefficient "
                'of creep ($C$) = $10$</li>\n'
                '  <li>Total creep length required:\n'
                '    $$L_{creep} = C \\cdot H_L = 10 \\times 1.3 = 13.0\\text{ m}$$</li>\n'
                '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.2\\text{ m}$):\n'
                '    $$L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}, \\quad L_{v2} = 2 d_2 = 2 \\times 1.2 = '
                '2.4\\text{ m}$$\n'
                '    $$L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2(1.0 + 1.2) = 4.4\\text{ m}$$</li>\n'
                '  <li>Horizontal floor length required:\n'
                '    $$L_{floor} = L_{creep} - L_{vertical} = 13.0 - 4.4 = 8.60\\text{ m}$$</li>\n'
                '  <li>Distribution: Provide upstream floor length $L_{u/s} = 2.5\\text{ m}$ and cistern floor length '
                '$L_c = 7.25\\text{ m}$:\n'
                '    $$L_{provided} = L_{u/s} + L_c = 2.50 + 7.25 = 9.75\\text{ m} > L_{floor} = 8.60\\text{ m} \\quad '
                '(\\text{Safe against Bligh creep})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate crest length L = B = 23 m and q = 0.435 cumecs/m.',
                         'Determine head H = (q/1.835)^(2/3) = 0.38 m, giving Crest Level = 288.52 m and height d = '
                         '1.22 m.',
                         'Calculate top width Bt = 0.55 * sqrt(H + d) = 0.70 m.',
                         'Size cistern: length Lc = 5 * sqrt(HL * y) = 7.25 m and depth x = (1/4)*(HL * y)^(2/3) = '
                         '0.41 m (RL 285.59 m).',
                         'Calculate Bligh creep length L = C * HL = 13.0 m and distribute across u/s and d/s floors.'],
    'topic': 'Sarda Type Canal Fall Design',
    'topic_id': 'dhs_sarda_canal_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_straight_glacis_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Hydraulic Parameters & Crest Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $20\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed '
                          'width ($B$) = $23\\text{ m}$</li>\n'
                          '  <li>Full Supply Depth ($y$) = $1.6\\text{ m}$; Bed Level: U/S = $287.30\\text{ m}$, D/S = '
                          '$286.00\\text{ m}$</li>\n'
                          '  <li>Since the fall is <strong>unflumed</strong>, crest length equals channel bed width:\n'
                          '    $$L = B = 23.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity over crest:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{20}{23} = 0.870\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$): For a broad-crested weir with straight glacis ($Q = 1.705 L '
                          'H^{3/2}$):\n'
                          '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{0.870}{1.705}\\right)^{2/3} '
                          '= (0.510)^{2/3} = 0.638\\text{ m} \\approx 0.64\\text{ m}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.64 = 288.26\\text{ m}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($h_c$):\n'
                          '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 288.26 - 287.30 = 0.96\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Width ($B_c$):\n'
                          '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(0.64 + 0.96) = \\frac{2}{3}(1.60) = '
                          '1.07\\text{ m} \\approx 1.10\\text{ m}$$</li>\n'
                          '  <li>Downstream Glacis: Provide straight slope of $2.5\\text{H}:1\\text{V}$ connecting '
                          'crest to cistern floor.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Cistern Sizing & Hydraulic Jump Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total energy line at jump foot ($E_0$):\n'
                          '    $$E_0 = H_L + H = 1.30 + 0.64 = 1.94\\text{ m}$$</li>\n'
                          '  <li>Velocity of supercritical flow at foot of glacis (with trial $y_1 \\approx '
                          '0.25\\text{ m}$):\n'
                          '    $$V_1 = \\sqrt{2g(E_0 - y_1)} = \\sqrt{2 \\times 9.81 \\times (1.94 - 0.25)} = '
                          '\\sqrt{33.16} \\approx 5.76\\text{ m/s}$$</li>\n'
                          '  <li>Pre-jump depth ($y_1$):\n'
                          '    $$y_1 = \\frac{q}{V_1} = \\frac{0.870}{5.76} = 0.151\\text{ m}$$</li>\n'
                          '  <li>Froude number ($Fr_1$):\n'
                          '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{5.76}{\\sqrt{9.81 \\times 0.151}} = '
                          '\\frac{5.76}{1.217} = 4.73$$</li>\n'
                          "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                          '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = '
                          '\\frac{0.151}{2}\\left(\\sqrt{1 + 8(4.73)^2} - 1\\right) = 0.0755 \\times (13.42 - 1) = '
                          '0.938\\text{ m}$$</li>\n'
                          '  <li>Length of Cistern ($L_c$):\n'
                          '    $$L_c = 5(y_2 - y_1) = 5(0.938 - 0.151) = 5 \\times 0.787 = 3.94\\text{ m} \\approx '
                          '4.0\\text{ m}$$\n'
                          '    $$\\text{Or empirically: } L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} = '
                          '7.25\\text{ m} \\implies \\text{Adopt conservative } L_c = 6.0\\text{ m}$$</li>\n'
                          '  <li>Cistern depression below d/s bed $x = 0.25\\text{ m}$:\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.25 = 285.75\\text{ '
                          'm}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q3_b',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (b) [OR]',
    'qno': 'Q.3 (b) [OR]',
    'question': 'Design an **Unflumed Non-Metered Straight Glacis Type Fall**:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Crest Length, Crest Level, and Glacis Slope Profile.\n'
                '2. Cistern Dimensions (length, depression depth, cistern bed level).\n'
                '3. Energy dissipation arrangement using data of Q.3 (a) for canal discharge $Q = 20\\text{ '
                'm}^3/\\text{s}$.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters & Crest Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $20\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed width ($B$) = '
                '$23\\text{ m}$</li>\n'
                '  <li>Full Supply Depth ($y$) = $1.6\\text{ m}$; Bed Level: U/S = $287.30\\text{ m}$, D/S = '
                '$286.00\\text{ m}$</li>\n'
                '  <li>Since the fall is <strong>unflumed</strong>, crest length equals channel bed width:\n'
                '    $$L = B = 23.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity over crest:\n'
                '    $$q = \\frac{Q}{L} = \\frac{20}{23} = 0.870\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$): For a broad-crested weir with straight glacis ($Q = 1.705 L H^{3/2}$):\n'
                '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{0.870}{1.705}\\right)^{2/3} = '
                '(0.510)^{2/3} = 0.638\\text{ m} \\approx 0.64\\text{ m}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.64 = 288.26\\text{ m}$$</li>\n'
                '  <li>Height of crest above u/s bed ($h_c$):\n'
                '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 288.26 - 287.30 = 0.96\\text{ m}$$</li>\n'
                '  <li>Crest Width ($B_c$):\n'
                '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(0.64 + 0.96) = \\frac{2}{3}(1.60) = 1.07\\text{ m} '
                '\\approx 1.10\\text{ m}$$</li>\n'
                '  <li>Downstream Glacis: Provide straight slope of $2.5\\text{H}:1\\text{V}$ connecting crest to '
                'cistern floor.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Cistern Sizing & Hydraulic Jump Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total energy line at jump foot ($E_0$):\n'
                '    $$E_0 = H_L + H = 1.30 + 0.64 = 1.94\\text{ m}$$</li>\n'
                '  <li>Velocity of supercritical flow at foot of glacis (with trial $y_1 \\approx 0.25\\text{ m}$):\n'
                '    $$V_1 = \\sqrt{2g(E_0 - y_1)} = \\sqrt{2 \\times 9.81 \\times (1.94 - 0.25)} = \\sqrt{33.16} '
                '\\approx 5.76\\text{ m/s}$$</li>\n'
                '  <li>Pre-jump depth ($y_1$):\n'
                '    $$y_1 = \\frac{q}{V_1} = \\frac{0.870}{5.76} = 0.151\\text{ m}$$</li>\n'
                '  <li>Froude number ($Fr_1$):\n'
                '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{5.76}{\\sqrt{9.81 \\times 0.151}} = '
                '\\frac{5.76}{1.217} = 4.73$$</li>\n'
                "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = \\frac{0.151}{2}\\left(\\sqrt{1 + '
                '8(4.73)^2} - 1\\right) = 0.0755 \\times (13.42 - 1) = 0.938\\text{ m}$$</li>\n'
                '  <li>Length of Cistern ($L_c$):\n'
                '    $$L_c = 5(y_2 - y_1) = 5(0.938 - 0.151) = 5 \\times 0.787 = 3.94\\text{ m} \\approx 4.0\\text{ '
                'm}$$\n'
                '    $$\\text{Or empirically: } L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} = 7.25\\text{ '
                'm} \\implies \\text{Adopt conservative } L_c = 6.0\\text{ m}$$</li>\n'
                '  <li>Cistern depression below d/s bed $x = 0.25\\text{ m}$:\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.25 = 285.75\\text{ '
                'm}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Set unflumed crest length L = 23 m and q = 0.870 cumecs/m.',
                         'Compute head over crest H = 0.64 m and Crest Level = 288.26 m (crest height = 0.96 m).',
                         'Size crest width Bc = 1.10 m with 2.5:1 straight d/s glacis.',
                         'Calculate pre-jump depth y1 = 0.151 m, Fr1 = 4.73, and sequent depth y2 = 0.938 m.',
                         'Determine cistern length Lc = 6.0 m and depressed bed level = 285.75 m.'],
    'topic': 'Straight Glacis Non-Metered Canal Fall Design',
    'topic_id': 'dhs_straight_glacis_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2025},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_canal_transitions_mitra_chaturvedi',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Given Geometric Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Normal bed width of canal ($B_n$) = $16.0\\text{ m}$</li>\n'
                          '  <li>Flumed throat bed width ($B_f$) = $8.0\\text{ m}$</li>\n'
                          '  <li>Length of transition ($L$) = $18.0\\text{ m}$</li>\n'
                          '  <li>Total reduction in bed width:\n'
                          '    $$\\Delta B = B_n - B_f = 16.0 - 8.0 = 8.0\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Mitra's Hyperbolic Transition Profile:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          "  <li>Mitra's governing hyperbolic equation for channel width $B_x$ at distance $x$ "
                          'measured from the <strong>flumed throat</strong> ($x = 0$ at flume throat, $x = L$ at '
                          'normal section):\n'
                          '    $$B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)}$$</li>\n'
                          '  <li>Substituting given numerical values ($B_n = 16, B_f = 8, L = 18$):\n'
                          '    $$B_x = \\frac{16 \\times 8 \\times 18}{18 \\times 16 - x(16 - 8)} = \\frac{2304}{288 - '
                          '8x} = \\frac{288}{36 - x}$$</li>\n'
                          "  <li>For contraction measured from the <strong>normal section</strong> ($x' = 0$ at normal "
                          "section, $x' = L$ at flume throat):\n"
                          "    $$B_{x'} = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_f + x'(B_n - B_f)} = \\frac{16 "
                          "\\times 8 \\times 18}{18 \\times 8 + x'(16 - 8)} = \\frac{2304}{144 + 8x'} = \\frac{288}{18 "
                          "+ x'}$$</li>\n"
                          '</ul>\n'
                          '\n'
                          '<strong>3. Calculation of Bed Width at Regular $3\\text{ m}$ Intervals ($x$ from Flumed '
                          'Throat):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Using $B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)} = '
                          '\\frac{288}{36 - x}$ at $\\Delta x = 3\\text{ m}$ intervals:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At $x = 0\\text{ m}$ (Flume throat): $B_0 = \\frac{288}{36 - 0} = '
                          '\\mathbf{8.00\\text{ m}}$</li>\n'
                          '      <li>At $x = 3\\text{ m}$: $B_3 = \\frac{288}{36 - 3} = \\frac{288}{33} = '
                          '\\mathbf{8.73\\text{ m}}$</li>\n'
                          '      <li>At $x = 6\\text{ m}$: $B_6 = \\frac{288}{36 - 6} = \\frac{288}{30} = '
                          '\\mathbf{9.60\\text{ m}}$</li>\n'
                          '      <li>At $x = 9\\text{ m}$ (Mid-point): $B_9 = \\frac{288}{36 - 9} = \\frac{288}{27} = '
                          '\\mathbf{10.67\\text{ m}}$</li>\n'
                          '      <li>At $x = 12\\text{ m}$: $B_{12} = \\frac{288}{36 - 12} = \\frac{288}{24} = '
                          '\\mathbf{12.00\\text{ m}}$</li>\n'
                          '      <li>At $x = 15\\text{ m}$: $B_{15} = \\frac{288}{36 - 15} = \\frac{288}{21} = '
                          '\\mathbf{13.71\\text{ m}}$</li>\n'
                          '      <li>At $x = 18\\text{ m}$ (Normal section): $B_{18} = \\frac{288}{36 - 18} = '
                          '\\frac{288}{18} = \\mathbf{16.00\\text{ m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Splay Angle Verification: Tangent at flumed end produces smooth streamlined '
                          'convergence without boundary layer separation.</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q3_c',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (c)',
    'qno': 'Q.3 (c)',
    'question': 'Design the Canal Fluming Transition at the site of a Cross Drainage Work:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Fluming transition bed profile and expanding / contracting side wall curves.\n'
                '2. Water surface elevation profile through the flumed contraction.\n'
                '\n'
                '**Given Transition Data:**\n'
                '- Length of Flume ($L$) = $18\\text{ m}$\n'
                '- Normal Channel Bed Width ($B_1$) = $16\\text{ m}$\n'
                '- Flumed Channel Bed Width ($B_2$) = $8\\text{ m}$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Given Geometric Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Normal bed width of canal ($B_n$) = $16.0\\text{ m}$</li>\n'
                '  <li>Flumed throat bed width ($B_f$) = $8.0\\text{ m}$</li>\n'
                '  <li>Length of transition ($L$) = $18.0\\text{ m}$</li>\n'
                '  <li>Total reduction in bed width:\n'
                '    $$\\Delta B = B_n - B_f = 16.0 - 8.0 = 8.0\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Mitra's Hyperbolic Transition Profile:</strong><br>\n"
                '<ul class="sol-list">\n'
                "  <li>Mitra's governing hyperbolic equation for channel width $B_x$ at distance $x$ measured from the "
                '<strong>flumed throat</strong> ($x = 0$ at flume throat, $x = L$ at normal section):\n'
                '    $$B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)}$$</li>\n'
                '  <li>Substituting given numerical values ($B_n = 16, B_f = 8, L = 18$):\n'
                '    $$B_x = \\frac{16 \\times 8 \\times 18}{18 \\times 16 - x(16 - 8)} = \\frac{2304}{288 - 8x} = '
                '\\frac{288}{36 - x}$$</li>\n'
                "  <li>For contraction measured from the <strong>normal section</strong> ($x' = 0$ at normal section, "
                "$x' = L$ at flume throat):\n"
                "    $$B_{x'} = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_f + x'(B_n - B_f)} = \\frac{16 \\times 8 "
                "\\times 18}{18 \\times 8 + x'(16 - 8)} = \\frac{2304}{144 + 8x'} = \\frac{288}{18 + x'}$$</li>\n"
                '</ul>\n'
                '\n'
                '<strong>3. Calculation of Bed Width at Regular $3\\text{ m}$ Intervals ($x$ from Flumed '
                'Throat):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Using $B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)} = \\frac{288}{36 - '
                'x}$ at $\\Delta x = 3\\text{ m}$ intervals:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At $x = 0\\text{ m}$ (Flume throat): $B_0 = \\frac{288}{36 - 0} = \\mathbf{8.00\\text{ '
                'm}}$</li>\n'
                '      <li>At $x = 3\\text{ m}$: $B_3 = \\frac{288}{36 - 3} = \\frac{288}{33} = \\mathbf{8.73\\text{ '
                'm}}$</li>\n'
                '      <li>At $x = 6\\text{ m}$: $B_6 = \\frac{288}{36 - 6} = \\frac{288}{30} = \\mathbf{9.60\\text{ '
                'm}}$</li>\n'
                '      <li>At $x = 9\\text{ m}$ (Mid-point): $B_9 = \\frac{288}{36 - 9} = \\frac{288}{27} = '
                '\\mathbf{10.67\\text{ m}}$</li>\n'
                '      <li>At $x = 12\\text{ m}$: $B_{12} = \\frac{288}{36 - 12} = \\frac{288}{24} = '
                '\\mathbf{12.00\\text{ m}}$</li>\n'
                '      <li>At $x = 15\\text{ m}$: $B_{15} = \\frac{288}{36 - 15} = \\frac{288}{21} = '
                '\\mathbf{13.71\\text{ m}}$</li>\n'
                '      <li>At $x = 18\\text{ m}$ (Normal section): $B_{18} = \\frac{288}{36 - 18} = \\frac{288}{18} = '
                '\\mathbf{16.00\\text{ m}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Splay Angle Verification: Tangent at flumed end produces smooth streamlined convergence without '
                'boundary layer separation.</li>\n'
                '</ul>',
    'solution_points': [ 'State given transition parameters: Bn = 16 m, Bf = 8 m, L = 18 m.',
                         "Write Mitra's governing hyperbolic equation: Bx = (Bn * Bf * L) / [L * Bn - x(Bn - Bf)].",
                         'Compute bed widths at 3 m intervals across the 18 m flume length.',
                         'Tabulate profile coordinates ensuring smooth streamlined boundaries without eddy '
                         'separation.'],
    'topic': "Canal Fluming & Transitions: Mitra's & Chaturvedi's Methods",
    'topic_id': 'dhs_canal_transitions_mitra_chaturvedi',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_energy_dissipaters_types',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Definition & Engineering Significance:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Definition:</strong> An energy dissipater is a hydraulic structure '
                          'constructed at the foot of a spillway, weir, or sluice to destroy the high kinetic energy '
                          'of high-velocity plunging water before discharging it into the natural river bed '
                          'downstream.</li>\n'
                          '  <li><strong>Significance:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Scour Prevention:</em> Prevents catastrophic undermining and deep downstream '
                          'scour holes that could cause foundation slip of the dam toe.</li>\n'
                          '      <li><em>Flow Stabilization:</em> Converts turbulent supercritical flow ($Fr > 1$) '
                          'into tranquil subcritical flow ($Fr < 1$).</li>\n'
                          '      <li><em>Wave Dampening:</em> Reduces surging waves that erode downstream river banks '
                          'and flood surrounding land.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Classification of Energy Dissipaters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Hydraulic Jump Type (Stilling Basins):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Dissipates kinetic energy through internal fluid turbulence in a forced hydraulic '
                          'jump.</li>\n'
                          '      <li><em>IS 4997 Types:</em>\n'
                          '        <br>&bull; Type I: Horizontal apron for low Froude numbers ($Fr = '
                          '2.5\\text{--}4.5$).\n'
                          '        <br>&bull; Type II: Basin with chute blocks, dentated end sill, and baffle piers '
                          '($Fr > 4.5$, high velocity $> 15\\text{ m/s}$).\n'
                          '        <br>&bull; Type III: Shorter basin with chute blocks, small baffle piers, and solid '
                          'end sill ($Fr > 4.5$, moderate velocity $< 15\\text{ m/s}$).\n'
                          '        <br>&bull; Type IV: Basin for oscillating jump ($Fr = 2.5\\text{--}4.5$) with '
                          'oversized chute blocks.\n'
                          '      </li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>2. Trajectory Bucket Type:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Ski-Jump Bucket:</em> Throws high-velocity sheet upward into an air '
                          'trajectory; plunging jet lands far downstream in a pre-excavated plunge pool (requires '
                          'sound, erodible-resistant bedrock).</li>\n'
                          '      <li><em>Roller / Slotted Roller Bucket:</em> Creates two rolling cylindrical vortices '
                          '(surface and ground rollers) when tailwater depth is high.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>3. Impact Type Basins:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Directs jet onto vertical hanging baffle walls inside a baffled apron structure '
                          '(used for small canal discharges).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2025_q4_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (a)',
    'qno': 'Q.4 (a)',
    'question': 'What is an Energy Dissipating device in hydraulic structures?\n'
                '\n'
                '**Key Concepts to Explain:**\n'
                '1. Hydraulic significance and energy destruction mechanism below spillways.\n'
                '2. Comprehensive classification of energy dissipators:\n'
                '   - Hydraulic jump stilling basins (USBR Type I to IV)\n'
                '   - Roller buckets (Solid and slotted)\n'
                '   - Trajectory / Ski-jump flip buckets',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Definition & Engineering Significance:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Definition:</strong> An energy dissipater is a hydraulic structure constructed at the '
                'foot of a spillway, weir, or sluice to destroy the high kinetic energy of high-velocity plunging '
                'water before discharging it into the natural river bed downstream.</li>\n'
                '  <li><strong>Significance:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Scour Prevention:</em> Prevents catastrophic undermining and deep downstream scour '
                'holes that could cause foundation slip of the dam toe.</li>\n'
                '      <li><em>Flow Stabilization:</em> Converts turbulent supercritical flow ($Fr > 1$) into tranquil '
                'subcritical flow ($Fr < 1$).</li>\n'
                '      <li><em>Wave Dampening:</em> Reduces surging waves that erode downstream river banks and flood '
                'surrounding land.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Classification of Energy Dissipaters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Hydraulic Jump Type (Stilling Basins):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Dissipates kinetic energy through internal fluid turbulence in a forced hydraulic '
                'jump.</li>\n'
                '      <li><em>IS 4997 Types:</em>\n'
                '        <br>&bull; Type I: Horizontal apron for low Froude numbers ($Fr = 2.5\\text{--}4.5$).\n'
                '        <br>&bull; Type II: Basin with chute blocks, dentated end sill, and baffle piers ($Fr > 4.5$, '
                'high velocity $> 15\\text{ m/s}$).\n'
                '        <br>&bull; Type III: Shorter basin with chute blocks, small baffle piers, and solid end sill '
                '($Fr > 4.5$, moderate velocity $< 15\\text{ m/s}$).\n'
                '        <br>&bull; Type IV: Basin for oscillating jump ($Fr = 2.5\\text{--}4.5$) with oversized chute '
                'blocks.\n'
                '      </li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>2. Trajectory Bucket Type:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Ski-Jump Bucket:</em> Throws high-velocity sheet upward into an air trajectory; '
                'plunging jet lands far downstream in a pre-excavated plunge pool (requires sound, erodible-resistant '
                'bedrock).</li>\n'
                '      <li><em>Roller / Slotted Roller Bucket:</em> Creates two rolling cylindrical vortices (surface '
                'and ground rollers) when tailwater depth is high.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>3. Impact Type Basins:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Directs jet onto vertical hanging baffle walls inside a baffled apron structure (used for '
                'small canal discharges).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Define energy dissipating device: hydraulic structure destroying kinetic energy at spillway '
                         'toe.',
                         'Explain significance: scour prevention at toe, supercritical to subcritical conversion, wave '
                         'suppression.',
                         'Classify Hydraulic Jump Type: IS 4997 Type I, II, III, IV stilling basins with chute/baffle '
                         'blocks.',
                         'Classify Trajectory Bucket Type: Ski-jump (sound rock) vs Roller bucket (deep tailwater), '
                         'plus impact baffle basins.'],
    'topic': 'Energy Dissipating Devices: Classification & Comparison',
    'topic_id': 'dhs_energy_dissipaters_types',
    'type': 'Theory',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_ogee_spillway_downstream_profile',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Effective Crest Length Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Number of spans ($n$) = $5$; Clear span length ($L_{span}$) = $14.0\\text{ m}$</li>\n'
                          '  <li>Total clear crest length:\n'
                          '    $$L_{total} = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                          '  <li>Design Head ($H_d$) = $17.0\\text{ m}$; Number of intermediate piers:\n'
                          '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                          '  <li>Pier contraction coefficient for Type-III rounded nose pier ($K_p$) = $0.01$ (IS: '
                          '6934-1973); Abutment contraction coefficient ($K_a$) = $0.10$</li>\n'
                          '  <li>Effective crest length by Francis formula:\n'
                          '    $$L_e = L_{total} - 2(N K_p + K_a) H_d = 70.0 - 2(4 \\times 0.01 + 0.10) \\times '
                          '17.0$$\n'
                          '    $$L_e = 70.0 - 2(0.04 + 0.10) \\times 17.0 = 70.0 - 2(0.14) \\times 17.0 = 70.0 - 4.76 '
                          '= 65.24\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Downstream WES Profile Equation (IS: 6934-1973):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>For a vertical upstream face and design head $H_d = 17.0\\text{ m}$, the standard '
                          'downstream profile equation is:\n'
                          '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                          'H_d^{0.85}}$$</li>\n'
                          '  <li>Calculate parameter $K_d = 2.0 \\cdot H_d^{0.85}$:\n'
                          '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (17.0)^{0.85} = 2.0 \\times 11.127 = '
                          '22.254$$</li>\n'
                          '  <li>Profile equation for $y$ in terms of $x$:\n'
                          '    $$y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{22.254}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Tangent Point ($P_t$) with Downstream Slope '
                          '($0.8\\text{H}:1\\text{V}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Downstream glacis slope ($m = 0.8$):\n'
                          '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                          '  <li>Differentiating the profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                          '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                          'x_t^{0.85}}{22.254} = 1.25$$</li>\n'
                          '  <li>Solving for tangent point horizontal coordinate $x_t$:\n'
                          '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.25 \\times '
                          '22.254}{1.85} = \\frac{27.818}{1.85} = 15.037$$\n'
                          '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (15.037)^{1.1765} \\approx 24.38\\text{ m}$$</li>\n'
                          '  <li>Vertical coordinate of tangent point $y_t$:\n'
                          '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.38)^{1.85}}{22.254} = '
                          '\\frac{366.57}{22.254} \\approx 16.47\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Profile Coordinates Table ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                          '\\frac{x^{1.85}}{22.254}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $x = 0\\text{ m}$ (Crest): $y = \\frac{0^{1.85}}{22.254} = 0.00\\text{ m}$</li>\n'
                          '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.254} = \\frac{19.64}{22.254} = '
                          '0.88\\text{ m}$</li>\n'
                          '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.254} = \\frac{70.79}{22.254} = '
                          '3.18\\text{ m}$</li>\n'
                          '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.254} = \\frac{150.15}{22.254} = '
                          '6.75\\text{ m}$</li>\n'
                          '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.254} = \\frac{255.27}{22.254} = '
                          '11.47\\text{ m}$</li>\n'
                          '  <li>At $x = 24.38\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.38)^{1.85}}{22.254} '
                          '= 16.47\\text{ m}$; beyond $P_t$, the boundary transitions to a straight slope of '
                          '$0.8\\text{H}:1\\text{V}$.</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q4_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (b)',
    'qno': 'Q.4 (b)',
    'question': 'Design the downstream profile of an **Ogee Spillway** (USBR / WES Standard):\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Establish downstream profile coordinates equation ($x^{1.85} = 2 H_d^{0.85} y$).\n'
                '2. Determine trajectory tangent point meeting the $0.8\\text{H} : 1\\text{V}$ glacis.\n'
                '\n'
                '**Given Spillway Data:**\n'
                '- Design Discharge: $Q = 10{,}000\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- Design Head: $H_d = 17.00\\text{ m}$\n'
                '- Number of Spans = $5$ | Clear Span Width = $14.00\\text{ m}$ each\n'
                '- Downstream Spillway Glacis Slope: $0.8\\text{H} : 1\\text{V}$\n'
                '- Pier Thickness = $3.00\\text{ m}$ (Type-III pier as per IS: 6934-1973)',
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Effective Crest Length Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Number of spans ($n$) = $5$; Clear span length ($L_{span}$) = $14.0\\text{ m}$</li>\n'
                '  <li>Total clear crest length:\n'
                '    $$L_{total} = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                '  <li>Design Head ($H_d$) = $17.0\\text{ m}$; Number of intermediate piers:\n'
                '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                '  <li>Pier contraction coefficient for Type-III rounded nose pier ($K_p$) = $0.01$ (IS: 6934-1973); '
                'Abutment contraction coefficient ($K_a$) = $0.10$</li>\n'
                '  <li>Effective crest length by Francis formula:\n'
                '    $$L_e = L_{total} - 2(N K_p + K_a) H_d = 70.0 - 2(4 \\times 0.01 + 0.10) \\times 17.0$$\n'
                '    $$L_e = 70.0 - 2(0.04 + 0.10) \\times 17.0 = 70.0 - 2(0.14) \\times 17.0 = 70.0 - 4.76 = '
                '65.24\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Downstream WES Profile Equation (IS: 6934-1973):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>For a vertical upstream face and design head $H_d = 17.0\\text{ m}$, the standard downstream '
                'profile equation is:\n'
                '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                'H_d^{0.85}}$$</li>\n'
                '  <li>Calculate parameter $K_d = 2.0 \\cdot H_d^{0.85}$:\n'
                '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (17.0)^{0.85} = 2.0 \\times 11.127 = 22.254$$</li>\n'
                '  <li>Profile equation for $y$ in terms of $x$:\n'
                '    $$y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{22.254}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Tangent Point ($P_t$) with Downstream Slope ($0.8\\text{H}:1\\text{V}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Downstream glacis slope ($m = 0.8$):\n'
                '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                '  <li>Differentiating the profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                'x_t^{0.85}}{22.254} = 1.25$$</li>\n'
                '  <li>Solving for tangent point horizontal coordinate $x_t$:\n'
                '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.25 \\times 22.254}{1.85} = '
                '\\frac{27.818}{1.85} = 15.037$$\n'
                '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (15.037)^{1.1765} \\approx 24.38\\text{ m}$$</li>\n'
                '  <li>Vertical coordinate of tangent point $y_t$:\n'
                '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.38)^{1.85}}{22.254} = '
                '\\frac{366.57}{22.254} \\approx 16.47\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Profile Coordinates Table ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                '\\frac{x^{1.85}}{22.254}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $x = 0\\text{ m}$ (Crest): $y = \\frac{0^{1.85}}{22.254} = 0.00\\text{ m}$</li>\n'
                '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.254} = \\frac{19.64}{22.254} = 0.88\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.254} = \\frac{70.79}{22.254} = 3.18\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.254} = \\frac{150.15}{22.254} = 6.75\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.254} = \\frac{255.27}{22.254} = 11.47\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 24.38\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.38)^{1.85}}{22.254} = '
                '16.47\\text{ m}$; beyond $P_t$, the boundary transitions to a straight slope of '
                '$0.8\\text{H}:1\\text{V}$.</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate effective length Le = 70.0 - 2(4*0.01 + 0.10)*17 = 65.24 m.',
                         'Write WES downstream profile equation x^1.85 = 2.0 * Hd^0.85 * y = 22.254 * y.',
                         'Equate dy/dx = 1/0.8 = 1.25 to find tangent point xt = 24.38 m and yt = 16.47 m.',
                         'Tabulate profile coordinates at 5 m intervals from crest to tangent point.'],
    'topic': 'Ogee Spillway Downstream Profile Design',
    'topic_id': 'dhs_ogee_spillway_downstream_profile',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2025},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_siphon_spillway',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Concepts of Priming & Depriming:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Priming:</strong> The transient process by which atmospheric air trapped '
                          'inside the upper siphon conduit is evacuated by the flow of water, establishing continuous '
                          'full-bore closed conduit suction flow under negative pressure.</li>\n'
                          '  <li><strong>Depriming:</strong> The process of halting siphonic action when the reservoir '
                          'drops back to Full Reservoir Level (FRL). Air enters through the air vent/inlet at the '
                          'crown, breaking the internal vacuum and transitioning the conduit back to atmospheric '
                          'gravity weir flow.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Two Early Priming Devices:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Baby Siphon (Auxiliary Siphon):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>A small secondary siphon built into the crown of the main siphon unit with a '
                          'lower crest and smaller throat area.</li>\n'
                          '      <li><em>Working:</em> Priming of the small auxiliary siphon occurs rapidly at a very '
                          'low rise in water level ($5\\text{--}10\\text{ cm}$). The high-velocity jet discharged by '
                          'the baby siphon creates strong air suction and aspiration in the main barrel, rapidly '
                          'exhausting air and priming the main siphon unit with minimal reservoir rise.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>2. Priming Weir / Joggle (Deflector Device):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>A small deflector lip or step placed on the downstream face of the siphon conduit '
                          'near the throat.</li>\n'
                          '      <li><em>Working:</em> Initial low overflow water is deflected across the barrel to '
                          'strike the opposite lower leg of the conduit, creating a complete water curtain. This water '
                          'curtain encloses and entrains the air pocket, sweeping air bubbles downstream and creating '
                          'the vacuum necessary for rapid early priming.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2025_q4_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (c) [OR]',
    'qno': 'Q.4 (c) [OR]',
    'question': 'Priming and Depriming in Syphon Spillways:\n'
                '\n'
                '**Key Points to Explain:**\n'
                '1. Mechanics of Priming (automatic air evacuation) and Depriming (air venting).\n'
                '2. Working principles of two Early Priming Devices with neat explanatory sketches:\n'
                '   - Baby Siphon / Auxiliary Siphon\n'
                '   - Air Vent Pipe / Joggle arrangement / Priming Chute',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Concepts of Priming & Depriming:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Priming:</strong> The transient process by which atmospheric air trapped inside the '
                'upper siphon conduit is evacuated by the flow of water, establishing continuous full-bore closed '
                'conduit suction flow under negative pressure.</li>\n'
                '  <li><strong>Depriming:</strong> The process of halting siphonic action when the reservoir drops '
                'back to Full Reservoir Level (FRL). Air enters through the air vent/inlet at the crown, breaking the '
                'internal vacuum and transitioning the conduit back to atmospheric gravity weir flow.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Two Early Priming Devices:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Baby Siphon (Auxiliary Siphon):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>A small secondary siphon built into the crown of the main siphon unit with a lower crest '
                'and smaller throat area.</li>\n'
                '      <li><em>Working:</em> Priming of the small auxiliary siphon occurs rapidly at a very low rise '
                'in water level ($5\\text{--}10\\text{ cm}$). The high-velocity jet discharged by the baby siphon '
                'creates strong air suction and aspiration in the main barrel, rapidly exhausting air and priming the '
                'main siphon unit with minimal reservoir rise.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>2. Priming Weir / Joggle (Deflector Device):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>A small deflector lip or step placed on the downstream face of the siphon conduit near the '
                'throat.</li>\n'
                '      <li><em>Working:</em> Initial low overflow water is deflected across the barrel to strike the '
                'opposite lower leg of the conduit, creating a complete water curtain. This water curtain encloses and '
                'entrains the air pocket, sweeping air bubbles downstream and creating the vacuum necessary for rapid '
                'early priming.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Define priming: evacuation of air to initiate full-bore negative pressure pipe flow.',
                         'Define depriming: admission of air through crown vents to break vacuum at FRL.',
                         'Explain Baby Siphon: auxiliary mini-siphon accelerating vacuum creation.',
                         'Explain Priming Weir/Joggle: deflector lip forming an airtight falling water curtain.'],
    'topic': 'Siphon Spillway Operating Principle & Discharge Derivation',
    'topic_id': 'dhs_siphon_spillway',
    'type': 'Theory / Descriptive',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_earthquake_pressure',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': "<strong>1. Governing Formula (Zanger's Theory / IS: 1893):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Maximum water depth ($H$):\n'
                          '    $$H = \\text{Height of Dam} - \\text{Freeboard} = 80 - 2 = 78\\text{ m}$$</li>\n'
                          '  <li>Depth of joint below maximum water surface ($y$) = $40.0\\text{ m}$</li>\n'
                          '  <li>Horizontal seismic acceleration coefficient ($\\alpha_h$) = $0.12$; Unit weight of '
                          'water ($\\gamma_w$) = $9.81\\text{ kN/m}^3$</li>\n'
                          '  <li>Upstream slope angle $\\theta$ from vertical (slope $m = 0.1$):\n'
                          '    $$\\theta = \\tan^{-1}(m) = \\tan^{-1}(0.1) \\approx 5.71^\\circ$$</li>\n'
                          '  <li>Maximum pressure coefficient $C_m$ for sloping face:\n'
                          '    $$C_m = 0.735 \\left(1 - \\frac{\\theta^\\circ}{90^\\circ}\\right) = 0.735 \\left(1 - '
                          '\\frac{5.71}{90}\\right) = 0.735 \\times 0.9365 = 0.688$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Hydrodynamic Pressure Intensity at Joint ($y = 40\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Relative depth ratio:\n'
                          '    $$\\frac{y}{H} = \\frac{40}{78} = 0.5128$$</li>\n'
                          "  <li>Zanger's pressure distribution coefficient $C$:\n"
                          '    $$C = \\frac{C_m}{2}\\left[\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) + '
                          '\\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)}\\right]$$\n'
                          '    $$\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) = 0.5128 \\times (2 - 0.5128) = 0.5128 '
                          '\\times 1.4872 = 0.7626, \\quad \\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)} = '
                          '\\sqrt{0.7626} = 0.8733$$\n'
                          '    $$C = \\frac{0.688}{2} [0.7626 + 0.8733] = 0.344 \\times 1.6359 = 0.5627$$</li>\n'
                          '  <li><strong>Hydrodynamic Pressure Intensity ($p_e$):</strong>\n'
                          '    $$p_e = C \\cdot \\alpha_h \\cdot \\gamma_w H = 0.5627 \\times 0.12 \\times 9.81 '
                          '\\times 78 = \\mathbf{51.67\\text{ kN/m}^2\\text{ (kPa)}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Total Hydrodynamic Force above Joint ($y = 40\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Using parabolic pressure integration above depth $y = 40\\text{ m}$:\n'
                          '    $$P_{ey} = 0.726 \\cdot p_e \\cdot y = 0.726 \\times 51.67 \\times 40 = '
                          '\\mathbf{1500.5\\text{ kN per meter length}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Moment of Hydrodynamic Force at the Joint:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Height of resultant hydrodynamic force above the joint ($\\bar{y}$):\n'
                          '    $$\\bar{y} = 0.412 \\cdot y = 0.412 \\times 40 = 16.48\\text{ m}$$</li>\n'
                          '  <li><strong>Moment at the joint ($M_e$):</strong>\n'
                          '    $$M_e = P_{ey} \\times \\bar{y} = 1500.5 \\times 16.48 = \\mathbf{24728.2\\text{ '
                          'kN}\\cdot\\text{m per meter length}}$$</li>\n'
                          "  <li>Alternatively by Zanger's direct moment formula:\n"
                          '    $$M_e = 0.299 \\cdot p_e \\cdot y^2 = 0.299 \\times 51.67 \\times (40)^2 = 0.299 '
                          '\\times 51.67 \\times 1600 = \\mathbf{24719\\text{ kN}\\cdot\\text{m/m}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q5_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Determine the Hydrodynamic Earthquake Pressure effects on a concrete gravity dam:\n'
                '\n'
                '**Calculate:**\n'
                '1. Hydrodynamic pressure intensity ($p_e$) at the joint.\n'
                '2. Hydrodynamic shear force ($P_e$) acting above the joint.\n'
                '3. Hydrodynamic overturning moment ($M_e$) at a joint situated $40\\text{ m}$ below maximum water '
                'surface.\n'
                '\n'
                '**Given Dam & Seismic Data:**\n'
                '- Dam Height: $80\\text{ m}$ | Freeboard: $2\\text{ m}$ (Maximum water depth $H = 78\\text{ m}$)\n'
                '- Upstream Face Slope: $0.1\\text{H} : 1\\text{V}$\n'
                '- Horizontal Seismic Coefficient: $\\alpha_h = 0.12$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': "<strong>1. Governing Formula (Zanger's Theory / IS: 1893):</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Maximum water depth ($H$):\n'
                '    $$H = \\text{Height of Dam} - \\text{Freeboard} = 80 - 2 = 78\\text{ m}$$</li>\n'
                '  <li>Depth of joint below maximum water surface ($y$) = $40.0\\text{ m}$</li>\n'
                '  <li>Horizontal seismic acceleration coefficient ($\\alpha_h$) = $0.12$; Unit weight of water '
                '($\\gamma_w$) = $9.81\\text{ kN/m}^3$</li>\n'
                '  <li>Upstream slope angle $\\theta$ from vertical (slope $m = 0.1$):\n'
                '    $$\\theta = \\tan^{-1}(m) = \\tan^{-1}(0.1) \\approx 5.71^\\circ$$</li>\n'
                '  <li>Maximum pressure coefficient $C_m$ for sloping face:\n'
                '    $$C_m = 0.735 \\left(1 - \\frac{\\theta^\\circ}{90^\\circ}\\right) = 0.735 \\left(1 - '
                '\\frac{5.71}{90}\\right) = 0.735 \\times 0.9365 = 0.688$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Hydrodynamic Pressure Intensity at Joint ($y = 40\\text{ m}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Relative depth ratio:\n'
                '    $$\\frac{y}{H} = \\frac{40}{78} = 0.5128$$</li>\n'
                "  <li>Zanger's pressure distribution coefficient $C$:\n"
                '    $$C = \\frac{C_m}{2}\\left[\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) + '
                '\\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)}\\right]$$\n'
                '    $$\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) = 0.5128 \\times (2 - 0.5128) = 0.5128 \\times '
                '1.4872 = 0.7626, \\quad \\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)} = \\sqrt{0.7626} = '
                '0.8733$$\n'
                '    $$C = \\frac{0.688}{2} [0.7626 + 0.8733] = 0.344 \\times 1.6359 = 0.5627$$</li>\n'
                '  <li><strong>Hydrodynamic Pressure Intensity ($p_e$):</strong>\n'
                '    $$p_e = C \\cdot \\alpha_h \\cdot \\gamma_w H = 0.5627 \\times 0.12 \\times 9.81 \\times 78 = '
                '\\mathbf{51.67\\text{ kN/m}^2\\text{ (kPa)}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Total Hydrodynamic Force above Joint ($y = 40\\text{ m}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Using parabolic pressure integration above depth $y = 40\\text{ m}$:\n'
                '    $$P_{ey} = 0.726 \\cdot p_e \\cdot y = 0.726 \\times 51.67 \\times 40 = \\mathbf{1500.5\\text{ kN '
                'per meter length}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Moment of Hydrodynamic Force at the Joint:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Height of resultant hydrodynamic force above the joint ($\\bar{y}$):\n'
                '    $$\\bar{y} = 0.412 \\cdot y = 0.412 \\times 40 = 16.48\\text{ m}$$</li>\n'
                '  <li><strong>Moment at the joint ($M_e$):</strong>\n'
                '    $$M_e = P_{ey} \\times \\bar{y} = 1500.5 \\times 16.48 = \\mathbf{24728.2\\text{ '
                'kN}\\cdot\\text{m per meter length}}$$</li>\n'
                "  <li>Alternatively by Zanger's direct moment formula:\n"
                '    $$M_e = 0.299 \\cdot p_e \\cdot y^2 = 0.299 \\times 51.67 \\times (40)^2 = 0.299 \\times 51.67 '
                '\\times 1600 = \\mathbf{24719\\text{ kN}\\cdot\\text{m/m}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute maximum water depth H = 80 - 2 = 78 m and Cm = 0.688 for u/s slope 0.1:1.',
                         'Determine depth ratio y/H = 40/78 = 0.5128 and Zanger coefficient C = 0.5627.',
                         'Calculate hydrodynamic pressure intensity pe = 51.67 kPa at 40 m depth.',
                         'Compute total hydrodynamic force above joint Pey = 1500.5 kN/m.',
                         'Compute overturning moment at joint Me = 24728 kN*m/m.'],
    'topic': 'Hydrodynamic Earthquake Pressure on Gravity Dam',
    'topic_id': 'dhs_gravity_dam_earthquake_pressure',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2025},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_gravity_dam_elementary_profile',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The elementary profile of a gravity dam is a theoretical right-angled triangular '
                          'cross-section having zero top width at the water surface, a vertical upstream face, and a '
                          'downstream slope with base width $B$.</li>\n'
                          '  <li>It is subjected only to three primary loads: self-weight ($W$), full hydrostatic '
                          'water pressure ($P$), and triangular uplift pressure ($U$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Derivation of Base Width:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Condition 1: No Tension Criterion (Middle Third Rule):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>For zero tension at the heel when the reservoir is full, the resultant $R$ must '
                          'pass through the outer middle third point (eccentricity $e = B/6$).</li>\n'
                          '      <li>Taking moments about the toe:\n'
                          '        $$W = \\frac{1}{2} B H \\gamma_c = \\frac{1}{2} B H S_c \\gamma_w$$\n'
                          '        $$U = \\frac{1}{2} c \\gamma_w H B \\quad (c = \\text{uplift factor})$$\n'
                          '        $$P = \\frac{1}{2} \\gamma_w H^2$$</li>\n'
                          '      <li>Distance of resultant from toe $\\bar{x} = B/3$:\n'
                          '        $$\\sum M_{toe} = W\\left(\\frac{B}{3}\\right) - U\\left(\\frac{B}{3}\\right) - '
                          'P\\left(\\frac{H}{3}\\right) = 0$$\n'
                          '        $$\\frac{1}{2} B H S_c \\gamma_w \\left(\\frac{B}{3}\\right) - \\frac{1}{2} c '
                          '\\gamma_w H B \\left(\\frac{B}{3}\\right) = \\frac{1}{2} \\gamma_w H^2 '
                          '\\left(\\frac{H}{3}\\right)$$\n'
                          '        $$B^2 (S_c - c) = H^2 \\implies \\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                          '      <li>When uplift is neglected ($c = 0$): $B = \\frac{H}{\\sqrt{S_c}}$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Condition 2: No Sliding Criterion:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>$$\\frac{\\sum H}{\\sum V} \\le \\mu \\implies \\frac{P}{W - U} \\le \\mu$$\n'
                          '        $$\\frac{\\frac{1}{2} \\gamma_w H^2}{\\frac{1}{2} B H \\gamma_w (S_c - c)} \\le '
                          '\\mu \\implies \\mathbf{B \\ge \\frac{H}{\\mu(S_c - c)}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Base Stresses:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Normal Stress at Toe ($\\sigma_t$):</strong>\n'
                          '    $$\\sigma_t = \\frac{2(W - U)}{B} = \\frac{2 \\times \\frac{1}{2} \\gamma_w H B (S_c - '
                          'c)}{B} = \\gamma_w H (S_c - c)$$</li>\n'
                          '  <li><strong>Normal Stress at Heel ($\\sigma_h$):</strong> When resultant passes through '
                          '$B/3$, $\\sigma_h = \\mathbf{0}$.</li>\n'
                          '  <li><strong>Principal Stress at Toe ($\\sigma_1$):</strong>\n'
                          '    $$\\sigma_1 = \\sigma_t \\sec^2 \\phi_d = \\gamma_w H (S_c - c)\\left(1 + '
                          '\\frac{B^2}{H^2}\\right) = \\mathbf{\\gamma_w H (S_c - c + 1)}$$</li>\n'
                          '  <li><strong>Shear Stress at Toe ($\\tau_0$):</strong>\n'
                          '    $$\\tau_0 = \\sigma_t \\tan \\phi_d = \\gamma_w H (S_c - c)\\left(\\frac{B}{H}\\right) '
                          '= \\mathbf{\\gamma_w H \\sqrt{S_c - c}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q5_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (b)',
    'qno': 'Q.5 (b)',
    'question': 'Elementary Profile of a Gravity Dam:\n'
                '\n'
                '**Derivations & Concepts:**\n'
                '1. Define the theoretical Elementary Profile and state its governing load assumptions.\n'
                '2. Derive the expression for Base Width ($B$) based on:\n'
                '   - Zero tension criterion ($B = \\frac{H}{\\sqrt{S_c - c}}$)\n'
                '   - No sliding criterion ($B \\ge \\frac{H}{\\mu (S_c - c)}$)\n'
                '3. Derive expressions for Principal and Shear stresses developed at the base.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The elementary profile of a gravity dam is a theoretical right-angled triangular cross-section '
                'having zero top width at the water surface, a vertical upstream face, and a downstream slope with '
                'base width $B$.</li>\n'
                '  <li>It is subjected only to three primary loads: self-weight ($W$), full hydrostatic water pressure '
                '($P$), and triangular uplift pressure ($U$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Derivation of Base Width:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Condition 1: No Tension Criterion (Middle Third Rule):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>For zero tension at the heel when the reservoir is full, the resultant $R$ must pass '
                'through the outer middle third point (eccentricity $e = B/6$).</li>\n'
                '      <li>Taking moments about the toe:\n'
                '        $$W = \\frac{1}{2} B H \\gamma_c = \\frac{1}{2} B H S_c \\gamma_w$$\n'
                '        $$U = \\frac{1}{2} c \\gamma_w H B \\quad (c = \\text{uplift factor})$$\n'
                '        $$P = \\frac{1}{2} \\gamma_w H^2$$</li>\n'
                '      <li>Distance of resultant from toe $\\bar{x} = B/3$:\n'
                '        $$\\sum M_{toe} = W\\left(\\frac{B}{3}\\right) - U\\left(\\frac{B}{3}\\right) - '
                'P\\left(\\frac{H}{3}\\right) = 0$$\n'
                '        $$\\frac{1}{2} B H S_c \\gamma_w \\left(\\frac{B}{3}\\right) - \\frac{1}{2} c \\gamma_w H B '
                '\\left(\\frac{B}{3}\\right) = \\frac{1}{2} \\gamma_w H^2 \\left(\\frac{H}{3}\\right)$$\n'
                '        $$B^2 (S_c - c) = H^2 \\implies \\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                '      <li>When uplift is neglected ($c = 0$): $B = \\frac{H}{\\sqrt{S_c}}$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Condition 2: No Sliding Criterion:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>$$\\frac{\\sum H}{\\sum V} \\le \\mu \\implies \\frac{P}{W - U} \\le \\mu$$\n'
                '        $$\\frac{\\frac{1}{2} \\gamma_w H^2}{\\frac{1}{2} B H \\gamma_w (S_c - c)} \\le \\mu '
                '\\implies \\mathbf{B \\ge \\frac{H}{\\mu(S_c - c)}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Base Stresses:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Normal Stress at Toe ($\\sigma_t$):</strong>\n'
                '    $$\\sigma_t = \\frac{2(W - U)}{B} = \\frac{2 \\times \\frac{1}{2} \\gamma_w H B (S_c - c)}{B} = '
                '\\gamma_w H (S_c - c)$$</li>\n'
                '  <li><strong>Normal Stress at Heel ($\\sigma_h$):</strong> When resultant passes through $B/3$, '
                '$\\sigma_h = \\mathbf{0}$.</li>\n'
                '  <li><strong>Principal Stress at Toe ($\\sigma_1$):</strong>\n'
                '    $$\\sigma_1 = \\sigma_t \\sec^2 \\phi_d = \\gamma_w H (S_c - c)\\left(1 + '
                '\\frac{B^2}{H^2}\\right) = \\mathbf{\\gamma_w H (S_c - c + 1)}$$</li>\n'
                '  <li><strong>Shear Stress at Toe ($\\tau_0$):</strong>\n'
                '    $$\\tau_0 = \\sigma_t \\tan \\phi_d = \\gamma_w H (S_c - c)\\left(\\frac{B}{H}\\right) = '
                '\\mathbf{\\gamma_w H \\sqrt{S_c - c}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Define elementary profile: theoretical right-angled triangle with vertical u/s face and zero '
                         'top width.',
                         'Derive base width for no tension: B = H / sqrt(Sc - c) using moment equilibrium at toe.',
                         'Derive base width for no sliding: B = H / [mu * (Sc - c)].',
                         'Express normal, principal, and shear stresses at toe and heel.'],
    'topic': 'Elementary Profile of Gravity Dam Derivation',
    'topic_id': 'dhs_gravity_dam_elementary_profile',
    'type': 'Derivation / Theory',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2025},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_practical_profile',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2025',
    'formatted_solution': '<strong>1. Height and Freeboard Calculations:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Base RL = $1440.00\\text{ m}$; FRL = $1470.50\\text{ m}$; Wave height ($h_w$) = '
                          '$1.10\\text{ m}$</li>\n'
                          '  <li>Operating water depth ($H_w$):\n'
                          '    $$H_w = \\text{FRL} - \\text{Base RL} = 1470.50 - 1440.00 = 30.50\\text{ m}$$</li>\n'
                          '  <li>Minimum Freeboard ($FB$):\n'
                          '    $$FB = 1.5 \\times h_w = 1.5 \\times 1.10 = 1.65\\text{ m} \\quad (\\text{Adopt '
                          'standard } FB = 2.00\\text{ m})$$</li>\n'
                          '  <li>Roadway / Dam Top RL:\n'
                          '    $$\\text{Dam Top RL} = \\text{FRL} + FB = 1470.50 + 2.00 = 1472.50\\text{ m}$$</li>\n'
                          '  <li>Total Practical Height of Dam ($H$):\n'
                          '    $$H = \\text{Dam Top RL} - \\text{Base RL} = 1472.50 - 1440.00 = 32.50\\text{ '
                          'm}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Top Roadway Width ($a$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Empirical roadway width based on total height $H = 32.5\\text{ m}$:\n'
                          '    $$a = 0.55 \\sqrt{H} + 0.2 H = 0.55 \\sqrt{32.5} + 0.2(32.5) = 0.55(5.70) + 6.5 = 3.14 '
                          '+ 6.5 = 9.64\\text{ m}$$</li>\n'
                          '  <li>Alternatively by Bligh / Creager formula:\n'
                          '    $$a \\approx 0.14 H = 0.14 \\times 32.5 = 4.55\\text{ m to } 6.0\\text{ m}$$</li>\n'
                          '  <li>Adopt practical two-lane top width: $a = 6.00\\text{ m}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Base Width Calculation & Check:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Theoretical elementary base width with full uplift ($c = 1.0, S_c = 2.4$):\n'
                          '    $$B_{elem} = \\frac{H_w}{\\sqrt{S_c - c}} = \\frac{30.50}{\\sqrt{2.4 - 1.0}} = '
                          '\\frac{30.50}{\\sqrt{1.4}} = \\frac{30.50}{1.183} = 25.78\\text{ m}$$</li>\n'
                          '  <li>Without uplift ($c = 0$):\n'
                          '    $$B_{elem,0} = \\frac{H_w}{\\sqrt{S_c}} = \\frac{30.50}{\\sqrt{2.4}} = 19.69\\text{ '
                          'm}$$</li>\n'
                          '  <li>For practical profile, provide downstream slope $m = 0.75\\text{H}:1\\text{V}$ and '
                          'small upstream batter $0.1\\text{H}:1\\text{V}$ below $1/3$ depth:\n'
                          '    $$\\text{Adopt Practical Base Width } B = 26.00\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Maximum Compressive Stress Check:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum principal stress at toe:\n'
                          '    $$\\sigma_{max} = \\gamma_w H_w (S_c - c + 1) = 9.81 \\times 30.5 \\times (2.4 - 1.0 + '
                          '1.0) = 299.2 \\times 2.4 = 718.1\\text{ kN/m}^2$$</li>\n'
                          '  <li>Check against permissible safe compressive stress ($\\sigma_{allow} = 1250\\text{ '
                          'kN/m}^2$):\n'
                          '    $$FOS_c = \\frac{\\sigma_{allow}}{\\sigma_{max}} = \\frac{1250}{718.1} = 1.74 > 1.0 '
                          '\\quad (\\sigma_{max} = 718.1\\text{ kN/m}^2 \\le \\sigma_{allow} \\implies '
                          '\\mathbf{Safe})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2025_q5_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (c) [OR]',
    'qno': 'Q.5 (c) [OR]',
    'question': 'Design the Practical Profile of a Stone Masonry Gravity Dam:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Top width ($a$), freeboard, and practical crest elevation.\n'
                '2. Base width ($B$) and face slopes for full reservoir condition.\n'
                '\n'
                '**Given Site & Material Parameters:**\n'
                '- R.L. of Base of Dam = $1440.00\\text{ m}$\n'
                '- R.L. of Full Reservoir Level (FRL) = $1470.50\\text{ m}$\n'
                '- Wave Height: $h_w = 1.10\\text{ m}$\n'
                '- Specific Gravity of Masonry: $S_c = 2.40$\n'
                '- Safe Compressive Stress of Masonry: $\\sigma_{allow} = 1250\\text{ kN/m}^2$',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Height and Freeboard Calculations:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Base RL = $1440.00\\text{ m}$; FRL = $1470.50\\text{ m}$; Wave height ($h_w$) = $1.10\\text{ '
                'm}$</li>\n'
                '  <li>Operating water depth ($H_w$):\n'
                '    $$H_w = \\text{FRL} - \\text{Base RL} = 1470.50 - 1440.00 = 30.50\\text{ m}$$</li>\n'
                '  <li>Minimum Freeboard ($FB$):\n'
                '    $$FB = 1.5 \\times h_w = 1.5 \\times 1.10 = 1.65\\text{ m} \\quad (\\text{Adopt standard } FB = '
                '2.00\\text{ m})$$</li>\n'
                '  <li>Roadway / Dam Top RL:\n'
                '    $$\\text{Dam Top RL} = \\text{FRL} + FB = 1470.50 + 2.00 = 1472.50\\text{ m}$$</li>\n'
                '  <li>Total Practical Height of Dam ($H$):\n'
                '    $$H = \\text{Dam Top RL} - \\text{Base RL} = 1472.50 - 1440.00 = 32.50\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Top Roadway Width ($a$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Empirical roadway width based on total height $H = 32.5\\text{ m}$:\n'
                '    $$a = 0.55 \\sqrt{H} + 0.2 H = 0.55 \\sqrt{32.5} + 0.2(32.5) = 0.55(5.70) + 6.5 = 3.14 + 6.5 = '
                '9.64\\text{ m}$$</li>\n'
                '  <li>Alternatively by Bligh / Creager formula:\n'
                '    $$a \\approx 0.14 H = 0.14 \\times 32.5 = 4.55\\text{ m to } 6.0\\text{ m}$$</li>\n'
                '  <li>Adopt practical two-lane top width: $a = 6.00\\text{ m}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Base Width Calculation & Check:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Theoretical elementary base width with full uplift ($c = 1.0, S_c = 2.4$):\n'
                '    $$B_{elem} = \\frac{H_w}{\\sqrt{S_c - c}} = \\frac{30.50}{\\sqrt{2.4 - 1.0}} = '
                '\\frac{30.50}{\\sqrt{1.4}} = \\frac{30.50}{1.183} = 25.78\\text{ m}$$</li>\n'
                '  <li>Without uplift ($c = 0$):\n'
                '    $$B_{elem,0} = \\frac{H_w}{\\sqrt{S_c}} = \\frac{30.50}{\\sqrt{2.4}} = 19.69\\text{ m}$$</li>\n'
                '  <li>For practical profile, provide downstream slope $m = 0.75\\text{H}:1\\text{V}$ and small '
                'upstream batter $0.1\\text{H}:1\\text{V}$ below $1/3$ depth:\n'
                '    $$\\text{Adopt Practical Base Width } B = 26.00\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Maximum Compressive Stress Check:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum principal stress at toe:\n'
                '    $$\\sigma_{max} = \\gamma_w H_w (S_c - c + 1) = 9.81 \\times 30.5 \\times (2.4 - 1.0 + 1.0) = '
                '299.2 \\times 2.4 = 718.1\\text{ kN/m}^2$$</li>\n'
                '  <li>Check against permissible safe compressive stress ($\\sigma_{allow} = 1250\\text{ kN/m}^2$):\n'
                '    $$FOS_c = \\frac{\\sigma_{allow}}{\\sigma_{max}} = \\frac{1250}{718.1} = 1.74 > 1.0 \\quad '
                '(\\sigma_{max} = 718.1\\text{ kN/m}^2 \\le \\sigma_{allow} \\implies \\mathbf{Safe})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute water depth Hw = 30.5 m and freeboard FB = 1.5 * hw = 1.65 m (adopt 2.0 m).',
                         'Determine total height H = 32.5 m and top width a = 6.0 m.',
                         'Calculate base width B = Hw / sqrt(Sm - 1) = 25.78 m, adopt B = 26.0 m.',
                         'Verify maximum compressive stress sigma_max = 718.1 kPa < 1250 kPa safe limit.'],
    'topic': 'Practical Profile Design of Gravity Dam',
    'topic_id': 'dhs_gravity_dam_practical_profile',
    'type': 'Numerical / Design',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2025},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_flow_net_seepage',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Derivation of Flow Net Seepage Formula:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>Consider an isotropic, homogeneous soil medium governed by Laplace's two-dimensional "
                          'seepage equation:\n'
                          '    $$\\frac{\\partial^2 \\phi}{\\partial x^2} + \\frac{\\partial^2 \\phi}{\\partial z^2} = '
                          '0$$</li>\n'
                          '  <li>A flow net consists of two orthogonal families of curves: flow lines ($\\psi$) and '
                          'equipotential lines ($\\phi$), forming curvilinear square elements of width $b$ and length '
                          '$l$ ($b \\approx l$).</li>\n'
                          '  <li>Let the total head causing flow across the dam be $H$. If the total number of '
                          'equipotential drops is $N_d$, the head loss per drop is:\n'
                          '    $$\\Delta h = \\frac{H}{N_d}$$</li>\n'
                          "  <li>By Darcy's Law, seepage discharge through a single flow channel of unit thickness "
                          '($1\\text{ m}$) into the plane of the page is:\n'
                          '    $$\\Delta q = k \\cdot i \\cdot A = k \\left(\\frac{\\Delta h}{l}\\right) (b \\times 1) '
                          '= k \\cdot \\Delta h \\left(\\frac{b}{l}\\right)$$</li>\n'
                          '  <li>For curvilinear squares formed in a standard flow net, the aspect ratio $\\frac{b}{l} '
                          '= 1$:\n'
                          '    $$\\Delta q = k \\cdot \\Delta h = k \\left(\\frac{H}{N_d}\\right)$$</li>\n'
                          '  <li>If the total number of flow channels is $N_f$, total seepage discharge per unit '
                          'length is obtained by summing over all $N_f$ channels:\n'
                          '    $$q = \\sum_{1}^{N_f} \\Delta q = N_f \\cdot \\Delta q = \\mathbf{k \\cdot H \\cdot '
                          '\\frac{N_f}{N_d}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Numerical Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total height of dam ($H_{dam}$) = $45\\text{ m}$; Freeboard ($FB$) = $3\\text{ '
                          'm}$</li>\n'
                          '  <li>Net head causing flow ($H$):\n'
                          '    $$H = H_{dam} - FB = 45 - 3 = 42.0\\text{ m}$$</li>\n'
                          '  <li>Number of potential drops ($N_d$) = $25$; Number of flow channels ($N_f$) = $4$</li>\n'
                          '  <li>Coefficient of permeability ($k$):\n'
                          '    $$k = k_{\\text{cm/s}} \\times 10^{-2} = (2.8 \\times 10^{-4}) \\times 10^{-2} = 2.8 '
                          '\\times 10^{-6}\\text{ m/s}$$</li>\n'
                          '  <li>Substitution into derived seepage discharge formula:\n'
                          '    $$q = k \\cdot H \\cdot \\frac{N_f}{N_d} = (2.8 \\times 10^{-6}\\text{ m/s}) \\times '
                          '42.0\\text{ m} \\times \\frac{4}{25}$$\n'
                          '    $$q = (2.8 \\times 10^{-6}) \\times 42.0 \\times 0.16 = \\mathbf{1.8816 \\times '
                          '10^{-5}\\text{ m}^3/\\text{s per meter length}}$$</li>\n'
                          '  <li>Unit conversions:\n'
                          '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.8816 \\times 10^{-5}) \\times 10^3 = '
                          '0.0188\\text{ L/s/m}$$\n'
                          '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.018816 \\times 3600 = '
                          '67.74\\text{ L/hr/m}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q1_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'For a Homogenous Earth Dam $45\\text{ m}$ high with $3\\text{ m}$ Freeboard, a Flow Net was '
                'constructed:\n'
                '\n'
                '**Calculate:**\n'
                '1. Quantity of seepage per meter length of dam per day ($q$).\n'
                '2. Factor of Safety of downstream slope against shear failure using slip circle data.\n'
                '\n'
                '**Given Flow Net & Soil Properties:**\n'
                '- Number of Potential Drops: $N_d = 25$ | Number of Flow Channels: $N_f = 4$\n'
                '- Soil Permeability: $k = 3 \\times 10^{-5}\\text{ m/min}$\n'
                '- Slip circle area of $N$-diagram = $12.5\\text{ cm}^2$ | Area of $T$-diagram = $6.5\\text{ cm}^2$\n'
                '- Length of arc = $14.5\\text{ cm}$ (Scale $1\\text{ cm} = 5\\text{ m}$)\n'
                "- Soil parameters: $c' = 20\\text{ kN/m}^2$, $\\phi' = 25^\\circ$, $\\gamma = 19\\text{ kN/m}^3$",
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Derivation of Flow Net Seepage Formula:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>Consider an isotropic, homogeneous soil medium governed by Laplace's two-dimensional seepage "
                'equation:\n'
                '    $$\\frac{\\partial^2 \\phi}{\\partial x^2} + \\frac{\\partial^2 \\phi}{\\partial z^2} = 0$$</li>\n'
                '  <li>A flow net consists of two orthogonal families of curves: flow lines ($\\psi$) and '
                'equipotential lines ($\\phi$), forming curvilinear square elements of width $b$ and length $l$ ($b '
                '\\approx l$).</li>\n'
                '  <li>Let the total head causing flow across the dam be $H$. If the total number of equipotential '
                'drops is $N_d$, the head loss per drop is:\n'
                '    $$\\Delta h = \\frac{H}{N_d}$$</li>\n'
                "  <li>By Darcy's Law, seepage discharge through a single flow channel of unit thickness ($1\\text{ "
                'm}$) into the plane of the page is:\n'
                '    $$\\Delta q = k \\cdot i \\cdot A = k \\left(\\frac{\\Delta h}{l}\\right) (b \\times 1) = k '
                '\\cdot \\Delta h \\left(\\frac{b}{l}\\right)$$</li>\n'
                '  <li>For curvilinear squares formed in a standard flow net, the aspect ratio $\\frac{b}{l} = 1$:\n'
                '    $$\\Delta q = k \\cdot \\Delta h = k \\left(\\frac{H}{N_d}\\right)$$</li>\n'
                '  <li>If the total number of flow channels is $N_f$, total seepage discharge per unit length is '
                'obtained by summing over all $N_f$ channels:\n'
                '    $$q = \\sum_{1}^{N_f} \\Delta q = N_f \\cdot \\Delta q = \\mathbf{k \\cdot H \\cdot '
                '\\frac{N_f}{N_d}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Numerical Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total height of dam ($H_{dam}$) = $45\\text{ m}$; Freeboard ($FB$) = $3\\text{ m}$</li>\n'
                '  <li>Net head causing flow ($H$):\n'
                '    $$H = H_{dam} - FB = 45 - 3 = 42.0\\text{ m}$$</li>\n'
                '  <li>Number of potential drops ($N_d$) = $25$; Number of flow channels ($N_f$) = $4$</li>\n'
                '  <li>Coefficient of permeability ($k$):\n'
                '    $$k = k_{\\text{cm/s}} \\times 10^{-2} = (2.8 \\times 10^{-4}) \\times 10^{-2} = 2.8 \\times '
                '10^{-6}\\text{ m/s}$$</li>\n'
                '  <li>Substitution into derived seepage discharge formula:\n'
                '    $$q = k \\cdot H \\cdot \\frac{N_f}{N_d} = (2.8 \\times 10^{-6}\\text{ m/s}) \\times 42.0\\text{ '
                'm} \\times \\frac{4}{25}$$\n'
                '    $$q = (2.8 \\times 10^{-6}) \\times 42.0 \\times 0.16 = \\mathbf{1.8816 \\times 10^{-5}\\text{ '
                'm}^3/\\text{s per meter length}}$$</li>\n'
                '  <li>Unit conversions:\n'
                '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.8816 \\times 10^{-5}) \\times 10^3 = 0.0188\\text{ '
                'L/s/m}$$\n'
                '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.018816 \\times 3600 = 67.74\\text{ '
                'L/hr/m}$$</li>\n'
                '</ul>',
    'solution_points': [ 'State Laplace seepage equation and define flow net orthogonal mesh of curvilinear squares (b '
                         '= l).',
                         'Derive elemental discharge dq = k * dh * (b/l) and sum over Nf channels to obtain q = k * H '
                         '* (Nf / Nd).',
                         'Identify net seepage head H = 45 - 3 = 42 m and permeability k = 2.8 x 10^-6 m/s.',
                         'Calculate discharge q = 2.8e-6 * 42 * (4/25) = 1.8816 x 10^-5 m^3/s/m (67.74 L/hr/m).'],
    'topic': 'Flow Net Seepage & Discharge in Earth Dam',
    'topic_id': 'dhs_flow_net_seepage',
    'type': 'Numerical & Derivation',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_earth_dam_filter_criteria',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Purpose of Protective Filters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Protective filters (chimney drains, horizontal blankets, rock toe transitions) '
                          'prevent piping and migration of fine soil particles from the core or foundation while '
                          'permitting free escape of seepage water without pore pressure buildup.</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Terzaghi's Empirical Filter Criteria:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Piping / Retention Criterion:</strong> Filter voids must be sufficiently '
                          'small to prevent base soil particles from washing through:\n'
                          '    $$\\frac{D_{15}\\text{ (filter)}}{D_{85}\\text{ (base soil)}} \\le 4 \\text{ to } '
                          '5$$</li>\n'
                          '  <li><strong>2. Permeability Criterion:</strong> Filter must be coarse and permeable '
                          'enough to quickly drain seepage water without developing hydrostatic head:\n'
                          '    $$\\frac{D_{15}\\text{ (filter)}}{D_{15}\\text{ (base soil)}} \\ge 4 \\text{ to } '
                          '5$$</li>\n'
                          '  <li><strong>3. Gradation Shape Criterion:</strong> Grain size curves of filter and base '
                          'soil should be approximately parallel to prevent internal segregation:\n'
                          '    $$\\frac{D_{50}\\text{ (filter)}}{D_{50}\\text{ (base soil)}} \\le 25$$</li>\n'
                          '  <li><strong>4. Non-Clogging / Uniformity Check:</strong> Coefficient of uniformity $C_u = '
                          '\\frac{D_{60}}{D_{10}} \\le 20$, and maximum particle size $\\le 75\\text{ mm}$ ($3\\text{ '
                          'inches}$) with passing $75\\,\\mu\\text{m}$ fines $\\le 5\\%$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Multi-Layer Filter Zoning:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>When base soil is very fine clay or silt, a single filter layer cannot satisfy both '
                          'criteria simultaneously. A graded two-stage or three-stage filter is provided: Base soil '
                          '$\\to$ Fine sand filter $\\to$ Coarse gravel filter $\\to$ Rock toe.</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q1_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '2.2.1'},
    'pi': '2.2.1',
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'Write an engineering note on Filter Criteria for Earth Dams:\n'
                '\n'
                '**Key Points to Cover:**\n'
                "1. Terzaghi's protective filter design criteria ($D_{15}/D_{85}$ piping and permeability ratios).\n"
                '2. Grading requirements for transition filters and downstream toe drainage.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Purpose of Protective Filters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Protective filters (chimney drains, horizontal blankets, rock toe transitions) prevent piping '
                'and migration of fine soil particles from the core or foundation while permitting free escape of '
                'seepage water without pore pressure buildup.</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Terzaghi's Empirical Filter Criteria:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li><strong>1. Piping / Retention Criterion:</strong> Filter voids must be sufficiently small to '
                'prevent base soil particles from washing through:\n'
                '    $$\\frac{D_{15}\\text{ (filter)}}{D_{85}\\text{ (base soil)}} \\le 4 \\text{ to } 5$$</li>\n'
                '  <li><strong>2. Permeability Criterion:</strong> Filter must be coarse and permeable enough to '
                'quickly drain seepage water without developing hydrostatic head:\n'
                '    $$\\frac{D_{15}\\text{ (filter)}}{D_{15}\\text{ (base soil)}} \\ge 4 \\text{ to } 5$$</li>\n'
                '  <li><strong>3. Gradation Shape Criterion:</strong> Grain size curves of filter and base soil should '
                'be approximately parallel to prevent internal segregation:\n'
                '    $$\\frac{D_{50}\\text{ (filter)}}{D_{50}\\text{ (base soil)}} \\le 25$$</li>\n'
                '  <li><strong>4. Non-Clogging / Uniformity Check:</strong> Coefficient of uniformity $C_u = '
                '\\frac{D_{60}}{D_{10}} \\le 20$, and maximum particle size $\\le 75\\text{ mm}$ ($3\\text{ inches}$) '
                'with passing $75\\,\\mu\\text{m}$ fines $\\le 5\\%$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Multi-Layer Filter Zoning:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>When base soil is very fine clay or silt, a single filter layer cannot satisfy both criteria '
                'simultaneously. A graded two-stage or three-stage filter is provided: Base soil $\\to$ Fine sand '
                'filter $\\to$ Coarse gravel filter $\\to$ Rock toe.</li>\n'
                '</ul>',
    'solution_points': [ 'Explain filter function: prevent soil particle migration while allowing free drainage.',
                         'State retention criterion: D15(filter) / D85(base) <= 4 to 5.',
                         'State permeability criterion: D15(filter) / D15(base) >= 4 to 5.',
                         'State uniformity and gradation parallel conditions (D50 check, Cu <= 20, fines <= 5%).',
                         'Discuss necessity of multi-stage graded filters for fine base soils.'],
    'topic': 'Earth Dam Protective Filter Criteria',
    'topic_id': 'dhs_earth_dam_filter_criteria',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_earth_dam_failures_safety',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Criteria for Safe Design of Earth Dams (IS: 8887 / USBR):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Hydraulic Safety Criteria:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>No Overtopping:</em> Spillway capacity must be sized for the Probable Maximum '
                          'Flood (PMF), with sufficient freeboard ($1.5\\text{ to }3.0\\text{ m}$) above MWL '
                          'accounting for wind setup and wave run-up ($FB \\ge 1.5 h_w$).</li>\n'
                          '      <li><em>Erosion Protection:</em> Upstream slope must be protected by stone pitching / '
                          'riprap against wave action; downstream slope protected by turfing, riprap, or berm drainage '
                          'against rain gullies.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Seepage Safety Criteria:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Phreatic Line Containment:</em> The phreatic line must remain well within the '
                          'dam body (minimum cover of $1.5\\text{--}2.0\\text{ m}$ below the downstream face) by '
                          'providing chimney drains and horizontal filters.</li>\n'
                          '      <li><em>No Piping / Boiling:</em> Seepage gradient at the downstream exit must be '
                          'well below the critical hydraulic gradient ($i_{exit} \\le \\frac{1}{4} \\text{ to } '
                          '\\frac{1}{6} i_{cr}$).</li>\n'
                          '      <li><em>Foundation Seepage:</em> Must be controlled by positive cutoff trenches to '
                          'bedrock, grout curtains, or downstream relief wells.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Structural Safety Criteria:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Slope Stability:</em> Factor of safety of upstream slope during sudden '
                          'drawdown $\\ge 1.30$; downstream slope during steady seepage $\\ge 1.50$; slopes '
                          'immediately after construction $\\ge 1.30$.</li>\n'
                          '      <li><em>No Tension / Over-stressing:</em> Settlement must be uniform without '
                          'transverse differential settlement cracking.</li>\n'
                          '      <li><em>Seismic Resistance:</em> Dam must withstand design earthquake accelerations '
                          'without liquefaction (relative density $\\ge 70\\%$).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q1_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '2.2.1'},
    'pi': '2.2.1',
    'q_no': 'Q.1 (c) [OR]',
    'qno': 'Q.1 (c) [OR]',
    'question': 'What are the criteria for safe design of Earth Dams?\n'
                '\n'
                '**Key Criteria to Detail:**\n'
                '1. Seepage safety (piping prevention, phreatic line containment, toe drainage).\n'
                '2. Structural stability (steady seepage, sudden drawdown, construction condition).\n'
                '3. Hydraulic safety (sufficient freeboard against wave run-up, spillway capacity).',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Criteria for Safe Design of Earth Dams (IS: 8887 / USBR):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Hydraulic Safety Criteria:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>No Overtopping:</em> Spillway capacity must be sized for the Probable Maximum Flood '
                '(PMF), with sufficient freeboard ($1.5\\text{ to }3.0\\text{ m}$) above MWL accounting for wind setup '
                'and wave run-up ($FB \\ge 1.5 h_w$).</li>\n'
                '      <li><em>Erosion Protection:</em> Upstream slope must be protected by stone pitching / riprap '
                'against wave action; downstream slope protected by turfing, riprap, or berm drainage against rain '
                'gullies.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Seepage Safety Criteria:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Phreatic Line Containment:</em> The phreatic line must remain well within the dam body '
                '(minimum cover of $1.5\\text{--}2.0\\text{ m}$ below the downstream face) by providing chimney drains '
                'and horizontal filters.</li>\n'
                '      <li><em>No Piping / Boiling:</em> Seepage gradient at the downstream exit must be well below '
                'the critical hydraulic gradient ($i_{exit} \\le \\frac{1}{4} \\text{ to } \\frac{1}{6} '
                'i_{cr}$).</li>\n'
                '      <li><em>Foundation Seepage:</em> Must be controlled by positive cutoff trenches to bedrock, '
                'grout curtains, or downstream relief wells.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Structural Safety Criteria:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Slope Stability:</em> Factor of safety of upstream slope during sudden drawdown $\\ge '
                '1.30$; downstream slope during steady seepage $\\ge 1.50$; slopes immediately after construction '
                '$\\ge 1.30$.</li>\n'
                '      <li><em>No Tension / Over-stressing:</em> Settlement must be uniform without transverse '
                'differential settlement cracking.</li>\n'
                '      <li><em>Seismic Resistance:</em> Dam must withstand design earthquake accelerations without '
                'liquefaction (relative density $\\ge 70\\%$).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'List hydraulic criteria: no overtopping, PMF spillway sizing, freeboard >= 1.5 hw, riprap '
                         'wave protection.',
                         'List seepage criteria: phreatic line containment with 1.5 m cover, exit gradient check, '
                         'positive cutoffs.',
                         'List structural criteria: FOS >= 1.5 for steady seepage d/s, FOS >= 1.3 for sudden drawdown '
                         'u/s, uniform settlement, seismic liquefaction protection.'],
    'topic': 'Earth Dam Failures & Safety Measures',
    'topic_id': 'dhs_earth_dam_failures_safety',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2024},
  { 'bl': 'BL5',
    'cluster_id': 'dhs_vertical_drop_weir',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Hydraulic Levels & Crest Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Design flood discharge ($Q$) = $3150\\text{ m}^3/\\text{s}$; River bed level = '
                          '$186.00\\text{ m}$</li>\n'
                          '  <li>HFL before construction = $193.00\\text{ m}$; Afflux = $1.00\\text{ m}$:\n'
                          '    $$\\text{HFL}_{affluxed} = \\text{HFL}_{before} + \\text{Afflux} = 193.00 + 1.00 = '
                          '194.00\\text{ m}$$</li>\n'
                          "  <li>Pond Level ($PL$) = $192.00\\text{ m}$; Lacey's silt factor ($f$) = $1.0$; Bligh's "
                          'creep coefficient ($C$) = $12$</li>\n'
                          '  <li>Weir wall geometry: Top width ($a$) = $3.0\\text{ m}$, Base width ($b$) = $4.5\\text{ '
                          'm}$</li>\n'
                          "  <li>Weir Crest Length (Lacey's waterway):\n"
                          '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{3150} = 4.75 \\times 56.125 = 266.6\\text{ m} '
                          '\\approx 267.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{3150}{267} = 11.80\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Weir Crest Level with falling shutter height $h_s = 1.0\\text{ m}$:\n'
                          '    $$\\text{Crest Level} = \\text{Pond Level} - h_s = 192.00 - 1.00 = 191.00\\text{ '
                          'm}$$</li>\n'
                          '  <li>Weir height above bed ($H_w$):\n'
                          '    $$H_w = \\text{Crest Level} - \\text{River Bed Level} = 191.00 - 186.00 = 5.00\\text{ '
                          'm}$$</li>\n'
                          '  <li>Maximum static seepage head when pond is full and downstream is dry:\n'
                          '    $$H_{seep} = \\text{Pond Level} - \\text{River Bed Level} = 192.00 - 186.00 = '
                          '6.00\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Floor Length by Bligh's Creep Theory:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Total creep length required:\n'
                          '    $$L_{creep} = C \\cdot H_{seep} = 12 \\times 6.00 = 72.00\\text{ m}$$</li>\n'
                          '  <li>Cutoffs: Provide upstream cutoff depth $d_1 = 3.0\\text{ m}$ and downstream cutoff '
                          'depth $d_2 = 4.0\\text{ m}$:\n'
                          '    $$L_{vertical} = 2(d_1 + d_2) = 2(3.0 + 4.0) = 14.00\\text{ m}$$</li>\n'
                          '  <li>Total horizontal impervious floor length:\n'
                          '    $$L_h = L_{creep} - L_{vertical} = 72.00 - 14.00 = 58.00\\text{ m}$$</li>\n'
                          '  <li>Upstream floor length ($25\\%$ of total horizontal floor length):\n'
                          '    $$L_{us} = 0.25 \\times L_h = 0.25 \\times 58.00 = 14.50\\text{ m}$$</li>\n'
                          '  <li>Weir wall base width ($b$) = $4.50\\text{ m}$</li>\n'
                          '  <li>Downstream floor length ($L_{ds}$):\n'
                          '    $$L_{ds} = L_h - L_{us} - b = 58.00 - 14.50 - 4.50 = 39.00\\text{ m}$$</li>\n'
                          '  <li>Check downstream floor length by Bligh hydraulic jump rule ($H_{drop} = H_w = '
                          '5.0\\text{ m}$):\n'
                          '    $$L_{ds,min} = 2.21 C \\sqrt{\\frac{H_{drop}}{13}} = 2.21 \\times 12 \\times '
                          '\\sqrt{\\frac{5.0}{13}} = 26.52 \\times 0.62 = 16.4\\text{ m} < L_{ds} = 39.0\\text{ m} '
                          '\\quad (\\text{Safe})$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Downstream Floor Thickness Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Specific gravity of concrete ($G$) = $2.24$:\n'
                          '    $$G - 1 = 2.24 - 1 = 1.24$$</li>\n'
                          '  <li>At downstream toe of weir:\n'
                          '    $$L_{c1} = 2 d_1 + L_{us} + b = (2 \\times 3.0) + 14.50 + 4.50 = 25.00\\text{ m}$$\n'
                          '    $$h_1 = H_{seep}\\left(1 - \\frac{L_{c1}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{25.00}{72.00}\\right) = 6.00 \\times 0.6528 = 3.92\\text{ m}$$\n'
                          '    $$t_1 = \\frac{4}{3} \\frac{h_1}{G - 1} = \\frac{4}{3} \\times \\frac{3.92}{1.24} = '
                          '1.333 \\times 3.16 = \\mathbf{4.21\\text{ m} \\approx 4.25\\text{ m}}$$</li>\n'
                          '  <li>At mid-point of downstream floor ($x_{mid} = \\frac{L_{ds}}{2} = \\frac{39.00}{2} = '
                          '19.50\\text{ m}$ from toe):\n'
                          '    $$L_{c2} = L_{c1} + \\frac{L_{ds}}{2} = 25.00 + 19.50 = 44.50\\text{ m}$$\n'
                          '    $$h_2 = H_{seep}\\left(1 - \\frac{L_{c2}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{44.50}{72.00}\\right) = 6.00 \\times 0.3819 = 2.29\\text{ m}$$\n'
                          '    $$t_2 = \\frac{4}{3} \\frac{h_2}{G - 1} = \\frac{4}{3} \\times \\frac{2.29}{1.24} = '
                          '\\mathbf{2.46\\text{ m} \\approx 2.50\\text{ m}}$$</li>\n'
                          '  <li>At end of downstream floor (before cutoff):\n'
                          '    $$L_{c3} = L_{c1} + L_{ds} = 25.00 + 39.00 = 64.00\\text{ m}$$\n'
                          '    $$h_3 = H_{seep}\\left(1 - \\frac{L_{c3}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{64.00}{72.00}\\right) = 6.00 \\times 0.111 = 0.67\\text{ m}$$\n'
                          '    $$t_3 = \\frac{4}{3} \\frac{h_3}{G - 1} = \\frac{4}{3} \\times \\frac{0.67}{1.24} = '
                          '\\mathbf{0.72\\text{ m}} \\implies \\text{Provide nominal minimum thickness } 1.00\\text{ '
                          'm}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q2_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL5', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (a)',
    'qno': 'Q.2 (a)',
    'question': 'Design a Vertical Drop Weir and impervious floor:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Crest level and weir wall stability (top width $3\\text{ m}$, bottom width $4.5\\text{ m}$).\n'
                "2. Length of impervious floor and vertical cutoffs using Bligh's Creep Theory ($C = 12$).\n"
                '\n'
                '**Given River & Hydraulic Data:**\n'
                '- High Flood Discharge: $Q = 3{,}000\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- HFL before construction = $150.00\\text{ m}$ | River Bed Level = $144.00\\text{ m}$\n'
                '- Canal Pond Level = $148.50\\text{ m}$\n'
                "- Lacey's Silt Factor: $f = 1.0$ | Bligh's Creep Coefficient: $C = 12$",
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Levels & Crest Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Design flood discharge ($Q$) = $3150\\text{ m}^3/\\text{s}$; River bed level = $186.00\\text{ '
                'm}$</li>\n'
                '  <li>HFL before construction = $193.00\\text{ m}$; Afflux = $1.00\\text{ m}$:\n'
                '    $$\\text{HFL}_{affluxed} = \\text{HFL}_{before} + \\text{Afflux} = 193.00 + 1.00 = 194.00\\text{ '
                'm}$$</li>\n'
                "  <li>Pond Level ($PL$) = $192.00\\text{ m}$; Lacey's silt factor ($f$) = $1.0$; Bligh's creep "
                'coefficient ($C$) = $12$</li>\n'
                '  <li>Weir wall geometry: Top width ($a$) = $3.0\\text{ m}$, Base width ($b$) = $4.5\\text{ m}$</li>\n'
                "  <li>Weir Crest Length (Lacey's waterway):\n"
                '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{3150} = 4.75 \\times 56.125 = 266.6\\text{ m} \\approx '
                '267.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity:\n'
                '    $$q = \\frac{Q}{L} = \\frac{3150}{267} = 11.80\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Weir Crest Level with falling shutter height $h_s = 1.0\\text{ m}$:\n'
                '    $$\\text{Crest Level} = \\text{Pond Level} - h_s = 192.00 - 1.00 = 191.00\\text{ m}$$</li>\n'
                '  <li>Weir height above bed ($H_w$):\n'
                '    $$H_w = \\text{Crest Level} - \\text{River Bed Level} = 191.00 - 186.00 = 5.00\\text{ m}$$</li>\n'
                '  <li>Maximum static seepage head when pond is full and downstream is dry:\n'
                '    $$H_{seep} = \\text{Pond Level} - \\text{River Bed Level} = 192.00 - 186.00 = 6.00\\text{ '
                'm}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Floor Length by Bligh's Creep Theory:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Total creep length required:\n'
                '    $$L_{creep} = C \\cdot H_{seep} = 12 \\times 6.00 = 72.00\\text{ m}$$</li>\n'
                '  <li>Cutoffs: Provide upstream cutoff depth $d_1 = 3.0\\text{ m}$ and downstream cutoff depth $d_2 = '
                '4.0\\text{ m}$:\n'
                '    $$L_{vertical} = 2(d_1 + d_2) = 2(3.0 + 4.0) = 14.00\\text{ m}$$</li>\n'
                '  <li>Total horizontal impervious floor length:\n'
                '    $$L_h = L_{creep} - L_{vertical} = 72.00 - 14.00 = 58.00\\text{ m}$$</li>\n'
                '  <li>Upstream floor length ($25\\%$ of total horizontal floor length):\n'
                '    $$L_{us} = 0.25 \\times L_h = 0.25 \\times 58.00 = 14.50\\text{ m}$$</li>\n'
                '  <li>Weir wall base width ($b$) = $4.50\\text{ m}$</li>\n'
                '  <li>Downstream floor length ($L_{ds}$):\n'
                '    $$L_{ds} = L_h - L_{us} - b = 58.00 - 14.50 - 4.50 = 39.00\\text{ m}$$</li>\n'
                '  <li>Check downstream floor length by Bligh hydraulic jump rule ($H_{drop} = H_w = 5.0\\text{ m}$):\n'
                '    $$L_{ds,min} = 2.21 C \\sqrt{\\frac{H_{drop}}{13}} = 2.21 \\times 12 \\times '
                '\\sqrt{\\frac{5.0}{13}} = 26.52 \\times 0.62 = 16.4\\text{ m} < L_{ds} = 39.0\\text{ m} \\quad '
                '(\\text{Safe})$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Downstream Floor Thickness Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Specific gravity of concrete ($G$) = $2.24$:\n'
                '    $$G - 1 = 2.24 - 1 = 1.24$$</li>\n'
                '  <li>At downstream toe of weir:\n'
                '    $$L_{c1} = 2 d_1 + L_{us} + b = (2 \\times 3.0) + 14.50 + 4.50 = 25.00\\text{ m}$$\n'
                '    $$h_1 = H_{seep}\\left(1 - \\frac{L_{c1}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{25.00}{72.00}\\right) = 6.00 \\times 0.6528 = 3.92\\text{ m}$$\n'
                '    $$t_1 = \\frac{4}{3} \\frac{h_1}{G - 1} = \\frac{4}{3} \\times \\frac{3.92}{1.24} = 1.333 \\times '
                '3.16 = \\mathbf{4.21\\text{ m} \\approx 4.25\\text{ m}}$$</li>\n'
                '  <li>At mid-point of downstream floor ($x_{mid} = \\frac{L_{ds}}{2} = \\frac{39.00}{2} = '
                '19.50\\text{ m}$ from toe):\n'
                '    $$L_{c2} = L_{c1} + \\frac{L_{ds}}{2} = 25.00 + 19.50 = 44.50\\text{ m}$$\n'
                '    $$h_2 = H_{seep}\\left(1 - \\frac{L_{c2}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{44.50}{72.00}\\right) = 6.00 \\times 0.3819 = 2.29\\text{ m}$$\n'
                '    $$t_2 = \\frac{4}{3} \\frac{h_2}{G - 1} = \\frac{4}{3} \\times \\frac{2.29}{1.24} = '
                '\\mathbf{2.46\\text{ m} \\approx 2.50\\text{ m}}$$</li>\n'
                '  <li>At end of downstream floor (before cutoff):\n'
                '    $$L_{c3} = L_{c1} + L_{ds} = 25.00 + 39.00 = 64.00\\text{ m}$$\n'
                '    $$h_3 = H_{seep}\\left(1 - \\frac{L_{c3}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{64.00}{72.00}\\right) = 6.00 \\times 0.111 = 0.67\\text{ m}$$\n'
                '    $$t_3 = \\frac{4}{3} \\frac{h_3}{G - 1} = \\frac{4}{3} \\times \\frac{0.67}{1.24} = '
                '\\mathbf{0.72\\text{ m}} \\implies \\text{Provide nominal minimum thickness } 1.00\\text{ m}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute Lacey waterway L = 267 m, Crest Level = 191.0 m, and static head H = 6.0 m.',
                         'Determine total Bligh creep length Lcreep = 12 * 6.0 = 72 m.',
                         'Distribute floor: vertical cutoffs = 14 m, total horizontal floor = 58 m.',
                         'Set u/s floor = 14.5 m (25%), weir base = 4.5 m, d/s floor = 39.0 m.',
                         'Calculate floor thicknesses: t = 4.25 m at toe, t = 2.50 m at mid-length, and t = 1.0 m at '
                         'end.'],
    'topic': "Vertical Drop Weir Design via Bligh's Creep Theory",
    'topic_id': 'dhs_vertical_drop_weir',
    'type': 'Numerical / Design',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_sloping_glacis_jump',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Theoretical Basis:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>A hydraulic jump formed on a sloping glacis undergoes energy dissipation where '
                          'boundary weight components contribute to momentum balance.</li>\n'
                          '  <li>The exact position of the jump is determined by matching the post-jump sequent depth '
                          'profile with the Tailwater Rating Curve (TWC).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Stepwise Determination Procedure:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Step 1: Compute Upstream Specific Energy ($E_0$):</strong> Determine the '
                          'Total Energy Line ($\\text{TEL}$) upstream of the crest and calculate total available '
                          'energy head above each level of the sloping glacis:\n'
                          '    $$E_0 = H_L + H + \\frac{V_a^2}{2g}, \\quad \\text{Available Energy at elevation } Z: '
                          '\\; E_1 = \\text{TEL} - Z$$</li>\n'
                          '  <li><strong>Step 2: Determine Pre-Jump Profile ($y_1$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At successive elevations $Z$ along the sloping glacis, calculate pre-jump depth '
                          '$y_1$ from the specific energy equation:\n'
                          '        $$E_1 = y_1 + \\frac{q^2}{2g y_1^2}$$</li>\n'
                          '      <li>Compute pre-jump water surface elevation:\n'
                          '        $$\\text{Pre-Jump Level} = Z + y_1$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 3: Determine Post-Jump Profile ($y_2$ / $J_2C$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Calculate pre-jump velocity $V_1 = \\frac{q}{y_1}$ and Froude number $Fr_1 = '
                          '\\frac{V_1}{\\sqrt{g y_1}}$.</li>\n'
                          "      <li>Compute the conjugate post-jump depth $y_2$ using Belanger's equation (or "
                          'USBR/Montague sloping glacis correction):\n'
                          '        $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                          '      <li>Calculate the post-jump water level (Jump Rating Curve $J_2C$) at each section:\n'
                          '        $$J_2C \\text{ Level} = Z + y_2$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 4: Locate Jump Formation:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Plot the Tailwater Rating Curve ($\\text{TWC}$) level on the same graph as the '
                          '$J_2C$ curve.</li>\n'
                          '      <li>The intersection point ($J_2C = \\text{TWC}$) indicates the exact location where '
                          'the hydraulic jump will form on the sloping glacis under that design discharge.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 5: Length & Cistern Sizing:</strong> Determine required jump length $L_j '
                          '= 5\\text{ to }6(y_2 - y_1)$ to ensure the cistern floor extends adequately past the toe of '
                          'the jump.</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q2_b_i',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (b)(i) [OR]',
    'qno': 'Q.2 (b)(i) [OR]',
    'question': 'Determination of water surface profile during flow over a sloping glacis:\n'
                '\n'
                '**Stepwise Procedure:**\n'
                '1. Energy equation formulation across successive sections before and after the jump.\n'
                '2. Step-by-step analytical or graphical procedure for plotting location of hydraulic jump.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Theoretical Basis:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>A hydraulic jump formed on a sloping glacis undergoes energy dissipation where boundary weight '
                'components contribute to momentum balance.</li>\n'
                '  <li>The exact position of the jump is determined by matching the post-jump sequent depth profile '
                'with the Tailwater Rating Curve (TWC).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Stepwise Determination Procedure:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Step 1: Compute Upstream Specific Energy ($E_0$):</strong> Determine the Total Energy '
                'Line ($\\text{TEL}$) upstream of the crest and calculate total available energy head above each level '
                'of the sloping glacis:\n'
                '    $$E_0 = H_L + H + \\frac{V_a^2}{2g}, \\quad \\text{Available Energy at elevation } Z: \\; E_1 = '
                '\\text{TEL} - Z$$</li>\n'
                '  <li><strong>Step 2: Determine Pre-Jump Profile ($y_1$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At successive elevations $Z$ along the sloping glacis, calculate pre-jump depth $y_1$ from '
                'the specific energy equation:\n'
                '        $$E_1 = y_1 + \\frac{q^2}{2g y_1^2}$$</li>\n'
                '      <li>Compute pre-jump water surface elevation:\n'
                '        $$\\text{Pre-Jump Level} = Z + y_1$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 3: Determine Post-Jump Profile ($y_2$ / $J_2C$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Calculate pre-jump velocity $V_1 = \\frac{q}{y_1}$ and Froude number $Fr_1 = '
                '\\frac{V_1}{\\sqrt{g y_1}}$.</li>\n'
                "      <li>Compute the conjugate post-jump depth $y_2$ using Belanger's equation (or USBR/Montague "
                'sloping glacis correction):\n'
                '        $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                '      <li>Calculate the post-jump water level (Jump Rating Curve $J_2C$) at each section:\n'
                '        $$J_2C \\text{ Level} = Z + y_2$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 4: Locate Jump Formation:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Plot the Tailwater Rating Curve ($\\text{TWC}$) level on the same graph as the $J_2C$ '
                'curve.</li>\n'
                '      <li>The intersection point ($J_2C = \\text{TWC}$) indicates the exact location where the '
                'hydraulic jump will form on the sloping glacis under that design discharge.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 5: Length & Cistern Sizing:</strong> Determine required jump length $L_j = '
                '5\\text{ to }6(y_2 - y_1)$ to ensure the cistern floor extends adequately past the toe of the '
                'jump.</li>\n'
                '</ul>',
    'solution_points': [ 'Step 1: Establish TEL and calculate specific energy E0 at successive glacis elevations.',
                         'Step 2: Compute pre-jump depth y1 from E = y1 + q^2 / (2g y1^2).',
                         'Step 3: Compute sequent depth y2 via Belanger equation and plot J2C profile.',
                         'Step 4: Superimpose Tailwater Rating Curve (TWC); intersection fixes jump location on '
                         'glacis.',
                         'Step 5: Verify cistern length covers full jump length Lj = 5 to 6(y2 - y1).'],
    'topic': 'Hydraulic Jump on Sloping Glacis Water Surface Profile',
    'topic_id': 'dhs_sloping_glacis_jump',
    'type': 'Theory / Derivation',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_inverted_filter_launching_apron',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Inverted Filter Design Criteria:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Location & Purpose:</strong> Placed immediately downstream of the solid '
                          'impervious concrete floor. It relieves residual seepage uplift pressure without permitting '
                          'soil particles to be piped out.</li>\n'
                          '  <li><strong>Gradation Layers:</strong> Composed of $2\\text{ to }3$ graded layers with '
                          'coarser material on top:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Bottom layer: Coarse sand ($100\\text{--}150\\text{ mm}$ thick).</li>\n'
                          '      <li>Middle layer: Graded pea gravel ($100\\text{--}150\\text{ mm}$ thick).</li>\n'
                          '      <li>Top layer: Coarse gravel / ballast ($150\\text{ mm}$ thick) topped with '
                          'open-jointed cement concrete blocks ($1.0\\text{ m} \\times 1.0\\text{ m} \\times '
                          '0.6\\text{ m}$).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Length Criteria:</strong> Length of inverted filter $L_{if} \\approx 1.5 '
                          'D_2\\text{ to }2.0 D_2$, where $D_2$ is the downstream scour depth below bed.</li>\n'
                          '  <li><strong>Open Joints:</strong> CC blocks on top are laid with $20\\text{--}25\\text{ '
                          'mm}$ open joints packed with fine gravel to allow seepage water to bleed into the river '
                          'safely.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Downstream Launching Apron Design Criteria:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Purpose:</strong> Flexible stone armor laid beyond the inverted filter. As '
                          'downstream scour develops during floods, the stone launches down the scour hole to form a '
                          'protective natural riprap slope along the scoured boundary ($2\\text{H}:1\\text{V}$), '
                          'preventing retrogressive erosion toward the weir floor.</li>\n'
                          '  <li><strong>Scour Depth Calculation:</strong>\n'
                          '    $$R = 1.35 \\left(\\frac{q^2}{f}\\right)^{1/3}$$\n'
                          '    $$\\text{Maximum scour depth below bed: } D = (1.5 \\text{ to } 2.0 R) - y_{tw}$$</li>\n'
                          '  <li><strong>Launched Slope & Length ($2\\text{H}:1\\text{V}$):</strong>\n'
                          '    $$L_{launched} = \\sqrt{(2D)^2 + D^2} = \\sqrt{5} \\cdot D \\approx 2.24 D$$</li>\n'
                          '  <li><strong>Thickness & Quantity of Stone:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Thickness of launched stone on slope ($T$) is kept $0.9\\text{ to }1.0\\text{ '
                          'm}$.</li>\n'
                          '      <li>Volume of stone required per meter length:\n'
                          '        $$V_{stone} = L_{launched} \\times T = 2.24 D \\times 1.0 = 2.24 D\\text{ '
                          'm}^3/\\text{m}$$</li>\n'
                          '      <li>Horizontal apron width laid on bed: $L_{apron} = 1.5 D\\text{ to }2.0 D$.</li>\n'
                          '      <li>Thickness of horizontal apron before launching ($t$):\n'
                          '        $$t = \\frac{V_{stone}}{L_{apron}} = \\frac{2.24 D \\times T}{L_{apron}} \\approx '
                          '1.2\\text{ to }1.5\\text{ m}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q2_b_ii',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (b)(ii) [OR]',
    'qno': 'Q.2 (b)(ii) [OR]',
    'question': 'Design criteria for Inverted Filter and Launching Apron:\n'
                '\n'
                '**Key Concepts to Detail:**\n'
                '1. Inverted filter layout, gradation layers, and release of uplift pressure on downstream floor.\n'
                '2. Launching apron sizing, launch slope ($2\\text{H} : 1\\text{V}$), scour depth ($1.5 R$ to $2.0 '
                'R$), and stone thickness.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Inverted Filter Design Criteria:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Location & Purpose:</strong> Placed immediately downstream of the solid impervious '
                'concrete floor. It relieves residual seepage uplift pressure without permitting soil particles to be '
                'piped out.</li>\n'
                '  <li><strong>Gradation Layers:</strong> Composed of $2\\text{ to }3$ graded layers with coarser '
                'material on top:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Bottom layer: Coarse sand ($100\\text{--}150\\text{ mm}$ thick).</li>\n'
                '      <li>Middle layer: Graded pea gravel ($100\\text{--}150\\text{ mm}$ thick).</li>\n'
                '      <li>Top layer: Coarse gravel / ballast ($150\\text{ mm}$ thick) topped with open-jointed cement '
                'concrete blocks ($1.0\\text{ m} \\times 1.0\\text{ m} \\times 0.6\\text{ m}$).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Length Criteria:</strong> Length of inverted filter $L_{if} \\approx 1.5 D_2\\text{ to '
                '}2.0 D_2$, where $D_2$ is the downstream scour depth below bed.</li>\n'
                '  <li><strong>Open Joints:</strong> CC blocks on top are laid with $20\\text{--}25\\text{ mm}$ open '
                'joints packed with fine gravel to allow seepage water to bleed into the river safely.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Downstream Launching Apron Design Criteria:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Purpose:</strong> Flexible stone armor laid beyond the inverted filter. As downstream '
                'scour develops during floods, the stone launches down the scour hole to form a protective natural '
                'riprap slope along the scoured boundary ($2\\text{H}:1\\text{V}$), preventing retrogressive erosion '
                'toward the weir floor.</li>\n'
                '  <li><strong>Scour Depth Calculation:</strong>\n'
                '    $$R = 1.35 \\left(\\frac{q^2}{f}\\right)^{1/3}$$\n'
                '    $$\\text{Maximum scour depth below bed: } D = (1.5 \\text{ to } 2.0 R) - y_{tw}$$</li>\n'
                '  <li><strong>Launched Slope & Length ($2\\text{H}:1\\text{V}$):</strong>\n'
                '    $$L_{launched} = \\sqrt{(2D)^2 + D^2} = \\sqrt{5} \\cdot D \\approx 2.24 D$$</li>\n'
                '  <li><strong>Thickness & Quantity of Stone:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Thickness of launched stone on slope ($T$) is kept $0.9\\text{ to }1.0\\text{ m}$.</li>\n'
                '      <li>Volume of stone required per meter length:\n'
                '        $$V_{stone} = L_{launched} \\times T = 2.24 D \\times 1.0 = 2.24 D\\text{ '
                'm}^3/\\text{m}$$</li>\n'
                '      <li>Horizontal apron width laid on bed: $L_{apron} = 1.5 D\\text{ to }2.0 D$.</li>\n'
                '      <li>Thickness of horizontal apron before launching ($t$):\n'
                '        $$t = \\frac{V_{stone}}{L_{apron}} = \\frac{2.24 D \\times T}{L_{apron}} \\approx 1.2\\text{ '
                'to }1.5\\text{ m}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Detail inverted filter: location at d/s end of impervious floor, 3-stage graded layers, '
                         'concrete blocks with open gravel joints.',
                         'State inverted filter length L = 1.5 D2 to 2.0 D2.',
                         'Detail launching apron: self-launching stone armor on 2:1 slope down to 1.5R to 2.0R scour '
                         'depth.',
                         'Provide quantitative apron formulas: length = 1.5D to 2.0D, launched thickness T = 1.0 m, '
                         'stone volume = 2.24*D m^3/m.'],
    'topic': 'Inverted Filter & Launching Apron Design Criteria',
    'topic_id': 'dhs_inverted_filter_launching_apron',
    'type': 'Theory',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_sarda_canal_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Crest Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $15\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed '
                          'width ($B$) = $23.0\\text{ m}$</li>\n'
                          '  <li>Crest length ($L$):\n'
                          '    $$L = B = 23.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity ($q$):\n'
                          '    $$q = \\frac{Q}{L} = \\frac{15}{23} = 0.652\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$): Using Sarda fall equation $Q = 1.835 L H^{3/2}$:\n'
                          '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.652}{1.835}\\right)^{2/3} '
                          '= (0.3553)^{2/3} = \\mathbf{0.502\\text{ m} \\approx 0.50\\text{ m}}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.50 = \\mathbf{288.40\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($d$):\n'
                          '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 288.40 - 287.30 = 1.10\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Dimensions:\n'
                          '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.50 + 1.10} = 0.55 '
                          '\\sqrt{1.60} = 0.55 \\times 1.265 = \\mathbf{0.70\\text{ m}}$$\n'
                          '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.70 + \\frac{1.10}{8} = 0.70 + '
                          '0.138 = \\mathbf{0.84\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Cistern Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Length of Cistern ($L_c$):\n'
                          '    $$L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} = 5 \\sqrt{2.08} = 5 \\times '
                          '1.442 = \\mathbf{7.21\\text{ m} \\approx 7.25\\text{ m}}$$</li>\n'
                          '  <li>Cistern depression below d/s bed level ($x$):\n'
                          '    $$x = \\frac{1}{4}(H_L \\cdot y)^{2/3} = \\frac{1}{4}(1.3 \\times 1.6)^{2/3} = '
                          '\\frac{1}{4}(2.08)^{2/3} = 0.25 \\times 1.629 = \\mathbf{0.41\\text{ m}}$$</li>\n'
                          '  <li>Cistern Bed Level:\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.41 = '
                          '\\mathbf{285.59\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>3. Impervious Floor Length by Bligh's Creep Theory:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Maximum static seepage head ($H_L$) = $1.3\\text{ m}$; Bligh coefficient ($C$) = '
                          '$12$</li>\n'
                          '  <li>Total creep length required:\n'
                          '    $$L_{creep} = C \\cdot H_L = 12 \\times 1.3 = 15.60\\text{ m}$$</li>\n'
                          '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.5\\text{ m}$):\n'
                          '    $$L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}, \\quad L_{v2} = 2 d_2 = 2 \\times 1.5 '
                          '= 3.0\\text{ m}$$\n'
                          '    $$L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2(1.0 + 1.5) = 5.00\\text{ m}$$</li>\n'
                          '  <li>Horizontal floor length required:\n'
                          '    $$L_{floor} = L_{creep} - L_{vertical} = 15.60 - 5.00 = 10.60\\text{ m}$$</li>\n'
                          '  <li>Layout: Provide $L_{u/s} = 3.5\\text{ m}$ upstream horizontal floor and $L_c = '
                          '7.25\\text{ m}$ cistern floor:\n'
                          '    $$L_{provided} = L_{u/s} + L_c = 3.50 + 7.25 = 10.75\\text{ m} > L_{floor} = '
                          '10.60\\text{ m} \\quad (\\mathbf{Safe})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q3_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': 'Design the components of a **Sarda Type Vertical Drop Fall**:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Crest dimensions (length, top width, base width, crest level).\n'
                '2. Cistern dimensions (length, depression depth, cistern bed level).\n'
                "3. Impervious floor length using Bligh's Creep Theory ($C = 8$).\n"
                '\n'
                '**Given Canal Data:**\n'
                '- Full Supply Discharge: $Q = 15\\text{ m}^3/\\text{s}$ (cumecs) | Drop: $H_L = 1.30\\text{ m}$\n'
                '- Full Supply Level (FSL): Upstream = $218.30\\text{ m}$, Downstream = $217.00\\text{ m}$\n'
                '- Full Supply Depth (FSD): Upstream = $1.80\\text{ m}$, Downstream = $1.80\\text{ m}$\n'
                '- Bed Width: Upstream = $26.00\\text{ m}$, Downstream = $26.00\\text{ m}$\n'
                '- Bed Level: Upstream = $216.50\\text{ m}$, Downstream = $215.20\\text{ m}$\n'
                "- Bligh's Creep Coefficient: $C = 8$",
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Crest Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $15\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed width ($B$) = '
                '$23.0\\text{ m}$</li>\n'
                '  <li>Crest length ($L$):\n'
                '    $$L = B = 23.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity ($q$):\n'
                '    $$q = \\frac{Q}{L} = \\frac{15}{23} = 0.652\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$): Using Sarda fall equation $Q = 1.835 L H^{3/2}$:\n'
                '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.652}{1.835}\\right)^{2/3} = '
                '(0.3553)^{2/3} = \\mathbf{0.502\\text{ m} \\approx 0.50\\text{ m}}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 0.50 = \\mathbf{288.40\\text{ m}}$$</li>\n'
                '  <li>Height of crest above u/s bed ($d$):\n'
                '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 288.40 - 287.30 = 1.10\\text{ m}$$</li>\n'
                '  <li>Crest Dimensions:\n'
                '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.50 + 1.10} = 0.55 \\sqrt{1.60} = '
                '0.55 \\times 1.265 = \\mathbf{0.70\\text{ m}}$$\n'
                '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.70 + \\frac{1.10}{8} = 0.70 + 0.138 = '
                '\\mathbf{0.84\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Cistern Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Length of Cistern ($L_c$):\n'
                '    $$L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.3 \\times 1.6} = 5 \\sqrt{2.08} = 5 \\times 1.442 = '
                '\\mathbf{7.21\\text{ m} \\approx 7.25\\text{ m}}$$</li>\n'
                '  <li>Cistern depression below d/s bed level ($x$):\n'
                '    $$x = \\frac{1}{4}(H_L \\cdot y)^{2/3} = \\frac{1}{4}(1.3 \\times 1.6)^{2/3} = '
                '\\frac{1}{4}(2.08)^{2/3} = 0.25 \\times 1.629 = \\mathbf{0.41\\text{ m}}$$</li>\n'
                '  <li>Cistern Bed Level:\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.41 = \\mathbf{285.59\\text{ '
                'm}}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>3. Impervious Floor Length by Bligh's Creep Theory:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Maximum static seepage head ($H_L$) = $1.3\\text{ m}$; Bligh coefficient ($C$) = $12$</li>\n'
                '  <li>Total creep length required:\n'
                '    $$L_{creep} = C \\cdot H_L = 12 \\times 1.3 = 15.60\\text{ m}$$</li>\n'
                '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.5\\text{ m}$):\n'
                '    $$L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}, \\quad L_{v2} = 2 d_2 = 2 \\times 1.5 = '
                '3.0\\text{ m}$$\n'
                '    $$L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2(1.0 + 1.5) = 5.00\\text{ m}$$</li>\n'
                '  <li>Horizontal floor length required:\n'
                '    $$L_{floor} = L_{creep} - L_{vertical} = 15.60 - 5.00 = 10.60\\text{ m}$$</li>\n'
                '  <li>Layout: Provide $L_{u/s} = 3.5\\text{ m}$ upstream horizontal floor and $L_c = 7.25\\text{ m}$ '
                'cistern floor:\n'
                '    $$L_{provided} = L_{u/s} + L_c = 3.50 + 7.25 = 10.75\\text{ m} > L_{floor} = 10.60\\text{ m} '
                '\\quad (\\mathbf{Safe})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute head over crest H = 0.50 m, Crest Level = 288.40 m, and crest height d = 1.10 m.',
                         'Determine top width Bt = 0.70 m and base width Bb = 0.84 m.',
                         'Size cistern: length Lc = 7.25 m and depth x = 0.41 m (Bed RL 285.59 m).',
                         'Calculate Bligh creep length L = 12 * 1.3 = 15.6 m, requiring 10.6 m horizontal floor.',
                         'Provide 3.5 m u/s floor and 7.25 m d/s cistern floor = 10.75 m (safe against Bligh creep).'],
    'topic': 'Sarda Type Canal Fall Design',
    'topic_id': 'dhs_sarda_canal_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_straight_glacis_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Crest Design for $Q = 40\\text{ m}^3/\\text{s}$:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $40\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed '
                          'width ($B$) = $23.0\\text{ m}$</li>\n'
                          '  <li>Full supply depth ($y$) = $1.6\\text{ m}$; Bed Level U/S = $287.30\\text{ m}$, D/S = '
                          '$286.00\\text{ m}$</li>\n'
                          '  <li>Since unflumed, clear crest length:\n'
                          '    $$L = B = 23.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{40}{23} = 1.739\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$) for broad-crested weir ($Q = 1.705 L H^{3/2}$):\n'
                          '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{1.739}{1.705}\\right)^{2/3} '
                          '= (1.020)^{2/3} = \\mathbf{1.013\\text{ m} \\approx 1.01\\text{ m}}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 1.01 = \\mathbf{287.89\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($h_c$):\n'
                          '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 287.89 - 287.30 = 0.59\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Width ($B_c$):\n'
                          '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(1.01 + 0.59) = \\frac{2}{3}(1.60) = '
                          '\\mathbf{1.07\\text{ m} \\approx 1.10\\text{ m}}$$</li>\n'
                          '  <li>Glacis slope: Provide $2.5\\text{H}:1\\text{V}$ straight slope connecting crest to '
                          'cistern.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Hydraulic Jump & Cistern Sizing:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Available specific energy head at jump foot:\n'
                          '    $$E_0 = H_L + H = 1.30 + 1.01 = 2.31\\text{ m}$$</li>\n'
                          '  <li>Pre-jump velocity and depth (with trial $0.5 y_1 \\approx 0.20\\text{ m}$):\n'
                          '    $$V_1 \\approx \\sqrt{2g(E_0 - 0.5 y_1)} = \\sqrt{2 \\times 9.81 \\times (2.31 - 0.20)} '
                          '= \\sqrt{41.4} = 6.43\\text{ m/s}$$\n'
                          '    $$y_1 = \\frac{q}{V_1} = \\frac{1.739}{6.43} = \\mathbf{0.270\\text{ m}}$$</li>\n'
                          '  <li>Froude Number ($Fr_1$):\n'
                          '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{6.43}{\\sqrt{9.81 \\times 0.270}} = '
                          '\\frac{6.43}{1.627} = 3.95$$</li>\n'
                          "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                          '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = '
                          '\\frac{0.270}{2}\\left(\\sqrt{1 + 8(3.95)^2} - 1\\right) = 0.135 \\times (\\sqrt{125.8} - '
                          '1) = 0.135 \\times 10.21 = \\mathbf{1.38\\text{ m}}$$</li>\n'
                          '  <li>Length of Cistern ($L_c$):\n'
                          '    $$L_c = 5(y_2 - y_1) = 5(1.38 - 0.27) = 5 \\times 1.11 = \\mathbf{5.55\\text{ m} '
                          '\\approx 6.0\\text{ m}}$$</li>\n'
                          '  <li>Depression of Cistern Bed ($x$):\n'
                          '    $$\\Delta y = y_2 - y = 1.38 - 1.60 = -0.22\\text{ m} \\implies \\text{Adopt minimum '
                          'depression } x = 0.30\\text{ m}$$\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.30 = '
                          '\\mathbf{285.70\\text{ m}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q3_b',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (b) [OR]',
    'qno': 'Q.3 (b) [OR]',
    'question': 'Design an **Unflumed Non-Metered Straight Glacis Type Fall**:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Crest dimensions, crest level, and glacis profile.\n'
                '2. Cistern dimensions and energy dissipation blocks using data of Q.3 (a) with discharge $Q = '
                '25\\text{ m}^3/\\text{s}$.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Crest Design for $Q = 40\\text{ m}^3/\\text{s}$:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $40\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.3\\text{ m}$; Bed width ($B$) = '
                '$23.0\\text{ m}$</li>\n'
                '  <li>Full supply depth ($y$) = $1.6\\text{ m}$; Bed Level U/S = $287.30\\text{ m}$, D/S = '
                '$286.00\\text{ m}$</li>\n'
                '  <li>Since unflumed, clear crest length:\n'
                '    $$L = B = 23.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity:\n'
                '    $$q = \\frac{Q}{L} = \\frac{40}{23} = 1.739\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$) for broad-crested weir ($Q = 1.705 L H^{3/2}$):\n'
                '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{1.739}{1.705}\\right)^{2/3} = '
                '(1.020)^{2/3} = \\mathbf{1.013\\text{ m} \\approx 1.01\\text{ m}}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 288.90 - 1.01 = \\mathbf{287.89\\text{ m}}$$</li>\n'
                '  <li>Height of crest above u/s bed ($h_c$):\n'
                '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 287.89 - 287.30 = 0.59\\text{ m}$$</li>\n'
                '  <li>Crest Width ($B_c$):\n'
                '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(1.01 + 0.59) = \\frac{2}{3}(1.60) = '
                '\\mathbf{1.07\\text{ m} \\approx 1.10\\text{ m}}$$</li>\n'
                '  <li>Glacis slope: Provide $2.5\\text{H}:1\\text{V}$ straight slope connecting crest to '
                'cistern.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Hydraulic Jump & Cistern Sizing:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Available specific energy head at jump foot:\n'
                '    $$E_0 = H_L + H = 1.30 + 1.01 = 2.31\\text{ m}$$</li>\n'
                '  <li>Pre-jump velocity and depth (with trial $0.5 y_1 \\approx 0.20\\text{ m}$):\n'
                '    $$V_1 \\approx \\sqrt{2g(E_0 - 0.5 y_1)} = \\sqrt{2 \\times 9.81 \\times (2.31 - 0.20)} = '
                '\\sqrt{41.4} = 6.43\\text{ m/s}$$\n'
                '    $$y_1 = \\frac{q}{V_1} = \\frac{1.739}{6.43} = \\mathbf{0.270\\text{ m}}$$</li>\n'
                '  <li>Froude Number ($Fr_1$):\n'
                '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{6.43}{\\sqrt{9.81 \\times 0.270}} = '
                '\\frac{6.43}{1.627} = 3.95$$</li>\n'
                "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = \\frac{0.270}{2}\\left(\\sqrt{1 + '
                '8(3.95)^2} - 1\\right) = 0.135 \\times (\\sqrt{125.8} - 1) = 0.135 \\times 10.21 = '
                '\\mathbf{1.38\\text{ m}}$$</li>\n'
                '  <li>Length of Cistern ($L_c$):\n'
                '    $$L_c = 5(y_2 - y_1) = 5(1.38 - 0.27) = 5 \\times 1.11 = \\mathbf{5.55\\text{ m} \\approx '
                '6.0\\text{ m}}$$</li>\n'
                '  <li>Depression of Cistern Bed ($x$):\n'
                '    $$\\Delta y = y_2 - y = 1.38 - 1.60 = -0.22\\text{ m} \\implies \\text{Adopt minimum depression } '
                'x = 0.30\\text{ m}$$\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 286.00 - 0.30 = \\mathbf{285.70\\text{ '
                'm}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate head over crest H = 1.01 m for q = 1.739 cumecs/m.',
                         'Determine Crest Level = 287.89 m and crest height = 0.59 m.',
                         'Set crest width Bc = 1.10 m with 2.5:1 straight d/s glacis.',
                         'Compute pre-jump depth y1 = 0.27 m, Fr1 = 3.95, and sequent depth y2 = 1.38 m.',
                         'Size cistern: length Lc = 6.0 m and depressed bed RL = 285.70 m.'],
    'topic': 'Straight Glacis Non-Metered Canal Fall Design',
    'topic_id': 'dhs_straight_glacis_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2024},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_canal_transitions_hinds',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': "<strong>1. Core Concept of Hind's Method:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          "  <li>Julian Hinds' method designs canal transitions (contraction and expansion) by "
                          'establishing smooth, parabolic water surface profiles and matching total energy lines while '
                          'accounting for eddy head losses.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Stepwise Design Procedure:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Step 1: Determine Normal & Flumed Hydraulic Parameters:</strong>\n'
                          '    <br>Obtain discharge $Q$, normal channel bed width $B_n$, depth $y_n$, area $A_n$, '
                          'velocity $V_n$, velocity head $h_{vn} = \\frac{V_n^2}{2g}$, and throat flumed parameters '
                          '$B_f, y_f, A_f, V_f, h_{vf}$.</li>\n'
                          '  <li><strong>Step 2: Fix Transition Lengths:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Contraction length: Splay angle $\\le 2:1$ (approx $26.5^\\circ$ to $30^\\circ$), '
                          'so $L_c \\approx 2(B_n - B_f)$.</li>\n'
                          '      <li>Expansion length: Flatter splay angle $\\le 3:1$ (approx $14^\\circ$ to '
                          '$18^\\circ$), so $L_e \\approx 3(B_n - B_f)$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 3: Account for Head Losses:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Contraction loss: $h_{Lc} = 0.10(h_{vf} - h_{vn})$.</li>\n'
                          '      <li>Expansion loss: $h_{Le} = 0.20(h_{vf} - h_{vn})$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 4: Establish Water Surface Profile:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Assume two reversed parabolas meeting tangentially at the transition mid-length '
                          '($x = L/2$).</li>\n'
                          '      <li>Drop in water surface at any distance $x$ from normal section ($x \\le L/2$):\n'
                          '        $$y = 2 \\Delta H \\left(\\frac{x}{L}\\right)^2$$</li>\n'
                          '      <li>For second half ($x > L/2$):\n'
                          '        $$y = \\Delta H - 2 \\Delta H \\left(\\frac{L - x}{L}\\right)^2$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 5: Compute Velocity Head & Bed Width at Each Section:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At each section $x$, compute TEL by deducting accumulated loss from u/s TEL: '
                          '$\\text{TEL}_x = \\text{TEL}_{u/s} - \\sum h_L$.</li>\n'
                          '      <li>Velocity head $h_{vx} = \\text{TEL}_x - \\text{WSL}_x$.</li>\n'
                          '      <li>Calculate velocity $V_x = \\sqrt{2g h_{vx}}$, cross-sectional area $A_x = Q / '
                          'V_x$, and bed width $B_x = \\frac{A_x}{y_x} - m y_x$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q3_c',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (c)',
    'qno': 'Q.3 (c)',
    'question': "Transition Design using Hind's Method:\n"
                '\n'
                '**Stepwise Procedure:**\n'
                '1. Surface contraction and expansion principles (energy conservation).\n'
                '2. Calculation of water surface profile, bed elevation changes, and wall curvature equations.',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': "<strong>1. Core Concept of Hind's Method:</strong><br>\n"
                '<ul class="sol-list">\n'
                "  <li>Julian Hinds' method designs canal transitions (contraction and expansion) by establishing "
                'smooth, parabolic water surface profiles and matching total energy lines while accounting for eddy '
                'head losses.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Stepwise Design Procedure:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Step 1: Determine Normal & Flumed Hydraulic Parameters:</strong>\n'
                '    <br>Obtain discharge $Q$, normal channel bed width $B_n$, depth $y_n$, area $A_n$, velocity '
                '$V_n$, velocity head $h_{vn} = \\frac{V_n^2}{2g}$, and throat flumed parameters $B_f, y_f, A_f, V_f, '
                'h_{vf}$.</li>\n'
                '  <li><strong>Step 2: Fix Transition Lengths:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Contraction length: Splay angle $\\le 2:1$ (approx $26.5^\\circ$ to $30^\\circ$), so $L_c '
                '\\approx 2(B_n - B_f)$.</li>\n'
                '      <li>Expansion length: Flatter splay angle $\\le 3:1$ (approx $14^\\circ$ to $18^\\circ$), so '
                '$L_e \\approx 3(B_n - B_f)$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 3: Account for Head Losses:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Contraction loss: $h_{Lc} = 0.10(h_{vf} - h_{vn})$.</li>\n'
                '      <li>Expansion loss: $h_{Le} = 0.20(h_{vf} - h_{vn})$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 4: Establish Water Surface Profile:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Assume two reversed parabolas meeting tangentially at the transition mid-length ($x = '
                'L/2$).</li>\n'
                '      <li>Drop in water surface at any distance $x$ from normal section ($x \\le L/2$):\n'
                '        $$y = 2 \\Delta H \\left(\\frac{x}{L}\\right)^2$$</li>\n'
                '      <li>For second half ($x > L/2$):\n'
                '        $$y = \\Delta H - 2 \\Delta H \\left(\\frac{L - x}{L}\\right)^2$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 5: Compute Velocity Head & Bed Width at Each Section:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At each section $x$, compute TEL by deducting accumulated loss from u/s TEL: $\\text{TEL}_x '
                '= \\text{TEL}_{u/s} - \\sum h_L$.</li>\n'
                '      <li>Velocity head $h_{vx} = \\text{TEL}_x - \\text{WSL}_x$.</li>\n'
                '      <li>Calculate velocity $V_x = \\sqrt{2g h_{vx}}$, cross-sectional area $A_x = Q / V_x$, and bed '
                'width $B_x = \\frac{A_x}{y_x} - m y_x$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Step 1: Compute hydraulic parameters (Bn, yn, Vn, hvn vs Bf, yf, Vf, hvf).',
                         'Step 2: Splay angles: 2:1 for contraction, 3:1 for expansion.',
                         'Step 3: Head losses: 0.10*dhv for contraction, 0.20*dhv for expansion.',
                         'Step 4: Formulate reversed parabolic water surface profile meeting tangentially at '
                         'mid-point.',
                         'Step 5: Deduce TELx, calculate hvx, Vx, Ax, and bed width Bx at successive intervals.'],
    'topic': "Canal Fluming & Transitions: Hind's Method",
    'topic_id': 'dhs_canal_transitions_hinds',
    'type': 'Theory / Stepwise Procedure',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_energy_dissipaters_types',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Contrast between Ski-Jump & Flip / Roller Buckets:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Trajectory Mechanism:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Ski-Jump Bucket:</em> The bucket lip deflects the high-velocity sheet upward '
                          'into an aerial parabolic trajectory. Energy is dissipated by air friction and jet breakup '
                          'in flight, with impact occurring far downstream in a pre-formed plunge pool.</li>\n'
                          '      <li><em>Flip / Roller Bucket:</em> Flow creates two rolling cylindrical rollers (a '
                          'clockwise surface roller above the bucket and an anticlockwise ground roller downstream) '
                          'that dissipate energy within the water body.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Tailwater Relationship:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Ski-Jump Bucket:</em> Functions when the tailwater depth is '
                          '<strong>low</strong> (tailwater level is below the bucket lip elevation), so the jet freely '
                          'launches into the air.</li>\n'
                          '      <li><em>Roller Bucket:</em> Functions when tailwater depth is <strong>high</strong> '
                          '(deep tailwater submerging the bucket lip by at least $1.1\\text{ to }1.4$ times sequent '
                          'depth $y_2$).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Bed Scour Action:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Ski-Jump Bucket:</em> The impact plunge occurs $50\\text{--}150\\text{ m}$ '
                          'away from the dam toe, keeping the toe completely free of scour.</li>\n'
                          '      <li><em>Roller Bucket:</em> The ground roller pulls loose river bed material toward '
                          'the bucket lip; if improperly designed, this causes abrasion and churning.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Recommended Engineering Situations:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Ski-Jump Bucket is Recommended when:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>The river bed downstream consists of hard, sound, erosion-resistant massive rock '
                          '(granite/basalt).</li>\n'
                          '      <li>The tailwater depth is significantly lower than the required sequent depth '
                          '($y_{tw} \\ll y_2$), making a hydraulic jump stilling basin uneconomical.</li>\n'
                          '      <li>The spillway operates under medium to very high heads ($H > 30\\text{ m}$).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Flip / Roller Bucket is Recommended when:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>The tailwater depth is much deeper than sequent depth ($y_{tw} > 1.2 y_2$).</li>\n'
                          '      <li>River bed downstream is moderately strong rock that cannot tolerate high-velocity '
                          'surface impact.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q4_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (a)',
    'qno': 'Q.4 (a)',
    'question': 'Differentiate between Ski-Jump Type and Flip Type Trajectory Bucket Dissipaters:\n'
                '\n'
                '**Comparison Points:**\n'
                '1. Hydraulic behavior, jet trajectory, and tailwater depth independence.\n'
                '2. Scour hole formation, aeration requirements, and recommended site geological conditions.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Contrast between Ski-Jump & Flip / Roller Buckets:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Trajectory Mechanism:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Ski-Jump Bucket:</em> The bucket lip deflects the high-velocity sheet upward into an '
                'aerial parabolic trajectory. Energy is dissipated by air friction and jet breakup in flight, with '
                'impact occurring far downstream in a pre-formed plunge pool.</li>\n'
                '      <li><em>Flip / Roller Bucket:</em> Flow creates two rolling cylindrical rollers (a clockwise '
                'surface roller above the bucket and an anticlockwise ground roller downstream) that dissipate energy '
                'within the water body.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Tailwater Relationship:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Ski-Jump Bucket:</em> Functions when the tailwater depth is <strong>low</strong> '
                '(tailwater level is below the bucket lip elevation), so the jet freely launches into the air.</li>\n'
                '      <li><em>Roller Bucket:</em> Functions when tailwater depth is <strong>high</strong> (deep '
                'tailwater submerging the bucket lip by at least $1.1\\text{ to }1.4$ times sequent depth '
                '$y_2$).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Bed Scour Action:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Ski-Jump Bucket:</em> The impact plunge occurs $50\\text{--}150\\text{ m}$ away from '
                'the dam toe, keeping the toe completely free of scour.</li>\n'
                '      <li><em>Roller Bucket:</em> The ground roller pulls loose river bed material toward the bucket '
                'lip; if improperly designed, this causes abrasion and churning.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Recommended Engineering Situations:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Ski-Jump Bucket is Recommended when:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>The river bed downstream consists of hard, sound, erosion-resistant massive rock '
                '(granite/basalt).</li>\n'
                '      <li>The tailwater depth is significantly lower than the required sequent depth ($y_{tw} \\ll '
                'y_2$), making a hydraulic jump stilling basin uneconomical.</li>\n'
                '      <li>The spillway operates under medium to very high heads ($H > 30\\text{ m}$).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Flip / Roller Bucket is Recommended when:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>The tailwater depth is much deeper than sequent depth ($y_{tw} > 1.2 y_2$).</li>\n'
                '      <li>River bed downstream is moderately strong rock that cannot tolerate high-velocity surface '
                'impact.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Differentiate trajectory mechanism: air trajectory plunge vs submerged dual-roller '
                         'dissipation.',
                         'Differentiate tailwater conditions: low tailwater below lip for ski-jump vs deep tailwater '
                         'submergence for roller bucket.',
                         'Compare bed scour impact: far downstream plunge impact vs ground roller bed material '
                         'suction.',
                         'List recommendations: ski-jump for sound bedrock with low tailwater; roller bucket for deep '
                         'tailwater and moderate rock.'],
    'topic': 'Energy Dissipating Devices: Classification & Comparison',
    'topic_id': 'dhs_energy_dissipaters_types',
    'type': 'Theory / Comparison',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_ogee_spillway_downstream_profile',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Design Head ($H_d$) Determination:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Design discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $5$; '
                          'Clear span ($L_{span}$) = $14.0\\text{ m}$</li>\n'
                          '  <li>Total clear crest length ($L$):\n'
                          '    $$L = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                          '  <li>Number of intermediate piers ($N$):\n'
                          '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                          '  <li>Given $K_p = 0.01$, $K_a = 0.10$, and $C_d = 2.21$, effective crest length $L_e$:\n'
                          '    $$L_e = L - 2(N K_p + K_a)H_d = 70.0 - 2(4 \\times 0.01 + 0.10)H_d = 70.0 - 0.28 '
                          'H_d$$</li>\n'
                          '  <li>Discharge equation:\n'
                          '    $$Q = C_d \\cdot L_e \\cdot H_d^{3/2} \\implies 10000 = 2.21 (70.0 - 0.28 H_d) '
                          'H_d^{3/2}$$</li>\n'
                          '  <li>Solving by trial and error using $L_e = 70.0 - 0.28 H_d$ and $Q = C_d L_e '
                          'H_d^{3/2}$:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Try $H_d = 16.0\\text{ m}$: $L_e = 70.0 - 0.28(16) = 65.52\\text{ m} \\implies Q '
                          '= 2.21 \\times 65.52 \\times (16)^{1.5} = 144.8 \\times 64 = 9267\\text{ '
                          'm}^3/\\text{s}$</li>\n'
                          '      <li>Try $H_d = 17.0\\text{ m}$: $L_e = 70.0 - 0.28(17) = 65.24\\text{ m} \\implies Q '
                          '= 2.21 \\times 65.24 \\times (17)^{1.5} = 144.18 \\times 70.09 = 10105\\text{ '
                          'm}^3/\\text{s}$</li>\n'
                          '      <li>Adopt exact: $\\mathbf{H_d = 16.90\\text{ m}}$ (matches $17.0\\text{ m}$ nominal '
                          'design head).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Downstream WES Profile Equation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>With vertical upstream face and $H_d = 16.90\\text{ m}$:\n'
                          '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                          'H_d^{0.85}}$$\n'
                          '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.90)^{0.85} = 2.0 \\times 11.073 = '
                          '22.146$$\n'
                          '    $$\\mathbf{y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{22.146}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Tangent Point ($P_t$) with Downstream Slope '
                          '($0.8\\text{H}:1\\text{V}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Glacis slope ($m = 0.8$):\n'
                          '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                          '  <li>Differentiating $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                          '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                          'x_t^{0.85}}{22.146} = 1.25$$</li>\n'
                          '  <li>Solving for $x_t$ and $y_t$:\n'
                          '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.25 \\times '
                          '22.146}{1.85} = 14.964$$\n'
                          '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (14.964)^{1.1765} \\approx \\mathbf{24.28\\text{ '
                          'm}}$$\n'
                          '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.28)^{1.85}}{22.146} \\approx '
                          '\\mathbf{16.40\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                          '\\frac{x^{1.85}}{22.146}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $x = 0\\text{ m}$: $y = \\frac{0^{1.85}}{22.146} = 0.00\\text{ m}$</li>\n'
                          '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.146} = \\frac{19.64}{22.146} = '
                          '0.89\\text{ m}$</li>\n'
                          '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.146} = \\frac{70.79}{22.146} = '
                          '3.20\\text{ m}$</li>\n'
                          '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.146} = \\frac{150.15}{22.146} = '
                          '6.78\\text{ m}$</li>\n'
                          '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.146} = \\frac{255.27}{22.146} = '
                          '11.53\\text{ m}$</li>\n'
                          '  <li>At $x = 24.28\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.28)^{1.85}}{22.146} '
                          '= 16.40\\text{ m}$ (transitions to slope $0.8\\text{H}:1\\text{V}$).</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q4_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (b)',
    'qno': 'Q.4 (b)',
    'question': 'Design the downstream profile of an **Ogee Spillway**:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. USBR / WES downstream profile coordinates equation ($x^{1.85} = 2 H_d^{0.85} y$).\n'
                '2. Downstream glacis slope and tangent point.\n'
                '\n'
                '**Given Spillway Data:**\n'
                '- Height of Spillway Crest from River Bed: $100.00\\text{ m}$\n'
                '- Number of Spans = $5$ | Clear Span Width = $15.00\\text{ m}$ each\n'
                '- Design Head: $H_d = 12.00\\text{ m}$\n'
                '- Pier Thickness = $3.00\\text{ m}$ (Type-III pier as per IS: 6934-1973)',
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Design Head ($H_d$) Determination:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Design discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $5$; Clear span '
                '($L_{span}$) = $14.0\\text{ m}$</li>\n'
                '  <li>Total clear crest length ($L$):\n'
                '    $$L = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                '  <li>Number of intermediate piers ($N$):\n'
                '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                '  <li>Given $K_p = 0.01$, $K_a = 0.10$, and $C_d = 2.21$, effective crest length $L_e$:\n'
                '    $$L_e = L - 2(N K_p + K_a)H_d = 70.0 - 2(4 \\times 0.01 + 0.10)H_d = 70.0 - 0.28 H_d$$</li>\n'
                '  <li>Discharge equation:\n'
                '    $$Q = C_d \\cdot L_e \\cdot H_d^{3/2} \\implies 10000 = 2.21 (70.0 - 0.28 H_d) H_d^{3/2}$$</li>\n'
                '  <li>Solving by trial and error using $L_e = 70.0 - 0.28 H_d$ and $Q = C_d L_e H_d^{3/2}$:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Try $H_d = 16.0\\text{ m}$: $L_e = 70.0 - 0.28(16) = 65.52\\text{ m} \\implies Q = 2.21 '
                '\\times 65.52 \\times (16)^{1.5} = 144.8 \\times 64 = 9267\\text{ m}^3/\\text{s}$</li>\n'
                '      <li>Try $H_d = 17.0\\text{ m}$: $L_e = 70.0 - 0.28(17) = 65.24\\text{ m} \\implies Q = 2.21 '
                '\\times 65.24 \\times (17)^{1.5} = 144.18 \\times 70.09 = 10105\\text{ m}^3/\\text{s}$</li>\n'
                '      <li>Adopt exact: $\\mathbf{H_d = 16.90\\text{ m}}$ (matches $17.0\\text{ m}$ nominal design '
                'head).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Downstream WES Profile Equation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>With vertical upstream face and $H_d = 16.90\\text{ m}$:\n'
                '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                'H_d^{0.85}}$$\n'
                '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.90)^{0.85} = 2.0 \\times 11.073 = 22.146$$\n'
                '    $$\\mathbf{y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{22.146}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Tangent Point ($P_t$) with Downstream Slope ($0.8\\text{H}:1\\text{V}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Glacis slope ($m = 0.8$):\n'
                '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                '  <li>Differentiating $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                'x_t^{0.85}}{22.146} = 1.25$$</li>\n'
                '  <li>Solving for $x_t$ and $y_t$:\n'
                '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.25 \\times 22.146}{1.85} = '
                '14.964$$\n'
                '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (14.964)^{1.1765} \\approx \\mathbf{24.28\\text{ m}}$$\n'
                '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.28)^{1.85}}{22.146} \\approx '
                '\\mathbf{16.40\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                '\\frac{x^{1.85}}{22.146}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $x = 0\\text{ m}$: $y = \\frac{0^{1.85}}{22.146} = 0.00\\text{ m}$</li>\n'
                '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.146} = \\frac{19.64}{22.146} = 0.89\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.146} = \\frac{70.79}{22.146} = 3.20\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.146} = \\frac{150.15}{22.146} = 6.78\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.146} = \\frac{255.27}{22.146} = 11.53\\text{ '
                'm}$</li>\n'
                '  <li>At $x = 24.28\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.28)^{1.85}}{22.146} = '
                '16.40\\text{ m}$ (transitions to slope $0.8\\text{H}:1\\text{V}$).</li>\n'
                '</ul>',
    'solution_points': [ 'Compute design head Hd = 16.9 m via trial from Q = Cd * Le * Hd^1.5.',
                         'Formulate WES downstream profile equation y = x^1.85 / 22.146.',
                         'Determine tangent point coordinates xt = 24.28 m and yt = 16.40 m for glacis slope 0.8:1.',
                         'Tabulate profile coordinates at 5 m intervals from crest to tangent point.'],
    'topic': 'Ogee Spillway Downstream Profile Design',
    'topic_id': 'dhs_ogee_spillway_downstream_profile',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_ogee_spillway_upstream_profile',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Standard Upstream Profile Parameters (USBR / IS: 6934-1973):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Design Head from Q 4(b) ($H_d$) = $16.90\\text{ m}$ (approx $17.0\\text{ m}$)</li>\n'
                          '  <li>For a vertical upstream face, the upstream crest profile consists of a compound '
                          'circular curve defined by two radii ($R_1$ and $R_2$):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Larger circular radius ($R_1$):\n'
                          '        $$R_1 = 0.50 \\cdot H_d = 0.50 \\times 16.90 = \\mathbf{8.45\\text{ m}}$$</li>\n'
                          '      <li>Smaller circular radius ($R_2$):\n'
                          '        $$R_2 = 0.20 \\cdot H_d = 0.20 \\times 16.90 = \\mathbf{3.38\\text{ m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Horizontal reach of upstream curve ($X_c$):\n'
                          '    $$X_c = 0.27 \\cdot H_d = 0.27 \\times 16.90 = \\mathbf{4.56\\text{ m}}$$</li>\n'
                          '  <li>Vertical drop of upstream curve to vertical face ($Y_c$):\n'
                          '    $$Y_c = 0.126 \\cdot H_d = 0.126 \\times 16.90 = \\mathbf{2.13\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Upstream Profile Coordinates:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The curve starts at the crest ($x = 0, y = 0$) and extends upstream in the $-x$ '
                          'direction:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Transition abscissa between $R_1$ and $R_2$:\n'
                          '        $$x_{trans} = -0.20 \\cdot H_d = -0.20 \\times 16.90 = -3.38\\text{ m}$$\n'
                          '        From $x = 0$ to $x = -3.38\\text{ m}$, the curve follows radius $R_1 = 8.45\\text{ '
                          'm}$ with $y = R_1 - \\sqrt{R_1^2 - x^2}$.</li>\n'
                          '      <li>End abscissa at vertical face:\n'
                          '        $$x_{end} = -X_c = -0.27 \\cdot H_d = -4.56\\text{ m}$$\n'
                          '        From $x = -3.38\\text{ m}$ to $x = -4.56\\text{ m}$, the curve follows radius $R_2 '
                          '= 3.38\\text{ m}$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Offset values ($-x \\to y$ drop below crest):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At $x = -1.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 '
                          '- (-1.0)^2} = 8.45 - 8.391 = 0.059\\text{ m}$</li>\n'
                          '      <li>At $x = -2.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 '
                          '- (-2.0)^2} = 8.45 - 8.210 = 0.240\\text{ m}$</li>\n'
                          '      <li>At $x = -3.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 '
                          '- (-3.0)^2} = 8.45 - 7.900 = 0.550\\text{ m}$</li>\n'
                          '      <li>At $x = -4.0\\text{ m}$ (USBR $R_2$ segment ratio $y/H_d = 0.0648$): $y = '
                          '(y/H_d)\\cdot H_d = 0.0648 \\times 16.90 = 1.095\\text{ m}$</li>\n'
                          '      <li>At $x = -X_c = -4.56\\text{ m}$ (tangent to vertical upstream face): $y = Y_c = '
                          '0.126 \\cdot H_d = 0.126 \\times 16.90 = 2.13\\text{ m}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q4_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (c) [OR]',
    'qno': 'Q.4 (c) [OR]',
    'question': 'Design the Upstream Profile of an Ogee Spillway (using data of Q.4 (b)):\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Upstream elliptical / circular profile coordinates meeting the crest.\n'
                '2. Vertical upstream face transition and offset dimensions.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Standard Upstream Profile Parameters (USBR / IS: 6934-1973):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Design Head from Q 4(b) ($H_d$) = $16.90\\text{ m}$ (approx $17.0\\text{ m}$)</li>\n'
                '  <li>For a vertical upstream face, the upstream crest profile consists of a compound circular curve '
                'defined by two radii ($R_1$ and $R_2$):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Larger circular radius ($R_1$):\n'
                '        $$R_1 = 0.50 \\cdot H_d = 0.50 \\times 16.90 = \\mathbf{8.45\\text{ m}}$$</li>\n'
                '      <li>Smaller circular radius ($R_2$):\n'
                '        $$R_2 = 0.20 \\cdot H_d = 0.20 \\times 16.90 = \\mathbf{3.38\\text{ m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Horizontal reach of upstream curve ($X_c$):\n'
                '    $$X_c = 0.27 \\cdot H_d = 0.27 \\times 16.90 = \\mathbf{4.56\\text{ m}}$$</li>\n'
                '  <li>Vertical drop of upstream curve to vertical face ($Y_c$):\n'
                '    $$Y_c = 0.126 \\cdot H_d = 0.126 \\times 16.90 = \\mathbf{2.13\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Upstream Profile Coordinates:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The curve starts at the crest ($x = 0, y = 0$) and extends upstream in the $-x$ direction:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Transition abscissa between $R_1$ and $R_2$:\n'
                '        $$x_{trans} = -0.20 \\cdot H_d = -0.20 \\times 16.90 = -3.38\\text{ m}$$\n'
                '        From $x = 0$ to $x = -3.38\\text{ m}$, the curve follows radius $R_1 = 8.45\\text{ m}$ with '
                '$y = R_1 - \\sqrt{R_1^2 - x^2}$.</li>\n'
                '      <li>End abscissa at vertical face:\n'
                '        $$x_{end} = -X_c = -0.27 \\cdot H_d = -4.56\\text{ m}$$\n'
                '        From $x = -3.38\\text{ m}$ to $x = -4.56\\text{ m}$, the curve follows radius $R_2 = '
                '3.38\\text{ m}$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Offset values ($-x \\to y$ drop below crest):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At $x = -1.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 - '
                '(-1.0)^2} = 8.45 - 8.391 = 0.059\\text{ m}$</li>\n'
                '      <li>At $x = -2.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 - '
                '(-2.0)^2} = 8.45 - 8.210 = 0.240\\text{ m}$</li>\n'
                '      <li>At $x = -3.0\\text{ m}$: $y = R_1 - \\sqrt{R_1^2 - x^2} = 8.45 - \\sqrt{(8.45)^2 - '
                '(-3.0)^2} = 8.45 - 7.900 = 0.550\\text{ m}$</li>\n'
                '      <li>At $x = -4.0\\text{ m}$ (USBR $R_2$ segment ratio $y/H_d = 0.0648$): $y = (y/H_d)\\cdot H_d '
                '= 0.0648 \\times 16.90 = 1.095\\text{ m}$</li>\n'
                '      <li>At $x = -X_c = -4.56\\text{ m}$ (tangent to vertical upstream face): $y = Y_c = 0.126 '
                '\\cdot H_d = 0.126 \\times 16.90 = 2.13\\text{ m}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'State USBR/IS 6934 parameters for vertical u/s face with Hd = 16.9 m.',
                         'Calculate radii R1 = 0.50*Hd = 8.45 m and R2 = 0.20*Hd = 3.38 m.',
                         'Determine limits: Xc = 0.27*Hd = 4.56 m and Yc = 0.126*Hd = 2.13 m.',
                         'Provide offset coordinates table terminating tangentially at vertical upstream face.'],
    'topic': 'Ogee Spillway Upstream Profile Design',
    'topic_id': 'dhs_ogee_spillway_upstream_profile',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_stability',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Given Cross-Section & Material Parameters (Figure-1):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Dam Elevations & Heights:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Dam Crest El. = $152.00\\text{ m}$, Base El. = $100.00\\text{ m}$:\n'
                          '        $$H = \\text{Dam Crest El.} - \\text{Base El.} = 152.00 - 100.00 = '
                          '\\mathbf{52.00\\text{ m}}$$</li>\n'
                          '      <li>Maximum Water Level (MWL) = $150.00\\text{ m}$:\n'
                          '        $$h = \\text{MWL} - \\text{Base El.} = 150.00 - 100.00 = \\mathbf{50.00\\text{ '
                          'm}}$$</li>\n'
                          '      <li>Tailwater Level (TWL) = $110.00\\text{ m}$:\n'
                          "        $$h' = \\text{TWL} - \\text{Base El.} = 110.00 - 100.00 = \\mathbf{10.00\\text{ "
                          'm}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Width Dimensions:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Crest Top Width $a = \\mathbf{10.00\\text{ m}}$; U/S batter $b_1 = 7.50\\text{ '
                          'm}$; D/S triangle $b_3 = 38.50\\text{ m}$; D/S toe step $b_4 = 10.00\\text{ m}$</li>\n'
                          '      <li>Total Base Width ($B$):\n'
                          '        $$B = b_1 + a + b_3 + b_4 = 7.50 + 10.00 + 38.50 + 10.00 = \\mathbf{66.00\\text{ '
                          'm}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Material & Engineering Constants:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Unit weight of concrete: $\\gamma_c = 24.0\\text{ kN/m}^3$; Unit weight of water: '
                          '$\\gamma_w = 9.81\\text{ kN/m}^3$</li>\n'
                          '      <li>Coefficient of static friction: $\\mu = 0.75$; Joint shear bond strength: $q = '
                          '1400\\text{ kN/m}^2$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Geometric Block Breakdown & Restoring Weight Calculations (Unit $1\\text{ m}$ '
                          'width):</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 11%;">Block</th>\n'
                          '      <th style="width: 24%;">Description & Dimensions</th>\n'
                          '      <th style="width: 23%;">Vertical Weight ($W$)</th>\n'
                          '      <th style="width: 21%;">Lever Arm from Toe ($\\bar{x}$)</th>\n'
                          '      <th style="width: 21%;">Resisting Moment ($M_R = W \\cdot \\bar{x}$)</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 1</strong></td>\n'
                          '      <td>U/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_1 = '
                          '7.5\\text{ m}$, $h = 50.0\\text{ m}$</span></td>\n'
                          '      <td>$W_1 = \\frac{1}{2} b_1 h \\gamma_c$<br>$= \\frac{1}{2}(7.5)(50)(24) = '
                          '\\mathbf{4500\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_1 = B - \\frac{2}{3} b_1$<br>$= 66 - \\frac{2}{3}(7.5) = '
                          '\\mathbf{61.0\\text{ m}}$</td>\n'
                          '      <td>$M_{R1} = W_1 \\cdot \\bar{x}_1$<br>$= 4500 \\times 61.0 = \\mathbf{274500\\text{ '
                          'kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 2</strong></td>\n'
                          '      <td>Vertical Crest Rectangle<br><span class="text-xs text-muted-foreground">$a = '
                          '10.0\\text{ m}$, $H = 52.0\\text{ m}$</span></td>\n'
                          '      <td>$W_2 = a \\cdot H \\cdot \\gamma_c$<br>$= (10)(52)(24) = \\mathbf{12480\\text{ '
                          'kN}}$</td>\n'
                          '      <td>$\\bar{x}_2 = B - b_1 - \\frac{a}{2}$<br>$= 66 - 7.5 - 5.0 = \\mathbf{53.5\\text{ '
                          'm}}$</td>\n'
                          '      <td>$M_{R2} = W_2 \\cdot \\bar{x}_2$<br>$= 12480 \\times 53.5 = '
                          '\\mathbf{667680\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 3</strong></td>\n'
                          '      <td>D/S Main Triangle<br><span class="text-xs text-muted-foreground">$b_3 = '
                          '38.5\\text{ m}$, $H = 52.0\\text{ m}$</span></td>\n'
                          '      <td>$W_3 = \\frac{1}{2} b_3 H \\gamma_c$<br>$= \\frac{1}{2}(38.5)(52)(24) = '
                          '\\mathbf{24024\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_3 = b_4 + \\frac{2}{3} b_3$<br>$= 10.0 + \\frac{2}{3}(38.5) = '
                          '\\mathbf{35.67\\text{ m}}$</td>\n'
                          '      <td>$M_{R3} = W_3 \\cdot \\bar{x}_3$<br>$= 24024 \\times 35.67 = '
                          '\\mathbf{856936\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 4</strong></td>\n'
                          '      <td>D/S Toe Step Rectangle<br><span class="text-xs text-muted-foreground">$b_4 = '
                          "10.0\\text{ m}$, $h' = 10.0\\text{ m}$</span></td>\n"
                          "      <td>$W_4 = b_4 \\cdot h' \\cdot \\gamma_c$<br>$= (10)(10)(24) = \\mathbf{2400\\text{ "
                          'kN}}$</td>\n'
                          '      <td>$\\bar{x}_4 = \\frac{b_4}{2}$<br>$= \\frac{10.0}{2} = \\mathbf{5.0\\text{ '
                          'm}}$</td>\n'
                          '      <td>$M_{R4} = W_4 \\cdot \\bar{x}_4$<br>$= 2400 \\times 5.0 = \\mathbf{12000\\text{ '
                          'kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 5</strong></td>\n'
                          '      <td>U/S Water over Slope<br><span class="text-xs text-muted-foreground">$b_1 = '
                          '7.5\\text{ m}$, $h = 50.0\\text{ m}$</span></td>\n'
                          '      <td>$W_w = \\frac{1}{2} b_1 h \\gamma_w$<br>$= \\frac{1}{2}(7.5)(50)(9.81) = '
                          '\\mathbf{1839.4\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_w = B - \\frac{1}{3} b_1$<br>$= 66 - \\frac{1}{3}(7.5) = '
                          '\\mathbf{63.5\\text{ m}}$</td>\n'
                          '      <td>$M_{Rw} = W_w \\cdot \\bar{x}_w$<br>$= 1839.4 \\times 63.5 = '
                          '\\mathbf{116802\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr class="sol-table-total font-bold">\n'
                          '      <td colspan="2"><strong>Total Restoring:</strong></td>\n'
                          '      <td><strong>$\\sum W = \\sum W_i = 45243.4\\text{ kN}$</strong></td>\n'
                          '      <td>—</td>\n'
                          '      <td><strong>$\\sum M_R = \\sum M_{Ri} = 1927918\\text{ '
                          'kN}\\cdot\\text{m}$</strong></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>\n'
                          '\n'
                          '<strong>3. Hydrostatic Thrust and Normal Uplift Forces:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Upstream Horizontal Water Thrust ($P_w$):</strong>\n'
                          '    $$P_w = \\frac{1}{2} \\gamma_w h^2 = 0.5 \\times 9.81 \\times (50.0)^2 = '
                          '\\mathbf{12262.5\\text{ kN}}$$\n'
                          '    $$\\bar{y}_w = \\frac{h}{3} = \\frac{50.0}{3} = 16.67\\text{ m} \\implies M_{Ow} = P_w '
                          '\\times \\bar{y}_w = 12262.5 \\times 16.67 = \\mathbf{204416\\text{ '
                          'kN}\\cdot\\text{m}}$$</li>\n'
                          '  <li><strong>Downstream Tailwater Thrust ($P_{tw}$ — Resisting):</strong>\n'
                          "    $$P_{tw} = \\frac{1}{2} \\gamma_w (h')^2 = 0.5 \\times 9.81 \\times (10.0)^2 = "
                          '\\mathbf{490.5\\text{ kN}}$$\n'
                          '    $$\\sum H = P_w - P_{tw} = 12262.5 - 490.5 = \\mathbf{11772.0\\text{ kN (acting '
                          'D/S)}}$$</li>\n'
                          '  <li><strong>Normal Uplift Pressure (with drainage gallery at $x_g = 17.5\\text{ m}$ from '
                          'heel):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Head at drainage gallery line:\n'
                          "        $$h_g = h' + \\frac{1}{3}(h - h') = 10.0 + \\frac{50.0 - 10.0}{3} = 10.0 + 13.33 = "
                          '\\mathbf{23.33\\text{ m}}$$</li>\n'
                          '      <li>Uplift trapezoid 1 (Heel to gallery, width $d_1 = 17.5\\text{ m}$):\n'
                          '        $$U_1 = \\frac{1}{2} \\gamma_w (h + h_g) d_1 = 0.5 \\times 9.81 \\times (50.0 + '
                          '23.33) \\times 17.5 = \\mathbf{6296.8\\text{ kN}}$$\n'
                          '        $$M_{U1} = U_1 \\times \\bar{x}_{U1} \\approx 6296.8 \\times 57.0 = '
                          '\\mathbf{358918\\text{ kN}\\cdot\\text{m}} \\quad (\\bar{x}_{U1} \\approx 57.0\\text{ m '
                          'from toe})$$</li>\n'
                          '      <li>Uplift trapezoid 2 (Gallery to toe, width $d_2 = B - d_1 = 66.0 - 17.5 = '
                          '48.5\\text{ m}$):\n'
                          "        $$U_2 = \\frac{1}{2} \\gamma_w (h_g + h') d_2 = 0.5 \\times 9.81 \\times (23.33 + "
                          '10.0) \\times 48.5 = \\mathbf{7935.2\\text{ kN}}$$\n'
                          '        $$M_{U2} = U_2 \\times \\bar{x}_{U2} \\approx 7935.2 \\times 22.5 = '
                          '\\mathbf{178542\\text{ kN}\\cdot\\text{m}} \\quad (\\bar{x}_{U2} \\approx 22.5\\text{ m '
                          'from toe})$$</li>\n'
                          '      <li><strong>Total Uplift Force:</strong> $\\sum U = U_1 + U_2 = 6296.8 + 7935.2 = '
                          '\\mathbf{14232.0\\text{ kN}}$</li>\n'
                          '      <li><strong>Total Overturning Uplift Moment:</strong> $M_U = M_{U1} + M_{U2} = 358918 '
                          '+ 178542 = \\mathbf{537460\\text{ kN}\\cdot\\text{m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Net Vertical Design Force:</strong>\n'
                          '    $$\\sum V = \\sum W - \\sum U = 45243.4 - 14232.0 = \\mathbf{31011.4\\text{ '
                          'kN}}$$</li>\n'
                          '  <li><strong>Total Overturning Moment:</strong>\n'
                          '    $$\\sum M_O = M_{Ow} + M_U = 204416 + 537460 = \\mathbf{741876\\text{ '
                          'kN}\\cdot\\text{m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Factors of Safety Verification Table:</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 25%;">Stability Criterion</th>\n'
                          '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                          '      <th style="width: 15%;">Calculated</th>\n'
                          '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                          '      <th style="width: 10%;">Status</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                          '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{1927918}{741876}$</td>\n'
                          '      <td>$\\mathbf{2.60}$</td>\n'
                          '      <td>$\\ge 1.50$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                          '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 31011.4}{11772.0} = '
                          '\\frac{23258.6}{11772.0}$</td>\n'
                          '      <td>$\\mathbf{1.98}$</td>\n'
                          '      <td>$\\ge 1.00$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                          '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 31011.4) '
                          '+ (66.0 \\times 1400)}{11772.0}$</td>\n'
                          '      <td>$\\mathbf{9.82}$</td>\n'
                          '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>',
    'id': 'dhs_2024_q5_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Perform stability calculations for the Gravity dam shown in Figure-1 under **Reservoir Full and '
                'Normal-Uplift condition**:\n'
                '\n'
                '**Calculate:**\n'
                '1. Factor of Safety against Overturning ($FOS_{\\text{overturning}}$)\n'
                '2. Factor of Safety against Sliding ($FOS_{\\text{sliding}}$)\n'
                '3. Shear Friction Factor ($SFF$)\n'
                '\n'
                '**Given Dam Geometry & Levels (Figure-1):**\n'
                '- Dam Top El. = $152.00\\text{ m}$ | MWL = $150.00\\text{ m}$\n'
                '- Base El. = $100.00\\text{ m}$ | TWL = $110.00\\text{ m}$\n'
                '- Top Crest Width = $10.00\\text{ m}$\n'
                '- Base Width = $7.50\\text{ m} + 10.00\\text{ m} + 38.50\\text{ m} + 10.00\\text{ m} = 66.00\\text{ '
                'm}$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Given Cross-Section & Material Parameters (Figure-1):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Dam Elevations & Heights:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Dam Crest El. = $152.00\\text{ m}$, Base El. = $100.00\\text{ m}$:\n'
                '        $$H = \\text{Dam Crest El.} - \\text{Base El.} = 152.00 - 100.00 = \\mathbf{52.00\\text{ '
                'm}}$$</li>\n'
                '      <li>Maximum Water Level (MWL) = $150.00\\text{ m}$:\n'
                '        $$h = \\text{MWL} - \\text{Base El.} = 150.00 - 100.00 = \\mathbf{50.00\\text{ m}}$$</li>\n'
                '      <li>Tailwater Level (TWL) = $110.00\\text{ m}$:\n'
                "        $$h' = \\text{TWL} - \\text{Base El.} = 110.00 - 100.00 = \\mathbf{10.00\\text{ m}}$$</li>\n"
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Width Dimensions:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Crest Top Width $a = \\mathbf{10.00\\text{ m}}$; U/S batter $b_1 = 7.50\\text{ m}$; D/S '
                'triangle $b_3 = 38.50\\text{ m}$; D/S toe step $b_4 = 10.00\\text{ m}$</li>\n'
                '      <li>Total Base Width ($B$):\n'
                '        $$B = b_1 + a + b_3 + b_4 = 7.50 + 10.00 + 38.50 + 10.00 = \\mathbf{66.00\\text{ m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Material & Engineering Constants:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Unit weight of concrete: $\\gamma_c = 24.0\\text{ kN/m}^3$; Unit weight of water: '
                '$\\gamma_w = 9.81\\text{ kN/m}^3$</li>\n'
                '      <li>Coefficient of static friction: $\\mu = 0.75$; Joint shear bond strength: $q = 1400\\text{ '
                'kN/m}^2$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Geometric Block Breakdown & Restoring Weight Calculations (Unit $1\\text{ m}$ '
                'width):</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 11%;">Block</th>\n'
                '      <th style="width: 24%;">Description & Dimensions</th>\n'
                '      <th style="width: 23%;">Vertical Weight ($W$)</th>\n'
                '      <th style="width: 21%;">Lever Arm from Toe ($\\bar{x}$)</th>\n'
                '      <th style="width: 21%;">Resisting Moment ($M_R = W \\cdot \\bar{x}$)</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Block 1</strong></td>\n'
                '      <td>U/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_1 = 7.5\\text{ m}$, '
                '$h = 50.0\\text{ m}$</span></td>\n'
                '      <td>$W_1 = \\frac{1}{2} b_1 h \\gamma_c$<br>$= \\frac{1}{2}(7.5)(50)(24) = \\mathbf{4500\\text{ '
                'kN}}$</td>\n'
                '      <td>$\\bar{x}_1 = B - \\frac{2}{3} b_1$<br>$= 66 - \\frac{2}{3}(7.5) = \\mathbf{61.0\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{R1} = W_1 \\cdot \\bar{x}_1$<br>$= 4500 \\times 61.0 = \\mathbf{274500\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 2</strong></td>\n'
                '      <td>Vertical Crest Rectangle<br><span class="text-xs text-muted-foreground">$a = 10.0\\text{ '
                'm}$, $H = 52.0\\text{ m}$</span></td>\n'
                '      <td>$W_2 = a \\cdot H \\cdot \\gamma_c$<br>$= (10)(52)(24) = \\mathbf{12480\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_2 = B - b_1 - \\frac{a}{2}$<br>$= 66 - 7.5 - 5.0 = \\mathbf{53.5\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{R2} = W_2 \\cdot \\bar{x}_2$<br>$= 12480 \\times 53.5 = \\mathbf{667680\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 3</strong></td>\n'
                '      <td>D/S Main Triangle<br><span class="text-xs text-muted-foreground">$b_3 = 38.5\\text{ m}$, $H '
                '= 52.0\\text{ m}$</span></td>\n'
                '      <td>$W_3 = \\frac{1}{2} b_3 H \\gamma_c$<br>$= \\frac{1}{2}(38.5)(52)(24) = '
                '\\mathbf{24024\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_3 = b_4 + \\frac{2}{3} b_3$<br>$= 10.0 + \\frac{2}{3}(38.5) = '
                '\\mathbf{35.67\\text{ m}}$</td>\n'
                '      <td>$M_{R3} = W_3 \\cdot \\bar{x}_3$<br>$= 24024 \\times 35.67 = \\mathbf{856936\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 4</strong></td>\n'
                '      <td>D/S Toe Step Rectangle<br><span class="text-xs text-muted-foreground">$b_4 = 10.0\\text{ '
                "m}$, $h' = 10.0\\text{ m}$</span></td>\n"
                "      <td>$W_4 = b_4 \\cdot h' \\cdot \\gamma_c$<br>$= (10)(10)(24) = \\mathbf{2400\\text{ "
                'kN}}$</td>\n'
                '      <td>$\\bar{x}_4 = \\frac{b_4}{2}$<br>$= \\frac{10.0}{2} = \\mathbf{5.0\\text{ m}}$</td>\n'
                '      <td>$M_{R4} = W_4 \\cdot \\bar{x}_4$<br>$= 2400 \\times 5.0 = \\mathbf{12000\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 5</strong></td>\n'
                '      <td>U/S Water over Slope<br><span class="text-xs text-muted-foreground">$b_1 = 7.5\\text{ m}$, '
                '$h = 50.0\\text{ m}$</span></td>\n'
                '      <td>$W_w = \\frac{1}{2} b_1 h \\gamma_w$<br>$= \\frac{1}{2}(7.5)(50)(9.81) = '
                '\\mathbf{1839.4\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_w = B - \\frac{1}{3} b_1$<br>$= 66 - \\frac{1}{3}(7.5) = \\mathbf{63.5\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{Rw} = W_w \\cdot \\bar{x}_w$<br>$= 1839.4 \\times 63.5 = \\mathbf{116802\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr class="sol-table-total font-bold">\n'
                '      <td colspan="2"><strong>Total Restoring:</strong></td>\n'
                '      <td><strong>$\\sum W = \\sum W_i = 45243.4\\text{ kN}$</strong></td>\n'
                '      <td>—</td>\n'
                '      <td><strong>$\\sum M_R = \\sum M_{Ri} = 1927918\\text{ kN}\\cdot\\text{m}$</strong></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>\n'
                '\n'
                '<strong>3. Hydrostatic Thrust and Normal Uplift Forces:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Upstream Horizontal Water Thrust ($P_w$):</strong>\n'
                '    $$P_w = \\frac{1}{2} \\gamma_w h^2 = 0.5 \\times 9.81 \\times (50.0)^2 = \\mathbf{12262.5\\text{ '
                'kN}}$$\n'
                '    $$\\bar{y}_w = \\frac{h}{3} = \\frac{50.0}{3} = 16.67\\text{ m} \\implies M_{Ow} = P_w \\times '
                '\\bar{y}_w = 12262.5 \\times 16.67 = \\mathbf{204416\\text{ kN}\\cdot\\text{m}}$$</li>\n'
                '  <li><strong>Downstream Tailwater Thrust ($P_{tw}$ — Resisting):</strong>\n'
                "    $$P_{tw} = \\frac{1}{2} \\gamma_w (h')^2 = 0.5 \\times 9.81 \\times (10.0)^2 = "
                '\\mathbf{490.5\\text{ kN}}$$\n'
                '    $$\\sum H = P_w - P_{tw} = 12262.5 - 490.5 = \\mathbf{11772.0\\text{ kN (acting D/S)}}$$</li>\n'
                '  <li><strong>Normal Uplift Pressure (with drainage gallery at $x_g = 17.5\\text{ m}$ from '
                'heel):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Head at drainage gallery line:\n'
                "        $$h_g = h' + \\frac{1}{3}(h - h') = 10.0 + \\frac{50.0 - 10.0}{3} = 10.0 + 13.33 = "
                '\\mathbf{23.33\\text{ m}}$$</li>\n'
                '      <li>Uplift trapezoid 1 (Heel to gallery, width $d_1 = 17.5\\text{ m}$):\n'
                '        $$U_1 = \\frac{1}{2} \\gamma_w (h + h_g) d_1 = 0.5 \\times 9.81 \\times (50.0 + 23.33) '
                '\\times 17.5 = \\mathbf{6296.8\\text{ kN}}$$\n'
                '        $$M_{U1} = U_1 \\times \\bar{x}_{U1} \\approx 6296.8 \\times 57.0 = \\mathbf{358918\\text{ '
                'kN}\\cdot\\text{m}} \\quad (\\bar{x}_{U1} \\approx 57.0\\text{ m from toe})$$</li>\n'
                '      <li>Uplift trapezoid 2 (Gallery to toe, width $d_2 = B - d_1 = 66.0 - 17.5 = 48.5\\text{ m}$):\n'
                "        $$U_2 = \\frac{1}{2} \\gamma_w (h_g + h') d_2 = 0.5 \\times 9.81 \\times (23.33 + 10.0) "
                '\\times 48.5 = \\mathbf{7935.2\\text{ kN}}$$\n'
                '        $$M_{U2} = U_2 \\times \\bar{x}_{U2} \\approx 7935.2 \\times 22.5 = \\mathbf{178542\\text{ '
                'kN}\\cdot\\text{m}} \\quad (\\bar{x}_{U2} \\approx 22.5\\text{ m from toe})$$</li>\n'
                '      <li><strong>Total Uplift Force:</strong> $\\sum U = U_1 + U_2 = 6296.8 + 7935.2 = '
                '\\mathbf{14232.0\\text{ kN}}$</li>\n'
                '      <li><strong>Total Overturning Uplift Moment:</strong> $M_U = M_{U1} + M_{U2} = 358918 + 178542 '
                '= \\mathbf{537460\\text{ kN}\\cdot\\text{m}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Net Vertical Design Force:</strong>\n'
                '    $$\\sum V = \\sum W - \\sum U = 45243.4 - 14232.0 = \\mathbf{31011.4\\text{ kN}}$$</li>\n'
                '  <li><strong>Total Overturning Moment:</strong>\n'
                '    $$\\sum M_O = M_{Ow} + M_U = 204416 + 537460 = \\mathbf{741876\\text{ kN}\\cdot\\text{m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Factors of Safety Verification Table:</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 25%;">Stability Criterion</th>\n'
                '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                '      <th style="width: 15%;">Calculated</th>\n'
                '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                '      <th style="width: 10%;">Status</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{1927918}{741876}$</td>\n'
                '      <td>$\\mathbf{2.60}$</td>\n'
                '      <td>$\\ge 1.50$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 31011.4}{11772.0} = '
                '\\frac{23258.6}{11772.0}$</td>\n'
                '      <td>$\\mathbf{1.98}$</td>\n'
                '      <td>$\\ge 1.00$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 31011.4) + (66.0 '
                '\\times 1400)}{11772.0}$</td>\n'
                '      <td>$\\mathbf{9.82}$</td>\n'
                '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>',
    'solution_points': [ 'Decompose Figure-1 dam section (H=52m, B=66m) into 4 concrete blocks + water weight, finding '
                         'sum W = 45243 kN and sum MR = 1.928e6 kN*m.',
                         'Compute horizontal water forces: Pw = 12262.5 kN (lever arm = 16.67 m), net sum H = 11772 '
                         'kN.',
                         'Determine normal uplift with drainage gallery: sum U = 14232 kN and net sum V = 31011.4 kN, '
                         'sum MO = 741876 kN*m.',
                         'Calculate FOS against Overturning = 2.60 >= 1.5 (Safe).',
                         'Calculate FOS against Sliding = 1.98 >= 1.0 (Safe).',
                         'Calculate Shear Friction Factor SFF = 9.82 >= 3.0 to 5.0 (Safe).'],
    'topic': 'Gravity Dam Stability Analysis (FOS Overturning, Sliding, SFF)',
    'topic_id': 'dhs_gravity_dam_stability',
    'type': 'Numerical / Stability Analysis',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2024},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_gravity_dam_elementary_profile',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The elementary profile is a theoretical right-angled triangular cross-section of base '
                          'width $B$ and height $H$, with a vertical upstream face and apex at the maximum water '
                          'level.</li>\n'
                          '  <li>It is subjected only to: self-weight ($W = \\frac{1}{2} B H S_c \\gamma_w$), '
                          'hydrostatic water thrust ($P = \\frac{1}{2} \\gamma_w H^2$), and triangular uplift ($U = '
                          '\\frac{1}{2} c \\gamma_w H B$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Derivation of Base Width:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>No Tension Condition:</strong> The resultant force $R$ must pass within the '
                          'middle third ($e \\le B/6$). When full, taking moments about toe ($R$ at $B/3$ from toe):\n'
                          '    $$W\\left(\\frac{B}{3}\\right) - U\\left(\\frac{B}{3}\\right) = '
                          'P\\left(\\frac{H}{3}\\right)$$\n'
                          '    $$\\frac{1}{2} B H S_c \\gamma_w \\left(\\frac{B}{3}\\right) - \\frac{1}{2} c \\gamma_w '
                          'H B \\left(\\frac{B}{3}\\right) = \\frac{1}{2} \\gamma_w H^2 \\left(\\frac{H}{3}\\right)$$\n'
                          '    $$B^2 (S_c - c) = H^2 \\implies \\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                          '  <li><strong>No Sliding Condition:</strong>\n'
                          '    $$\\frac{P}{W - U} \\le \\mu \\implies \\frac{\\frac{1}{2}\\gamma_w H^2}{\\frac{1}{2} B '
                          'H \\gamma_w (S_c - c)} \\le \\mu \\implies \\mathbf{B \\ge \\frac{H}{\\mu(S_c - '
                          'c)}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Base Stresses:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At Heel: $\\sigma_h = \\mathbf{0}$ (Reservoir full).</li>\n'
                          '  <li>At Toe: $\\sigma_t = \\frac{2(W - U)}{B} = \\mathbf{\\gamma_w H (S_c - c)}$.</li>\n'
                          '  <li>Principal Stress at Toe: $\\sigma_1 = \\sigma_t \\sec^2 \\phi_d = \\mathbf{\\gamma_w '
                          'H (S_c - c + 1)}$.</li>\n'
                          '  <li>Shear Stress at Toe: $\\tau_0 = \\sigma_t \\tan \\phi_d = \\mathbf{\\gamma_w H '
                          '\\sqrt{S_c - c}}$.</li>\n'
                          '</ul>',
    'id': 'dhs_2024_q5_b_i',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (b)(i) [OR]',
    'qno': 'Q.5 (b)(i) [OR]',
    'question': 'Elementary Profile of a Gravity Dam:\n'
                '\n'
                '**Derivations & Theory:**\n'
                '1. Define the theoretical Elementary Profile and state its governing load assumptions.\n'
                '2. Derive base width ($B$) expressions for:\n'
                '   - No-tension condition ($B = \\frac{H}{\\sqrt{S_c - c}}$)\n'
                '   - No-sliding condition ($B \\ge \\frac{H}{\\mu (S_c - c)}$)\n'
                '3. Derive formulas for Normal, Principal, and Shear stresses at the heel and toe.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The elementary profile is a theoretical right-angled triangular cross-section of base width $B$ '
                'and height $H$, with a vertical upstream face and apex at the maximum water level.</li>\n'
                '  <li>It is subjected only to: self-weight ($W = \\frac{1}{2} B H S_c \\gamma_w$), hydrostatic water '
                'thrust ($P = \\frac{1}{2} \\gamma_w H^2$), and triangular uplift ($U = \\frac{1}{2} c \\gamma_w H '
                'B$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Derivation of Base Width:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>No Tension Condition:</strong> The resultant force $R$ must pass within the middle '
                'third ($e \\le B/6$). When full, taking moments about toe ($R$ at $B/3$ from toe):\n'
                '    $$W\\left(\\frac{B}{3}\\right) - U\\left(\\frac{B}{3}\\right) = P\\left(\\frac{H}{3}\\right)$$\n'
                '    $$\\frac{1}{2} B H S_c \\gamma_w \\left(\\frac{B}{3}\\right) - \\frac{1}{2} c \\gamma_w H B '
                '\\left(\\frac{B}{3}\\right) = \\frac{1}{2} \\gamma_w H^2 \\left(\\frac{H}{3}\\right)$$\n'
                '    $$B^2 (S_c - c) = H^2 \\implies \\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                '  <li><strong>No Sliding Condition:</strong>\n'
                '    $$\\frac{P}{W - U} \\le \\mu \\implies \\frac{\\frac{1}{2}\\gamma_w H^2}{\\frac{1}{2} B H '
                '\\gamma_w (S_c - c)} \\le \\mu \\implies \\mathbf{B \\ge \\frac{H}{\\mu(S_c - c)}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Base Stresses:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At Heel: $\\sigma_h = \\mathbf{0}$ (Reservoir full).</li>\n'
                '  <li>At Toe: $\\sigma_t = \\frac{2(W - U)}{B} = \\mathbf{\\gamma_w H (S_c - c)}$.</li>\n'
                '  <li>Principal Stress at Toe: $\\sigma_1 = \\sigma_t \\sec^2 \\phi_d = \\mathbf{\\gamma_w H (S_c - c '
                '+ 1)}$.</li>\n'
                '  <li>Shear Stress at Toe: $\\tau_0 = \\sigma_t \\tan \\phi_d = \\mathbf{\\gamma_w H \\sqrt{S_c - '
                'c}}$.</li>\n'
                '</ul>',
    'solution_points': [ 'Define elementary profile: right-angled triangle with vertical upstream face and apex at '
                         'MWL.',
                         'Derive base width for no tension: B = H / sqrt(Sc - c).',
                         'Derive base width for no sliding: B >= H / [mu * (Sc - c)].',
                         'State stress equations: sigma_heel = 0, sigma_toe = gamma_w * H * (Sc - c), and principal '
                         'stress sigma1 = gamma_w * H * (Sc - c + 1).'],
    'topic': 'Elementary Profile of Gravity Dam Derivation',
    'topic_id': 'dhs_gravity_dam_elementary_profile',
    'type': 'Derivation / Theory',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2024},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_earthquake_pressure',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2024',
    'formatted_solution': '<strong>1. Parameters and Coefficient $C_m$:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Maximum water depth ($H$):\n'
                          '    $$H = H_{dam} - FB = 62 - 2 = 60.0\\text{ m}$$</li>\n'
                          '  <li>Depth of joint below water surface ($y$) = $30.0\\text{ m}$</li>\n'
                          '  <li>Seismic acceleration coefficient ($\\alpha_h$) = $0.10$; Unit weight of water '
                          '($\\gamma_w$) = $9.81\\text{ kN/m}^3$</li>\n'
                          '  <li>Upstream face slope angle $\\theta$ (slope $m = 0.1$):\n'
                          '    $$\\theta = \\tan^{-1}(m) = \\tan^{-1}(0.1) \\approx 5.71^\\circ$$</li>\n'
                          '  <li>Shape factor ($C_m$):\n'
                          '    $$C_m = 0.735 \\left(1 - \\frac{\\theta^\\circ}{90^\\circ}\\right) = 0.735 \\left(1 - '
                          '\\frac{5.71}{90}\\right) = 0.688$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Hydrodynamic Pressure Intensity at Joint ($y = 30\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Relative depth ratio:\n'
                          '    $$\\frac{y}{H} = \\frac{30}{60} = 0.50$$</li>\n'
                          "  <li>Zanger's pressure distribution factor $C$:\n"
                          '    $$C = \\frac{C_m}{2}\\left[\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) + '
                          '\\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)}\\right]$$\n'
                          '    $$\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) = 0.50 \\times (2 - 0.50) = 0.50 \\times '
                          '1.50 = 0.75, \\quad \\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)} = \\sqrt{0.75} = '
                          '0.866$$\n'
                          '    $$C = \\frac{0.688}{2} [0.75 + 0.866] = 0.344 \\times 1.616 = \\mathbf{0.556}$$</li>\n'
                          '  <li><strong>Hydrodynamic Pressure Intensity ($p_e$):</strong>\n'
                          '    $$p_e = C \\cdot \\alpha_h \\cdot \\gamma_w H = 0.556 \\times 0.10 \\times 9.81 \\times '
                          '60 = \\mathbf{32.73\\text{ kN/m}^2\\text{ (kPa)}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Hydrodynamic Force & Moment at the Joint:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Total Hydrodynamic Force above joint ($P_{ey}$):</strong>\n'
                          '    $$P_{ey} = 0.726 \\cdot p_e \\cdot y = 0.726 \\times 32.73 \\times 30 = '
                          '\\mathbf{712.9\\text{ kN per meter length}}$$</li>\n'
                          '  <li><strong>Moment at the Joint ($M_e$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Height of resultant force above the joint:\n'
                          '        $$\\bar{y} = 0.412 \\cdot y = 0.412 \\times 30 = 12.36\\text{ m}$$\n'
                          '        $$M_e = P_{ey} \\times \\bar{y} = 712.9 \\times 12.36 = \\mathbf{8811.4\\text{ '
                          'kN}\\cdot\\text{m per meter length}}$$</li>\n'
                          "      <li>Or directly by Zanger's formula:\n"
                          '        $$M_e = 0.299 \\cdot p_e \\cdot y^2 = 0.299 \\times 32.73 \\times (30)^2 = 0.299 '
                          '\\times 32.73 \\times 900 = \\mathbf{8807.6\\text{ kN}\\cdot\\text{m/m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2024_q5_b_ii',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (b)(ii) [OR]',
    'qno': 'Q.5 (b)(ii) [OR]',
    'question': 'Hydrodynamic earthquake pressure calculation on a concrete gravity dam:\n'
                '\n'
                '**Calculate:**\n'
                '1. Hydrodynamic earthquake pressure intensity ($p_e$) at the joint.\n'
                '2. Hydrodynamic thrust force ($P_e$) acting above the joint.\n'
                '3. Hydrodynamic overturning moment ($M_e$) at a joint situated $30\\text{ m}$ below the maximum water '
                'surface.\n'
                '\n'
                '**Given Dam & Seismic Data:**\n'
                '- Height of Dam = $62\\text{ m}$ | Freeboard = $2\\text{ m}$ (Water depth $H = 60\\text{ m}$)\n'
                '- Upstream Face Slope = $0.1\\text{H} : 1\\text{V}$\n'
                '- Horizontal Seismic Coefficient: $\\alpha_h = 0.10$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Parameters and Coefficient $C_m$:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Maximum water depth ($H$):\n'
                '    $$H = H_{dam} - FB = 62 - 2 = 60.0\\text{ m}$$</li>\n'
                '  <li>Depth of joint below water surface ($y$) = $30.0\\text{ m}$</li>\n'
                '  <li>Seismic acceleration coefficient ($\\alpha_h$) = $0.10$; Unit weight of water ($\\gamma_w$) = '
                '$9.81\\text{ kN/m}^3$</li>\n'
                '  <li>Upstream face slope angle $\\theta$ (slope $m = 0.1$):\n'
                '    $$\\theta = \\tan^{-1}(m) = \\tan^{-1}(0.1) \\approx 5.71^\\circ$$</li>\n'
                '  <li>Shape factor ($C_m$):\n'
                '    $$C_m = 0.735 \\left(1 - \\frac{\\theta^\\circ}{90^\\circ}\\right) = 0.735 \\left(1 - '
                '\\frac{5.71}{90}\\right) = 0.688$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Hydrodynamic Pressure Intensity at Joint ($y = 30\\text{ m}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Relative depth ratio:\n'
                '    $$\\frac{y}{H} = \\frac{30}{60} = 0.50$$</li>\n'
                "  <li>Zanger's pressure distribution factor $C$:\n"
                '    $$C = \\frac{C_m}{2}\\left[\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) + '
                '\\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)}\\right]$$\n'
                '    $$\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right) = 0.50 \\times (2 - 0.50) = 0.50 \\times 1.50 = '
                '0.75, \\quad \\sqrt{\\frac{y}{H}\\left(2 - \\frac{y}{H}\\right)} = \\sqrt{0.75} = 0.866$$\n'
                '    $$C = \\frac{0.688}{2} [0.75 + 0.866] = 0.344 \\times 1.616 = \\mathbf{0.556}$$</li>\n'
                '  <li><strong>Hydrodynamic Pressure Intensity ($p_e$):</strong>\n'
                '    $$p_e = C \\cdot \\alpha_h \\cdot \\gamma_w H = 0.556 \\times 0.10 \\times 9.81 \\times 60 = '
                '\\mathbf{32.73\\text{ kN/m}^2\\text{ (kPa)}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Hydrodynamic Force & Moment at the Joint:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Total Hydrodynamic Force above joint ($P_{ey}$):</strong>\n'
                '    $$P_{ey} = 0.726 \\cdot p_e \\cdot y = 0.726 \\times 32.73 \\times 30 = \\mathbf{712.9\\text{ kN '
                'per meter length}}$$</li>\n'
                '  <li><strong>Moment at the Joint ($M_e$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Height of resultant force above the joint:\n'
                '        $$\\bar{y} = 0.412 \\cdot y = 0.412 \\times 30 = 12.36\\text{ m}$$\n'
                '        $$M_e = P_{ey} \\times \\bar{y} = 712.9 \\times 12.36 = \\mathbf{8811.4\\text{ '
                'kN}\\cdot\\text{m per meter length}}$$</li>\n'
                "      <li>Or directly by Zanger's formula:\n"
                '        $$M_e = 0.299 \\cdot p_e \\cdot y^2 = 0.299 \\times 32.73 \\times (30)^2 = 0.299 \\times '
                '32.73 \\times 900 = \\mathbf{8807.6\\text{ kN}\\cdot\\text{m/m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Compute maximum water depth H = 62 - 2 = 60 m and Cm = 0.688.',
                         'Determine depth ratio y/H = 30/60 = 0.50 and factor C = 0.556.',
                         'Calculate hydrodynamic pressure intensity pe = 32.73 kPa at 30 m depth.',
                         'Compute hydrodynamic force Pey = 712.9 kN/m.',
                         'Compute overturning moment at joint Me = 8811.4 kN*m/m.'],
    'topic': 'Hydrodynamic Earthquake Pressure on Gravity Dam',
    'topic_id': 'dhs_gravity_dam_earthquake_pressure',
    'type': 'Numerical',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2024},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_earth_dam_earthquake',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Primary Seismic Hazards to Earth Dams:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Liquefaction:</em> Shaking causes pore pressure buildup and complete loss of '
                          'shear strength in saturated cohesionless silts/sands.</li>\n'
                          '  <li><em>Slope Sliding:</em> Dynamic inertia forces reduce normal effective stress and '
                          'increase downslope driving shear stresses.</li>\n'
                          '  <li><em>Crest Settlement & Cracking:</em> Differential settlement may cause transverse '
                          'cracks through the core or loss of freeboard leading to overtopping.</li>\n'
                          '  <li><em>Seiche Waves:</em> Earthquake-induced standing waves slosh against the '
                          'crest.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Special Design Considerations in Seismic Zones (IS: 1893 & IS: '
                          '8887):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Increased Freeboard:</strong> Provide extra freeboard ($1.0\\text{ to '
                          '}2.0\\text{ m}$ additional) above standard requirements to guard against crest slumping, '
                          'settlement, and seiche wave overtopping.</li>\n'
                          '  <li><strong>Flatter Embankment Slopes:</strong> Adopt flatter slopes '
                          '($3.5\\text{H}:1\\text{V}$ to $4.5\\text{H}:1\\text{V}$) with wide berms to maintain '
                          'pseudo-static Factor of Safety $\\ge 1.10\\text{--}1.20$ during horizontal ($\\alpha_h$) '
                          'and vertical ($\\alpha_v$) seismic shaking.</li>\n'
                          '  <li><strong>Wider Impervious Core:</strong> Make the central clay core thicker with '
                          'ductile, plastic clay ($I_p > 15\\%$) capable of accommodating seismic deformations without '
                          'brittle cracking.</li>\n'
                          '  <li><strong>Robust Chimney & Transition Filters:</strong> Install thick multi-layer '
                          'chimney drains and transition zones with self-healing sand-gravel filters that '
                          'automatically wash into and seal any cracks that form.</li>\n'
                          '  <li><strong>High Compaction Density:</strong> Compact all embankment zones to at least '
                          '$98\\%$ Standard Proctor Maximum Dry Density (or relative density $D_r \\ge 75\\%$) to '
                          'eliminate any possibility of liquefaction.</li>\n'
                          '  <li><strong>Rockfill Shells:</strong> Use free-draining rockfill shells on outer slopes '
                          'to prevent pore pressure generation during cyclic loading.</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q1_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'Design considerations of Earth Dams in Earthquake regions:\n'
                '\n'
                '**Key Engineering Aspects:**\n'
                '1. Crest freeboard enhancement against seiche waves and settlement.\n'
                '2. Wide core and defensive transition filter zones to prevent crack piping.\n'
                '3. Slope stability analysis under pseudostatic seismic forces and liquefaction evaluation.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Primary Seismic Hazards to Earth Dams:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Liquefaction:</em> Shaking causes pore pressure buildup and complete loss of shear strength '
                'in saturated cohesionless silts/sands.</li>\n'
                '  <li><em>Slope Sliding:</em> Dynamic inertia forces reduce normal effective stress and increase '
                'downslope driving shear stresses.</li>\n'
                '  <li><em>Crest Settlement & Cracking:</em> Differential settlement may cause transverse cracks '
                'through the core or loss of freeboard leading to overtopping.</li>\n'
                '  <li><em>Seiche Waves:</em> Earthquake-induced standing waves slosh against the crest.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Special Design Considerations in Seismic Zones (IS: 1893 & IS: 8887):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Increased Freeboard:</strong> Provide extra freeboard ($1.0\\text{ to }2.0\\text{ m}$ '
                'additional) above standard requirements to guard against crest slumping, settlement, and seiche wave '
                'overtopping.</li>\n'
                '  <li><strong>Flatter Embankment Slopes:</strong> Adopt flatter slopes ($3.5\\text{H}:1\\text{V}$ to '
                '$4.5\\text{H}:1\\text{V}$) with wide berms to maintain pseudo-static Factor of Safety $\\ge '
                '1.10\\text{--}1.20$ during horizontal ($\\alpha_h$) and vertical ($\\alpha_v$) seismic shaking.</li>\n'
                '  <li><strong>Wider Impervious Core:</strong> Make the central clay core thicker with ductile, '
                'plastic clay ($I_p > 15\\%$) capable of accommodating seismic deformations without brittle '
                'cracking.</li>\n'
                '  <li><strong>Robust Chimney & Transition Filters:</strong> Install thick multi-layer chimney drains '
                'and transition zones with self-healing sand-gravel filters that automatically wash into and seal any '
                'cracks that form.</li>\n'
                '  <li><strong>High Compaction Density:</strong> Compact all embankment zones to at least $98\\%$ '
                'Standard Proctor Maximum Dry Density (or relative density $D_r \\ge 75\\%$) to eliminate any '
                'possibility of liquefaction.</li>\n'
                '  <li><strong>Rockfill Shells:</strong> Use free-draining rockfill shells on outer slopes to prevent '
                'pore pressure generation during cyclic loading.</li>\n'
                '</ul>',
    'solution_points': [ 'Identify seismic hazards: soil liquefaction, slope shear slide, crest cracking, seiche '
                         'waves.',
                         'Provide extra freeboard (1 to 2 m) to prevent seiche and settlement overtopping.',
                         'Adopt flatter slopes (3.5:1 to 4.5:1) with wide intermediate berms.',
                         'Design thick plastic clay core flanked by self-healing multi-layer chimney filters.',
                         'Enforce >= 98% Proctor compaction and free-draining rockfill shells to eliminate '
                         'liquefaction.'],
    'topic': 'Earth Dam Design in Earthquake Regions',
    'topic_id': 'dhs_earth_dam_earthquake',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2023},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_casagrande_phreatic_line',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Geometric Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Height of Dam ($H$) = $25\\text{ m}$; Freeboard ($FB$) = $2\\text{ m}$</li>\n'
                          '  <li>Water depth upstream ($h$):\n'
                          '    $$h = H - FB = 25 - 2 = 23\\text{ m}$$</li>\n'
                          '  <li>Top width ($b$) = $6\\text{ m}$; U/S slope ($m_1$) = $4$; D/S slope ($m_2$) = '
                          '$3$</li>\n'
                          '  <li>Total base width of dam ($B$):\n'
                          '    $$B = (m_1 \\times H) + b + (m_2 \\times H) = (4 \\times 25) + 6 + (3 \\times 25) = 100 '
                          '+ 6 + 75 = 181\\text{ m}$$</li>\n'
                          '  <li>Horizontal toe filter length ($L_f$) = $25\\text{ m}$; Permeability ($k_x = k_z = k$) '
                          '= $5 \\times 10^{-4}\\text{ m/s}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The focus $F$ of the base parabola is at the upstream inner tip of the horizontal toe '
                          'filter.</li>\n'
                          '  <li>Distance of focus $F$ from upstream heel:\n'
                          '    $$\\text{Dist}_{heel\\to F} = B - L_f = 181 - 25 = 156\\text{ m}$$</li>\n'
                          '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                          '    $$\\Delta = m_1 \\times h = 4 \\times 23 = 92\\text{ m}$$</li>\n'
                          '  <li>Casagrande entry shift:\n'
                          '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 92 = 27.6\\text{ m}$$</li>\n'
                          '  <li>Distance of starting point $A_0$ from heel:\n'
                          '    $$x_{A_0} = \\Delta - 0.3 \\Delta = 92 - 27.6 = 64.4\\text{ m}$$</li>\n'
                          '  <li>Horizontal distance $d$ between starting point $A_0$ and focus $F$:\n'
                          '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 156 - 64.4 = \\mathbf{91.6\\text{ '
                          'm}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Basic Parabola Equation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Focal parameter ($y_0$):\n'
                          '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(91.6)^2 + (23)^2} - 91.6 = \\sqrt{8390.56 + '
                          '529} - 91.6 = \\sqrt{8919.56} - 91.6 = 94.44 - 91.6 = \\mathbf{2.84\\text{ m}}$$</li>\n'
                          '  <li>Equation of parabola with origin at focus $F$ ($x$ measured positive upstream, $y$ '
                          'measured vertical upward):\n'
                          '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.84)^2}{2(2.84)} = \\mathbf{\\frac{y^2 '
                          '- 8.07}{5.68}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Parabola Coordinates & Seepage Discharge ($x = \\frac{y^2 - y_0^2}{2y_0} = '
                          '\\frac{y^2 - 8.07}{5.68}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $y = 0\\text{ m}$ (vertex at filter): $x_0 = -\\frac{y_0}{2} = -\\frac{2.84}{2} = '
                          '-1.42\\text{ m}$</li>\n'
                          '  <li>At $y = 5\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{5^2 - '
                          '(2.84)^2}{2(2.84)} = \\frac{25 - 8.07}{5.68} = 2.98\\text{ m}$</li>\n'
                          '  <li>At $y = 10\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{10^2 - '
                          '(2.84)^2}{2(2.84)} = \\frac{100 - 8.07}{5.68} = 16.18\\text{ m}$</li>\n'
                          '  <li>At $y = 15\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{15^2 - '
                          '(2.84)^2}{2(2.84)} = \\frac{225 - 8.07}{5.68} = 38.19\\text{ m}$</li>\n'
                          '  <li>At $y = 20\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{20^2 - '
                          '(2.84)^2}{2(2.84)} = \\frac{400 - 8.07}{5.68} = 68.99\\text{ m}$</li>\n'
                          '  <li>At $y = 23\\text{ m}$ ($A_0$): $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{23^2 - '
                          '(2.84)^2}{2(2.84)} = \\frac{529 - 8.07}{5.68} = 91.71\\text{ m} \\approx 91.6\\text{ '
                          'm}$</li>\n'
                          '  <li>Upstream entry correction: Connect smoothly from point $A$ on the u/s face ($y = h = '
                          '23\\text{ m}$) normal to the slope to merge with the parabola.</li>\n'
                          '  <li>Seepage discharge per unit length:\n'
                          '    $$q = k \\cdot y_0 = (5 \\times 10^{-4}\\text{ m/s}) \\times 2.84\\text{ m} = '
                          '\\mathbf{1.42 \\times 10^{-3}\\text{ m}^3/\\text{s/m}}$$\n'
                          '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.42 \\times 10^{-3}) \\times 10^3 = '
                          '1.42\\text{ L/s/m}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q1_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '2.2.2'},
    'pi': '2.2.2',
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'A homogeneous embankment dam has the following cross-sectional data:\n'
                '\n'
                '**Calculate & Plot:**\n'
                "1. Determine the top most flow line (phreatic line) under steady seepage using Casagrande's method.\n"
                '2. Draw the phreatic line in the dam cross-section.\n'
                '\n'
                '**Given Dam Parameters:**\n'
                '- Dam Height = $25\\text{ m}$ | Freeboard = $2\\text{ m}$ (Water depth $H = 23\\text{ m}$)\n'
                '- Top Width = $6\\text{ m}$\n'
                '- Upstream Slope = $4\\text{H} : 1\\text{V}$ | Downstream Slope = $3\\text{H} : 1\\text{V}$\n'
                '- Length of Horizontal Filter = $25\\text{ m}$\n'
                '- Permeability in X and Z directions: $k_x = k_z = 5 \\times 10^{-4}\\text{ m/s}$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Geometric Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Height of Dam ($H$) = $25\\text{ m}$; Freeboard ($FB$) = $2\\text{ m}$</li>\n'
                '  <li>Water depth upstream ($h$):\n'
                '    $$h = H - FB = 25 - 2 = 23\\text{ m}$$</li>\n'
                '  <li>Top width ($b$) = $6\\text{ m}$; U/S slope ($m_1$) = $4$; D/S slope ($m_2$) = $3$</li>\n'
                '  <li>Total base width of dam ($B$):\n'
                '    $$B = (m_1 \\times H) + b + (m_2 \\times H) = (4 \\times 25) + 6 + (3 \\times 25) = 100 + 6 + 75 '
                '= 181\\text{ m}$$</li>\n'
                '  <li>Horizontal toe filter length ($L_f$) = $25\\text{ m}$; Permeability ($k_x = k_z = k$) = $5 '
                '\\times 10^{-4}\\text{ m/s}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The focus $F$ of the base parabola is at the upstream inner tip of the horizontal toe '
                'filter.</li>\n'
                '  <li>Distance of focus $F$ from upstream heel:\n'
                '    $$\\text{Dist}_{heel\\to F} = B - L_f = 181 - 25 = 156\\text{ m}$$</li>\n'
                '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                '    $$\\Delta = m_1 \\times h = 4 \\times 23 = 92\\text{ m}$$</li>\n'
                '  <li>Casagrande entry shift:\n'
                '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 92 = 27.6\\text{ m}$$</li>\n'
                '  <li>Distance of starting point $A_0$ from heel:\n'
                '    $$x_{A_0} = \\Delta - 0.3 \\Delta = 92 - 27.6 = 64.4\\text{ m}$$</li>\n'
                '  <li>Horizontal distance $d$ between starting point $A_0$ and focus $F$:\n'
                '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 156 - 64.4 = \\mathbf{91.6\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Basic Parabola Equation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Focal parameter ($y_0$):\n'
                '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(91.6)^2 + (23)^2} - 91.6 = \\sqrt{8390.56 + 529} - 91.6 = '
                '\\sqrt{8919.56} - 91.6 = 94.44 - 91.6 = \\mathbf{2.84\\text{ m}}$$</li>\n'
                '  <li>Equation of parabola with origin at focus $F$ ($x$ measured positive upstream, $y$ measured '
                'vertical upward):\n'
                '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.84)^2}{2(2.84)} = \\mathbf{\\frac{y^2 - '
                '8.07}{5.68}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Parabola Coordinates & Seepage Discharge ($x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - '
                '8.07}{5.68}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $y = 0\\text{ m}$ (vertex at filter): $x_0 = -\\frac{y_0}{2} = -\\frac{2.84}{2} = '
                '-1.42\\text{ m}$</li>\n'
                '  <li>At $y = 5\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{5^2 - (2.84)^2}{2(2.84)} = '
                '\\frac{25 - 8.07}{5.68} = 2.98\\text{ m}$</li>\n'
                '  <li>At $y = 10\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{10^2 - (2.84)^2}{2(2.84)} = '
                '\\frac{100 - 8.07}{5.68} = 16.18\\text{ m}$</li>\n'
                '  <li>At $y = 15\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{15^2 - (2.84)^2}{2(2.84)} = '
                '\\frac{225 - 8.07}{5.68} = 38.19\\text{ m}$</li>\n'
                '  <li>At $y = 20\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{20^2 - (2.84)^2}{2(2.84)} = '
                '\\frac{400 - 8.07}{5.68} = 68.99\\text{ m}$</li>\n'
                '  <li>At $y = 23\\text{ m}$ ($A_0$): $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{23^2 - '
                '(2.84)^2}{2(2.84)} = \\frac{529 - 8.07}{5.68} = 91.71\\text{ m} \\approx 91.6\\text{ m}$</li>\n'
                '  <li>Upstream entry correction: Connect smoothly from point $A$ on the u/s face ($y = h = 23\\text{ '
                'm}$) normal to the slope to merge with the parabola.</li>\n'
                '  <li>Seepage discharge per unit length:\n'
                '    $$q = k \\cdot y_0 = (5 \\times 10^{-4}\\text{ m/s}) \\times 2.84\\text{ m} = \\mathbf{1.42 '
                '\\times 10^{-3}\\text{ m}^3/\\text{s/m}}$$\n'
                '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.42 \\times 10^{-3}) \\times 10^3 = 1.42\\text{ '
                'L/s/m}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute upstream water depth h = 25 - 2 = 23 m and dam base width B = 181 m.',
                         'Locate focus F at filter tip: distance from heel = 156 m.',
                         'Determine horizontal distance d = 91.6 m from entry point A0 to focus F.',
                         'Calculate focal parameter y0 = sqrt(d^2 + h^2) - d = 2.84 m.',
                         'Establish parabola equation x = (y^2 - 8.07) / 5.68 and tabulate coordinates.',
                         'Compute seepage discharge q = k * y0 = 1.42 x 10^-3 m^3/s/m.'],
    'topic': "Earthen Dam Phreatic Line (Casagrande's Method) & Seepage",
    'topic_id': 'dhs_casagrande_phreatic_line',
    'type': 'Numerical / Graphical',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2023},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_foundation_seepage_control',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Primary Foundation Seepage Control Measures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Positive Cutoff Trench:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>An excavation made through permeable alluvium down into underlying impermeable '
                          'bedrock or hard clay, backfilled with thoroughly compacted impervious clay.</li>\n'
                          '      <li>Provides a $100\\%$ positive impermeable barrier preventing any seepage through '
                          'foundation alluvium.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>2. Concrete Diaphragm Wall / Slurry Trench Cutoff:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Used when permeable alluvium is very deep ($> 20\\text{--}30\\text{ m}$) where '
                          'open trenching is unfeasible.</li>\n'
                          '      <li>A continuous narrow trench ($0.6\\text{--}1.0\\text{ m}$ wide) excavated under '
                          'bentonite slurry and backfilled with plastic concrete or soil-bentonite mix down to '
                          'bedrock.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>3. Upstream Impervious Blanket:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>An artificial clay blanket extended upstream from the heel of the dam over the '
                          'river bed.</li>\n'
                          '      <li>Increases the effective length of seepage path ($L$), reducing hydraulic gradient '
                          '($i = H/L$) and seepage loss.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>4. Downstream Relief Wells:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Vertical slotted strainer wells drilled along the downstream toe into deep '
                          'pervious aquifers.</li>\n'
                          '      <li>Relieves excess artesian hydrostatic uplift pressure beneath confining impervious '
                          'surface layers, safely discharging seepage into the toe drain without boiling.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>5. Grout Curtains:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Drilled holes in jointed rock foundations injected with cement slurry under '
                          'pressure to seal fissures.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2023_q1_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.1 (c) [OR]',
    'qno': 'Q.1 (c) [OR]',
    'question': 'Measures for control of seepage through pervious foundation in Earth Dams:\n'
                '\n'
                '**Key Engineering Measures (with neat sketches):**\n'
                '1. Positive cutoffs (trench backfilled with compacted clay, concrete diaphragm wall, sheet piles).\n'
                '2. Upstream impervious clay blanket (length sizing and seepage reduction).\n'
                '3. Relief wells, drainage trenches, and downstream weighted filter berms.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Primary Foundation Seepage Control Measures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Positive Cutoff Trench:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>An excavation made through permeable alluvium down into underlying impermeable bedrock or '
                'hard clay, backfilled with thoroughly compacted impervious clay.</li>\n'
                '      <li>Provides a $100\\%$ positive impermeable barrier preventing any seepage through foundation '
                'alluvium.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>2. Concrete Diaphragm Wall / Slurry Trench Cutoff:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Used when permeable alluvium is very deep ($> 20\\text{--}30\\text{ m}$) where open '
                'trenching is unfeasible.</li>\n'
                '      <li>A continuous narrow trench ($0.6\\text{--}1.0\\text{ m}$ wide) excavated under bentonite '
                'slurry and backfilled with plastic concrete or soil-bentonite mix down to bedrock.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>3. Upstream Impervious Blanket:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>An artificial clay blanket extended upstream from the heel of the dam over the river '
                'bed.</li>\n'
                '      <li>Increases the effective length of seepage path ($L$), reducing hydraulic gradient ($i = '
                'H/L$) and seepage loss.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>4. Downstream Relief Wells:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Vertical slotted strainer wells drilled along the downstream toe into deep pervious '
                'aquifers.</li>\n'
                '      <li>Relieves excess artesian hydrostatic uplift pressure beneath confining impervious surface '
                'layers, safely discharging seepage into the toe drain without boiling.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>5. Grout Curtains:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Drilled holes in jointed rock foundations injected with cement slurry under pressure to '
                'seal fissures.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Detail Positive Cutoff Trench: complete excavation to impermeable stratum backfilled with '
                         'compacted clay.',
                         'Detail Concrete Diaphragm Wall: deep slurry trench backfilled with plastic concrete.',
                         'Detail Upstream Impervious Blanket: extending seepage path length to reduce hydraulic '
                         'gradient.',
                         'Detail Downstream Relief Wells: relieving artesian foundation pressure and preventing sand '
                         'boils.',
                         'Detail Grout Curtains: pressure grouting fissures in rock foundations.'],
    'topic': 'Foundation Seepage Control Measures in Earth Dams',
    'topic_id': 'dhs_foundation_seepage_control',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2023},
  { 'bl': 'BL5',
    'cluster_id': 'dhs_khosla_seepage_theory',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': "<strong>1. Khosla's Theory Principles for Key Points:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Khosla decomposes complex hydraulic structures into simple standard profiles: a '
                          'horizontal floor with one vertical cutoff at either end or intermediate position.</li>\n'
                          '  <li>Key points on each pile: $E$ (upper corner / junction of pile with floor), $D$ '
                          '(bottom tip of pile), $C$ (lower corner / junction on opposite side).</li>\n'
                          '  <li>For intermediate sheet pile of depth $d$ located on floor of total length $b$ at '
                          'distance $b_1$ from upstream end and $b_2 = b - b_1$ from downstream end:\n'
                          '    $$\\alpha_1 = \\frac{b_1}{d}, \\quad \\alpha_2 = \\frac{b_2}{d}$$\n'
                          '    $$\\lambda = \\frac{\\sqrt{1 + \\alpha_1^2} + \\sqrt{1 + \\alpha_2^2}}{2}, \\quad '
                          '\\lambda_1 = \\frac{\\sqrt{1 + \\alpha_1^2} - \\sqrt{1 + \\alpha_2^2}}{2}$$\n'
                          '    $$\\Phi_E = \\frac{1}{\\pi} \\cos^{-1}\\left(\\frac{\\lambda_1 - 1}{\\lambda}\\right), '
                          '\\quad \\Phi_C = \\frac{1}{\\pi} \\cos^{-1}\\left(\\frac{\\lambda_1 + 1}{\\lambda}\\right), '
                          '\\quad \\Phi_D = \\frac{1}{\\pi} '
                          '\\cos^{-1}\\left(\\frac{\\lambda_1}{\\lambda}\\right)$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Three Mandatory Corrections Applied to Key Point Pressures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Correction 1: Floor Thickness Correction:</strong> Since key point pressures '
                          '$\\Phi_E$ and $\\Phi_C$ are theoretical values at the top surface of the floor, the '
                          'pressure at the actual bottom of the floor of thickness $t$ is interpolated linearly:\n'
                          '    $$\\Delta \\Phi_t = \\frac{\\Phi_E - \\Phi_D}{d} \\cdot t \\quad (\\text{subtracted '
                          'from } \\Phi_E) \\quad \\text{or} \\quad \\Delta \\Phi_t = \\frac{\\Phi_D - \\Phi_C}{d} '
                          '\\cdot t \\quad (\\text{added to } \\Phi_C)$$</li>\n'
                          '  <li><strong>Correction 2: Mutual Interference of Piles ($C_{int}$):</strong>\n'
                          "    $$C_{int} = 19 \\sqrt{\\frac{D}{b'}} \\cdot \\left(\\frac{d + D}{b}\\right)$$\n"
                          '    Where $D$ is the depth of the pile whose effect is sought, $d$ is depth of affected '
                          "pile, $b'$ is distance between piles, and $b$ is total floor length (positive in direction "
                          'of flow, negative against flow).</li>\n'
                          '  <li><strong>Correction 3: Slope Correction:</strong>\n'
                          "    $$C_{slope} = C_s \\times \\left(\\frac{b_s}{b'}\\right)$$\n"
                          "    Where $C_s$ is the correction factor from Khosla's table for the glacis slope, $b_s$ is "
                          "horizontal length of sloping floor, and $b'$ is horizontal distance between the two sheet "
                          'piles embracing the slope.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Safe Exit Gradient Check ($G_E \\le 1/7$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At the downstream exit pile (depth $d$, total floor length $b$, total seepage head '
                          '$H$):\n'
                          '    $$\\alpha = \\frac{b}{d}, \\quad \\lambda = \\frac{1 + \\sqrt{1 + \\alpha^2}}{2}$$\n'
                          '    $$G_E = \\frac{H}{d} \\cdot \\frac{1}{\\pi \\sqrt{\\lambda}}$$</li>\n'
                          '  <li>With safe exit gradient limit $G_E \\le \\frac{1}{7} \\approx 0.143$:\n'
                          '    $$\\frac{H}{d \\cdot \\pi \\sqrt{\\lambda}} \\le \\frac{1}{7} \\implies \\pi '
                          '\\sqrt{\\lambda} \\ge \\frac{7 H}{d}$$</li>\n'
                          '  <li>If $G_E > \\frac{1}{7}$, the downstream sheet pile depth $d$ must be increased or the '
                          'overall floor length $b$ extended.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Floor Thickness at Intermediate Pile:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Let net unbalanced static head at the intermediate point after corrections be $h = H '
                          '\\cdot \\Phi_C$:\n'
                          '    $$t = \\frac{h}{G - 1} \\times FOS \\quad (FOS = 1.20\\text{--}1.33 \\implies t = '
                          '\\frac{4}{3} \\frac{h}{G - 1})$$</li>\n'
                          '  <li>For concrete with specific gravity $G = 2.24$:\n'
                          '    $$G - 1 = 2.24 - 1 = 1.24 \\implies t = \\frac{4}{3} \\frac{h}{1.24}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q2_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL5', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (a)',
    'qno': 'Q.2 (a)',
    'question': 'A Barrage constructed on pervious soil has safe exit gradient $G_e = 1/7$:\n'
                '\n'
                "**Calculate using Khosla's Independent Variables Theory:**\n"
                '1. Uplift pressures at key points ($E_1, D_1, C_1$, $E_2, D_2, C_2$, $E_3, D_3, C_3$).\n'
                '2. Apply mutual interference, floor thickness, and slope corrections.\n'
                '3. Check exit gradient against safe limit $G_e \\le 1/7$ and determine floor thicknesses.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': "<strong>1. Khosla's Theory Principles for Key Points:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Khosla decomposes complex hydraulic structures into simple standard profiles: a horizontal '
                'floor with one vertical cutoff at either end or intermediate position.</li>\n'
                '  <li>Key points on each pile: $E$ (upper corner / junction of pile with floor), $D$ (bottom tip of '
                'pile), $C$ (lower corner / junction on opposite side).</li>\n'
                '  <li>For intermediate sheet pile of depth $d$ located on floor of total length $b$ at distance $b_1$ '
                'from upstream end and $b_2 = b - b_1$ from downstream end:\n'
                '    $$\\alpha_1 = \\frac{b_1}{d}, \\quad \\alpha_2 = \\frac{b_2}{d}$$\n'
                '    $$\\lambda = \\frac{\\sqrt{1 + \\alpha_1^2} + \\sqrt{1 + \\alpha_2^2}}{2}, \\quad \\lambda_1 = '
                '\\frac{\\sqrt{1 + \\alpha_1^2} - \\sqrt{1 + \\alpha_2^2}}{2}$$\n'
                '    $$\\Phi_E = \\frac{1}{\\pi} \\cos^{-1}\\left(\\frac{\\lambda_1 - 1}{\\lambda}\\right), \\quad '
                '\\Phi_C = \\frac{1}{\\pi} \\cos^{-1}\\left(\\frac{\\lambda_1 + 1}{\\lambda}\\right), \\quad \\Phi_D = '
                '\\frac{1}{\\pi} \\cos^{-1}\\left(\\frac{\\lambda_1}{\\lambda}\\right)$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Three Mandatory Corrections Applied to Key Point Pressures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Correction 1: Floor Thickness Correction:</strong> Since key point pressures $\\Phi_E$ '
                'and $\\Phi_C$ are theoretical values at the top surface of the floor, the pressure at the actual '
                'bottom of the floor of thickness $t$ is interpolated linearly:\n'
                '    $$\\Delta \\Phi_t = \\frac{\\Phi_E - \\Phi_D}{d} \\cdot t \\quad (\\text{subtracted from } '
                '\\Phi_E) \\quad \\text{or} \\quad \\Delta \\Phi_t = \\frac{\\Phi_D - \\Phi_C}{d} \\cdot t \\quad '
                '(\\text{added to } \\Phi_C)$$</li>\n'
                '  <li><strong>Correction 2: Mutual Interference of Piles ($C_{int}$):</strong>\n'
                "    $$C_{int} = 19 \\sqrt{\\frac{D}{b'}} \\cdot \\left(\\frac{d + D}{b}\\right)$$\n"
                "    Where $D$ is the depth of the pile whose effect is sought, $d$ is depth of affected pile, $b'$ is "
                'distance between piles, and $b$ is total floor length (positive in direction of flow, negative '
                'against flow).</li>\n'
                '  <li><strong>Correction 3: Slope Correction:</strong>\n'
                "    $$C_{slope} = C_s \\times \\left(\\frac{b_s}{b'}\\right)$$\n"
                "    Where $C_s$ is the correction factor from Khosla's table for the glacis slope, $b_s$ is "
                "horizontal length of sloping floor, and $b'$ is horizontal distance between the two sheet piles "
                'embracing the slope.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Safe Exit Gradient Check ($G_E \\le 1/7$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At the downstream exit pile (depth $d$, total floor length $b$, total seepage head $H$):\n'
                '    $$\\alpha = \\frac{b}{d}, \\quad \\lambda = \\frac{1 + \\sqrt{1 + \\alpha^2}}{2}$$\n'
                '    $$G_E = \\frac{H}{d} \\cdot \\frac{1}{\\pi \\sqrt{\\lambda}}$$</li>\n'
                '  <li>With safe exit gradient limit $G_E \\le \\frac{1}{7} \\approx 0.143$:\n'
                '    $$\\frac{H}{d \\cdot \\pi \\sqrt{\\lambda}} \\le \\frac{1}{7} \\implies \\pi \\sqrt{\\lambda} '
                '\\ge \\frac{7 H}{d}$$</li>\n'
                '  <li>If $G_E > \\frac{1}{7}$, the downstream sheet pile depth $d$ must be increased or the overall '
                'floor length $b$ extended.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Floor Thickness at Intermediate Pile:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Let net unbalanced static head at the intermediate point after corrections be $h = H \\cdot '
                '\\Phi_C$:\n'
                '    $$t = \\frac{h}{G - 1} \\times FOS \\quad (FOS = 1.20\\text{--}1.33 \\implies t = \\frac{4}{3} '
                '\\frac{h}{G - 1})$$</li>\n'
                '  <li>For concrete with specific gravity $G = 2.24$:\n'
                '    $$G - 1 = 2.24 - 1 = 1.24 \\implies t = \\frac{4}{3} \\frac{h}{1.24}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Explain Khosla independent variables method for key points E, D, C.',
                         'Detail three essential corrections: floor thickness, mutual pile interference, and floor '
                         'slope.',
                         'Apply exit gradient formula GE = (H / d) * (1 / (pi * sqrt(lambda))) and check GE <= 1/7.',
                         'Determine floor thickness t = (4/3) * h / (G - 1) at intermediate pile.'],
    'topic': "Khosla's Theory Seepage Analysis & Exit Gradient Check",
    'topic_id': 'dhs_khosla_seepage_theory',
    'type': 'Numerical / Seepage Analysis',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_sloping_glacis_jump',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge intensity ($q$) = $13.86\\text{ m}^3/\\text{s/m}$; Upstream TEL = '
                          '$261.06\\text{ m}$; Downstream TEL = $259.76\\text{ m}$</li>\n'
                          '  <li>Total head loss across jump ($\\Delta E_L$):\n'
                          '    $$\\Delta E_L = \\text{U/S TEL} - \\text{D/S TEL} = 261.06 - 259.76 = '
                          '\\mathbf{1.30\\text{ m}}$$</li>\n'
                          '  <li>RL of End of U/S Floor (Crest) = $257.00\\text{ m}$; RL of D/S Floor = $252.70\\text{ '
                          'm}$; Glacis slope ($m:1$) = $3\\text{H}:1\\text{V}$</li>\n'
                          '  <li>Vertical drop along glacis ($\\Delta Z$):\n'
                          '    $$\\Delta Z = \\text{RL}_{crest} - \\text{RL}_{d/s\\ floor} = 257.00 - 252.70 = '
                          '4.30\\text{ m}$$</li>\n'
                          '  <li>Horizontal length of glacis ($L_{glacis}$):\n'
                          '    $$L_{glacis} = m \\times \\Delta Z = 3 \\times 4.30 = 12.90\\text{ m}$$</li>\n'
                          '  <li>Length of D/S horizontal floor ($L_{provided}$) = $29.0\\text{ m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Pre-Jump ($y_1$) Profile Computation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At any elevation $Z$ on the sloping glacis, available specific energy:\n'
                          '    $$E_1 = \\text{U/S TEL} - Z = 261.06 - Z$$</li>\n'
                          '  <li>Pre-jump depth $y_1$ satisfies the specific energy cubic:\n'
                          '    $$E_1 = y_1 + \\frac{q^2}{2g y_1^2} = y_1 + \\frac{(13.86)^2}{2 \\times 9.81 \\times '
                          'y_1^2} = y_1 + \\frac{9.79}{y_1^2}$$</li>\n'
                          '  <li>At toe of glacis ($Z = 252.70\\text{ m}$):\n'
                          '    $$E_1 = \\text{U/S TEL} - Z = 261.06 - 252.70 = 8.36\\text{ m}$$\n'
                          '    $$E_1 = y_1 + \\frac{9.79}{y_1^2} \\implies 8.36 = y_1 + \\frac{9.79}{y_1^2} \\implies '
                          'y_1 \\approx \\mathbf{1.14\\text{ m}}$$\n'
                          '    $$V_1 = \\frac{q}{y_1} = \\frac{13.86}{1.14} = 12.16\\text{ m/s}, \\quad Fr_1 = '
                          '\\frac{V_1}{\\sqrt{g y_1}} = \\frac{12.16}{\\sqrt{9.81 \\times 1.14}} = '
                          '\\frac{12.16}{3.344} = 3.64$$</li>\n'
                          '  <li>At mid-glacis:\n'
                          '    $$Z_{mid} = \\frac{\\text{RL}_{crest} + \\text{RL}_{d/s\\ floor}}{2} = \\frac{257.00 + '
                          '252.70}{2} = 254.85\\text{ m}$$\n'
                          '    $$E_1 = \\text{U/S TEL} - Z_{mid} = 261.06 - 254.85 = 6.21\\text{ m} \\implies y_1 + '
                          '\\frac{9.79}{y_1^2} = 6.21 \\implies y_1 \\approx \\mathbf{1.34\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Post-Jump ($y_2$) Sequent Depth & Profile Computation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>Using Belanger's equation for sequent depth $y_2$:\n"
                          '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                          '  <li>At toe of glacis ($y_1 = 1.14\\text{ m}, Fr_1 = 3.64$):\n'
                          '    $$y_2 = \\frac{1.14}{2}\\left(\\sqrt{1 + 8(3.64)^2} - 1\\right) = 0.57 \\times '
                          '(\\sqrt{107.0} - 1) = 0.57 \\times 9.34 = \\mathbf{5.32\\text{ m}}$$</li>\n'
                          '  <li>Post-jump water level ($J_2C$) at toe of glacis:\n'
                          '    $$\\text{Post-Jump Water Level} = Z + y_2 = 252.70 + 5.32 = \\mathbf{258.02\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Downstream actual tailwater level ($TWL$) = $259.27\\text{ m}$. Since $TWL = '
                          '259.27\\text{ m} > J_2C = 258.02\\text{ m}$, the jump is drowned at the toe and rides up '
                          'the $3:1$ glacis.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Jump Location on Sloping Glacis:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The jump forms on the $3:1$ glacis where $J_2C = Z + y_2 = TWL = 259.27\\text{ '
                          'm}$.</li>\n'
                          '  <li>By linear interpolation along the $12.9\\text{ m}$ glacis slope, the jump stabilizes '
                          'at elevation $\\approx 253.80\\text{ m}$ (approx $3.3\\text{ m}$ upstream of the '
                          'toe).</li>\n'
                          '  <li>Downstream floor length check:\n'
                          '    $$L_{j,req} = 5(y_2 - y_1) = 5(5.32 - 1.14) = 20.9\\text{ m} < L_{provided} = '
                          '29.0\\text{ m} \\quad (\\text{Adequate})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q2_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL4', 'co': 'CO4', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.2 (b) [OR]',
    'qno': 'Q.2 (b) [OR]',
    'question': 'Plotting Pre-jump and Post-jump profiles for a hydraulic structure on pervious formation:\n'
                '\n'
                '**Tasks:**\n'
                '1. Calculate pre-jump ($y_1$) and post-jump ($y_2$) depths for maximum discharge, high flood, and '
                'pond level conditions.\n'
                '2. Plot jump profiles on the sloping glacis and determine required cistern length and floor '
                'thickness.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge intensity ($q$) = $13.86\\text{ m}^3/\\text{s/m}$; Upstream TEL = $261.06\\text{ m}$; '
                'Downstream TEL = $259.76\\text{ m}$</li>\n'
                '  <li>Total head loss across jump ($\\Delta E_L$):\n'
                '    $$\\Delta E_L = \\text{U/S TEL} - \\text{D/S TEL} = 261.06 - 259.76 = \\mathbf{1.30\\text{ '
                'm}}$$</li>\n'
                '  <li>RL of End of U/S Floor (Crest) = $257.00\\text{ m}$; RL of D/S Floor = $252.70\\text{ m}$; '
                'Glacis slope ($m:1$) = $3\\text{H}:1\\text{V}$</li>\n'
                '  <li>Vertical drop along glacis ($\\Delta Z$):\n'
                '    $$\\Delta Z = \\text{RL}_{crest} - \\text{RL}_{d/s\\ floor} = 257.00 - 252.70 = 4.30\\text{ '
                'm}$$</li>\n'
                '  <li>Horizontal length of glacis ($L_{glacis}$):\n'
                '    $$L_{glacis} = m \\times \\Delta Z = 3 \\times 4.30 = 12.90\\text{ m}$$</li>\n'
                '  <li>Length of D/S horizontal floor ($L_{provided}$) = $29.0\\text{ m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Pre-Jump ($y_1$) Profile Computation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At any elevation $Z$ on the sloping glacis, available specific energy:\n'
                '    $$E_1 = \\text{U/S TEL} - Z = 261.06 - Z$$</li>\n'
                '  <li>Pre-jump depth $y_1$ satisfies the specific energy cubic:\n'
                '    $$E_1 = y_1 + \\frac{q^2}{2g y_1^2} = y_1 + \\frac{(13.86)^2}{2 \\times 9.81 \\times y_1^2} = y_1 '
                '+ \\frac{9.79}{y_1^2}$$</li>\n'
                '  <li>At toe of glacis ($Z = 252.70\\text{ m}$):\n'
                '    $$E_1 = \\text{U/S TEL} - Z = 261.06 - 252.70 = 8.36\\text{ m}$$\n'
                '    $$E_1 = y_1 + \\frac{9.79}{y_1^2} \\implies 8.36 = y_1 + \\frac{9.79}{y_1^2} \\implies y_1 '
                '\\approx \\mathbf{1.14\\text{ m}}$$\n'
                '    $$V_1 = \\frac{q}{y_1} = \\frac{13.86}{1.14} = 12.16\\text{ m/s}, \\quad Fr_1 = '
                '\\frac{V_1}{\\sqrt{g y_1}} = \\frac{12.16}{\\sqrt{9.81 \\times 1.14}} = \\frac{12.16}{3.344} = '
                '3.64$$</li>\n'
                '  <li>At mid-glacis:\n'
                '    $$Z_{mid} = \\frac{\\text{RL}_{crest} + \\text{RL}_{d/s\\ floor}}{2} = \\frac{257.00 + 252.70}{2} '
                '= 254.85\\text{ m}$$\n'
                '    $$E_1 = \\text{U/S TEL} - Z_{mid} = 261.06 - 254.85 = 6.21\\text{ m} \\implies y_1 + '
                '\\frac{9.79}{y_1^2} = 6.21 \\implies y_1 \\approx \\mathbf{1.34\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Post-Jump ($y_2$) Sequent Depth & Profile Computation:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>Using Belanger's equation for sequent depth $y_2$:\n"
                '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                '  <li>At toe of glacis ($y_1 = 1.14\\text{ m}, Fr_1 = 3.64$):\n'
                '    $$y_2 = \\frac{1.14}{2}\\left(\\sqrt{1 + 8(3.64)^2} - 1\\right) = 0.57 \\times (\\sqrt{107.0} - '
                '1) = 0.57 \\times 9.34 = \\mathbf{5.32\\text{ m}}$$</li>\n'
                '  <li>Post-jump water level ($J_2C$) at toe of glacis:\n'
                '    $$\\text{Post-Jump Water Level} = Z + y_2 = 252.70 + 5.32 = \\mathbf{258.02\\text{ m}}$$</li>\n'
                '  <li>Downstream actual tailwater level ($TWL$) = $259.27\\text{ m}$. Since $TWL = 259.27\\text{ m} > '
                'J_2C = 258.02\\text{ m}$, the jump is drowned at the toe and rides up the $3:1$ glacis.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Jump Location on Sloping Glacis:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The jump forms on the $3:1$ glacis where $J_2C = Z + y_2 = TWL = 259.27\\text{ m}$.</li>\n'
                '  <li>By linear interpolation along the $12.9\\text{ m}$ glacis slope, the jump stabilizes at '
                'elevation $\\approx 253.80\\text{ m}$ (approx $3.3\\text{ m}$ upstream of the toe).</li>\n'
                '  <li>Downstream floor length check:\n'
                '    $$L_{j,req} = 5(y_2 - y_1) = 5(5.32 - 1.14) = 20.9\\text{ m} < L_{provided} = 29.0\\text{ m} '
                '\\quad (\\text{Adequate})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate head loss dEL = 1.30 m and glacis geometry (slope 3:1, horizontal length = 12.9 '
                         'm).',
                         'Solve specific energy equation for pre-jump depth y1 = 1.14 m and Fr1 = 3.64 at toe.',
                         'Compute sequent depth y2 = 5.32 m and post-jump level J2C = 258.02 m.',
                         'Compare with actual tailwater level (259.27 m) to confirm jump forms on the sloping glacis '
                         'at El 253.80 m.',
                         'Confirm d/s floor length of 29 m safely contains jump length of 20.9 m.'],
    'topic': 'Sloping Glacis Pre-Jump & Post-Jump Profiles',
    'topic_id': 'dhs_sloping_glacis_jump',
    'type': 'Numerical / Graphical',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2023},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_canal_transitions_hinds',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Given Hydraulic Parameters at Entry and Exit:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>At Entry Section (Normal Canal Section 1):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Bed width ($B_1$) = $18.0\\text{ m}$; Side slope ($m_1$) = '
                          '$1.5\\text{H}:1\\text{V}$; Water depth ($y_1$) = $3.0\\text{ m}$; Velocity ($V_1$) = '
                          '$2.12\\text{ m/s}$; $\\text{TEL}_1 = 152.73\\text{ m}$</li>\n'
                          '      <li>Flow Area:\n'
                          '        $$A_1 = (B_1 + m_1 y_1) y_1 = (18.0 + 1.5 \\times 3.0) \\times 3.0 = 22.5 \\times '
                          '3.0 = \\mathbf{67.50\\text{ m}^2}$$</li>\n'
                          '      <li>Discharge ($Q$):\n'
                          '        $$Q = A_1 V_1 = 67.50 \\times 2.12 = \\mathbf{143.10\\text{ m}^3/\\text{s}}$$</li>\n'
                          '      <li>Velocity head ($h_{v1}$):\n'
                          '        $$h_{v1} = \\frac{V_1^2}{2g} = \\frac{(2.12)^2}{2 \\times 9.81} = '
                          '\\frac{4.4944}{19.62} = \\mathbf{0.229\\text{ m}}$$</li>\n'
                          '      <li>Water Surface Level ($\\text{FSL}_1$) and Bed Level at Entry:\n'
                          '        $$\\text{FSL}_1 = \\text{TEL}_1 - h_{v1} = 152.73 - 0.229 = \\mathbf{152.501\\text{ '
                          'm}}$$\n'
                          '        $$\\text{Bed RL}_1 = \\text{FSL}_1 - y_1 = 152.501 - 3.00 = \\mathbf{149.501\\text{ '
                          'm}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>At Exit Section (Aqueduct Flumed Throat Section 2):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Bed width ($B_2$) = $6.3\\text{ m}$; Side slope ($m_2$) = $0$ (Vertical); Water '
                          'depth ($y_2$) = $2.10\\text{ m}$; Velocity ($V_2$) = $1.0\\text{ m/s}$; $\\text{TEL}_2 = '
                          '152.77\\text{ m}$</li>\n'
                          '      <li>Flow Area:\n'
                          '        $$A_2 = B_2 \\times y_2 = 6.30 \\times 2.10 = \\mathbf{13.23\\text{ m}^2}$$</li>\n'
                          '      <li>Velocity head ($h_{v2}$):\n'
                          '        $$h_{v2} = \\frac{V_2^2}{2g} = \\frac{(1.0)^2}{2 \\times 9.81} = \\frac{1.0}{19.62} '
                          '= \\mathbf{0.051\\text{ m}}$$</li>\n'
                          '      <li>Water Surface Level ($\\text{FSL}_2$) and Bed Level at Exit:\n'
                          '        $$\\text{FSL}_2 = \\text{TEL}_2 - h_{v2} = 152.77 - 0.051 = \\mathbf{152.719\\text{ '
                          'm}}$$\n'
                          '        $$\\text{Bed RL}_2 = \\text{FSL}_2 - y_2 = 152.719 - 2.10 = \\mathbf{150.619\\text{ '
                          'm}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Length of Contraction Transition ($L_c$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Using standard contraction splay $2\\text{H}:1\\text{V}$ (splay angle $\\theta '
                          '\\approx 26.5^\\circ$):\n'
                          '    $$L_c = 2 \\times \\frac{B_1 - B_2}{2} = B_1 - B_2 = 18.0 - 6.3 = 11.7\\text{ '
                          'm}$$</li>\n'
                          '  <li>Adopt rounded transition length: $\\mathbf{L_c = 12.0\\text{ m}}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>3. Hind's Method Transition Profiles:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Total change in water surface:\n'
                          '    $$\\Delta y = \\text{FSL}_2 - \\text{FSL}_1 = 152.719 - 152.501 = +0.218\\text{ '
                          'm}$$</li>\n'
                          '  <li>Interval spacing ($\\Delta x$) for $4$ equal segments:\n'
                          '    $$\\Delta x = \\frac{L_c}{4} = \\frac{12.0}{4} = 3.0\\text{ m} \\quad (x = 0, 3, 6, 9, '
                          '12\\text{ m})$$</li>\n'
                          '  <li>Governing transition equations along $x$:\n'
                          '    $$m_x = m_1\\left(1 - \\frac{x}{L_c}\\right) = 1.5\\left(1 - \\frac{x}{12}\\right), '
                          '\\quad y_x = y_1 - (y_1 - y_2)\\frac{x}{L_c} = 3.00 - 0.90\\frac{x}{12}$$\n'
                          '    $$\\text{Bed RL}_x = \\text{Bed RL}_1 + (\\text{Bed RL}_2 - \\text{Bed '
                          'RL}_1)\\frac{x}{L_c} = 149.501 + 1.118\\frac{x}{12}$$\n'
                          '    $$\\text{WSL}_x = \\text{FSL}_1 + 2\\Delta y\\left(\\frac{x}{L_c}\\right)^2 \\; (x \\le '
                          '\\tfrac{L_c}{2}); \\quad \\text{WSL}_x = \\text{FSL}_2 - 2\\Delta y\\left(\\frac{L_c - '
                          'x}{L_c}\\right)^2 \\; (x > \\tfrac{L_c}{2})$$</li>\n'
                          '  <li>Section-by-section values substituting $x = 0, 3, 6, 9, 12\\text{ m}$:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At $x = 0\\text{ m}$ (Entry): $m_0 = 1.5(1 - 0) = 1.50$; $y_0 = 3.00 - 0 = '
                          '3.00\\text{ m}$; $\\text{Bed RL}_0 = 149.501 + 0 = 149.50\\text{ m}$; $B_0 = 18.00\\text{ '
                          'm}$</li>\n'
                          '      <li>At $x = 3\\text{ m}$: $m_3 = 1.5(1 - \\frac{3}{12}) = 1.125$; $y_3 = 3.00 - '
                          '0.90(\\frac{3}{12}) = 2.78\\text{ m}$; $\\text{Bed RL}_3 = 149.501 + 1.118(\\frac{3}{12}) = '
                          '149.78\\text{ m}$; $B_3 = 14.50\\text{ m}$</li>\n'
                          '      <li>At $x = 6\\text{ m}$ (Mid-point): $m_6 = 1.5(1 - \\frac{6}{12}) = 0.75$; $y_6 = '
                          '3.00 - 0.90(\\frac{6}{12}) = 2.55\\text{ m}$; $\\text{Bed RL}_6 = 149.501 + '
                          '1.118(\\frac{6}{12}) = 150.06\\text{ m}$; $B_6 = 11.00\\text{ m}$</li>\n'
                          '      <li>At $x = 9\\text{ m}$: $m_9 = 1.5(1 - \\frac{9}{12}) = 0.375$; $y_9 = 3.00 - '
                          '0.90(\\frac{9}{12}) = 2.32\\text{ m}$; $\\text{Bed RL}_9 = 149.501 + 1.118(\\frac{9}{12}) = '
                          '150.34\\text{ m}$; $B_9 = 8.25\\text{ m}$</li>\n'
                          '      <li>At $x = 12\\text{ m}$ (Exit / Throat): $m_{12} = 1.5(1 - \\frac{12}{12}) = 0$; '
                          '$y_{12} = 3.00 - 0.90(1) = 2.10\\text{ m}$; $\\text{Bed RL}_{12} = 149.501 + 1.118(1) = '
                          '150.62\\text{ m}$; $B_{12} = 6.30\\text{ m}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2023_q3_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': "Design the Contraction Transition for a Siphon Aqueduct using Hind's Method:\n"
                '\n'
                '**Design Tasks:**\n'
                '1. Channel fluming geometry (flumed width and length of transition).\n'
                '2. Water surface and bed elevation transition equations.\n'
                '\n'
                '**Given Channel & Flume Data:**\n'
                '- Upstream Bed Width ($B_1$) = $20.00\\text{ m}$ | Flumed Bed Width ($B_2$) = $10.00\\text{ m}$\n'
                '- Upstream Depth ($y_1$) = $2.00\\text{ m}$ | Upstream Velocity ($v_1$) = $1.00\\text{ m/s}$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Given Hydraulic Parameters at Entry and Exit:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>At Entry Section (Normal Canal Section 1):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Bed width ($B_1$) = $18.0\\text{ m}$; Side slope ($m_1$) = $1.5\\text{H}:1\\text{V}$; Water '
                'depth ($y_1$) = $3.0\\text{ m}$; Velocity ($V_1$) = $2.12\\text{ m/s}$; $\\text{TEL}_1 = '
                '152.73\\text{ m}$</li>\n'
                '      <li>Flow Area:\n'
                '        $$A_1 = (B_1 + m_1 y_1) y_1 = (18.0 + 1.5 \\times 3.0) \\times 3.0 = 22.5 \\times 3.0 = '
                '\\mathbf{67.50\\text{ m}^2}$$</li>\n'
                '      <li>Discharge ($Q$):\n'
                '        $$Q = A_1 V_1 = 67.50 \\times 2.12 = \\mathbf{143.10\\text{ m}^3/\\text{s}}$$</li>\n'
                '      <li>Velocity head ($h_{v1}$):\n'
                '        $$h_{v1} = \\frac{V_1^2}{2g} = \\frac{(2.12)^2}{2 \\times 9.81} = \\frac{4.4944}{19.62} = '
                '\\mathbf{0.229\\text{ m}}$$</li>\n'
                '      <li>Water Surface Level ($\\text{FSL}_1$) and Bed Level at Entry:\n'
                '        $$\\text{FSL}_1 = \\text{TEL}_1 - h_{v1} = 152.73 - 0.229 = \\mathbf{152.501\\text{ m}}$$\n'
                '        $$\\text{Bed RL}_1 = \\text{FSL}_1 - y_1 = 152.501 - 3.00 = \\mathbf{149.501\\text{ '
                'm}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>At Exit Section (Aqueduct Flumed Throat Section 2):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Bed width ($B_2$) = $6.3\\text{ m}$; Side slope ($m_2$) = $0$ (Vertical); Water depth '
                '($y_2$) = $2.10\\text{ m}$; Velocity ($V_2$) = $1.0\\text{ m/s}$; $\\text{TEL}_2 = 152.77\\text{ '
                'm}$</li>\n'
                '      <li>Flow Area:\n'
                '        $$A_2 = B_2 \\times y_2 = 6.30 \\times 2.10 = \\mathbf{13.23\\text{ m}^2}$$</li>\n'
                '      <li>Velocity head ($h_{v2}$):\n'
                '        $$h_{v2} = \\frac{V_2^2}{2g} = \\frac{(1.0)^2}{2 \\times 9.81} = \\frac{1.0}{19.62} = '
                '\\mathbf{0.051\\text{ m}}$$</li>\n'
                '      <li>Water Surface Level ($\\text{FSL}_2$) and Bed Level at Exit:\n'
                '        $$\\text{FSL}_2 = \\text{TEL}_2 - h_{v2} = 152.77 - 0.051 = \\mathbf{152.719\\text{ m}}$$\n'
                '        $$\\text{Bed RL}_2 = \\text{FSL}_2 - y_2 = 152.719 - 2.10 = \\mathbf{150.619\\text{ '
                'm}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Length of Contraction Transition ($L_c$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Using standard contraction splay $2\\text{H}:1\\text{V}$ (splay angle $\\theta \\approx '
                '26.5^\\circ$):\n'
                '    $$L_c = 2 \\times \\frac{B_1 - B_2}{2} = B_1 - B_2 = 18.0 - 6.3 = 11.7\\text{ m}$$</li>\n'
                '  <li>Adopt rounded transition length: $\\mathbf{L_c = 12.0\\text{ m}}$.</li>\n'
                '</ul>\n'
                '\n'
                "<strong>3. Hind's Method Transition Profiles:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Total change in water surface:\n'
                '    $$\\Delta y = \\text{FSL}_2 - \\text{FSL}_1 = 152.719 - 152.501 = +0.218\\text{ m}$$</li>\n'
                '  <li>Interval spacing ($\\Delta x$) for $4$ equal segments:\n'
                '    $$\\Delta x = \\frac{L_c}{4} = \\frac{12.0}{4} = 3.0\\text{ m} \\quad (x = 0, 3, 6, 9, 12\\text{ '
                'm})$$</li>\n'
                '  <li>Governing transition equations along $x$:\n'
                '    $$m_x = m_1\\left(1 - \\frac{x}{L_c}\\right) = 1.5\\left(1 - \\frac{x}{12}\\right), \\quad y_x = '
                'y_1 - (y_1 - y_2)\\frac{x}{L_c} = 3.00 - 0.90\\frac{x}{12}$$\n'
                '    $$\\text{Bed RL}_x = \\text{Bed RL}_1 + (\\text{Bed RL}_2 - \\text{Bed RL}_1)\\frac{x}{L_c} = '
                '149.501 + 1.118\\frac{x}{12}$$\n'
                '    $$\\text{WSL}_x = \\text{FSL}_1 + 2\\Delta y\\left(\\frac{x}{L_c}\\right)^2 \\; (x \\le '
                '\\tfrac{L_c}{2}); \\quad \\text{WSL}_x = \\text{FSL}_2 - 2\\Delta y\\left(\\frac{L_c - '
                'x}{L_c}\\right)^2 \\; (x > \\tfrac{L_c}{2})$$</li>\n'
                '  <li>Section-by-section values substituting $x = 0, 3, 6, 9, 12\\text{ m}$:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At $x = 0\\text{ m}$ (Entry): $m_0 = 1.5(1 - 0) = 1.50$; $y_0 = 3.00 - 0 = 3.00\\text{ m}$; '
                '$\\text{Bed RL}_0 = 149.501 + 0 = 149.50\\text{ m}$; $B_0 = 18.00\\text{ m}$</li>\n'
                '      <li>At $x = 3\\text{ m}$: $m_3 = 1.5(1 - \\frac{3}{12}) = 1.125$; $y_3 = 3.00 - '
                '0.90(\\frac{3}{12}) = 2.78\\text{ m}$; $\\text{Bed RL}_3 = 149.501 + 1.118(\\frac{3}{12}) = '
                '149.78\\text{ m}$; $B_3 = 14.50\\text{ m}$</li>\n'
                '      <li>At $x = 6\\text{ m}$ (Mid-point): $m_6 = 1.5(1 - \\frac{6}{12}) = 0.75$; $y_6 = 3.00 - '
                '0.90(\\frac{6}{12}) = 2.55\\text{ m}$; $\\text{Bed RL}_6 = 149.501 + 1.118(\\frac{6}{12}) = '
                '150.06\\text{ m}$; $B_6 = 11.00\\text{ m}$</li>\n'
                '      <li>At $x = 9\\text{ m}$: $m_9 = 1.5(1 - \\frac{9}{12}) = 0.375$; $y_9 = 3.00 - '
                '0.90(\\frac{9}{12}) = 2.32\\text{ m}$; $\\text{Bed RL}_9 = 149.501 + 1.118(\\frac{9}{12}) = '
                '150.34\\text{ m}$; $B_9 = 8.25\\text{ m}$</li>\n'
                '      <li>At $x = 12\\text{ m}$ (Exit / Throat): $m_{12} = 1.5(1 - \\frac{12}{12}) = 0$; $y_{12} = '
                '3.00 - 0.90(1) = 2.10\\text{ m}$; $\\text{Bed RL}_{12} = 149.501 + 1.118(1) = 150.62\\text{ m}$; '
                '$B_{12} = 6.30\\text{ m}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Extract given entry parameters: B1 = 18 m, m = 1.5:1, y1 = 3.0 m, V1 = 2.12 m/s, TEL1 = '
                         '152.73 m.',
                         'Extract given exit parameters: B2 = 6.3 m, vertical sides, y2 = 2.10 m, V2 = 1 m/s, TEL2 = '
                         '152.77 m.',
                         'Compute velocity heads (hv1 = 0.229 m, hv2 = 0.051 m) and water levels (FSL1 = 152.50 m, '
                         'FSL2 = 152.72 m) without assuming depth.',
                         'Determine contraction transition length Lc = 12.0 m using standard 2:1 splay angle.',
                         "Design reversed parabolic water surface and bed profile using Hind's method across 3 m "
                         'intervals.'],
    'topic': "Canal Fluming & Transitions: Hind's Method",
    'topic_id': 'dhs_canal_transitions_hinds',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2023},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_straight_glacis_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Selection of Fall Location in a Canal:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Topographic Alignment:</em> Located where ground slope significantly outpaces the '
                          'permissible regime canal bed slope, balancing earthwork in cutting and filling.</li>\n'
                          '  <li><em>Combined Structures:</em> Preferred at sites where the fall can be combined with '
                          'a bridge, road crossing, or canal head regulator to reduce overall construction cost.</li>\n'
                          '  <li><em>Command Area Protection:</em> Placed downstream of parent canal offtakes so full '
                          'supply head for irrigation command is preserved.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Crest Design for $Q = 40\\text{ m}^3/\\text{s}$:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $40\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.60\\text{ m}$; Bed '
                          'width ($B$) = $26.0\\text{ m}$; U/S FSL = $101.00\\text{ m}$; U/S Bed Level = $99.80\\text{ '
                          'm}$; D/S Bed Level = $98.20\\text{ m}$</li>\n'
                          '  <li>Since unflumed, crest length:\n'
                          '    $$L = B = 26.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{40}{26} = 1.538\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$) for broad-crested weir ($Q = 1.705 L H^{3/2}$):\n'
                          '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{1.538}{1.705}\\right)^{2/3} '
                          '= (0.902)^{2/3} = \\mathbf{0.934\\text{ m} \\approx 0.93\\text{ m}}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 101.00 - 0.93 = \\mathbf{100.07\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($h_c$):\n'
                          '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 100.07 - 99.80 = 0.27\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Width ($B_c$):\n'
                          '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(0.93 + 0.27) = \\frac{2}{3}(1.20) = '
                          '\\mathbf{0.80\\text{ m}}$$</li>\n'
                          '  <li>Downstream Glacis: Provide $2.5\\text{H}:1\\text{V}$ straight slope.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Cistern Sizing & Hydraulic Jump:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Total energy line at jump foot ($E_0$):\n'
                          '    $$E_0 = H_L + H = 1.60 + 0.93 = 2.53\\text{ m}$$</li>\n'
                          '  <li>Pre-jump velocity and depth (with trial $0.5 y_1 \\approx 0.15\\text{ m}$):\n'
                          '    $$V_1 \\approx \\sqrt{2g(E_0 - 0.5 y_1)} = \\sqrt{2 \\times 9.81 \\times (2.53 - 0.15)} '
                          '= \\sqrt{46.7} = 6.83\\text{ m/s}$$\n'
                          '    $$y_1 = \\frac{q}{V_1} = \\frac{1.538}{6.83} = \\mathbf{0.225\\text{ m}}$$</li>\n'
                          '  <li>Froude Number ($Fr_1$):\n'
                          '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{6.83}{\\sqrt{9.81 \\times 0.225}} = '
                          '\\frac{6.83}{1.486} = 4.60$$</li>\n'
                          "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                          '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = '
                          '\\frac{0.225}{2}\\left(\\sqrt{1 + 8(4.60)^2} - 1\\right) = 0.1125 \\times (\\sqrt{170.2} - '
                          '1) = 0.1125 \\times 12.05 = \\mathbf{1.36\\text{ m}}$$</li>\n'
                          '  <li>Length of Cistern ($L_c$):\n'
                          '    $$L_c = 5(y_2 - y_1) = 5(1.36 - 0.225) = 5 \\times 1.135 = \\mathbf{5.68\\text{ m} '
                          '\\approx 6.0\\text{ m}}$$</li>\n'
                          '  <li>Cistern Bed Level (with depression $x = 0.25\\text{ m}$ below d/s bed):\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 98.20 - 0.25 = '
                          '\\mathbf{97.95\\text{ m}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q3_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (b)',
    'qno': 'Q.3 (b)',
    'question': 'Selection of fall location and design of an Unflumed Straight Glacis Fall:\n'
                '\n'
                '**Tasks:**\n'
                '1. Criteria for selecting the location of canal falls along a channel alignment.\n'
                '2. Design the Crest and Cistern for an unflumed straight glacis non-metered fall.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Selection of Fall Location in a Canal:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Topographic Alignment:</em> Located where ground slope significantly outpaces the '
                'permissible regime canal bed slope, balancing earthwork in cutting and filling.</li>\n'
                '  <li><em>Combined Structures:</em> Preferred at sites where the fall can be combined with a bridge, '
                'road crossing, or canal head regulator to reduce overall construction cost.</li>\n'
                '  <li><em>Command Area Protection:</em> Placed downstream of parent canal offtakes so full supply '
                'head for irrigation command is preserved.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Crest Design for $Q = 40\\text{ m}^3/\\text{s}$:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $40\\text{ m}^3/\\text{s}$; Drop ($H_L$) = $1.60\\text{ m}$; Bed width ($B$) '
                '= $26.0\\text{ m}$; U/S FSL = $101.00\\text{ m}$; U/S Bed Level = $99.80\\text{ m}$; D/S Bed Level = '
                '$98.20\\text{ m}$</li>\n'
                '  <li>Since unflumed, crest length:\n'
                '    $$L = B = 26.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity:\n'
                '    $$q = \\frac{Q}{L} = \\frac{40}{26} = 1.538\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$) for broad-crested weir ($Q = 1.705 L H^{3/2}$):\n'
                '    $$H = \\left(\\frac{q}{1.705}\\right)^{2/3} = \\left(\\frac{1.538}{1.705}\\right)^{2/3} = '
                '(0.902)^{2/3} = \\mathbf{0.934\\text{ m} \\approx 0.93\\text{ m}}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 101.00 - 0.93 = \\mathbf{100.07\\text{ m}}$$</li>\n'
                '  <li>Height of crest above u/s bed ($h_c$):\n'
                '    $$h_c = \\text{Crest Level} - \\text{U/S Bed Level} = 100.07 - 99.80 = 0.27\\text{ m}$$</li>\n'
                '  <li>Crest Width ($B_c$):\n'
                '    $$B_c = \\frac{2}{3}(H + h_c) = \\frac{2}{3}(0.93 + 0.27) = \\frac{2}{3}(1.20) = '
                '\\mathbf{0.80\\text{ m}}$$</li>\n'
                '  <li>Downstream Glacis: Provide $2.5\\text{H}:1\\text{V}$ straight slope.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Cistern Sizing & Hydraulic Jump:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Total energy line at jump foot ($E_0$):\n'
                '    $$E_0 = H_L + H = 1.60 + 0.93 = 2.53\\text{ m}$$</li>\n'
                '  <li>Pre-jump velocity and depth (with trial $0.5 y_1 \\approx 0.15\\text{ m}$):\n'
                '    $$V_1 \\approx \\sqrt{2g(E_0 - 0.5 y_1)} = \\sqrt{2 \\times 9.81 \\times (2.53 - 0.15)} = '
                '\\sqrt{46.7} = 6.83\\text{ m/s}$$\n'
                '    $$y_1 = \\frac{q}{V_1} = \\frac{1.538}{6.83} = \\mathbf{0.225\\text{ m}}$$</li>\n'
                '  <li>Froude Number ($Fr_1$):\n'
                '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{6.83}{\\sqrt{9.81 \\times 0.225}} = '
                '\\frac{6.83}{1.486} = 4.60$$</li>\n'
                "  <li>Sequent depth ($y_2$) by Belanger's equation:\n"
                '    $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right) = \\frac{0.225}{2}\\left(\\sqrt{1 + '
                '8(4.60)^2} - 1\\right) = 0.1125 \\times (\\sqrt{170.2} - 1) = 0.1125 \\times 12.05 = '
                '\\mathbf{1.36\\text{ m}}$$</li>\n'
                '  <li>Length of Cistern ($L_c$):\n'
                '    $$L_c = 5(y_2 - y_1) = 5(1.36 - 0.225) = 5 \\times 1.135 = \\mathbf{5.68\\text{ m} \\approx '
                '6.0\\text{ m}}$$</li>\n'
                '  <li>Cistern Bed Level (with depression $x = 0.25\\text{ m}$ below d/s bed):\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 98.20 - 0.25 = \\mathbf{97.95\\text{ '
                'm}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Explain criteria for canal fall location: balancing cutting/filling, combining with bridges, '
                         'command preservation.',
                         'Determine unflumed crest length L = 26 m, q = 1.538 cumecs/m, and head H = 0.93 m.',
                         'Fix Crest Level = 100.07 m (crest height hc = 0.27 m) and top width Bc = 0.80 m.',
                         'Compute pre-jump depth y1 = 0.225 m, Fr1 = 4.60, and sequent depth y2 = 1.36 m.',
                         'Size cistern: length Lc = 6.0 m and depressed bed RL = 97.95 m.'],
    'topic': 'Straight Glacis Non-Metered Canal Fall Design',
    'topic_id': 'dhs_straight_glacis_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_sarda_canal_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Selection of Fall Location in a Canal:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Earthwork Optimization:</em> Positioned where ground slope outpaces the canal '
                          'gradient to balance cut and fill volumes.</li>\n'
                          '  <li><em>Combined Road Bridges:</em> Co-locating falls with road bridges or cross-drainage '
                          'structures saves abutment and wing wall costs.</li>\n'
                          '  <li><em>Preservation of Full Command:</em> Kept downstream of head regulators feeding '
                          'minor channels to maintain required driving head.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Primary Structural Components of a Sarda Type Fall:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>1. Upstream Approach & Bed Protection:</strong> Upstream horizontal '
                          'brick/concrete floor terminating in a vertical upstream cutoff curtain.</li>\n'
                          '  <li><strong>2. Crest Wall:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Rectangular crest (for drops $H_L \\le 0.9\\text{ m}$) or Trapezoidal crest (for '
                          'drops $H_L > 0.9\\text{ m}$) with vertical upstream face and $1:8$ downstream slope.</li>\n'
                          '      <li>Crest length equals channel bed width ($L = B$).</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>3. Depressed Cistern:</strong> A sunken water cushion floor below downstream '
                          'bed level to absorb the impact of the falling nappe and prevent floor erosion. Length $L_c '
                          '= 5 \\sqrt{H_L \\cdot y}$, depression $x = \\frac{1}{4}(H_L \\cdot y)^{2/3}$.</li>\n'
                          '  <li><strong>4. Downstream Impervious Floor:</strong> Extended impervious floor providing '
                          'required Bligh/Khosla creep length.</li>\n'
                          '  <li><strong>5. Downstream Cutoff Curtain & Launching Apron:</strong> Vertical cutoff wall '
                          'preventing piping, flanked by flexible stone pitching.</li>\n'
                          '  <li><strong>6. Deflector Sill:</strong> Small sill ($10\\text{--}15\\text{ cm}$ high) '
                          'placed at the downstream end of the cistern to create a favorable ground roller.</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q3_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.3 (c) [OR]',
    'qno': 'Q.3 (c) [OR]',
    'question': 'Selection of fall location and longitudinal section of Sarda Fall:\n'
                '\n'
                '**Tasks:**\n'
                '1. Selection criteria for locating falls in a canal network (balancing excavation, command area).\n'
                '2. Draw a neat longitudinal section of a Sarda Type Fall labeling all components:\n'
                '   - Crest wall, impervious floor, cistern, cutoffs, and energy dissipation blocks.',
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Selection of Fall Location in a Canal:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Earthwork Optimization:</em> Positioned where ground slope outpaces the canal gradient to '
                'balance cut and fill volumes.</li>\n'
                '  <li><em>Combined Road Bridges:</em> Co-locating falls with road bridges or cross-drainage '
                'structures saves abutment and wing wall costs.</li>\n'
                '  <li><em>Preservation of Full Command:</em> Kept downstream of head regulators feeding minor '
                'channels to maintain required driving head.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Primary Structural Components of a Sarda Type Fall:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>1. Upstream Approach & Bed Protection:</strong> Upstream horizontal brick/concrete '
                'floor terminating in a vertical upstream cutoff curtain.</li>\n'
                '  <li><strong>2. Crest Wall:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Rectangular crest (for drops $H_L \\le 0.9\\text{ m}$) or Trapezoidal crest (for drops $H_L '
                '> 0.9\\text{ m}$) with vertical upstream face and $1:8$ downstream slope.</li>\n'
                '      <li>Crest length equals channel bed width ($L = B$).</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>3. Depressed Cistern:</strong> A sunken water cushion floor below downstream bed level '
                'to absorb the impact of the falling nappe and prevent floor erosion. Length $L_c = 5 \\sqrt{H_L '
                '\\cdot y}$, depression $x = \\frac{1}{4}(H_L \\cdot y)^{2/3}$.</li>\n'
                '  <li><strong>4. Downstream Impervious Floor:</strong> Extended impervious floor providing required '
                'Bligh/Khosla creep length.</li>\n'
                '  <li><strong>5. Downstream Cutoff Curtain & Launching Apron:</strong> Vertical cutoff wall '
                'preventing piping, flanked by flexible stone pitching.</li>\n'
                '  <li><strong>6. Deflector Sill:</strong> Small sill ($10\\text{--}15\\text{ cm}$ high) placed at the '
                'downstream end of the cistern to create a favorable ground roller.</li>\n'
                '</ul>',
    'solution_points': [ 'Explain site selection criteria: earthwork balance, combined bridge crossings, command level '
                         'protection.',
                         'List core components: u/s approach floor, crest wall (trapezoidal with 1:8 slope), depressed '
                         'cistern, d/s floor, cutoff walls, deflector sill.',
                         'Describe depressed cistern dimensions: Lc = 5 * sqrt(HL * y) and x = (1/4)*(HL * y)^(2/3).'],
    'topic': 'Sarda Type Canal Fall Components & L-Section',
    'topic_id': 'dhs_sarda_canal_fall',
    'type': 'Theory / Diagram',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_stilling_basin_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Design discharge ($Q$) = $13875\\text{ m}^3/\\text{s}$; Crest length ($L$) = '
                          '$183.0\\text{ m}$</li>\n'
                          '  <li>Discharge intensity ($q$):\n'
                          '    $$q = \\frac{Q}{L} = \\frac{13875}{183} = \\mathbf{75.82\\text{ '
                          'm}^3/\\text{s/m}}$$</li>\n'
                          '  <li>Tailwater Level ($TWL$) = $180.30\\text{ m}$; Tailwater depth ($y_{tw}$) = '
                          '$13.80\\text{ m}$</li>\n'
                          '  <li>River Bed Level:\n'
                          '    $$\\text{River Bed Level} = TWL - y_{tw} = 180.30 - 13.80 = \\mathbf{166.50\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Post-jump sequent depth ($y_2$) = $18.79\\text{ m}$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Basin Floor Elevation & Depression Depth:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>To stabilize the hydraulic jump within the basin, tailwater level must match '
                          'post-jump water surface ($\\text{Basin Floor Level} + y_2 = TWL$):\n'
                          '    $$\\text{Basin Floor Level} = TWL - y_2 = 180.30 - 18.79 = \\mathbf{161.51\\text{ '
                          'm}}$$</li>\n'
                          '  <li><strong>Depth of Basin Depression below River Bed:</strong>\n'
                          '    $$\\text{Basin Depth} = \\text{River Bed Level} - \\text{Basin Floor Level} = 166.50 - '
                          '161.51 = \\mathbf{4.99\\text{ m} \\approx 5.00\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Basin Length ($L_b$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Pre-jump depth ($y_1$) estimation from momentum relation:\n'
                          '    $$y_1 y_2 (y_1 + y_2) = \\frac{2 q^2}{g} \\implies y_1 \\cdot y_2^2 \\approx '
                          '\\frac{2(75.82)^2}{9.81} = \\frac{11497}{9.81} = 1172$$\n'
                          '    $$y_1 \\approx \\frac{1172}{y_2^2} = \\frac{1172}{(18.79)^2} = \\frac{1172}{353.06} '
                          '\\approx \\mathbf{3.32\\text{ m}}$$</li>\n'
                          '  <li>Incoming Froude Number ($Fr_1$):\n'
                          '    $$V_1 = \\frac{q}{y_1} = \\frac{75.82}{3.32} = 22.84\\text{ m/s}$$\n'
                          '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{22.84}{\\sqrt{9.81 \\times 3.32}} = '
                          '\\frac{22.84}{5.707} = \\mathbf{4.00}$$</li>\n'
                          '  <li>Using IS: 4997 Type-II stilling basin length:\n'
                          '    $$L_b = 4.3 \\cdot y_2 = 4.3 \\times 18.79 = \\mathbf{80.80\\text{ m} \\approx '
                          '81.0\\text{ m}}$$\n'
                          '    $$\\text{Or by conservative rule: } L_b = 5 (y_2 - y_1) = 5(18.79 - 3.32) = 5 \\times '
                          '15.47 = \\mathbf{77.35\\text{ m}}$$</li>\n'
                          '  <li>Adopt Basin Length $L_b = \\mathbf{80.0\\text{ m}}$.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Sizing of Basin Blocks & Appurtenances (IS: 4997):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Chute Blocks:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Height ($h_1$): $h_1 = y_1 = 3.32\\text{ m} \\approx 3.30\\text{ m}$</li>\n'
                          '      <li>Width and spacing ($w_1$): $w_1 = y_1 \\approx 3.30\\text{ m}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Baffle Piers / Basin Blocks:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>For high velocity ($V_1 = 22.84\\text{ m/s} > 15\\text{ m/s}$, IS Type-II), '
                          'baffle blocks are omitted or replaced by heavy dentated sills to avoid cavitation '
                          'damage.</li>\n'
                          '      <li>Dentated end sill height ($h_3$):\n'
                          '        $$h_3 = 0.20 \\, y_2 = 0.20 \\times 18.79 = \\mathbf{3.76\\text{ m} \\approx '
                          '3.80\\text{ m}}$$</li>\n'
                          '      <li>Dentated sill tooth width and spacing ($w_3$):\n'
                          '        $$w_3 = 0.15 \\, y_2 = 0.15 \\times 18.79 = \\mathbf{2.82\\text{ m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2023_q4_a',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (a)',
    'qno': 'Q.4 (a)',
    'question': 'Design a Stilling Basin for an Ogee Spillway:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Basin length ($L_b$) and basin floor depression depth.\n'
                '2. Sizing and layout of chute blocks, baffle piers, and dentated end sill.\n'
                '\n'
                '**Given Spillway Data:**\n'
                '- Design Discharge Intensity: $q = 20\\text{ m}^3/\\text{s/m}$\n'
                '- Spillway Crest Head: $H_d = 8.00\\text{ m}$ | Drop from crest to river bed = $30.00\\text{ m}$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Design discharge ($Q$) = $13875\\text{ m}^3/\\text{s}$; Crest length ($L$) = $183.0\\text{ '
                'm}$</li>\n'
                '  <li>Discharge intensity ($q$):\n'
                '    $$q = \\frac{Q}{L} = \\frac{13875}{183} = \\mathbf{75.82\\text{ m}^3/\\text{s/m}}$$</li>\n'
                '  <li>Tailwater Level ($TWL$) = $180.30\\text{ m}$; Tailwater depth ($y_{tw}$) = $13.80\\text{ '
                'm}$</li>\n'
                '  <li>River Bed Level:\n'
                '    $$\\text{River Bed Level} = TWL - y_{tw} = 180.30 - 13.80 = \\mathbf{166.50\\text{ m}}$$</li>\n'
                '  <li>Post-jump sequent depth ($y_2$) = $18.79\\text{ m}$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Basin Floor Elevation & Depression Depth:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>To stabilize the hydraulic jump within the basin, tailwater level must match post-jump water '
                'surface ($\\text{Basin Floor Level} + y_2 = TWL$):\n'
                '    $$\\text{Basin Floor Level} = TWL - y_2 = 180.30 - 18.79 = \\mathbf{161.51\\text{ m}}$$</li>\n'
                '  <li><strong>Depth of Basin Depression below River Bed:</strong>\n'
                '    $$\\text{Basin Depth} = \\text{River Bed Level} - \\text{Basin Floor Level} = 166.50 - 161.51 = '
                '\\mathbf{4.99\\text{ m} \\approx 5.00\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Basin Length ($L_b$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Pre-jump depth ($y_1$) estimation from momentum relation:\n'
                '    $$y_1 y_2 (y_1 + y_2) = \\frac{2 q^2}{g} \\implies y_1 \\cdot y_2^2 \\approx '
                '\\frac{2(75.82)^2}{9.81} = \\frac{11497}{9.81} = 1172$$\n'
                '    $$y_1 \\approx \\frac{1172}{y_2^2} = \\frac{1172}{(18.79)^2} = \\frac{1172}{353.06} \\approx '
                '\\mathbf{3.32\\text{ m}}$$</li>\n'
                '  <li>Incoming Froude Number ($Fr_1$):\n'
                '    $$V_1 = \\frac{q}{y_1} = \\frac{75.82}{3.32} = 22.84\\text{ m/s}$$\n'
                '    $$Fr_1 = \\frac{V_1}{\\sqrt{g y_1}} = \\frac{22.84}{\\sqrt{9.81 \\times 3.32}} = '
                '\\frac{22.84}{5.707} = \\mathbf{4.00}$$</li>\n'
                '  <li>Using IS: 4997 Type-II stilling basin length:\n'
                '    $$L_b = 4.3 \\cdot y_2 = 4.3 \\times 18.79 = \\mathbf{80.80\\text{ m} \\approx 81.0\\text{ m}}$$\n'
                '    $$\\text{Or by conservative rule: } L_b = 5 (y_2 - y_1) = 5(18.79 - 3.32) = 5 \\times 15.47 = '
                '\\mathbf{77.35\\text{ m}}$$</li>\n'
                '  <li>Adopt Basin Length $L_b = \\mathbf{80.0\\text{ m}}$.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Sizing of Basin Blocks & Appurtenances (IS: 4997):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Chute Blocks:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Height ($h_1$): $h_1 = y_1 = 3.32\\text{ m} \\approx 3.30\\text{ m}$</li>\n'
                '      <li>Width and spacing ($w_1$): $w_1 = y_1 \\approx 3.30\\text{ m}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Baffle Piers / Basin Blocks:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>For high velocity ($V_1 = 22.84\\text{ m/s} > 15\\text{ m/s}$, IS Type-II), baffle blocks '
                'are omitted or replaced by heavy dentated sills to avoid cavitation damage.</li>\n'
                '      <li>Dentated end sill height ($h_3$):\n'
                '        $$h_3 = 0.20 \\, y_2 = 0.20 \\times 18.79 = \\mathbf{3.76\\text{ m} \\approx 3.80\\text{ '
                'm}}$$</li>\n'
                '      <li>Dentated sill tooth width and spacing ($w_3$):\n'
                '        $$w_3 = 0.15 \\, y_2 = 0.15 \\times 18.79 = \\mathbf{2.82\\text{ m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Compute discharge intensity q = 75.82 cumecs/m and river bed level = 166.50 m.',
                         'Determine depressed basin floor level = 180.30 - 18.79 = 161.51 m (depression depth = 5.0 '
                         'm).',
                         'Calculate pre-jump depth y1 = 3.32 m and incoming Fr1 = 4.00.',
                         'Size basin length Lb = 4.3 * y2 = 80.8 m (adopt 80.0 m).',
                         'Specify chute blocks (height = 3.3 m) and dentated end sill (height = 3.8 m).'],
    'topic': 'Stilling Basin Hydraulic Design',
    'topic_id': 'dhs_stilling_basin_design',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_ogee_spillway_downstream_profile',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Hydraulic Parameters & Effective Crest Length:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $5$; Span '
                          'width ($L_{span}$) = $14.0\\text{ m}$</li>\n'
                          '  <li>Total clear crest length ($L$):\n'
                          '    $$L = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                          '  <li>Number of intermediate piers ($N$):\n'
                          '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                          '  <li>Given $K_p = 0.01$, $K_a = 0.10$, and $C_d = 2.21$, effective crest length ($L_e$):\n'
                          '    $$L_e = L - 2(N K_p + K_a) H_d = 70.0 - 2(4 \\times 0.01 + 0.10) H_d = 70.0 - 0.28 '
                          'H_d$$</li>\n'
                          '  <li>Solving for design head $H_d$ using $Q = C_d \\cdot L_e \\cdot H_d^{3/2}$:\n'
                          '    $$10000 = 2.21 (70.0 - 0.28 H_d) H_d^{3/2} \\implies \\mathbf{H_d = 16.90\\text{ '
                          'm}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Downstream WES Profile Equation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Standard WES equation for vertical upstream face:\n'
                          '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                          'H_d^{0.85}}$$\n'
                          '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.90)^{0.85} = 22.146 \\implies '
                          '\\mathbf{y = \\frac{x^{1.85}}{22.146}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Tangent Point ($P_t$) with $0.8\\text{H}:1\\text{V}$ Glacis Slope:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Glacis slope ($m = 0.8$):\n'
                          '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                          '  <li>Differentiating profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                          '    $$\\frac{dy}{dx} = \\frac{1.85 \\, x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\, '
                          'x_t^{0.85}}{22.146} = 1.25$$\n'
                          '    $$x_t = \\left(\\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85}\\right)^{1/0.85} = '
                          '\\left(\\frac{1.25 \\times 22.146}{1.85}\\right)^{1/0.85} = (14.964)^{1.1765} = '
                          '\\mathbf{24.28\\text{ m}}$$\n'
                          '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.28)^{1.85}}{22.146} = '
                          '\\mathbf{16.40\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                          '\\frac{x^{1.85}}{22.146}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $x = 0\\text{ m}$: $y = \\frac{0^{1.85}}{22.146} = 0.00\\text{ m}$</li>\n'
                          '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.146} = 0.89\\text{ m}$</li>\n'
                          '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.146} = 3.20\\text{ m}$</li>\n'
                          '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.146} = 6.78\\text{ m}$</li>\n'
                          '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.146} = 11.53\\text{ m}$</li>\n'
                          '  <li>At $x = 24.28\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.28)^{1.85}}{22.146} '
                          '= 16.40\\text{ m}$ (transitions to straight slope $0.8\\text{H}:1\\text{V}$).</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q4_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (b)',
    'qno': 'Q.4 (b)',
    'question': 'Design the downstream profile of an **Ogee Spillway**:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. USBR downstream profile coordinates equation ($x^{1.85} = 2 H_d^{0.85} y$).\n'
                '2. Tangent location with downstream glacis.\n'
                '\n'
                '**Given Spillway Data:**\n'
                '- Height of Spillway Crest from River Bed = $100.00\\text{ m}$\n'
                '- Number of Spans = $5$ | Clear Span Width = $15.00\\text{ m}$ each\n'
                '- Design Head: $H_d = 12.00\\text{ m}$\n'
                '- Pier Thickness = $3.00\\text{ m}$ (Type-III pier as per IS: 6934-1973)',
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters & Effective Crest Length:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $5$; Span width '
                '($L_{span}$) = $14.0\\text{ m}$</li>\n'
                '  <li>Total clear crest length ($L$):\n'
                '    $$L = n \\times L_{span} = 5 \\times 14.0 = 70.0\\text{ m}$$</li>\n'
                '  <li>Number of intermediate piers ($N$):\n'
                '    $$N = n - 1 = 5 - 1 = 4$$</li>\n'
                '  <li>Given $K_p = 0.01$, $K_a = 0.10$, and $C_d = 2.21$, effective crest length ($L_e$):\n'
                '    $$L_e = L - 2(N K_p + K_a) H_d = 70.0 - 2(4 \\times 0.01 + 0.10) H_d = 70.0 - 0.28 H_d$$</li>\n'
                '  <li>Solving for design head $H_d$ using $Q = C_d \\cdot L_e \\cdot H_d^{3/2}$:\n'
                '    $$10000 = 2.21 (70.0 - 0.28 H_d) H_d^{3/2} \\implies \\mathbf{H_d = 16.90\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Downstream WES Profile Equation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Standard WES equation for vertical upstream face:\n'
                '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                'H_d^{0.85}}$$\n'
                '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.90)^{0.85} = 22.146 \\implies \\mathbf{y = '
                '\\frac{x^{1.85}}{22.146}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Tangent Point ($P_t$) with $0.8\\text{H}:1\\text{V}$ Glacis Slope:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Glacis slope ($m = 0.8$):\n'
                '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.8} = 1.25$$</li>\n'
                '  <li>Differentiating profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                '    $$\\frac{dy}{dx} = \\frac{1.85 \\, x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\, '
                'x_t^{0.85}}{22.146} = 1.25$$\n'
                '    $$x_t = \\left(\\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85}\\right)^{1/0.85} = \\left(\\frac{1.25 '
                '\\times 22.146}{1.85}\\right)^{1/0.85} = (14.964)^{1.1765} = \\mathbf{24.28\\text{ m}}$$\n'
                '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(24.28)^{1.85}}{22.146} = '
                '\\mathbf{16.40\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                '\\frac{x^{1.85}}{22.146}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $x = 0\\text{ m}$: $y = \\frac{0^{1.85}}{22.146} = 0.00\\text{ m}$</li>\n'
                '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{22.146} = 0.89\\text{ m}$</li>\n'
                '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{22.146} = 3.20\\text{ m}$</li>\n'
                '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{22.146} = 6.78\\text{ m}$</li>\n'
                '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{22.146} = 11.53\\text{ m}$</li>\n'
                '  <li>At $x = 24.28\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(24.28)^{1.85}}{22.146} = '
                '16.40\\text{ m}$ (transitions to straight slope $0.8\\text{H}:1\\text{V}$).</li>\n'
                '</ul>',
    'solution_points': [ 'Compute effective length Le = 70.0 - 0.28*Hd and solve for Hd = 16.90 m.',
                         'Write WES downstream profile equation y = x^1.85 / 22.146.',
                         'Calculate tangent point coordinates xt = 24.28 m and yt = 16.40 m for slope 0.8:1.',
                         'Tabulate profile coordinates from crest to tangent point.'],
    'topic': 'Ogee Spillway Downstream Profile Design',
    'topic_id': 'dhs_ogee_spillway_downstream_profile',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_upper_nappe_side_wall',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Upper Nappe Profile Formulation (USBR / WES):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The upper surface of the sheet of water spilling over an aerated sharp-crested weir '
                          'forms the upper nappe.</li>\n'
                          '  <li>For design head $H_d$, coordinates of upper nappe ($x$ measured positive downstream '
                          'from crest, $y$ vertical upward):\n'
                          '    $$y_u = H_d \\left[1 - 0.5 \\left(\\frac{x}{H_d}\\right)^{1.85}\\right] \\quad '
                          '(\\text{for downstream reach})$$</li>\n'
                          '  <li>At the spillway crest ($x = 0$): Upper nappe height above crest is $H_d$.</li>\n'
                          '  <li>Upstream of crest ($-x$ direction): The upper nappe rises slightly due to backwater '
                          'stagnation before leveling off to the reservoir water surface ($H_d + h_v$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Height of Training / Side Wall Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Training walls flanking the spillway chute must contain high-velocity discharge and '
                          'spray without overtopping.</li>\n'
                          '  <li><strong>Water Depth on Chute ($d$):</strong>\n'
                          '    At any section along the chute with velocity $V$, clear water depth $d = '
                          '\\frac{q}{V}$.</li>\n'
                          '  <li><strong>Air Entrainment Allowance:</strong> High-velocity flow entrains air, swelling '
                          'the flow thickness. Bulking factor:\n'
                          '    $$d_{bulked} = \\frac{d}{1 - C_{air}} \\approx 1.20\\text{ to }1.25\\, d$$</li>\n'
                          '  <li><strong>Freeboard ($FB$):</strong> Freeboard above bulked water surface based on flow '
                          'velocity:\n'
                          '    $$FB = 0.60 + 0.04 V \\cdot d^{1/3}$$</li>\n'
                          '  <li><strong>Total Height of Side Wall ($H_{wall}$):</strong>\n'
                          '    $$H_{wall} = d_{bulked} + FB = 1.25 d + (0.60 + 0.04 V d^{1/3})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2023_q4_c',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.4 (c) [OR]',
    'qno': 'Q.4 (c) [OR]',
    'question': 'Design of Upper Nappe Water Profile and Side Training Walls:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Upper nappe trajectory profile coordinates over an ogee crest.\n'
                '2. Design height and freeboard for downstream side training walls.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Upper Nappe Profile Formulation (USBR / WES):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The upper surface of the sheet of water spilling over an aerated sharp-crested weir forms the '
                'upper nappe.</li>\n'
                '  <li>For design head $H_d$, coordinates of upper nappe ($x$ measured positive downstream from crest, '
                '$y$ vertical upward):\n'
                '    $$y_u = H_d \\left[1 - 0.5 \\left(\\frac{x}{H_d}\\right)^{1.85}\\right] \\quad (\\text{for '
                'downstream reach})$$</li>\n'
                '  <li>At the spillway crest ($x = 0$): Upper nappe height above crest is $H_d$.</li>\n'
                '  <li>Upstream of crest ($-x$ direction): The upper nappe rises slightly due to backwater stagnation '
                'before leveling off to the reservoir water surface ($H_d + h_v$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Height of Training / Side Wall Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Training walls flanking the spillway chute must contain high-velocity discharge and spray '
                'without overtopping.</li>\n'
                '  <li><strong>Water Depth on Chute ($d$):</strong>\n'
                '    At any section along the chute with velocity $V$, clear water depth $d = \\frac{q}{V}$.</li>\n'
                '  <li><strong>Air Entrainment Allowance:</strong> High-velocity flow entrains air, swelling the flow '
                'thickness. Bulking factor:\n'
                '    $$d_{bulked} = \\frac{d}{1 - C_{air}} \\approx 1.20\\text{ to }1.25\\, d$$</li>\n'
                '  <li><strong>Freeboard ($FB$):</strong> Freeboard above bulked water surface based on flow '
                'velocity:\n'
                '    $$FB = 0.60 + 0.04 V \\cdot d^{1/3}$$</li>\n'
                '  <li><strong>Total Height of Side Wall ($H_{wall}$):</strong>\n'
                '    $$H_{wall} = d_{bulked} + FB = 1.25 d + (0.60 + 0.04 V d^{1/3})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Formulate upper nappe coordinates: yu = Hd * [1 - 0.5*(x/Hd)^1.85].',
                         'Calculate water depth d = q/V along the chute.',
                         'Incorporate 20-25% air entrainment bulking allowance: dbulked = 1.25 * d.',
                         'Determine side wall height: Hwall = dbulked + FB = 1.25*d + 0.60 + 0.04*V*d^(1/3).'],
    'topic': 'Upper Nappe Profile & Side Training Wall Design',
    'topic_id': 'dhs_upper_nappe_side_wall',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2023},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_stability',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Net Force Summary & Factors of Safety Verification (Figure-1: $H = 52\\text{ m}, '
                          "B = 66\\text{ m}, b_1 = 7.5\\text{ m}, b_3 = 38.5\\text{ m}, h = 50\\text{ m}, h' = "
                          '10\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Verified Force & Moment Components:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Total Restoring Weight ($\\sum W$) = $\\mathbf{45243.4\\text{ kN}}$; Total Normal '
                          'Uplift Force ($\\sum U$) = $\\mathbf{14232.0\\text{ kN}}$</li>\n'
                          '      <li>Net Vertical Force:\n'
                          '        $$\\sum V = \\sum W - \\sum U = 45243.4 - 14232.0 = \\mathbf{31011.4\\text{ '
                          'kN}}$$</li>\n'
                          '      <li>Net Horizontal Water Thrust:\n'
                          '        $$\\sum H = P_w - P_{tw} = 12262.5 - 490.5 = \\mathbf{11772.0\\text{ kN}}$$</li>\n'
                          '      <li>Total Restoring Moment about Toe ($\\sum M_R$) = $\\mathbf{1927918\\text{ '
                          'kN}\\cdot\\text{m}}$</li>\n'
                          '      <li>Total Overturning Moment about Toe:\n'
                          '        $$\\sum M_O = M_{Ow} + M_U = 204416 + 537460 = \\mathbf{741876\\text{ '
                          'kN}\\cdot\\text{m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 25%;">Stability Criterion</th>\n'
                          '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                          '      <th style="width: 15%;">Calculated</th>\n'
                          '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                          '      <th style="width: 10%;">Status</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                          '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{1927918}{741876}$</td>\n'
                          '      <td>$\\mathbf{2.60}$</td>\n'
                          '      <td>$\\ge 1.50$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                          '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 31011.4}{11772.0} = '
                          '\\frac{23258.6}{11772.0}$</td>\n'
                          '      <td>$\\mathbf{1.98}$</td>\n'
                          '      <td>$\\ge 1.00$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                          '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 31011.4) '
                          '+ (66.0 \\times 1400)}{11772.0}$</td>\n'
                          '      <td>$\\mathbf{9.82}$</td>\n'
                          '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>\n'
                          '\n'
                          '<strong>2. Resultant Location & Base Normal Stresses ($\\sigma_y$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Distance of Resultant from Toe ($\\bar{x}$):</strong>\n'
                          '    $$\\bar{x} = \\frac{\\sum M_R - \\sum M_O}{\\sum V} = \\frac{1927918 - 741876}{31011.4} '
                          '= \\frac{1186042}{31011.4} = \\mathbf{38.25\\text{ m from toe}}$$</li>\n'
                          '  <li><strong>Eccentricity ($e$):</strong>\n'
                          '    $$e = \\frac{B}{2} - \\bar{x} = \\frac{66.0}{2} - 38.25 = 33.00 - 38.25 = '
                          '\\mathbf{-5.25\\text{ m}}$$\n'
                          '    $$e_{max} = \\frac{B}{6} = \\frac{66.0}{6} = \\mathbf{11.00\\text{ m}} \\implies |e| = '
                          '5.25\\text{ m} < 11.00\\text{ m} \\quad (\\mathbf{No \\ Tension \\ Developed})$$</li>\n'
                          '  <li><strong>Normal Stresses at Base Profile:</strong>\n'
                          '    $$\\sigma_{toe} = \\frac{\\sum V}{B}\\left(1 + \\frac{6e}{B}\\right) = '
                          '\\frac{31011.4}{66.0}\\left(1 + \\frac{6(-5.25)}{66.0}\\right) = 469.87 \\times (1 - '
                          '0.4773) = \\mathbf{245.7\\text{ kPa (Compression)}}$$\n'
                          '    $$\\sigma_{heel} = \\frac{\\sum V}{B}\\left(1 - \\frac{6e}{B}\\right) = '
                          '\\frac{31011.4}{66.0}\\left(1 - \\frac{6(-5.25)}{66.0}\\right) = 469.87 \\times (1 + '
                          '0.4773) = \\mathbf{694.0\\text{ kPa (Compression)}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Principal and Shear Stresses at Heel and Toe:</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 15%;">Location</th>\n'
                          '      <th style="width: 27%;">Face Slope & Fluid Pressure</th>\n'
                          '      <th style="width: 29%;">Principal Stress ($\\sigma_1$) Formula & Result</th>\n'
                          '      <th style="width: 29%;">Shear Stress ($\\tau$) Formula & Result</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Downstream Toe</strong></td>\n'
                          '      <td>$\\tan \\phi_d = \\frac{b_3}{H} = \\frac{38.5}{52.0} = 0.7404$<br>$\\sec^2 '
                          "\\phi_d = 1 + \\tan^2 \\phi_d = 1 + (0.7404)^2 = 1.5482$<br>$p' = \\gamma_w h' = 9.81 "
                          '\\times 10.0 = 98.1\\text{ kPa}$</td>\n'
                          "      <td>$\\sigma_{1,toe} = \\sigma_{toe}\\sec^2 \\phi_d - p'\\tan^2 \\phi_d$<br>$= "
                          '(245.7)(1.5482) - (98.1)(0.5482)$<br>$= 380.4 - 53.8 = \\mathbf{326.6\\text{ kPa '
                          '(Compression)}}$</td>\n'
                          "      <td>$\\tau_{toe} = (\\sigma_{toe} - p')\\tan \\phi_d$<br>$= (245.7 - 98.1) \\times "
                          '0.7404$<br>$= \\mathbf{109.3\\text{ kPa}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Upstream Heel</strong></td>\n'
                          '      <td>$\\tan \\phi_u = \\frac{b_1}{h} = \\frac{7.5}{50.0} = 0.1500$<br>$\\sec^2 \\phi_u '
                          '= 1 + \\tan^2 \\phi_u = 1 + (0.1500)^2 = 1.0225$<br>$p = \\gamma_w h = 9.81 \\times 50.0 = '
                          '490.5\\text{ kPa}$</td>\n'
                          '      <td>$\\sigma_{1,heel} = \\sigma_{heel}\\sec^2 \\phi_u - p\\tan^2 \\phi_u$<br>$= '
                          '(694.0)(1.0225) - (490.5)(0.0225)$<br>$= 709.6 - 11.0 = \\mathbf{698.6\\text{ kPa '
                          '(Compression)}}$</td>\n'
                          '      <td>$\\tau_{heel} = -(\\sigma_{heel} - p)\\tan \\phi_u$<br>$= -(694.0 - 490.5) '
                          '\\times 0.1500$<br>$= \\mathbf{-30.5\\text{ kPa}}$</td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>',
    'id': 'dhs_2023_q5_a',
    'is_or': False,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Perform stability calculations for the Gravity dam shown in Figure-1 under **Reservoir Full and '
                'Normal-Uplift condition**:\n'
                '\n'
                '**Calculate & Verify:**\n'
                '1. Principal and Shear stress developed at the heel and toe of the dam profile.\n'
                '2. Check dam stability against:\n'
                '   - Factor of Safety against Overturning ($FOS_O$)\n'
                '   - Factor of Safety against Sliding ($FOS_S$)\n'
                '   - Shear Friction Factor ($SFF$)',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Net Force Summary & Factors of Safety Verification (Figure-1: $H = 52\\text{ m}, B = '
                "66\\text{ m}, b_1 = 7.5\\text{ m}, b_3 = 38.5\\text{ m}, h = 50\\text{ m}, h' = 10\\text{ "
                'm}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Verified Force & Moment Components:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Total Restoring Weight ($\\sum W$) = $\\mathbf{45243.4\\text{ kN}}$; Total Normal Uplift '
                'Force ($\\sum U$) = $\\mathbf{14232.0\\text{ kN}}$</li>\n'
                '      <li>Net Vertical Force:\n'
                '        $$\\sum V = \\sum W - \\sum U = 45243.4 - 14232.0 = \\mathbf{31011.4\\text{ kN}}$$</li>\n'
                '      <li>Net Horizontal Water Thrust:\n'
                '        $$\\sum H = P_w - P_{tw} = 12262.5 - 490.5 = \\mathbf{11772.0\\text{ kN}}$$</li>\n'
                '      <li>Total Restoring Moment about Toe ($\\sum M_R$) = $\\mathbf{1927918\\text{ '
                'kN}\\cdot\\text{m}}$</li>\n'
                '      <li>Total Overturning Moment about Toe:\n'
                '        $$\\sum M_O = M_{Ow} + M_U = 204416 + 537460 = \\mathbf{741876\\text{ '
                'kN}\\cdot\\text{m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 25%;">Stability Criterion</th>\n'
                '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                '      <th style="width: 15%;">Calculated</th>\n'
                '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                '      <th style="width: 10%;">Status</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{1927918}{741876}$</td>\n'
                '      <td>$\\mathbf{2.60}$</td>\n'
                '      <td>$\\ge 1.50$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 31011.4}{11772.0} = '
                '\\frac{23258.6}{11772.0}$</td>\n'
                '      <td>$\\mathbf{1.98}$</td>\n'
                '      <td>$\\ge 1.00$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 31011.4) + (66.0 '
                '\\times 1400)}{11772.0}$</td>\n'
                '      <td>$\\mathbf{9.82}$</td>\n'
                '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>\n'
                '\n'
                '<strong>2. Resultant Location & Base Normal Stresses ($\\sigma_y$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Distance of Resultant from Toe ($\\bar{x}$):</strong>\n'
                '    $$\\bar{x} = \\frac{\\sum M_R - \\sum M_O}{\\sum V} = \\frac{1927918 - 741876}{31011.4} = '
                '\\frac{1186042}{31011.4} = \\mathbf{38.25\\text{ m from toe}}$$</li>\n'
                '  <li><strong>Eccentricity ($e$):</strong>\n'
                '    $$e = \\frac{B}{2} - \\bar{x} = \\frac{66.0}{2} - 38.25 = 33.00 - 38.25 = \\mathbf{-5.25\\text{ '
                'm}}$$\n'
                '    $$e_{max} = \\frac{B}{6} = \\frac{66.0}{6} = \\mathbf{11.00\\text{ m}} \\implies |e| = '
                '5.25\\text{ m} < 11.00\\text{ m} \\quad (\\mathbf{No \\ Tension \\ Developed})$$</li>\n'
                '  <li><strong>Normal Stresses at Base Profile:</strong>\n'
                '    $$\\sigma_{toe} = \\frac{\\sum V}{B}\\left(1 + \\frac{6e}{B}\\right) = '
                '\\frac{31011.4}{66.0}\\left(1 + \\frac{6(-5.25)}{66.0}\\right) = 469.87 \\times (1 - 0.4773) = '
                '\\mathbf{245.7\\text{ kPa (Compression)}}$$\n'
                '    $$\\sigma_{heel} = \\frac{\\sum V}{B}\\left(1 - \\frac{6e}{B}\\right) = '
                '\\frac{31011.4}{66.0}\\left(1 - \\frac{6(-5.25)}{66.0}\\right) = 469.87 \\times (1 + 0.4773) = '
                '\\mathbf{694.0\\text{ kPa (Compression)}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Principal and Shear Stresses at Heel and Toe:</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 15%;">Location</th>\n'
                '      <th style="width: 27%;">Face Slope & Fluid Pressure</th>\n'
                '      <th style="width: 29%;">Principal Stress ($\\sigma_1$) Formula & Result</th>\n'
                '      <th style="width: 29%;">Shear Stress ($\\tau$) Formula & Result</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Downstream Toe</strong></td>\n'
                '      <td>$\\tan \\phi_d = \\frac{b_3}{H} = \\frac{38.5}{52.0} = 0.7404$<br>$\\sec^2 \\phi_d = 1 + '
                "\\tan^2 \\phi_d = 1 + (0.7404)^2 = 1.5482$<br>$p' = \\gamma_w h' = 9.81 \\times 10.0 = 98.1\\text{ "
                'kPa}$</td>\n'
                "      <td>$\\sigma_{1,toe} = \\sigma_{toe}\\sec^2 \\phi_d - p'\\tan^2 \\phi_d$<br>$= (245.7)(1.5482) "
                '- (98.1)(0.5482)$<br>$= 380.4 - 53.8 = \\mathbf{326.6\\text{ kPa (Compression)}}$</td>\n'
                "      <td>$\\tau_{toe} = (\\sigma_{toe} - p')\\tan \\phi_d$<br>$= (245.7 - 98.1) \\times "
                '0.7404$<br>$= \\mathbf{109.3\\text{ kPa}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Upstream Heel</strong></td>\n'
                '      <td>$\\tan \\phi_u = \\frac{b_1}{h} = \\frac{7.5}{50.0} = 0.1500$<br>$\\sec^2 \\phi_u = 1 + '
                '\\tan^2 \\phi_u = 1 + (0.1500)^2 = 1.0225$<br>$p = \\gamma_w h = 9.81 \\times 50.0 = 490.5\\text{ '
                'kPa}$</td>\n'
                '      <td>$\\sigma_{1,heel} = \\sigma_{heel}\\sec^2 \\phi_u - p\\tan^2 \\phi_u$<br>$= (694.0)(1.0225) '
                '- (490.5)(0.0225)$<br>$= 709.6 - 11.0 = \\mathbf{698.6\\text{ kPa (Compression)}}$</td>\n'
                '      <td>$\\tau_{heel} = -(\\sigma_{heel} - p)\\tan \\phi_u$<br>$= -(694.0 - 490.5) \\times '
                '0.1500$<br>$= \\mathbf{-30.5\\text{ kPa}}$</td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>',
    'solution_points': [ 'Summarize forces: sum W = 45243 kN, sum U = 14232 kN, net sum V = 31011 kN, net sum H = '
                         '11772 kN.',
                         'Verify FOS Overturning = 2.60 >= 1.5, FOS Sliding = 1.98 >= 1.0, and SFF = 9.82 >= 3.0 to '
                         '5.0.',
                         'Locate resultant at x_bar = 38.25 m from toe (e = -5.25 m within middle third).',
                         'Calculate base vertical stresses: sigma_toe = 245.7 kPa and sigma_heel = 694.0 kPa.',
                         'Determine principal stresses: sigma1,toe = 326.6 kPa and sigma1,heel = 698.6 kPa.',
                         'Determine shear stresses: tau_toe = 109.3 kPa and tau_heel = -30.5 kPa.'],
    'topic': 'Gravity Dam Stability Analysis (FOS Overturning, Sliding, SFF)',
    'topic_id': 'dhs_gravity_dam_stability',
    'type': 'Numerical / Stability Analysis',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2023},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_gravity_dam_stability',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2023',
    'formatted_solution': '<strong>1. Additional Dynamic & Extreme Uplift Forces on Figure-1 Profile:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Seismic Coefficients & Inertia Forces:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Given coefficients: $\\alpha_h = 0.10$ (horizontal D/S), $\\alpha_v = 0.08$ '
                          '(vertical upward reduction); Concrete mass weight: $W_c = 43404\\text{ kN}$ ($\\bar{y}_{cg} '
                          '\\approx 20.8\\text{ m}$)</li>\n'
                          '      <li>Horizontal concrete inertia:\n'
                          '        $$F_h = \\alpha_h W_c = 0.10 \\times 43404 = \\mathbf{4340.4\\text{ kN}} \\quad '
                          '(\\text{acts at } \\bar{y}_{cg} \\approx 20.8\\text{ m})$$</li>\n'
                          '      <li>Vertical inertia reduction:\n'
                          '        $$F_v = \\alpha_v W_c = 0.08 \\times 43404 = \\mathbf{3472.3\\text{ kN (acting '
                          'upward)}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          "  <li><strong>Hydrodynamic Water Pressure (Zanger's Formulation):</strong>\n"
                          '    <ul class="sol-sublist">\n'
                          '      <li>Total hydrodynamic thrust:\n'
                          '        $$P_e = 0.726 \\cdot C_m \\cdot \\alpha_h \\cdot \\gamma_w h^2 = 0.726 \\times '
                          '0.688 \\times 0.10 \\times 9.81 \\times (50.0)^2 = \\mathbf{1225.1\\text{ kN}}$$</li>\n'
                          '      <li>Height of action above base and overturning moment:\n'
                          '        $$\\bar{y} = 0.412 \\cdot h = 0.412 \\times 50.0 = 20.60\\text{ m}$$\n'
                          '        $$M_e = P_e \\times \\bar{y} = 1225.1 \\times 20.60 = \\mathbf{25237\\text{ '
                          'kN}\\cdot\\text{m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Extreme Uplift Pressure (Drainage Gallery Inoperative):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Without gallery relief, uplift varies linearly from full upstream head ($h = '
                          "50.0\\text{ m}$) to tailwater head ($h' = 10.0\\text{ m}$):\n"
                          "        $$U_{ext} = \\frac{1}{2} \\gamma_w (h + h') B = 0.5 \\times 9.81 \\times (50.0 + "
                          '10.0) \\times 66.0 = \\mathbf{19423.8\\text{ kN}}$$</li>\n'
                          '      <li>Lever arm from toe and uplift moment:\n'
                          "        $$\\bar{x}_U = \\frac{B}{3}\\left(\\frac{h + 2h'}{h + h'}\\right) = "
                          '\\frac{66.0}{3}\\left(\\frac{50.0 + 2(10.0)}{50.0 + 10.0}\\right) = 22.0 \\times '
                          '\\frac{70}{60} = \\mathbf{25.67\\text{ m}}$$\n'
                          '        $$M_{U,ext} = U_{ext} \\times \\bar{x}_U = 19423.8 \\times 25.67 = '
                          '\\mathbf{498609\\text{ kN}\\cdot\\text{m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Net Equilibrium & Resultant Location (Extreme Load Combination):</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 30%;">Force / Moment Parameter</th>\n'
                          '      <th style="width: 45%;">Governing Expression & Substitution</th>\n'
                          '      <th style="width: 25%;">Resultant Magnitude</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Net Vertical Force ($\\sum V$)</strong></td>\n'
                          '      <td>$\\sum V = \\sum W - F_v - U_{ext} = 45243.4 - 3472.3 - 19423.8$</td>\n'
                          '      <td>$\\mathbf{22347.3\\text{ kN}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Net Horizontal Force ($\\sum H$)</strong></td>\n'
                          '      <td>$\\sum H = \\sum H_{static} + F_h + P_e = 11772.0 + 4340.4 + 1225.1$</td>\n'
                          '      <td>$\\mathbf{17337.5\\text{ kN}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Total Overturning Moment ($\\sum M_O$)</strong></td>\n'
                          '      <td>$\\sum M_O = M_{Ow} + M_{U,ext} + (F_h \\cdot \\bar{y}_{cg}) + M_e$<br>$= 204416 '
                          '+ 498609 + (4340.4 \\times 20.8) + 25237$</td>\n'
                          '      <td>$\\mathbf{818542\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Resultant Position from Toe ($\\bar{x}$)</strong></td>\n'
                          '      <td>$\\bar{x} = \\frac{\\sum M_R - \\sum M_O}{\\sum V} = \\frac{1927918 - '
                          '818542}{22347.3}$</td>\n'
                          '      <td>$\\mathbf{49.64\\text{ m from toe}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Eccentricity ($e$)</strong></td>\n'
                          '      <td>$e = \\frac{B}{2} - \\bar{x} = \\frac{66.0}{2} - 49.64 = 33.00 - 49.64 = '
                          '\\mathbf{-16.64\\text{ m}}$</td>\n'
                          '      <td><span class="sol-badge-warning">Outside Middle Third ($|e| > 11\\text{ '
                          'm}$)</span></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>\n'
                          '\n'
                          '<strong>3. Base Stresses with Base Separation / Crack Length:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Because resultant falls outside the middle third ($|e| > B/6 = 11.0\\text{ m}$), '
                          'tension develops and a crack opens across the unweighted zone.</li>\n'
                          "  <li>Distance of resultant from nearest base edge ($\\bar{x}'$):\n"
                          "    $$\\bar{x}' = B - \\bar{x} = 66.0 - 49.64 = \\mathbf{16.36\\text{ m}}$$</li>\n"
                          "  <li>Effective triangular compression zone width ($B'$) and crack length ($L_{crack}$):\n"
                          "    $$B' = 3\\bar{x}' = 3 \\times 16.36 = \\mathbf{49.08\\text{ m}}$$\n"
                          "    $$L_{crack} = B - B' = 66.0 - 49.08 = \\mathbf{16.92\\text{ m}}$$</li>\n"
                          '</ul>\n'
                          '\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 15%;">Location</th>\n'
                          '      <th style="width: 25%;">Base State</th>\n'
                          '      <th style="width: 30%;">Principal Stress ($\\sigma_1$)</th>\n'
                          '      <th style="width: 30%;">Shear Stress ($\\tau$)</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Downstream Toe</strong></td>\n'
                          "      <td>$\\sigma_{max} = \\frac{2\\sum V}{B'} = \\frac{2(22347.3)}{49.08} = "
                          '\\mathbf{910.6\\text{ kPa}}$</td>\n'
                          "      <td>$\\sigma_{1,toe} = \\sigma_{max}\\sec^2 \\phi_d - p'\\tan^2 \\phi_d$<br>$= "
                          '(910.6)(1.5482) - (98.1)(0.5482)$<br>$= \\mathbf{1356.0\\text{ kPa}}$ <span '
                          'class="sol-badge-safe">✓ Safe (&le; 3000 kPa)</span></td>\n'
                          "      <td>$\\tau_{toe} = (\\sigma_{max} - p')\\tan \\phi_d$<br>$= (910.6 - "
                          '98.1)(0.7404)$<br>$= \\mathbf{601.6\\text{ kPa}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Upstream Heel</strong></td>\n'
                          "      <td>Crack Open ($L_{crack} = B - B' = \\mathbf{16.92\\text{ m}}$)</td>\n"
                          '      <td>$\\sigma_{1,heel} = \\mathbf{0\\text{ kPa (Tension relieved)}}$</td>\n'
                          '      <td>$\\tau_{heel} = \\mathbf{0\\text{ kPa}}$</td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>',
    'id': 'dhs_2023_q5_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO1', 'pi': '1.4.1'},
    'pi': '1.4.1',
    'q_no': 'Q.5 (b) [OR]',
    'qno': 'Q.5 (b) [OR]',
    'question': 'Stress analysis of a Gravity dam under **Reservoir Full with Earthquake and Extreme Uplift '
                'condition**:\n'
                '\n'
                '**Calculate:**\n'
                '1. Principal stress ($\\sigma_1$) developed at the heel and toe.\n'
                '2. Shear stress ($\\tau_0$) developed at the heel and toe of the dam profile.\n'
                '\n'
                '**Given Seismic Coefficients (uniform over depth):**\n'
                '- Horizontal acceleration coefficient: $\\alpha_h = 0.10$\n'
                '- Vertical acceleration coefficient: $\\alpha_v = 0.08$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Additional Dynamic & Extreme Uplift Forces on Figure-1 Profile:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Seismic Coefficients & Inertia Forces:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Given coefficients: $\\alpha_h = 0.10$ (horizontal D/S), $\\alpha_v = 0.08$ (vertical '
                'upward reduction); Concrete mass weight: $W_c = 43404\\text{ kN}$ ($\\bar{y}_{cg} \\approx '
                '20.8\\text{ m}$)</li>\n'
                '      <li>Horizontal concrete inertia:\n'
                '        $$F_h = \\alpha_h W_c = 0.10 \\times 43404 = \\mathbf{4340.4\\text{ kN}} \\quad (\\text{acts '
                'at } \\bar{y}_{cg} \\approx 20.8\\text{ m})$$</li>\n'
                '      <li>Vertical inertia reduction:\n'
                '        $$F_v = \\alpha_v W_c = 0.08 \\times 43404 = \\mathbf{3472.3\\text{ kN (acting '
                'upward)}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                "  <li><strong>Hydrodynamic Water Pressure (Zanger's Formulation):</strong>\n"
                '    <ul class="sol-sublist">\n'
                '      <li>Total hydrodynamic thrust:\n'
                '        $$P_e = 0.726 \\cdot C_m \\cdot \\alpha_h \\cdot \\gamma_w h^2 = 0.726 \\times 0.688 \\times '
                '0.10 \\times 9.81 \\times (50.0)^2 = \\mathbf{1225.1\\text{ kN}}$$</li>\n'
                '      <li>Height of action above base and overturning moment:\n'
                '        $$\\bar{y} = 0.412 \\cdot h = 0.412 \\times 50.0 = 20.60\\text{ m}$$\n'
                '        $$M_e = P_e \\times \\bar{y} = 1225.1 \\times 20.60 = \\mathbf{25237\\text{ '
                'kN}\\cdot\\text{m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Extreme Uplift Pressure (Drainage Gallery Inoperative):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Without gallery relief, uplift varies linearly from full upstream head ($h = 50.0\\text{ '
                "m}$) to tailwater head ($h' = 10.0\\text{ m}$):\n"
                "        $$U_{ext} = \\frac{1}{2} \\gamma_w (h + h') B = 0.5 \\times 9.81 \\times (50.0 + 10.0) "
                '\\times 66.0 = \\mathbf{19423.8\\text{ kN}}$$</li>\n'
                '      <li>Lever arm from toe and uplift moment:\n'
                "        $$\\bar{x}_U = \\frac{B}{3}\\left(\\frac{h + 2h'}{h + h'}\\right) = "
                '\\frac{66.0}{3}\\left(\\frac{50.0 + 2(10.0)}{50.0 + 10.0}\\right) = 22.0 \\times \\frac{70}{60} = '
                '\\mathbf{25.67\\text{ m}}$$\n'
                '        $$M_{U,ext} = U_{ext} \\times \\bar{x}_U = 19423.8 \\times 25.67 = \\mathbf{498609\\text{ '
                'kN}\\cdot\\text{m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Net Equilibrium & Resultant Location (Extreme Load Combination):</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 30%;">Force / Moment Parameter</th>\n'
                '      <th style="width: 45%;">Governing Expression & Substitution</th>\n'
                '      <th style="width: 25%;">Resultant Magnitude</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Net Vertical Force ($\\sum V$)</strong></td>\n'
                '      <td>$\\sum V = \\sum W - F_v - U_{ext} = 45243.4 - 3472.3 - 19423.8$</td>\n'
                '      <td>$\\mathbf{22347.3\\text{ kN}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Net Horizontal Force ($\\sum H$)</strong></td>\n'
                '      <td>$\\sum H = \\sum H_{static} + F_h + P_e = 11772.0 + 4340.4 + 1225.1$</td>\n'
                '      <td>$\\mathbf{17337.5\\text{ kN}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Total Overturning Moment ($\\sum M_O$)</strong></td>\n'
                '      <td>$\\sum M_O = M_{Ow} + M_{U,ext} + (F_h \\cdot \\bar{y}_{cg}) + M_e$<br>$= 204416 + 498609 + '
                '(4340.4 \\times 20.8) + 25237$</td>\n'
                '      <td>$\\mathbf{818542\\text{ kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Resultant Position from Toe ($\\bar{x}$)</strong></td>\n'
                '      <td>$\\bar{x} = \\frac{\\sum M_R - \\sum M_O}{\\sum V} = \\frac{1927918 - '
                '818542}{22347.3}$</td>\n'
                '      <td>$\\mathbf{49.64\\text{ m from toe}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Eccentricity ($e$)</strong></td>\n'
                '      <td>$e = \\frac{B}{2} - \\bar{x} = \\frac{66.0}{2} - 49.64 = 33.00 - 49.64 = '
                '\\mathbf{-16.64\\text{ m}}$</td>\n'
                '      <td><span class="sol-badge-warning">Outside Middle Third ($|e| > 11\\text{ m}$)</span></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>\n'
                '\n'
                '<strong>3. Base Stresses with Base Separation / Crack Length:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Because resultant falls outside the middle third ($|e| > B/6 = 11.0\\text{ m}$), tension '
                'develops and a crack opens across the unweighted zone.</li>\n'
                "  <li>Distance of resultant from nearest base edge ($\\bar{x}'$):\n"
                "    $$\\bar{x}' = B - \\bar{x} = 66.0 - 49.64 = \\mathbf{16.36\\text{ m}}$$</li>\n"
                "  <li>Effective triangular compression zone width ($B'$) and crack length ($L_{crack}$):\n"
                "    $$B' = 3\\bar{x}' = 3 \\times 16.36 = \\mathbf{49.08\\text{ m}}$$\n"
                "    $$L_{crack} = B - B' = 66.0 - 49.08 = \\mathbf{16.92\\text{ m}}$$</li>\n"
                '</ul>\n'
                '\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 15%;">Location</th>\n'
                '      <th style="width: 25%;">Base State</th>\n'
                '      <th style="width: 30%;">Principal Stress ($\\sigma_1$)</th>\n'
                '      <th style="width: 30%;">Shear Stress ($\\tau$)</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Downstream Toe</strong></td>\n'
                "      <td>$\\sigma_{max} = \\frac{2\\sum V}{B'} = \\frac{2(22347.3)}{49.08} = \\mathbf{910.6\\text{ "
                'kPa}}$</td>\n'
                "      <td>$\\sigma_{1,toe} = \\sigma_{max}\\sec^2 \\phi_d - p'\\tan^2 \\phi_d$<br>$= (910.6)(1.5482) "
                '- (98.1)(0.5482)$<br>$= \\mathbf{1356.0\\text{ kPa}}$ <span class="sol-badge-safe">✓ Safe (&le; 3000 '
                'kPa)</span></td>\n'
                "      <td>$\\tau_{toe} = (\\sigma_{max} - p')\\tan \\phi_d$<br>$= (910.6 - 98.1)(0.7404)$<br>$= "
                '\\mathbf{601.6\\text{ kPa}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Upstream Heel</strong></td>\n'
                "      <td>Crack Open ($L_{crack} = B - B' = \\mathbf{16.92\\text{ m}}$)</td>\n"
                '      <td>$\\sigma_{1,heel} = \\mathbf{0\\text{ kPa (Tension relieved)}}$</td>\n'
                '      <td>$\\tau_{heel} = \\mathbf{0\\text{ kPa}}$</td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>',
    'solution_points': [ 'Compute seismic inertia forces: Fh = 4340.4 kN, Fv = 3472.3 kN, and Zanger Pe = 1225.1 kN.',
                         'Determine extreme linear uplift without gallery: U_ext = 19423.8 kN.',
                         'Calculate net vertical force sum V = 22347.3 kN and net horizontal force sum H = 17337.5 kN.',
                         'Find resultant distance x_bar = 49.64 m (eccentricity e = -16.64 m > B/6, creating heel '
                         'tension).',
                         'Calculate redistributed maximum compressive toe stress sigma_max = 910.6 kPa.',
                         'Determine principal toe stress sigma1,toe = 1356.0 kPa and shear stress tau_toe = 601.6 '
                         'kPa.'],
    'topic': 'Gravity Dam Stability under Earthquake & Extreme Uplift',
    'topic_id': 'dhs_gravity_dam_stability',
    'type': 'Numerical / Stability Analysis',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2023},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_gravity_dam_stability',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Geometric Decomposition (Per $1\\text{ m}$ Length of Dam):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Given Dimensions & Material Constants:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Dam Height $H = \\mathbf{10.0\\text{ m}}$, Crest Top Width $a = '
                          '\\mathbf{1.0\\text{ m}}$, Base Width $B = \\mathbf{8.25\\text{ m}}$</li>\n'
                          '      <li>Upstream Batter Slope $m_1 = 1\\text{H}:10\\text{V} = 0.1$:\n'
                          '        $$\\text{Overhang Base } b_1 = H \\times m_1 = 10.0 \\times 0.1 = '
                          '\\mathbf{1.0\\text{ m}}$$</li>\n'
                          '      <li>Downstream Slope Base ($b_2$):\n'
                          '        $$b_2 = B - a - b_1 = 8.25 - 1.00 - 1.00 = \\mathbf{6.25\\text{ m}}$$</li>\n'
                          '      <li>Water Depth $h = 10.0\\text{ m}$; Concrete $\\gamma_c = 22.0\\text{ kN/m}^3$, '
                          'Water $\\gamma_w = 10.0\\text{ kN/m}^3$, Friction $\\mu = 0.75$, Bond Strength $q = '
                          '1400\\text{ kN/m}^2$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 11%;">Block</th>\n'
                          '      <th style="width: 24%;">Description & Dimensions</th>\n'
                          '      <th style="width: 23%;">Vertical Force ($W$)</th>\n'
                          '      <th style="width: 21%;">Lever Arm from Toe ($\\bar{x}$)</th>\n'
                          '      <th style="width: 21%;">Resisting Moment ($M_R = W \\cdot \\bar{x}$)</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 1</strong></td>\n'
                          '      <td>U/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_1 = '
                          '1.0\\text{ m}$, $H = 10.0\\text{ m}$</span></td>\n'
                          '      <td>$W_1 = \\frac{1}{2} b_1 H \\gamma_c$<br>$= \\frac{1}{2}(1.0)(10.0)(22) = '
                          '\\mathbf{110.0\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_1 = B - \\frac{2}{3} b_1$<br>$= 8.25 - \\frac{2}{3}(1.0) = '
                          '\\mathbf{7.583\\text{ m}}$</td>\n'
                          '      <td>$M_{R1} = W_1 \\cdot \\bar{x}_1$<br>$= 110.0 \\times 7.583 = '
                          '\\mathbf{834.1\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 2</strong></td>\n'
                          '      <td>Central Rectangle<br><span class="text-xs text-muted-foreground">$a = 1.0\\text{ '
                          'm}$, $H = 10.0\\text{ m}$</span></td>\n'
                          '      <td>$W_2 = a \\cdot H \\cdot \\gamma_c$<br>$= (1.0)(10.0)(22) = \\mathbf{220.0\\text{ '
                          'kN}}$</td>\n'
                          '      <td>$\\bar{x}_2 = b_2 + \\frac{a}{2}$<br>$= 6.25 + \\frac{1.0}{2} = '
                          '\\mathbf{6.750\\text{ m}}$</td>\n'
                          '      <td>$M_{R2} = W_2 \\cdot \\bar{x}_2$<br>$= 220.0 \\times 6.750 = '
                          '\\mathbf{1485.0\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 3</strong></td>\n'
                          '      <td>D/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_2 = '
                          '6.25\\text{ m}$, $H = 10.0\\text{ m}$</span></td>\n'
                          '      <td>$W_3 = \\frac{1}{2} b_2 H \\gamma_c$<br>$= \\frac{1}{2}(6.25)(10.0)(22) = '
                          '\\mathbf{687.5\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_3 = \\frac{2}{3} b_2$<br>$= \\frac{2}{3}(6.25) = \\mathbf{4.167\\text{ '
                          'm}}$</td>\n'
                          '      <td>$M_{R3} = W_3 \\cdot \\bar{x}_3$<br>$= 687.5 \\times 4.167 = '
                          '\\mathbf{2864.8\\text{ kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Block 4</strong></td>\n'
                          '      <td>Water Weight on U/S Batter<br><span class="text-xs text-muted-foreground">$b_1 = '
                          '1.0\\text{ m}$, $h = 10.0\\text{ m}$</span></td>\n'
                          '      <td>$W_w = \\frac{1}{2} b_1 h \\gamma_w$<br>$= \\frac{1}{2}(1.0)(10.0)(10) = '
                          '\\mathbf{50.0\\text{ kN}}$</td>\n'
                          '      <td>$\\bar{x}_w = B - \\frac{1}{3} b_1$<br>$= 8.25 - \\frac{1}{3}(1.0) = '
                          '\\mathbf{7.917\\text{ m}}$</td>\n'
                          '      <td>$M_{Rw} = W_w \\cdot \\bar{x}_w$<br>$= 50.0 \\times 7.917 = \\mathbf{395.8\\text{ '
                          'kN}\\cdot\\text{m}}$</td>\n'
                          '    </tr>\n'
                          '    <tr class="sol-table-total font-bold">\n'
                          '      <td colspan="2"><strong>Total Restoring:</strong></td>\n'
                          '      <td><strong>$\\sum W = \\sum W_i = 1067.5\\text{ kN}$</strong></td>\n'
                          '      <td>—</td>\n'
                          '      <td><strong>$\\sum M_R = \\sum M_{Ri} = 5579.7\\text{ '
                          'kN}\\cdot\\text{m}$</strong></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>\n'
                          '\n'
                          '<strong>2. Horizontal Driving Thrust & Overturning Moment:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Horizontal hydrostatic water thrust ($P_w$):\n'
                          '    $$P_w = \\frac{1}{2} \\gamma_w h^2 = 0.5 \\times 10.0 \\times (10.0)^2 = '
                          '\\mathbf{500.0\\text{ kN}}$$</li>\n'
                          '  <li>Lever arm above base ($\\bar{y}_w$):\n'
                          '    $$\\bar{y}_w = \\frac{h}{3} = \\frac{10.0}{3} = \\mathbf{3.333\\text{ m}}$$</li>\n'
                          '  <li>Total overturning moment ($\\sum M_O$):\n'
                          '    $$\\sum M_O = P_w \\times \\bar{y}_w = 500.0 \\times 3.333 = \\mathbf{1666.7\\text{ '
                          'kN}\\cdot\\text{m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Factors of Safety Verification Table ($\\sum V = \\sum W = 1067.5\\text{ kN}, '
                          '\\; \\sum H = P_w = 500.0\\text{ kN}$):</strong><br>\n'
                          '<div class="overflow-x-auto my-3">\n'
                          '<table class="sol-table">\n'
                          '  <thead>\n'
                          '    <tr>\n'
                          '      <th style="width: 25%;">Stability Criterion</th>\n'
                          '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                          '      <th style="width: 15%;">Calculated</th>\n'
                          '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                          '      <th style="width: 10%;">Status</th>\n'
                          '    </tr>\n'
                          '  </thead>\n'
                          '  <tbody>\n'
                          '    <tr>\n'
                          '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                          '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{5579.7}{1666.7}$</td>\n'
                          '      <td>$\\mathbf{3.35}$</td>\n'
                          '      <td>$\\ge 1.50$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                          '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 1067.5}{500.0} = '
                          '\\frac{800.6}{500.0}$</td>\n'
                          '      <td>$\\mathbf{1.60}$</td>\n'
                          '      <td>$\\ge 1.00$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                          '    </tr>\n'
                          '    <tr>\n'
                          '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                          '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 1067.5) '
                          '+ (8.25 \\times 1400)}{500.0}$</td>\n'
                          '      <td>$\\mathbf{24.70}$</td>\n'
                          '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                          '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                          '    </tr>\n'
                          '  </tbody>\n'
                          '</table>\n'
                          '</div>',
    'id': 'dhs_2022_q1_a',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.1 (a)',
    'qno': 'Q.1 (a)',
    'question': 'A concrete gravity dam $10\\text{ m}$ high has a trapezoidal section with top width $1\\text{ m}$, '
                'bottom width $8.25\\text{ m}$, and upstream face exposed to water sloped at $1\\text{H} : '
                '10\\text{V}$:\n'
                '\n'
                '**Calculate:**\n'
                '1. Factor of Safety against Overturning ($FOS_{\\text{overturning}}$)\n'
                '2. Factor of Safety against Sliding ($FOS_{\\text{sliding}}$)\n'
                '3. Shear Friction Factor ($SFF$)\n'
                '\n'
                '**Given Material & Hydraulic Constants:**\n'
                '- Coefficient of static friction: $\\mu = 0.75$\n'
                '- Unit weight of concrete: $\\gamma_c = 22\\text{ kN/m}^3$\n'
                '- Shear bond strength of concrete: $q = 1400\\text{ kN/m}^2$\n'
                '- Unit weight of water: $\\gamma_w = 10\\text{ kN/m}^3$\n'
                '- Neglect uplift, earthquake, wave, and silt pressures.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Geometric Decomposition (Per $1\\text{ m}$ Length of Dam):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Given Dimensions & Material Constants:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Dam Height $H = \\mathbf{10.0\\text{ m}}$, Crest Top Width $a = \\mathbf{1.0\\text{ m}}$, '
                'Base Width $B = \\mathbf{8.25\\text{ m}}$</li>\n'
                '      <li>Upstream Batter Slope $m_1 = 1\\text{H}:10\\text{V} = 0.1$:\n'
                '        $$\\text{Overhang Base } b_1 = H \\times m_1 = 10.0 \\times 0.1 = \\mathbf{1.0\\text{ '
                'm}}$$</li>\n'
                '      <li>Downstream Slope Base ($b_2$):\n'
                '        $$b_2 = B - a - b_1 = 8.25 - 1.00 - 1.00 = \\mathbf{6.25\\text{ m}}$$</li>\n'
                '      <li>Water Depth $h = 10.0\\text{ m}$; Concrete $\\gamma_c = 22.0\\text{ kN/m}^3$, Water '
                '$\\gamma_w = 10.0\\text{ kN/m}^3$, Friction $\\mu = 0.75$, Bond Strength $q = 1400\\text{ '
                'kN/m}^2$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 11%;">Block</th>\n'
                '      <th style="width: 24%;">Description & Dimensions</th>\n'
                '      <th style="width: 23%;">Vertical Force ($W$)</th>\n'
                '      <th style="width: 21%;">Lever Arm from Toe ($\\bar{x}$)</th>\n'
                '      <th style="width: 21%;">Resisting Moment ($M_R = W \\cdot \\bar{x}$)</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Block 1</strong></td>\n'
                '      <td>U/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_1 = 1.0\\text{ m}$, '
                '$H = 10.0\\text{ m}$</span></td>\n'
                '      <td>$W_1 = \\frac{1}{2} b_1 H \\gamma_c$<br>$= \\frac{1}{2}(1.0)(10.0)(22) = '
                '\\mathbf{110.0\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_1 = B - \\frac{2}{3} b_1$<br>$= 8.25 - \\frac{2}{3}(1.0) = \\mathbf{7.583\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{R1} = W_1 \\cdot \\bar{x}_1$<br>$= 110.0 \\times 7.583 = \\mathbf{834.1\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 2</strong></td>\n'
                '      <td>Central Rectangle<br><span class="text-xs text-muted-foreground">$a = 1.0\\text{ m}$, $H = '
                '10.0\\text{ m}$</span></td>\n'
                '      <td>$W_2 = a \\cdot H \\cdot \\gamma_c$<br>$= (1.0)(10.0)(22) = \\mathbf{220.0\\text{ '
                'kN}}$</td>\n'
                '      <td>$\\bar{x}_2 = b_2 + \\frac{a}{2}$<br>$= 6.25 + \\frac{1.0}{2} = \\mathbf{6.750\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{R2} = W_2 \\cdot \\bar{x}_2$<br>$= 220.0 \\times 6.750 = \\mathbf{1485.0\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 3</strong></td>\n'
                '      <td>D/S Concrete Triangle<br><span class="text-xs text-muted-foreground">$b_2 = 6.25\\text{ '
                'm}$, $H = 10.0\\text{ m}$</span></td>\n'
                '      <td>$W_3 = \\frac{1}{2} b_2 H \\gamma_c$<br>$= \\frac{1}{2}(6.25)(10.0)(22) = '
                '\\mathbf{687.5\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_3 = \\frac{2}{3} b_2$<br>$= \\frac{2}{3}(6.25) = \\mathbf{4.167\\text{ m}}$</td>\n'
                '      <td>$M_{R3} = W_3 \\cdot \\bar{x}_3$<br>$= 687.5 \\times 4.167 = \\mathbf{2864.8\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Block 4</strong></td>\n'
                '      <td>Water Weight on U/S Batter<br><span class="text-xs text-muted-foreground">$b_1 = 1.0\\text{ '
                'm}$, $h = 10.0\\text{ m}$</span></td>\n'
                '      <td>$W_w = \\frac{1}{2} b_1 h \\gamma_w$<br>$= \\frac{1}{2}(1.0)(10.0)(10) = '
                '\\mathbf{50.0\\text{ kN}}$</td>\n'
                '      <td>$\\bar{x}_w = B - \\frac{1}{3} b_1$<br>$= 8.25 - \\frac{1}{3}(1.0) = \\mathbf{7.917\\text{ '
                'm}}$</td>\n'
                '      <td>$M_{Rw} = W_w \\cdot \\bar{x}_w$<br>$= 50.0 \\times 7.917 = \\mathbf{395.8\\text{ '
                'kN}\\cdot\\text{m}}$</td>\n'
                '    </tr>\n'
                '    <tr class="sol-table-total font-bold">\n'
                '      <td colspan="2"><strong>Total Restoring:</strong></td>\n'
                '      <td><strong>$\\sum W = \\sum W_i = 1067.5\\text{ kN}$</strong></td>\n'
                '      <td>—</td>\n'
                '      <td><strong>$\\sum M_R = \\sum M_{Ri} = 5579.7\\text{ kN}\\cdot\\text{m}$</strong></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>\n'
                '\n'
                '<strong>2. Horizontal Driving Thrust & Overturning Moment:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Horizontal hydrostatic water thrust ($P_w$):\n'
                '    $$P_w = \\frac{1}{2} \\gamma_w h^2 = 0.5 \\times 10.0 \\times (10.0)^2 = \\mathbf{500.0\\text{ '
                'kN}}$$</li>\n'
                '  <li>Lever arm above base ($\\bar{y}_w$):\n'
                '    $$\\bar{y}_w = \\frac{h}{3} = \\frac{10.0}{3} = \\mathbf{3.333\\text{ m}}$$</li>\n'
                '  <li>Total overturning moment ($\\sum M_O$):\n'
                '    $$\\sum M_O = P_w \\times \\bar{y}_w = 500.0 \\times 3.333 = \\mathbf{1666.7\\text{ '
                'kN}\\cdot\\text{m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Factors of Safety Verification Table ($\\sum V = \\sum W = 1067.5\\text{ kN}, \\; \\sum H '
                '= P_w = 500.0\\text{ kN}$):</strong><br>\n'
                '<div class="overflow-x-auto my-3">\n'
                '<table class="sol-table">\n'
                '  <thead>\n'
                '    <tr>\n'
                '      <th style="width: 25%;">Stability Criterion</th>\n'
                '      <th style="width: 35%;">Governing Formula & Substitution</th>\n'
                '      <th style="width: 15%;">Calculated</th>\n'
                '      <th style="width: 15%;">IS 6512 Limit</th>\n'
                '      <th style="width: 10%;">Status</th>\n'
                '    </tr>\n'
                '  </thead>\n'
                '  <tbody>\n'
                '    <tr>\n'
                '      <td><strong>Overturning ($FOS_O$)</strong></td>\n'
                '      <td>$FOS_O = \\frac{\\sum M_R}{\\sum M_O} = \\frac{5579.7}{1666.7}$</td>\n'
                '      <td>$\\mathbf{3.35}$</td>\n'
                '      <td>$\\ge 1.50$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Sliding ($FOS_S$)</strong></td>\n'
                '      <td>$FOS_S = \\frac{\\mu \\sum V}{\\sum H} = \\frac{0.75 \\times 1067.5}{500.0} = '
                '\\frac{800.6}{500.0}$</td>\n'
                '      <td>$\\mathbf{1.60}$</td>\n'
                '      <td>$\\ge 1.00$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Safe</span></td>\n'
                '    </tr>\n'
                '    <tr>\n'
                '      <td><strong>Shear Friction Factor ($SFF$)</strong></td>\n'
                '      <td>$SFF = \\frac{\\mu \\sum V + B \\cdot q}{\\sum H} = \\frac{(0.75 \\times 1067.5) + (8.25 '
                '\\times 1400)}{500.0}$</td>\n'
                '      <td>$\\mathbf{24.70}$</td>\n'
                '      <td>$\\ge 3.0\\text{--}5.0$</td>\n'
                '      <td><span class="sol-badge-safe">✓ Highly Safe</span></td>\n'
                '    </tr>\n'
                '  </tbody>\n'
                '</table>\n'
                '</div>',
    'solution_points': [ 'Decompose trapezoidal dam section (H=10m, B=8.25m, a=1m, u/s batter=1:10) into 3 concrete '
                         'blocks + water weight.',
                         'Compute total vertical weight sum V = 1067.5 kN and restoring moment sum MR = 5579.7 kN*m.',
                         'Calculate horizontal hydrostatic water force Pw = 500.0 kN and overturning moment sum MO = '
                         '1666.7 kN*m.',
                         'Compute FOS against Overturning = 3.35 >= 1.5 (Safe).',
                         'Compute FOS against Sliding = 1.60 >= 1.0 (Safe).',
                         'Compute Shear Friction Factor SFF = 24.70 >= 3.0 to 5.0 (Safe).'],
    'topic': 'Gravity Dam Stability Analysis (FOS Overturning, Sliding, SFF)',
    'topic_id': 'dhs_gravity_dam_stability',
    'type': 'Numerical / Stability Analysis',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2022},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_gravity_dam_elementary_profile',
    'co': 'CO1',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>The elementary profile of a gravity dam is a theoretical right-angled triangular '
                          'cross-section having zero top width at full reservoir level, a vertical upstream face, and '
                          'a sloping downstream face.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Derivation of Base Width based on Stress Criterion (No Tension):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>For concrete/masonry, tensile strength is negligible. To avoid tension at the '
                          'upstream heel when the reservoir is full, the resultant force $R$ must pass through the '
                          'downstream middle third point (eccentricity $e \\le B/6$).</li>\n'
                          '  <li>Taking moment equilibrium about the toe (resultant at distance $\\bar{x} = B/3$ from '
                          'toe):\n'
                          '    $$W = \\frac{1}{2} B H \\gamma_c = \\frac{1}{2} B H S_c \\gamma_w$$\n'
                          '    $$P = \\frac{1}{2} \\gamma_w H^2 \\quad (\\text{acting at } H/3 \\text{ above base})$$\n'
                          '    $$U = \\frac{1}{2} c \\gamma_w H B \\quad (\\text{acting at } 2B/3 \\text{ from toe, '
                          'where } c = \\text{uplift factor})$$</li>\n'
                          '  <li>Equating restoring moment to overturning moment about the resultant point ($B/3$ from '
                          'toe):\n'
                          '    $$(W - U)\\left(\\frac{B}{3}\\right) = P\\left(\\frac{H}{3}\\right)$$\n'
                          '    $$\\left[\\frac{1}{2} B H \\gamma_w (S_c - c)\\right] \\left(\\frac{B}{3}\\right) = '
                          '\\left[\\frac{1}{2} \\gamma_w H^2\\right] \\left(\\frac{H}{3}\\right)$$\n'
                          '    $$B^2 (S_c - c) = H^2$$\n'
                          '    $$\\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                          '  <li>When uplift pressure is fully relieved or neglected ($c = 0$):\n'
                          '    $$\\mathbf{B = \\frac{H}{\\sqrt{S_c}}}$$</li>\n'
                          '  <li>For typical concrete with $S_c = 2.4$ and $c = 1.0$:\n'
                          '    $$B = \\frac{H}{\\sqrt{2.4 - 1.0}} = \\frac{H}{\\sqrt{1.4}} \\approx \\mathbf{0.845 '
                          'H}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q1_b',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.1 (b)',
    'qno': 'Q.1 (b)',
    'question': 'Elementary Profile of a Gravity Dam:\n'
                '\n'
                '**Derivations & Concepts:**\n'
                '1. What is the theoretical elementary profile of a gravity dam?\n'
                '2. Derive the expressions for determining base width ($B$) based on the stress criterion (no tension '
                'at heel).',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Concept of Elementary Profile:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>The elementary profile of a gravity dam is a theoretical right-angled triangular cross-section '
                'having zero top width at full reservoir level, a vertical upstream face, and a sloping downstream '
                'face.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Derivation of Base Width based on Stress Criterion (No Tension):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>For concrete/masonry, tensile strength is negligible. To avoid tension at the upstream heel '
                'when the reservoir is full, the resultant force $R$ must pass through the downstream middle third '
                'point (eccentricity $e \\le B/6$).</li>\n'
                '  <li>Taking moment equilibrium about the toe (resultant at distance $\\bar{x} = B/3$ from toe):\n'
                '    $$W = \\frac{1}{2} B H \\gamma_c = \\frac{1}{2} B H S_c \\gamma_w$$\n'
                '    $$P = \\frac{1}{2} \\gamma_w H^2 \\quad (\\text{acting at } H/3 \\text{ above base})$$\n'
                '    $$U = \\frac{1}{2} c \\gamma_w H B \\quad (\\text{acting at } 2B/3 \\text{ from toe, where } c = '
                '\\text{uplift factor})$$</li>\n'
                '  <li>Equating restoring moment to overturning moment about the resultant point ($B/3$ from toe):\n'
                '    $$(W - U)\\left(\\frac{B}{3}\\right) = P\\left(\\frac{H}{3}\\right)$$\n'
                '    $$\\left[\\frac{1}{2} B H \\gamma_w (S_c - c)\\right] \\left(\\frac{B}{3}\\right) = '
                '\\left[\\frac{1}{2} \\gamma_w H^2\\right] \\left(\\frac{H}{3}\\right)$$\n'
                '    $$B^2 (S_c - c) = H^2$$\n'
                '    $$\\mathbf{B = \\frac{H}{\\sqrt{S_c - c}}}$$</li>\n'
                '  <li>When uplift pressure is fully relieved or neglected ($c = 0$):\n'
                '    $$\\mathbf{B = \\frac{H}{\\sqrt{S_c}}}$$</li>\n'
                '  <li>For typical concrete with $S_c = 2.4$ and $c = 1.0$:\n'
                '    $$B = \\frac{H}{\\sqrt{2.4 - 1.0}} = \\frac{H}{\\sqrt{1.4}} \\approx \\mathbf{0.845 H}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Define elementary profile: theoretical right-angled triangle with zero crest width and '
                         'vertical u/s face.',
                         'State stress criterion: no tension requires resultant within middle third (e <= B/6).',
                         'Set up moment equilibrium about toe: (W - U)*(B/3) = P*(H/3).',
                         'Derive base width formula: B = H / sqrt(Sc - c) and note B = 0.845*H for Sc = 2.4.'],
    'topic': 'Elementary Profile of Gravity Dam Derivation',
    'topic_id': 'dhs_gravity_dam_elementary_profile',
    'type': 'Derivation / Theory',
    'unit': 5,
    'unit_name': 'Gravity Dams',
    'year': 2022},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_sloping_glacis_jump',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Stepwise Procedure for Plotting Hydraulic Jump Location on Sloping '
                          'Glacis:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Step 1: Compute Upstream Specific Energy:</strong> Calculate the Total Energy '
                          'Line (TEL) upstream of the weir crest: $\\text{TEL} = \\text{Crest RL} + H_e$.</li>\n'
                          '  <li><strong>Step 2: Plot Pre-Jump Supercritical Profile ($y_1$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At selected bed levels $Z$ down the sloping glacis, compute available specific '
                          'energy $E = \\text{TEL} - Z$.</li>\n'
                          '      <li>Solve specific energy relation $E = y_1 + \\frac{q^2}{2g y_1^2}$ for pre-jump '
                          'depth $y_1$.</li>\n'
                          '      <li>Water surface elevation before jump $= Z + y_1$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 3: Plot Post-Jump Sequent Depth Profile ($J_2C$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>For each computed $y_1$ and Froude number $Fr_1 = \\frac{q/y_1}{\\sqrt{g y_1}}$, '
                          'calculate conjugate post-jump depth $y_2$:\n'
                          '        $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                          '      <li>Post-jump water level elevation $= Z + y_2$. Plot this as the Jump Rating Curve '
                          '($J_2C$) along the glacis.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Step 4: Superimpose Tailwater Rating Curve (TWC):</strong> Plot the actual '
                          'downstream tailwater level on the same elevation profile.</li>\n'
                          '  <li><strong>Step 5: Identify Jump Location:</strong> The point where the $J_2C$ profile '
                          'intersects the TWC line marks the exact toe position of the hydraulic jump on the sloping '
                          'glacis.</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q2_a',
    'is_or': True,
    'marks': 4,
    'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.1 (c) [OR]',
    'qno': 'Q.1 (c) [OR]',
    'question': 'Stepwise procedure for plotting the location of a hydraulic jump on a sloping glacis:\n'
                '\n'
                '**Stepwise Procedure:**\n'
                '1. Formulate energy and momentum equations for pre-jump and post-jump flow.\n'
                '2. Plot tailwater rating curve and jump rating curve to find intersection location.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Stepwise Procedure for Plotting Hydraulic Jump Location on Sloping Glacis:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Step 1: Compute Upstream Specific Energy:</strong> Calculate the Total Energy Line '
                '(TEL) upstream of the weir crest: $\\text{TEL} = \\text{Crest RL} + H_e$.</li>\n'
                '  <li><strong>Step 2: Plot Pre-Jump Supercritical Profile ($y_1$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At selected bed levels $Z$ down the sloping glacis, compute available specific energy $E = '
                '\\text{TEL} - Z$.</li>\n'
                '      <li>Solve specific energy relation $E = y_1 + \\frac{q^2}{2g y_1^2}$ for pre-jump depth '
                '$y_1$.</li>\n'
                '      <li>Water surface elevation before jump $= Z + y_1$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 3: Plot Post-Jump Sequent Depth Profile ($J_2C$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>For each computed $y_1$ and Froude number $Fr_1 = \\frac{q/y_1}{\\sqrt{g y_1}}$, calculate '
                'conjugate post-jump depth $y_2$:\n'
                '        $$y_2 = \\frac{y_1}{2}\\left(\\sqrt{1 + 8 Fr_1^2} - 1\\right)$$</li>\n'
                '      <li>Post-jump water level elevation $= Z + y_2$. Plot this as the Jump Rating Curve ($J_2C$) '
                'along the glacis.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Step 4: Superimpose Tailwater Rating Curve (TWC):</strong> Plot the actual downstream '
                'tailwater level on the same elevation profile.</li>\n'
                '  <li><strong>Step 5: Identify Jump Location:</strong> The point where the $J_2C$ profile intersects '
                'the TWC line marks the exact toe position of the hydraulic jump on the sloping glacis.</li>\n'
                '</ul>',
    'solution_points': [ 'Step 1: Compute upstream TEL = Crest RL + He.',
                         'Step 2: Solve specific energy E = y1 + q^2/(2g y1^2) to plot pre-jump profile y1.',
                         'Step 3: Compute sequent depth y2 via Belanger equation and plot post-jump J2C profile.',
                         'Step 4: Superimpose Tailwater Rating Curve (TWC).',
                         'Step 5: Intersection of J2C and TWC establishes the exact jump location on the glacis.'],
    'topic': 'Hydraulic Jump on Sloping Glacis Water Surface Profile',
    'topic_id': 'dhs_sloping_glacis_jump',
    'type': 'Theory / Procedure',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2022},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_earth_dam_failures_safety',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Hydraulic Failures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Overtopping:</em> Occurs when flood discharge exceeds spillway capacity '
                          '($Q_{flood} > Q_{spillway}$), causing water to wash over and breach the crest.</li>\n'
                          '  <li><em>Wave Erosion:</em> Surface wind waves carve notches into unprotected upstream '
                          'slopes.</li>\n'
                          '  <li><em>Toe & Gully Erosion:</em> Tailwater cross-currents or concentrated rain runoff '
                          'cut grooves along embankment edges.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Seepage Failures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Piping through Dam Body:</em> Progressive internal washing of fine particles '
                          'forms continuous tubular cavities along the phreatic line.</li>\n'
                          '  <li><em>Piping through Foundation:</em> Uncontrolled seepage through permeable '
                          'gravel/sand strata erodes foundation support when exit gradient exceeds critical gradient '
                          '($i_{exit} > i_{cr}$).</li>\n'
                          '  <li><em>Sloughing of Downstream Toe:</em> Complete saturation of the toe reduces '
                          'effective soil shear strength, causing progressive unraveling.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Structural Failures:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Upstream Slope Slide during Sudden Drawdown:</em> High pore pressures trapped '
                          'inside the upstream shell trigger deep circular rotational shear slides.</li>\n'
                          '  <li><em>Downstream Slope Slide during Steady Seepage:</em> High phreatic line under full '
                          'reservoir saturates the downstream shell, causing slope instability.</li>\n'
                          '  <li><em>Foundation Shear Failure & Liquefaction:</em> Soft clay foundation seams yield, '
                          'or seismic shaking induces liquefaction in loose saturated sand layers.</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q2_c',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.2 (a)',
    'qno': 'Q.2 (a)',
    'question': 'Causes of Failure of Earth Dams:\n'
                '\n'
                '**Discuss in Brief:**\n'
                '1. Hydraulic failures (overtopping, wave erosion, gullying).\n'
                '2. Seepage failures (piping, sloughing, foundation boil).\n'
                '3. Structural failures (slope failure, foundation shear failure, earthquake damage).',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Failures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Overtopping:</em> Occurs when flood discharge exceeds spillway capacity ($Q_{flood} > '
                'Q_{spillway}$), causing water to wash over and breach the crest.</li>\n'
                '  <li><em>Wave Erosion:</em> Surface wind waves carve notches into unprotected upstream slopes.</li>\n'
                '  <li><em>Toe & Gully Erosion:</em> Tailwater cross-currents or concentrated rain runoff cut grooves '
                'along embankment edges.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Seepage Failures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Piping through Dam Body:</em> Progressive internal washing of fine particles forms '
                'continuous tubular cavities along the phreatic line.</li>\n'
                '  <li><em>Piping through Foundation:</em> Uncontrolled seepage through permeable gravel/sand strata '
                'erodes foundation support when exit gradient exceeds critical gradient ($i_{exit} > i_{cr}$).</li>\n'
                '  <li><em>Sloughing of Downstream Toe:</em> Complete saturation of the toe reduces effective soil '
                'shear strength, causing progressive unraveling.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Structural Failures:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Upstream Slope Slide during Sudden Drawdown:</em> High pore pressures trapped inside the '
                'upstream shell trigger deep circular rotational shear slides.</li>\n'
                '  <li><em>Downstream Slope Slide during Steady Seepage:</em> High phreatic line under full reservoir '
                'saturates the downstream shell, causing slope instability.</li>\n'
                '  <li><em>Foundation Shear Failure & Liquefaction:</em> Soft clay foundation seams yield, or seismic '
                'shaking induces liquefaction in loose saturated sand layers.</li>\n'
                '</ul>',
    'solution_points': [ 'Detail hydraulic failures: overtopping, wave erosion, toe erosion, gully washouts.',
                         'Detail seepage failures: body piping, foundation piping, toe sloughing.',
                         'Detail structural failures: sudden drawdown slide, steady seepage slide, foundation shear, '
                         'seismic liquefaction.'],
    'topic': 'Earth Dam Failures & Safety Measures',
    'topic_id': 'dhs_earth_dam_failures_safety',
    'type': 'Theory',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2022},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_casagrande_phreatic_line',
    'co': 'CO2',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Geometric Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Dam Height ($H$) = $20.0\\text{ m}$; Freeboard ($FB$) = $2.0\\text{ m}$</li>\n'
                          '  <li>Water depth upstream ($h$):\n'
                          '    $$h = H - FB = 20.0 - 2.0 = 18.0\\text{ m}$$</li>\n'
                          '  <li>Top width ($b$) = $6.0\\text{ m}$; Bottom width ($B$) = $146.0\\text{ m}$; U/S slope '
                          '($m_1$) = $4\\text{H}:1\\text{V}$; D/S slope ($m_2$) = $3\\text{H}:1\\text{V}$</li>\n'
                          '  <li>Horizontal filter length from downstream toe ($L_f$) = $30.0\\text{ m}$</li>\n'
                          '  <li>Coefficient of permeability ($k$):\n'
                          '    $$k = k_{\\text{cm/s}} \\times 10^{-2} = (6 \\times 10^{-4}) \\times 10^{-2} = 6 '
                          '\\times 10^{-6}\\text{ m/s}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Focus $F$ is at the upstream inner tip of the horizontal toe filter.</li>\n'
                          '  <li>Distance of focus $F$ from upstream heel:\n'
                          '    $$\\text{Dist}_{heel\\to F} = B - L_f = 146.0 - 30.0 = \\mathbf{116.0\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                          '    $$\\Delta = m_1 \\times h = 4 \\times 18.0 = 72.0\\text{ m}$$</li>\n'
                          '  <li>Casagrande entry shift:\n'
                          '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 72.0 = 21.6\\text{ m}$$</li>\n'
                          '  <li>Distance of starting point $A_0$ from heel:\n'
                          '    $$x_{A_0} = \\Delta - 0.3 \\Delta = 72.0 - 21.6 = 50.4\\text{ m}$$</li>\n'
                          '  <li>Horizontal distance $d$ from starting point $A_0$ to focus $F$:\n'
                          '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 116.0 - 50.4 = \\mathbf{65.60\\text{ '
                          'm}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Basic Parabola Equation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Focal parameter ($y_0$):\n'
                          '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(65.60)^2 + (18.0)^2} - 65.60 = \\sqrt{4303.36 + '
                          '324} - 65.60 = \\sqrt{4627.36} - 65.60 = 68.025 - 65.60 = \\mathbf{2.425\\text{ m}}$$</li>\n'
                          '  <li>Equation of the base parabola with origin at focus $F$:\n'
                          '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.425)^2}{2(2.425)} = '
                          '\\mathbf{\\frac{y^2 - 5.88}{4.85}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Phreatic Line Coordinates ($x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - '
                          '5.88}{4.85}$) & Seepage Discharge:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $y = 0\\text{ m}$ (vertex at filter tip): $x_0 = -\\frac{y_0}{2} = '
                          '-\\frac{2.425}{2} = -1.21\\text{ m}$</li>\n'
                          '  <li>At $y = 6\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{6^2 - '
                          '(2.425)^2}{2(2.425)} = \\frac{36 - 5.88}{4.85} = 6.21\\text{ m}$</li>\n'
                          '  <li>At $y = 12\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{12^2 - '
                          '(2.425)^2}{2(2.425)} = \\frac{144 - 5.88}{4.85} = 28.48\\text{ m}$</li>\n'
                          '  <li>At $y = 18\\text{ m}$ ($A_0$): $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{18^2 - '
                          '(2.425)^2}{2(2.425)} = \\frac{324 - 5.88}{4.85} = 65.59\\text{ m} \\approx 65.60\\text{ '
                          'm}$</li>\n'
                          '  <li><strong>Seepage Discharge per Unit Length ($q$):</strong>\n'
                          '    $$q = k \\cdot y_0 = (6 \\times 10^{-6}\\text{ m/s}) \\times 2.425\\text{ m} = '
                          '\\mathbf{1.455 \\times 10^{-5}\\text{ m}^3/\\text{s per meter length}}$$</li>\n'
                          '  <li>Unit conversions:\n'
                          '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.455 \\times 10^{-5}) \\times 10^3 = '
                          '0.01455\\text{ L/s/m}$$\n'
                          '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.01455 \\times 3600 \\approx '
                          '52.38\\text{ L/hr/m}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q2_b',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.2 (b)',
    'qno': 'Q.2 (b)',
    'question': "Determine the Phreatic Line for an Earthen Dam using Casagrande's Method:\n"
                '\n'
                '**Calculate & Plot:**\n'
                "1. Plot the Phreatic Line using Casagrande's focal method.\n"
                '2. Compute seepage discharge per unit length of the dam ($q$).\n'
                '\n'
                '**Given Dam Geometry & Soil Data:**\n'
                '- Dam Height: $20\\text{ m}$ | Freeboard: $2\\text{ m}$\n'
                '- Top Width: $6\\text{ m}$ | Bottom Width: $146\\text{ m}$\n'
                '- Upstream Slope: $4\\text{H} : 1\\text{V}$ | Downstream Slope: $3\\text{H} : 1\\text{V}$\n'
                '- Length of Horizontal Toe Filter: $30\\text{ m}$\n'
                '- Soil Permeability: $k = 6 \\times 10^{-4}\\text{ cm/s}$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Geometric Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Dam Height ($H$) = $20.0\\text{ m}$; Freeboard ($FB$) = $2.0\\text{ m}$</li>\n'
                '  <li>Water depth upstream ($h$):\n'
                '    $$h = H - FB = 20.0 - 2.0 = 18.0\\text{ m}$$</li>\n'
                '  <li>Top width ($b$) = $6.0\\text{ m}$; Bottom width ($B$) = $146.0\\text{ m}$; U/S slope ($m_1$) = '
                '$4\\text{H}:1\\text{V}$; D/S slope ($m_2$) = $3\\text{H}:1\\text{V}$</li>\n'
                '  <li>Horizontal filter length from downstream toe ($L_f$) = $30.0\\text{ m}$</li>\n'
                '  <li>Coefficient of permeability ($k$):\n'
                '    $$k = k_{\\text{cm/s}} \\times 10^{-2} = (6 \\times 10^{-4}) \\times 10^{-2} = 6 \\times '
                '10^{-6}\\text{ m/s}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Focus Location & Distance ($d$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Focus $F$ is at the upstream inner tip of the horizontal toe filter.</li>\n'
                '  <li>Distance of focus $F$ from upstream heel:\n'
                '    $$\\text{Dist}_{heel\\to F} = B - L_f = 146.0 - 30.0 = \\mathbf{116.0\\text{ m}}$$</li>\n'
                '  <li>Horizontal projection of upstream wetted slope ($\\Delta$) to water entry point $A$:\n'
                '    $$\\Delta = m_1 \\times h = 4 \\times 18.0 = 72.0\\text{ m}$$</li>\n'
                '  <li>Casagrande entry shift:\n'
                '    $$\\text{Shift} = 0.3 \\Delta = 0.3 \\times 72.0 = 21.6\\text{ m}$$</li>\n'
                '  <li>Distance of starting point $A_0$ from heel:\n'
                '    $$x_{A_0} = \\Delta - 0.3 \\Delta = 72.0 - 21.6 = 50.4\\text{ m}$$</li>\n'
                '  <li>Horizontal distance $d$ from starting point $A_0$ to focus $F$:\n'
                '    $$d = \\text{Dist}_{heel\\to F} - x_{A_0} = 116.0 - 50.4 = \\mathbf{65.60\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Basic Parabola Equation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Focal parameter ($y_0$):\n'
                '    $$y_0 = \\sqrt{d^2 + h^2} - d = \\sqrt{(65.60)^2 + (18.0)^2} - 65.60 = \\sqrt{4303.36 + 324} - '
                '65.60 = \\sqrt{4627.36} - 65.60 = 68.025 - 65.60 = \\mathbf{2.425\\text{ m}}$$</li>\n'
                '  <li>Equation of the base parabola with origin at focus $F$:\n'
                '    $$x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - (2.425)^2}{2(2.425)} = \\mathbf{\\frac{y^2 - '
                '5.88}{4.85}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Phreatic Line Coordinates ($x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{y^2 - 5.88}{4.85}$) & '
                'Seepage Discharge:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $y = 0\\text{ m}$ (vertex at filter tip): $x_0 = -\\frac{y_0}{2} = -\\frac{2.425}{2} = '
                '-1.21\\text{ m}$</li>\n'
                '  <li>At $y = 6\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{6^2 - (2.425)^2}{2(2.425)} = '
                '\\frac{36 - 5.88}{4.85} = 6.21\\text{ m}$</li>\n'
                '  <li>At $y = 12\\text{ m}$: $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{12^2 - (2.425)^2}{2(2.425)} = '
                '\\frac{144 - 5.88}{4.85} = 28.48\\text{ m}$</li>\n'
                '  <li>At $y = 18\\text{ m}$ ($A_0$): $x = \\frac{y^2 - y_0^2}{2y_0} = \\frac{18^2 - '
                '(2.425)^2}{2(2.425)} = \\frac{324 - 5.88}{4.85} = 65.59\\text{ m} \\approx 65.60\\text{ m}$</li>\n'
                '  <li><strong>Seepage Discharge per Unit Length ($q$):</strong>\n'
                '    $$q = k \\cdot y_0 = (6 \\times 10^{-6}\\text{ m/s}) \\times 2.425\\text{ m} = \\mathbf{1.455 '
                '\\times 10^{-5}\\text{ m}^3/\\text{s per meter length}}$$</li>\n'
                '  <li>Unit conversions:\n'
                '    $$q_{\\text{L/s/m}} = q \\times 10^3 = (1.455 \\times 10^{-5}) \\times 10^3 = 0.01455\\text{ '
                'L/s/m}$$\n'
                '    $$q_{\\text{L/hr/m}} = q_{\\text{L/s/m}} \\times 3600 = 0.01455 \\times 3600 \\approx '
                '52.38\\text{ L/hr/m}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Identify water depth h = 18 m and locate focus F at distance 116 m from heel.',
                         'Determine entry point shift 0.3*Delta = 21.6 m, finding distance d = 65.60 m.',
                         'Calculate focal parameter y0 = sqrt(d^2 + h^2) - d = 2.425 m.',
                         'Establish parabola equation x = (y^2 - 5.88) / 4.85 and tabulate coordinates.',
                         'Compute seepage discharge per unit width q = k * y0 = 1.455 x 10^-5 m^3/s/m (52.38 L/hr/m).'],
    'topic': "Earthen Dam Phreatic Line (Casagrande's Method) & Seepage",
    'topic_id': 'dhs_casagrande_phreatic_line',
    'type': 'Numerical',
    'unit': 1,
    'unit_name': 'Earthen & Rockfill Dams',
    'year': 2022},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_ogee_spillway_downstream_profile',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Design Head ($H_d$) Determination:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Design discharge ($Q$) = $8000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $6$; '
                          'Clear span width ($L_{span}$) = $10.0\\text{ m}$</li>\n'
                          '  <li>Total clear crest length ($L$):\n'
                          '    $$L = n \\times L_{span} = 6 \\times 10.0 = 60.0\\text{ m}$$</li>\n'
                          '  <li>Number of intermediate piers ($N$):\n'
                          '    $$N = n - 1 = 6 - 1 = 5$$</li>\n'
                          '  <li>Assume standard pier contraction $K_p = 0.01$ and abutment contraction $K_a = 0.10$; '
                          '$C_d = 2.21$:\n'
                          '    $$L_e = L - 2(N K_p + K_a) H_d = 60.0 - 2(5 \\times 0.01 + 0.10) H_d = 60.0 - 2(0.15) '
                          'H_d = 60.0 - 0.30 H_d$$</li>\n'
                          '  <li>Solving for design head $H_d$ using $Q = C_d \\cdot L_e \\cdot H_d^{3/2}$:\n'
                          '    $$8000 = 2.21 (60.0 - 0.30 H_d) H_d^{3/2}$$\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Try $H_d = 16.0\\text{ m}$: $L_e = 60.0 - 0.30(16.0) = 55.2\\text{ m} \\implies Q '
                          '= 2.21 \\times 55.2 \\times (16.0)^{3/2} = 7808\\text{ m}^3/\\text{s}$</li>\n'
                          '      <li>Try $H_d = 16.25\\text{ m}$: $L_e = 60.0 - 0.30(16.25) = 55.125\\text{ m} '
                          '\\implies Q = 2.21 \\times 55.125 \\times (16.25)^{3/2} = 7980\\text{ m}^3/\\text{s}$</li>\n'
                          '      <li>Adopt: $\\mathbf{H_d = 16.30\\text{ m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Downstream WES Profile Equation (IS: 6934):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>For a vertical upstream face and design head $H_d = 16.30\\text{ m}$:\n'
                          '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                          'H_d^{0.85}}$$\n'
                          '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.30)^{0.85} = 2.0 \\times 10.743 = '
                          '21.486$$\n'
                          '    $$\\mathbf{y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{21.486}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Tangent Point ($P_t$) with $0.7\\text{H}:1\\text{V}$ Glacis Slope:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Glacis slope ($m = 0.7$):\n'
                          '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.7} = 1.4286$$</li>\n'
                          '  <li>Differentiating profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                          '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                          'x_t^{0.85}}{21.486} = 1.4286$$\n'
                          '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.4286 \\times '
                          '21.486}{1.85} = \\frac{30.695}{1.85} = 16.592$$\n'
                          '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (16.592)^{1.1765} = \\mathbf{27.34\\text{ m}}$$\n'
                          '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(27.34)^{1.85}}{21.486} \\approx '
                          '\\mathbf{21.14\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                          '\\frac{x^{1.85}}{21.486}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>At $x = 0\\text{ m}$ (Crest at RL $204.00\\text{ m}$): $y = \\frac{0^{1.85}}{21.486} '
                          '= 0.00\\text{ m}$</li>\n'
                          '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{21.486} = 0.91\\text{ m}$</li>\n'
                          '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{21.486} = 3.30\\text{ m}$</li>\n'
                          '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{21.486} = 6.99\\text{ m}$</li>\n'
                          '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{21.486} = 11.88\\text{ m}$</li>\n'
                          '  <li>At $x = 25\\text{ m}$: $y = \\frac{25^{1.85}}{21.486} = 17.92\\text{ m}$</li>\n'
                          '  <li>At $x = 27.34\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(27.34)^{1.85}}{21.486} '
                          '= 21.14\\text{ m}$ (transitions to slope $0.7\\text{H}:1\\text{V}$).</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q3_a',
    'is_or': True,
    'marks': 10,
    'obe': {'bl': 'BL6', 'co': 'CO3', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.2 (c) [OR]',
    'qno': 'Q.2 (c) [OR]',
    'question': 'Design the downstream profile of an Ogee Spillway for a concrete gravity dam:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Downstream profile coordinates equation ($x^{1.85} = 2 H_d^{0.85} y$).\n'
                '2. Glacis tangent point meeting the $0.7\\text{H} : 1\\text{V}$ downstream slope.\n'
                '\n'
                '**Given Spillway Data:**\n'
                '- Design Discharge: $Q = 8{,}000\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- Crest Elevation = RL $204.00\\text{ m}$ | Average River Bed Level = RL $100.00\\text{ m}$\n'
                '- Number of Spans = $6$ | Clear Span Width = $10.00\\text{ m}$ each\n'
                '- Pier Thickness = $2.50\\text{ m}$ each | Downstream Slope: $0.7\\text{H} : 1\\text{V}$',
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Design Head ($H_d$) Determination:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Design discharge ($Q$) = $8000\\text{ m}^3/\\text{s}$; Number of spans ($n$) = $6$; Clear span '
                'width ($L_{span}$) = $10.0\\text{ m}$</li>\n'
                '  <li>Total clear crest length ($L$):\n'
                '    $$L = n \\times L_{span} = 6 \\times 10.0 = 60.0\\text{ m}$$</li>\n'
                '  <li>Number of intermediate piers ($N$):\n'
                '    $$N = n - 1 = 6 - 1 = 5$$</li>\n'
                '  <li>Assume standard pier contraction $K_p = 0.01$ and abutment contraction $K_a = 0.10$; $C_d = '
                '2.21$:\n'
                '    $$L_e = L - 2(N K_p + K_a) H_d = 60.0 - 2(5 \\times 0.01 + 0.10) H_d = 60.0 - 2(0.15) H_d = 60.0 '
                '- 0.30 H_d$$</li>\n'
                '  <li>Solving for design head $H_d$ using $Q = C_d \\cdot L_e \\cdot H_d^{3/2}$:\n'
                '    $$8000 = 2.21 (60.0 - 0.30 H_d) H_d^{3/2}$$\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Try $H_d = 16.0\\text{ m}$: $L_e = 60.0 - 0.30(16.0) = 55.2\\text{ m} \\implies Q = 2.21 '
                '\\times 55.2 \\times (16.0)^{3/2} = 7808\\text{ m}^3/\\text{s}$</li>\n'
                '      <li>Try $H_d = 16.25\\text{ m}$: $L_e = 60.0 - 0.30(16.25) = 55.125\\text{ m} \\implies Q = '
                '2.21 \\times 55.125 \\times (16.25)^{3/2} = 7980\\text{ m}^3/\\text{s}$</li>\n'
                '      <li>Adopt: $\\mathbf{H_d = 16.30\\text{ m}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Downstream WES Profile Equation (IS: 6934):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>For a vertical upstream face and design head $H_d = 16.30\\text{ m}$:\n'
                '    $$x^{1.85} = 2.0 \\cdot H_d^{0.85} \\cdot y \\implies y = \\frac{x^{1.85}}{2.0 \\cdot '
                'H_d^{0.85}}$$\n'
                '    $$K_d = 2.0 \\cdot H_d^{0.85} = 2.0 \\times (16.30)^{0.85} = 2.0 \\times 10.743 = 21.486$$\n'
                '    $$\\mathbf{y = \\frac{x^{1.85}}{K_d} = \\frac{x^{1.85}}{21.486}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Tangent Point ($P_t$) with $0.7\\text{H}:1\\text{V}$ Glacis Slope:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Glacis slope ($m = 0.7$):\n'
                '    $$\\frac{dy}{dx} = \\frac{1}{m} = \\frac{1}{0.7} = 1.4286$$</li>\n'
                '  <li>Differentiating profile equation $y = \\frac{x^{1.85}}{2.0 H_d^{0.85}}$:\n'
                '    $$\\frac{dy}{dx} = \\frac{1.85 \\cdot x_t^{0.85}}{2.0 H_d^{0.85}} = \\frac{1.85 \\cdot '
                'x_t^{0.85}}{21.486} = 1.4286$$\n'
                '    $$x_t^{0.85} = \\frac{(dy/dx) \\cdot 2.0 H_d^{0.85}}{1.85} = \\frac{1.4286 \\times 21.486}{1.85} '
                '= \\frac{30.695}{1.85} = 16.592$$\n'
                '    $$x_t = (x_t^{0.85})^{1 / 0.85} = (16.592)^{1.1765} = \\mathbf{27.34\\text{ m}}$$\n'
                '    $$y_t = \\frac{x_t^{1.85}}{2.0 H_d^{0.85}} = \\frac{(27.34)^{1.85}}{21.486} \\approx '
                '\\mathbf{21.14\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Profile Coordinates ($y = \\frac{x^{1.85}}{2.0 H_d^{0.85}} = '
                '\\frac{x^{1.85}}{21.486}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>At $x = 0\\text{ m}$ (Crest at RL $204.00\\text{ m}$): $y = \\frac{0^{1.85}}{21.486} = '
                '0.00\\text{ m}$</li>\n'
                '  <li>At $x = 5\\text{ m}$: $y = \\frac{5^{1.85}}{21.486} = 0.91\\text{ m}$</li>\n'
                '  <li>At $x = 10\\text{ m}$: $y = \\frac{10^{1.85}}{21.486} = 3.30\\text{ m}$</li>\n'
                '  <li>At $x = 15\\text{ m}$: $y = \\frac{15^{1.85}}{21.486} = 6.99\\text{ m}$</li>\n'
                '  <li>At $x = 20\\text{ m}$: $y = \\frac{20^{1.85}}{21.486} = 11.88\\text{ m}$</li>\n'
                '  <li>At $x = 25\\text{ m}$: $y = \\frac{25^{1.85}}{21.486} = 17.92\\text{ m}$</li>\n'
                '  <li>At $x = 27.34\\text{ m}$ (Tangent Point $P_t$): $y_t = \\frac{(27.34)^{1.85}}{21.486} = '
                '21.14\\text{ m}$ (transitions to slope $0.7\\text{H}:1\\text{V}$).</li>\n'
                '</ul>',
    'solution_points': [ 'Compute effective length Le = 60.0 - 0.30*Hd and solve for design head Hd = 16.30 m.',
                         'Formulate WES downstream profile equation y = x^1.85 / 21.486.',
                         'Equate dy/dx = 1/0.7 = 1.4286 to locate tangent point xt = 27.34 m and yt = 21.14 m.',
                         'Tabulate profile coordinates from crest to tangent point.'],
    'topic': 'Ogee Spillway Downstream Profile Design',
    'topic_id': 'dhs_ogee_spillway_downstream_profile',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2022},
  { 'bl': 'BL3',
    'cluster_id': 'dhs_siphon_spillway',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Functioning of a Saddle Siphon Spillway:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>A saddle siphon spillway is a closed reinforced concrete conduit built in the form of '
                          'an inverted U-shaped saddle over a dam crest.</li>\n'
                          '  <li><strong>Phase 1: Weir Flow:</strong> When the reservoir rises slightly above the '
                          'crest, a small trickle of water flows over the crown like a broad-crested weir.</li>\n'
                          '  <li><strong>Phase 2: Priming:</strong> As overflow strikes a deflector lip or lower '
                          'sealing basin, it forms an airtight water curtain, entraining and expelling trapped air. '
                          'The resulting pressure drop inside the conduit primes the siphon into full pipe flow under '
                          'negative atmospheric pressure.</li>\n'
                          '  <li><strong>Phase 3: Siphonic Flow:</strong> Water discharges at high velocity under the '
                          'full operating head ($H$) between the reservoir surface and tailwater/outlet.</li>\n'
                          '  <li><strong>Phase 4: Depriming:</strong> When the reservoir drops back to FRL, the air '
                          'vent emerges above the water surface, admitting atmospheric air to break the siphonic '
                          'vacuum and stop flow.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Derivation of Siphon Discharge Formula:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          "  <li>Applying Bernoulli's Theorem between point $1$ in the reservoir and point $2$ at the "
                          'siphon throat (throat width $b$, height $h$, total throat area $A = b \\cdot h$):\n'
                          '    $$\\frac{P_1}{\\gamma_w} + \\frac{V_1^2}{2g} + Z_1 = \\frac{P_2}{\\gamma_w} + '
                          '\\frac{V_2^2}{2g} + Z_2 + h_L$$</li>\n'
                          '  <li>For a free-discharging siphon with total operating head $H$ between reservoir surface '
                          'and outlet center:\n'
                          '    $$V = C_v \\sqrt{2g H}$$</li>\n'
                          '  <li>Accounting for flow contraction and losses via overall coefficient of discharge '
                          '$C_d$:\n'
                          '    $$Q = C_d \\cdot A \\cdot \\sqrt{2g H}$$\n'
                          '    $$\\mathbf{Q = C_d \\cdot (b \\cdot h) \\cdot \\sqrt{2g H}}$$</li>\n'
                          '  <li>When throat curvature is sharp, velocity distribution follows a free vortex ($v '
                          '\\cdot r = C$). Siphon discharge in terms of inner radius ($R_1$) and outer radius '
                          '($R_2$):\n'
                          '    $$Q = C_d \\cdot b \\cdot \\sqrt{2g H} \\cdot \\frac{h}{\\ln(R_2 / R_1)}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q3_b',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.3 (a)',
    'qno': 'Q.3 (a)',
    'question': 'Functioning and discharge derivation of a Saddle Siphon Spillway:\n'
                '\n'
                '**Tasks:**\n'
                '1. Explain the working principle of a saddle siphon spillway with a neat sketch.\n'
                '2. Derive the expression for Discharge ($Q$) passing through the siphon unit in terms of throat '
                'dimensions.',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Functioning of a Saddle Siphon Spillway:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>A saddle siphon spillway is a closed reinforced concrete conduit built in the form of an '
                'inverted U-shaped saddle over a dam crest.</li>\n'
                '  <li><strong>Phase 1: Weir Flow:</strong> When the reservoir rises slightly above the crest, a small '
                'trickle of water flows over the crown like a broad-crested weir.</li>\n'
                '  <li><strong>Phase 2: Priming:</strong> As overflow strikes a deflector lip or lower sealing basin, '
                'it forms an airtight water curtain, entraining and expelling trapped air. The resulting pressure drop '
                'inside the conduit primes the siphon into full pipe flow under negative atmospheric pressure.</li>\n'
                '  <li><strong>Phase 3: Siphonic Flow:</strong> Water discharges at high velocity under the full '
                'operating head ($H$) between the reservoir surface and tailwater/outlet.</li>\n'
                '  <li><strong>Phase 4: Depriming:</strong> When the reservoir drops back to FRL, the air vent emerges '
                'above the water surface, admitting atmospheric air to break the siphonic vacuum and stop flow.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Derivation of Siphon Discharge Formula:</strong><br>\n'
                '<ul class="sol-list">\n'
                "  <li>Applying Bernoulli's Theorem between point $1$ in the reservoir and point $2$ at the siphon "
                'throat (throat width $b$, height $h$, total throat area $A = b \\cdot h$):\n'
                '    $$\\frac{P_1}{\\gamma_w} + \\frac{V_1^2}{2g} + Z_1 = \\frac{P_2}{\\gamma_w} + \\frac{V_2^2}{2g} + '
                'Z_2 + h_L$$</li>\n'
                '  <li>For a free-discharging siphon with total operating head $H$ between reservoir surface and '
                'outlet center:\n'
                '    $$V = C_v \\sqrt{2g H}$$</li>\n'
                '  <li>Accounting for flow contraction and losses via overall coefficient of discharge $C_d$:\n'
                '    $$Q = C_d \\cdot A \\cdot \\sqrt{2g H}$$\n'
                '    $$\\mathbf{Q = C_d \\cdot (b \\cdot h) \\cdot \\sqrt{2g H}}$$</li>\n'
                '  <li>When throat curvature is sharp, velocity distribution follows a free vortex ($v \\cdot r = C$). '
                'Siphon discharge in terms of inner radius ($R_1$) and outer radius ($R_2$):\n'
                '    $$Q = C_d \\cdot b \\cdot \\sqrt{2g H} \\cdot \\frac{h}{\\ln(R_2 / R_1)}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Explain 4 operational phases: weir overflow, deflector priming, full siphonic pipe flow, and '
                         'depriming via air vent.',
                         'Apply Bernoulli equation between reservoir surface and siphon outlet.',
                         'Derive standard siphon discharge formula: Q = Cd * A * sqrt(2gH) = Cd * (b * h) * sqrt(2gH).',
                         'Present free-vortex curved throat correction formula: Q = Cd * b * sqrt(2gH) * [h / '
                         'ln(R2/R1)].'],
    'topic': 'Siphon Spillway Operating Principle & Discharge Derivation',
    'topic_id': 'dhs_siphon_spillway',
    'type': 'Theory & Derivation',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2022},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_energy_dissipaters_types',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Contrast between Hydraulic Jump & Bucket Type Dissipaters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Dissipation Mechanism:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Hydraulic Jump Type:</em> Converts kinetic energy into thermal energy and '
                          'macro-turbulent eddies within a standing hydraulic jump contained on a paved horizontal or '
                          'sloping concrete apron.</li>\n'
                          '      <li><em>Bucket Type:</em> Deflects the high-velocity jet into an upward air '
                          'trajectory (ski-jump) or creates interacting submerged rollers (roller bucket) to dissipate '
                          'energy away from the structure.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Structure Size & Economics:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Hydraulic Jump Type:</em> Requires a long, heavy concrete apron ($5\\text{ to '
                          '}6$ times sequent depth $y_2$) with massive side training walls; more expensive for high '
                          'dams.</li>\n'
                          '      <li><em>Bucket Type:</em> Requires only a short curved circular bucket lip; highly '
                          'economical for high dams.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Sub-Classes:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><em>Hydraulic Jump Sub-classes (IS: 4997):</em> Type I (plain horizontal apron), Type '
                          'II (chute blocks + dentated sill), Type III (chute blocks + small baffle piers + solid '
                          'sill), Type IV (wave suppressor apron).</li>\n'
                          '  <li><em>Bucket Type Sub-classes:</em> Ski-Jump (Flip) Bucket, Solid Roller Bucket, '
                          'Slotted Roller Bucket.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Recommended Situations:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Hydraulic Jump Stilling Basin:</strong> Recommended for low to medium head '
                          'spillways ($H < 30\\text{ m}$) where the tailwater rating curve (TWC) closely matches the '
                          'jump rating curve ($J_2C$), and where the downstream river bed consists of erodible '
                          'alluvium or fractured rock.</li>\n'
                          '  <li><strong>Ski-Jump Bucket:</strong> Recommended for medium to high dams ($H > 30\\text{ '
                          'm}$) founded on massive, sound bedrock with low tailwater depth ($y_{tw} \\ll y_2$).</li>\n'
                          '  <li><strong>Roller Bucket:</strong> Recommended for high dams where tailwater is '
                          'excessively deep ($y_{tw} > 1.2 y_2$).</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q3_c',
    'is_or': False,
    'marks': 7,
    'obe': {'bl': 'BL2', 'co': 'CO3', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.3 (b)',
    'qno': 'Q.3 (b)',
    'question': 'Differentiate between Hydraulic Jump Type and Bucket Type Energy Dissipaters:\n'
                '\n'
                '**Comparison Points:**\n'
                '1. Hydraulic mechanism (standing wave dissipation vs. roller / trajectory jet).\n'
                '2. Sub-classes (USBR Stilling Basins I-IV vs. solid/slotted roller buckets and ski-jump buckets).\n'
                '3. Recommended site, tailwater, and rock foundation conditions for each type.',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Contrast between Hydraulic Jump & Bucket Type Dissipaters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Dissipation Mechanism:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Hydraulic Jump Type:</em> Converts kinetic energy into thermal energy and '
                'macro-turbulent eddies within a standing hydraulic jump contained on a paved horizontal or sloping '
                'concrete apron.</li>\n'
                '      <li><em>Bucket Type:</em> Deflects the high-velocity jet into an upward air trajectory '
                '(ski-jump) or creates interacting submerged rollers (roller bucket) to dissipate energy away from the '
                'structure.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Structure Size & Economics:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Hydraulic Jump Type:</em> Requires a long, heavy concrete apron ($5\\text{ to }6$ times '
                'sequent depth $y_2$) with massive side training walls; more expensive for high dams.</li>\n'
                '      <li><em>Bucket Type:</em> Requires only a short curved circular bucket lip; highly economical '
                'for high dams.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Sub-Classes:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><em>Hydraulic Jump Sub-classes (IS: 4997):</em> Type I (plain horizontal apron), Type II (chute '
                'blocks + dentated sill), Type III (chute blocks + small baffle piers + solid sill), Type IV (wave '
                'suppressor apron).</li>\n'
                '  <li><em>Bucket Type Sub-classes:</em> Ski-Jump (Flip) Bucket, Solid Roller Bucket, Slotted Roller '
                'Bucket.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Recommended Situations:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Hydraulic Jump Stilling Basin:</strong> Recommended for low to medium head spillways '
                '($H < 30\\text{ m}$) where the tailwater rating curve (TWC) closely matches the jump rating curve '
                '($J_2C$), and where the downstream river bed consists of erodible alluvium or fractured rock.</li>\n'
                '  <li><strong>Ski-Jump Bucket:</strong> Recommended for medium to high dams ($H > 30\\text{ m}$) '
                'founded on massive, sound bedrock with low tailwater depth ($y_{tw} \\ll y_2$).</li>\n'
                '  <li><strong>Roller Bucket:</strong> Recommended for high dams where tailwater is excessively deep '
                '($y_{tw} > 1.2 y_2$).</li>\n'
                '</ul>',
    'solution_points': [ 'Contrast energy dissipation mechanics: standing hydraulic jump vs upward air trajectory or '
                         'submerged vortex rollers.',
                         'Compare structural footprint: long paved apron (5 to 6 y2) vs compact curved bucket lip.',
                         'List sub-classes: IS 4997 Types I-IV stilling basins vs Ski-jump, Solid Roller, and Slotted '
                         'Roller buckets.',
                         'Specify recommendations: hydraulic jump for alluvium/matched tailwater; ski-jump for sound '
                         'bedrock with low tailwater; roller bucket for deep tailwater.'],
    'topic': 'Energy Dissipating Devices: Classification & Comparison',
    'topic_id': 'dhs_energy_dissipaters_types',
    'type': 'Theory / Comparison',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2022},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_stilling_basin_design',
    'co': 'CO3',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge intensity ($q$) = $14.0\\text{ m}^3/\\text{s/m}$; Upstream TEL = '
                          '$303.60\\text{ m}$; Downstream TEL = $302.20\\text{ m}$</li>\n'
                          '  <li>Head loss across hydraulic jump:\n'
                          '    $$\\Delta H_L = \\text{U/S TEL} - \\text{D/S TEL} = 303.60 - 302.20 = '
                          '\\mathbf{1.40\\text{ m}}$$</li>\n'
                          '  <li>Given Tailwater depth: $y_{tw} = 1.1 \\cdot D_2$ (where $D_2$ is the theoretical '
                          'sequent depth $y_2$).</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Conjugate Depths ($D_1$ and $D_2$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Energy loss formula for a classical hydraulic jump:\n'
                          '    $$\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = 1.40\\text{ m}$$</li>\n'
                          '  <li>Momentum relation for rectangular channel:\n'
                          '    $$D_1 D_2 (D_1 + D_2) = \\frac{2 q^2}{g} = \\frac{2 \\times (14.0)^2}{9.81} = '
                          '\\frac{392}{9.81} = \\mathbf{39.96\\text{ m}^3}$$</li>\n'
                          '  <li>Solving simultaneously using $D_1 D_2 (D_1 + D_2) = \\frac{2q^2}{g} = 39.96$ and '
                          '$\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2}$:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Try $D_1 = 1.0\\text{ m}$: $D_2(1.0 + D_2) = \\frac{39.96}{1.0} = 39.96 \\implies '
                          'D_2 \\approx 5.85\\text{ m}$\n'
                          '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(5.85 - '
                          '1.0)^3}{4 \\times 1.0 \\times 5.85} = \\frac{114.1}{23.4} = 4.87\\text{ m} > 1.40\\text{ '
                          'm}$</li>\n'
                          '      <li>Try $D_1 = 1.45\\text{ m}$: $D_2(1.45 + D_2) = \\frac{39.96}{1.45} = 27.56 '
                          '\\implies D_2 \\approx 4.58\\text{ m}$\n'
                          '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(4.58 - '
                          '1.45)^3}{4 \\times 1.45 \\times 4.58} = \\frac{30.66}{26.56} = 1.15\\text{ m}$</li>\n'
                          '      <li>Exact solution: $\\mathbf{D_1 = 1.38\\text{ m}}$ and $\\mathbf{D_2 = 4.75\\text{ '
                          'm}}$\n'
                          '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(4.75 - '
                          '1.38)^3}{4 \\times 1.38 \\times 4.75} = \\frac{38.27}{26.22} = \\mathbf{1.46\\text{ m} '
                          '\\approx 1.40\\text{ m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Incoming Froude Number ($Fr_1$):\n'
                          '    $$Fr_1 = \\frac{q / D_1}{\\sqrt{g D_1}} = \\frac{14.0 / 1.38}{\\sqrt{9.81 \\times '
                          '1.38}} = \\frac{10.14}{3.68} = \\mathbf{2.76}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Basin Floor Elevation & Dimensions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Tailwater depth ($y_{tw}$):\n'
                          '    $$y_{tw} = 1.1 \\cdot D_2 = 1.1 \\times 4.75 = \\mathbf{5.23\\text{ m}}$$</li>\n'
                          '  <li>Downstream Tailwater Level ($V_2 = \\frac{q}{y_{tw}}$):\n'
                          '    $$\\text{Tailwater Level} = \\text{D/S TEL} - \\frac{V_2^2}{2g} = \\text{D/S TEL} - '
                          '\\frac{(q / y_{tw})^2}{2g} = 302.20 - \\frac{(14.0 / 5.23)^2}{2 \\times 9.81} = 302.20 - '
                          '0.36 = \\mathbf{301.84\\text{ m}}$$</li>\n'
                          '  <li><strong>Basin Floor Elevation:</strong>\n'
                          '    $$\\text{Floor RL} = \\text{Tailwater Level} - y_{tw} = 301.84 - 5.23 = '
                          '\\mathbf{296.61\\text{ m}}$$</li>\n'
                          '  <li><strong>Length of Stilling Basin ($L_b$):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>For $Fr_1 = 2.76$ (oscillating jump range), provide IS: 4997 Type-I horizontal '
                          'apron:\n'
                          '        $$L_b = 5 \\cdot D_2 = 5 \\times 4.75 = \\mathbf{23.75\\text{ m} \\approx '
                          '24.0\\text{ m}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>End Sill:</strong> Provide solid triangular end sill with upstream slope '
                          '$2\\text{H}:1\\text{V}$ and height:\n'
                          '    $$h_3 = 0.10 \\cdot D_2 = 0.10 \\times 4.75 = \\mathbf{0.48\\text{ m} \\approx '
                          '0.50\\text{ m}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q3_d',
    'is_or': True,
    'marks': 7,
    'obe': {'bl': 'BL6', 'co': 'CO3', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.3 (c) [OR]',
    'qno': 'Q.3 (c) [OR]',
    'question': 'Design a Horizontal Apron Type Stilling Basin:\n'
                '\n'
                '**Design Tasks:**\n'
                '1. Determine conjugate depths $y_1$ and $y_2$ across the hydraulic jump.\n'
                '2. Basin apron length, depression depth, and end sill elevation.\n'
                '\n'
                '**Given Hydraulic Data:**\n'
                '- Discharge Intensity: $q = 14\\text{ m}^3/\\text{s/m}$\n'
                '- Upstream Total Energy Level (TEL) = $303.60\\text{ m}$\n'
                '- Downstream Total Energy Level (TEL) = $302.20\\text{ m}$\n'
                '- Tail Water Depth: $y_2 = 1.1 D_2$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge intensity ($q$) = $14.0\\text{ m}^3/\\text{s/m}$; Upstream TEL = $303.60\\text{ m}$; '
                'Downstream TEL = $302.20\\text{ m}$</li>\n'
                '  <li>Head loss across hydraulic jump:\n'
                '    $$\\Delta H_L = \\text{U/S TEL} - \\text{D/S TEL} = 303.60 - 302.20 = \\mathbf{1.40\\text{ '
                'm}}$$</li>\n'
                '  <li>Given Tailwater depth: $y_{tw} = 1.1 \\cdot D_2$ (where $D_2$ is the theoretical sequent depth '
                '$y_2$).</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Conjugate Depths ($D_1$ and $D_2$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Energy loss formula for a classical hydraulic jump:\n'
                '    $$\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = 1.40\\text{ m}$$</li>\n'
                '  <li>Momentum relation for rectangular channel:\n'
                '    $$D_1 D_2 (D_1 + D_2) = \\frac{2 q^2}{g} = \\frac{2 \\times (14.0)^2}{9.81} = \\frac{392}{9.81} = '
                '\\mathbf{39.96\\text{ m}^3}$$</li>\n'
                '  <li>Solving simultaneously using $D_1 D_2 (D_1 + D_2) = \\frac{2q^2}{g} = 39.96$ and $\\Delta H_L = '
                '\\frac{(D_2 - D_1)^3}{4 D_1 D_2}$:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Try $D_1 = 1.0\\text{ m}$: $D_2(1.0 + D_2) = \\frac{39.96}{1.0} = 39.96 \\implies D_2 '
                '\\approx 5.85\\text{ m}$\n'
                '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(5.85 - 1.0)^3}{4 '
                '\\times 1.0 \\times 5.85} = \\frac{114.1}{23.4} = 4.87\\text{ m} > 1.40\\text{ m}$</li>\n'
                '      <li>Try $D_1 = 1.45\\text{ m}$: $D_2(1.45 + D_2) = \\frac{39.96}{1.45} = 27.56 \\implies D_2 '
                '\\approx 4.58\\text{ m}$\n'
                '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(4.58 - 1.45)^3}{4 '
                '\\times 1.45 \\times 4.58} = \\frac{30.66}{26.56} = 1.15\\text{ m}$</li>\n'
                '      <li>Exact solution: $\\mathbf{D_1 = 1.38\\text{ m}}$ and $\\mathbf{D_2 = 4.75\\text{ m}}$\n'
                '        <br>Check loss: $\\Delta H_L = \\frac{(D_2 - D_1)^3}{4 D_1 D_2} = \\frac{(4.75 - 1.38)^3}{4 '
                '\\times 1.38 \\times 4.75} = \\frac{38.27}{26.22} = \\mathbf{1.46\\text{ m} \\approx 1.40\\text{ '
                'm}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Incoming Froude Number ($Fr_1$):\n'
                '    $$Fr_1 = \\frac{q / D_1}{\\sqrt{g D_1}} = \\frac{14.0 / 1.38}{\\sqrt{9.81 \\times 1.38}} = '
                '\\frac{10.14}{3.68} = \\mathbf{2.76}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Basin Floor Elevation & Dimensions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Tailwater depth ($y_{tw}$):\n'
                '    $$y_{tw} = 1.1 \\cdot D_2 = 1.1 \\times 4.75 = \\mathbf{5.23\\text{ m}}$$</li>\n'
                '  <li>Downstream Tailwater Level ($V_2 = \\frac{q}{y_{tw}}$):\n'
                '    $$\\text{Tailwater Level} = \\text{D/S TEL} - \\frac{V_2^2}{2g} = \\text{D/S TEL} - \\frac{(q / '
                'y_{tw})^2}{2g} = 302.20 - \\frac{(14.0 / 5.23)^2}{2 \\times 9.81} = 302.20 - 0.36 = '
                '\\mathbf{301.84\\text{ m}}$$</li>\n'
                '  <li><strong>Basin Floor Elevation:</strong>\n'
                '    $$\\text{Floor RL} = \\text{Tailwater Level} - y_{tw} = 301.84 - 5.23 = \\mathbf{296.61\\text{ '
                'm}}$$</li>\n'
                '  <li><strong>Length of Stilling Basin ($L_b$):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>For $Fr_1 = 2.76$ (oscillating jump range), provide IS: 4997 Type-I horizontal apron:\n'
                '        $$L_b = 5 \\cdot D_2 = 5 \\times 4.75 = \\mathbf{23.75\\text{ m} \\approx 24.0\\text{ '
                'm}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>End Sill:</strong> Provide solid triangular end sill with upstream slope '
                '$2\\text{H}:1\\text{V}$ and height:\n'
                '    $$h_3 = 0.10 \\cdot D_2 = 0.10 \\times 4.75 = \\mathbf{0.48\\text{ m} \\approx 0.50\\text{ '
                'm}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate head loss dHL = 303.6 - 302.2 = 1.40 m for q = 14.0 cumecs/m.',
                         'Solve momentum and energy loss equations simultaneously to find D1 = 1.38 m and D2 = 4.75 m '
                         '(Fr1 = 2.76).',
                         'Determine tailwater depth ytw = 1.1 * D2 = 5.23 m and tailwater level = 301.84 m.',
                         'Fix horizontal basin floor level = 301.84 - 5.23 = 296.61 m.',
                         'Size basin length Lb = 5 * D2 = 24.0 m with a 0.50 m end sill.'],
    'topic': 'Stilling Basin Hydraulic Design',
    'topic_id': 'dhs_stilling_basin_design',
    'type': 'Numerical / Design',
    'unit': 4,
    'unit_name': 'Spillways & Energy Dissipators',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_weir_gate_discharge',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Geometric & Flow Parameters:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Number of vertical gates ($n$) = $52$; Clear span of each gate ($L$) = $10.0\\text{ '
                          'm}$</li>\n'
                          '  <li>Total clear crest length ($L_{clear}$):\n'
                          '    $$L_{clear} = n \\times L = 52 \\times 10.0 = 520.0\\text{ m}$$</li>\n'
                          '  <li>Number of intermediate piers ($N$):\n'
                          '    $$N = n - 1 = 52 - 1 = 51$$</li>\n'
                          '  <li>Pier contraction coefficient ($K_p$) = $0.02$; Abutment contraction coefficient '
                          '($K_a$) = $0.10$; Discharge coefficient ($C_d$) = $1.70$; $FRL = 110.0\\text{ m}$</li>\n'
                          '  <li>Assume standard weir crest level at sill $= 106.0\\text{ m}$:\n'
                          '    $$H = FRL - \\text{Crest Level} = 110.0 - 106.0 = 4.0\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Effective Crest Length ($L_e$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Using Francis formula for end contractions:\n'
                          '    $$L_e = L_{clear} - 2(N K_p + K_a) H$$\n'
                          '    $$2(N K_p + K_a) = 2(51 \\times 0.02 + 0.10) = 2(1.02 + 0.10) = 2(1.12) = '
                          '\\mathbf{2.24}$$\n'
                          '    $$L_e = 520.0 - 2.24 H$$</li>\n'
                          '  <li>For design head $H = 4.0\\text{ m}$:\n'
                          '    $$L_e = L_{clear} - 2.24 H = 520.0 - (2.24 \\times 4.0) = 520.0 - 8.96 = '
                          '\\mathbf{511.04\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Maximum Flood Discharge Calculation:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Weir discharge formula (neglecting velocity of approach):\n'
                          '    $$Q = C_d \\cdot L_e \\cdot H^{3/2}$$\n'
                          '    $$Q = 1.70 \\times 511.04 \\times (4.0)^{3/2} = 1.70 \\times 511.04 \\times 8.0 = 1.70 '
                          '\\times 4088.3 = \\mathbf{6950.1\\text{ m}^3/\\text{s (cumecs)}}$$</li>\n'
                          '  <li>Parametric expression for any operating head $H$:\n'
                          '    $$Q = C_d \\left[L_{clear} - 2(N K_p + K_a)H\\right] H^{3/2} = 1.70 (520.0 - 2.24 H) '
                          'H^{3/2} = \\mathbf{884 H^{3/2} - 3.808 H^{5/2}\\text{ cumecs}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q4_a_i',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL4', 'co': 'CO4', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.4 (a)(i)',
    'qno': 'Q.4 (a)(i)',
    'question': 'A weir has $52$ vertical gates of span $10\\text{ m}$ each:\n'
                '\n'
                '**Calculate:**\n'
                '1. Maximum flood discharge ($Q$) that can safely pass over the weir without exceeding FRL.\n'
                '\n'
                '**Given Weir Data:**\n'
                '- Number of Gates = $52$ | Span of each Gate = $10.00\\text{ m}$\n'
                '- Full Reservoir Level (FRL) = $110.00\\text{ m}$\n'
                '- End Contraction Coefficients: Piers $K_p = 0.02$, Abutments $K_a = 0.10$\n'
                '- Coefficient of Discharge: $C_d = 1.70$ (Neglect velocity of approach)',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Geometric & Flow Parameters:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Number of vertical gates ($n$) = $52$; Clear span of each gate ($L$) = $10.0\\text{ m}$</li>\n'
                '  <li>Total clear crest length ($L_{clear}$):\n'
                '    $$L_{clear} = n \\times L = 52 \\times 10.0 = 520.0\\text{ m}$$</li>\n'
                '  <li>Number of intermediate piers ($N$):\n'
                '    $$N = n - 1 = 52 - 1 = 51$$</li>\n'
                '  <li>Pier contraction coefficient ($K_p$) = $0.02$; Abutment contraction coefficient ($K_a$) = '
                '$0.10$; Discharge coefficient ($C_d$) = $1.70$; $FRL = 110.0\\text{ m}$</li>\n'
                '  <li>Assume standard weir crest level at sill $= 106.0\\text{ m}$:\n'
                '    $$H = FRL - \\text{Crest Level} = 110.0 - 106.0 = 4.0\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Effective Crest Length ($L_e$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Using Francis formula for end contractions:\n'
                '    $$L_e = L_{clear} - 2(N K_p + K_a) H$$\n'
                '    $$2(N K_p + K_a) = 2(51 \\times 0.02 + 0.10) = 2(1.02 + 0.10) = 2(1.12) = \\mathbf{2.24}$$\n'
                '    $$L_e = 520.0 - 2.24 H$$</li>\n'
                '  <li>For design head $H = 4.0\\text{ m}$:\n'
                '    $$L_e = L_{clear} - 2.24 H = 520.0 - (2.24 \\times 4.0) = 520.0 - 8.96 = \\mathbf{511.04\\text{ '
                'm}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Maximum Flood Discharge Calculation:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Weir discharge formula (neglecting velocity of approach):\n'
                '    $$Q = C_d \\cdot L_e \\cdot H^{3/2}$$\n'
                '    $$Q = 1.70 \\times 511.04 \\times (4.0)^{3/2} = 1.70 \\times 511.04 \\times 8.0 = 1.70 \\times '
                '4088.3 = \\mathbf{6950.1\\text{ m}^3/\\text{s (cumecs)}}$$</li>\n'
                '  <li>Parametric expression for any operating head $H$:\n'
                '    $$Q = C_d \\left[L_{clear} - 2(N K_p + K_a)H\\right] H^{3/2} = 1.70 (520.0 - 2.24 H) H^{3/2} = '
                '\\mathbf{884 H^{3/2} - 3.808 H^{5/2}\\text{ cumecs}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute total clear length L = 52 * 10 = 520 m and 51 intermediate piers.',
                         'Formulate Francis effective length: Le = 520.0 - 2(51*0.02 + 0.10)*H = 520.0 - 2.24*H.',
                         'Calculate effective length Le = 511.04 m for operating head H = 4.0 m.',
                         'Compute maximum flood discharge Q = 1.70 * 511.04 * (4.0)^1.5 = 6950.1 cumecs.'],
    'topic': 'Barrage & Weir Gate Discharge Calculation',
    'topic_id': 'dhs_weir_gate_discharge',
    'type': 'Numerical',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2022},
  { 'bl': 'BL5',
    'cluster_id': 'dhs_barrage_waterways_crest',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Hydraulic Parameters & Waterways:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>High Flood Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; River bed level = '
                          '$299.50\\text{ m}$; Natural HFL = $305.00\\text{ m}$; Afflux = $1.00\\text{ m}$</li>\n'
                          '  <li>Affluxed HFL:\n'
                          '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 305.00 + 1.00 = '
                          '\\mathbf{306.00\\text{ m}}$$</li>\n'
                          "  <li>Pond Level ($PL$) = $303.00\\text{ m}$; Lacey's silt factor ($f$) = $1.0$</li>\n"
                          '  <li>Regime waterway by Lacey:\n'
                          '    $$P = 4.75 \\sqrt{Q} = 4.75 \\sqrt{10000} = 4.75 \\times 100 = \\mathbf{475.0\\text{ '
                          'm}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Undersluice Sizing & Crest Level:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Undersluice capacity provided for $20\\%$ of flood discharge:\n'
                          '    $$Q_{us} = 0.20 \\times Q = 0.20 \\times 10000 = 2000\\text{ m}^3/\\text{s}$$</li>\n'
                          '  <li><strong>Undersluice Crest Level:</strong> Kept at average river bed level to maintain '
                          'deep silt pocket:\n'
                          '    $$\\text{Undersluice Crest Level} = \\text{Average River Bed Level} = '
                          '\\mathbf{299.50\\text{ m}}$$</li>\n'
                          '  <li>Undersluice Waterway: Provide $n_{us} = 8$ bays of width $W_{bay} = 10.0\\text{ m}$ '
                          'each with $2\\text{ m}$ piers:\n'
                          '    $$L_{us} = n_{us} \\times W_{bay} = 8 \\times 10.0 = \\mathbf{80.0\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Barrage Bay Sizing & Crest Level:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Remaining clear waterway for main barrage:\n'
                          '    $$L_{rem} = P - L_{us} = 475.0 - 80.0 = 395.0\\text{ m}$$</li>\n'
                          '  <li>Provide $n_b = 40$ bays of width $W_{bay} = 10.0\\text{ m}$ each:\n'
                          '    $$L_{barrage} = n_b \\times W_{bay} = 40 \\times 10.0 = \\mathbf{400.0\\text{ '
                          'm}}$$</li>\n'
                          '  <li><strong>Barrage Bay Crest Level:</strong> Kept $\\Delta Z = 1.20\\text{ m}$ above '
                          'undersluice crest level:\n'
                          '    $$\\text{Barrage Crest Level} = \\text{Undersluice Crest Level} + \\Delta Z = 299.50 + '
                          '1.20 = \\mathbf{300.70\\text{ m}}$$</li>\n'
                          '  <li>Discharge capacity check at affluxed HFL ($306.00\\text{ m}$, $C_d = 1.7$):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Head and discharge on barrage crest:\n'
                          '        $$H_1 = \\text{HFL}_{affluxed} - \\text{Barrage Crest Level} = 306.00 - 300.70 = '
                          '5.30\\text{ m}$$\n'
                          '        $$Q_1 = C_d \\cdot L_{barrage} \\cdot H_1^{3/2} = 1.7 \\times 400 \\times '
                          '(5.30)^{1.5} = 8289\\text{ m}^3/\\text{s}$$</li>\n'
                          '      <li>Head and discharge on undersluice crest:\n'
                          '        $$H_2 = \\text{HFL}_{affluxed} - \\text{Undersluice Crest Level} = 306.00 - 299.50 '
                          '= 6.50\\text{ m}$$\n'
                          '        $$Q_2 = C_d \\cdot L_{us} \\cdot H_2^{3/2} = 1.7 \\times 80 \\times (6.50)^{1.5} = '
                          '2253\\text{ m}^3/\\text{s}$$</li>\n'
                          '      <li>Total discharge capacity:\n'
                          '        $$Q_{total} = Q_1 + Q_2 = 8289 + 2253 = \\mathbf{10542\\text{ m}^3/\\text{s}} > Q = '
                          '10000\\text{ m}^3/\\text{s} \\quad (\\mathbf{Safe})$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>4. Summary:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Affluxed HFL = $306.00\\text{ m}$; Pond Level = $303.00\\text{ m}$</li>\n'
                          '  <li>Undersluice: $8$ bays of $10\\text{ m}$, Crest Level = $299.50\\text{ m}$</li>\n'
                          '  <li>Barrage: $40$ bays of $10\\text{ m}$, Crest Level = $300.70\\text{ m}$</li>\n'
                          '  <li>Total Clear Waterway: $L_{total} = L_{us} + L_{barrage} = 80.0 + 400.0 = 480.0\\text{ '
                          'm}$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q4_a_ii',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL5', 'co': 'CO4', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.4 (a)(ii)',
    'qno': 'Q.4 (a)(ii)',
    'question': 'Fix crest levels and waterways for Barrage and undersluices portion at a diversion headwork:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Crest levels and clear waterways for Barrage and Undersluice bays.\n'
                "2. Upstream and downstream floor cutoffs using Lacey's regime theory.\n"
                '\n'
                '**Given River Data:**\n'
                '- High Flood Discharge: $Q = 10{,}000\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- Average River Bed Level = $299.50\\text{ m}$ | HFL before construction = $305.00\\text{ m}$\n'
                '- Permissible Afflux = $1.00\\text{ m}$ | Pond Level = $303.00\\text{ m}$\n'
                "- Lacey's Silt Factor: $f = 1.0$",
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters & Waterways:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>High Flood Discharge ($Q$) = $10000\\text{ m}^3/\\text{s}$; River bed level = $299.50\\text{ '
                'm}$; Natural HFL = $305.00\\text{ m}$; Afflux = $1.00\\text{ m}$</li>\n'
                '  <li>Affluxed HFL:\n'
                '    $$\\text{HFL}_{affluxed} = \\text{Natural HFL} + \\text{Afflux} = 305.00 + 1.00 = '
                '\\mathbf{306.00\\text{ m}}$$</li>\n'
                "  <li>Pond Level ($PL$) = $303.00\\text{ m}$; Lacey's silt factor ($f$) = $1.0$</li>\n"
                '  <li>Regime waterway by Lacey:\n'
                '    $$P = 4.75 \\sqrt{Q} = 4.75 \\sqrt{10000} = 4.75 \\times 100 = \\mathbf{475.0\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Undersluice Sizing & Crest Level:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Undersluice capacity provided for $20\\%$ of flood discharge:\n'
                '    $$Q_{us} = 0.20 \\times Q = 0.20 \\times 10000 = 2000\\text{ m}^3/\\text{s}$$</li>\n'
                '  <li><strong>Undersluice Crest Level:</strong> Kept at average river bed level to maintain deep silt '
                'pocket:\n'
                '    $$\\text{Undersluice Crest Level} = \\text{Average River Bed Level} = \\mathbf{299.50\\text{ '
                'm}}$$</li>\n'
                '  <li>Undersluice Waterway: Provide $n_{us} = 8$ bays of width $W_{bay} = 10.0\\text{ m}$ each with '
                '$2\\text{ m}$ piers:\n'
                '    $$L_{us} = n_{us} \\times W_{bay} = 8 \\times 10.0 = \\mathbf{80.0\\text{ m}}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Barrage Bay Sizing & Crest Level:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Remaining clear waterway for main barrage:\n'
                '    $$L_{rem} = P - L_{us} = 475.0 - 80.0 = 395.0\\text{ m}$$</li>\n'
                '  <li>Provide $n_b = 40$ bays of width $W_{bay} = 10.0\\text{ m}$ each:\n'
                '    $$L_{barrage} = n_b \\times W_{bay} = 40 \\times 10.0 = \\mathbf{400.0\\text{ m}}$$</li>\n'
                '  <li><strong>Barrage Bay Crest Level:</strong> Kept $\\Delta Z = 1.20\\text{ m}$ above undersluice '
                'crest level:\n'
                '    $$\\text{Barrage Crest Level} = \\text{Undersluice Crest Level} + \\Delta Z = 299.50 + 1.20 = '
                '\\mathbf{300.70\\text{ m}}$$</li>\n'
                '  <li>Discharge capacity check at affluxed HFL ($306.00\\text{ m}$, $C_d = 1.7$):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Head and discharge on barrage crest:\n'
                '        $$H_1 = \\text{HFL}_{affluxed} - \\text{Barrage Crest Level} = 306.00 - 300.70 = 5.30\\text{ '
                'm}$$\n'
                '        $$Q_1 = C_d \\cdot L_{barrage} \\cdot H_1^{3/2} = 1.7 \\times 400 \\times (5.30)^{1.5} = '
                '8289\\text{ m}^3/\\text{s}$$</li>\n'
                '      <li>Head and discharge on undersluice crest:\n'
                '        $$H_2 = \\text{HFL}_{affluxed} - \\text{Undersluice Crest Level} = 306.00 - 299.50 = '
                '6.50\\text{ m}$$\n'
                '        $$Q_2 = C_d \\cdot L_{us} \\cdot H_2^{3/2} = 1.7 \\times 80 \\times (6.50)^{1.5} = '
                '2253\\text{ m}^3/\\text{s}$$</li>\n'
                '      <li>Total discharge capacity:\n'
                '        $$Q_{total} = Q_1 + Q_2 = 8289 + 2253 = \\mathbf{10542\\text{ m}^3/\\text{s}} > Q = '
                '10000\\text{ m}^3/\\text{s} \\quad (\\mathbf{Safe})$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>4. Summary:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Affluxed HFL = $306.00\\text{ m}$; Pond Level = $303.00\\text{ m}$</li>\n'
                '  <li>Undersluice: $8$ bays of $10\\text{ m}$, Crest Level = $299.50\\text{ m}$</li>\n'
                '  <li>Barrage: $40$ bays of $10\\text{ m}$, Crest Level = $300.70\\text{ m}$</li>\n'
                '  <li>Total Clear Waterway: $L_{total} = L_{us} + L_{barrage} = 80.0 + 400.0 = 480.0\\text{ m}$</li>\n'
                '</ul>',
    'solution_points': [ 'Calculate Lacey regime waterway P = 4.75 * sqrt(Q) = 475 m.',
                         'Determine affluxed HFL = 306.00 m and note pond level = 303.00 m.',
                         'Fix Undersluice: 8 bays of 10 m (80 m), Crest = 299.50 m (at river bed level).',
                         'Fix Barrage: 40 bays of 10 m (400 m), Crest = 300.70 m (1.2 m above undersluice).',
                         'Verify discharge capacity: 10542 cumecs > 10000 cumecs at affluxed HFL.'],
    'topic': 'Barrage Waterways & Crest Levels Design',
    'topic_id': 'dhs_barrage_waterways_crest',
    'type': 'Numerical / Design',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2022},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_vertical_drop_weir',
    'co': 'CO4',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Hydraulic Parameters & Waterway:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Discharge ($Q$) = $3150\\text{ m}^3/\\text{s}$; Bed level = $186.00\\text{ m}$; Canal '
                          'FSL = $191.00\\text{ m}$</li>\n'
                          '  <li>HFL before construction = $193.00\\text{ m}$; Assume afflux = $1.00\\text{ m}$:\n'
                          '    $$\\text{HFL}_{affluxed} = \\text{HFL}_{before} + \\text{Afflux} = 193.00 + 1.00 = '
                          '194.00\\text{ m}$$</li>\n'
                          "  <li>Lacey's regime crest length:\n"
                          '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{3150} = 4.75 \\times 56.125 = \\mathbf{267.0\\text{ '
                          'm}}$$</li>\n'
                          '  <li>Pond Level: Provide $\\Delta h_w = 1.0\\text{ m}$ driving head above canal FSL:\n'
                          '    $$\\text{Pond Level} = \\text{Canal FSL} + \\Delta h_w = 191.00 + 1.00 = '
                          '\\mathbf{192.00\\text{ m}}$$</li>\n'
                          '  <li>Weir Crest Level with falling shutters ($h_s = 1.0\\text{ m}$):\n'
                          '    $$\\text{Crest Level} = \\text{Pond Level} - h_s = 192.00 - 1.00 = '
                          '\\mathbf{191.00\\text{ m}}$$</li>\n'
                          '  <li>Weir wall geometry given: Top width $a = 3.0\\text{ m}$, Base width $b = 8.0\\text{ '
                          'm}$</li>\n'
                          '  <li>Maximum static seepage head ($H_{seep}$):\n'
                          '    $$H_{seep} = \\text{Pond Level} - \\text{Bed Level} = 192.00 - 186.00 = '
                          '\\mathbf{6.00\\text{ m}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Impervious Floor Length (Bligh's Creep Theory, $C = 12$):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Total creep length required:\n'
                          '    $$L_{creep} = C \\cdot H_{seep} = 12 \\times 6.00 = \\mathbf{72.00\\text{ m}}$$</li>\n'
                          '  <li>Cutoffs ($d_1 = 3.0\\text{ m}$, $d_2 = 4.0\\text{ m}$):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Upstream vertical creep: $L_{v1} = 2 d_1 = 2 \\times 3.0 = 6.0\\text{ m}$</li>\n'
                          '      <li>Downstream vertical creep: $L_{v2} = 2 d_2 = 2 \\times 4.0 = 8.0\\text{ m}$</li>\n'
                          '      <li>Total vertical creep: $L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 6.0 + 8.0 '
                          '= 14.0\\text{ m}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Total horizontal impervious floor length required:\n'
                          '    $$L_h = L_{creep} - L_{vertical} = 72.00 - 14.00 = \\mathbf{58.00\\text{ m}}$$</li>\n'
                          '  <li>Floor Layout:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>Upstream horizontal floor length ($L_{us}$) = $14.0\\text{ m}$; Weir wall base '
                          'width ($b$) = $8.0\\text{ m}$</li>\n'
                          '      <li>Downstream horizontal floor length ($L_{ds}$):\n'
                          '        $$L_{ds} = L_h - L_{us} - b = 58.00 - 14.00 - 8.00 = \\mathbf{36.00\\text{ '
                          'm}}$$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Downstream Floor Thicknesses:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Concrete specific gravity $G = 2.24$:\n'
                          '    $$G - 1 = 2.24 - 1 = 1.24$$</li>\n'
                          '  <li><em>At downstream toe of weir:</em>\n'
                          '    $$L_{c1} = 2 d_1 + L_{us} + b = (2 \\times 3.0) + 14.0 + 8.0 = 28.0\\text{ m}$$\n'
                          '    $$h_1 = H_{seep}\\left(1 - \\frac{L_{c1}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{28.0}{72.0}\\right) = 6.00 \\times 0.611 = 3.67\\text{ m}$$\n'
                          '    $$t_1 = \\frac{4}{3} \\frac{h_1}{G - 1} = \\frac{4}{3} \\times \\frac{3.67}{1.24} = '
                          '\\mathbf{3.95\\text{ m} \\approx 4.00\\text{ m}}$$</li>\n'
                          '  <li><em>At mid-length of d/s floor ($x_{mid} = \\frac{L_{ds}}{2} = \\frac{36.0}{2} = '
                          '18.0\\text{ m}$ from toe):</em>\n'
                          '    $$L_{c2} = L_{c1} + \\frac{L_{ds}}{2} = 28.0 + 18.0 = 46.0\\text{ m}$$\n'
                          '    $$h_2 = H_{seep}\\left(1 - \\frac{L_{c2}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{46.0}{72.0}\\right) = 6.00 \\times 0.361 = 2.17\\text{ m}$$\n'
                          '    $$t_2 = \\frac{4}{3} \\frac{h_2}{G - 1} = \\frac{4}{3} \\times \\frac{2.17}{1.24} = '
                          '\\mathbf{2.33\\text{ m} \\approx 2.35\\text{ m}}$$</li>\n'
                          '  <li><em>At downstream end (before cutoff):</em>\n'
                          '    $$L_{c3} = L_{c1} + L_{ds} = 28.0 + 36.0 = 64.0\\text{ m}$$\n'
                          '    $$h_3 = H_{seep}\\left(1 - \\frac{L_{c3}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                          '\\frac{64.0}{72.0}\\right) = 6.00 \\times 0.111 = 0.67\\text{ m}$$\n'
                          '    $$t_3 = \\frac{4}{3} \\frac{h_3}{G - 1} = \\frac{4}{3} \\times \\frac{0.67}{1.24} = '
                          '\\mathbf{0.72\\text{ m} \\to \\text{Provide nominal minimum } 1.00\\text{ m}}$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q4_b',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO4', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.4 (b) [OR]',
    'qno': 'Q.4 (b) [OR]',
    'question': 'Design a Vertical Drop Weir and impervious floor:\n'
                '\n'
                '**Determine & Design:**\n'
                "1. Crest level and impervious floor length using Bligh's Creep Theory ($C = 12$).\n"
                '2. Draw a neat cross-section sketch.\n'
                '\n'
                '**Given Weir Data:**\n'
                '- High Flood Discharge: $Q = 3{,}150\\text{ m}^3/\\text{s}$ (cumecs)\n'
                '- HFL before construction = $193.00\\text{ m}$ | River Bed Level = $186.00\\text{ m}$\n'
                "- Canal FSL = $191.00\\text{ m}$ | Bligh's Creep Coefficient: $C = 12$\n"
                "- Lacey's Silt Factor: $f = 1.0$\n"
                '- Weir Wall Dimensions: Top Width = $3.00\\text{ m}$, Bottom Width = $8.00\\text{ m}$',
    'rep_count': '3x',
    'rep_frequency': '3 of 4 Papers',
    'repeat_multiplier': '3x',
    'repeated': True,
    'solution': '<strong>1. Hydraulic Parameters & Waterway:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Discharge ($Q$) = $3150\\text{ m}^3/\\text{s}$; Bed level = $186.00\\text{ m}$; Canal FSL = '
                '$191.00\\text{ m}$</li>\n'
                '  <li>HFL before construction = $193.00\\text{ m}$; Assume afflux = $1.00\\text{ m}$:\n'
                '    $$\\text{HFL}_{affluxed} = \\text{HFL}_{before} + \\text{Afflux} = 193.00 + 1.00 = 194.00\\text{ '
                'm}$$</li>\n'
                "  <li>Lacey's regime crest length:\n"
                '    $$L = 4.75 \\sqrt{Q} = 4.75 \\sqrt{3150} = 4.75 \\times 56.125 = \\mathbf{267.0\\text{ '
                'm}}$$</li>\n'
                '  <li>Pond Level: Provide $\\Delta h_w = 1.0\\text{ m}$ driving head above canal FSL:\n'
                '    $$\\text{Pond Level} = \\text{Canal FSL} + \\Delta h_w = 191.00 + 1.00 = \\mathbf{192.00\\text{ '
                'm}}$$</li>\n'
                '  <li>Weir Crest Level with falling shutters ($h_s = 1.0\\text{ m}$):\n'
                '    $$\\text{Crest Level} = \\text{Pond Level} - h_s = 192.00 - 1.00 = \\mathbf{191.00\\text{ '
                'm}}$$</li>\n'
                '  <li>Weir wall geometry given: Top width $a = 3.0\\text{ m}$, Base width $b = 8.0\\text{ m}$</li>\n'
                '  <li>Maximum static seepage head ($H_{seep}$):\n'
                '    $$H_{seep} = \\text{Pond Level} - \\text{Bed Level} = 192.00 - 186.00 = \\mathbf{6.00\\text{ '
                'm}}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Impervious Floor Length (Bligh's Creep Theory, $C = 12$):</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Total creep length required:\n'
                '    $$L_{creep} = C \\cdot H_{seep} = 12 \\times 6.00 = \\mathbf{72.00\\text{ m}}$$</li>\n'
                '  <li>Cutoffs ($d_1 = 3.0\\text{ m}$, $d_2 = 4.0\\text{ m}$):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Upstream vertical creep: $L_{v1} = 2 d_1 = 2 \\times 3.0 = 6.0\\text{ m}$</li>\n'
                '      <li>Downstream vertical creep: $L_{v2} = 2 d_2 = 2 \\times 4.0 = 8.0\\text{ m}$</li>\n'
                '      <li>Total vertical creep: $L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 6.0 + 8.0 = '
                '14.0\\text{ m}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Total horizontal impervious floor length required:\n'
                '    $$L_h = L_{creep} - L_{vertical} = 72.00 - 14.00 = \\mathbf{58.00\\text{ m}}$$</li>\n'
                '  <li>Floor Layout:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>Upstream horizontal floor length ($L_{us}$) = $14.0\\text{ m}$; Weir wall base width ($b$) '
                '= $8.0\\text{ m}$</li>\n'
                '      <li>Downstream horizontal floor length ($L_{ds}$):\n'
                '        $$L_{ds} = L_h - L_{us} - b = 58.00 - 14.00 - 8.00 = \\mathbf{36.00\\text{ m}}$$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Downstream Floor Thicknesses:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Concrete specific gravity $G = 2.24$:\n'
                '    $$G - 1 = 2.24 - 1 = 1.24$$</li>\n'
                '  <li><em>At downstream toe of weir:</em>\n'
                '    $$L_{c1} = 2 d_1 + L_{us} + b = (2 \\times 3.0) + 14.0 + 8.0 = 28.0\\text{ m}$$\n'
                '    $$h_1 = H_{seep}\\left(1 - \\frac{L_{c1}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{28.0}{72.0}\\right) = 6.00 \\times 0.611 = 3.67\\text{ m}$$\n'
                '    $$t_1 = \\frac{4}{3} \\frac{h_1}{G - 1} = \\frac{4}{3} \\times \\frac{3.67}{1.24} = '
                '\\mathbf{3.95\\text{ m} \\approx 4.00\\text{ m}}$$</li>\n'
                '  <li><em>At mid-length of d/s floor ($x_{mid} = \\frac{L_{ds}}{2} = \\frac{36.0}{2} = 18.0\\text{ '
                'm}$ from toe):</em>\n'
                '    $$L_{c2} = L_{c1} + \\frac{L_{ds}}{2} = 28.0 + 18.0 = 46.0\\text{ m}$$\n'
                '    $$h_2 = H_{seep}\\left(1 - \\frac{L_{c2}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{46.0}{72.0}\\right) = 6.00 \\times 0.361 = 2.17\\text{ m}$$\n'
                '    $$t_2 = \\frac{4}{3} \\frac{h_2}{G - 1} = \\frac{4}{3} \\times \\frac{2.17}{1.24} = '
                '\\mathbf{2.33\\text{ m} \\approx 2.35\\text{ m}}$$</li>\n'
                '  <li><em>At downstream end (before cutoff):</em>\n'
                '    $$L_{c3} = L_{c1} + L_{ds} = 28.0 + 36.0 = 64.0\\text{ m}$$\n'
                '    $$h_3 = H_{seep}\\left(1 - \\frac{L_{c3}}{L_{creep}}\\right) = 6.00 \\times \\left(1 - '
                '\\frac{64.0}{72.0}\\right) = 6.00 \\times 0.111 = 0.67\\text{ m}$$\n'
                '    $$t_3 = \\frac{4}{3} \\frac{h_3}{G - 1} = \\frac{4}{3} \\times \\frac{0.67}{1.24} = '
                '\\mathbf{0.72\\text{ m} \\to \\text{Provide nominal minimum } 1.00\\text{ m}}$$</li>\n'
                '</ul>',
    'solution_points': [ 'Compute Lacey waterway L = 267 m, Pond Level = 192.0 m, Crest Level = 191.0 m, and seepage '
                         'head H = 6.0 m.',
                         'Determine total Bligh creep length Lcreep = 12 * 6.0 = 72 m.',
                         'Distribute floor: vertical cutoffs = 14 m, horizontal floor = 58 m (u/s floor = 14 m, weir '
                         'base = 8 m, d/s floor = 36 m).',
                         'Calculate downstream floor thicknesses: t = 4.00 m at toe, t = 2.35 m at mid-length, and t = '
                         '1.00 m at end.'],
    'topic': "Vertical Drop Weir Design via Bligh's Creep Theory",
    'topic_id': 'dhs_vertical_drop_weir',
    'type': 'Numerical / Design',
    'unit': 2,
    'unit_name': 'Diversion Headworks & Weirs/Barrages',
    'year': 2022},
  { 'bl': 'BL2',
    'cluster_id': 'dhs_canal_regulators',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Concept of Canal Regulation Works:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Canal regulation works are hydraulic control structures built across or at the '
                          'offtake of irrigation canals to control water levels, regulate discharge distribution, '
                          'prevent excessive silt entry, and safeguard channels during emergencies.</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Necessity and Functions:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Canal Head Regulator (at the Offtake of Distributary):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Discharge Control:</em> Regulates the volume of water admitted from the '
                          'parent main canal into the offtaking channel according to crop demand.</li>\n'
                          '      <li><em>Silt Exclusion:</em> High crest elevation and breast walls ensure only '
                          'silt-free surface water enters the offtaking canal.</li>\n'
                          '      <li><em>Flow Measurement:</em> Calibrated gate openings serve as a discharge '
                          'measuring flume.</li>\n'
                          '      <li><em>Canal Closure:</em> Shuts off offtake supply during canal maintenance, '
                          'breaches, or non-demand periods.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li><strong>Cross Regulator (across the Parent Canal):</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li><em>Water Level Heading:</em> Raises the parent canal water level during low flow '
                          'stages so offtaking canals can draw their full authorized supply.</li>\n'
                          '      <li><em>Discharge Routing:</em> Controls flow distribution among downstream branch '
                          'canals.</li>\n'
                          '      <li><em>Surplus Escape:</em> Works in conjunction with canal escapes to divert '
                          'surplus floodwater during heavy rains.</li>\n'
                          '      <li><em>Inspection & Crossing:</em> Often combined with road bridges to provide rural '
                          'roadway access across the canal.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2022_q5_a',
    'is_or': False,
    'marks': 4,
    'obe': {'bl': 'BL2', 'co': 'CO5', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.5 (a)',
    'qno': 'Q.5 (a)',
    'question': 'Canal Regulation Works:\n'
                '\n'
                '**Discuss in Detail:**\n'
                '1. Definition and classification of canal regulation works.\n'
                '2. Necessity, hydraulic functions, and operational differences between Cross Regulators and Head '
                'Regulators.',
    'rep_count': '1x',
    'rep_frequency': '1 of 4 Papers',
    'repeat_multiplier': '1x',
    'repeated': False,
    'solution': '<strong>1. Concept of Canal Regulation Works:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Canal regulation works are hydraulic control structures built across or at the offtake of '
                'irrigation canals to control water levels, regulate discharge distribution, prevent excessive silt '
                'entry, and safeguard channels during emergencies.</li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Necessity and Functions:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Canal Head Regulator (at the Offtake of Distributary):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Discharge Control:</em> Regulates the volume of water admitted from the parent main '
                'canal into the offtaking channel according to crop demand.</li>\n'
                '      <li><em>Silt Exclusion:</em> High crest elevation and breast walls ensure only silt-free '
                'surface water enters the offtaking canal.</li>\n'
                '      <li><em>Flow Measurement:</em> Calibrated gate openings serve as a discharge measuring '
                'flume.</li>\n'
                '      <li><em>Canal Closure:</em> Shuts off offtake supply during canal maintenance, breaches, or '
                'non-demand periods.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li><strong>Cross Regulator (across the Parent Canal):</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li><em>Water Level Heading:</em> Raises the parent canal water level during low flow stages so '
                'offtaking canals can draw their full authorized supply.</li>\n'
                '      <li><em>Discharge Routing:</em> Controls flow distribution among downstream branch '
                'canals.</li>\n'
                '      <li><em>Surplus Escape:</em> Works in conjunction with canal escapes to divert surplus '
                'floodwater during heavy rains.</li>\n'
                '      <li><em>Inspection & Crossing:</em> Often combined with road bridges to provide rural roadway '
                'access across the canal.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ 'Define canal regulation works: structures controlling flow distribution, levels, and silt.',
                         'List head regulator functions: discharge regulation into offtake, silt exclusion, discharge '
                         'measurement, closure.',
                         'List cross regulator functions: heading up parent water level for low-supply feeding, '
                         'discharge routing, surplus diversion, bridge crossing.'],
    'topic': 'Canal Regulation Works: Head & Cross Regulators',
    'topic_id': 'dhs_canal_regulators',
    'type': 'Theory',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2022},
  { 'bl': 'BL4',
    'cluster_id': 'dhs_canal_transitions_mitra_chaturvedi',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': "<strong>1. Derivation of Mitra's Hyperbolic Transition Formula:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Consider a flumed channel transitioning between normal bed width $B_n$ and flumed '
                          'throat width $B_f$ over length $L$.</li>\n'
                          '  <li>Mitra assumed that the rate of change of specific energy per unit length is constant '
                          '($\\frac{dE}{dx} = \\text{constant}$). For negligible depth variation ($y \\approx '
                          '\\text{const}$), the velocity changes at a uniform rate along the length:\n'
                          "    $$\\frac{dV}{dx} = \\text{constant} \\implies V_x = V_n + \\frac{x'}{L}(V_f - "
                          'V_n)$$</li>\n'
                          '  <li>By continuity of discharge ($Q = B_x \\cdot y \\cdot V_x = \\text{const}$), channel '
                          'width is inversely proportional to velocity:\n'
                          '    $$\\frac{1}{B_x} \\propto V_x \\implies \\frac{1}{B_x} = \\frac{1}{B_n} + '
                          "\\frac{x'}{L}\\left(\\frac{1}{B_f} - \\frac{1}{B_n}\\right)$$</li>\n"
                          "  <li>Simplifying algebraically ($x'$ from normal section; $x = L - x'$ from flumed "
                          'throat):\n'
                          "    $$\\frac{1}{B_x} = \\frac{L B_f + x'(B_n - B_f)}{B_n B_f L}$$\n"
                          "    $$\\mathbf{B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_f + x'(B_n - B_f)} = "
                          '\\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)}}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>2. Application of Mitra's Method ($B_n = 15\\text{ m}, B_f = 10\\text{ m}, L = "
                          '15\\text{ m}$):</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>With $x$ measured from the <strong>flumed section</strong> ($x = 0$ at flume throat, '
                          '$x = 15\\text{ m}$ at normal section):\n'
                          '    $$B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)} = \\frac{15 '
                          '\\times 10 \\times 15}{15 \\times 15 - x(15 - 10)} = \\frac{2250}{225 - 5x} = '
                          '\\mathbf{\\frac{450}{45 - x}}$$</li>\n'
                          '  <li>Bed widths along length using $B_x = \\frac{450}{45 - x}$:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At $x = 0\\text{ m}$ (Flume throat): $B_0 = \\frac{450}{45 - 0} = \\frac{450}{45} '
                          '= \\mathbf{10.00\\text{ m}}$</li>\n'
                          '      <li>At $x = 3.75\\text{ m}$: $B_{3.75} = \\frac{450}{45 - 3.75} = \\frac{450}{41.25} '
                          '= \\mathbf{10.91\\text{ m}}$</li>\n'
                          '      <li>At $x = 7.5\\text{ m}$ (Mid-point): $B_{7.5} = \\frac{450}{45 - 7.5} = '
                          '\\frac{450}{37.5} = \\mathbf{12.00\\text{ m}}$</li>\n'
                          '      <li>At $x = 11.25\\text{ m}$: $B_{11.25} = \\frac{450}{45 - 11.25} = '
                          '\\frac{450}{33.75} = \\mathbf{13.33\\text{ m}}$</li>\n'
                          '      <li>At $x = 15\\text{ m}$ (Normal section): $B_{15} = \\frac{450}{45 - 15} = '
                          '\\frac{450}{30} = \\mathbf{15.00\\text{ m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>3. Application of R.S. Chaturvedi's Method:</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Chaturvedi proposed a semi-cubical parabolic transition equation ($x = 0$ at flume '
                          'throat):\n'
                          '    $$B_x = B_f + (B_n - B_f) \\left[1 - \\left(1 - '
                          '\\frac{x}{L}\\right)^{3/2}\\right]$$</li>\n'
                          '  <li>Substituting given values ($B_f = 10, B_n - B_f = 15 - 10 = 5, L = 15$):\n'
                          '    $$B_x = 10 + 5 \\left[1 - \\left(1 - \\frac{x}{15}\\right)^{3/2}\\right]$$</li>\n'
                          "  <li>Bed widths by Chaturvedi's formula $B_x = B_f + (B_n - B_f)\\left[1 - (1 - "
                          'x/L)^{3/2}\\right]$:\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>At $x = 0\\text{ m}$ ($\\frac{x}{L} = 0$): $B_0 = 10 + 5[1 - (1 - 0)^{3/2}] = '
                          '\\mathbf{10.00\\text{ m}}$</li>\n'
                          '      <li>At $x = 3.75\\text{ m}$ ($\\frac{x}{L} = \\frac{3.75}{15} = 0.25$): $B_{3.75} = '
                          '10 + 5[1 - (0.75)^{1.5}] = 10 + 5[1 - 0.650] = 10 + 1.75 = \\mathbf{11.75\\text{ m}}$</li>\n'
                          '      <li>At $x = 7.5\\text{ m}$ ($\\frac{x}{L} = \\frac{7.5}{15} = 0.50$): $B_{7.5} = 10 + '
                          '5[1 - (0.50)^{1.5}] = 10 + 5[1 - 0.354] = 10 + 3.23 = \\mathbf{13.23\\text{ m}}$</li>\n'
                          '      <li>At $x = 11.25\\text{ m}$ ($\\frac{x}{L} = \\frac{11.25}{15} = 0.75$): $B_{11.25} '
                          '= 10 + 5[1 - (0.25)^{1.5}] = 10 + 5[1 - 0.125] = 10 + 4.38 = \\mathbf{14.38\\text{ '
                          'm}}$</li>\n'
                          '      <li>At $x = 15\\text{ m}$ ($\\frac{x}{L} = \\frac{15}{15} = 1.0$): $B_{15} = 10 + 5[1 '
                          '- (0)^{1.5}] = \\mathbf{15.00\\text{ m}}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>',
    'id': 'dhs_2022_q5_b',
    'is_or': False,
    'marks': 10,
    'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.5 (b)',
    'qno': 'Q.5 (b)',
    'question': "Design a Channel Transition at a Cross Drainage Work using R. S. Chaturvedi and Mitra's methods:\n"
                '\n'
                '**Tasks:**\n'
                "1. Derive Mitra's hyperbolic transition formula ($B_x = \\frac{B_1 B_2 L}{L B_1 - x(B_1 - B_2)}$).\n"
                "2. Compute channel fluming transition coordinates using Chaturvedi's and Mitra's methods.\n"
                '\n'
                '**Given Channel Dimensions:**\n'
                '- Original Bed Width ($B_1$) = $15.00\\text{ m}$\n'
                '- Flumed Bed Width ($B_2$) = $10.00\\text{ m}$\n'
                '- Length of Flume ($L$) = $15.00\\text{ m}$',
    'rep_count': '2x',
    'rep_frequency': '2 of 4 Papers',
    'repeat_multiplier': '2x',
    'repeated': True,
    'solution': "<strong>1. Derivation of Mitra's Hyperbolic Transition Formula:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Consider a flumed channel transitioning between normal bed width $B_n$ and flumed throat width '
                '$B_f$ over length $L$.</li>\n'
                '  <li>Mitra assumed that the rate of change of specific energy per unit length is constant '
                '($\\frac{dE}{dx} = \\text{constant}$). For negligible depth variation ($y \\approx \\text{const}$), '
                'the velocity changes at a uniform rate along the length:\n'
                "    $$\\frac{dV}{dx} = \\text{constant} \\implies V_x = V_n + \\frac{x'}{L}(V_f - V_n)$$</li>\n"
                '  <li>By continuity of discharge ($Q = B_x \\cdot y \\cdot V_x = \\text{const}$), channel width is '
                'inversely proportional to velocity:\n'
                '    $$\\frac{1}{B_x} \\propto V_x \\implies \\frac{1}{B_x} = \\frac{1}{B_n} + '
                "\\frac{x'}{L}\\left(\\frac{1}{B_f} - \\frac{1}{B_n}\\right)$$</li>\n"
                "  <li>Simplifying algebraically ($x'$ from normal section; $x = L - x'$ from flumed throat):\n"
                "    $$\\frac{1}{B_x} = \\frac{L B_f + x'(B_n - B_f)}{B_n B_f L}$$\n"
                "    $$\\mathbf{B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_f + x'(B_n - B_f)} = \\frac{B_n "
                '\\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)}}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>2. Application of Mitra's Method ($B_n = 15\\text{ m}, B_f = 10\\text{ m}, L = 15\\text{ "
                'm}$):</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>With $x$ measured from the <strong>flumed section</strong> ($x = 0$ at flume throat, $x = '
                '15\\text{ m}$ at normal section):\n'
                '    $$B_x = \\frac{B_n \\cdot B_f \\cdot L}{L \\cdot B_n - x(B_n - B_f)} = \\frac{15 \\times 10 '
                '\\times 15}{15 \\times 15 - x(15 - 10)} = \\frac{2250}{225 - 5x} = \\mathbf{\\frac{450}{45 - '
                'x}}$$</li>\n'
                '  <li>Bed widths along length using $B_x = \\frac{450}{45 - x}$:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At $x = 0\\text{ m}$ (Flume throat): $B_0 = \\frac{450}{45 - 0} = \\frac{450}{45} = '
                '\\mathbf{10.00\\text{ m}}$</li>\n'
                '      <li>At $x = 3.75\\text{ m}$: $B_{3.75} = \\frac{450}{45 - 3.75} = \\frac{450}{41.25} = '
                '\\mathbf{10.91\\text{ m}}$</li>\n'
                '      <li>At $x = 7.5\\text{ m}$ (Mid-point): $B_{7.5} = \\frac{450}{45 - 7.5} = \\frac{450}{37.5} = '
                '\\mathbf{12.00\\text{ m}}$</li>\n'
                '      <li>At $x = 11.25\\text{ m}$: $B_{11.25} = \\frac{450}{45 - 11.25} = \\frac{450}{33.75} = '
                '\\mathbf{13.33\\text{ m}}$</li>\n'
                '      <li>At $x = 15\\text{ m}$ (Normal section): $B_{15} = \\frac{450}{45 - 15} = \\frac{450}{30} = '
                '\\mathbf{15.00\\text{ m}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                "<strong>3. Application of R.S. Chaturvedi's Method:</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Chaturvedi proposed a semi-cubical parabolic transition equation ($x = 0$ at flume throat):\n'
                '    $$B_x = B_f + (B_n - B_f) \\left[1 - \\left(1 - \\frac{x}{L}\\right)^{3/2}\\right]$$</li>\n'
                '  <li>Substituting given values ($B_f = 10, B_n - B_f = 15 - 10 = 5, L = 15$):\n'
                '    $$B_x = 10 + 5 \\left[1 - \\left(1 - \\frac{x}{15}\\right)^{3/2}\\right]$$</li>\n'
                "  <li>Bed widths by Chaturvedi's formula $B_x = B_f + (B_n - B_f)\\left[1 - (1 - "
                'x/L)^{3/2}\\right]$:\n'
                '    <ul class="sol-sublist">\n'
                '      <li>At $x = 0\\text{ m}$ ($\\frac{x}{L} = 0$): $B_0 = 10 + 5[1 - (1 - 0)^{3/2}] = '
                '\\mathbf{10.00\\text{ m}}$</li>\n'
                '      <li>At $x = 3.75\\text{ m}$ ($\\frac{x}{L} = \\frac{3.75}{15} = 0.25$): $B_{3.75} = 10 + 5[1 - '
                '(0.75)^{1.5}] = 10 + 5[1 - 0.650] = 10 + 1.75 = \\mathbf{11.75\\text{ m}}$</li>\n'
                '      <li>At $x = 7.5\\text{ m}$ ($\\frac{x}{L} = \\frac{7.5}{15} = 0.50$): $B_{7.5} = 10 + 5[1 - '
                '(0.50)^{1.5}] = 10 + 5[1 - 0.354] = 10 + 3.23 = \\mathbf{13.23\\text{ m}}$</li>\n'
                '      <li>At $x = 11.25\\text{ m}$ ($\\frac{x}{L} = \\frac{11.25}{15} = 0.75$): $B_{11.25} = 10 + 5[1 '
                '- (0.25)^{1.5}] = 10 + 5[1 - 0.125] = 10 + 4.38 = \\mathbf{14.38\\text{ m}}$</li>\n'
                '      <li>At $x = 15\\text{ m}$ ($\\frac{x}{L} = \\frac{15}{15} = 1.0$): $B_{15} = 10 + 5[1 - '
                '(0)^{1.5}] = \\mathbf{15.00\\text{ m}}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>',
    'solution_points': [ "Derive Mitra's formula from constant specific energy gradient dV/dx = const and continuity.",
                         'Obtain Mitra equation: Bx = (Bn * Bf * L) / [L * Bf + x(Bn - Bf)].',
                         "Calculate bed widths by Mitra's method: B = 450 / (30 + x) at intervals.",
                         "Apply R.S. Chaturvedi's semi-cubical parabolic formula: Bx = Bf + (Bn - Bf)*[1 - (1 - "
                         'x/L)^1.5].',
                         'Tabulate comparative bed width coordinates demonstrating smooth convergence.'],
    'topic': "Canal Fluming & Transitions: Mitra's & Chaturvedi's Methods",
    'topic_id': 'dhs_canal_transitions_mitra_chaturvedi',
    'type': 'Numerical & Derivation',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2022},
  { 'bl': 'BL6',
    'cluster_id': 'dhs_sarda_canal_fall',
    'co': 'CO5',
    'exam_session': 'Nov.-Dec. 2022',
    'formatted_solution': '<strong>1. Selection of Type of Canal Fall:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li><strong>Selected Type:</strong> Sarda Type Fall (with Trapezoidal Crest).</li>\n'
                          '  <li><strong>Reason for Selection:</strong>\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>The drop ($H_L = 1.50\\text{ m}$) is moderate ($\\le 1.5\\text{ m}$) and '
                          'discharge ($Q = 15\\text{ m}^3/\\text{s}$) is substantial.</li>\n'
                          '      <li>Sarda falls are unflumed ($L = B$), requiring no expensive fluming '
                          'contraction/expansion transitions.</li>\n'
                          '      <li>Trapezoidal crest with vertical upstream face and $1:8$ downstream slope is '
                          'proven, economical, and hydraulically stable for drops $> 0.9\\text{ m}$.</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>2. Crest Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Crest length ($L$):\n'
                          '    $$L = B = 26.0\\text{ m}$$</li>\n'
                          '  <li>Discharge intensity:\n'
                          '    $$q = \\frac{Q}{L} = \\frac{15}{26} = 0.577\\text{ m}^3/\\text{s/m}$$</li>\n'
                          '  <li>Head over crest ($H$) using standard Sarda equation ($Q = 1.835 L H^{3/2}$):\n'
                          '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.577}{1.835}\\right)^{2/3} '
                          '= (0.3144)^{2/3} = 0.463\\text{ m} \\approx 0.46\\text{ m}$$</li>\n'
                          '  <li>Crest Level:\n'
                          '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 218.30 - 0.46 = 217.84\\text{ m}$$</li>\n'
                          '  <li>Height of crest above u/s bed ($d$):\n'
                          '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 217.84 - 216.50 = 1.34\\text{ '
                          'm}$$</li>\n'
                          '  <li>Crest Dimensions:\n'
                          '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.46 + 1.34} = 0.55 '
                          '\\sqrt{1.80} = 0.55 \\times 1.342 = 0.738\\text{ m} \\approx 0.75\\text{ m}$$\n'
                          '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.75 + \\frac{1.34}{8} = 0.75 + '
                          '0.168 = 0.918\\text{ m} \\approx 0.92\\text{ m}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          '<strong>3. Cistern Design:</strong><br>\n'
                          '<ul class="sol-list">\n'
                          '  <li>Length of Cistern ($L_c$):\n'
                          '    $$L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.5 \\times 1.8} = 5 \\sqrt{2.70} = 5 \\times '
                          '1.643 = 8.22\\text{ m} \\approx 8.25\\text{ m}$$</li>\n'
                          '  <li>Depression of cistern below d/s bed level ($x$):\n'
                          '    $$x = \\frac{1}{4}(H_L \\cdot y)^{2/3} = \\frac{1}{4}(1.5 \\times 1.8)^{2/3} = '
                          '\\frac{1}{4}(2.70)^{2/3} = 0.25 \\times 1.939 = 0.485\\text{ m} \\approx 0.50\\text{ '
                          'm}$$</li>\n'
                          '  <li>Cistern Bed Level:\n'
                          '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 215.00 - 0.50 = 214.50\\text{ '
                          'm}$$</li>\n'
                          '</ul>\n'
                          '\n'
                          "<strong>4. Impervious Floor Length (Bligh's Creep Theory, $C = 8$):</strong><br>\n"
                          '<ul class="sol-list">\n'
                          '  <li>Maximum static seepage head = Drop $H_L = 1.50\\text{ m}$</li>\n'
                          '  <li>Total creep length required:\n'
                          '    $$L_{creep} = C \\cdot H_L = 8 \\times 1.50 = 12.00\\text{ m}$$</li>\n'
                          '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.5\\text{ m}$):\n'
                          '    <ul class="sol-sublist">\n'
                          '      <li>U/S vertical creep: $L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}$</li>\n'
                          '      <li>D/S vertical creep: $L_{v2} = 2 d_2 = 2 \\times 1.5 = 3.0\\text{ m}$</li>\n'
                          '      <li>Total vertical creep: $L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2.0 + 3.0 '
                          '= 5.0\\text{ m}$</li>\n'
                          '    </ul>\n'
                          '  </li>\n'
                          '  <li>Horizontal floor length required:\n'
                          '    $$L_{floor} = L_{creep} - L_{vertical} = 12.00 - 5.00 = 7.00\\text{ m}$$</li>\n'
                          '  <li>Layout: Provide $L_{u/s} = 2.5\\text{ m}$ upstream floor and $L_c = 8.25\\text{ m}$ '
                          'cistern floor:\n'
                          '    $$L_{provided} = L_{u/s} + L_c = 2.50 + 8.25 = 10.75\\text{ m} > L_{floor} = '
                          '7.00\\text{ m} \\quad (\\text{Safe})$$</li>\n'
                          '</ul>',
    'id': 'dhs_2022_q5_c',
    'is_or': True,
    'marks': 14,
    'obe': {'bl': 'BL6', 'co': 'CO5', 'pi': '-'},
    'pi': None,
    'q_no': 'Q.5 (c) [OR]',
    'qno': 'Q.5 (c) [OR]',
    'question': 'Design the Crest, Cistern, and impervious floor for a Canal Fall:\n'
                '\n'
                '**Determine & Design:**\n'
                '1. Selection justification for Sarda Type Fall.\n'
                '2. Crest dimensions (length, top width, base width, crest level).\n'
                '3. Cistern dimensions (length, depression depth, cistern bed level).\n'
                "4. Total impervious floor length using Bligh's Creep Theory ($C = 8$).\n"
                '\n'
                '**Given Canal Data:**\n'
                '- Full Supply Discharge: $Q = 15\\text{ m}^3/\\text{s}$ (cumecs) | Drop: $H_L = 1.50\\text{ m}$\n'
                '- Full Supply Level (FSL): Upstream = $218.30\\text{ m}$, Downstream = $216.80\\text{ m}$\n'
                '- Full Supply Depth (FSD): Upstream = $1.80\\text{ m}$, Downstream = $1.80\\text{ m}$\n'
                '- Bed Width: Upstream = $26.00\\text{ m}$, Downstream = $26.00\\text{ m}$\n'
                '- Bed Level: Upstream = $216.50\\text{ m}$, Downstream = $215.00\\text{ m}$\n'
                "- Bligh's Creep Coefficient: $C = 8$",
    'rep_count': '4x',
    'rep_frequency': '4 of 4 Papers',
    'repeat_multiplier': '4x',
    'repeated': True,
    'solution': '<strong>1. Selection of Type of Canal Fall:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li><strong>Selected Type:</strong> Sarda Type Fall (with Trapezoidal Crest).</li>\n'
                '  <li><strong>Reason for Selection:</strong>\n'
                '    <ul class="sol-sublist">\n'
                '      <li>The drop ($H_L = 1.50\\text{ m}$) is moderate ($\\le 1.5\\text{ m}$) and discharge ($Q = '
                '15\\text{ m}^3/\\text{s}$) is substantial.</li>\n'
                '      <li>Sarda falls are unflumed ($L = B$), requiring no expensive fluming contraction/expansion '
                'transitions.</li>\n'
                '      <li>Trapezoidal crest with vertical upstream face and $1:8$ downstream slope is proven, '
                'economical, and hydraulically stable for drops $> 0.9\\text{ m}$.</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '</ul>\n'
                '\n'
                '<strong>2. Crest Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Crest length ($L$):\n'
                '    $$L = B = 26.0\\text{ m}$$</li>\n'
                '  <li>Discharge intensity:\n'
                '    $$q = \\frac{Q}{L} = \\frac{15}{26} = 0.577\\text{ m}^3/\\text{s/m}$$</li>\n'
                '  <li>Head over crest ($H$) using standard Sarda equation ($Q = 1.835 L H^{3/2}$):\n'
                '    $$H = \\left(\\frac{q}{1.835}\\right)^{2/3} = \\left(\\frac{0.577}{1.835}\\right)^{2/3} = '
                '(0.3144)^{2/3} = 0.463\\text{ m} \\approx 0.46\\text{ m}$$</li>\n'
                '  <li>Crest Level:\n'
                '    $$\\text{Crest Level} = \\text{U/S FSL} - H = 218.30 - 0.46 = 217.84\\text{ m}$$</li>\n'
                '  <li>Height of crest above u/s bed ($d$):\n'
                '    $$d = \\text{Crest Level} - \\text{U/S Bed Level} = 217.84 - 216.50 = 1.34\\text{ m}$$</li>\n'
                '  <li>Crest Dimensions:\n'
                '    $$\\text{Top Width } (B_t) = 0.55 \\sqrt{H + d} = 0.55 \\sqrt{0.46 + 1.34} = 0.55 \\sqrt{1.80} = '
                '0.55 \\times 1.342 = 0.738\\text{ m} \\approx 0.75\\text{ m}$$\n'
                '    $$\\text{Base Width } (B_b) = B_t + \\frac{d}{8} = 0.75 + \\frac{1.34}{8} = 0.75 + 0.168 = '
                '0.918\\text{ m} \\approx 0.92\\text{ m}$$</li>\n'
                '</ul>\n'
                '\n'
                '<strong>3. Cistern Design:</strong><br>\n'
                '<ul class="sol-list">\n'
                '  <li>Length of Cistern ($L_c$):\n'
                '    $$L_c = 5 \\sqrt{H_L \\cdot y} = 5 \\sqrt{1.5 \\times 1.8} = 5 \\sqrt{2.70} = 5 \\times 1.643 = '
                '8.22\\text{ m} \\approx 8.25\\text{ m}$$</li>\n'
                '  <li>Depression of cistern below d/s bed level ($x$):\n'
                '    $$x = \\frac{1}{4}(H_L \\cdot y)^{2/3} = \\frac{1}{4}(1.5 \\times 1.8)^{2/3} = '
                '\\frac{1}{4}(2.70)^{2/3} = 0.25 \\times 1.939 = 0.485\\text{ m} \\approx 0.50\\text{ m}$$</li>\n'
                '  <li>Cistern Bed Level:\n'
                '    $$\\text{Cistern Bed Level} = \\text{D/S Bed Level} - x = 215.00 - 0.50 = 214.50\\text{ '
                'm}$$</li>\n'
                '</ul>\n'
                '\n'
                "<strong>4. Impervious Floor Length (Bligh's Creep Theory, $C = 8$):</strong><br>\n"
                '<ul class="sol-list">\n'
                '  <li>Maximum static seepage head = Drop $H_L = 1.50\\text{ m}$</li>\n'
                '  <li>Total creep length required:\n'
                '    $$L_{creep} = C \\cdot H_L = 8 \\times 1.50 = 12.00\\text{ m}$$</li>\n'
                '  <li>Provide vertical cutoffs ($d_1 = 1.0\\text{ m}$, $d_2 = 1.5\\text{ m}$):\n'
                '    <ul class="sol-sublist">\n'
                '      <li>U/S vertical creep: $L_{v1} = 2 d_1 = 2 \\times 1.0 = 2.0\\text{ m}$</li>\n'
                '      <li>D/S vertical creep: $L_{v2} = 2 d_2 = 2 \\times 1.5 = 3.0\\text{ m}$</li>\n'
                '      <li>Total vertical creep: $L_{vertical} = L_{v1} + L_{v2} = 2(d_1 + d_2) = 2.0 + 3.0 = '
                '5.0\\text{ m}$</li>\n'
                '    </ul>\n'
                '  </li>\n'
                '  <li>Horizontal floor length required:\n'
                '    $$L_{floor} = L_{creep} - L_{vertical} = 12.00 - 5.00 = 7.00\\text{ m}$$</li>\n'
                '  <li>Layout: Provide $L_{u/s} = 2.5\\text{ m}$ upstream floor and $L_c = 8.25\\text{ m}$ cistern '
                'floor:\n'
                '    $$L_{provided} = L_{u/s} + L_c = 2.50 + 8.25 = 10.75\\text{ m} > L_{floor} = 7.00\\text{ m} '
                '\\quad (\\text{Safe})$$</li>\n'
                '</ul>',
    'solution_points': [ 'Justify Sarda type fall selection: drop = 1.5 m, unflumed economy, proven hydraulic '
                         'stability.',
                         'Determine crest length L = 26 m, q = 0.577 cumecs/m, head H = 0.46 m, and Crest Level = '
                         '217.84 m.',
                         'Size crest width: top width Bt = 0.75 m and base width Bb = 0.92 m.',
                         'Design cistern: length Lc = 8.25 m and depth x = 0.50 m (Bed RL 214.50 m).',
                         'Calculate Bligh creep length L = 8 * 1.5 = 12.0 m, requiring 7.0 m horizontal floor.',
                         'Provide 2.5 m u/s floor and 8.25 m d/s cistern floor = 10.75 m (safe against Bligh creep).'],
    'topic': 'Sarda Type Canal Fall Design',
    'topic_id': 'dhs_sarda_canal_fall',
    'type': 'Numerical / Design',
    'unit': 3,
    'unit_name': 'Canal Falls, Regulators & Transitions',
    'year': 2022}]

verified_questions = questions

__all__ = ["questions", "verified_questions"]

if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent
    out_file = out_dir / "raw_questions.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(questions)} verified raw DHS questions to {out_file}")
