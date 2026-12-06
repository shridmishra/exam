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

questions = [{'bl': 'BL2',
  'cluster_id': 'rcc_tank_types_comparison',
  'co': 'CO1',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Comparison '
                        'of Underground, Ground-Resting, and Overhead Water Tanks" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Loading Conditions and Structural '
                        'Behavior of Underground, Ground, and Overhead Tanks</span></div>\n'
                        '<div class="sol-heading">1. Comparative Summary Matrix (IS 3370):</div>\n'
                        '<div class="sol-table-wrap">\n'
                        '<table class="sol-table">\n'
                        '  <thead>\n'
                        '    <tr>\n'
                        '      <th>Tank Type</th>\n'
                        '      <th>Applied Loads</th>\n'
                        '      <th>Critical Design Cases</th>\n'
                        '      <th>Structural Behavior</th>\n'
                        '    </tr>\n'
                        '  </thead>\n'
                        '  <tbody>\n'
                        '    <tr>\n'
                        '      <td><strong>Underground Tanks</strong><br><span class="text-xs '
                        'text-muted-foreground">(Subsurface)</span></td>\n'
                        '      <td>&bull; External earth pressure ($p_e = K_a \\gamma_s h$)<br>&bull; Surcharge load '
                        '($K_a q$)<br>&bull; Internal water pressure ($p_w = \\gamma_w h$)<br>&bull; Groundwater '
                        'uplift ($p_u = \\gamma_w h_w$)</td>\n'
                        '      <td>&bull; <strong>Case A (Tank Full, No Soil):</strong> Max bursting hoop/outward '
                        'bending<br>&bull; <strong>Case B (Tank Empty, Full Backfill):</strong> Max inward bending '
                        '&amp; buoyant uplift</td>\n'
                        '      <td>Walls span vertically as propped cantilevers (fixed at base, propped at roof) or '
                        'horizontally as continuous closed rectangular frames.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Ground Tanks</strong><br><span class="text-xs '
                        'text-muted-foreground">(Resting on Ground)</span></td>\n'
                        '      <td>&bull; Internal hydrostatic pressure ($p = \\gamma_w h$)<br>&bull; Uniform soil '
                        'reaction ($q = \\frac{W_{total}}{A}$)</td>\n'
                        '      <td>&bull; <strong>Tank Full Condition</strong> governs design entirely; subsoil offers '
                        'vertical bearing support without lateral passive restraint.</td>\n'
                        '      <td>Circular walls carry pure hoop tension with flexible base; vertical cantilever '
                        'bending develops near rigid or pinned base joints.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Overhead Tanks</strong><br><span class="text-xs '
                        'text-muted-foreground">(Elevated on Staging)</span></td>\n'
                        '      <td>&bull; Hydrostatic + self-weight<br>&bull; Lateral wind force (IS 875 Pt '
                        '3)<br>&bull; Dynamic seismic shear (IS 1893 Pt 2)</td>\n'
                        '      <td>&bull; <strong>Tank Full + Wind/Seismic:</strong> Max column axial compression '
                        '&amp; shear<br>&bull; <strong>Tank Empty + Overturning:</strong> Max windward column tension '
                        '&amp; uplift</td>\n'
                        '      <td>Container acts as membrane shell (domes/cones); staging (columns + braces or shaft) '
                        'acts as vertical cantilever space frame.</td>\n'
                        '    </tr>\n'
                        '  </tbody>\n'
                        '</table>\n'
                        '</div>\n'
                        '<div class="sol-heading">2. Detailed Engineering Distinctions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Underground Water '
                        'Tanks:</strong><br>&bull; <strong>Applied Loads:</strong> External active earth pressure '
                        '($p_e = K_a \\gamma_s h$), surface surcharge, internal hydrostatic pressure ($p_w = \\gamma_w '
                        'h$), and hydrostatic groundwater uplift on the base raft ($p_u = \\gamma_w h_w$).<br>&bull; '
                        '<strong>Critical Design Cases:</strong> Tank full with no outside earth (max outward '
                        'bending/tension) and tank empty with saturated backfill up to ground level (max inward '
                        'bending and floatation uplift).<br>&bull; <strong>Structural Behavior:</strong> Walls act as '
                        'continuous horizontal frames (if $L/B \\le 2$) or vertical cantilevers/propped cantilevers '
                        '(if $L/B > 2$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Ground-Resting Water '
                        'Tanks:</strong><br>&bull; <strong>Applied Loads:</strong> Internal radial hydrostatic '
                        'pressure ($p = \\gamma_w h$) and uniform base soil bearing pressure ($q = '
                        'W_{total}/A$).<br>&bull; <strong>Critical Design Cases:</strong> Only the tank-full state '
                        'governs wall design.<br>&bull; <strong>Structural Behavior:</strong> Pure hoop tension in '
                        'circular flexible-base walls, or combined hoop tension + vertical cantilever bending near '
                        'fixed base joints.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Overhead Water Tanks:</strong><br>&bull; '
                        '<strong>Applied Loads:</strong> Gravity water + concrete weights plus severe environmental '
                        'lateral wind/earthquake loads.<br>&bull; <strong>Critical Design Cases:</strong> Full + '
                        'lateral seismic/wind for maximum column thrust; empty + lateral wind for overturning '
                        'uplift.<br>&bull; <strong>Structural Behavior:</strong> Upper container resists water via '
                        'shell membrane action, while staging columns + horizontal braces transfer loads to the '
                        'foundation.</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Municipal elevated Intze tanks '
                        'balance outward dome thrust against inward conical thrust on staging, whereas underground '
                        'sump tanks resist continuous groundwater uplift.</div>',
  'id': 'rcc_2025_q1_a',
  'is_or': False,
  'marks': 3,
  'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.1 (a)',
  'qno': 'Q.1 (a)',
  'question': 'Differentiate between underground tanks, ground tanks, and overhead tanks based on loading and '
              'structural behavior.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Comparison of '
              'Underground, Ground-Resting, and Overhead Water Tanks" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Loading Conditions and Structural Behavior of Underground, Ground, '
              'and Overhead Tanks</span></div>\n'
              '<div class="sol-heading">1. Comparative Summary Matrix (IS 3370):</div>\n'
              '<div class="sol-table-wrap">\n'
              '<table class="sol-table">\n'
              '  <thead>\n'
              '    <tr>\n'
              '      <th>Tank Type</th>\n'
              '      <th>Applied Loads</th>\n'
              '      <th>Critical Design Cases</th>\n'
              '      <th>Structural Behavior</th>\n'
              '    </tr>\n'
              '  </thead>\n'
              '  <tbody>\n'
              '    <tr>\n'
              '      <td><strong>Underground Tanks</strong><br><span class="text-xs '
              'text-muted-foreground">(Subsurface)</span></td>\n'
              '      <td>&bull; External earth pressure ($p_e = K_a \\gamma_s h$)<br>&bull; Surcharge load ($K_a '
              'q$)<br>&bull; Internal water pressure ($p_w = \\gamma_w h$)<br>&bull; Groundwater uplift ($p_u = '
              '\\gamma_w h_w$)</td>\n'
              '      <td>&bull; <strong>Case A (Tank Full, No Soil):</strong> Max bursting hoop/outward '
              'bending<br>&bull; <strong>Case B (Tank Empty, Full Backfill):</strong> Max inward bending &amp; buoyant '
              'uplift</td>\n'
              '      <td>Walls span vertically as propped cantilevers (fixed at base, propped at roof) or horizontally '
              'as continuous closed rectangular frames.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Ground Tanks</strong><br><span class="text-xs text-muted-foreground">(Resting on '
              'Ground)</span></td>\n'
              '      <td>&bull; Internal hydrostatic pressure ($p = \\gamma_w h$)<br>&bull; Uniform soil reaction ($q '
              '= \\frac{W_{total}}{A}$)</td>\n'
              '      <td>&bull; <strong>Tank Full Condition</strong> governs design entirely; subsoil offers vertical '
              'bearing support without lateral passive restraint.</td>\n'
              '      <td>Circular walls carry pure hoop tension with flexible base; vertical cantilever bending '
              'develops near rigid or pinned base joints.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Overhead Tanks</strong><br><span class="text-xs text-muted-foreground">(Elevated on '
              'Staging)</span></td>\n'
              '      <td>&bull; Hydrostatic + self-weight<br>&bull; Lateral wind force (IS 875 Pt 3)<br>&bull; Dynamic '
              'seismic shear (IS 1893 Pt 2)</td>\n'
              '      <td>&bull; <strong>Tank Full + Wind/Seismic:</strong> Max column axial compression &amp; '
              'shear<br>&bull; <strong>Tank Empty + Overturning:</strong> Max windward column tension &amp; '
              'uplift</td>\n'
              '      <td>Container acts as membrane shell (domes/cones); staging (columns + braces or shaft) acts as '
              'vertical cantilever space frame.</td>\n'
              '    </tr>\n'
              '  </tbody>\n'
              '</table>\n'
              '</div>\n'
              '<div class="sol-heading">2. Detailed Engineering Distinctions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Underground Water Tanks:</strong><br>&bull; '
              '<strong>Applied Loads:</strong> External active earth pressure ($p_e = K_a \\gamma_s h$), surface '
              'surcharge, internal hydrostatic pressure ($p_w = \\gamma_w h$), and hydrostatic groundwater uplift on '
              'the base raft ($p_u = \\gamma_w h_w$).<br>&bull; <strong>Critical Design Cases:</strong> Tank full with '
              'no outside earth (max outward bending/tension) and tank empty with saturated backfill up to ground '
              'level (max inward bending and floatation uplift).<br>&bull; <strong>Structural Behavior:</strong> Walls '
              'act as continuous horizontal frames (if $L/B \\le 2$) or vertical cantilevers/propped cantilevers (if '
              '$L/B > 2$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Ground-Resting Water Tanks:</strong><br>&bull; '
              '<strong>Applied Loads:</strong> Internal radial hydrostatic pressure ($p = \\gamma_w h$) and uniform '
              'base soil bearing pressure ($q = W_{total}/A$).<br>&bull; <strong>Critical Design Cases:</strong> Only '
              'the tank-full state governs wall design.<br>&bull; <strong>Structural Behavior:</strong> Pure hoop '
              'tension in circular flexible-base walls, or combined hoop tension + vertical cantilever bending near '
              'fixed base joints.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Overhead Water Tanks:</strong><br>&bull; '
              '<strong>Applied Loads:</strong> Gravity water + concrete weights plus severe environmental lateral '
              'wind/earthquake loads.<br>&bull; <strong>Critical Design Cases:</strong> Full + lateral seismic/wind '
              'for maximum column thrust; empty + lateral wind for overturning uplift.<br>&bull; <strong>Structural '
              'Behavior:</strong> Upper container resists water via shell membrane action, while staging columns + '
              'horizontal braces transfer loads to the foundation.</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Municipal elevated Intze tanks balance '
              'outward dome thrust against inward conical thrust on staging, whereas underground sump tanks resist '
              'continuous groundwater uplift.</div>',
  'topic': 'Classification & Structural Behavior of Water Tanks',
  'topic_id': 'rcc_tank_types_comparison',
  'type': 'Theory',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_underground_rectangular_tank',
  'co': 'CO1',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" '
                        'alt="Underground Rectangular Water Tank Pressure Cases and Corner Haunch Detailing" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
                        'Underground Rectangular Water Tank — Loading Cases (A & B) and Corner Haunch '
                        'Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/rect_tank_strips_book.png" alt="Rectangular Tank Horizontal Frame and '
                        'Bottom Cantilever Action" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Horizontal Continuous Frame (H - h) & Bottom Cantilever '
                        '(h = H/4 or 1 m)</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/rect_eccentric_tension_book.png" alt="Wall Section Under Combined '
                        'Bending Moment and Direct Tension" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Eccentricity of Tensile Force (e = M/T) About Centroid of '
                        'Compression Zone</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Design Data &amp; Framing Proportions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Tank Dimensions:</strong> Length $L = '
                        '5.0\\text{ m}$, Width $B = 3.0\\text{ m}$, Total Wall Height $H = 3.5\\text{ m}$, Freeboard '
                        '$FB = 0.3\\text{ m} \\implies$ Water depth $h_w = 3.5 - 0.3 = 3.2\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370):</strong> M30 concrete '
                        '($\\sigma_{cbc} = 10.0\\text{ N/mm}^2$, $\\sigma_{cbt} = 2.0\\text{ N/mm}^2$, $\\sigma_{ct} = '
                        '1.5\\text{ N/mm}^2$, modular ratio $m = 9.33$) and Fe 500 steel ($\\sigma_{st} = 130\\text{ '
                        'N/mm}^2$ on water-retaining faces).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Backfill Soil Parameters (Assumed Dry '
                        'Granular Soil):</strong> $\\gamma_s = 18\\text{ kN/m}^3$, $\\phi = 30^\\circ \\implies$ '
                        'Rankine active coefficient $K_a = \\frac{1 - \\sin 30^\\circ}{1 + \\sin 30^\\circ} = '
                        '\\frac{1}{3}$.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Framing Ratio &amp; Strip '
                        'Partition:</strong> Aspect ratio $\\frac{L}{B} = \\frac{5.0}{3.0} = 1.67 < 2.0 \\implies$ '
                        'Upper height $(H - h) = 3.5 - 1.0 = 2.5\\text{ m}$ bends horizontally as a continuous closed '
                        'rectangular frame, while bottom height $h = \\max(H/4, 1.0\\text{ m}) = 1.0\\text{ m}$ bends '
                        'vertically as a cantilever fixed at base.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Critical Loading Cases &amp; Moment Distribution:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Earth Outside — '
                        'Governs Outer Face &amp; Frame):</strong><br>&bull; Horizontal pressure at level $D$ ($h = '
                        '1.0\\text{ m}$ above base): $p = \\gamma_w (H - h) = 10 \\times 2.5 = 25.0\\text{ '
                        'kN/m}^2$.<br>&bull; Fixed End Moments: $M_F(AB) = \\frac{p L^2}{12} = \\frac{25 \\times '
                        '5^2}{12} = 52.08\\text{ kN}\\cdot\\text{m/m}$, $M_F(BC) = \\frac{p B^2}{12} = \\frac{25 '
                        '\\times 3^2}{12} = 18.75\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; By Moment Distribution ($DF '
                        '= 0.375 : 0.625$): Corner Moment $M_{corner} = \\frac{p(L^2 + B^2)}{24} \\approx 39.58\\text{ '
                        'kN}\\cdot\\text{m/m}$ (tension on inner water face).<br>&bull; Mid-span Positive Moment (Long '
                        'Wall): $M_{mid, L} = \\frac{p L^2}{8} - M_{corner} = 78.13 - 39.58 = 38.55\\text{ '
                        'kN}\\cdot\\text{m/m}$ (tension on outer face).<br>&bull; Direct Pulls: $P_L = p \\frac{B}{2} '
                        '= 25 \\times 1.5 = 37.5\\text{ kN/m}$; $P_B = p \\frac{L}{2} = 25 \\times 2.5 = 62.5\\text{ '
                        'kN/m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Backfill '
                        'Outside):</strong><br>&bull; At $y = 2.5\\text{ m}$: $p_e = K_a \\gamma_s y = '
                        '\\frac{1}{3}(18)(2.5) = 15.0\\text{ kN/m}^2 < 25.0\\text{ kN/m}^2$. At base ($H = 3.5\\text{ '
                        'm}$): $p_{e, max} = 21.0\\text{ kN/m}^2$.<br>&bull; Base cantilever inward moment (bottom '
                        '$1.0\\text{ m}$): $M_{cant, B} = 15.0(1.0)(0.5) + \\frac{1}{2}(6.0)(1.0)(0.333) = 8.50\\text{ '
                        'kN}\\cdot\\text{m/m}$. Case A ($39.58\\text{ kN}\\cdot\\text{m/m}$) governs!</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Wall Thickness (Crack-Free Interaction Check) &amp; '
                        'Steel Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness Check '
                        "($\\frac{\\sigma_{cbt}'}{\\sigma_{cbt}} + \\frac{\\sigma_{ct}'}{\\sigma_{ct}} \\le "
                        '1$):</strong><br>&bull; Adopt uniform thickness <strong>$T = 380\\text{ mm}$</strong> ($d = '
                        "340\\text{ mm}$, $d' = 40\\text{ mm} \\implies x = \\frac{T}{2} - d' = 150\\text{ "
                        "mm}$).<br>&bull; Bending tensile stress: $\\sigma_{cbt}' = \\frac{M_{corner} \\times 6}{1000 "
                        'T^2} = \\frac{39.58 \\times 10^6 \\times 6}{1000 \\times 380^2} = 1.645\\text{ '
                        "N/mm}^2$.<br>&bull; Direct tensile stress: $\\sigma_{ct}' = \\frac{P_B}{1000 T} = "
                        '\\frac{62500}{1000 \\times 380} = 0.164\\text{ N/mm}^2$.<br>&bull; Combined check '
                        '($\\sigma_{cbt} = 2.0\\text{ N/mm}^2, \\sigma_{ct} = 1.5\\text{ N/mm}^2$ for M30):\n'
                        '    $$\\frac{1.645}{2.0} + \\frac{0.164}{1.5} = 0.823 + 0.109 = 0.932 \\le 1.0 \\quad '
                        '\\text{[Safe &amp; Uncracked]}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Design Constants (WSM):</strong> $k = '
                        '\\frac{m \\sigma_{cbc}}{m \\sigma_{cbc} + \\sigma_{st}} = \\frac{93.3}{93.3 + 130} = 0.418$, '
                        '$j = 1 - \\frac{k}{3} = 0.861$, $Q = \\frac{1}{2} \\sigma_{cbc} k j = 1.80\\text{ '
                        'N/mm}^2$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Corner Steel by Eccentricity Method (Inner '
                        'Face, $T = 380\\text{ mm}, d = 340\\text{ mm}, x = 150\\text{ mm}$):</strong><br>&bull; '
                        'Eccentricity $e = \\frac{M_{corner}}{P_B} = \\frac{39.58}{62.5} = 0.633\\text{ m}$; net '
                        'moment $M_{net} = M_{corner} - P_B x = 39.58 - 62.5(0.15) = 30.21\\text{ '
                        'kN}\\cdot\\text{m/m}$.\n'
                        '    $$A_{st, corner} = \\frac{M_{net}}{\\sigma_{st} j d} + \\frac{P_B}{\\sigma_{st}} = '
                        '\\frac{30.21 \\times 10^6}{130 \\times 0.861 \\times 340} + \\frac{62.5 \\times 10^3}{130} = '
                        '794 + 481 = 1275\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm dia horizontal bars @ 150 mm c/c</strong> ($1340\\text{ '
                        'mm}^2/\\text{m}$) with $150 \\times 150\\text{ mm}$ corner haunches.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Mid-Span Long Wall Steel (Outer Face, '
                        '$M_{mid, L} = 38.55\\text{ kN}\\cdot\\text{m/m}, P_L = 37.5\\text{ kN/m}$):</strong>\n'
                        '    $$A_{st, mid} = \\frac{38.55 \\times 10^6 - 37.5 \\times 10^3(150)}{130 \\times 0.861 '
                        '\\times 340} + \\frac{37.5 \\times 10^3}{130} = 865 + 288 = 1153\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm dia horizontal bars @ 160 mm c/c</strong> ($1257\\text{ '
                        'mm}^2/\\text{m}$) on outer face.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Vertical Cantilever '
                        '&amp; Minimum Distribution Steel:</strong><br>&bull; Base cantilever moment (bottom $h = '
                        '1.0\\text{ m}$): $M_{cant} = 8.50\\text{ kN}\\cdot\\text{m/m}$ (Case B) vs $1.67\\text{ '
                        'kN}\\cdot\\text{m/m}$ (Case A).<br>&bull; Minimum vertical steel ($0.24\\%$ for Fe 500): '
                        '$A_{st, min} = 0.0024 \\times 1000 \\times 380 = 912\\text{ mm}^2/\\text{m}$ ($456\\text{ '
                        'mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final Answer:</strong> Wall thickness '
                        '<strong>$380\\text{ mm}$</strong> (with $150 \\times 150\\text{ mm}$ corner haunches); '
                        'Horizontal steel <strong>16 mm @ 150 mm c/c</strong> (corners) &amp; <strong>16 mm @ 160 mm '
                        'c/c</strong> (mid-span); Vertical bars <strong>12 mm @ 220 mm c/c</strong> ($514\\text{ '
                        'mm}^2/\\text{m}$ each face) with PVC waterstop. [Safe &amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Subtracting $T x$ ($x = T/2 - '
                        "d'$) accounts for direct tension acting at the wall centerline while taking moments about the "
                        'centroid of the compression zone ($d - n/3 = j d$).</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Underground '
              'Rectangular Water Tank Pressure Cases and Corner Haunch Detailing" class="sol-diagram-img" '
              'loading="lazy" /><span class="sol-diagram-caption">Figure: Underground Rectangular Water Tank — Loading '
              'Cases (A & B) and Corner Haunch Reinforcement</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/rect_tank_strips_book.png" alt="Rectangular Tank Horizontal Frame and Bottom '
              'Cantilever Action" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Horizontal Continuous Frame (H - h) & Bottom Cantilever (h = H/4 or 1 m)</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/book/rect_eccentric_tension_book.png" alt="Wall Section '
              'Under Combined Bending Moment and Direct Tension" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Eccentricity of Tensile Force (e = M/T) About Centroid of '
              'Compression Zone</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Design Data &amp; Framing Proportions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Tank Dimensions:</strong> Length $L = 5.0\\text{ '
              'm}$, Width $B = 3.0\\text{ m}$, Total Wall Height $H = 3.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m} '
              '\\implies$ Water depth $h_w = 3.5 - 0.3 = 3.2\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370):</strong> M30 concrete '
              '($\\sigma_{cbc} = 10.0\\text{ N/mm}^2$, $\\sigma_{cbt} = 2.0\\text{ N/mm}^2$, $\\sigma_{ct} = '
              '1.5\\text{ N/mm}^2$, modular ratio $m = 9.33$) and Fe 500 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on '
              'water-retaining faces).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Backfill Soil Parameters (Assumed Dry Granular '
              'Soil):</strong> $\\gamma_s = 18\\text{ kN/m}^3$, $\\phi = 30^\\circ \\implies$ Rankine active '
              'coefficient $K_a = \\frac{1 - \\sin 30^\\circ}{1 + \\sin 30^\\circ} = \\frac{1}{3}$.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Framing Ratio &amp; Strip Partition:</strong> Aspect '
              'ratio $\\frac{L}{B} = \\frac{5.0}{3.0} = 1.67 < 2.0 \\implies$ Upper height $(H - h) = 3.5 - 1.0 = '
              '2.5\\text{ m}$ bends horizontally as a continuous closed rectangular frame, while bottom height $h = '
              '\\max(H/4, 1.0\\text{ m}) = 1.0\\text{ m}$ bends vertically as a cantilever fixed at base.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Critical Loading Cases &amp; Moment Distribution:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Earth Outside — Governs Outer '
              'Face &amp; Frame):</strong><br>&bull; Horizontal pressure at level $D$ ($h = 1.0\\text{ m}$ above '
              'base): $p = \\gamma_w (H - h) = 10 \\times 2.5 = 25.0\\text{ kN/m}^2$.<br>&bull; Fixed End Moments: '
              '$M_F(AB) = \\frac{p L^2}{12} = \\frac{25 \\times 5^2}{12} = 52.08\\text{ kN}\\cdot\\text{m/m}$, '
              '$M_F(BC) = \\frac{p B^2}{12} = \\frac{25 \\times 3^2}{12} = 18.75\\text{ '
              'kN}\\cdot\\text{m/m}$.<br>&bull; By Moment Distribution ($DF = 0.375 : 0.625$): Corner Moment '
              '$M_{corner} = \\frac{p(L^2 + B^2)}{24} \\approx 39.58\\text{ kN}\\cdot\\text{m/m}$ (tension on inner '
              'water face).<br>&bull; Mid-span Positive Moment (Long Wall): $M_{mid, L} = \\frac{p L^2}{8} - '
              'M_{corner} = 78.13 - 39.58 = 38.55\\text{ kN}\\cdot\\text{m/m}$ (tension on outer face).<br>&bull; '
              'Direct Pulls: $P_L = p \\frac{B}{2} = 25 \\times 1.5 = 37.5\\text{ kN/m}$; $P_B = p \\frac{L}{2} = 25 '
              '\\times 2.5 = 62.5\\text{ kN/m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Backfill '
              'Outside):</strong><br>&bull; At $y = 2.5\\text{ m}$: $p_e = K_a \\gamma_s y = \\frac{1}{3}(18)(2.5) = '
              '15.0\\text{ kN/m}^2 < 25.0\\text{ kN/m}^2$. At base ($H = 3.5\\text{ m}$): $p_{e, max} = 21.0\\text{ '
              'kN/m}^2$.<br>&bull; Base cantilever inward moment (bottom $1.0\\text{ m}$): $M_{cant, B} = '
              '15.0(1.0)(0.5) + \\frac{1}{2}(6.0)(1.0)(0.333) = 8.50\\text{ kN}\\cdot\\text{m/m}$. Case A '
              '($39.58\\text{ kN}\\cdot\\text{m/m}$) governs!</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Wall Thickness (Crack-Free Interaction Check) &amp; Steel '
              'Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness Check '
              "($\\frac{\\sigma_{cbt}'}{\\sigma_{cbt}} + \\frac{\\sigma_{ct}'}{\\sigma_{ct}} \\le "
              '1$):</strong><br>&bull; Adopt uniform thickness <strong>$T = 380\\text{ mm}$</strong> ($d = 340\\text{ '
              "mm}$, $d' = 40\\text{ mm} \\implies x = \\frac{T}{2} - d' = 150\\text{ mm}$).<br>&bull; Bending tensile "
              "stress: $\\sigma_{cbt}' = \\frac{M_{corner} \\times 6}{1000 T^2} = \\frac{39.58 \\times 10^6 \\times "
              "6}{1000 \\times 380^2} = 1.645\\text{ N/mm}^2$.<br>&bull; Direct tensile stress: $\\sigma_{ct}' = "
              '\\frac{P_B}{1000 T} = \\frac{62500}{1000 \\times 380} = 0.164\\text{ N/mm}^2$.<br>&bull; Combined check '
              '($\\sigma_{cbt} = 2.0\\text{ N/mm}^2, \\sigma_{ct} = 1.5\\text{ N/mm}^2$ for M30):\n'
              '    $$\\frac{1.645}{2.0} + \\frac{0.164}{1.5} = 0.823 + 0.109 = 0.932 \\le 1.0 \\quad \\text{[Safe '
              '&amp; Uncracked]}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Design Constants (WSM):</strong> $k = \\frac{m '
              '\\sigma_{cbc}}{m \\sigma_{cbc} + \\sigma_{st}} = \\frac{93.3}{93.3 + 130} = 0.418$, $j = 1 - '
              '\\frac{k}{3} = 0.861$, $Q = \\frac{1}{2} \\sigma_{cbc} k j = 1.80\\text{ N/mm}^2$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Corner Steel by Eccentricity Method (Inner Face, $T '
              '= 380\\text{ mm}, d = 340\\text{ mm}, x = 150\\text{ mm}$):</strong><br>&bull; Eccentricity $e = '
              '\\frac{M_{corner}}{P_B} = \\frac{39.58}{62.5} = 0.633\\text{ m}$; net moment $M_{net} = M_{corner} - '
              'P_B x = 39.58 - 62.5(0.15) = 30.21\\text{ kN}\\cdot\\text{m/m}$.\n'
              '    $$A_{st, corner} = \\frac{M_{net}}{\\sigma_{st} j d} + \\frac{P_B}{\\sigma_{st}} = \\frac{30.21 '
              '\\times 10^6}{130 \\times 0.861 \\times 340} + \\frac{62.5 \\times 10^3}{130} = 794 + 481 = 1275\\text{ '
              'mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm dia horizontal bars @ 150 mm c/c</strong> ($1340\\text{ mm}^2/\\text{m}$) '
              'with $150 \\times 150\\text{ mm}$ corner haunches.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Mid-Span Long Wall Steel (Outer Face, $M_{mid, L} = '
              '38.55\\text{ kN}\\cdot\\text{m/m}, P_L = 37.5\\text{ kN/m}$):</strong>\n'
              '    $$A_{st, mid} = \\frac{38.55 \\times 10^6 - 37.5 \\times 10^3(150)}{130 \\times 0.861 \\times 340} '
              '+ \\frac{37.5 \\times 10^3}{130} = 865 + 288 = 1153\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm dia horizontal bars @ 160 mm c/c</strong> ($1257\\text{ mm}^2/\\text{m}$) on '
              'outer face.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Vertical Cantilever &amp; '
              'Minimum Distribution Steel:</strong><br>&bull; Base cantilever moment (bottom $h = 1.0\\text{ m}$): '
              '$M_{cant} = 8.50\\text{ kN}\\cdot\\text{m/m}$ (Case B) vs $1.67\\text{ kN}\\cdot\\text{m/m}$ (Case '
              'A).<br>&bull; Minimum vertical steel ($0.24\\%$ for Fe 500): $A_{st, min} = 0.0024 \\times 1000 \\times '
              '380 = 912\\text{ mm}^2/\\text{m}$ ($456\\text{ mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final '
              'Answer:</strong> Wall thickness <strong>$380\\text{ mm}$</strong> (with $150 \\times 150\\text{ mm}$ '
              'corner haunches); Horizontal steel <strong>16 mm @ 150 mm c/c</strong> (corners) &amp; <strong>16 mm @ '
              '160 mm c/c</strong> (mid-span); Vertical bars <strong>12 mm @ 220 mm c/c</strong> ($514\\text{ '
              'mm}^2/\\text{m}$ each face) with PVC waterstop. [Safe &amp; Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Subtracting $T x$ ($x = T/2 - d\'$) '
              'accounts for direct tension acting at the wall centerline while taking moments about the centroid of '
              'the compression zone ($d - n/3 = j d$).</div>',
  'topic': 'Underground Rectangular Water Tank Design',
  'topic_id': 'rcc_underground_rectangular_tank',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_circular_tank_fixed_base',
  'co': 'CO1',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Circular Cylindrical Tank Fixed at Base Action and Reinforcement" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Circular '
                        'Tank with Rigid / Fixed Base — Hoop Tension, Vertical Moment & Joint Detail</span></div>\n'
                        '<div class="sol-heading">1. Step-by-Step Design Procedure (IS 3370 Part IV):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Geometry &amp; Dimension '
                        'Parameter ($H^2 / Dt$):</strong><br>&bull; Determine tank diameter $D$ and water depth $H$ '
                        'from required capacity $V = \\frac{\\pi}{4} D^2 H$ (adding $0.2\\text{–}0.3\\text{ m}$ '
                        'freeboard).<br>&bull; Assume trial wall thickness $t \\approx 30H + 50\\text{ mm}$ (minimum '
                        '$150\\text{ mm}$) and compute dimensionless parameter $\\frac{H^2}{D \\cdot t}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Internal Forces from Shell Tables '
                        '(IS 3370 Part IV Tables 9 &amp; 10):</strong><br>&bull; Rigid clamping at base prevents '
                        'radial expansion ($w=0$) and rotation ($\\theta=0$), splitting hydrostatic load between '
                        'circumferential rings and vertical cantilevers.<br>&bull; Compute hoop tension at depth $y$: '
                        '$T(y) = C_T \\cdot \\gamma_w H R$ (peaks around $0.5H\\text{–}0.6H$ from top; zero at rigid '
                        'base).<br>&bull; Compute vertical cantilever bending moment at base: $M_{base} = C_M \\cdot '
                        '\\gamma_w H^3$ (max hogging at wall-base junction).<br>&bull; Compute base shear: $V_{base} = '
                        'C_V \\cdot \\gamma_w H^2$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Hoop Reinforcement &amp; '
                        'Uncracked Concrete Check:</strong><br>&bull; Required hoop steel per metre: $A_{st, hoop} = '
                        '\\frac{T_{max}}{\\sigma_{st}}$ (where $\\sigma_{st} = 130\\text{ N/mm}^2$ for HYSD bars per '
                        'IS 3370).<br>&bull; Check composite uncracked tensile stress: $\\sigma_{ct} = '
                        '\\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, perm}$.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Step 4 — Vertical '
                        'Cantilever Steel &amp; Base Slab Joint Detailing:</strong><br>&bull; Vertical steel at base '
                        '(on liquid face): $A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} j d}$, anchored into the base '
                        'slab with full development length ($45\\phi$).<br>&bull; Provide minimum '
                        'temperature/shrinkage steel ($0.24\\%\\text{–}0.30\\%$), $35\\text{–}45\\text{ mm}$ clear '
                        'cover, and a continuous PVC waterstop at the wall-raft construction joint. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Unlike a sliding flexible base '
                        'where hoop tension peaks at the bottom ($\\gamma_w H R$), a fixed base shifts peak hoop '
                        'tension upward to ~$0.6H$ and induces negative bending at the base.</div>',
  'id': 'rcc_2025_q1_c',
  'is_or': True,
  'marks': 3,
  'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.1 (c) [OR]',
  'qno': 'Q.1 (c) [OR]',
  'question': 'Outline the design steps for a circular cylindrical tank resting on ground with rigid/fixed base '
              'conditions.',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Circular '
              'Cylindrical Tank Fixed at Base Action and Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Tank with Rigid / Fixed Base — Hoop Tension, Vertical '
              'Moment & Joint Detail</span></div>\n'
              '<div class="sol-heading">1. Step-by-Step Design Procedure (IS 3370 Part IV):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Geometry &amp; Dimension Parameter ($H^2 / '
              'Dt$):</strong><br>&bull; Determine tank diameter $D$ and water depth $H$ from required capacity $V = '
              '\\frac{\\pi}{4} D^2 H$ (adding $0.2\\text{–}0.3\\text{ m}$ freeboard).<br>&bull; Assume trial wall '
              'thickness $t \\approx 30H + 50\\text{ mm}$ (minimum $150\\text{ mm}$) and compute dimensionless '
              'parameter $\\frac{H^2}{D \\cdot t}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Internal Forces from Shell Tables (IS 3370 '
              'Part IV Tables 9 &amp; 10):</strong><br>&bull; Rigid clamping at base prevents radial expansion ($w=0$) '
              'and rotation ($\\theta=0$), splitting hydrostatic load between circumferential rings and vertical '
              'cantilevers.<br>&bull; Compute hoop tension at depth $y$: $T(y) = C_T \\cdot \\gamma_w H R$ (peaks '
              'around $0.5H\\text{–}0.6H$ from top; zero at rigid base).<br>&bull; Compute vertical cantilever bending '
              'moment at base: $M_{base} = C_M \\cdot \\gamma_w H^3$ (max hogging at wall-base junction).<br>&bull; '
              'Compute base shear: $V_{base} = C_V \\cdot \\gamma_w H^2$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Hoop Reinforcement &amp; Uncracked Concrete '
              'Check:</strong><br>&bull; Required hoop steel per metre: $A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}}$ '
              '(where $\\sigma_{st} = 130\\text{ N/mm}^2$ for HYSD bars per IS 3370).<br>&bull; Check composite '
              'uncracked tensile stress: $\\sigma_{ct} = \\frac{T_{max}}{1000 t + (m - 1) A_{st}} \\le \\sigma_{ct, '
              'perm}$.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Step 4 — Vertical Cantilever '
              'Steel &amp; Base Slab Joint Detailing:</strong><br>&bull; Vertical steel at base (on liquid face): '
              '$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} j d}$, anchored into the base slab with full development '
              'length ($45\\phi$).<br>&bull; Provide minimum temperature/shrinkage steel ($0.24\\%\\text{–}0.30\\%$), '
              '$35\\text{–}45\\text{ mm}$ clear cover, and a continuous PVC waterstop at the wall-raft construction '
              'joint. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Unlike a sliding flexible base where hoop '
              'tension peaks at the bottom ($\\gamma_w H R$), a fixed base shifts peak hoop tension upward to ~$0.6H$ '
              'and induces negative bending at the base.</div>',
  'topic': 'Design Procedure for Fixed Base Circular Tank',
  'topic_id': 'rcc_circular_tank_fixed_base',
  'type': 'Theory',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_circular_tank_flexible_sliding_base',
  'co': 'CO1',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" '
                        'alt="Circular Water Tank with Sliding Base Joint and Hoop Reinforcement" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Circular '
                        'Tank with Flexible / Sliding Base — Pure Hoop Tension & Sliding Joint Detail</span></div><div '
                        'class="sol-diagram-box"><img src="/images/rcc/book/circular_flex_base_detail_book.png" '
                        'alt="Detailed Section of Circular Tank with Flexible Base Joint" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Flexible-Base Reinforcement '
                        'Arrangement — Hoop Spacing, Vertical Steel, Tar Felt & M100 Base</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Tank Geometry &amp; Design Materials:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Diameter:</strong> Volume '
                        '$V = 320\\text{ m}^3$, Water depth $H = 4.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m} '
                        '\\implies$ Total wall height $H_t = 4.3\\text{ m}$.\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 320 \\implies D = \\sqrt{\\frac{320}{\\pi}} = '
                        '10.09\\text{ m} \\implies \\text{Adopt } D = 10.1\\text{ m } (R = 5.05\\text{ m}, V_{prov} = '
                        '320.5\\text{ m}^3)$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370:2009 LSM):</strong> M30 '
                        'concrete ($f_{ck} = 30\\text{ N/mm}^2$, $\\sigma_{ct} = 1.5\\text{ N/mm}^2$, $m = 9.33$) and '
                        'Fe 500 steel ($f_y = 500\\text{ N/mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Crack Width Criterion ($w_k \\le '
                        '0.1\\text{ mm}$):</strong> Per IS 3370 (Part II):2009, for direct tension under Limit State '
                        'of Serviceability with $w_{max} \\le 0.1\\text{ mm}$, permissible service steel stress is '
                        '$\\sigma_{st} = 130\\text{ N/mm}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Hoop Tension &amp; Limit State Strength vs '
                        'Serviceability Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Service Hoop Tension (at base, '
                        'sliding joint $\\implies M = 0$):</strong>\n'
                        '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 5.05 = 202.0\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>ULS Strength Steel Requirement ($T_u = 1.5 '
                        '\\times 202.0 = 303.0\\text{ kN/m}$):</strong>\n'
                        '    $$A_{st, ULS} = \\frac{T_u}{0.87 f_y} = \\frac{303.0 \\times 10^3}{0.87 \\times 500} = '
                        '696.6\\text{ mm}^2/\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>SLS Crack Width ($w_k \\le 0.1\\text{ '
                        'mm}$) Steel Requirement (Governs!):</strong>\n'
                        '    $$A_{st, SLS} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{202.0 \\times 10^3}{130} = '
                        '1553.8\\text{ mm}^2/\\text{m} \\quad (777\\text{ mm}^2/\\text{m per face})$$</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Hoop Steel Provided (Bottom $1.0\\text{ '
                        'm}$ Zone):</strong> Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner '
                        'and outer faces ($A_{st, prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m} > 1553.8\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Wall Thickness, Crack Width Check &amp; Vertical '
                        'Steel:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness (Uncracked Concrete '
                        'Check):</strong>\n'
                        '    $$1000 t + (m - 1) A_{st, prov} \\ge \\frac{T_{max}}{\\sigma_{ct}} \\implies 1000 t + '
                        '8.33(1616) \\ge \\frac{202000}{1.5} = 134667 \\implies t \\ge 121.2\\text{ mm}$$\n'
                        '    Adopt uniform practical thickness <strong>$t = 180\\text{ mm}$</strong> (cover $= '
                        '35\\text{ mm}$).\n'
                        '    $$\\sigma_{ct} = \\frac{202000}{180000 + 8.33 \\times 1616} = 1.044\\text{ N/mm}^2 < '
                        '1.5\\text{ N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Zone-Wise Hoop Spacing '
                        'Reduction:</strong><br>&bull; $0\\text{–}1\\text{ m}$ from top ($T = 50.5\\text{ kN/m}$): 10 '
                        'mm dia @ 200 mm c/c both faces ($A_{st} = 785\\text{ mm}^2/\\text{m}$).<br>&bull; '
                        '$1\\text{–}2.5\\text{ m}$ ($T = 126.3\\text{ kN/m}$): 12 mm dia @ 220 mm c/c both faces '
                        '($A_{st} = 1028\\text{ mm}^2/\\text{m}$).<br>&bull; $2.5\\text{–}4.3\\text{ m}$ ($T = '
                        '202.0\\text{ kN/m}$): 12 mm dia @ 140 mm c/c both faces ($A_{st} = 1616\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Vertical '
                        'Distribution Steel &amp; Sliding Joint:</strong><br>&bull; Minimum vertical steel ($0.24\\%$ '
                        'for Fe 500): $A_{st, vert} = 0.0024 \\times 1000 \\times 180 = 432\\text{ mm}^2/\\text{m}$ '
                        '($216\\text{ mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final Answer:</strong> Wall '
                        'thickness <strong>$180\\text{ mm}$</strong>; hoops <strong>12 mm @ 140 mm c/c</strong> '
                        '(bottom), vertical bars <strong>8 mm @ 200 mm c/c</strong> both faces ($251\\text{ '
                        'mm}^2/\\text{m}$), resting on 12 mm bitumen/neoprene sliding pad with PVC bulb waterstop. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Under Limit State Design, SLS '
                        'crack-width limit ($w_k \\le 0.1\\text{ mm}$) demands more than double the steel required by '
                        'ULS strength alone.</div>',
  'id': 'rcc_2025_q1_d',
  'is_or': True,
  'marks': 11,
  'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 (d) [OR]',
  'qno': 'Q.1 (d) [OR]',
  'question': 'Design a 320 m^3 cylindrical water tank (H=4 m) on ground with a sliding base and open top using limit '
              'state method. Limit crack width to 0.1 mm. Draw R/F details also. Use M30 concrete and Fe500 steel.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" alt="Circular Water '
              'Tank with Sliding Base Joint and Hoop Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Tank with Flexible / Sliding Base — Pure Hoop Tension & '
              'Sliding Joint Detail</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/circular_flex_base_detail_book.png" alt="Detailed Section of Circular Tank with '
              'Flexible Base Joint" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Flexible-Base Reinforcement Arrangement — Hoop Spacing, Vertical Steel, Tar Felt & M100 '
              'Base</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Tank Geometry &amp; Design Materials:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Diameter:</strong> Volume $V = '
              '320\\text{ m}^3$, Water depth $H = 4.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ Total wall '
              'height $H_t = 4.3\\text{ m}$.\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 320 \\implies D = \\sqrt{\\frac{320}{\\pi}} = 10.09\\text{ m} '
              '\\implies \\text{Adopt } D = 10.1\\text{ m } (R = 5.05\\text{ m}, V_{prov} = 320.5\\text{ m}^3)$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370:2009 LSM):</strong> M30 concrete '
              '($f_{ck} = 30\\text{ N/mm}^2$, $\\sigma_{ct} = 1.5\\text{ N/mm}^2$, $m = 9.33$) and Fe 500 steel ($f_y '
              '= 500\\text{ N/mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Crack Width Criterion ($w_k \\le 0.1\\text{ '
              'mm}$):</strong> Per IS 3370 (Part II):2009, for direct tension under Limit State of Serviceability with '
              '$w_{max} \\le 0.1\\text{ mm}$, permissible service steel stress is $\\sigma_{st} = 130\\text{ '
              'N/mm}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Hoop Tension &amp; Limit State Strength vs Serviceability '
              'Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Service Hoop Tension (at base, sliding joint '
              '$\\implies M = 0$):</strong>\n'
              '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 5.05 = 202.0\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>ULS Strength Steel Requirement ($T_u = 1.5 \\times '
              '202.0 = 303.0\\text{ kN/m}$):</strong>\n'
              '    $$A_{st, ULS} = \\frac{T_u}{0.87 f_y} = \\frac{303.0 \\times 10^3}{0.87 \\times 500} = 696.6\\text{ '
              'mm}^2/\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>SLS Crack Width ($w_k \\le 0.1\\text{ mm}$) Steel '
              'Requirement (Governs!):</strong>\n'
              '    $$A_{st, SLS} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{202.0 \\times 10^3}{130} = 1553.8\\text{ '
              'mm}^2/\\text{m} \\quad (777\\text{ mm}^2/\\text{m per face})$$</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Hoop Steel Provided (Bottom $1.0\\text{ m}$ '
              'Zone):</strong> Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner and outer '
              'faces ($A_{st, prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m} > 1553.8\\text{ '
              'mm}^2/\\text{m}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Wall Thickness, Crack Width Check &amp; Vertical Steel:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness (Uncracked Concrete Check):</strong>\n'
              '    $$1000 t + (m - 1) A_{st, prov} \\ge \\frac{T_{max}}{\\sigma_{ct}} \\implies 1000 t + 8.33(1616) '
              '\\ge \\frac{202000}{1.5} = 134667 \\implies t \\ge 121.2\\text{ mm}$$\n'
              '    Adopt uniform practical thickness <strong>$t = 180\\text{ mm}$</strong> (cover $= 35\\text{ mm}$).\n'
              '    $$\\sigma_{ct} = \\frac{202000}{180000 + 8.33 \\times 1616} = 1.044\\text{ N/mm}^2 < 1.5\\text{ '
              'N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Zone-Wise Hoop Spacing Reduction:</strong><br>&bull; '
              '$0\\text{–}1\\text{ m}$ from top ($T = 50.5\\text{ kN/m}$): 10 mm dia @ 200 mm c/c both faces ($A_{st} '
              '= 785\\text{ mm}^2/\\text{m}$).<br>&bull; $1\\text{–}2.5\\text{ m}$ ($T = 126.3\\text{ kN/m}$): 12 mm '
              'dia @ 220 mm c/c both faces ($A_{st} = 1028\\text{ mm}^2/\\text{m}$).<br>&bull; $2.5\\text{–}4.3\\text{ '
              'm}$ ($T = 202.0\\text{ kN/m}$): 12 mm dia @ 140 mm c/c both faces ($A_{st} = 1616\\text{ '
              'mm}^2/\\text{m}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Vertical Distribution Steel '
              '&amp; Sliding Joint:</strong><br>&bull; Minimum vertical steel ($0.24\\%$ for Fe 500): $A_{st, vert} = '
              '0.0024 \\times 1000 \\times 180 = 432\\text{ mm}^2/\\text{m}$ ($216\\text{ mm}^2/\\text{m}$ per '
              'face).<br>&bull; <strong>Final Answer:</strong> Wall thickness <strong>$180\\text{ mm}$</strong>; hoops '
              '<strong>12 mm @ 140 mm c/c</strong> (bottom), vertical bars <strong>8 mm @ 200 mm c/c</strong> both '
              'faces ($251\\text{ mm}^2/\\text{m}$), resting on 12 mm bitumen/neoprene sliding pad with PVC bulb '
              'waterstop. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Under Limit State Design, SLS crack-width '
              'limit ($w_k \\le 0.1\\text{ mm}$) demands more than double the steel required by ULS strength '
              'alone.</div>',
  'topic': 'Circular Water Tank with Sliding Base (LSM Crack Width Limit)',
  'topic_id': 'rcc_circular_tank_flexible_sliding_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_circular_vs_rectangular_tanks',
  'co': 'CO2',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Circular '
                        'vs Rectangular Tanks Structural Efficiency" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Circular Pure Ring Tension vs Rectangular Frame Bending '
                        'Action</span></div>\n'
                        '<div class="sol-heading">1. Two Key Advantages of Circular Tanks Over Rectangular '
                        'Tanks:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Pure Ring Tension vs Heavy Corner Bending '
                        '(Higher Economy):</strong> Circular walls carry radial hydrostatic pressure predominantly by '
                        'uniform circumferential hoop tension ($T = p \\cdot R$), eliminating large corner hogging '
                        'bending moments ($M = \\frac{p L^2}{12}$) that govern wall thickness in rectangular tanks. '
                        'This saves 25%–35% concrete and steel.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Minimum Perimeter '
                        'for Given Volume (Lower Formwork &amp; Leakage Risk):</strong> For identical enclosed '
                        'cross-sectional area $A$, a circle yields the minimum perimeter ($P = 2\\sqrt{\\pi A} = '
                        '3.54\\sqrt{A}$) versus a square ($4\\sqrt{A}$), minimizing shuttering cost and eliminating '
                        '90° stress-concentration corners prone to cracking. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> For large storage capacities (> '
                        '200 kL), circular tanks require ~20% less formwork area and exhibit far fewer watertightness '
                        'issues than rectangular tanks.</div>',
  'id': 'rcc_2025_q2_a',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.2 (a)',
  'qno': 'Q.2 (a)',
  'question': 'Enumerate two advantages why circular tanks are preferred to rectangular tanks.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Circular vs '
              'Rectangular Tanks Structural Efficiency" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Pure Ring Tension vs Rectangular Frame Bending '
              'Action</span></div>\n'
              '<div class="sol-heading">1. Two Key Advantages of Circular Tanks Over Rectangular Tanks:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Pure Ring Tension vs Heavy Corner Bending (Higher '
              'Economy):</strong> Circular walls carry radial hydrostatic pressure predominantly by uniform '
              'circumferential hoop tension ($T = p \\cdot R$), eliminating large corner hogging bending moments ($M = '
              '\\frac{p L^2}{12}$) that govern wall thickness in rectangular tanks. This saves 25%–35% concrete and '
              'steel.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Minimum Perimeter for Given '
              'Volume (Lower Formwork &amp; Leakage Risk):</strong> For identical enclosed cross-sectional area $A$, a '
              'circle yields the minimum perimeter ($P = 2\\sqrt{\\pi A} = 3.54\\sqrt{A}$) versus a square '
              '($4\\sqrt{A}$), minimizing shuttering cost and eliminating 90° stress-concentration corners prone to '
              'cracking. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> For large storage capacities (> 200 kL), '
              'circular tanks require ~20% less formwork area and exhibit far fewer watertightness issues than '
              'rectangular tanks.</div>',
  'topic': 'Advantages of Circular Tanks over Rectangular Tanks',
  'topic_id': 'rcc_circular_vs_rectangular_tanks',
  'type': 'Theory',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_intze_tank_superstructure',
  'co': 'CO2',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_ring_girder_rf.svg" alt="Intze '
                        'Bottom Ring Beam B3 Force Equilibrium and Reinforcement" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Conical-Spherical Junction '
                        'Equilibrium & Bottom Ring Beam Reinforcement Detail</span></div><div '
                        'class="sol-diagram-box"><img src="/images/rcc/book/intze_proportions_book.png" alt="Intze '
                        'Tank Proportions and Ring Beam Designation B1 B2 B3" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Standard Intze Tank Elements — Top Dome, '
                        'Cylindrical Wall, Conical & Bottom Domes (B1, B2, B3)</span></div><div '
                        'class="sol-diagram-box"><img src="/images/rcc/book/intze_conical_thrust_book.png" '
                        'alt="Conical Dome Thrust Resolution at Ring Beams" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Meridional Thrust Resolution Along Conical Dome '
                        'Slope</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_girder_columns_book.png" alt="Bottom Circular Girder Column and '
                        'Bracing Reinforcement Details" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Circular Girder Sections (CC, DD), Column Section (AA) & '
                        'Foundation Detail</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Dome Angles:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Cylindrical Wall:</strong> $D = '
                        '11.0\\text{ m}$ ($R_1 = 5.5\\text{ m}$), $H = 5.0\\text{ m}$ (plus $0.3\\text{ m}$ freeboard '
                        '$\\implies H_t = 5.3\\text{ m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Dome:</strong> $h_1 = 2.0\\text{ m} '
                        '\\implies R_{top} = \\frac{5.5^2 + 2.0^2}{2 \\times 2.0} = 8.56\\text{ m}$; $\\sin\\theta_1 = '
                        '\\frac{5.5}{8.56} = 0.6425 \\implies \\theta_1 = 40.0^\\circ$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Conical Dome:</strong> Top dia $D = '
                        '11.0\\text{ m}$, Bottom dia $D_0 = 7.0\\text{ m}$ ($r_0 = 3.5\\text{ m}$), Height $H_c = '
                        '2.0\\text{ m}$.\n'
                        '    $$\\text{Slant } L_c = \\sqrt{2.0^2 + \\left(\\frac{11 - 7}{2}\\right)^2} = \\sqrt{8} = '
                        '2.828\\text{ m}, \\quad \\tan\\alpha = \\frac{2.0}{2.0} = 1.0 \\implies \\alpha = '
                        '45^\\circ$$</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Bottom Spherical Dome:</strong> Base dia '
                        '$D_0 = 7.0\\text{ m}$ ($r_0 = 3.5\\text{ m}$), Rise $h_2 = 1.6\\text{ m}$:\n'
                        '    $$R_2 = \\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = 4.628\\text{ m}, \\quad \\sin\\theta_2 = '
                        '\\frac{3.5}{4.628} = 0.7562 \\implies \\theta_2 = 49.13^\\circ, \\ \\tan\\theta_2 = '
                        '1.155$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Exact Weight Summation on Conical &amp; Bottom '
                        'Domes:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Cumulative Gravity Load at Bottom of '
                        'Conical Dome ($W_{cone}$):</strong><br>&bull; Top dome ($t_1 = 100\\text{ mm}$, $w = 2.5 + '
                        '1.5 = 4.0\\text{ kN/m}^2$): $W_1 = 2\\pi(8.56)(2.0)(4.0) = 430.3\\text{ kN}$.<br>&bull; Top '
                        'ring beam $B_1$ ($300 \\times 350\\text{ mm}$): $W_2 = \\pi(11.0)(0.30 \\times 0.35 \\times '
                        '25) = 90.7\\text{ kN}$.<br>&bull; Cylindrical wall ($t = 200\\text{ mm}, H_t = 5.3\\text{ '
                        'm}$): $W_3 = \\pi(11.2)(5.3 \\times 0.20 \\times 25) = 932.4\\text{ kN}$.<br>&bull; Ring beam '
                        '$B_2$ ($300 \\times 300\\text{ mm}$): $W_4 = \\pi(11.0)(0.30 \\times 0.30 \\times 25) = '
                        '77.8\\text{ kN}$.<br>&bull; Conical dome self-weight ($t_c = 250\\text{ mm}$, mean dia '
                        '$9.0\\text{ m}$): $W_5 = \\pi(9.0)(2.828 \\times 0.25 \\times 25) = 499.7\\text{ '
                        'kN}$.<br>&bull; Annular water directly above conical frustum (between $r = 3.5\\text{ m}$ and '
                        '$r = 5.5\\text{ m}$):\n'
                        '    $$W_{water, cone} = \\left[\\pi(5.5^2 - 3.5^2)(5.0) + \\frac{\\pi(2.0)}{3}(5.5^2 + 3.5^2 '
                        '+ 5.5\\times 3.5) - \\pi(3.5^2)(2.0)\\right] \\times 10 = 2827.4 + 565.5 = 3392.9\\text{ '
                        'kN}$$<br>&bull; <strong>Total Vertical Load at Cone Base:</strong> $W_{cone} = 430.3 + 90.7 + '
                        '932.4 + 77.8 + 499.7 + 3392.9 = 5423.8\\text{ kN}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Vertical Load on Bottom Spherical Dome '
                        '($W_{dome}$):</strong><br>&bull; Water column over dome: $V_w = \\pi(3.5^2)(5.0 + 2.0) - '
                        '\\frac{\\pi(1.6)}{6}(3 \\times 3.5^2 + 1.6^2) = 269.39 - 32.92 = 236.47\\text{ m}^3 \\implies '
                        '2364.7\\text{ kN}$.<br>&bull; Dome self-weight ($t_b = 160\\text{ mm}$): $W_{d, self} = '
                        '2\\pi(4.628)(1.6)(0.16 \\times 25) = 186.1\\text{ kN} \\implies W_{dome} = 2550.8\\text{ '
                        'kN}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Net Radial Thrust &amp; Bottom Ring Beam Design (M25, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Inward Thrust from Conical Dome ($D_0 = '
                        '7.0\\text{ m}$):</strong>\n'
                        '    $$V_1 = \\frac{5423.8}{\\pi \\times 7.0} = 246.6\\text{ kN/m} \\implies H_{inward} = '
                        '\\frac{V_1}{\\tan 45^\\circ} = 246.6\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Outward Thrust from Bottom Spherical '
                        'Dome:</strong>\n'
                        '    $$V_2 = \\frac{2550.8}{\\pi \\times 7.0} = 116.0\\text{ kN/m} \\implies H_{outward} = '
                        '\\frac{V_2}{\\tan 49.13^\\circ} = \\frac{116.0}{1.155} = 100.4\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Net Inward Force &amp; Hoop Compression in '
                        'Ring Beam:</strong>\n'
                        '    $$H_{net} = 246.6 - 100.4 = 146.2\\text{ kN/m (Inward)} \\implies C_{hoop} = H_{net} '
                        '\\times \\frac{D_0}{2} = 146.2 \\times 3.5 = 511.7\\text{ kN (Compression)}$$</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Section Sizing &amp; Bending/Torsion '
                        'Design (8 Columns on $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Total gravity load on girder '
                        '$= 5423.8 + 2550.8 = 7974.6\\text{ kN} \\implies w = \\frac{7974.6}{\\pi \\times 7.0} = '
                        '362.6\\text{ kN/m}$.<br>&bull; Direct compression area required ($\\sigma_{cc} = 6.0\\text{ '
                        'N/mm}^2$): $A_c = \\frac{511.7 \\times 10^3}{6.0} = 85283\\text{ mm}^2$.<br>&bull; To resist '
                        'continuous curved-girder moments ($M_{sup} = -0.0083 w D_0^2 = -147.5\\text{ '
                        'kN}\\cdot\\text{m}$, $M_{span} = +73.7\\text{ kN}\\cdot\\text{m}$, $T_{max} = 11.2\\text{ '
                        'kN}\\cdot\\text{m}$, $V = 498.4\\text{ kN}$), adopt <strong>$b = 500\\text{ mm} \\times D = '
                        '900\\text{ mm}$</strong> ($d = 840\\text{ mm}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Reinforcement '
                        'Details &amp; Summary:</strong><br>&bull; Equivalent factored moment: $M_{e1} = 1.5(147.5) + '
                        '1.7(1.5 \\times 11.2) = 249.8\\text{ kN}\\cdot\\text{m} \\implies A_{st} = \\frac{249.8 '
                        '\\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 840} = 915\\text{ mm}^2$ (min $0.8\\%$ for '
                        'compression $= 3600\\text{ mm}^2$).<br>&bull; <strong>Final Answer:</strong> Provide '
                        '<strong>$500\\text{ mm} \\times 900\\text{ mm}$</strong> ring beam with <strong>8 nos. 25 mm '
                        'dia bars</strong> ($3927\\text{ mm}^2$, 4 top + 4 bottom), <strong>4 nos. 16 mm side-face '
                        'bars</strong>, and <strong>10 mm 4-legged closed stirrups @ 150 mm c/c</strong>. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Balancing $H_{inward}$ '
                        '($246.6\\text{ kN/m}$) against $H_{outward}$ ($100.4\\text{ kN/m}$) cuts net radial '
                        'compression by over 40% at the ring girder junction.</div>',
  'id': 'rcc_2025_q2_b',
  'is_or': False,
  'marks': 12,
  'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.2 (b)',
  'qno': 'Q.2 (b)',
  'question': 'An Intze water tank with cylindrical walls of 11 m diameter and 5 m height. The rise of top and bottom '
              'dome is 2 m and 1.6 m respectively. The vertical height of conical dome is 2 m and diameter of ring '
              'girder at the junction of conical and bottom spherical dome is 7 m. Design only bottom ring beam. Use M '
              '25 concrete and Fe415 steel. Draw R/F details also.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_ring_girder_rf.svg" alt="Intze Bottom Ring '
              'Beam B3 Force Equilibrium and Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Conical-Spherical Junction Equilibrium & Bottom Ring Beam '
              'Reinforcement Detail</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_proportions_book.png" alt="Intze Tank Proportions and Ring Beam Designation '
              'B1 B2 B3" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Standard '
              'Intze Tank Elements — Top Dome, Cylindrical Wall, Conical & Bottom Domes (B1, B2, B3)</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/book/intze_conical_thrust_book.png" alt="Conical Dome '
              'Thrust Resolution at Ring Beams" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Meridional Thrust Resolution Along Conical Dome '
              'Slope</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_girder_columns_book.png" alt="Bottom Circular Girder Column and Bracing '
              'Reinforcement Details" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Girder Sections (CC, DD), Column Section (AA) & Foundation '
              'Detail</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Dome Angles:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Cylindrical Wall:</strong> $D = 11.0\\text{ m}$ '
              '($R_1 = 5.5\\text{ m}$), $H = 5.0\\text{ m}$ (plus $0.3\\text{ m}$ freeboard $\\implies H_t = '
              '5.3\\text{ m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Dome:</strong> $h_1 = 2.0\\text{ m} \\implies '
              'R_{top} = \\frac{5.5^2 + 2.0^2}{2 \\times 2.0} = 8.56\\text{ m}$; $\\sin\\theta_1 = \\frac{5.5}{8.56} = '
              '0.6425 \\implies \\theta_1 = 40.0^\\circ$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Conical Dome:</strong> Top dia $D = 11.0\\text{ m}$, '
              'Bottom dia $D_0 = 7.0\\text{ m}$ ($r_0 = 3.5\\text{ m}$), Height $H_c = 2.0\\text{ m}$.\n'
              '    $$\\text{Slant } L_c = \\sqrt{2.0^2 + \\left(\\frac{11 - 7}{2}\\right)^2} = \\sqrt{8} = '
              '2.828\\text{ m}, \\quad \\tan\\alpha = \\frac{2.0}{2.0} = 1.0 \\implies \\alpha = 45^\\circ$$</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Bottom Spherical Dome:</strong> Base dia $D_0 = '
              '7.0\\text{ m}$ ($r_0 = 3.5\\text{ m}$), Rise $h_2 = 1.6\\text{ m}$:\n'
              '    $$R_2 = \\frac{3.5^2 + 1.6^2}{2 \\times 1.6} = 4.628\\text{ m}, \\quad \\sin\\theta_2 = '
              '\\frac{3.5}{4.628} = 0.7562 \\implies \\theta_2 = 49.13^\\circ, \\ \\tan\\theta_2 = 1.155$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Exact Weight Summation on Conical &amp; Bottom Domes:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Cumulative Gravity Load at Bottom of Conical Dome '
              '($W_{cone}$):</strong><br>&bull; Top dome ($t_1 = 100\\text{ mm}$, $w = 2.5 + 1.5 = 4.0\\text{ '
              'kN/m}^2$): $W_1 = 2\\pi(8.56)(2.0)(4.0) = 430.3\\text{ kN}$.<br>&bull; Top ring beam $B_1$ ($300 '
              '\\times 350\\text{ mm}$): $W_2 = \\pi(11.0)(0.30 \\times 0.35 \\times 25) = 90.7\\text{ kN}$.<br>&bull; '
              'Cylindrical wall ($t = 200\\text{ mm}, H_t = 5.3\\text{ m}$): $W_3 = \\pi(11.2)(5.3 \\times 0.20 '
              '\\times 25) = 932.4\\text{ kN}$.<br>&bull; Ring beam $B_2$ ($300 \\times 300\\text{ mm}$): $W_4 = '
              '\\pi(11.0)(0.30 \\times 0.30 \\times 25) = 77.8\\text{ kN}$.<br>&bull; Conical dome self-weight ($t_c = '
              '250\\text{ mm}$, mean dia $9.0\\text{ m}$): $W_5 = \\pi(9.0)(2.828 \\times 0.25 \\times 25) = '
              '499.7\\text{ kN}$.<br>&bull; Annular water directly above conical frustum (between $r = 3.5\\text{ m}$ '
              'and $r = 5.5\\text{ m}$):\n'
              '    $$W_{water, cone} = \\left[\\pi(5.5^2 - 3.5^2)(5.0) + \\frac{\\pi(2.0)}{3}(5.5^2 + 3.5^2 + '
              '5.5\\times 3.5) - \\pi(3.5^2)(2.0)\\right] \\times 10 = 2827.4 + 565.5 = 3392.9\\text{ kN}$$<br>&bull; '
              '<strong>Total Vertical Load at Cone Base:</strong> $W_{cone} = 430.3 + 90.7 + 932.4 + 77.8 + 499.7 + '
              '3392.9 = 5423.8\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Vertical Load on Bottom Spherical Dome '
              '($W_{dome}$):</strong><br>&bull; Water column over dome: $V_w = \\pi(3.5^2)(5.0 + 2.0) - '
              '\\frac{\\pi(1.6)}{6}(3 \\times 3.5^2 + 1.6^2) = 269.39 - 32.92 = 236.47\\text{ m}^3 \\implies '
              '2364.7\\text{ kN}$.<br>&bull; Dome self-weight ($t_b = 160\\text{ mm}$): $W_{d, self} = '
              '2\\pi(4.628)(1.6)(0.16 \\times 25) = 186.1\\text{ kN} \\implies W_{dome} = 2550.8\\text{ kN}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Net Radial Thrust &amp; Bottom Ring Beam Design (M25, Fe '
              '415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Inward Thrust from Conical Dome ($D_0 = 7.0\\text{ '
              'm}$):</strong>\n'
              '    $$V_1 = \\frac{5423.8}{\\pi \\times 7.0} = 246.6\\text{ kN/m} \\implies H_{inward} = '
              '\\frac{V_1}{\\tan 45^\\circ} = 246.6\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Outward Thrust from Bottom Spherical Dome:</strong>\n'
              '    $$V_2 = \\frac{2550.8}{\\pi \\times 7.0} = 116.0\\text{ kN/m} \\implies H_{outward} = '
              '\\frac{V_2}{\\tan 49.13^\\circ} = \\frac{116.0}{1.155} = 100.4\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Net Inward Force &amp; Hoop Compression in Ring '
              'Beam:</strong>\n'
              '    $$H_{net} = 246.6 - 100.4 = 146.2\\text{ kN/m (Inward)} \\implies C_{hoop} = H_{net} \\times '
              '\\frac{D_0}{2} = 146.2 \\times 3.5 = 511.7\\text{ kN (Compression)}$$</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Section Sizing &amp; Bending/Torsion Design (8 '
              'Columns on $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Total gravity load on girder $= 5423.8 + 2550.8 = '
              '7974.6\\text{ kN} \\implies w = \\frac{7974.6}{\\pi \\times 7.0} = 362.6\\text{ kN/m}$.<br>&bull; '
              'Direct compression area required ($\\sigma_{cc} = 6.0\\text{ N/mm}^2$): $A_c = \\frac{511.7 \\times '
              '10^3}{6.0} = 85283\\text{ mm}^2$.<br>&bull; To resist continuous curved-girder moments ($M_{sup} = '
              '-0.0083 w D_0^2 = -147.5\\text{ kN}\\cdot\\text{m}$, $M_{span} = +73.7\\text{ kN}\\cdot\\text{m}$, '
              '$T_{max} = 11.2\\text{ kN}\\cdot\\text{m}$, $V = 498.4\\text{ kN}$), adopt <strong>$b = 500\\text{ mm} '
              '\\times D = 900\\text{ mm}$</strong> ($d = 840\\text{ mm}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Reinforcement Details &amp; '
              'Summary:</strong><br>&bull; Equivalent factored moment: $M_{e1} = 1.5(147.5) + 1.7(1.5 \\times 11.2) = '
              '249.8\\text{ kN}\\cdot\\text{m} \\implies A_{st} = \\frac{249.8 \\times 10^6}{0.87 \\times 415 \\times '
              '0.9 \\times 840} = 915\\text{ mm}^2$ (min $0.8\\%$ for compression $= 3600\\text{ mm}^2$).<br>&bull; '
              '<strong>Final Answer:</strong> Provide <strong>$500\\text{ mm} \\times 900\\text{ mm}$</strong> ring '
              'beam with <strong>8 nos. 25 mm dia bars</strong> ($3927\\text{ mm}^2$, 4 top + 4 bottom), <strong>4 '
              'nos. 16 mm side-face bars</strong>, and <strong>10 mm 4-legged closed stirrups @ 150 mm c/c</strong>. '
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Balancing $H_{inward}$ ($246.6\\text{ '
              'kN/m}$) against $H_{outward}$ ($100.4\\text{ kN/m}$) cuts net radial compression by over 40% at the '
              'ring girder junction.</div>',
  'topic': 'Intze Water Tank Bottom Ring Beam Design',
  'topic_id': 'rcc_intze_tank_superstructure',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_overhead_tank_staging_components',
  'co': 'CO2',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/overhead_cylindrical_tank_staging.svg" '
                        'alt="Components of Overhead Tank Staging System" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Elevated Overhead Tank Staging Components — '
                        'Girder, Columns, Braces & Foundation</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/staging_tower_wind_book.png" alt="Elevated Circular Column Group '
                        'Staging Under Lateral Wind Load" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Circular Group of Columns — Wind Elevation & Axial Force '
                        'Plan (V0, Va, Vb, Vr)</span></div>\n'
                        '<div class="sol-heading">1. Essential Structural Components of an Elevated Staging '
                        'System:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Top Ring Girder / Cap Beam:</strong> Heavy '
                        'continuous circular beam resting on column heads that collects superstructure loads and '
                        'resists bending, shear, and torsion.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Supporting Columns (or Hollow Cylindrical '
                        'Shaft):</strong> Symmetrically spaced RCC columns ($6, 8, 12,$ etc.) along a pitch circle '
                        'transferring axial gravity loads and lateral wind/seismic shears downward.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Horizontal Ring Bracings:</strong> Tie '
                        'beams connecting columns at regular vertical intervals ($3.0\\text{–}4.5\\text{ m}$) to cut '
                        'effective column length ($l_{eff}$) and impart frame sway stiffness.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Foundation System '
                        '(Annular Raft / Combined Footing / Piles):</strong> Circular or annular RCC raft resting on '
                        'bearing stratum to spread axial forces and overturning moments safely within soil SBC. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> For elevated tanks taller than '
                        '$15\\text{ m}$, a continuous hollow RC shaft staging is often preferred over column-brace '
                        'frames for superior lateral stiffness.</div>',
  'id': 'rcc_2025_q2_c',
  'is_or': True,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.2 (c) [OR]',
  'qno': 'Q.2 (c) [OR]',
  'question': 'Enlist the components of the staging system of an overhead tank.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/overhead_cylindrical_tank_staging.svg" '
              'alt="Components of Overhead Tank Staging System" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Elevated Overhead Tank Staging Components — Girder, Columns, Braces '
              '& Foundation</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/staging_tower_wind_book.png" alt="Elevated Circular Column Group Staging Under '
              'Lateral Wind Load" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Circular Group of Columns — Wind Elevation & Axial Force Plan (V0, Va, Vb, Vr)</span></div>\n'
              '<div class="sol-heading">1. Essential Structural Components of an Elevated Staging System:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Top Ring Girder / Cap Beam:</strong> Heavy '
              'continuous circular beam resting on column heads that collects superstructure loads and resists '
              'bending, shear, and torsion.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Supporting Columns (or Hollow Cylindrical '
              'Shaft):</strong> Symmetrically spaced RCC columns ($6, 8, 12,$ etc.) along a pitch circle transferring '
              'axial gravity loads and lateral wind/seismic shears downward.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Horizontal Ring Bracings:</strong> Tie beams '
              'connecting columns at regular vertical intervals ($3.0\\text{–}4.5\\text{ m}$) to cut effective column '
              'length ($l_{eff}$) and impart frame sway stiffness.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Foundation System (Annular '
              'Raft / Combined Footing / Piles):</strong> Circular or annular RCC raft resting on bearing stratum to '
              'spread axial forces and overturning moments safely within soil SBC. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> For elevated tanks taller than $15\\text{ '
              'm}$, a continuous hollow RC shaft staging is often preferred over column-brace frames for superior '
              'lateral stiffness.</div>',
  'topic': 'Components of Overhead Tank Staging System',
  'topic_id': 'rcc_overhead_tank_staging_components',
  'type': 'Theory',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_cylindrical_overhead_tank_hoop',
  'co': 'CO2',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/overhead_cylindrical_tank_staging.svg" '
                        'alt="Overhead Cylindrical Water Tank Wall Hoop Reinforcement Section" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Cylindrical Overhead Tank — Wall '
                        'Section Showing Hoop Rings, Vertical Bars & Cover</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Design Data &amp; Maximum Hoop Tension:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> Diameter $D = '
                        '8.0\\text{ m}$ ($R = 4.0\\text{ m}$), Water Depth $H = 5.0\\text{ m}$, Freeboard $FB = '
                        '0.3\\text{ m}$ ($H_t = 5.3\\text{ m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370):</strong> M25 concrete '
                        '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ '
                        'N/mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Maximum Hydrostatic Pressure &amp; Hoop '
                        'Tension (at Base):</strong>\n'
                        '    $$p_{max} = \\gamma_w H = 10 \\times 5.0 = 50.0\\text{ kN/m}^2$$\n'
                        '    $$T_{max} = p_{max} \\cdot R = 50.0 \\times 4.0 = 200.0\\text{ kN/m}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Hoop Reinforcement &amp; Wall Thickness Sizing:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Required Hoop Steel at Bottom Zone '
                        '($3.5\\text{–}5.3\\text{ m}$):</strong>\n'
                        '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200.0 \\times 10^3}{130} = '
                        '1538.5\\text{ mm}^2/\\text{m} \\quad (769.2\\text{ mm}^2/\\text{m per face})$$\n'
                        '    Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner and outer faces '
                        '($A_{st, prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Zone-Wise Hoop Spacing '
                        'Reduction:</strong><br>&bull; Middle Zone ($1.8\\text{–}3.5\\text{ m}$, $T = 140\\text{ '
                        'kN/m}$): $A_{st} = 1077\\text{ mm}^2/\\text{m} \\implies$ <strong>12 mm @ 200 mm c/c</strong> '
                        'both faces ($1131\\text{ mm}^2/\\text{m}$).<br>&bull; Top Zone ($0\\text{–}1.8\\text{ m}$, $T '
                        '= 72\\text{ kN/m}$): $A_{st} = 554\\text{ mm}^2/\\text{m} \\implies$ <strong>10 mm @ 220 mm '
                        'c/c</strong> both faces ($714\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check (Uncracked Concrete '
                        'Stress):</strong>\n'
                        '    $$1000 t + 10(1616) \\ge \\frac{200000}{1.3} = 153846 \\implies t \\ge 137.7\\text{ '
                        'mm}$$\n'
                        '    Adopt uniform wall thickness <strong>$t = 200\\text{ mm}$</strong> (ensures two steel '
                        'layers with $35\\text{ mm}$ cover).\n'
                        '    $$\\sigma_{ct} = \\frac{200000}{200000 + 16160} = 0.925\\text{ N/mm}^2 < 1.3\\text{ '
                        'N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Vertical Distribution Bars, Cover &amp; '
                        'Detailing:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Vertical Steel '
                        '&amp; Cover Details:</strong><br>&bull; Minimum vertical steel ($0.24\\%$ for Fe 415): '
                        '$A_{st, vert} = 0.0024 \\times 1000 \\times 200 = 480\\text{ mm}^2/\\text{m}$ ($240\\text{ '
                        'mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final Answer:</strong> Wall thickness '
                        '<strong>$200\\text{ mm}$</strong>, Clear cover <strong>$35\\text{ mm}$</strong>; Bottom hoops '
                        '<strong>12 mm @ 140 mm c/c</strong> both faces; Vertical distribution bars <strong>10 mm @ '
                        '220 mm c/c</strong> both faces ($2 \\times 357 = 714\\text{ mm}^2/\\text{m}$). [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Stagger hoop ring lap splices '
                        '($50\\phi = 600\\text{ mm}$) by at least $1.5\\text{ m}$ circumferentially around the '
                        'wall.</div>',
  'id': 'rcc_2025_q2_d',
  'is_or': True,
  'marks': 12,
  'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.2 (d) [OR]',
  'qno': 'Q.2 (d) [OR]',
  'question': 'Design the hoop reinforcement for a cylindrical overhead tank of diameter 8 m and water depth 5 m. The '
              'tank is open at top and supported on staging. Compute maximum hoop tension. Also sketch Wall section '
              'showing hoop bars, vertical bars, cover, and spacing.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/overhead_cylindrical_tank_staging.svg" alt="Overhead '
              'Cylindrical Water Tank Wall Hoop Reinforcement Section" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Cylindrical Overhead Tank — Wall Section Showing Hoop Rings, '
              'Vertical Bars & Cover</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Design Data &amp; Maximum Hoop Tension:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> Diameter $D = 8.0\\text{ m}$ '
              '($R = 4.0\\text{ m}$), Water Depth $H = 5.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m}$ ($H_t = '
              '5.3\\text{ m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials (IS 3370):</strong> M25 concrete '
              '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ '
              'N/mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Maximum Hydrostatic Pressure &amp; Hoop Tension (at '
              'Base):</strong>\n'
              '    $$p_{max} = \\gamma_w H = 10 \\times 5.0 = 50.0\\text{ kN/m}^2$$\n'
              '    $$T_{max} = p_{max} \\cdot R = 50.0 \\times 4.0 = 200.0\\text{ kN/m}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Hoop Reinforcement &amp; Wall Thickness Sizing:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Required Hoop Steel at Bottom Zone '
              '($3.5\\text{–}5.3\\text{ m}$):</strong>\n'
              '    $$A_{st, hoop} = \\frac{T_{max}}{\\sigma_{st}} = \\frac{200.0 \\times 10^3}{130} = 1538.5\\text{ '
              'mm}^2/\\text{m} \\quad (769.2\\text{ mm}^2/\\text{m per face})$$\n'
              '    Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner and outer faces ($A_{st, '
              'prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Zone-Wise Hoop Spacing Reduction:</strong><br>&bull; '
              'Middle Zone ($1.8\\text{–}3.5\\text{ m}$, $T = 140\\text{ kN/m}$): $A_{st} = 1077\\text{ '
              'mm}^2/\\text{m} \\implies$ <strong>12 mm @ 200 mm c/c</strong> both faces ($1131\\text{ '
              'mm}^2/\\text{m}$).<br>&bull; Top Zone ($0\\text{–}1.8\\text{ m}$, $T = 72\\text{ kN/m}$): $A_{st} = '
              '554\\text{ mm}^2/\\text{m} \\implies$ <strong>10 mm @ 220 mm c/c</strong> both faces ($714\\text{ '
              'mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check (Uncracked Concrete '
              'Stress):</strong>\n'
              '    $$1000 t + 10(1616) \\ge \\frac{200000}{1.3} = 153846 \\implies t \\ge 137.7\\text{ mm}$$\n'
              '    Adopt uniform wall thickness <strong>$t = 200\\text{ mm}$</strong> (ensures two steel layers with '
              '$35\\text{ mm}$ cover).\n'
              '    $$\\sigma_{ct} = \\frac{200000}{200000 + 16160} = 0.925\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2 \\quad '
              '\\text{[Safe &amp; Watertight]}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Vertical Distribution Bars, Cover &amp; Detailing:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Vertical Steel &amp; Cover '
              'Details:</strong><br>&bull; Minimum vertical steel ($0.24\\%$ for Fe 415): $A_{st, vert} = 0.0024 '
              '\\times 1000 \\times 200 = 480\\text{ mm}^2/\\text{m}$ ($240\\text{ mm}^2/\\text{m}$ per '
              'face).<br>&bull; <strong>Final Answer:</strong> Wall thickness <strong>$200\\text{ mm}$</strong>, Clear '
              'cover <strong>$35\\text{ mm}$</strong>; Bottom hoops <strong>12 mm @ 140 mm c/c</strong> both faces; '
              'Vertical distribution bars <strong>10 mm @ 220 mm c/c</strong> both faces ($2 \\times 357 = 714\\text{ '
              'mm}^2/\\text{m}$). [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Stagger hoop ring lap splices ($50\\phi = '
              '600\\text{ mm}$) by at least $1.5\\text{ m}$ circumferentially around the wall.</div>',
  'topic': 'Hoop Reinforcement Design for Overhead Cylindrical Tank',
  'topic_id': 'rcc_cylindrical_overhead_tank_hoop',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_silo_design_janssen',
  'co': 'CO3',
  'exam_session': 'Dec 2025',
  'figure_caption': "Table 1 (Appendix A, Clause 6.1.1.3): Values of 1 - exp(-Z/Z0) for Janssen's Silo Pressure",
  'figure_image': '/images/rcc/pyq/2025_q3a_table1.png',
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Cylindrical Silo '
                        'Janssen Pressure and Wall Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Cylindrical Silo — Janssen Slice Equilibrium & Wall '
                        'Reinforcement Section</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometric &amp; Stored Material Parameters:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Silo Geometry:</strong> Internal diameter '
                        '$D = 4.5\\text{ m}$ ($R_s = 2.25\\text{ m}$), Height of cylindrical portion $H = 16.0\\text{ '
                        'm}$, Central discharge opening $d_0 = 0.5\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hydraulic Radius ($R_h$):</strong>\n'
                        '    $$R_h = \\frac{A}{U} = \\frac{\\frac{\\pi}{4} D^2}{\\pi D} = \\frac{D}{4} = '
                        '\\frac{4.5}{4} = 1.125\\text{ m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wheat Properties (IS 4995 Part '
                        'I):</strong> Unit weight $\\gamma = 8.5\\text{ kN/m}^3$, Angle of internal friction $\\phi = '
                        '28^\\circ$ ($\\tan 28^\\circ = 0.532$), Pressure ratio $K = 0.5$.<br>&bull; Wall friction '
                        "while filling ($\\phi'_f = 0.75\\phi = 21^\\circ$): $\\mu'_f = \\tan 21^\\circ = "
                        "0.3839$.<br>&bull; Wall friction while emptying ($\\phi'_e = 0.60\\phi = 16.8^\\circ$): "
                        "$\\mu'_e = \\tan 16.8^\\circ = 0.3019$. (Lower wall friction during emptying yields higher "
                        'lateral pressure and governs hoop design; higher friction during filling governs vertical '
                        'wall compression!)</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cc} = 6.0\\text{ N/mm}^2, m = 11$) and Fe 415 '
                        'steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack control).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Janssen\'s Lateral &amp; Vertical Pressures ($Z = '
                        '16.0\\text{ m}$, Using Table 1):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Emptying Condition (Governs Lateral '
                        "Pressure, $\\mu'_e = 0.3019, K = 0.5$):</strong>\n"
                        "    $$Z_0 = \\frac{R_h}{\\mu'_e K} = \\frac{1.125}{0.3019 \\times 0.5} = 7.453\\text{ m} "
                        '\\implies \\frac{Z}{Z_0} = \\frac{16.0}{7.453} = 2.15$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Factor from Table 1 (Appendix A, Clause '
                        '6.1.1.3):</strong> For $Z/Z_0 = 2.1 \\to 0.8775$ and $2.2 \\to 0.8892$; by linear '
                        'interpolation for $2.15$:\n'
                        '    $$1 - e^{-Z/Z_0} = 0.8834$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Static &amp; Design Horizontal Pressure at '
                        'Base ($h = 16.0\\text{ m}$):</strong>\n'
                        "    $$p_h = \\frac{\\gamma R_h}{\\mu'_e} \\left(1 - e^{-Z/Z_0}\\right) = \\frac{8.5 \\times "
                        '1.125}{0.3019} \\times 0.8834 = 31.67 \\times 0.8834 = 27.98\\text{ kN/m}^2$$\n'
                        '    Applying dynamic overpressure factor $1.35$ (IS 4995 Part I) for emptying:\n'
                        '    $$p_{h, des} = 1.35 \\times 27.98 = 37.77\\text{ kN/m}^2$$</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Vertical Pressure ($p_v$) &amp; Wall '
                        "Friction Load (Filling, $\\mu'_f = 0.3839$):</strong><br>&bull; $Z/Z_0 = \\frac{16 \\times "
                        '0.3839 \\times 0.5}{1.125} = 2.73 \\implies (1 - e^{-2.73}) = 0.9347$ (Table 1).<br>&bull; '
                        '$p_{v, fill} = \\frac{8.5 \\times 1.125}{0.3839 \\times 0.5} \\times 0.9347 = 46.57\\text{ '
                        'kN/m}^2$.<br>&bull; Frictional load per metre perimeter carried by wall: $W_w = (\\gamma H - '
                        'p_{v, fill}) R_h = (8.5 \\times 16 - 46.57) \\times 1.125 = 100.6\\text{ kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Wall Thickness, Hoop Steel &amp; Vertical '
                        'Reinforcement:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base):</strong> '
                        '$T = p_{h, des} \\times \\frac{D}{2} = 37.77 \\times 2.25 = 84.98\\text{ kN/m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong> $A_{st, '
                        'hoop} = \\frac{84.98 \\times 10^3}{130} = 653.7\\text{ mm}^2/\\text{m}$ ($327\\text{ '
                        'mm}^2/\\text{m}$ per face).<br>&bull; Provide <strong>10 mm dia hoop rings @ 200 mm '
                        'c/c</strong> on both inner and outer faces ($A_{st, prov} = 2 \\times 393 = 786\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness &amp; Combined Stress '
                        'Checks:</strong> Adopt minimum IS 4995 thickness <strong>$t = 160\\text{ mm}$</strong> (cover '
                        '$= 35\\text{ mm}$).<br>&bull; Uncracked hoop tension: $\\sigma_{ct} = \\frac{84980}{160000 + '
                        '10(786)} = 0.506\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe].<br>&bull; Axial compressive '
                        'stress (friction + self-weight $0.16 \\times 16 \\times 25 = 64\\text{ kN/m}$): $\\sigma_{cc} '
                        '= \\frac{(100.6 + 64) \\times 10^3}{1000 \\times 160} = 1.03\\text{ N/mm}^2 < 6.0\\text{ '
                        'N/mm}^2$ [Safe].</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel '
                        '&amp; Summary:</strong> Minimum vertical steel ($0.30\\%$) $= 0.003 \\times 1000 \\times 160 '
                        '= 480\\text{ mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Cylindrical wall '
                        'thickness <strong>$160\\text{ mm}$</strong>; Hoops <strong>10 mm @ 200 mm c/c</strong> both '
                        'faces; Vertical bars <strong>10 mm @ 250 mm c/c</strong> both faces ($628\\text{ '
                        'mm}^2/\\text{m}$). [Safe &amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> During emptying, dynamic flow '
                        "reduces effective wall friction ($\\phi'_e = 0.6\\phi$), raising lateral hoop pressure "
                        'significantly compared to the static filling state.</div>',
  'id': 'rcc_2025_q3_a',
  'is_or': False,
  'marks': 14,
  'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.3 (a)',
  'qno': 'Q.3 (a)',
  'question': 'A silo with internal diameter 4.5 m, height of cylindrical portion 16 m and central opening with 0.5 m '
              'is to be built to store wheat. Design only the cylindrical portion of the silo using M25 grade concrete '
              'and Fe-415 steel. Given: Pressure ratio, K = 0.5 while filling, Unit weight of wheat = 8.5 kN/m^3, '
              "Angle of wall friction = 0.75 phi while filling & = 0.60 phi while emptying. Use Janssen's theory for "
              'pressure calculations., Refer Table 1',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Cylindrical Silo Janssen '
              'Pressure and Wall Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Cylindrical Silo — Janssen Slice Equilibrium & Wall Reinforcement '
              'Section</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometric &amp; Stored Material Parameters:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Silo Geometry:</strong> Internal diameter $D = '
              '4.5\\text{ m}$ ($R_s = 2.25\\text{ m}$), Height of cylindrical portion $H = 16.0\\text{ m}$, Central '
              'discharge opening $d_0 = 0.5\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hydraulic Radius ($R_h$):</strong>\n'
              '    $$R_h = \\frac{A}{U} = \\frac{\\frac{\\pi}{4} D^2}{\\pi D} = \\frac{D}{4} = \\frac{4.5}{4} = '
              '1.125\\text{ m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wheat Properties (IS 4995 Part I):</strong> Unit '
              'weight $\\gamma = 8.5\\text{ kN/m}^3$, Angle of internal friction $\\phi = 28^\\circ$ ($\\tan 28^\\circ '
              "= 0.532$), Pressure ratio $K = 0.5$.<br>&bull; Wall friction while filling ($\\phi'_f = 0.75\\phi = "
              "21^\\circ$): $\\mu'_f = \\tan 21^\\circ = 0.3839$.<br>&bull; Wall friction while emptying ($\\phi'_e = "
              "0.60\\phi = 16.8^\\circ$): $\\mu'_e = \\tan 16.8^\\circ = 0.3019$. (Lower wall friction during emptying "
              'yields higher lateral pressure and governs hoop design; higher friction during filling governs vertical '
              'wall compression!)</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{ct} = '
              '1.3\\text{ N/mm}^2, \\sigma_{cc} = 6.0\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = '
              '130\\text{ N/mm}^2$ for crack control).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Janssen\'s Lateral &amp; Vertical Pressures ($Z = 16.0\\text{ m}$, '
              'Using Table 1):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Emptying Condition (Governs Lateral Pressure, '
              "$\\mu'_e = 0.3019, K = 0.5$):</strong>\n"
              "    $$Z_0 = \\frac{R_h}{\\mu'_e K} = \\frac{1.125}{0.3019 \\times 0.5} = 7.453\\text{ m} \\implies "
              '\\frac{Z}{Z_0} = \\frac{16.0}{7.453} = 2.15$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Factor from Table 1 (Appendix A, Clause '
              '6.1.1.3):</strong> For $Z/Z_0 = 2.1 \\to 0.8775$ and $2.2 \\to 0.8892$; by linear interpolation for '
              '$2.15$:\n'
              '    $$1 - e^{-Z/Z_0} = 0.8834$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Static &amp; Design Horizontal Pressure at Base ($h '
              '= 16.0\\text{ m}$):</strong>\n'
              "    $$p_h = \\frac{\\gamma R_h}{\\mu'_e} \\left(1 - e^{-Z/Z_0}\\right) = \\frac{8.5 \\times "
              '1.125}{0.3019} \\times 0.8834 = 31.67 \\times 0.8834 = 27.98\\text{ kN/m}^2$$\n'
              '    Applying dynamic overpressure factor $1.35$ (IS 4995 Part I) for emptying:\n'
              '    $$p_{h, des} = 1.35 \\times 27.98 = 37.77\\text{ kN/m}^2$$</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Vertical Pressure ($p_v$) &amp; Wall Friction Load '
              "(Filling, $\\mu'_f = 0.3839$):</strong><br>&bull; $Z/Z_0 = \\frac{16 \\times 0.3839 \\times 0.5}{1.125} "
              '= 2.73 \\implies (1 - e^{-2.73}) = 0.9347$ (Table 1).<br>&bull; $p_{v, fill} = \\frac{8.5 \\times '
              '1.125}{0.3839 \\times 0.5} \\times 0.9347 = 46.57\\text{ kN/m}^2$.<br>&bull; Frictional load per metre '
              'perimeter carried by wall: $W_w = (\\gamma H - p_{v, fill}) R_h = (8.5 \\times 16 - 46.57) \\times '
              '1.125 = 100.6\\text{ kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Wall Thickness, Hoop Steel &amp; Vertical Reinforcement:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base):</strong> $T = p_{h, '
              'des} \\times \\frac{D}{2} = 37.77 \\times 2.25 = 84.98\\text{ kN/m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong> $A_{st, hoop} = '
              '\\frac{84.98 \\times 10^3}{130} = 653.7\\text{ mm}^2/\\text{m}$ ($327\\text{ mm}^2/\\text{m}$ per '
              'face).<br>&bull; Provide <strong>10 mm dia hoop rings @ 200 mm c/c</strong> on both inner and outer '
              'faces ($A_{st, prov} = 2 \\times 393 = 786\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness &amp; Combined Stress '
              'Checks:</strong> Adopt minimum IS 4995 thickness <strong>$t = 160\\text{ mm}$</strong> (cover $= '
              '35\\text{ mm}$).<br>&bull; Uncracked hoop tension: $\\sigma_{ct} = \\frac{84980}{160000 + 10(786)} = '
              '0.506\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe].<br>&bull; Axial compressive stress (friction + '
              'self-weight $0.16 \\times 16 \\times 25 = 64\\text{ kN/m}$): $\\sigma_{cc} = \\frac{(100.6 + 64) '
              '\\times 10^3}{1000 \\times 160} = 1.03\\text{ N/mm}^2 < 6.0\\text{ N/mm}^2$ [Safe].</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel &amp; '
              'Summary:</strong> Minimum vertical steel ($0.30\\%$) $= 0.003 \\times 1000 \\times 160 = 480\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Cylindrical wall thickness '
              '<strong>$160\\text{ mm}$</strong>; Hoops <strong>10 mm @ 200 mm c/c</strong> both faces; Vertical bars '
              '<strong>10 mm @ 250 mm c/c</strong> both faces ($628\\text{ mm}^2/\\text{m}$). [Safe &amp; '
              'Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> During emptying, dynamic flow reduces '
              "effective wall friction ($\\phi'_e = 0.6\\phi$), raising lateral hoop pressure significantly compared "
              'to the static filling state.</div>',
  'topic': "Cylindrical Silo Design using Janssen's Theory",
  'topic_id': 'rcc_silo_design_janssen',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_square_bunker_design',
  'co': 'CO3',
  'exam_session': 'Dec 2025',
  'figure_caption': 'Fig. 1 — Square Bunker Elevation (Surcharge Rise 0.7 m, Angle φ = 25°, Vertical Height 3.5 m)',
  'figure_image': '/images/rcc/pyq/2025_q3b_fig1.png',
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="Square '
                        'Bunker and Pyramidal Hopper Bottom Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Square Bunker Elevation (V1, V2, V3) & Hopper Bottom '
                        'Reinforcement Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/hopper_horizontal_frame_book.png" alt="Pyramidal Hopper Horizontal '
                        'Closed Frame Strip and Normal Pressure" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Hopper Wall Closed-Frame Strip (Span l) & Normal Pressure '
                        'Action (pn)</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Bunker Geometry from Fig. 1 &amp; Material Data:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Plan &amp; Elevation Dimensions (Fig. '
                        '1):</strong> Surcharge cone rise $h_c = 0.7\\text{ m}$ at angle $\\phi = 25^\\circ \\implies$ '
                        'half-width $\\frac{a}{2} = \\frac{h_c}{\\tan 25^\\circ} = \\frac{0.7}{0.4663} = 1.50\\text{ '
                        'm} \\implies$ Square bunker width <strong>$a = 3.0\\text{ m} \\times 3.0\\text{ m}$</strong>. '
                        'Vertical wall height $H_v = 3.5\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hopper Bottom Proportions:</strong> Adopt '
                        'discharge opening $b = 0.5\\text{ m} \\times 0.5\\text{ m}$ and hopper wall inclination '
                        '$\\alpha = 50.19^\\circ$ with horizontal ($\\ge \\phi + 15^\\circ = 40^\\circ$ for free coal '
                        'discharge):\n'
                        '    $$h_h = \\frac{a - b}{2} \\tan 50^\\circ \\approx 1.50\\text{ m}, \\quad \\text{Slant } s '
                        '= \\sqrt{1.50^2 + 1.25^2} = 1.953\\text{ m} \\quad (\\sin\\alpha = 0.768, \\cos\\alpha = '
                        '0.640)$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Stored Coal &amp; Concrete Data:</strong> '
                        '$\\gamma = 8.0\\text{ kN/m}^3$, $\\phi = 25^\\circ \\implies K_a = \\frac{1 - \\sin '
                        '25^\\circ}{1 + \\sin 25^\\circ} = 0.406$. Assume M25 concrete ($\\sigma_{cbc} = 8.5\\text{ '
                        'N/mm}^2, m = 11, Q = 1.53$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack '
                        'control).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Meridional Hanging Tension ($N = W\\cosec\\alpha$) &amp; '
                        'Closed-Frame Moments:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Total Weight Carried by Hopper Bottom '
                        '($W_{total}$):</strong><br>&bull; Surcharge pyramid $V_1 = \\frac{1}{3} a^2 h_c = '
                        '\\frac{1}{3}(3.0^2)(0.7) = 2.10\\text{ m}^3$.<br>&bull; Vertical bin $V_2 = a^2 H_v = 3.0^2 '
                        '\\times 3.5 = 31.50\\text{ m}^3$.<br>&bull; Hopper frustum $V_3 = \\frac{h_h}{3}(a^2 + b^2 + '
                        'a b) = \\frac{1.5}{3}(9.0 + 0.25 + 1.5) = 5.375\\text{ m}^3$.<br>&bull; Total coal weight: '
                        '$W_{coal} = 8.0 \\times (2.10 + 31.50 + 5.375) = 311.8\\text{ kN}$.<br>&bull; Hopper slab '
                        'self-weight ($t = 160\\text{ mm}$, sloping area $A_s = 4 \\times \\frac{3.0 + 0.5}{2} \\times '
                        '1.953 = 13.67\\text{ m}^2$): $W_{slab} = 13.67 \\times 0.16 \\times 25 = 54.7\\text{ '
                        'kN}$.<br>&bull; Total vertical pull: $W_{total} = 311.8 + 54.7 = 366.5\\text{ kN} \\implies$ '
                        'Load per metre perimeter $W = \\frac{366.5}{4 \\times 3.0} = 30.54\\text{ kN/m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Direct Meridional Hanging Tension Along '
                        'Slope:</strong>\n'
                        '    $$N = W \\cosec\\alpha = \\frac{30.54}{0.768} = 39.77\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Normal Pressure ($p_n$) &amp; Horizontal '
                        'Strip Frame Design at Hopper Center:</strong><br>&bull; Vertical coal depth at hopper center: '
                        '$h = 3.5 + \\frac{0.7}{3} + \\frac{1.5}{2} = 4.48\\text{ m} \\implies p_v = 8.0 \\times 4.48 '
                        '= 35.84\\text{ kN/m}^2$, $p_h = K_a p_v = 0.406 \\times 35.84 = 14.55\\text{ '
                        'kN/m}^2$.<br>&bull; Normal pressure including slab self-weight ($0.16 \\times 25 \\cos\\alpha '
                        '= 2.56\\text{ kN/m}^2$):\n'
                        '    $$p_n = p_v \\cos^2\\alpha + p_h \\sin^2\\alpha + w_{self}\\cos\\alpha = 35.84(0.410) + '
                        '14.55(0.590) + 2.56 = 25.84\\text{ kN/m}^2$$<br>&bull; Mean horizontal span at hopper center '
                        '$l = \\frac{a + b}{2} = \\frac{3.0 + 0.5}{2} = 1.75\\text{ m}$ (conservatively check $l = '
                        '2.4\\text{ m}$ upper strip). At center strip ($l = 1.75\\text{ m}$):<br>&nbsp;&nbsp;Support '
                        'hogging &amp; mid-span sagging closed-frame moments: $M = \\frac{p_n l^2}{12} = \\frac{25.84 '
                        '\\times 1.75^2}{12} = 6.60\\text{ kN}\\cdot\\text{m/m}$ (upper $l = 2.4\\text{ m}$: $M = '
                        '12.40\\text{ kN}\\cdot\\text{m/m}$).<br>&bull; Direct horizontal pull in strip: $T_h = '
                        '\\frac{p_n l}{2} = \\frac{25.84 \\times 1.75}{2} = 22.61\\text{ kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Hopper Slab Thickness &amp; Reinforcement Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Slab Thickness:</strong> Adopt $t = '
                        '160\\text{ mm}$ ($d = 125\\text{ mm}$, $x = 80 - 35 = 45\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Steel (Net Moment $M_{net} = M '
                        '- T_h x$ + Direct Tension):</strong><br>&bull; Using conservative upper strip ($M = '
                        '12.40\\text{ kN}\\cdot\\text{m/m}, T_h = 22.61\\text{ kN/m}$): $M_{net} = 12.40 - '
                        '22.61(0.045) = 11.38\\text{ kN}\\cdot\\text{m/m}$.\n'
                        '    $$A_{st, horiz} = \\frac{11.38 \\times 10^6}{130 \\times 0.861 \\times 125} + '
                        '\\frac{22.61 \\times 10^3}{130} = 813 + 174 = 987\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>12 mm dia horizontal bars @ 110 mm c/c</strong> ($A_{st} = 1028\\text{ '
                        'mm}^2/\\text{m}$) at corners (inside face) and outer face mid-span.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Sloping Hanging '
                        'Steel &amp; Summary:</strong> $A_{st, slope} = \\frac{39.77 \\times 10^3}{130} = 306\\text{ '
                        'mm}^2/\\text{m} < A_{st, min} = 0.24\\% \\times 1000 \\times 160 = 384\\text{ '
                        'mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Hopper thickness '
                        '<strong>$160\\text{ mm}$</strong>; Horizontal steel <strong>12 mm @ 110 mm c/c</strong>; '
                        'Sloping hanging steel <strong>10 mm @ 180 mm c/c</strong> ($436\\text{ mm}^2/\\text{m}$) '
                        'anchored into $400 \\times 400\\text{ mm}$ junction beam. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Surcharge angle $\\phi = '
                        '25^\\circ$ and rise $0.7\\text{ m}$ uniquely determine the $3.0\\text{ m} \\times 3.0\\text{ '
                        'm}$ bunker plan width ($a = 2 \\times 0.7 / \\tan 25^\\circ$).</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="Square Bunker and '
              'Pyramidal Hopper Bottom Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Square Bunker Elevation (V1, V2, V3) & Hopper Bottom Reinforcement '
              'Detailing</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/hopper_horizontal_frame_book.png" alt="Pyramidal Hopper Horizontal Closed Frame '
              'Strip and Normal Pressure" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Hopper Wall Closed-Frame Strip (Span l) & Normal Pressure Action '
              '(pn)</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Bunker Geometry from Fig. 1 &amp; Material Data:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Plan &amp; Elevation Dimensions (Fig. 1):</strong> '
              'Surcharge cone rise $h_c = 0.7\\text{ m}$ at angle $\\phi = 25^\\circ \\implies$ half-width '
              '$\\frac{a}{2} = \\frac{h_c}{\\tan 25^\\circ} = \\frac{0.7}{0.4663} = 1.50\\text{ m} \\implies$ Square '
              'bunker width <strong>$a = 3.0\\text{ m} \\times 3.0\\text{ m}$</strong>. Vertical wall height $H_v = '
              '3.5\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hopper Bottom Proportions:</strong> Adopt discharge '
              'opening $b = 0.5\\text{ m} \\times 0.5\\text{ m}$ and hopper wall inclination $\\alpha = 50.19^\\circ$ '
              'with horizontal ($\\ge \\phi + 15^\\circ = 40^\\circ$ for free coal discharge):\n'
              '    $$h_h = \\frac{a - b}{2} \\tan 50^\\circ \\approx 1.50\\text{ m}, \\quad \\text{Slant } s = '
              '\\sqrt{1.50^2 + 1.25^2} = 1.953\\text{ m} \\quad (\\sin\\alpha = 0.768, \\cos\\alpha = 0.640)$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Stored Coal &amp; Concrete Data:</strong> $\\gamma = '
              '8.0\\text{ kN/m}^3$, $\\phi = 25^\\circ \\implies K_a = \\frac{1 - \\sin 25^\\circ}{1 + \\sin '
              '25^\\circ} = 0.406$. Assume M25 concrete ($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, m = 11, Q = 1.53$) and '
              'Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack control).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Meridional Hanging Tension ($N = W\\cosec\\alpha$) &amp; '
              'Closed-Frame Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Total Weight Carried by Hopper Bottom '
              '($W_{total}$):</strong><br>&bull; Surcharge pyramid $V_1 = \\frac{1}{3} a^2 h_c = '
              '\\frac{1}{3}(3.0^2)(0.7) = 2.10\\text{ m}^3$.<br>&bull; Vertical bin $V_2 = a^2 H_v = 3.0^2 \\times 3.5 '
              '= 31.50\\text{ m}^3$.<br>&bull; Hopper frustum $V_3 = \\frac{h_h}{3}(a^2 + b^2 + a b) = '
              '\\frac{1.5}{3}(9.0 + 0.25 + 1.5) = 5.375\\text{ m}^3$.<br>&bull; Total coal weight: $W_{coal} = 8.0 '
              '\\times (2.10 + 31.50 + 5.375) = 311.8\\text{ kN}$.<br>&bull; Hopper slab self-weight ($t = 160\\text{ '
              'mm}$, sloping area $A_s = 4 \\times \\frac{3.0 + 0.5}{2} \\times 1.953 = 13.67\\text{ m}^2$): $W_{slab} '
              '= 13.67 \\times 0.16 \\times 25 = 54.7\\text{ kN}$.<br>&bull; Total vertical pull: $W_{total} = 311.8 + '
              '54.7 = 366.5\\text{ kN} \\implies$ Load per metre perimeter $W = \\frac{366.5}{4 \\times 3.0} = '
              '30.54\\text{ kN/m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Direct Meridional Hanging Tension Along '
              'Slope:</strong>\n'
              '    $$N = W \\cosec\\alpha = \\frac{30.54}{0.768} = 39.77\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Normal Pressure ($p_n$) &amp; Horizontal Strip Frame '
              'Design at Hopper Center:</strong><br>&bull; Vertical coal depth at hopper center: $h = 3.5 + '
              '\\frac{0.7}{3} + \\frac{1.5}{2} = 4.48\\text{ m} \\implies p_v = 8.0 \\times 4.48 = 35.84\\text{ '
              'kN/m}^2$, $p_h = K_a p_v = 0.406 \\times 35.84 = 14.55\\text{ kN/m}^2$.<br>&bull; Normal pressure '
              'including slab self-weight ($0.16 \\times 25 \\cos\\alpha = 2.56\\text{ kN/m}^2$):\n'
              '    $$p_n = p_v \\cos^2\\alpha + p_h \\sin^2\\alpha + w_{self}\\cos\\alpha = 35.84(0.410) + '
              '14.55(0.590) + 2.56 = 25.84\\text{ kN/m}^2$$<br>&bull; Mean horizontal span at hopper center $l = '
              '\\frac{a + b}{2} = \\frac{3.0 + 0.5}{2} = 1.75\\text{ m}$ (conservatively check $l = 2.4\\text{ m}$ '
              'upper strip). At center strip ($l = 1.75\\text{ m}$):<br>&nbsp;&nbsp;Support hogging &amp; mid-span '
              'sagging closed-frame moments: $M = \\frac{p_n l^2}{12} = \\frac{25.84 \\times 1.75^2}{12} = 6.60\\text{ '
              'kN}\\cdot\\text{m/m}$ (upper $l = 2.4\\text{ m}$: $M = 12.40\\text{ kN}\\cdot\\text{m/m}$).<br>&bull; '
              'Direct horizontal pull in strip: $T_h = \\frac{p_n l}{2} = \\frac{25.84 \\times 1.75}{2} = 22.61\\text{ '
              'kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Hopper Slab Thickness &amp; Reinforcement Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Slab Thickness:</strong> Adopt $t = 160\\text{ mm}$ '
              '($d = 125\\text{ mm}$, $x = 80 - 35 = 45\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Steel (Net Moment $M_{net} = M - T_h x$ + '
              'Direct Tension):</strong><br>&bull; Using conservative upper strip ($M = 12.40\\text{ '
              'kN}\\cdot\\text{m/m}, T_h = 22.61\\text{ kN/m}$): $M_{net} = 12.40 - 22.61(0.045) = 11.38\\text{ '
              'kN}\\cdot\\text{m/m}$.\n'
              '    $$A_{st, horiz} = \\frac{11.38 \\times 10^6}{130 \\times 0.861 \\times 125} + \\frac{22.61 \\times '
              '10^3}{130} = 813 + 174 = 987\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>12 mm dia horizontal bars @ 110 mm c/c</strong> ($A_{st} = 1028\\text{ '
              'mm}^2/\\text{m}$) at corners (inside face) and outer face mid-span.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Sloping Hanging Steel &amp; '
              'Summary:</strong> $A_{st, slope} = \\frac{39.77 \\times 10^3}{130} = 306\\text{ mm}^2/\\text{m} < '
              'A_{st, min} = 0.24\\% \\times 1000 \\times 160 = 384\\text{ mm}^2/\\text{m}$.<br>&bull; <strong>Final '
              'Answer:</strong> Hopper thickness <strong>$160\\text{ mm}$</strong>; Horizontal steel <strong>12 mm @ '
              '110 mm c/c</strong>; Sloping hanging steel <strong>10 mm @ 180 mm c/c</strong> ($436\\text{ '
              'mm}^2/\\text{m}$) anchored into $400 \\times 400\\text{ mm}$ junction beam. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Surcharge angle $\\phi = 25^\\circ$ and '
              'rise $0.7\\text{ m}$ uniquely determine the $3.0\\text{ m} \\times 3.0\\text{ m}$ bunker plan width ($a '
              '= 2 \\times 0.7 / \\tan 25^\\circ$).</div>',
  'topic': 'Square Bunker Hopper Bottom Design',
  'topic_id': 'rcc_square_bunker_design',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_grid_floor_design',
  'co': 'CO4',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="RC Grid Floor '
                        '12 m x 16 m Design and T-Beam Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: RC Grid Floor Plan, Rankine-Grashoff Partition & T-Beam '
                        'Rib Reinforcement</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions, Assumed Grades &amp; Design Loads:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Floor Geometry:</strong> Short span $L_x = '
                        '12.0\\text{ m}$, Long span $L_y = 16.0\\text{ m}$, Rib spacing $s_x = s_y = 2.0\\text{ m}$ '
                        'c/c. Assume M25 concrete ($f_{ck} = 25\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ '
                        'N/mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Trial Section Sizing:</strong> Topping '
                        'slab $t_s = 100\\text{ mm}$; Rib web width $b_w = 200\\text{ mm}$, Overall depth $D = '
                        '750\\text{ mm}$ ($d = 700\\text{ mm}$, $L_x / d = 17.1 < 20$ [OK]).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Load Computation ($\\text{per '
                        'm}^2$):</strong><br>&bull; Slab self-weight: $0.10 \\times 25 = 2.50\\text{ '
                        'kN/m}^2$.<br>&bull; Rib stem self-weight: $(0.75 - 0.10) \\times 0.20 \\times 25 \\times '
                        '\\left(\\frac{2.0 + 2.0}{2.0 \\times 2.0}\\right) = 3.25\\text{ kN/m}^2$.<br>&bull; Floor '
                        'finish: $1.00\\text{ kN/m}^2$; Live load: $4.20\\text{ kN/m}^2$.<br>&bull; Total service load '
                        '$q = 10.95\\text{ kN/m}^2 \\implies$ Factored load $q_u = 1.5 \\times 10.95 = 16.425\\text{ '
                        'kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Sharing &amp; Maximum '
                        'Actions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Load Partition:</strong>\n'
                        '    $$q_{ux} = q_u \\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right) = 16.425 \\times '
                        '\\frac{16^4}{12^4 + 16^4} = 16.425 \\times 0.7596 = 12.48\\text{ kN/m}^2$$\n'
                        '    $$q_{uy} = 16.425 - 12.48 = 3.945\\text{ kN/m}^2$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Critical Short-Span Rib ($L_x = '
                        '12.0\\text{ m}$, Load $w_{ux} = 12.48 \\times 2.0 = 24.96\\text{ kN/m}$):</strong>\n'
                        '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{24.96 \\times 12^2}{8} = 449.28\\text{ '
                        'kN}\\cdot\\text{m}, \\quad V_{ux} = \\frac{24.96 \\times 12}{2} = 149.76\\text{ kN}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — T-Beam Flexure &amp; Shear Reinforcement Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Effective Flange Check ($b_f = s = '
                        '2000\\text{ mm}, D_f = 100\\text{ mm}$):</strong>\n'
                        '    $$M_{u, f} = 0.36 f_{ck} b_f D_f (d - 0.42 D_f) = 0.36(25)(2000)(100)(700 - 42) \\times '
                        '10^{-6} = 1184.4\\text{ kN}\\cdot\\text{m} > 449.28\\text{ kN}\\cdot\\text{m}$$\n'
                        '    Neutral axis lies well inside flange ($x_u < D_f$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Main Tension Steel ($f_{ck} = 25, f_y = '
                        '500, b_f = 2000, d = 700$):</strong>\n'
                        '    $$A_{st} = \\frac{0.5 \\times 25}{500}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 449.28 '
                        '\\times 10^6}{25 \\times 2000 \\times 700^2}}\\right] \\times 2000 \\times 700 = 1512\\text{ '
                        'mm}^2$$\n'
                        '    Provide <strong>5 nos. 20 mm dia bars</strong> ($A_{st, prov} = 1571\\text{ mm}^2$) at '
                        'bottom of short ribs + 2 nos. 12 mm hanger bars at top.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Shear Design &amp; '
                        'Summary:</strong><br>&bull; Nominal shear stress: $\\tau_v = \\frac{149.76 \\times 10^3}{200 '
                        '\\times 700} = 1.07\\text{ N/mm}^2$. With $p_t = \\frac{1571}{200 \\times 700} \\times 100 = '
                        '1.12\\%$, IS 456 Table 19 gives $\\tau_c = 0.67\\text{ N/mm}^2 < \\tau_v < \\tau_{c,max} = '
                        '3.1\\text{ N/mm}^2$.<br>&bull; $V_{us} = 149.76 - (0.67 \\times 200 \\times 700 \\times '
                        '10^{-3}) = 56.0\\text{ kN} \\implies$ <strong>8 mm 2-legged stirrups @ 220 mm c/c</strong> '
                        '($s_{v,req} = 543\\text{ mm}$, max $0.75d = 300\\text{ mm}$).<br>&bull; <strong>Final '
                        'Answer:</strong> Short ribs <strong>$200 \\times 750\\text{ mm}$</strong> with <strong>5 nos. '
                        '20 mm bars</strong> and <strong>8 mm stirrups @ 200 mm c/c</strong>; Topping slab '
                        '<strong>$100\\text{ mm}$</strong> with <strong>8 mm @ 150 mm c/c</strong> both ways. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Because $L_y / L_x = 1.33$, '
                        'short-span ribs carry ~76% of total floor load while long-span ribs act as transverse '
                        'load-distributing stiffeners.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="RC Grid Floor 12 m x 16 '
              'm Design and T-Beam Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: RC Grid Floor Plan, Rankine-Grashoff Partition & T-Beam Rib '
              'Reinforcement</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions, Assumed Grades &amp; Design Loads:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Floor Geometry:</strong> Short span $L_x = '
              '12.0\\text{ m}$, Long span $L_y = 16.0\\text{ m}$, Rib spacing $s_x = s_y = 2.0\\text{ m}$ c/c. Assume '
              'M25 concrete ($f_{ck} = 25\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ N/mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Trial Section Sizing:</strong> Topping slab $t_s = '
              '100\\text{ mm}$; Rib web width $b_w = 200\\text{ mm}$, Overall depth $D = 750\\text{ mm}$ ($d = '
              '700\\text{ mm}$, $L_x / d = 17.1 < 20$ [OK]).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Load Computation ($\\text{per '
              'm}^2$):</strong><br>&bull; Slab self-weight: $0.10 \\times 25 = 2.50\\text{ kN/m}^2$.<br>&bull; Rib '
              'stem self-weight: $(0.75 - 0.10) \\times 0.20 \\times 25 \\times \\left(\\frac{2.0 + 2.0}{2.0 \\times '
              '2.0}\\right) = 3.25\\text{ kN/m}^2$.<br>&bull; Floor finish: $1.00\\text{ kN/m}^2$; Live load: '
              '$4.20\\text{ kN/m}^2$.<br>&bull; Total service load $q = 10.95\\text{ kN/m}^2 \\implies$ Factored load '
              '$q_u = 1.5 \\times 10.95 = 16.425\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Sharing &amp; Maximum Actions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Load Partition:</strong>\n'
              '    $$q_{ux} = q_u \\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right) = 16.425 \\times \\frac{16^4}{12^4 + '
              '16^4} = 16.425 \\times 0.7596 = 12.48\\text{ kN/m}^2$$\n'
              '    $$q_{uy} = 16.425 - 12.48 = 3.945\\text{ kN/m}^2$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Critical Short-Span Rib ($L_x = 12.0\\text{ m}$, '
              'Load $w_{ux} = 12.48 \\times 2.0 = 24.96\\text{ kN/m}$):</strong>\n'
              '    $$M_{ux} = \\frac{w_{ux} L_x^2}{8} = \\frac{24.96 \\times 12^2}{8} = 449.28\\text{ '
              'kN}\\cdot\\text{m}, \\quad V_{ux} = \\frac{24.96 \\times 12}{2} = 149.76\\text{ kN}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — T-Beam Flexure &amp; Shear Reinforcement Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Effective Flange Check ($b_f = s = 2000\\text{ mm}, '
              'D_f = 100\\text{ mm}$):</strong>\n'
              '    $$M_{u, f} = 0.36 f_{ck} b_f D_f (d - 0.42 D_f) = 0.36(25)(2000)(100)(700 - 42) \\times 10^{-6} = '
              '1184.4\\text{ kN}\\cdot\\text{m} > 449.28\\text{ kN}\\cdot\\text{m}$$\n'
              '    Neutral axis lies well inside flange ($x_u < D_f$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Main Tension Steel ($f_{ck} = 25, f_y = 500, b_f = '
              '2000, d = 700$):</strong>\n'
              '    $$A_{st} = \\frac{0.5 \\times 25}{500}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 449.28 \\times '
              '10^6}{25 \\times 2000 \\times 700^2}}\\right] \\times 2000 \\times 700 = 1512\\text{ mm}^2$$\n'
              '    Provide <strong>5 nos. 20 mm dia bars</strong> ($A_{st, prov} = 1571\\text{ mm}^2$) at bottom of '
              'short ribs + 2 nos. 12 mm hanger bars at top.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Shear Design &amp; '
              'Summary:</strong><br>&bull; Nominal shear stress: $\\tau_v = \\frac{149.76 \\times 10^3}{200 \\times '
              '700} = 1.07\\text{ N/mm}^2$. With $p_t = \\frac{1571}{200 \\times 700} \\times 100 = 1.12\\%$, IS 456 '
              'Table 19 gives $\\tau_c = 0.67\\text{ N/mm}^2 < \\tau_v < \\tau_{c,max} = 3.1\\text{ '
              'N/mm}^2$.<br>&bull; $V_{us} = 149.76 - (0.67 \\times 200 \\times 700 \\times 10^{-3}) = 56.0\\text{ kN} '
              '\\implies$ <strong>8 mm 2-legged stirrups @ 220 mm c/c</strong> ($s_{v,req} = 543\\text{ mm}$, max '
              '$0.75d = 300\\text{ mm}$).<br>&bull; <strong>Final Answer:</strong> Short ribs <strong>$200 \\times '
              '750\\text{ mm}$</strong> with <strong>5 nos. 20 mm bars</strong> and <strong>8 mm stirrups @ 200 mm '
              'c/c</strong>; Topping slab <strong>$100\\text{ mm}$</strong> with <strong>8 mm @ 150 mm c/c</strong> '
              'both ways. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Because $L_y / L_x = 1.33$, short-span '
              'ribs carry ~76% of total floor load while long-span ribs act as transverse load-distributing '
              'stiffeners.</div>',
  'topic': 'RC Grid Floor Design by Rankine-Grashoff Method',
  'topic_id': 'rcc_grid_floor_design',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_grid_analysis_rankine_grashoff',
  'co': 'CO4',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" '
                        'alt="Rankine-Grashoff Method of Grid Structure Analysis" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Rankine-Grashoff Deflection '
                        'Compatibility & Fourth-Power Load Sharing</span></div>\n'
                        '<div class="sol-heading">1. Core Principle of the Rankine-Grashoff Method:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Deflection Compatibility:</strong> '
                        'Orthogonal ribs intersecting at the floor center undergo equal vertical deflection '
                        '($\\delta_x = \\delta_y$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Fourth-Power Load Partition:</strong> '
                        'Equating central simply-supported deflections ($\\frac{5 w_x L_x^4}{384 E I} = \\frac{5 w_y '
                        'L_y^4}{384 E I}$) yields:\n'
                        '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 '
                        '+ L_y^4}$$\n'
                        '    Thus, short-span ribs attract the larger share of gravity load.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Design Moments, '
                        'Shears &amp; Limitation:</strong> Each rib is designed as a simply supported beam ($M = w '
                        'L^2/8, V = w L/2$). Neglecting rib torsional stiffness ($G J = 0$) makes the method '
                        'conservative by 15%–20% compared to rigorous plate theory. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> For $L_y / L_x = 1.5$, short '
                        'ribs resist $1.5^4 / (1 + 1.5^4) = 83.5\\%$ of the floor load.</div>',
  'id': 'rcc_2025_q4_b',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.4 (b)',
  'qno': 'Q.4 (b)',
  'question': 'Discuss in brief about Rankine-Grashoff method of analysis and design of Grid Structures.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Rankine-Grashoff Method '
              'of Grid Structure Analysis" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Rankine-Grashoff Deflection Compatibility & Fourth-Power Load '
              'Sharing</span></div>\n'
              '<div class="sol-heading">1. Core Principle of the Rankine-Grashoff Method:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Deflection Compatibility:</strong> Orthogonal ribs '
              'intersecting at the floor center undergo equal vertical deflection ($\\delta_x = \\delta_y$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Fourth-Power Load Partition:</strong> Equating '
              'central simply-supported deflections ($\\frac{5 w_x L_x^4}{384 E I} = \\frac{5 w_y L_y^4}{384 E I}$) '
              'yields:\n'
              '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 + '
              'L_y^4}$$\n'
              '    Thus, short-span ribs attract the larger share of gravity load.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Design Moments, Shears &amp; '
              'Limitation:</strong> Each rib is designed as a simply supported beam ($M = w L^2/8, V = w L/2$). '
              'Neglecting rib torsional stiffness ($G J = 0$) makes the method conservative by 15%–20% compared to '
              'rigorous plate theory. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> For $L_y / L_x = 1.5$, short ribs resist '
              '$1.5^4 / (1 + 1.5^4) = 83.5\\%$ of the floor load.</div>',
  'topic': 'Rankine-Grashoff Method for Grid Structures',
  'topic_id': 'rcc_grid_analysis_rankine_grashoff',
  'type': 'Theory',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2025},
 {'bl': 'BL2',
  'cluster_id': 'rcc_grid_analysis_rankine_grashoff',
  'co': 'CO4',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Method '
                        'of Rigorous Analysis for Grid Structures" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Orthotropic Plate Theory — Torsional Coupling & Corner '
                        'Load Shedding</span></div>\n'
                        '<div class="sol-heading">1. Governing Differential Equation &amp; Force Expressions (Rigorous '
                        'Plate Theory):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Orthotropic Plate Equation:</strong>\n'
                        '    $$D_x \\frac{\\partial^4 w}{\\partial x^4} + 2 H \\frac{\\partial^4 w}{\\partial x^2 '
                        '\\partial y^2} + D_y \\frac{\\partial^4 w}{\\partial y^4} = q(x, y)$$\n'
                        '    where $D_x = \\frac{E I_x}{s_y}, D_y = \\frac{E I_y}{s_x}$ are flexural rigidities and '
                        '$2H = \\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$ is torsional coupling rigidity.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Bending Moments ($M_x, M_y$):</strong>\n'
                        '    $$M_x = -D_x \\frac{\\partial^2 w}{\\partial x^2}, \\quad M_y = -D_y \\frac{\\partial^2 '
                        'w}{\\partial y^2}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Torsional Moments ($M_{xy}, '
                        'M_{yx}$):</strong>\n'
                        '    $$M_{xy} = C_x \\frac{\\partial^2 w}{\\partial x \\partial y}, \\quad M_{yx} = -C_y '
                        '\\frac{\\partial^2 w}{\\partial x \\partial y}$$</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Shear Forces ($Q_x, '
                        'Q_y$):</strong>\n'
                        '    $$Q_x = -\\frac{\\partial M_x}{\\partial x} - \\frac{\\partial M_{yx}}{\\partial y}, '
                        '\\quad Q_y = -\\frac{\\partial M_y}{\\partial y} + \\frac{\\partial M_{xy}}{\\partial x} '
                        '\\quad \\text{[Exact Continuum Formulation]}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Accounting for torsional '
                        'rigidity $2H$ sheds diagonal corner shear and cuts mid-span moments by 15%–20%.</div>',
  'id': 'rcc_2025_q4_c',
  'is_or': True,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.4 (c) [OR]',
  'qno': 'Q.4 (c) [OR]',
  'question': 'List out the mathematical expressions for calculation of moments, shear, and torsion using method of '
              'Rigorous Analysis.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Method of '
              'Rigorous Analysis for Grid Structures" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Orthotropic Plate Theory — Torsional Coupling & Corner Load '
              'Shedding</span></div>\n'
              '<div class="sol-heading">1. Governing Differential Equation &amp; Force Expressions (Rigorous Plate '
              'Theory):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Orthotropic Plate Equation:</strong>\n'
              '    $$D_x \\frac{\\partial^4 w}{\\partial x^4} + 2 H \\frac{\\partial^4 w}{\\partial x^2 \\partial y^2} '
              '+ D_y \\frac{\\partial^4 w}{\\partial y^4} = q(x, y)$$\n'
              '    where $D_x = \\frac{E I_x}{s_y}, D_y = \\frac{E I_y}{s_x}$ are flexural rigidities and $2H = '
              '\\frac{G J_x}{s_y} + \\frac{G J_y}{s_x}$ is torsional coupling rigidity.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Bending Moments ($M_x, M_y$):</strong>\n'
              '    $$M_x = -D_x \\frac{\\partial^2 w}{\\partial x^2}, \\quad M_y = -D_y \\frac{\\partial^2 '
              'w}{\\partial y^2}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Torsional Moments ($M_{xy}, M_{yx}$):</strong>\n'
              '    $$M_{xy} = C_x \\frac{\\partial^2 w}{\\partial x \\partial y}, \\quad M_{yx} = -C_y '
              '\\frac{\\partial^2 w}{\\partial x \\partial y}$$</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Shear Forces ($Q_x, '
              'Q_y$):</strong>\n'
              '    $$Q_x = -\\frac{\\partial M_x}{\\partial x} - \\frac{\\partial M_{yx}}{\\partial y}, \\quad Q_y = '
              '-\\frac{\\partial M_y}{\\partial y} + \\frac{\\partial M_{xy}}{\\partial x} \\quad \\text{[Exact '
              'Continuum Formulation]}$$</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Accounting for torsional rigidity $2H$ '
              'sheds diagonal corner shear and cuts mid-span moments by 15%–20%.</div>',
  'topic': 'Rigorous Analysis of Grid Floors (Plate Theory)',
  'topic_id': 'rcc_grid_analysis_rankine_grashoff',
  'type': 'Theory',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_flat_slab_interior_design',
  'co': 'CO5',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Interior Panel Direct Design Method and Reinforcement" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Flat Slab Direct Design Method — Moment Envelopes '
                        '& Strip Reinforcement Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips and Critical Punching '
                        'Shear Planes" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Column & Middle Strips and Two-Way Punching Shear '
                        'Perimeters (Plane 1 & Plane 2)</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Proportions, Assumed Grades &amp; Loads (IS 456 Cl. '
                        '31):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Panel &amp; Column Geometry:</strong> '
                        '$15\\text{ m} \\times 15\\text{ m}$ floor ($3 \\times 3$ panels of $L_1 = L_2 = 5.0\\text{ '
                        'm}$). Assume M25 concrete ($f_{ck} = 25\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ '
                        'N/mm}^2$).<br>&bull; Column diameter $D_{col} = 500\\text{ mm}$; Column head diameter $D_c = '
                        '\\frac{L}{4} = 1.25\\text{ m}$.<br>&bull; Drop panel size ($\\ge L/3 = 1.67\\text{ m}$): '
                        'Adopt <strong>$2.5\\text{ m} \\times 2.5\\text{ m}$</strong>.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Thickness Sizing:</strong> Slab thickness '
                        '$t_s \\ge \\frac{L}{32} = \\frac{5000}{32} = 156\\text{ mm} \\implies$ Adopt <strong>$t_s = '
                        '180\\text{ mm}$</strong> ($d_{slab} = 150\\text{ mm}$). Drop total thickness ($\\ge 1.25 '
                        't_s$) $= \\mathbf{250\\text{ mm}}$ ($d_{drop} = 215\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Design Factored Load:</strong> Slab SW '
                        '($0.18 \\times 25 = 4.50$) + Drop avg ($\\frac{0.07 \\times 25 \\times 6.25}{25} = 0.44$) + '
                        'Finish ($1.00$) + LL ($4.00$) $= 9.94\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 9.94 = '
                        '14.91\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Total Design Static Moment ($M_0$) &amp; Strip '
                        'Apportionment:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Clear Span &amp; $M_0$ (Cl. '
                        '31.4.2.2):</strong> $L_n = 5.0 - 1.25 = 3.75\\text{ m} \\ge 0.65 L_1 = 3.25\\text{ m}$ [OK].\n'
                        '    $$W = w_u L_2 L_n = 14.91 \\times 5.0 \\times 3.75 = 279.56\\text{ kN} \\implies M_0 = '
                        '\\frac{279.56 \\times 3.75}{8} = 131.04\\text{ kN}\\cdot\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Interior Panel Moments:</strong> $M_{u,-} '
                        '= 0.65 M_0 = 85.18\\text{ kN}\\cdot\\text{m}$; $M_{u,+} = 0.35 M_0 = 45.86\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Strip Distribution (Column Strip $= '
                        '2.5\\text{ m}$, Middle Strip $= 2.5\\text{ m}$):</strong><br>&bull; Column Strip Negative '
                        '($75\\%$): $63.89\\text{ kN}\\cdot\\text{m}$ ($d = 215\\text{ mm}$); Positive ($60\\%$): '
                        '$27.52\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).<br>&bull; Middle Strip Negative '
                        '($25\\%$): $21.30\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$); Positive ($40\\%$): '
                        '$18.34\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Two-Way Punching Shear Checks (Plane '
                        '1 &amp; Plane 2):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Reinforcement Summary (Min steel $0.12\\%$ '
                        '$= 300\\text{ mm}^2/\\text{m}$ in drop, $216\\text{ mm}^2/\\text{m}$ in '
                        'slab):</strong><br>&bull; CS Negative ($63.89\\text{ kN}\\cdot\\text{m}$): $A_{st} = '
                        '696\\text{ mm}^2$ ($278\\text{ mm}^2/\\text{m} < 300$) $\\implies$ Provide <strong>10 mm @ '
                        '200 mm c/c</strong> ($393\\text{ mm}^2/\\text{m}$) at top.<br>&bull; CS Positive '
                        '($27.52\\text{ kN}\\cdot\\text{m}$): $A_{st} = 434\\text{ mm}^2$ ($174\\text{ mm}^2/\\text{m} '
                        '< 216$) $\\implies$ Provide <strong>10 mm @ 250 mm c/c</strong> ($314\\text{ '
                        'mm}^2/\\text{m}$) at bottom.<br>&bull; Middle Strip (Top &amp; Bottom): Provide <strong>10 mm '
                        '@ 250 mm c/c</strong> ($314\\text{ mm}^2/\\text{m}$) both ways.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Two-Way Punching '
                        'Shear Checks ($\\tau_c = 0.25\\sqrt{25} = 1.25\\text{ N/mm}^2$):</strong><br>&bull; '
                        '<strong>Plane 1 (at $d_{drop}/2$ from column head):</strong> $b_0 = \\pi(1250 + 215) = '
                        '4602\\text{ mm}$, $V_u = 14.91(25 - 1.69) = 347.6\\text{ kN} \\implies \\tau_{v1} = '
                        '\\frac{347600}{4602 \\times 215} = 0.351\\text{ N/mm}^2 < 1.25\\text{ N/mm}^2$ '
                        '[Safe].<br>&bull; <strong>Plane 2 (at $d_{slab}/2$ from drop edge):</strong> Perimeter $b_0 = '
                        '4(2500 + 150) = 10600\\text{ mm}$, $V_{u2} = 14.91(25 - 2.65^2) = 268.0\\text{ kN} \\implies '
                        '\\tau_{v2} = \\frac{268000}{10600 \\times 150} = 0.169\\text{ N/mm}^2 < 1.25\\text{ N/mm}^2$ '
                        '[Safe].</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Providing a $2.5\\text{ m} '
                        '\\times 2.5\\text{ m}$ drop panel and $1.25\\text{ m}$ column head keeps punching shear below '
                        '$30\\%$ of permissible stress.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Interior Panel '
              'Direct Design Method and Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Flat Slab Direct Design Method — Moment Envelopes & Strip '
              'Reinforcement Detailing</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips and Critical Punching Shear Planes" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column & Middle '
              'Strips and Two-Way Punching Shear Perimeters (Plane 1 & Plane 2)</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Proportions, Assumed Grades &amp; Loads (IS 456 Cl. 31):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Panel &amp; Column Geometry:</strong> $15\\text{ m} '
              '\\times 15\\text{ m}$ floor ($3 \\times 3$ panels of $L_1 = L_2 = 5.0\\text{ m}$). Assume M25 concrete '
              '($f_{ck} = 25\\text{ N/mm}^2$) and Fe 500 steel ($f_y = 500\\text{ N/mm}^2$).<br>&bull; Column diameter '
              '$D_{col} = 500\\text{ mm}$; Column head diameter $D_c = \\frac{L}{4} = 1.25\\text{ m}$.<br>&bull; Drop '
              'panel size ($\\ge L/3 = 1.67\\text{ m}$): Adopt <strong>$2.5\\text{ m} \\times 2.5\\text{ '
              'm}$</strong>.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Thickness Sizing:</strong> Slab thickness $t_s \\ge '
              '\\frac{L}{32} = \\frac{5000}{32} = 156\\text{ mm} \\implies$ Adopt <strong>$t_s = 180\\text{ '
              'mm}$</strong> ($d_{slab} = 150\\text{ mm}$). Drop total thickness ($\\ge 1.25 t_s$) $= '
              '\\mathbf{250\\text{ mm}}$ ($d_{drop} = 215\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Design Factored Load:</strong> Slab SW ($0.18 '
              '\\times 25 = 4.50$) + Drop avg ($\\frac{0.07 \\times 25 \\times 6.25}{25} = 0.44$) + Finish ($1.00$) + '
              'LL ($4.00$) $= 9.94\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 9.94 = 14.91\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Total Design Static Moment ($M_0$) &amp; Strip '
              'Apportionment:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Clear Span &amp; $M_0$ (Cl. 31.4.2.2):</strong> $L_n '
              '= 5.0 - 1.25 = 3.75\\text{ m} \\ge 0.65 L_1 = 3.25\\text{ m}$ [OK].\n'
              '    $$W = w_u L_2 L_n = 14.91 \\times 5.0 \\times 3.75 = 279.56\\text{ kN} \\implies M_0 = '
              '\\frac{279.56 \\times 3.75}{8} = 131.04\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Interior Panel Moments:</strong> $M_{u,-} = 0.65 M_0 '
              '= 85.18\\text{ kN}\\cdot\\text{m}$; $M_{u,+} = 0.35 M_0 = 45.86\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Strip Distribution (Column Strip $= 2.5\\text{ m}$, '
              'Middle Strip $= 2.5\\text{ m}$):</strong><br>&bull; Column Strip Negative ($75\\%$): $63.89\\text{ '
              'kN}\\cdot\\text{m}$ ($d = 215\\text{ mm}$); Positive ($60\\%$): $27.52\\text{ kN}\\cdot\\text{m}$ ($d = '
              '150\\text{ mm}$).<br>&bull; Middle Strip Negative ($25\\%$): $21.30\\text{ kN}\\cdot\\text{m}$ ($d = '
              '150\\text{ mm}$); Positive ($40\\%$): $18.34\\text{ kN}\\cdot\\text{m}$ ($d = 150\\text{ mm}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Two-Way Punching Shear Checks (Plane 1 &amp; '
              'Plane 2):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Reinforcement Summary (Min steel $0.12\\%$ $= '
              '300\\text{ mm}^2/\\text{m}$ in drop, $216\\text{ mm}^2/\\text{m}$ in slab):</strong><br>&bull; CS '
              'Negative ($63.89\\text{ kN}\\cdot\\text{m}$): $A_{st} = 696\\text{ mm}^2$ ($278\\text{ mm}^2/\\text{m} '
              '< 300$) $\\implies$ Provide <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ mm}^2/\\text{m}$) at '
              'top.<br>&bull; CS Positive ($27.52\\text{ kN}\\cdot\\text{m}$): $A_{st} = 434\\text{ mm}^2$ '
              '($174\\text{ mm}^2/\\text{m} < 216$) $\\implies$ Provide <strong>10 mm @ 250 mm c/c</strong> '
              '($314\\text{ mm}^2/\\text{m}$) at bottom.<br>&bull; Middle Strip (Top &amp; Bottom): Provide <strong>10 '
              'mm @ 250 mm c/c</strong> ($314\\text{ mm}^2/\\text{m}$) both ways.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Two-Way Punching Shear Checks '
              '($\\tau_c = 0.25\\sqrt{25} = 1.25\\text{ N/mm}^2$):</strong><br>&bull; <strong>Plane 1 (at $d_{drop}/2$ '
              'from column head):</strong> $b_0 = \\pi(1250 + 215) = 4602\\text{ mm}$, $V_u = 14.91(25 - 1.69) = '
              '347.6\\text{ kN} \\implies \\tau_{v1} = \\frac{347600}{4602 \\times 215} = 0.351\\text{ N/mm}^2 < '
              '1.25\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Plane 2 (at $d_{slab}/2$ from drop edge):</strong> '
              'Perimeter $b_0 = 4(2500 + 150) = 10600\\text{ mm}$, $V_{u2} = 14.91(25 - 2.65^2) = 268.0\\text{ kN} '
              '\\implies \\tau_{v2} = \\frac{268000}{10600 \\times 150} = 0.169\\text{ N/mm}^2 < 1.25\\text{ N/mm}^2$ '
              '[Safe].</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Providing a $2.5\\text{ m} \\times '
              '2.5\\text{ m}$ drop panel and $1.25\\text{ m}$ column head keeps punching shear below $30\\%$ of '
              'permissible stress.</div>',
  'topic': 'Flat Slab Interior Panel Design (Direct Design Method)',
  'topic_id': 'rcc_flat_slab_interior_design',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2025},
 {'bl': 'BL4',
  'cluster_id': 'rcc_flat_slab_exterior_panel',
  'co': 'CO5',
  'exam_session': 'Dec 2025',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Exterior Panel Direct Design Method" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Exterior Panel Moment Split (-0.26, +0.52, -0.70 M0) & '
                        'Strip Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/flat_slab_strips_shear.svg" alt="Critical Shear Planes in Flat Slab" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column '
                        'Strip, Middle Strip & Two-Way Punching Shear Planes</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Panel Data &amp; Factored Load (M20, Fe 500):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_1 = L_2 = '
                        '6.5\\text{ m}$, Slab $t_s = 300\\text{ mm}$ ($d_{slab} = 270\\text{ mm}$), Drop $3.0\\text{ '
                        'm} \\times 3.0\\text{ m} \\times 450\\text{ mm}$ ($d_{drop} = 415\\text{ mm}$), $D_{col} = '
                        '700\\text{ mm}$, $D_c = 1000\\text{ mm}$ ($1.0\\text{ m}$), Braced frame.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Loads:</strong> Slab SW ($0.30 \\times 25 '
                        '= 7.50$) + Drop avg ($\\frac{0.15 \\times 25 \\times 9}{6.5^2} = 0.80$) + Finish ($1.20$) + '
                        'LL ($7.50$) $= 17.00\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 17.0 = 25.50\\text{ '
                        'kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Stiffness Ratio ($\\alpha_c$), Static Moment $M_0$ &amp; '
                        'Exterior Panel Split:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Column-to-Slab Stiffness Ratio '
                        '($\\alpha_c$):</strong><br>&bull; Equivalent square column side: $D_1 = '
                        '\\sqrt{\\frac{\\pi}{4} D^2} = \\sqrt{\\frac{\\pi}{4}(700^2)} = 620.4\\text{ mm} \\implies I_c '
                        '= \\frac{620.4^4}{12} = 1.235 \\times 10^{10}\\text{ mm}^4$.<br>&bull; Slab strip inertia '
                        '($l_2 = 6500\\text{ mm}, t_s = 300\\text{ mm}$): $I_s = \\frac{6500 \\times 300^3}{12} = '
                        '1.463 \\times 10^{10}\\text{ mm}^4$.<br>&bull; Taking typical floor height $l_c = 3.5\\text{ '
                        'm}$ (upper + lower columns, $K_c = 2 \\times \\frac{4 E I_c}{l_c}$, $K_s = \\frac{4 E '
                        'I_s}{l_1}$):\n'
                        '    $$\\alpha_c = \\frac{\\Sigma K_c}{\\Sigma K_s} = \\frac{2 \\times (1.235 / 3.5)}{(1.463 / '
                        '6.5)} = \\frac{0.706}{0.225} = 3.14$$\n'
                        '    Since $w_d / w_l = 8.3 / 7.5 = 1.11 \\approx 1.0$, $\\alpha_{c, min} \\approx 0.7 < '
                        '\\alpha_c \\implies$ no positive moment increase needed ($\\beta_0 = 1.0$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Clear Span &amp; $M_0$:</strong> $L_n = '
                        '6.5 - 1.0 = 5.5\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m}$ [OK].\n'
                        '    $$W = 25.5 \\times 6.5 \\times 5.5 = 911.63\\text{ kN}, \\quad M_0 = \\frac{911.63 '
                        '\\times 5.5}{8} = 626.74\\text{ kN}\\cdot\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Longitudinal Split (Exterior Span, Edge '
                        'Unrestrained / No Edge Beam):</strong><br>&bull; Exterior Negative: $M_{ext,-} = 0.26 M_0 = '
                        '162.95\\text{ kN}\\cdot\\text{m}$.<br>&bull; Positive Span Moment: $M_{pos} = 0.52 M_0 = '
                        '325.90\\text{ kN}\\cdot\\text{m}$.<br>&bull; Interior Negative: $M_{int,-} = 0.70 M_0 = '
                        '438.72\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Column &amp; Middle Strip Steel + Punching Shear '
                        'Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Strip Reinforcement (Width $= 3.25\\text{ '
                        'm}$ each, $f_{ck} = 20, f_y = 500$):</strong><br>&bull; CS Interior Neg ($75\\% = '
                        '329.0\\text{ kN}\\cdot\\text{m}, d = 415$): $A_{st} = 1894\\text{ mm}^2$ ($583\\text{ '
                        'mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 180 mm c/c</strong> ($628\\text{ '
                        'mm}^2/\\text{m}$).<br>&bull; CS Exterior Neg ($100\\% = 162.95\\text{ kN}\\cdot\\text{m}, d = '
                        '415$): $A_{st} = 918\\text{ mm}^2$ ($282\\text{ mm}^2/\\text{m} < 0.12\\% = 540$) $\\implies$ '
                        '<strong>12 mm @ 200 mm c/c</strong> ($565\\text{ mm}^2/\\text{m}$) anchored $L_d$ into '
                        'column.<br>&bull; CS Positive ($60\\% = 195.5\\text{ kN}\\cdot\\text{m}, d = 270$): $A_{st} = '
                        '1756\\text{ mm}^2$ ($540\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 200 mm '
                        'c/c</strong> ($565\\text{ mm}^2/\\text{m}$).<br>&bull; Middle Strip: Neg ($25\\% = '
                        '109.7\\text{ kN}\\cdot\\text{m}, d = 270$) $\\to$ $962\\text{ mm}^2$; Pos ($40\\% = '
                        '130.4\\text{ kN}\\cdot\\text{m}$) $\\to$ $1150\\text{ mm}^2$ ($354\\text{ mm}^2/\\text{m} < '
                        '360\\text{ min}$) $\\implies$ <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ '
                        'mm}^2/\\text{m}$) top &amp; bottom.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Two-Way Punching '
                        'Shear Check ($\\tau_c = 0.25\\sqrt{20} = 1.118\\text{ N/mm}^2$):</strong><br>&bull; Interior '
                        'Column (Plane 1): $b_0 = \\pi(1000 + 415) = 4445\\text{ mm}$, $V_u = 25.5(42.25 - 1.57) = '
                        '1037.3\\text{ kN} \\implies \\tau_v = \\frac{1037300}{4445 \\times 415} = 0.562\\text{ '
                        'N/mm}^2 < 1.118\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Final Answer:</strong> CS Int. Neg '
                        '<strong>12 mm @ 180 mm c/c</strong>, CS Ext. Neg &amp; Pos <strong>12 mm @ 200 mm '
                        'c/c</strong>, MS <strong>10 mm @ 200 mm c/c</strong>. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Without an edge spandrel beam, '
                        '100% of exterior negative moment ($0.26 M_0$) is assigned to the column strip and anchored '
                        'directly into the edge column.</div>',
  'id': 'rcc_2025_q5_b',
  'is_or': True,
  'marks': 14,
  'obe': {'bl': 'BL4', 'co': 'CO5', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.5 (b) [OR]',
  'qno': 'Q.5 (b) [OR]',
  'question': 'Design the exterior panel of a flat slab with panel size 6.5 m x 6.5 m. The slab thickness is 300 mm '
              'and the drop panel is 3 m x 3 m with a thickness of 450 mm. The building is braced. Column diameter = '
              '700 mm and column head diameter = 1000 mm. Live load = 7.5 kN/m^2. Assume M20 concrete and Fe500 steel. '
              'Sketch the reinforcement details for the column strip and middle strip.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Exterior Panel '
              'Direct Design Method" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Exterior Panel Moment Split (-0.26, +0.52, -0.70 M0) & Strip '
              'Detailing</span></div><div class="sol-diagram-box"><img src="/images/rcc/flat_slab_strips_shear.svg" '
              'alt="Critical Shear Planes in Flat Slab" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Column Strip, Middle Strip & Two-Way Punching Shear '
              'Planes</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Panel Data &amp; Factored Load (M20, Fe 500):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_1 = L_2 = 6.5\\text{ m}$, '
              'Slab $t_s = 300\\text{ mm}$ ($d_{slab} = 270\\text{ mm}$), Drop $3.0\\text{ m} \\times 3.0\\text{ m} '
              '\\times 450\\text{ mm}$ ($d_{drop} = 415\\text{ mm}$), $D_{col} = 700\\text{ mm}$, $D_c = 1000\\text{ '
              'mm}$ ($1.0\\text{ m}$), Braced frame.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Loads:</strong> Slab SW ($0.30 \\times 25 = 7.50$) + '
              'Drop avg ($\\frac{0.15 \\times 25 \\times 9}{6.5^2} = 0.80$) + Finish ($1.20$) + LL ($7.50$) $= '
              '17.00\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 17.0 = 25.50\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Stiffness Ratio ($\\alpha_c$), Static Moment $M_0$ &amp; Exterior '
              'Panel Split:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Column-to-Slab Stiffness Ratio '
              '($\\alpha_c$):</strong><br>&bull; Equivalent square column side: $D_1 = \\sqrt{\\frac{\\pi}{4} D^2} = '
              '\\sqrt{\\frac{\\pi}{4}(700^2)} = 620.4\\text{ mm} \\implies I_c = \\frac{620.4^4}{12} = 1.235 \\times '
              '10^{10}\\text{ mm}^4$.<br>&bull; Slab strip inertia ($l_2 = 6500\\text{ mm}, t_s = 300\\text{ mm}$): '
              '$I_s = \\frac{6500 \\times 300^3}{12} = 1.463 \\times 10^{10}\\text{ mm}^4$.<br>&bull; Taking typical '
              'floor height $l_c = 3.5\\text{ m}$ (upper + lower columns, $K_c = 2 \\times \\frac{4 E I_c}{l_c}$, $K_s '
              '= \\frac{4 E I_s}{l_1}$):\n'
              '    $$\\alpha_c = \\frac{\\Sigma K_c}{\\Sigma K_s} = \\frac{2 \\times (1.235 / 3.5)}{(1.463 / 6.5)} = '
              '\\frac{0.706}{0.225} = 3.14$$\n'
              '    Since $w_d / w_l = 8.3 / 7.5 = 1.11 \\approx 1.0$, $\\alpha_{c, min} \\approx 0.7 < \\alpha_c '
              '\\implies$ no positive moment increase needed ($\\beta_0 = 1.0$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Clear Span &amp; $M_0$:</strong> $L_n = 6.5 - 1.0 = '
              '5.5\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m}$ [OK].\n'
              '    $$W = 25.5 \\times 6.5 \\times 5.5 = 911.63\\text{ kN}, \\quad M_0 = \\frac{911.63 \\times 5.5}{8} '
              '= 626.74\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Longitudinal Split (Exterior Span, Edge Unrestrained '
              '/ No Edge Beam):</strong><br>&bull; Exterior Negative: $M_{ext,-} = 0.26 M_0 = 162.95\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; Positive Span Moment: $M_{pos} = 0.52 M_0 = 325.90\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; Interior Negative: $M_{int,-} = 0.70 M_0 = 438.72\\text{ '
              'kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Column &amp; Middle Strip Steel + Punching Shear Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Strip Reinforcement (Width $= 3.25\\text{ m}$ each, '
              '$f_{ck} = 20, f_y = 500$):</strong><br>&bull; CS Interior Neg ($75\\% = 329.0\\text{ '
              'kN}\\cdot\\text{m}, d = 415$): $A_{st} = 1894\\text{ mm}^2$ ($583\\text{ mm}^2/\\text{m}$) $\\implies$ '
              '<strong>12 mm @ 180 mm c/c</strong> ($628\\text{ mm}^2/\\text{m}$).<br>&bull; CS Exterior Neg ($100\\% '
              '= 162.95\\text{ kN}\\cdot\\text{m}, d = 415$): $A_{st} = 918\\text{ mm}^2$ ($282\\text{ mm}^2/\\text{m} '
              '< 0.12\\% = 540$) $\\implies$ <strong>12 mm @ 200 mm c/c</strong> ($565\\text{ mm}^2/\\text{m}$) '
              'anchored $L_d$ into column.<br>&bull; CS Positive ($60\\% = 195.5\\text{ kN}\\cdot\\text{m}, d = 270$): '
              '$A_{st} = 1756\\text{ mm}^2$ ($540\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 200 mm '
              'c/c</strong> ($565\\text{ mm}^2/\\text{m}$).<br>&bull; Middle Strip: Neg ($25\\% = 109.7\\text{ '
              'kN}\\cdot\\text{m}, d = 270$) $\\to$ $962\\text{ mm}^2$; Pos ($40\\% = 130.4\\text{ '
              'kN}\\cdot\\text{m}$) $\\to$ $1150\\text{ mm}^2$ ($354\\text{ mm}^2/\\text{m} < 360\\text{ min}$) '
              '$\\implies$ <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ mm}^2/\\text{m}$) top &amp; bottom.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Two-Way Punching Shear Check '
              '($\\tau_c = 0.25\\sqrt{20} = 1.118\\text{ N/mm}^2$):</strong><br>&bull; Interior Column (Plane 1): $b_0 '
              '= \\pi(1000 + 415) = 4445\\text{ mm}$, $V_u = 25.5(42.25 - 1.57) = 1037.3\\text{ kN} \\implies \\tau_v '
              '= \\frac{1037300}{4445 \\times 415} = 0.562\\text{ N/mm}^2 < 1.118\\text{ N/mm}^2$ [Safe].<br>&bull; '
              '<strong>Final Answer:</strong> CS Int. Neg <strong>12 mm @ 180 mm c/c</strong>, CS Ext. Neg &amp; Pos '
              '<strong>12 mm @ 200 mm c/c</strong>, MS <strong>10 mm @ 200 mm c/c</strong>. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Without an edge spandrel beam, 100% of '
              'exterior negative moment ($0.26 M_0$) is assigned to the column strip and anchored directly into the '
              'edge column.</div>',
  'topic': 'Flat Slab Exterior Panel Design',
  'topic_id': 'rcc_flat_slab_exterior_panel',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2025},
 {'bl': 'BL3',
  'cluster_id': 'rcc_intze_tank_superstructure',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze '
                        'Overhead Water Tank 11 m x 5 m Complete Cross Section" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Intze Overhead Tank — All 8 Structural Components '
                        '& Balanced Thrust Flow</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section '
                        'Structural Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Detailed Vertical Half-Section Showing Dome, Wall, Ring '
                        'Beams & Cone Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_girder_columns_book.png" alt="Intze Bottom Circular Girder and '
                        'Column Details" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Circular Girder Sections, Closed Torsion Stirrups & '
                        'Column Bracings</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Materials:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Cylindrical wall $D = '
                        '11.0\\text{ m}$ ($R_1 = 5.5\\text{ m}$), $H = 5.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome '
                        '$h_1 = 2.0\\text{ m} \\implies R_{top} = \\frac{5.5^2+2^2}{4} = 8.56\\text{ m}$ ($\\theta_1 = '
                        '40.0^\\circ$). Conical dome $D = 11\\text{ m}$ to $D_0 = 7.0\\text{ m}$, $H_c = 2.0\\text{ m} '
                        '\\implies \\alpha = 45^\\circ, L_c = 2.828\\text{ m}$. Bottom dome $h_2 = 1.6\\text{ m} '
                        '\\implies R_{bot} = 4.628\\text{ m}$ ($\\theta_2 = 49.13^\\circ$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 '
                        'steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Superstructure Design (Component by Component):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Top Spherical Dome ($t_1 = 100\\text{ '
                        'mm}$):</strong><br>&bull; Total load $w = (0.10 \\times 25) + 1.5 = 4.0\\text{ kN/m}^2$. '
                        'Meridional thrust $T_1 = \\frac{4.0 \\times 8.56}{1 + \\cos 40^\\circ} = 19.39\\text{ '
                        'kN/m}$.<br>&bull; Stress $\\sigma = 0.194\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. '
                        'Provide min mesh ($0.24\\%$) <strong>8 mm dia @ 180 mm c/c</strong> both ways.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times '
                        '350\\text{ mm}$):</strong><br>&bull; Horizontal thrust $H_1 = T_1 \\cos 40^\\circ = '
                        '14.85\\text{ kN/m} \\implies$ Hoop tension $T = 14.85 \\times 5.5 = 81.68\\text{ '
                        'kN}$.<br>&bull; Steel $A_{st} = \\frac{81680}{130} = 628\\text{ mm}^2 \\implies$ Provide '
                        '<strong>4 nos. 16 mm dia bars</strong> ($804\\text{ mm}^2$) with 8 mm stirrups @ 200 mm '
                        'c/c.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 5.0\\text{ m}, D = '
                        '11.0\\text{ m}, t = 200\\text{ mm}$):</strong><br>&bull; Max hoop tension at base: $T_{max} = '
                        '10 \\times 5.0 \\times 5.5 = 275.0\\text{ kN/m} \\implies A_{st} = \\frac{275000}{130} = '
                        '2115\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>16 mm dia hoops @ 180 mm c/c</strong> '
                        'on both faces ($2234\\text{ mm}^2/\\text{m}$); vertical bars <strong>10 mm @ 200 mm '
                        'c/c</strong> both faces.<br>&bull; Concrete stress check: $\\sigma_{ct} = '
                        '\\frac{275000}{200000 + 10(2234)} = 1.237\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe &amp; '
                        'Watertight].</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Bottom Ring Beam ($B_2$ at Wall-Cone '
                        'Junction, $300 \\times 300\\text{ mm}$):</strong><br>&bull; Outward water pressure at '
                        'junction $p = 50\\text{ kN/m}^2$ + outward component from cone; provide <strong>6 nos. 16 mm '
                        'dia bars</strong> ($1206\\text{ mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">5.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}, '
                        '\\phi_0 = 45^\\circ$ with vertical):</strong><br>&bull; Cumulative load at bottom of cone '
                        '($W_1 + W_2 + W_3 + W_4 + W_5 + W_{water,cone}$) $= 5423.8\\text{ kN}$.<br>&bull; Meridional '
                        'thrust $T_m = \\frac{5423.8}{\\pi \\times 7.0 \\times \\cos 45^\\circ} = 348.7\\text{ kN/m} '
                        '\\implies \\sigma_c = 1.39\\text{ N/mm}^2 < 8.5\\text{ N/mm}^2$ [Safe].<br>&bull; Hoop '
                        "tension using conical equilibrium formula $P_0' = \\left(\\frac{p}{\\cos\\phi_0} + q "
                        "\\tan\\phi_0\\right)\\frac{D'}{2}$ (at mid-slope $D' = 9.0\\text{ m}, p = 60\\text{ kN/m}^2, "
                        'q = 6.25\\text{ kN/m}^2$):\n'
                        "    $$P_0' = (60\\sqrt{2} + 6.25 \\times 1) \\times 4.5 = 410.0\\text{ kN/m} \\implies A_{st} "
                        '= \\frac{410000}{130} = 3154\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm hoops @ 120 mm c/c</strong> on both faces ($3351\\text{ '
                        'mm}^2/\\text{m}$) + <strong>12 mm @ 150 mm c/c</strong> along slope.</li>\n'
                        '  <li><span class="sol-item-num">6.</span> <strong>Bottom Spherical Dome ($t_b = 160\\text{ '
                        'mm}, R_{bot} = 4.63\\text{ m}$):</strong><br>&bull; Total vertical load (water $2364.7\\text{ '
                        'kN}$ + dome $186.1\\text{ kN}$) $= 2550.8\\text{ kN}$ ($w = 66.2\\text{ kN/m}^2$).<br>&bull; '
                        'Meridional thrust $T_2 = \\frac{66.2 \\times 4.63}{1 + \\cos 49.13^\\circ} = 185.3\\text{ '
                        'kN/m} \\implies \\sigma_c = 1.16\\text{ N/mm}^2$ [Safe]. Provide <strong>10 mm @ 150 mm '
                        'c/c</strong> both ways.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">7.</span> <strong>Bottom Circular '
                        'Girder ($B_3$ over 8 Columns at $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Net inward thrust '
                        '$H_{net} = 246.6 - 100.4 = 146.2\\text{ kN/m} \\implies$ Hoop compression $C = 511.7\\text{ '
                        'kN}$.<br>&bull; <strong>Final Answer:</strong> Girder size <strong>$500\\text{ mm} \\times '
                        '900\\text{ mm}$</strong> with <strong>8 nos. 25 mm dia bars</strong>, 4 nos. 16 mm side-face '
                        'bars, and 10 mm 4-legged stirrups @ 150 mm c/c. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> The conical-spherical junction '
                        'reduces net ring compression by over 40% because inward conical thrust counteracts outward '
                        'dome thrust.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze Overhead '
              'Water Tank 11 m x 5 m Complete Cross Section" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Intze Overhead Tank — All 8 Structural Components & Balanced Thrust '
              'Flow</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section Structural '
              'Reinforcement" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Detailed Vertical Half-Section Showing Dome, Wall, Ring Beams & Cone Reinforcement</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/book/intze_girder_columns_book.png" alt="Intze Bottom '
              'Circular Girder and Column Details" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Girder Sections, Closed Torsion Stirrups & Column '
              'Bracings</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Materials:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Cylindrical wall $D = '
              '11.0\\text{ m}$ ($R_1 = 5.5\\text{ m}$), $H = 5.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome $h_1 = '
              '2.0\\text{ m} \\implies R_{top} = \\frac{5.5^2+2^2}{4} = 8.56\\text{ m}$ ($\\theta_1 = 40.0^\\circ$). '
              'Conical dome $D = 11\\text{ m}$ to $D_0 = 7.0\\text{ m}$, $H_c = 2.0\\text{ m} \\implies \\alpha = '
              '45^\\circ, L_c = 2.828\\text{ m}$. Bottom dome $h_2 = 1.6\\text{ m} \\implies R_{bot} = 4.628\\text{ '
              'm}$ ($\\theta_2 = 49.13^\\circ$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{cbc} = '
              '8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = '
              '130\\text{ N/mm}^2$ on liquid face).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Superstructure Design (Component by Component):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Top Spherical Dome ($t_1 = 100\\text{ '
              'mm}$):</strong><br>&bull; Total load $w = (0.10 \\times 25) + 1.5 = 4.0\\text{ kN/m}^2$. Meridional '
              'thrust $T_1 = \\frac{4.0 \\times 8.56}{1 + \\cos 40^\\circ} = 19.39\\text{ kN/m}$.<br>&bull; Stress '
              '$\\sigma = 0.194\\text{ N/mm}^2 \\ll 8.5\\text{ N/mm}^2$ [Safe]. Provide min mesh ($0.24\\%$) <strong>8 '
              'mm dia @ 180 mm c/c</strong> both ways.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times 350\\text{ '
              'mm}$):</strong><br>&bull; Horizontal thrust $H_1 = T_1 \\cos 40^\\circ = 14.85\\text{ kN/m} \\implies$ '
              'Hoop tension $T = 14.85 \\times 5.5 = 81.68\\text{ kN}$.<br>&bull; Steel $A_{st} = \\frac{81680}{130} = '
              '628\\text{ mm}^2 \\implies$ Provide <strong>4 nos. 16 mm dia bars</strong> ($804\\text{ mm}^2$) with 8 '
              'mm stirrups @ 200 mm c/c.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 5.0\\text{ m}, D = '
              '11.0\\text{ m}, t = 200\\text{ mm}$):</strong><br>&bull; Max hoop tension at base: $T_{max} = 10 '
              '\\times 5.0 \\times 5.5 = 275.0\\text{ kN/m} \\implies A_{st} = \\frac{275000}{130} = 2115\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; Provide <strong>16 mm dia hoops @ 180 mm c/c</strong> on both faces '
              '($2234\\text{ mm}^2/\\text{m}$); vertical bars <strong>10 mm @ 200 mm c/c</strong> both '
              'faces.<br>&bull; Concrete stress check: $\\sigma_{ct} = \\frac{275000}{200000 + 10(2234)} = '
              '1.237\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe &amp; Watertight].</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Bottom Ring Beam ($B_2$ at Wall-Cone Junction, $300 '
              '\\times 300\\text{ mm}$):</strong><br>&bull; Outward water pressure at junction $p = 50\\text{ kN/m}^2$ '
              '+ outward component from cone; provide <strong>6 nos. 16 mm dia bars</strong> ($1206\\text{ '
              'mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">5.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}, \\phi_0 = '
              '45^\\circ$ with vertical):</strong><br>&bull; Cumulative load at bottom of cone ($W_1 + W_2 + W_3 + W_4 '
              '+ W_5 + W_{water,cone}$) $= 5423.8\\text{ kN}$.<br>&bull; Meridional thrust $T_m = \\frac{5423.8}{\\pi '
              '\\times 7.0 \\times \\cos 45^\\circ} = 348.7\\text{ kN/m} \\implies \\sigma_c = 1.39\\text{ N/mm}^2 < '
              "8.5\\text{ N/mm}^2$ [Safe].<br>&bull; Hoop tension using conical equilibrium formula $P_0' = "
              "\\left(\\frac{p}{\\cos\\phi_0} + q \\tan\\phi_0\\right)\\frac{D'}{2}$ (at mid-slope $D' = 9.0\\text{ "
              'm}, p = 60\\text{ kN/m}^2, q = 6.25\\text{ kN/m}^2$):\n'
              "    $$P_0' = (60\\sqrt{2} + 6.25 \\times 1) \\times 4.5 = 410.0\\text{ kN/m} \\implies A_{st} = "
              '\\frac{410000}{130} = 3154\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm hoops @ 120 mm c/c</strong> on both faces ($3351\\text{ mm}^2/\\text{m}$) + '
              '<strong>12 mm @ 150 mm c/c</strong> along slope.</li>\n'
              '  <li><span class="sol-item-num">6.</span> <strong>Bottom Spherical Dome ($t_b = 160\\text{ mm}, '
              'R_{bot} = 4.63\\text{ m}$):</strong><br>&bull; Total vertical load (water $2364.7\\text{ kN}$ + dome '
              '$186.1\\text{ kN}$) $= 2550.8\\text{ kN}$ ($w = 66.2\\text{ kN/m}^2$).<br>&bull; Meridional thrust $T_2 '
              '= \\frac{66.2 \\times 4.63}{1 + \\cos 49.13^\\circ} = 185.3\\text{ kN/m} \\implies \\sigma_c = '
              '1.16\\text{ N/mm}^2$ [Safe]. Provide <strong>10 mm @ 150 mm c/c</strong> both ways.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">7.</span> <strong>Bottom Circular Girder ($B_3$ '
              'over 8 Columns at $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Net inward thrust $H_{net} = 246.6 - 100.4 '
              '= 146.2\\text{ kN/m} \\implies$ Hoop compression $C = 511.7\\text{ kN}$.<br>&bull; <strong>Final '
              'Answer:</strong> Girder size <strong>$500\\text{ mm} \\times 900\\text{ mm}$</strong> with <strong>8 '
              'nos. 25 mm dia bars</strong>, 4 nos. 16 mm side-face bars, and 10 mm 4-legged stirrups @ 150 mm c/c. '
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> The conical-spherical junction reduces net '
              'ring compression by over 40% because inward conical thrust counteracts outward dome thrust.</div>',
  'topic': 'Intze Water Tank Complete Superstructure Design',
  'topic_id': 'rcc_intze_tank_superstructure',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_square_bunker_design',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC '
                        'Square Bunker 1000 kN Cement Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Square Bunker Elevation & Horizontal Frame + Hopper '
                        'Reinforcement Detail</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Section Showing Top '
                        'Rib Junction Beam and Hopper Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Square Bunker Section at Support & Mid-Span — Top Rib, '
                        'Junction Beam & Hopper Bars</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/earth_pressure_surcharge_wt.png" alt="Lateral Earth Pressure Diagram '
                        'with Surcharge" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Lateral Pressure Distribution under Surcharged Fill '
                        'Conditions</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Bunker Volume, Dimensions &amp; Lateral Pressure '
                        'Coefficient:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Required Volume:</strong> Weight $W = '
                        '1000\\text{ kN}$, Cement unit weight $\\gamma = 14.6\\text{ kN/m}^3 \\implies V = '
                        '\\frac{1000}{14.6} = 68.49\\text{ m}^3$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Friction &amp; Surcharge:</strong> $\\mu = '
                        '\\tan\\phi = 0.321 \\implies \\phi = 17.8^\\circ$; Surcharge angle $\\beta = 20^\\circ$. '
                        "Since Rankine's surcharged theory requires $\\beta \\le \\phi$, taking limiting surcharge "
                        '$\\beta \\approx \\phi = 20^\\circ$ gives:\n'
                        '    $$K_a = \\cos\\beta = \\cos 20^\\circ = 0.940$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Plan &amp; Hopper Proportions:</strong> '
                        'Adopt square plan $a \\times a = 3.6\\text{ m} \\times 3.6\\text{ m}$ ($A = 12.96\\text{ '
                        'm}^2$), discharge opening $0.5\\text{ m} \\times 0.5\\text{ m}$, hopper slope $\\theta = '
                        '45^\\circ$:\n'
                        '    $$h_h = \\frac{3.6 - 0.5}{2} = 1.55\\text{ m}, \\quad V_{hopper} = \\frac{1.55}{3}(3.6^2 '
                        '+ 0.5^2 + 3.6 \\times 0.5) = 7.76\\text{ m}^3$$\n'
                        '    $$V_{surcharge} = \\frac{1}{3}(3.6^2)(1.8 \\tan 20^\\circ) = 2.83\\text{ m}^3 \\implies '
                        'V_{vert} = 68.49 - 7.76 - 2.83 = 57.90\\text{ m}^3$$\n'
                        '    $$\\text{Vertical Wall Height } H_v = \\frac{57.90}{12.96} = 4.47\\text{ m} \\approx '
                        '4.5\\text{ m}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Lateral Pressures, Moments &amp; Direct Tension:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Horizontal Pressure at Base of '
                        'Vertical Wall ($H_v = 4.5\\text{ m}$):</strong>\n'
                        '    $$p_h = K_a \\gamma H_v = 0.940 \\times 14.6 \\times 4.5 = 61.76\\text{ kN/m}^2$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Frame Moments &amp; Direct '
                        'Tension ($a = 3.6\\text{ m}$):</strong><br>&bull; Corner support moment: $M_{corner} = '
                        '\\frac{p_h a^2}{12} = \\frac{61.76 \\times 3.6^2}{12} = 66.70\\text{ '
                        'kN}\\cdot\\text{m/m}$.<br>&bull; Mid-span positive moment: $M_{mid} = \\frac{p_h a^2}{24} = '
                        '33.35\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Direct wall tension: $T = p_h \\frac{a}{2} = '
                        '61.76 \\times 1.8 = 111.17\\text{ kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Wall Thickness, Steel Design &amp; Hopper Bottom (M25, '
                        'Fe 415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness:</strong> $d_{req} = '
                        '\\sqrt{\\frac{66.70 \\times 10^6}{1000 \\times 1.53}} = 208.8\\text{ mm} \\implies$ Adopt '
                        '<strong>$D = 260\\text{ mm}$ ($d = 220\\text{ mm}$)</strong>.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Corner Negative Steel (Inner '
                        'Face):</strong>\n'
                        '    $$A_{st, corner} = \\frac{66.70 \\times 10^6 - 111.17 \\times 10^3(0.09)}{130 \\times '
                        '0.861 \\times 220} + \\frac{111.17 \\times 10^3}{130} = 2301 + 855 = 3156\\text{ '
                        'mm}^2/\\text{m}$$\n'
                        '    Provide <strong>20 mm dia bars @ 100 mm c/c</strong> ($3142\\text{ mm}^2/\\text{m}$ — or '
                        '$16\\text{ mm @ 125 mm}$ in 2 layers) with $150 \\times 150\\text{ mm}$ corner '
                        'haunches.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Mid-Span Outer Steel:</strong> $A_{st, '
                        'mid} = \\frac{33.35 \\times 10^6 - 10 \\times 10^6}{130 \\times 0.861 \\times 220} + 855 = '
                        '1804\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia bars @ 110 mm c/c</strong> '
                        '($1827\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical, Ribs '
                        '&amp; Hopper Steel Summary:</strong><br>&bull; Vertical distribution steel ($0.24\\%$) $= '
                        '624\\text{ mm}^2/\\text{m} \\implies$ <strong>10 mm @ 200 mm c/c</strong> both '
                        'faces.<br>&bull; <strong>Top Rib ($300 \\times 300\\text{ mm}$) &amp; Junction Beam ($400 '
                        '\\times 400\\text{ mm}$):</strong> Nominal 4 nos. 12 mm bars + 6 mm stirrups @ 200 mm '
                        'c/c.<br>&bull; <strong>Final Answer:</strong> Wall thickness <strong>$260\\text{ '
                        'mm}$</strong>, Hopper slab <strong>$180\\text{ mm}$</strong> with <strong>16 mm @ 140 mm '
                        'c/c</strong> horizontal bars and <strong>12 mm @ 150 mm c/c</strong> sloping hanging steel. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Cement packs tightly under '
                        'overburden pressure; steep hopper slopes ($\\ge 45^\\circ\\text{–}55^\\circ$) and smooth '
                        'liners prevent rat-holing and arching.</div>',
  'id': 'rcc_2024_q1_or1_a',
  'is_or': True,
  'marks': 20,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 (a) [OR 1]',
  'qno': 'Q.1 (a) [OR 1]',
  'question': 'Design a RCC square bunker to store 1000 kN of cement surcharged at 20°. The density of cement is 14.6 '
              'kN/m³ and its coefficient of internal friction is 0.321. Sketch the reinforcement detail.',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC Square Bunker '
              '1000 kN Cement Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Square Bunker Elevation & Horizontal Frame + Hopper Reinforcement '
              'Detail</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Section Showing Top Rib '
              'Junction Beam and Hopper Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Square Bunker Section at Support & Mid-Span — Top Rib, Junction '
              'Beam & Hopper Bars</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/earth_pressure_surcharge_wt.png" alt="Lateral Earth Pressure Diagram with '
              'Surcharge" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Lateral '
              'Pressure Distribution under Surcharged Fill Conditions</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Bunker Volume, Dimensions &amp; Lateral Pressure '
              'Coefficient:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Required Volume:</strong> Weight $W = 1000\\text{ '
              'kN}$, Cement unit weight $\\gamma = 14.6\\text{ kN/m}^3 \\implies V = \\frac{1000}{14.6} = 68.49\\text{ '
              'm}^3$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Friction &amp; Surcharge:</strong> $\\mu = '
              '\\tan\\phi = 0.321 \\implies \\phi = 17.8^\\circ$; Surcharge angle $\\beta = 20^\\circ$. Since '
              "Rankine's surcharged theory requires $\\beta \\le \\phi$, taking limiting surcharge $\\beta \\approx "
              '\\phi = 20^\\circ$ gives:\n'
              '    $$K_a = \\cos\\beta = \\cos 20^\\circ = 0.940$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Plan &amp; Hopper Proportions:</strong> Adopt square '
              'plan $a \\times a = 3.6\\text{ m} \\times 3.6\\text{ m}$ ($A = 12.96\\text{ m}^2$), discharge opening '
              '$0.5\\text{ m} \\times 0.5\\text{ m}$, hopper slope $\\theta = 45^\\circ$:\n'
              '    $$h_h = \\frac{3.6 - 0.5}{2} = 1.55\\text{ m}, \\quad V_{hopper} = \\frac{1.55}{3}(3.6^2 + 0.5^2 + '
              '3.6 \\times 0.5) = 7.76\\text{ m}^3$$\n'
              '    $$V_{surcharge} = \\frac{1}{3}(3.6^2)(1.8 \\tan 20^\\circ) = 2.83\\text{ m}^3 \\implies V_{vert} = '
              '68.49 - 7.76 - 2.83 = 57.90\\text{ m}^3$$\n'
              '    $$\\text{Vertical Wall Height } H_v = \\frac{57.90}{12.96} = 4.47\\text{ m} \\approx 4.5\\text{ '
              'm}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Lateral Pressures, Moments &amp; Direct Tension:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Horizontal Pressure at Base of Vertical Wall '
              '($H_v = 4.5\\text{ m}$):</strong>\n'
              '    $$p_h = K_a \\gamma H_v = 0.940 \\times 14.6 \\times 4.5 = 61.76\\text{ kN/m}^2$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Horizontal Frame Moments &amp; Direct Tension ($a = '
              '3.6\\text{ m}$):</strong><br>&bull; Corner support moment: $M_{corner} = \\frac{p_h a^2}{12} = '
              '\\frac{61.76 \\times 3.6^2}{12} = 66.70\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Mid-span positive '
              'moment: $M_{mid} = \\frac{p_h a^2}{24} = 33.35\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Direct wall '
              'tension: $T = p_h \\frac{a}{2} = 61.76 \\times 1.8 = 111.17\\text{ kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Wall Thickness, Steel Design &amp; Hopper Bottom (M25, Fe '
              '415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness:</strong> $d_{req} = '
              '\\sqrt{\\frac{66.70 \\times 10^6}{1000 \\times 1.53}} = 208.8\\text{ mm} \\implies$ Adopt <strong>$D = '
              '260\\text{ mm}$ ($d = 220\\text{ mm}$)</strong>.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Corner Negative Steel (Inner Face):</strong>\n'
              '    $$A_{st, corner} = \\frac{66.70 \\times 10^6 - 111.17 \\times 10^3(0.09)}{130 \\times 0.861 \\times '
              '220} + \\frac{111.17 \\times 10^3}{130} = 2301 + 855 = 3156\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>20 mm dia bars @ 100 mm c/c</strong> ($3142\\text{ mm}^2/\\text{m}$ — or $16\\text{ '
              'mm @ 125 mm}$ in 2 layers) with $150 \\times 150\\text{ mm}$ corner haunches.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Mid-Span Outer Steel:</strong> $A_{st, mid} = '
              '\\frac{33.35 \\times 10^6 - 10 \\times 10^6}{130 \\times 0.861 \\times 220} + 855 = 1804\\text{ '
              'mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia bars @ 110 mm c/c</strong> ($1827\\text{ '
              'mm}^2/\\text{m}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical, Ribs &amp; Hopper '
              'Steel Summary:</strong><br>&bull; Vertical distribution steel ($0.24\\%$) $= 624\\text{ mm}^2/\\text{m} '
              '\\implies$ <strong>10 mm @ 200 mm c/c</strong> both faces.<br>&bull; <strong>Top Rib ($300 \\times '
              '300\\text{ mm}$) &amp; Junction Beam ($400 \\times 400\\text{ mm}$):</strong> Nominal 4 nos. 12 mm bars '
              '+ 6 mm stirrups @ 200 mm c/c.<br>&bull; <strong>Final Answer:</strong> Wall thickness '
              '<strong>$260\\text{ mm}$</strong>, Hopper slab <strong>$180\\text{ mm}$</strong> with <strong>16 mm @ '
              '140 mm c/c</strong> horizontal bars and <strong>12 mm @ 150 mm c/c</strong> sloping hanging steel. '
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Cement packs tightly under overburden '
              'pressure; steep hopper slopes ($\\ge 45^\\circ\\text{–}55^\\circ$) and smooth liners prevent rat-holing '
              'and arching.</div>',
  'topic': 'RCC Square Bunker Design for Cement',
  'topic_id': 'rcc_square_bunker_design',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_bin_lateral_pressure_theories',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Janssen\'s '
                        'Theory Differential Slice Derivation" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Janssen\'s Differential Slice (dh) Force Balance & Wall '
                        'Friction Transfer</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Differential Slice Setup &amp; Assumptions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Slice Geometry:</strong> Consider a thin '
                        'horizontal elemental slice of granular fill of thickness $dh$ at depth $h$ below the top '
                        'surface in a uniform bin of cross-sectional area $A$, perimeter $U$, and hydraulic radius $r '
                        '= \\frac{A}{U}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Janssen\'s Fundamental '
                        'Assumptions:</strong><br>&bull; Vertical pressure $p_v$ is uniform across the horizontal '
                        'cross-section.<br>&bull; Ratio of horizontal to vertical pressure is constant: $K = '
                        '\\frac{p_h}{p_v} \\implies p_h = K p_v$.<br>&bull; Full wall friction is mobilized along the '
                        "perimeter: upward shear stress $\\tau_w = \\mu' p_h$ (where $\\mu' = \\tan\\phi'$).</li>\n"
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Vertical Equilibrium Equation ($\\sum F_v = 0$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Forces Acting on Elemental Slice '
                        '($dh$):</strong><br>&bull; Downward force on top face $= p_v \\cdot A$.<br>&bull; Self-weight '
                        'of granular slice $= w \\cdot A \\cdot dh$ ($w = \\text{unit weight}$).<br>&bull; Upward '
                        'reaction on bottom face $= (p_v + dp_v) \\cdot A$.<br>&bull; Upward wall friction force '
                        "around perimeter $= \\mu' p_h \\cdot U \\cdot dh$.</li>\n"
                        '  <li><span class="sol-item-num">2.</span> <strong>Equating Upward &amp; Downward '
                        'Forces:</strong>\n'
                        "    $$p_v A + w A\\,dh = (p_v + dp_v) A + \\mu' p_h U\\,dh$$\n"
                        '    Canceling $p_v A$ and dividing throughout by $A\\,dh$:\n'
                        "    $$w - \\frac{dp_v}{dh} - \\mu' p_h \\left(\\frac{U}{A}\\right) = 0$$</li>\n"
                        '  <li><span class="sol-item-num">3.</span> <strong>Substituting $r = \\frac{A}{U}$ and $p_h = '
                        'K p_v$:</strong>\n'
                        "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' K}{r} p_v$$</li>\n"
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Integration &amp; Boundary Condition:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Separating Variables &amp; '
                        'Integrating:</strong>\n'
                        "    $$\\int \\frac{dp_v}{w - \\frac{\\mu' K}{r} p_v} = \\int dh \\implies -\\frac{r}{\\mu' K} "
                        "\\ln\\left( w - \\frac{\\mu' K}{r} p_v \\right) = h + C$$</li>\n"
                        '  <li><span class="sol-item-num">2.</span> <strong>Applying Top Surface Boundary Condition '
                        '($h = 0 \\implies p_v = 0$):</strong>\n'
                        "    $$C = -\\frac{r}{\\mu' K} \\ln(w)$$</li>\n"
                        '  <li><span class="sol-item-num">3.</span> <strong>Solving for $p_v$ and Multiplying by '
                        '$K$:</strong>\n'
                        "    $$\\ln\\left( \\frac{w - \\frac{\\mu' K}{r} p_v}{w} \\right) = -\\frac{\\mu' K h}{r} "
                        "\\implies p_v = \\frac{w r}{\\mu' K} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Final Derived '
                        'Expression ($p_h = K p_v$):</strong>\n'
                        "    $$p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right] \\quad "
                        '\\text{[Hence Proved]}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> As $h \\to \\infty$, $e^{-\\mu\' '
                        'K h / r} \\to 0$ and horizontal stress asymptotically caps at $p_{h, max} = \\frac{w '
                        "r}{\\mu'}$.</div>",
  'id': 'rcc_2024_q1_or1_b',
  'is_or': True,
  'marks': 14,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.3.1'},
  'pi': '1.3.1',
  'q_no': 'Q.1 (b) [OR 1]',
  'qno': 'Q.1 (b) [OR 1]',
  'question': "Using Janssen's theory, derive that the horizontal stress intensity for the bin is given by:\n"
              "p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]",
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Janssen\'s Theory '
              'Differential Slice Derivation" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Janssen\'s Differential Slice (dh) Force Balance & Wall Friction '
              'Transfer</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Differential Slice Setup &amp; Assumptions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Slice Geometry:</strong> Consider a thin horizontal '
              'elemental slice of granular fill of thickness $dh$ at depth $h$ below the top surface in a uniform bin '
              'of cross-sectional area $A$, perimeter $U$, and hydraulic radius $r = \\frac{A}{U}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Janssen\'s Fundamental '
              'Assumptions:</strong><br>&bull; Vertical pressure $p_v$ is uniform across the horizontal '
              'cross-section.<br>&bull; Ratio of horizontal to vertical pressure is constant: $K = \\frac{p_h}{p_v} '
              '\\implies p_h = K p_v$.<br>&bull; Full wall friction is mobilized along the perimeter: upward shear '
              "stress $\\tau_w = \\mu' p_h$ (where $\\mu' = \\tan\\phi'$).</li>\n"
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Vertical Equilibrium Equation ($\\sum F_v = 0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Forces Acting on Elemental Slice '
              '($dh$):</strong><br>&bull; Downward force on top face $= p_v \\cdot A$.<br>&bull; Self-weight of '
              'granular slice $= w \\cdot A \\cdot dh$ ($w = \\text{unit weight}$).<br>&bull; Upward reaction on '
              "bottom face $= (p_v + dp_v) \\cdot A$.<br>&bull; Upward wall friction force around perimeter $= \\mu' "
              'p_h \\cdot U \\cdot dh$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Equating Upward &amp; Downward Forces:</strong>\n'
              "    $$p_v A + w A\\,dh = (p_v + dp_v) A + \\mu' p_h U\\,dh$$\n"
              '    Canceling $p_v A$ and dividing throughout by $A\\,dh$:\n'
              "    $$w - \\frac{dp_v}{dh} - \\mu' p_h \\left(\\frac{U}{A}\\right) = 0$$</li>\n"
              '  <li><span class="sol-item-num">3.</span> <strong>Substituting $r = \\frac{A}{U}$ and $p_h = K '
              'p_v$:</strong>\n'
              "    $$\\frac{dp_v}{dh} = w - \\frac{\\mu' K}{r} p_v$$</li>\n"
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Integration &amp; Boundary Condition:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Separating Variables &amp; Integrating:</strong>\n'
              "    $$\\int \\frac{dp_v}{w - \\frac{\\mu' K}{r} p_v} = \\int dh \\implies -\\frac{r}{\\mu' K} "
              "\\ln\\left( w - \\frac{\\mu' K}{r} p_v \\right) = h + C$$</li>\n"
              '  <li><span class="sol-item-num">2.</span> <strong>Applying Top Surface Boundary Condition ($h = 0 '
              '\\implies p_v = 0$):</strong>\n'
              "    $$C = -\\frac{r}{\\mu' K} \\ln(w)$$</li>\n"
              '  <li><span class="sol-item-num">3.</span> <strong>Solving for $p_v$ and Multiplying by $K$:</strong>\n'
              "    $$\\ln\\left( \\frac{w - \\frac{\\mu' K}{r} p_v}{w} \\right) = -\\frac{\\mu' K h}{r} \\implies p_v "
              "= \\frac{w r}{\\mu' K} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right]$$</li>\n"
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Final Derived Expression '
              '($p_h = K p_v$):</strong>\n'
              "    $$p_h = \\frac{w r}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{r}} \\right] \\quad \\text{[Hence "
              'Proved]}$$</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> As $h \\to \\infty$, $e^{-\\mu\' K h / r} '
              "\\to 0$ and horizontal stress asymptotically caps at $p_{h, max} = \\frac{w r}{\\mu'}$.</div>",
  'topic': "Janssen's Horizontal Stress Intensity Derivation",
  'topic_id': 'rcc_bin_lateral_pressure_theories',
  'type': 'Derivation',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_underground_rectangular_tank',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" '
                        'alt="Underground Rectangular Water Tank Loading and Reinforcement Details" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
                        'Underground Rectangular Water Tank — Case A vs Case B Loading and '
                        'Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/earth_pressure_water_table.png" alt="Active Earth Pressure Distribution '
                        'with Groundwater Table at Top Surface" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Lateral Pressure Transition — (a) Dry Backfill vs (b) '
                        'Submerged Soil + Water Table at Ground Level</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/underground_uplift_projection_book.png" alt="Underground Tank Base Slab '
                        'Projection Against Floatation" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Base Slab Projection (x) Mobilizing Soil Overburden '
                        'Weight Against Groundwater Uplift</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Design Data &amp; Critical Loading States:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> $L = 10.0\\text{ '
                        'm}$, $B = 4.0\\text{ m}$, Total Height $H = 3.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m} '
                        '\\implies$ Water depth $h = 3.2\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($f_{ck} '
                        '= 25\\text{ N/mm}^2$, $\\sigma_{cbc} = 8.5\\text{ N/mm}^2$, $\\sigma_{ct} = 1.3\\text{ '
                        'N/mm}^2$, $m = 11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for liquid '
                        'retaining faces).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Soil &amp; Groundwater Parameters (Phase '
                        'Relations + Rankine Method):</strong><br>&bull; Given $\\gamma_d = 17.0\\text{ kN/m}^3$, '
                        '$\\phi = 30^\\circ$, water table at ground level (taking $G = 2.65$, $\\gamma_w = 10\\text{ '
                        'kN/m}^3$):<br>&bull; Void ratio: $e = \\frac{G \\gamma_w}{\\gamma_d} - 1 = \\frac{2.65 '
                        '\\times 10}{17.0} - 1 = 0.559$.<br>&bull; Saturated &amp; submerged unit weights: '
                        '$\\gamma_{sat} = \\frac{(G + e)\\gamma_w}{1 + e} = \\frac{2.65 + 0.559}{1.559} \\times 10 = '
                        "20.58\\text{ kN/m}^3 \\implies \\gamma' = \\gamma_{sat} - \\gamma_w = 10.58\\text{ "
                        'kN/m}^3$.<br>&bull; Rankine active coefficient: $K_a = \\frac{1 - \\sin 30^\\circ}{1 + \\sin '
                        '30^\\circ} = \\frac{1}{3}$.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Aspect Ratio Check:</strong> $\\frac{L}{B} '
                        '= \\frac{10.0}{4.0} = 2.5 > 2.0 \\implies$ Long walls span vertically as cantilevers fixed at '
                        'base raft; short walls span horizontally between long walls (with bottom $1.0\\text{ m}$ '
                        'cantilever).</li>\n'
                        '  <li><span class="sol-item-num">5.</span> <strong>Critical Lateral Pressure Diagrams &amp; '
                        'Thrust Components ($H = 3.5\\text{ m}$):</strong><br>&bull; <strong>Case A (Tank Full, No '
                        'Soil Outside):</strong> $p_w = \\gamma_w h = 10 \\times 3.2 = 32.0\\text{ kN/m}^2$; total '
                        'thrust $P_w = \\frac{1}{2}(32.0)(3.2) = 51.20\\text{ kN/m}$ acting at $\\bar{z}_w = '
                        '\\frac{3.2}{3} = 1.067\\text{ m}$ above base.<br>&bull; <strong>Case B (Tank Empty, Submerged '
                        'Backfill + Water Table at G.L.):</strong><br>&nbsp;&nbsp;(i) Effective soil pressure at base: '
                        "$p_{a1} = K_a \\gamma' H = \\frac{1}{3} \\times 10.58 \\times 3.5 = 12.34\\text{ kN/m}^2 "
                        '\\implies P_1 = \\frac{1}{2}(12.34)(3.5) = 21.60\\text{ kN/m}$ at $z_1 = \\frac{3.5}{3} = '
                        '1.167\\text{ m}$.<br>&nbsp;&nbsp;(ii) Hydrostatic water pressure at base: $p_{a2} = \\gamma_w '
                        'H = 10 \\times 3.5 = 35.00\\text{ kN/m}^2 \\implies P_2 = \\frac{1}{2}(35.00)(3.5) = '
                        '61.25\\text{ kN/m}$ at $z_2 = \\frac{3.5}{3} = 1.167\\text{ m}$.<br>&bull; Total external '
                        'thrust $P_{ext} = P_1 + P_2 = 82.85\\text{ kN/m}$ acting at $\\bar{z} = 1.167\\text{ m}$ '
                        'above base ($p_{ext} = 47.34\\text{ kN/m}^2$). Case B governs!</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Long Wall Design ($L = 10\\text{ m}$, Vertical '
                        'Cantilever):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Bending Moments at Base ($\\sum '
                        'P_i z_i$):</strong><br>&bull; Case B (Tank Empty, Inward Bending):\n'
                        '    $$M_{cant, B} = P_1 z_1 + P_2 z_2 = (21.60 + 61.25) \\times 1.167 = 96.69\\text{ '
                        'kN}\\cdot\\text{m/m}$$<br>&bull; Case A (Tank Full, Outward Bending):\n'
                        '    $$M_{cant, A} = P_w \\cdot \\bar{z}_w = 51.20 \\times 1.067 = 54.63\\text{ '
                        'kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness Sizing (M25, $\\sigma_{cbc} '
                        '= 8.5, \\sigma_{st} = 130, m = 11$):</strong><br>&bull; Balanced factors: $k = \\frac{11 '
                        '\\times 8.5}{11 \\times 8.5 + 130} = 0.418$, $j = 0.861$, $Q = '
                        '\\frac{1}{2}(8.5)(0.418)(0.861) = 1.53\\text{ N/mm}^2$.<br>&bull; Required effective depth: '
                        '$d_{req} = \\sqrt{\\frac{96.69 \\times 10^6}{1000 \\times 1.53}} = 251.4\\text{ mm}$. Adopt '
                        '<strong>$D = 350\\text{ mm}$ ($d = 310\\text{ mm}$, cover $= 30\\text{–}35\\text{ '
                        'mm}$)</strong>.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Vertical Reinforcement on Inner Face (for '
                        'Case B, $M = 96.69\\text{ kN}\\cdot\\text{m/m}$):</strong>\n'
                        '    $$A_{st, inner} = \\frac{96.69 \\times 10^6}{130 \\times 0.861 \\times 310} = 2787\\text{ '
                        'mm}^2/\\text{m}$$\n'
                        '    Provide <strong>20 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 2856\\text{ '
                        'mm}^2/\\text{m}$) on inner face (50% curtailed at $1.75\\text{ m}$ height).</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Vertical Reinforcement on Outer Face (for '
                        'Case A, $M = 54.63\\text{ kN}\\cdot\\text{m/m}$):</strong>\n'
                        '    $$A_{st, outer} = \\frac{54.63 \\times 10^6}{130 \\times 0.861 \\times 310} = 1575\\text{ '
                        'mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm dia vertical bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
                        'mm}^2/\\text{m}$) on outer face.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Short Wall Design ($B = 4.0\\text{ m}$, Horizontal Span) '
                        '&amp; Uplift Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Bending in Short Wall (at '
                        '$1.0\\text{ m}$ above base, depth $y = 2.5\\text{ m}$):</strong><br>&bull; Case B external '
                        'lateral pressure: $p_{e, 2.5} = \\left(\\frac{1}{3} \\times 10.58 + 10\\right) \\times 2.5 = '
                        '33.82\\text{ kN/m}^2$.<br>&bull; Corner support moment: $M_{corner} = \\frac{p B^2}{12} = '
                        '\\frac{33.82 \\times 4.0^2}{12} = 45.09\\text{ kN}\\cdot\\text{m/m}$ (inner face '
                        'tension).<br>&bull; Mid-span moment: $M_{mid} = \\frac{p B^2}{24} = 22.55\\text{ '
                        'kN}\\cdot\\text{m/m}$ (outer face tension).<br>&bull; Steel required at corners: $A_{st} = '
                        '\\frac{45.09 \\times 10^6}{130 \\times 0.861 \\times 310} = 1300\\text{ mm}^2/\\text{m} '
                        '\\implies$ Provide <strong>16 mm dia horizontal bars @ 150 mm c/c</strong> ($1340\\text{ '
                        'mm}^2/\\text{m}$) at corners and <strong>12 mm @ 150 mm c/c</strong> at mid-span.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Check Against Floatation &amp; Anti-Uplift '
                        'Base Projection ($x$):</strong><br>&bull; Base slab thickness $= 450\\text{ mm} \\implies$ '
                        'Water head at bottom of raft $H_1 = 3.5 + 0.45 = 3.95\\text{ m}$. Uplift pressure $p_u = '
                        '\\gamma_w H_1 = 39.5\\text{ kN/m}^2$.<br>&bull; Weight of tank without projection ($B_0 = 4.0 '
                        '+ 0.70 = 4.70\\text{ m}, L_0 = 10.70\\text{ m}$): Walls $2(10.35 + 4.35)(3.5)(0.35)(25) = '
                        '900.4\\text{ kN}$; Base raft $10.70 \\times 4.70 \\times 0.45 \\times 25 = 565.8\\text{ kN} '
                        '\\implies W_0 = 1466.2\\text{ kN}$.<br>&bull; Upward buoyancy on footprint: $F_{buoy} = 10.70 '
                        '\\times 4.70 \\times 39.5 = 1986.5\\text{ kN} > 1466.2\\text{ kN}$ (would float without '
                        'projection!).<br>&bull; Providing base projection $x$ all round to mobilize soil weight '
                        '$W_{soil} \\approx 2(L_0 + B_0) x H \\gamma_{sat}$:<br>&nbsp;&nbsp;$W_{soil} = 2(10.7 + '
                        '4.7)(x)(3.5)(20.58) = 2218.5 x\\text{ kN}$, Slab projection weight $= 346.5 x\\text{ kN}$, '
                        'while added uplift $= 39.5(30.8 x) = 1216.6 x\\text{ kN}$ (ignoring '
                        '$4x^2$):<br>&nbsp;&nbsp;Equating $1466.2 + (2218.5 + 346.5) x = 1.15(1986.5 + 1216.6 x) '
                        '\\implies 1165.9 x = 818.3 \\implies x \\approx 0.70\\text{ m}$ [Safe against '
                        'Floatation].</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final '
                        'Summary:</strong> Long &amp; short walls <strong>$350\\text{ mm}$ thick</strong>; Long wall '
                        'inner face <strong>20 mm @ 110 mm c/c</strong>, outer face <strong>16 mm @ 125 mm '
                        'c/c</strong>; Base slab $450\\text{ mm}$ thick with anti-floatation toe projection. [Safe '
                        '&amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> When groundwater reaches ground '
                        'level, the combined submerged earth plus full hydrostatic water pressure ($46.67\\text{ '
                        'kN/m}^2$) is nearly 2.5 times dry earth pressure ($18.9\\text{ kN/m}^2$).</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Underground '
              'Rectangular Water Tank Loading and Reinforcement Details" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Figure: Underground Rectangular Water Tank — Case A vs Case B '
              'Loading and Reinforcement</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/earth_pressure_water_table.png" alt="Active Earth Pressure Distribution with '
              'Groundwater Table at Top Surface" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Lateral Pressure Transition — (a) Dry Backfill vs (b) Submerged '
              'Soil + Water Table at Ground Level</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/underground_uplift_projection_book.png" alt="Underground Tank Base Slab '
              'Projection Against Floatation" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Base Slab Projection (x) Mobilizing Soil Overburden Weight Against '
              'Groundwater Uplift</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Design Data &amp; Critical Loading States:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> $L = 10.0\\text{ m}$, $B = '
              '4.0\\text{ m}$, Total Height $H = 3.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ Water depth '
              '$h = 3.2\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($f_{ck} = '
              '25\\text{ N/mm}^2$, $\\sigma_{cbc} = 8.5\\text{ N/mm}^2$, $\\sigma_{ct} = 1.3\\text{ N/mm}^2$, $m = '
              '11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for liquid retaining faces).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Soil &amp; Groundwater Parameters (Phase Relations + '
              'Rankine Method):</strong><br>&bull; Given $\\gamma_d = 17.0\\text{ kN/m}^3$, $\\phi = 30^\\circ$, water '
              'table at ground level (taking $G = 2.65$, $\\gamma_w = 10\\text{ kN/m}^3$):<br>&bull; Void ratio: $e = '
              '\\frac{G \\gamma_w}{\\gamma_d} - 1 = \\frac{2.65 \\times 10}{17.0} - 1 = 0.559$.<br>&bull; Saturated '
              '&amp; submerged unit weights: $\\gamma_{sat} = \\frac{(G + e)\\gamma_w}{1 + e} = \\frac{2.65 + '
              "0.559}{1.559} \\times 10 = 20.58\\text{ kN/m}^3 \\implies \\gamma' = \\gamma_{sat} - \\gamma_w = "
              '10.58\\text{ kN/m}^3$.<br>&bull; Rankine active coefficient: $K_a = \\frac{1 - \\sin 30^\\circ}{1 + '
              '\\sin 30^\\circ} = \\frac{1}{3}$.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Aspect Ratio Check:</strong> $\\frac{L}{B} = '
              '\\frac{10.0}{4.0} = 2.5 > 2.0 \\implies$ Long walls span vertically as cantilevers fixed at base raft; '
              'short walls span horizontally between long walls (with bottom $1.0\\text{ m}$ cantilever).</li>\n'
              '  <li><span class="sol-item-num">5.</span> <strong>Critical Lateral Pressure Diagrams &amp; Thrust '
              'Components ($H = 3.5\\text{ m}$):</strong><br>&bull; <strong>Case A (Tank Full, No Soil '
              'Outside):</strong> $p_w = \\gamma_w h = 10 \\times 3.2 = 32.0\\text{ kN/m}^2$; total thrust $P_w = '
              '\\frac{1}{2}(32.0)(3.2) = 51.20\\text{ kN/m}$ acting at $\\bar{z}_w = \\frac{3.2}{3} = 1.067\\text{ m}$ '
              'above base.<br>&bull; <strong>Case B (Tank Empty, Submerged Backfill + Water Table at '
              "G.L.):</strong><br>&nbsp;&nbsp;(i) Effective soil pressure at base: $p_{a1} = K_a \\gamma' H = "
              '\\frac{1}{3} \\times 10.58 \\times 3.5 = 12.34\\text{ kN/m}^2 \\implies P_1 = \\frac{1}{2}(12.34)(3.5) '
              '= 21.60\\text{ kN/m}$ at $z_1 = \\frac{3.5}{3} = 1.167\\text{ m}$.<br>&nbsp;&nbsp;(ii) Hydrostatic '
              'water pressure at base: $p_{a2} = \\gamma_w H = 10 \\times 3.5 = 35.00\\text{ kN/m}^2 \\implies P_2 = '
              '\\frac{1}{2}(35.00)(3.5) = 61.25\\text{ kN/m}$ at $z_2 = \\frac{3.5}{3} = 1.167\\text{ m}$.<br>&bull; '
              'Total external thrust $P_{ext} = P_1 + P_2 = 82.85\\text{ kN/m}$ acting at $\\bar{z} = 1.167\\text{ m}$ '
              'above base ($p_{ext} = 47.34\\text{ kN/m}^2$). Case B governs!</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Long Wall Design ($L = 10\\text{ m}$, Vertical Cantilever):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Bending Moments at Base ($\\sum P_i '
              'z_i$):</strong><br>&bull; Case B (Tank Empty, Inward Bending):\n'
              '    $$M_{cant, B} = P_1 z_1 + P_2 z_2 = (21.60 + 61.25) \\times 1.167 = 96.69\\text{ '
              'kN}\\cdot\\text{m/m}$$<br>&bull; Case A (Tank Full, Outward Bending):\n'
              '    $$M_{cant, A} = P_w \\cdot \\bar{z}_w = 51.20 \\times 1.067 = 54.63\\text{ '
              'kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness Sizing (M25, $\\sigma_{cbc} = 8.5, '
              '\\sigma_{st} = 130, m = 11$):</strong><br>&bull; Balanced factors: $k = \\frac{11 \\times 8.5}{11 '
              '\\times 8.5 + 130} = 0.418$, $j = 0.861$, $Q = \\frac{1}{2}(8.5)(0.418)(0.861) = 1.53\\text{ '
              'N/mm}^2$.<br>&bull; Required effective depth: $d_{req} = \\sqrt{\\frac{96.69 \\times 10^6}{1000 \\times '
              '1.53}} = 251.4\\text{ mm}$. Adopt <strong>$D = 350\\text{ mm}$ ($d = 310\\text{ mm}$, cover $= '
              '30\\text{–}35\\text{ mm}$)</strong>.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Vertical Reinforcement on Inner Face (for Case B, $M '
              '= 96.69\\text{ kN}\\cdot\\text{m/m}$):</strong>\n'
              '    $$A_{st, inner} = \\frac{96.69 \\times 10^6}{130 \\times 0.861 \\times 310} = 2787\\text{ '
              'mm}^2/\\text{m}$$\n'
              '    Provide <strong>20 mm dia vertical bars @ 110 mm c/c</strong> ($A_{st} = 2856\\text{ '
              'mm}^2/\\text{m}$) on inner face (50% curtailed at $1.75\\text{ m}$ height).</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Vertical Reinforcement on Outer Face (for Case A, $M '
              '= 54.63\\text{ kN}\\cdot\\text{m/m}$):</strong>\n'
              '    $$A_{st, outer} = \\frac{54.63 \\times 10^6}{130 \\times 0.861 \\times 310} = 1575\\text{ '
              'mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm dia vertical bars @ 125 mm c/c</strong> ($A_{st} = 1608\\text{ '
              'mm}^2/\\text{m}$) on outer face.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Short Wall Design ($B = 4.0\\text{ m}$, Horizontal Span) &amp; '
              'Uplift Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Bending in Short Wall (at '
              '$1.0\\text{ m}$ above base, depth $y = 2.5\\text{ m}$):</strong><br>&bull; Case B external lateral '
              'pressure: $p_{e, 2.5} = \\left(\\frac{1}{3} \\times 10.58 + 10\\right) \\times 2.5 = 33.82\\text{ '
              'kN/m}^2$.<br>&bull; Corner support moment: $M_{corner} = \\frac{p B^2}{12} = \\frac{33.82 \\times '
              '4.0^2}{12} = 45.09\\text{ kN}\\cdot\\text{m/m}$ (inner face tension).<br>&bull; Mid-span moment: '
              '$M_{mid} = \\frac{p B^2}{24} = 22.55\\text{ kN}\\cdot\\text{m/m}$ (outer face tension).<br>&bull; Steel '
              'required at corners: $A_{st} = \\frac{45.09 \\times 10^6}{130 \\times 0.861 \\times 310} = 1300\\text{ '
              'mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia horizontal bars @ 150 mm c/c</strong> '
              '($1340\\text{ mm}^2/\\text{m}$) at corners and <strong>12 mm @ 150 mm c/c</strong> at mid-span.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Check Against Floatation &amp; Anti-Uplift Base '
              'Projection ($x$):</strong><br>&bull; Base slab thickness $= 450\\text{ mm} \\implies$ Water head at '
              'bottom of raft $H_1 = 3.5 + 0.45 = 3.95\\text{ m}$. Uplift pressure $p_u = \\gamma_w H_1 = 39.5\\text{ '
              'kN/m}^2$.<br>&bull; Weight of tank without projection ($B_0 = 4.0 + 0.70 = 4.70\\text{ m}, L_0 = '
              '10.70\\text{ m}$): Walls $2(10.35 + 4.35)(3.5)(0.35)(25) = 900.4\\text{ kN}$; Base raft $10.70 \\times '
              '4.70 \\times 0.45 \\times 25 = 565.8\\text{ kN} \\implies W_0 = 1466.2\\text{ kN}$.<br>&bull; Upward '
              'buoyancy on footprint: $F_{buoy} = 10.70 \\times 4.70 \\times 39.5 = 1986.5\\text{ kN} > 1466.2\\text{ '
              'kN}$ (would float without projection!).<br>&bull; Providing base projection $x$ all round to mobilize '
              'soil weight $W_{soil} \\approx 2(L_0 + B_0) x H \\gamma_{sat}$:<br>&nbsp;&nbsp;$W_{soil} = 2(10.7 + '
              '4.7)(x)(3.5)(20.58) = 2218.5 x\\text{ kN}$, Slab projection weight $= 346.5 x\\text{ kN}$, while added '
              'uplift $= 39.5(30.8 x) = 1216.6 x\\text{ kN}$ (ignoring $4x^2$):<br>&nbsp;&nbsp;Equating $1466.2 + '
              '(2218.5 + 346.5) x = 1.15(1986.5 + 1216.6 x) \\implies 1165.9 x = 818.3 \\implies x \\approx '
              '0.70\\text{ m}$ [Safe against Floatation].</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final Summary:</strong> Long '
              '&amp; short walls <strong>$350\\text{ mm}$ thick</strong>; Long wall inner face <strong>20 mm @ 110 mm '
              'c/c</strong>, outer face <strong>16 mm @ 125 mm c/c</strong>; Base slab $450\\text{ mm}$ thick with '
              'anti-floatation toe projection. [Safe &amp; Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> When groundwater reaches ground level, the '
              'combined submerged earth plus full hydrostatic water pressure ($46.67\\text{ kN/m}^2$) is nearly 2.5 '
              'times dry earth pressure ($18.9\\text{ kN/m}^2$).</div>',
  'topic': 'Underground Rectangular Tank with High Water Table',
  'topic_id': 'rcc_underground_rectangular_tank',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_flat_slab_interior_design',
  'co': 'CO5',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Interior Panel 7 m x 7 m Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Flat Slab DDM Moment Distribution & Strip Reinforcement '
                        'Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Critical Shear Planes" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column & '
                        'Middle Strips and Punching Shear Perimeters</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Proportions &amp; Loads (M25, Fe 500):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Panel &amp; Head Sizing:</strong> $L_1 = '
                        'L_2 = 7.0\\text{ m}$, $D_c = 0.25 L = 1.75\\text{ m}$ ($D_{col} = 550\\text{ mm}$), Drop '
                        '$2.6\\text{ m} \\times 2.6\\text{ m}$ ($\\ge L/3 = 2.33\\text{ m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge '
                        '\\frac{7000}{32} = 219\\text{ mm} \\implies$ Adopt <strong>$t_s = 220\\text{ mm}$</strong> '
                        '($d = 190\\text{ mm}$); Drop total depth <strong>$D_{drop} = 300\\text{ mm}$</strong> '
                        '($d_{drop} = 265\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab SW ($5.50$) + '
                        'Drop avg ($0.28$) + Finish ($1.00$) + LL ($5.00$) $= 11.78\\text{ kN/m}^2 \\implies w_u = 1.5 '
                        '\\times 11.78 = 17.67\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Static Moment $M_0$ &amp; Strip Moments:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>$L_n$ &amp; $M_0$:</strong> $L_n = 7.0 - '
                        '1.75 = 5.25\\text{ m} \\ge 0.65 L_1$ [OK]. $W = 17.67 \\times 7.0 \\times 5.25 = 649.4\\text{ '
                        'kN} \\implies M_0 = \\frac{649.4 \\times 5.25}{8} = 426.15\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Interior Split:</strong> $M_{u,-} = 0.65 '
                        'M_0 = 277.0\\text{ kN}\\cdot\\text{m}$, $M_{u,+} = 0.35 M_0 = 149.15\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Strip Moments ($3.5\\text{ m}$ '
                        'each):</strong> CS Neg ($75\\%$) $= 207.75\\text{ kN}\\cdot\\text{m}$, CS Pos ($60\\%$) $= '
                        '89.49\\text{ kN}\\cdot\\text{m}$; MS Neg ($25\\%$) $= 69.25\\text{ kN}\\cdot\\text{m}$, MS '
                        'Pos ($40\\%$) $= 59.66\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Two-Way Reinforcement &amp; Punching Shear Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Strip Steel ($f_{ck} = 25, f_y = 500$, min '
                        '$0.12\\%$ $= 360\\text{ mm}^2/\\text{m}$ in drop, $264\\text{ mm}^2/\\text{m}$ in '
                        'slab):</strong><br>&bull; CS Neg ($d = 265$): $A_{st} = 1848\\text{ mm}^2$ ($528\\text{ '
                        'mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 200 mm c/c</strong> ($565\\text{ '
                        'mm}^2/\\text{m}$) at top.<br>&bull; CS Pos ($d = 190$): $A_{st} = 1106\\text{ mm}^2$ '
                        '($316\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>10 mm @ 220 mm c/c</strong> ($357\\text{ '
                        'mm}^2/\\text{m}$) at bottom.<br>&bull; MS Neg ($d = 190$): $A_{st} = 850\\text{ mm}^2$ '
                        '($243\\text{ mm}^2/\\text{m} < 264$) $\\implies$ <strong>10 mm @ 250 mm c/c</strong> '
                        '($314\\text{ mm}^2/\\text{m}$) top &amp; bottom.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear '
                        'Check ($\\tau_c = 1.25\\text{ N/mm}^2$):</strong><br>&bull; Plane 1: $b_0 = \\pi(1750 + 265) '
                        '= 6330\\text{ mm}$, $V_u = 17.67(49 - 3.19) = 809.5\\text{ kN} \\implies \\tau_v = '
                        '\\frac{809500}{6330 \\times 265} = 0.483\\text{ N/mm}^2 < 1.25\\text{ N/mm}^2$ '
                        '[Safe].<br>&bull; <strong>Final Answer:</strong> Slab <strong>$220\\text{ mm}$</strong>, Drop '
                        '<strong>$300\\text{ mm}$</strong>; CS Top <strong>12 mm @ 200 mm c/c</strong>, CS Bot '
                        '<strong>10 mm @ 220 mm c/c</strong>, MS <strong>10 mm @ 250 mm c/c</strong> both ways. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method applies '
                        'when at least three continuous spans exist in each direction with $L_1/L_2 \\le 2.0$.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Interior Panel '
              '7 m x 7 m Design" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Flat Slab DDM Moment Distribution & Strip Reinforcement Detailing</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Critical Shear '
              'Planes" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column & '
              'Middle Strips and Punching Shear Perimeters</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Proportions &amp; Loads (M25, Fe 500):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Panel &amp; Head Sizing:</strong> $L_1 = L_2 = '
              '7.0\\text{ m}$, $D_c = 0.25 L = 1.75\\text{ m}$ ($D_{col} = 550\\text{ mm}$), Drop $2.6\\text{ m} '
              '\\times 2.6\\text{ m}$ ($\\ge L/3 = 2.33\\text{ m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge \\frac{7000}{32} = '
              '219\\text{ mm} \\implies$ Adopt <strong>$t_s = 220\\text{ mm}$</strong> ($d = 190\\text{ mm}$); Drop '
              'total depth <strong>$D_{drop} = 300\\text{ mm}$</strong> ($d_{drop} = 265\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab SW ($5.50$) + Drop avg '
              '($0.28$) + Finish ($1.00$) + LL ($5.00$) $= 11.78\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 11.78 = '
              '17.67\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Static Moment $M_0$ &amp; Strip Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>$L_n$ &amp; $M_0$:</strong> $L_n = 7.0 - 1.75 = '
              '5.25\\text{ m} \\ge 0.65 L_1$ [OK]. $W = 17.67 \\times 7.0 \\times 5.25 = 649.4\\text{ kN} \\implies '
              'M_0 = \\frac{649.4 \\times 5.25}{8} = 426.15\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Interior Split:</strong> $M_{u,-} = 0.65 M_0 = '
              '277.0\\text{ kN}\\cdot\\text{m}$, $M_{u,+} = 0.35 M_0 = 149.15\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Strip Moments ($3.5\\text{ m}$ each):</strong> CS '
              'Neg ($75\\%$) $= 207.75\\text{ kN}\\cdot\\text{m}$, CS Pos ($60\\%$) $= 89.49\\text{ '
              'kN}\\cdot\\text{m}$; MS Neg ($25\\%$) $= 69.25\\text{ kN}\\cdot\\text{m}$, MS Pos ($40\\%$) $= '
              '59.66\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Two-Way Reinforcement &amp; Punching Shear Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Strip Steel ($f_{ck} = 25, f_y = 500$, min $0.12\\%$ '
              '$= 360\\text{ mm}^2/\\text{m}$ in drop, $264\\text{ mm}^2/\\text{m}$ in slab):</strong><br>&bull; CS '
              'Neg ($d = 265$): $A_{st} = 1848\\text{ mm}^2$ ($528\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>12 mm '
              '@ 200 mm c/c</strong> ($565\\text{ mm}^2/\\text{m}$) at top.<br>&bull; CS Pos ($d = 190$): $A_{st} = '
              '1106\\text{ mm}^2$ ($316\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>10 mm @ 220 mm c/c</strong> '
              '($357\\text{ mm}^2/\\text{m}$) at bottom.<br>&bull; MS Neg ($d = 190$): $A_{st} = 850\\text{ mm}^2$ '
              '($243\\text{ mm}^2/\\text{m} < 264$) $\\implies$ <strong>10 mm @ 250 mm c/c</strong> ($314\\text{ '
              'mm}^2/\\text{m}$) top &amp; bottom.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear Check '
              '($\\tau_c = 1.25\\text{ N/mm}^2$):</strong><br>&bull; Plane 1: $b_0 = \\pi(1750 + 265) = 6330\\text{ '
              'mm}$, $V_u = 17.67(49 - 3.19) = 809.5\\text{ kN} \\implies \\tau_v = \\frac{809500}{6330 \\times 265} = '
              '0.483\\text{ N/mm}^2 < 1.25\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Final Answer:</strong> Slab '
              '<strong>$220\\text{ mm}$</strong>, Drop <strong>$300\\text{ mm}$</strong>; CS Top <strong>12 mm @ 200 '
              'mm c/c</strong>, CS Bot <strong>10 mm @ 220 mm c/c</strong>, MS <strong>10 mm @ 250 mm c/c</strong> '
              'both ways. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Direct Design Method applies when at least '
              'three continuous spans exist in each direction with $L_1/L_2 \\le 2.0$.</div>',
  'topic': 'Interior Panel Flat Slab Design (7m x 7m)',
  'topic_id': 'rcc_flat_slab_interior_design',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_grid_floor_design',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Slab 10 '
                        'm x 12 m Design by Rankine-Grashoff Theory" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: 10 m x 12 m Grid Floor Plan, Load Sharing & Rib '
                        'Reinforcement Section</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometry &amp; Total Factored Load (M20, Fe 500):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_x = 10.0\\text{ '
                        'm}$, $L_y = 12.0\\text{ m}$, Rib spacing $s_x = s_y = 2.0\\text{ m}$ c/c.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s '
                        '= 80\\text{ mm}$; Rib web $b_w = 180\\text{ mm}$, Total depth $D = 600\\text{ mm}$ ($d = '
                        '550\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Floor Loads ($\\text{per m}^2$):</strong> '
                        'Slab $0.08 \\times 25 = 2.00\\text{ kN/m}^2$; Ribs $(0.60 - 0.08) \\times 0.18 \\times 25 '
                        '\\times \\frac{2+2}{4} = 2.34\\text{ kN/m}^2$; Finish $= 1.00\\text{ kN/m}^2$; Live load $= '
                        '1.80\\text{ kN/m}^2 \\implies q = 7.14\\text{ kN/m}^2$, Factored $q_u = 1.5 \\times 7.14 = '
                        '10.71\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Sharing &amp; Rib Moments:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Load Partition:</strong>\n'
                        '    $$q_{ux} = 10.71 \\times \\frac{12^4}{10^4 + 12^4} = 10.71 \\times 0.6746 = 7.225\\text{ '
                        'kN/m}^2, \\quad q_{uy} = 10.71 - 7.225 = 3.485\\text{ kN/m}^2$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Short-Span Rib ($L_x = 10\\text{ m}, '
                        'w_{ux} = 14.45\\text{ kN/m}$):</strong> $M_{ux} = \\frac{14.45 \\times 10^2}{8} = '
                        '180.63\\text{ kN}\\cdot\\text{m}$, $V_{ux} = \\frac{14.45 \\times 10}{2} = 72.25\\text{ '
                        'kN}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Long-Span Rib ($L_y = 12\\text{ m}, w_{uy} '
                        '= 6.97\\text{ kN/m}$):</strong> $M_{uy} = \\frac{6.97 \\times 12^2}{8} = 125.46\\text{ '
                        'kN}\\cdot\\text{m}$, $V_{uy} = 41.82\\text{ kN}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement Detailing (M20, Fe 500, $b_f = 2000\\text{ '
                        'mm}, d = 550\\text{ mm}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Short-Span Rib Tension Steel ($x_u < D_f = '
                        '80\\text{ mm}$):</strong>\n'
                        '    $$A_{st, x} = \\frac{0.5 \\times 20}{500}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 180.63 '
                        '\\times 10^6}{20 \\times 2000 \\times 550^2}}\\right] \\times 2000 \\times 550 = 780.7\\text{ '
                        'mm}^2$$\n'
                        '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st} = 942\\text{ mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Long-Span Rib Tension Steel:</strong> '
                        '$A_{st, y} = 537\\text{ mm}^2 \\implies$ Provide <strong>3 nos. 16 mm dia bars</strong> '
                        '($603\\text{ mm}^2$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Shear Stirrups, '
                        'Slab &amp; Summary:</strong> $\\tau_v = \\frac{72250}{180 \\times 550} = 0.73\\text{ N/mm}^2 '
                        '> \\tau_c = 0.61\\text{ N/mm}^2$ ($p_t = 0.95\\%$).<br>&bull; <strong>Final Answer:</strong> '
                        'Short &amp; long ribs <strong>$180 \\times 600\\text{ mm}$</strong> with <strong>3 nos. 20 mm '
                        'bars</strong> (short) &amp; <strong>3 nos. 16 mm bars</strong> (long), <strong>8 mm 2-legged '
                        'stirrups @ 200 mm c/c</strong>; Topping slab <strong>$80\\text{ mm}$</strong> with <strong>8 '
                        'mm @ 150 mm c/c</strong> two-way mesh. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Each $2\\text{ m} \\times '
                        '2\\text{ m}$ slab panel spans two ways over the ribs and requires only nominal 8 mm mesh '
                        'steel.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Slab 10 m x 12 m '
              'Design by Rankine-Grashoff Theory" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: 10 m x 12 m Grid Floor Plan, Load Sharing & Rib Reinforcement '
              'Section</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometry &amp; Total Factored Load (M20, Fe 500):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_x = 10.0\\text{ m}$, $L_y = '
              '12.0\\text{ m}$, Rib spacing $s_x = s_y = 2.0\\text{ m}$ c/c.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s = '
              '80\\text{ mm}$; Rib web $b_w = 180\\text{ mm}$, Total depth $D = 600\\text{ mm}$ ($d = 550\\text{ '
              'mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Floor Loads ($\\text{per m}^2$):</strong> Slab $0.08 '
              '\\times 25 = 2.00\\text{ kN/m}^2$; Ribs $(0.60 - 0.08) \\times 0.18 \\times 25 \\times \\frac{2+2}{4} = '
              '2.34\\text{ kN/m}^2$; Finish $= 1.00\\text{ kN/m}^2$; Live load $= 1.80\\text{ kN/m}^2 \\implies q = '
              '7.14\\text{ kN/m}^2$, Factored $q_u = 1.5 \\times 7.14 = 10.71\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Sharing &amp; Rib Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Load Partition:</strong>\n'
              '    $$q_{ux} = 10.71 \\times \\frac{12^4}{10^4 + 12^4} = 10.71 \\times 0.6746 = 7.225\\text{ kN/m}^2, '
              '\\quad q_{uy} = 10.71 - 7.225 = 3.485\\text{ kN/m}^2$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Short-Span Rib ($L_x = 10\\text{ m}, w_{ux} = '
              '14.45\\text{ kN/m}$):</strong> $M_{ux} = \\frac{14.45 \\times 10^2}{8} = 180.63\\text{ '
              'kN}\\cdot\\text{m}$, $V_{ux} = \\frac{14.45 \\times 10}{2} = 72.25\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Long-Span Rib ($L_y = 12\\text{ m}, w_{uy} = '
              '6.97\\text{ kN/m}$):</strong> $M_{uy} = \\frac{6.97 \\times 12^2}{8} = 125.46\\text{ '
              'kN}\\cdot\\text{m}$, $V_{uy} = 41.82\\text{ kN}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement Detailing (M20, Fe 500, $b_f = 2000\\text{ mm}, d = '
              '550\\text{ mm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Short-Span Rib Tension Steel ($x_u < D_f = 80\\text{ '
              'mm}$):</strong>\n'
              '    $$A_{st, x} = \\frac{0.5 \\times 20}{500}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 180.63 \\times '
              '10^6}{20 \\times 2000 \\times 550^2}}\\right] \\times 2000 \\times 550 = 780.7\\text{ mm}^2$$\n'
              '    Provide <strong>3 nos. 20 mm dia bars</strong> ($A_{st} = 942\\text{ mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Long-Span Rib Tension Steel:</strong> $A_{st, y} = '
              '537\\text{ mm}^2 \\implies$ Provide <strong>3 nos. 16 mm dia bars</strong> ($603\\text{ mm}^2$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Shear Stirrups, Slab &amp; '
              'Summary:</strong> $\\tau_v = \\frac{72250}{180 \\times 550} = 0.73\\text{ N/mm}^2 > \\tau_c = '
              '0.61\\text{ N/mm}^2$ ($p_t = 0.95\\%$).<br>&bull; <strong>Final Answer:</strong> Short &amp; long ribs '
              '<strong>$180 \\times 600\\text{ mm}$</strong> with <strong>3 nos. 20 mm bars</strong> (short) &amp; '
              '<strong>3 nos. 16 mm bars</strong> (long), <strong>8 mm 2-legged stirrups @ 200 mm c/c</strong>; '
              'Topping slab <strong>$80\\text{ mm}$</strong> with <strong>8 mm @ 150 mm c/c</strong> two-way mesh. '
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Each $2\\text{ m} \\times 2\\text{ m}$ '
              'slab panel spans two ways over the ribs and requires only nominal 8 mm mesh steel.</div>',
  'topic': 'Grid Slab Design (10m x 12m by Rankine-Grashoff)',
  'topic_id': 'rcc_grid_floor_design',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_circular_tank_fixed_base',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Circular Water Tank Fixed at Base Design and Detailing" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Circular Tank Open at Top & Fixed '
                        'at Base — Hoop Tension, Cantilever Moment & Wall Section</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Tank Dimensions &amp; Dimension Parameter '
                        '($H^2/Dt$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Plan Sizing:</strong> Capacity $V = '
                        '400\\text{ kL} = 400\\text{ m}^3$. Assume water depth $H = 4.0\\text{ m}$, Freeboard $FB = '
                        '0.3\\text{ m}$ (Total height $H_t = 4.3\\text{ m}$).\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 400 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                        '11.28\\text{ m} \\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Trial Thickness:</strong> '
                        'M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2$, $\\sigma_{cbc} = 8.5\\text{ N/mm}^2$, $m = '
                        '11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$). Adopt wall thickness $t = '
                        '200\\text{ mm} = 0.20\\text{ m}$ ($d = 165\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Dimensionless Parameter:</strong>\n'
                        '    $$\\frac{H^2}{D \\cdot t} = \\frac{4.0^2}{11.5 \\times 0.20} = \\frac{16}{2.3} = 6.96 '
                        '\\approx 7.0$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for '
                        '$H^2/Dt = 7$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at depth $y = 0.6 H '
                        '= 2.4\\text{ m}$ from top):</strong> Coefficient $C_T = 0.532$:\n'
                        '    $$T_{max} = 0.532 \\times \\gamma_w H R = 0.532 \\times 10 \\times 4.0 \\times 5.75 = '
                        '122.36\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at Fixed '
                        'Base:</strong> Coefficient $C_M = -0.0146$:\n'
                        '    $$M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 \\times 10 \\times 4.0^3 = 9.34\\text{ '
                        'kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Maximum Base Shear Force:</strong> '
                        'Coefficient $C_V = 0.197 \\implies V_{base} = 0.197 \\times 10 \\times 4.0^2 = 31.52\\text{ '
                        'kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Concrete Stress Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong> $A_{st, '
                        'hoop} = \\frac{122.36 \\times 10^3}{130} = 941.2\\text{ mm}^2/\\text{m}$.<br>&bull; Provide '
                        '<strong>12 mm dia hoop rings @ 120 mm c/c</strong> on outer face ($A_{st} = 942\\text{ '
                        'mm}^2/\\text{m}$) or 10 mm dia @ 160 mm c/c on both faces ($A_{st} = 982\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Liquid Face, '
                        '$d = 165\\text{ mm}$):</strong>\n'
                        '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} j d} = \\frac{9.34 \\times 10^6}{130 '
                        '\\times 0.861 \\times 165} = 505.7\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>10 mm dia vertical bars @ 150 mm c/c</strong> ($A_{st} = 524\\text{ '
                        'mm}^2/\\text{m}$) anchored $45\\phi$ into base slab; minimum $0.24\\% = 480\\text{ '
                        'mm}^2/\\text{m}$ ($8\\text{ mm @ 200 mm c/c}$ each face) in upper wall.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Uncracked Concrete '
                        'Stress &amp; Summary:</strong>\n'
                        '    $$\\sigma_{ct} = \\frac{122360}{1000 \\times 200 + 10 \\times 982} = 0.583\\text{ N/mm}^2 '
                        '< 1.3\\text{ N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$\n'
                        '    <strong>Final Answer:</strong> $D = 11.5\\text{ m}, H = 4.0\\text{ m}, t = 200\\text{ '
                        'mm}$; Hoops <strong>10 mm @ 160 mm c/c</strong> both faces; Vertical base steel <strong>10 mm '
                        '@ 150 mm c/c</strong> inner face.</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base eliminates bottom '
                        'hoop bursting tension ($T=0$ at $y=H$) but demands starter dowels and a PVC waterstop along '
                        'the base joint.</div>',
  'id': 'rcc_2024_q4_i',
  'is_or': False,
  'marks': 10,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.4 (i)',
  'qno': 'Q.4 (i)',
  'question': 'Design a RC circular tank open at top and fixed at base resting on ground for a capacity of 400 kL '
              'resting on the ground by any method. Use M25 concrete and Fe415 steel.',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Circular Water '
              'Tank Fixed at Base Design and Detailing" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Tank Open at Top & Fixed at Base — Hoop Tension, '
              'Cantilever Moment & Wall Section</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Tank Dimensions &amp; Dimension Parameter ($H^2/Dt$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Plan Sizing:</strong> Capacity $V = 400\\text{ kL} = '
              '400\\text{ m}^3$. Assume water depth $H = 4.0\\text{ m}$, Freeboard $FB = 0.3\\text{ m}$ (Total height '
              '$H_t = 4.3\\text{ m}$).\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 400 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
              '\\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Trial Thickness:</strong> M25 '
              'concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2$, $\\sigma_{cbc} = 8.5\\text{ N/mm}^2$, $m = 11$) and Fe '
              '415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$). Adopt wall thickness $t = 200\\text{ mm} = 0.20\\text{ '
              'm}$ ($d = 165\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Dimensionless Parameter:</strong>\n'
              '    $$\\frac{H^2}{D \\cdot t} = \\frac{4.0^2}{11.5 \\times 0.20} = \\frac{16}{2.3} = 6.96 \\approx '
              '7.0$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for $H^2/Dt = '
              '7$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at depth $y = 0.6 H = '
              '2.4\\text{ m}$ from top):</strong> Coefficient $C_T = 0.532$:\n'
              '    $$T_{max} = 0.532 \\times \\gamma_w H R = 0.532 \\times 10 \\times 4.0 \\times 5.75 = 122.36\\text{ '
              'kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at Fixed '
              'Base:</strong> Coefficient $C_M = -0.0146$:\n'
              '    $$M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 \\times 10 \\times 4.0^3 = 9.34\\text{ '
              'kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Maximum Base Shear Force:</strong> Coefficient $C_V '
              '= 0.197 \\implies V_{base} = 0.197 \\times 10 \\times 4.0^2 = 31.52\\text{ kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Concrete Stress Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong> $A_{st, hoop} = '
              '\\frac{122.36 \\times 10^3}{130} = 941.2\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>12 mm dia '
              'hoop rings @ 120 mm c/c</strong> on outer face ($A_{st} = 942\\text{ mm}^2/\\text{m}$) or 10 mm dia @ '
              '160 mm c/c on both faces ($A_{st} = 982\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Liquid Face, $d = '
              '165\\text{ mm}$):</strong>\n'
              '    $$A_{st, vert} = \\frac{M_{base}}{\\sigma_{st} j d} = \\frac{9.34 \\times 10^6}{130 \\times 0.861 '
              '\\times 165} = 505.7\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>10 mm dia vertical bars @ 150 mm c/c</strong> ($A_{st} = 524\\text{ '
              'mm}^2/\\text{m}$) anchored $45\\phi$ into base slab; minimum $0.24\\% = 480\\text{ mm}^2/\\text{m}$ '
              '($8\\text{ mm @ 200 mm c/c}$ each face) in upper wall.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Uncracked Concrete Stress '
              '&amp; Summary:</strong>\n'
              '    $$\\sigma_{ct} = \\frac{122360}{1000 \\times 200 + 10 \\times 982} = 0.583\\text{ N/mm}^2 < '
              '1.3\\text{ N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$\n'
              '    <strong>Final Answer:</strong> $D = 11.5\\text{ m}, H = 4.0\\text{ m}, t = 200\\text{ mm}$; Hoops '
              '<strong>10 mm @ 160 mm c/c</strong> both faces; Vertical base steel <strong>10 mm @ 150 mm c/c</strong> '
              'inner face.</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Fixed base eliminates bottom hoop bursting '
              'tension ($T=0$ at $y=H$) but demands starter dowels and a PVC waterstop along the base joint.</div>',
  'topic': 'Fixed-Base Circular Water Tank Design (400 kL)',
  'topic_id': 'rcc_circular_tank_fixed_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_circular_tank_flexible_sliding_base',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" '
                        'alt="Circular Water Tank with Flexible Base Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Circular Tank with Flexible Base — Triangular '
                        'Hoop Tension & Sliding Joint Detail</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/circular_flex_base_detail_book.png" alt="Flexible Base Circular Wall '
                        'and Joint Reinforcement Detail" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Typical Flexible-Base Detailing — Tar Felt Layer, Joint '
                        'Sealing Compound & Hoop Spacing</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Design Philosophy:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Capacity $V = '
                        '350\\text{ kL} = 350\\text{ m}^3$. Assume water depth $H = 3.5\\text{ m}$, Freeboard $FB = '
                        '0.3\\text{ m}$ (Total height $H_t = 3.8\\text{ m}$).\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 3.5 = 350 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                        '11.28\\text{ m} \\implies \\text{Adopt } D = 11.3\\text{ m } (R = 5.65\\text{ m})$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 500 steel ($\\sigma_{st} = 130\\text{ '
                        'N/mm}^2$ for $w_k \\le 0.1\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Flexible Base Action:</strong> Wall rests '
                        'on a sliding bitumen/neoprene joint allowing free radial expansion, so vertical bending '
                        'moment $M = 0$ and 100% of water load is resisted by pure hoop tension.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Hoop Tension, Steel &amp; Concrete Thickness:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base):</strong>\n'
                        '    $$T_{max} = \\gamma_w H R = 10 \\times 3.5 \\times 5.65 = 197.75\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong>\n'
                        '    $$A_{st, hoop} = \\frac{197.75 \\times 10^3}{130} = 1521.2\\text{ mm}^2/\\text{m} \\quad '
                        '(760.6\\text{ mm}^2/\\text{m per face})$$\n'
                        '    Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner and outer faces '
                        '($A_{st, prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check ($\\sigma_{ct} \\le '
                        '1.3\\text{ N/mm}^2$):</strong>\n'
                        '    $$1000 t + 10(1616) \\ge \\frac{197750}{1.3} = 152115 \\implies t \\ge 136.0\\text{ '
                        'mm}$$\n'
                        '    Adopt uniform wall thickness <strong>$t = 180\\text{ mm}$</strong> (cover $= 35\\text{ '
                        'mm}$).\n'
                        '    $$\\sigma_{ct} = \\frac{197750}{180000 + 16160} = 1.008\\text{ N/mm}^2 < 1.3\\text{ '
                        'N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel '
                        '&amp; Base Pad:</strong> Minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times 180 = '
                        '432\\text{ mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> $D = 11.3\\text{ m}, t '
                        '= 180\\text{ mm}$; Hoops <strong>12 mm @ 140 mm c/c</strong> (bottom), vertical distribution '
                        'bars <strong>8 mm @ 200 mm c/c</strong> both faces, placed over 12 mm bitumen sliding pad + '
                        'PVC waterstop. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> A flexible sliding joint avoids '
                        'all base restraint cracking and saves vertical moment steel compared to a rigid joint.</div>',
  'id': 'rcc_2024_q4_ii',
  'is_or': False,
  'marks': 8,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.4 (ii)',
  'qno': 'Q.4 (ii)',
  'question': 'Design of RC circular water tank resting on the ground and flexible at base for a capacity of 350 kL. '
              'Use M25 concrete and Fe500 steel.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" alt="Circular Water '
              'Tank with Flexible Base Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Circular Tank with Flexible Base — Triangular Hoop Tension & '
              'Sliding Joint Detail</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/circular_flex_base_detail_book.png" alt="Flexible Base Circular Wall and Joint '
              'Reinforcement Detail" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Typical Flexible-Base Detailing — Tar Felt Layer, Joint Sealing '
              'Compound & Hoop Spacing</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Design Philosophy:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Capacity $V = 350\\text{ kL} = '
              '350\\text{ m}^3$. Assume water depth $H = 3.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m}$ (Total height '
              '$H_t = 3.8\\text{ m}$).\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 3.5 = 350 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
              '\\implies \\text{Adopt } D = 11.3\\text{ m } (R = 5.65\\text{ m})$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{ct} = '
              '1.3\\text{ N/mm}^2, m = 11$) and Fe 500 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ for $w_k \\le '
              '0.1\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Flexible Base Action:</strong> Wall rests on a '
              'sliding bitumen/neoprene joint allowing free radial expansion, so vertical bending moment $M = 0$ and '
              '100% of water load is resisted by pure hoop tension.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Hoop Tension, Steel &amp; Concrete Thickness:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base):</strong>\n'
              '    $$T_{max} = \\gamma_w H R = 10 \\times 3.5 \\times 5.65 = 197.75\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong>\n'
              '    $$A_{st, hoop} = \\frac{197.75 \\times 10^3}{130} = 1521.2\\text{ mm}^2/\\text{m} \\quad '
              '(760.6\\text{ mm}^2/\\text{m per face})$$\n'
              '    Provide <strong>12 mm dia hoop rings @ 140 mm c/c</strong> on both inner and outer faces ($A_{st, '
              'prov} = 2 \\times 808 = 1616\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check ($\\sigma_{ct} \\le 1.3\\text{ '
              'N/mm}^2$):</strong>\n'
              '    $$1000 t + 10(1616) \\ge \\frac{197750}{1.3} = 152115 \\implies t \\ge 136.0\\text{ mm}$$\n'
              '    Adopt uniform wall thickness <strong>$t = 180\\text{ mm}$</strong> (cover $= 35\\text{ mm}$).\n'
              '    $$\\sigma_{ct} = \\frac{197750}{180000 + 16160} = 1.008\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2 \\quad '
              '\\text{[Safe &amp; Watertight]}$$</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel &amp; Base '
              'Pad:</strong> Minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times 180 = 432\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> $D = 11.3\\text{ m}, t = 180\\text{ mm}$; '
              'Hoops <strong>12 mm @ 140 mm c/c</strong> (bottom), vertical distribution bars <strong>8 mm @ 200 mm '
              'c/c</strong> both faces, placed over 12 mm bitumen sliding pad + PVC waterstop. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> A flexible sliding joint avoids all base '
              'restraint cracking and saves vertical moment steel compared to a rigid joint.</div>',
  'topic': 'Flexible-Base Circular Water Tank Design (350 kL)',
  'topic_id': 'rcc_circular_tank_flexible_sliding_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_bunker_vs_silos_differences',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunkers '
                        'vs Silos Rupture Plane and Pressure Comparison" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Bunker (Shallow Bin) vs Silo (Deep Bin) — Plane '
                        'of Rupture & Lateral Pressure Profiles</span></div>\n'
                        '<div class="sol-heading">1. Comparative Matrix: Bunkers vs Silos (IS 4995):</div>\n'
                        '<div class="sol-table-wrap">\n'
                        '<table class="sol-table">\n'
                        '  <thead>\n'
                        '    <tr>\n'
                        '      <th>Feature</th>\n'
                        '      <th>Bunker (Shallow Bin)</th>\n'
                        '      <th>Silo (Deep Bin)</th>\n'
                        '    </tr>\n'
                        '  </thead>\n'
                        '  <tbody>\n'
                        '    <tr>\n'
                        '      <td><strong>Plane of Rupture</strong></td>\n'
                        '      <td>Plane of rupture drawn from bottom heel cuts the <strong>top free surface</strong> '
                        '($h \\le b\\tan\\theta$).</td>\n'
                        '      <td>Plane of rupture intersects the <strong>opposite vertical wall</strong> before '
                        'reaching the top surface ($h > b\\tan\\theta$).</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Governing Theory</strong></td>\n'
                        "      <td>Rankine's / Coulomb's earth pressure theory; pressure increases linearly ($p_h = "
                        'K_a \\gamma h$).</td>\n'
                        "      <td>Janssen's / Airy's deep bin theory; pressure grows exponentially toward asymptote "
                        "($\\frac{\\gamma R}{\\mu'}$).</td>\n"
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Wall Friction &amp; Load Path</strong></td>\n'
                        '      <td>Wall friction neglected; bottom hopper carries ~100% of stored material '
                        'weight.</td>\n'
                        '      <td>Wall friction transfers 60%–70% of stored weight into walls as axial '
                        'compression.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Shape &amp; Aspect Ratio</strong></td>\n'
                        '      <td>Shallow ($H < 2B$); usually square or rectangular with pyramidal hopper '
                        'bottom.</td>\n'
                        '      <td>Tall ($H \\ge 3B\\text{–}5B$); predominantly circular cylindrical shell resisting '
                        'hoop tension.</td>\n'
                        '    </tr>\n'
                        '  </tbody>\n'
                        '</table>\n'
                        '</div>\n'
                        '<div class="sol-heading">2. Critical Limiting Height Criterion:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Airy\'s Transition '
                        'Threshold:</strong> $h_{crit} = b\\left[\\mu + '
                        "\\sqrt{\\frac{\\mu(1+\\mu^2)}{\\mu+\\mu'}}\\right]$. Bins with $h \\le h_{crit}$ are designed "
                        'as Bunkers; bins with $h > h_{crit}$ are designed as Silos. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Thermal power station coal bins '
                        'are shallow square bunkers, whereas cement and grain storage towers are tall circular '
                        'silos.</div>',
  'id': 'rcc_2024_q5_a',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (a)',
  'qno': 'Q.5 (a)',
  'question': 'Differentiate between bunker and silos.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunkers vs Silos '
              'Rupture Plane and Pressure Comparison" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Bunker (Shallow Bin) vs Silo (Deep Bin) — Plane of Rupture & '
              'Lateral Pressure Profiles</span></div>\n'
              '<div class="sol-heading">1. Comparative Matrix: Bunkers vs Silos (IS 4995):</div>\n'
              '<div class="sol-table-wrap">\n'
              '<table class="sol-table">\n'
              '  <thead>\n'
              '    <tr>\n'
              '      <th>Feature</th>\n'
              '      <th>Bunker (Shallow Bin)</th>\n'
              '      <th>Silo (Deep Bin)</th>\n'
              '    </tr>\n'
              '  </thead>\n'
              '  <tbody>\n'
              '    <tr>\n'
              '      <td><strong>Plane of Rupture</strong></td>\n'
              '      <td>Plane of rupture drawn from bottom heel cuts the <strong>top free surface</strong> ($h \\le '
              'b\\tan\\theta$).</td>\n'
              '      <td>Plane of rupture intersects the <strong>opposite vertical wall</strong> before reaching the '
              'top surface ($h > b\\tan\\theta$).</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Governing Theory</strong></td>\n'
              "      <td>Rankine's / Coulomb's earth pressure theory; pressure increases linearly ($p_h = K_a \\gamma "
              'h$).</td>\n'
              "      <td>Janssen's / Airy's deep bin theory; pressure grows exponentially toward asymptote "
              "($\\frac{\\gamma R}{\\mu'}$).</td>\n"
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Wall Friction &amp; Load Path</strong></td>\n'
              '      <td>Wall friction neglected; bottom hopper carries ~100% of stored material weight.</td>\n'
              '      <td>Wall friction transfers 60%–70% of stored weight into walls as axial compression.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Shape &amp; Aspect Ratio</strong></td>\n'
              '      <td>Shallow ($H < 2B$); usually square or rectangular with pyramidal hopper bottom.</td>\n'
              '      <td>Tall ($H \\ge 3B\\text{–}5B$); predominantly circular cylindrical shell resisting hoop '
              'tension.</td>\n'
              '    </tr>\n'
              '  </tbody>\n'
              '</table>\n'
              '</div>\n'
              '<div class="sol-heading">2. Critical Limiting Height Criterion:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Airy\'s Transition '
              "Threshold:</strong> $h_{crit} = b\\left[\\mu + \\sqrt{\\frac{\\mu(1+\\mu^2)}{\\mu+\\mu'}}\\right]$. "
              'Bins with $h \\le h_{crit}$ are designed as Bunkers; bins with $h > h_{crit}$ are designed as Silos. '
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Thermal power station coal bins are '
              'shallow square bunkers, whereas cement and grain storage towers are tall circular silos.</div>',
  'topic': 'Engineering Differences Between Bunkers and Silos',
  'topic_id': 'rcc_bunker_vs_silos_differences',
  'type': 'Theory',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_silo_design_janssen',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Design Procedure '
                        'of RCC Cylindrical Silo" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Cylindrical Silo — Janssen Stress Model & Wall/Hopper '
                        'Reinforcement Layout</span></div>\n'
                        '<div class="sol-heading">1. Step-by-Step Design Procedure for RCC Silos (IS 4995 Parts I '
                        '&amp; II):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Material Properties &amp; Silo '
                        'Geometry:</strong><br>&bull; Fix unit weight $\\gamma$, internal friction $\\phi$, wall '
                        "friction $\\phi'$ (filling &amp; emptying), and pressure ratio $K$.<br>&bull; Select internal "
                        'diameter $D$ and cylindrical height $H$ from required volume $V = \\frac{\\pi}{4} D^2 H$ '
                        '($H/D \\ge 2.5$). Compute hydraulic radius $R_h = D/4$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Pressure Analysis via Janssen\'s '
                        "Theory:</strong><br>&bull; Calculate horizontal pressure $p_h = \\frac{\\gamma R_h}{\\mu'}[1 "
                        "- e^{-\\mu' K h / R_h}]$ and vertical pressure $p_v = p_h / K$ at intervals down to "
                        'base.<br>&bull; Apply dynamic overpressure factor ($1.35\\text{–}1.75$ per IS 4995 Part I) '
                        'for emptying/discharge surge.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Cylindrical Wall Thickness &amp; '
                        'Hoop Steel:</strong><br>&bull; Compute hoop tension $T = p_{h, des} \\cdot \\frac{D}{2}$ and '
                        'hoop steel $A_{st, hoop} = \\frac{T}{\\sigma_{st}}$ ($\\sigma_{st} = 130\\text{ N/mm}^2$ for '
                        'crack control).<br>&bull; Size wall thickness $t \\ge 150\\text{ mm}$ checking uncracked '
                        'tensile stress $\\sigma_{ct} \\le \\sigma_{ct, perm}$.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Step 4 — Vertical Compression &amp; '
                        'Buckling Check:</strong><br>&bull; Compute total friction load $W_w = (\\gamma H - p_{v, '
                        'fill}) R_h$ per metre perimeter plus self-weight.<br>&bull; Verify compressive stress '
                        '$\\sigma_{cc} \\le \\sigma_{cc, perm}$ and provide minimum $0.3\\%$ vertical bars on both '
                        'faces.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Step 5 — Conical '
                        'Hopper, Ring Beam &amp; Staging Columns:</strong><br>&bull; Slope conical hopper at $\\theta '
                        '\\ge \\phi + 15^\\circ$; design for meridional hanging tension $T_m$ and hoop '
                        'tension.<br>&bull; Design bottom ring girder and supporting columns/raft for gravity loads '
                        'plus wind/seismic overturning. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Unlike water tanks where '
                        'pressure rises indefinitely with depth, silo lateral pressure saturates below ~2.5 diameters '
                        'depth due to wall friction arching.</div>',
  'id': 'rcc_2024_q5_b',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (b)',
  'qno': 'Q.5 (b)',
  'question': 'Discuss the Design procedure of silo.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Design Procedure of RCC '
              'Cylindrical Silo" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Cylindrical Silo — Janssen Stress Model & Wall/Hopper Reinforcement Layout</span></div>\n'
              '<div class="sol-heading">1. Step-by-Step Design Procedure for RCC Silos (IS 4995 Parts I &amp; '
              'II):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Material Properties &amp; Silo '
              'Geometry:</strong><br>&bull; Fix unit weight $\\gamma$, internal friction $\\phi$, wall friction '
              "$\\phi'$ (filling &amp; emptying), and pressure ratio $K$.<br>&bull; Select internal diameter $D$ and "
              'cylindrical height $H$ from required volume $V = \\frac{\\pi}{4} D^2 H$ ($H/D \\ge 2.5$). Compute '
              'hydraulic radius $R_h = D/4$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Pressure Analysis via Janssen\'s '
              "Theory:</strong><br>&bull; Calculate horizontal pressure $p_h = \\frac{\\gamma R_h}{\\mu'}[1 - "
              "e^{-\\mu' K h / R_h}]$ and vertical pressure $p_v = p_h / K$ at intervals down to base.<br>&bull; Apply "
              'dynamic overpressure factor ($1.35\\text{–}1.75$ per IS 4995 Part I) for emptying/discharge '
              'surge.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Cylindrical Wall Thickness &amp; Hoop '
              'Steel:</strong><br>&bull; Compute hoop tension $T = p_{h, des} \\cdot \\frac{D}{2}$ and hoop steel '
              '$A_{st, hoop} = \\frac{T}{\\sigma_{st}}$ ($\\sigma_{st} = 130\\text{ N/mm}^2$ for crack '
              'control).<br>&bull; Size wall thickness $t \\ge 150\\text{ mm}$ checking uncracked tensile stress '
              '$\\sigma_{ct} \\le \\sigma_{ct, perm}$.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Step 4 — Vertical Compression &amp; Buckling '
              'Check:</strong><br>&bull; Compute total friction load $W_w = (\\gamma H - p_{v, fill}) R_h$ per metre '
              'perimeter plus self-weight.<br>&bull; Verify compressive stress $\\sigma_{cc} \\le \\sigma_{cc, perm}$ '
              'and provide minimum $0.3\\%$ vertical bars on both faces.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Step 5 — Conical Hopper, Ring '
              'Beam &amp; Staging Columns:</strong><br>&bull; Slope conical hopper at $\\theta \\ge \\phi + '
              '15^\\circ$; design for meridional hanging tension $T_m$ and hoop tension.<br>&bull; Design bottom ring '
              'girder and supporting columns/raft for gravity loads plus wind/seismic overturning. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Unlike water tanks where pressure rises '
              'indefinitely with depth, silo lateral pressure saturates below ~2.5 diameters depth due to wall '
              'friction arching.</div>',
  'topic': 'Step-by-Step Structural Design Procedure for Silos',
  'topic_id': 'rcc_silo_design_janssen',
  'type': 'Theory',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_carpenter_reissner_methods',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2024',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Comparison of Carpenter and Reissner Methods for Fixed Base Circular Tanks" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Fixed-Base '
                        'Cylindrical Wall Behavior — Hoop Tension vs Vertical Bending Moment</span></div>\n'
                        '<div class="sol-heading">1. Step-by-Step Comparison: Carpenter\'s vs Reissner\'s '
                        'Method:</div>\n'
                        '<div class="sol-table-wrap">\n'
                        '<table class="sol-table">\n'
                        '  <thead>\n'
                        '    <tr>\n'
                        '      <th>Parameter</th>\n'
                        "      <th>Carpenter's Method</th>\n"
                        "      <th>Reissner's Method</th>\n"
                        '    </tr>\n'
                        '  </thead>\n'
                        '  <tbody>\n'
                        '    <tr>\n'
                        '      <td><strong>Theoretical Basis</strong></td>\n'
                        "      <td>Uses Reynold's Handbook empirical coefficients ($F, K_1, K_2$) indexed by "
                        '$\\frac{H}{T}$ and $\\frac{H}{D}$: $M_{max} = F w H^3$, max hoop tension $T_H = w H '
                        '\\frac{D}{2}(1 - K_1)$ at height $K_1 H$ above base.</td>\n'
                        '      <td>Exact cylindrical thin-shell elasticity solving $\\frac{d^4 w}{dy^4} + 4\\beta^4 w '
                        '= \\frac{p(y)}{D}$, tabulated against non-dimensional parameter $K = \\frac{12 H^4}{D^2 '
                        'T^2}$.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Interpolation &amp; Equations</strong></td>\n'
                        '      <td>Linear interpolation between $\\frac{H}{T}$ and $\\frac{H}{D}$ values to evaluate '
                        'cantilever moment ($F$), peak tension height ($K_1$), and tension factor ($K_2$).</td>\n'
                        '      <td>Logarithmic interpolation with $\\log K$ between $K = 1000$ and $10000$ for '
                        '$\\beta$ (max hoop tension $\\beta p \\frac{D}{2}$) and location $\\gamma H$.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Accuracy &amp; Range</strong></td>\n'
                        '      <td>Rapid for routine fixed/hinged circular tanks, though slightly approximates peak '
                        'hoop location when $H^2/Dt > 12$.</td>\n'
                        '      <td>Mathematically exact across all $H^2/Dt$ ratios; directly forms the basis for IS '
                        '3370 (Part IV) Tables 9, 10, and 11.</td>\n'
                        '    </tr>\n'
                        '  </tbody>\n'
                        '</table>\n'
                        '</div>\n'
                        '<div class="sol-heading">2. Key Analytical Formulations:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Carpenter\'s Design Equations:</strong> '
                        '$M_{max} = F w H^3$, $T_{max} = \\frac{1}{2} w H D K_2$ (or $w H \\frac{D}{2}(1 - K_1)$) '
                        'occurring at $L = K_1 H$ above base.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Reissner\'s Shell Parameter &amp; '
                        'Interpolation:</strong> $K = \\frac{12 H^4}{D^2 T^2}$; $\\beta = \\beta_{1000} + '
                        '(\\beta_{10000} - \\beta_{1000})\\frac{\\log K - \\log 1000}{\\log 10000 - \\log 1000}$, '
                        'giving $T_{max} = \\beta w H \\frac{D}{2}$ at $\\gamma H$ above base.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> '
                        "<strong>Conclusion:</strong> Reissner's method (and IS 3370 shell tables derived from it) is "
                        "more rigorous and exact across the full tank height, while Carpenter's method gives a quick "
                        'check for $M_{max}$ and $T_{max}$. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Fixed-base vertical bending '
                        'moments attenuate within ~$2.5\\sqrt{R T}$ above the base slab, leaving the upper wall in '
                        'nearly pure hoop tension.</div>',
  'id': 'rcc_2024_q5_c',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (c)',
  'qno': 'Q.5 (c)',
  'question': "Differentiate between carpenter's and Reissner's method of designing circular tanks with fixed at base.",
  'rep_count': '2x',
  'rep_frequency': '2 of 5 Papers',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Comparison of '
              'Carpenter and Reissner Methods for Fixed Base Circular Tanks" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Figure: Fixed-Base Cylindrical Wall Behavior — Hoop Tension vs '
              'Vertical Bending Moment</span></div>\n'
              '<div class="sol-heading">1. Step-by-Step Comparison: Carpenter\'s vs Reissner\'s Method:</div>\n'
              '<div class="sol-table-wrap">\n'
              '<table class="sol-table">\n'
              '  <thead>\n'
              '    <tr>\n'
              '      <th>Parameter</th>\n'
              "      <th>Carpenter's Method</th>\n"
              "      <th>Reissner's Method</th>\n"
              '    </tr>\n'
              '  </thead>\n'
              '  <tbody>\n'
              '    <tr>\n'
              '      <td><strong>Theoretical Basis</strong></td>\n'
              "      <td>Uses Reynold's Handbook empirical coefficients ($F, K_1, K_2$) indexed by $\\frac{H}{T}$ and "
              '$\\frac{H}{D}$: $M_{max} = F w H^3$, max hoop tension $T_H = w H \\frac{D}{2}(1 - K_1)$ at height $K_1 '
              'H$ above base.</td>\n'
              '      <td>Exact cylindrical thin-shell elasticity solving $\\frac{d^4 w}{dy^4} + 4\\beta^4 w = '
              '\\frac{p(y)}{D}$, tabulated against non-dimensional parameter $K = \\frac{12 H^4}{D^2 T^2}$.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Interpolation &amp; Equations</strong></td>\n'
              '      <td>Linear interpolation between $\\frac{H}{T}$ and $\\frac{H}{D}$ values to evaluate cantilever '
              'moment ($F$), peak tension height ($K_1$), and tension factor ($K_2$).</td>\n'
              '      <td>Logarithmic interpolation with $\\log K$ between $K = 1000$ and $10000$ for $\\beta$ (max '
              'hoop tension $\\beta p \\frac{D}{2}$) and location $\\gamma H$.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Accuracy &amp; Range</strong></td>\n'
              '      <td>Rapid for routine fixed/hinged circular tanks, though slightly approximates peak hoop '
              'location when $H^2/Dt > 12$.</td>\n'
              '      <td>Mathematically exact across all $H^2/Dt$ ratios; directly forms the basis for IS 3370 (Part '
              'IV) Tables 9, 10, and 11.</td>\n'
              '    </tr>\n'
              '  </tbody>\n'
              '</table>\n'
              '</div>\n'
              '<div class="sol-heading">2. Key Analytical Formulations:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Carpenter\'s Design Equations:</strong> $M_{max} = F '
              'w H^3$, $T_{max} = \\frac{1}{2} w H D K_2$ (or $w H \\frac{D}{2}(1 - K_1)$) occurring at $L = K_1 H$ '
              'above base.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Reissner\'s Shell Parameter &amp; '
              'Interpolation:</strong> $K = \\frac{12 H^4}{D^2 T^2}$; $\\beta = \\beta_{1000} + (\\beta_{10000} - '
              '\\beta_{1000})\\frac{\\log K - \\log 1000}{\\log 10000 - \\log 1000}$, giving $T_{max} = \\beta w H '
              '\\frac{D}{2}$ at $\\gamma H$ above base.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Conclusion:</strong> '
              "Reissner's method (and IS 3370 shell tables derived from it) is more rigorous and exact across the full "
              "tank height, while Carpenter's method gives a quick check for $M_{max}$ and $T_{max}$. [Safe]</li>\n"
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Fixed-base vertical bending moments '
              'attenuate within ~$2.5\\sqrt{R T}$ above the base slab, leaving the upper wall in nearly pure hoop '
              'tension.</div>',
  'topic': "Carpenter's vs Reissner's Method for Fixed-Base Circular Tanks",
  'topic_id': 'rcc_carpenter_reissner_methods',
  'type': 'Theory',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2024},
 {'bl': 'BL3',
  'cluster_id': 'rcc_intze_tank_superstructure',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze '
                        'Overhead Water Tank 12 m x 6 m Superstructure Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Intze Overhead Tank — Structural Components & '
                        'Balanced Thrust Equilibrium</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section '
                        'Structural Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Vertical Half-Section Reinforcement — Domes, Wall Rings, '
                        'Cone & Ring Girder</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometry &amp; Material Parameters:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Cylindrical wall $D = '
                        '12.0\\text{ m}$ ($R_1 = 6.0\\text{ m}$), $H = 6.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome '
                        '$h_1 = 2.4\\text{ m} \\implies R_{top} = \\frac{6^2+2.4^2}{4.8} = 8.70\\text{ m}$ ($\\theta_1 '
                        '= 43.6^\\circ$). Conical dome $D = 12\\text{ m}$ to $D_0 = 7.0\\text{ m}$, $H_c = 2.5\\text{ '
                        'm} \\implies \\tan\\alpha = \\frac{2.5}{2.5} = 1.0 \\implies \\alpha = 45^\\circ, L_c = '
                        '3.536\\text{ m}$. Bottom dome $h_2 = 1.4\\text{ m} \\implies R_{bot} = '
                        '\\frac{3.5^2+1.4^2}{2.8} = 5.075\\text{ m}$ ($\\theta_2 = 43.6^\\circ$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 '
                        'steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Component-by-Component Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Top Dome ($t_1 = 100\\text{ '
                        'mm}$):</strong> $w = 4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 8.70}{1 + \\cos '
                        '43.6^\\circ} = 20.19\\text{ kN/m}$ ($\\sigma = 0.20\\text{ N/mm}^2$ [Safe]). Provide '
                        '<strong>8 mm @ 180 mm c/c</strong> mesh.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times '
                        '350\\text{ mm}$):</strong> $H_1 = 20.19 \\cos 43.6^\\circ = 14.62\\text{ kN/m} \\implies T = '
                        '14.62 \\times 6.0 = 87.72\\text{ kN} \\implies A_{st} = 675\\text{ mm}^2 \\implies$ Provide '
                        '<strong>4 nos. 16 mm dia bars</strong> ($804\\text{ mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 6.0\\text{ m}, D = '
                        '12.0\\text{ m}, t = 250\\text{ mm}$):</strong><br>&bull; Max hoop tension: $T_{max} = 10 '
                        '\\times 6.0 \\times 6.0 = 360.0\\text{ kN/m} \\implies A_{st} = \\frac{360000}{130} = '
                        '2769\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>20 mm dia hoops @ 180 mm c/c</strong> '
                        'both faces ($A_{st, prov} = 3490\\text{ mm}^2/\\text{m}$).<br>&bull; Concrete stress: '
                        '$\\sigma_{ct} = \\frac{360000}{250000 + 10(3490)} = 1.264\\text{ N/mm}^2 < 1.3\\text{ '
                        'N/mm}^2$ [Safe &amp; Watertight].</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}$) '
                        '&amp; Bottom Dome ($t_b = 180\\text{ mm}$):</strong><br>&bull; Total gravity load at base of '
                        'cone (top dome $526$ + $B_1$ $99$ + wall $1497$ + $B_2$ $85$ + cone $661$ + annular water '
                        'above cone $5254$) $= 8122\\text{ kN} \\implies V_1 = 369.3\\text{ kN/m}, H_{in} = '
                        '369.3\\text{ kN/m}$. Provide <strong>16 mm hoops @ 130 mm c/c</strong> + <strong>12 mm @ 140 '
                        'mm c/c</strong> along slope.<br>&bull; Bottom dome load (water $3170$ + dome $200$) $= '
                        '3370\\text{ kN} \\implies V_2 = 153.2\\text{ kN/m}, H_{out} = \\frac{153.2}{\\tan '
                        '43.6^\\circ} = 160.9\\text{ kN/m}$. Provide <strong>12 mm @ 140 mm c/c</strong> both '
                        'ways.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Bottom Ring Girder '
                        '($B_3$ over 8 Columns at $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Net inward thrust '
                        '$H_{net} = 369.3 - 160.9 = 208.4\\text{ kN/m} \\implies$ Hoop compression $C = 208.4 \\times '
                        '3.5 = 729.4\\text{ kN}$.<br>&bull; <strong>Final Answer:</strong> Girder size '
                        '<strong>$600\\text{ mm} \\times 1000\\text{ mm}$</strong> with <strong>8 nos. 25 mm dia '
                        'bars</strong>, 4 nos. 16 mm side-face bars, and 10 mm 4-legged stirrups @ 140 mm c/c. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Deep cylindrical tanks '
                        '($6\\text{ m}$ height) require $250\\text{ mm}$ wall thickness to prevent uncracked tensile '
                        'stress from exceeding $1.3\\text{ N/mm}^2$.</div>',
  'id': 'rcc_2023_q1_main',
  'is_or': False,
  'marks': 34,
  'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1',
  'qno': 'Q.1',
  'question': 'Design the super structure of an Intze water tank with cylindrical walls of 12 m diameter and 6 m '
              'height. The rise of top and bottom dome is 2.4 m and 1.4 m respectively. The vertical height of conical '
              'dome is 2.5 m and diameter of ring girder at the junction of conical and bottom spherical dome is 7 m.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze Overhead '
              'Water Tank 12 m x 6 m Superstructure Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Intze Overhead Tank — Structural Components & Balanced Thrust '
              'Equilibrium</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section Structural '
              'Reinforcement" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Vertical Half-Section Reinforcement — Domes, Wall Rings, Cone & Ring Girder</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometry &amp; Material Parameters:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Cylindrical wall $D = '
              '12.0\\text{ m}$ ($R_1 = 6.0\\text{ m}$), $H = 6.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome $h_1 = '
              '2.4\\text{ m} \\implies R_{top} = \\frac{6^2+2.4^2}{4.8} = 8.70\\text{ m}$ ($\\theta_1 = 43.6^\\circ$). '
              'Conical dome $D = 12\\text{ m}$ to $D_0 = 7.0\\text{ m}$, $H_c = 2.5\\text{ m} \\implies \\tan\\alpha = '
              '\\frac{2.5}{2.5} = 1.0 \\implies \\alpha = 45^\\circ, L_c = 3.536\\text{ m}$. Bottom dome $h_2 = '
              '1.4\\text{ m} \\implies R_{bot} = \\frac{3.5^2+1.4^2}{2.8} = 5.075\\text{ m}$ ($\\theta_2 = '
              '43.6^\\circ$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{cbc} = '
              '8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = '
              '130\\text{ N/mm}^2$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Component-by-Component Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Top Dome ($t_1 = 100\\text{ mm}$):</strong> $w = '
              '4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 8.70}{1 + \\cos 43.6^\\circ} = 20.19\\text{ '
              'kN/m}$ ($\\sigma = 0.20\\text{ N/mm}^2$ [Safe]). Provide <strong>8 mm @ 180 mm c/c</strong> mesh.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times 350\\text{ '
              'mm}$):</strong> $H_1 = 20.19 \\cos 43.6^\\circ = 14.62\\text{ kN/m} \\implies T = 14.62 \\times 6.0 = '
              '87.72\\text{ kN} \\implies A_{st} = 675\\text{ mm}^2 \\implies$ Provide <strong>4 nos. 16 mm dia '
              'bars</strong> ($804\\text{ mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 6.0\\text{ m}, D = '
              '12.0\\text{ m}, t = 250\\text{ mm}$):</strong><br>&bull; Max hoop tension: $T_{max} = 10 \\times 6.0 '
              '\\times 6.0 = 360.0\\text{ kN/m} \\implies A_{st} = \\frac{360000}{130} = 2769\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; Provide <strong>20 mm dia hoops @ 180 mm c/c</strong> both faces ($A_{st, '
              'prov} = 3490\\text{ mm}^2/\\text{m}$).<br>&bull; Concrete stress: $\\sigma_{ct} = \\frac{360000}{250000 '
              '+ 10(3490)} = 1.264\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe &amp; Watertight].</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}$) &amp; Bottom '
              'Dome ($t_b = 180\\text{ mm}$):</strong><br>&bull; Total gravity load at base of cone (top dome $526$ + '
              '$B_1$ $99$ + wall $1497$ + $B_2$ $85$ + cone $661$ + annular water above cone $5254$) $= 8122\\text{ '
              'kN} \\implies V_1 = 369.3\\text{ kN/m}, H_{in} = 369.3\\text{ kN/m}$. Provide <strong>16 mm hoops @ 130 '
              'mm c/c</strong> + <strong>12 mm @ 140 mm c/c</strong> along slope.<br>&bull; Bottom dome load (water '
              '$3170$ + dome $200$) $= 3370\\text{ kN} \\implies V_2 = 153.2\\text{ kN/m}, H_{out} = '
              '\\frac{153.2}{\\tan 43.6^\\circ} = 160.9\\text{ kN/m}$. Provide <strong>12 mm @ 140 mm c/c</strong> '
              'both ways.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Bottom Ring Girder ($B_3$ '
              'over 8 Columns at $D_0 = 7.0\\text{ m}$):</strong><br>&bull; Net inward thrust $H_{net} = 369.3 - 160.9 '
              '= 208.4\\text{ kN/m} \\implies$ Hoop compression $C = 208.4 \\times 3.5 = 729.4\\text{ kN}$.<br>&bull; '
              '<strong>Final Answer:</strong> Girder size <strong>$600\\text{ mm} \\times 1000\\text{ mm}$</strong> '
              'with <strong>8 nos. 25 mm dia bars</strong>, 4 nos. 16 mm side-face bars, and 10 mm 4-legged stirrups @ '
              '140 mm c/c. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Deep cylindrical tanks ($6\\text{ m}$ '
              'height) require $250\\text{ mm}$ wall thickness to prevent uncracked tensile stress from exceeding '
              '$1.3\\text{ N/mm}^2$.</div>',
  'topic': 'Intze Tank Superstructure (12m dia x 6m ht)',
  'topic_id': 'rcc_intze_tank_superstructure',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_square_bunker_design',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC '
                        'Square Bunker 800 kN Wheat with Wind and SBC Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Square Bunker Elevation & Reinforcement Details '
                        'for Vertical Bin & Hopper</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Top Rib Junction Beam '
                        'and Hopper Steel Section" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Typical Square Bunker Reinforcement Sections — Top Rib, '
                        'Junction Beam & Hopper</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions, Stored Wheat &amp; Pressure '
                        'Coefficient:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Storage Volume:</strong> $W = 800\\text{ '
                        'kN}$, Wheat $\\gamma = 8.5\\text{ kN/m}^3$, $\\mu = \\tan\\phi = 0.466 \\implies \\phi = '
                        '25^\\circ$. Volume $V = \\frac{800}{8.5} = 94.12\\text{ m}^3$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Plan &amp; Hopper Geometry:</strong> Adopt '
                        'square plan $a \\times a = 4.0\\text{ m} \\times 4.0\\text{ m}$ ($A = 16.0\\text{ m}^2$), '
                        'opening $0.5\\text{ m} \\times 0.5\\text{ m}$, hopper slope $\\theta = 45^\\circ$ ($\\ge '
                        '25^\\circ + 15^\\circ = 40^\\circ$):\n'
                        '    $$h_h = \\frac{4.0 - 0.5}{2} = 1.75\\text{ m}, \\quad V_{hopper} = \\frac{1.75}{3}(4.0^2 '
                        '+ 0.5^2 + 4.0 \\times 0.5) = 10.65\\text{ m}^3$$\n'
                        '    $$V_{surcharge} = \\frac{1}{3}(4.0^2)(2.0 \\tan 25^\\circ) = 4.97\\text{ m}^3 \\implies '
                        'V_{vert} = 94.12 - 10.65 - 4.97 = 78.50\\text{ m}^3$$\n'
                        '    $$\\text{Vertical Wall Height } H_v = \\frac{78.50}{16.0} = 4.91\\text{ m} \\approx '
                        '5.0\\text{ m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Rankine Surcharged Coefficient ($\\beta = '
                        '\\phi = 25^\\circ$):</strong> $K_a = \\cos 25^\\circ = 0.906$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Vertical Bin Wall &amp; Hopper Design (M25, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Analysis ($H_v = '
                        '5.0\\text{ m}, p_h = K_a \\gamma H_v = 0.906 \\times 8.5 \\times 5.0 = 38.51\\text{ '
                        'kN/m}^2$):</strong><br>&bull; Corner support moment: $M_{corner} = \\frac{38.51 \\times '
                        '4.0^2}{12} = 51.35\\text{ kN}\\cdot\\text{m/m}$; Mid-span moment $M_{mid} = 25.67\\text{ '
                        'kN}\\cdot\\text{m/m}$.<br>&bull; Direct wall tension: $T = 38.51 \\times 2.0 = 77.02\\text{ '
                        'kN/m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness &amp; '
                        'Reinforcement:</strong> Adopt $D = 220\\text{ mm}$ ($d = 185\\text{ mm}$, $d_{req} = '
                        '183\\text{ mm}$).<br>&bull; Corner inner steel: $A_{st, corner} = \\frac{51.35 \\times 10^6 - '
                        '77.02 \\times 10^3(0.075)}{130 \\times 0.861 \\times 185} + \\frac{77.02 \\times 10^3}{130} = '
                        '2201 + 592 = 2793\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>20 mm @ 110 mm '
                        'c/c</strong> ($2856\\text{ mm}^2/\\text{m}$) with $150 \\times 150\\text{ mm}$ corner '
                        'haunches.<br>&bull; Mid-span outer steel: Provide <strong>16 mm @ 125 mm c/c</strong> '
                        '($1608\\text{ mm}^2/\\text{m}$); Vertical bars <strong>10 mm @ 180 mm c/c</strong> both '
                        'faces.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Hopper Bottom ($t = 160\\text{ '
                        'mm}$):</strong> $W_{total} = 800 + 80 = 880\\text{ kN} \\implies T_m = \\frac{880}{4 \\times '
                        '4.0 \\times 0.707} = 77.8\\text{ kN/m}$. Provide <strong>12 mm @ 130 mm c/c</strong> '
                        'horizontally and <strong>10 mm @ 130 mm c/c</strong> ($604\\text{ mm}^2/\\text{m}$) along '
                        'slope.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Staging Columns, Wind Stability &amp; Isolated Footings '
                        '($q_a = 160\\text{ kN/m}^2$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Columns &amp; '
                        'Footing Bearing Check ($p_w = 1.5\\text{ kN/m}^2$):</strong><br>&bull; Total vertical load on '
                        '4 columns (wheat $800$ + concrete bin/hopper/columns $\\approx 750$) $= 1550\\text{ kN} '
                        '\\implies P_{col} = 387.5\\text{ kN}$ (plus footing self-weight $10\\% \\approx 426\\text{ '
                        'kN}$).<br>&bull; Required footing area: $A_{req} = \\frac{426}{160} = 2.66\\text{ m}^2$. '
                        'Accounting for wind overturning ($M_{wind} \\approx 45\\text{ kN}\\cdot\\text{m}$/column), '
                        'adopt <strong>$2.0\\text{ m} \\times 2.0\\text{ m}$</strong> square footings ($A = 4.0\\text{ '
                        'm}^2, Z = \\frac{2.0^3}{6} = 1.33\\text{ m}^3$).<br>&bull; Maximum bearing pressure: $q_{max} '
                        '= \\frac{426}{4.0} + \\frac{45}{1.33} = 106.5 + 33.8 = 140.3\\text{ kN/m}^2 < 160\\text{ '
                        'kN/m}^2$ [Safe]; $q_{min} = 72.7\\text{ kN/m}^2 > 0$ (no tension).<br>&bull; <strong>Final '
                        'Answer:</strong> 4 corner columns <strong>$450 \\times 450\\text{ mm}$</strong> (8 nos. 20 mm '
                        'bars), braced at mid-height, on <strong>$2.0\\text{ m} \\times 2.0\\text{ m}$</strong> '
                        'footings ($D = 450\\text{ mm}$, 12 mm @ 150 mm c/c both ways). [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Lateral wind pressure of '
                        '$1.5\\text{ kN/m}^2$ over the elevated bin creates overturning moments that must be resisted '
                        'by rigid column-brace joints.</div>',
  'id': 'rcc_2023_q1_or1',
  'is_or': True,
  'marks': 34,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 [OR 1]',
  'qno': 'Q.1 [OR 1]',
  'question': 'Design a RCC square bunker to store 800 kN of wheat surcharged at angle of repose. The density of wheat '
              'is 8.5 kN/m³ and its coefficient of friction is 0.466. Bearing capacity of soil is 160 kN/m² and basic '
              'wind pressure is 1.5 kN/m².',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC Square Bunker '
              '800 kN Wheat with Wind and SBC Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Square Bunker Elevation & Reinforcement Details for Vertical Bin & '
              'Hopper</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Top Rib Junction Beam and '
              'Hopper Steel Section" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Typical Square Bunker Reinforcement Sections — Top Rib, Junction '
              'Beam & Hopper</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions, Stored Wheat &amp; Pressure Coefficient:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Storage Volume:</strong> $W = 800\\text{ kN}$, Wheat '
              '$\\gamma = 8.5\\text{ kN/m}^3$, $\\mu = \\tan\\phi = 0.466 \\implies \\phi = 25^\\circ$. Volume $V = '
              '\\frac{800}{8.5} = 94.12\\text{ m}^3$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Plan &amp; Hopper Geometry:</strong> Adopt square '
              'plan $a \\times a = 4.0\\text{ m} \\times 4.0\\text{ m}$ ($A = 16.0\\text{ m}^2$), opening $0.5\\text{ '
              'm} \\times 0.5\\text{ m}$, hopper slope $\\theta = 45^\\circ$ ($\\ge 25^\\circ + 15^\\circ = '
              '40^\\circ$):\n'
              '    $$h_h = \\frac{4.0 - 0.5}{2} = 1.75\\text{ m}, \\quad V_{hopper} = \\frac{1.75}{3}(4.0^2 + 0.5^2 + '
              '4.0 \\times 0.5) = 10.65\\text{ m}^3$$\n'
              '    $$V_{surcharge} = \\frac{1}{3}(4.0^2)(2.0 \\tan 25^\\circ) = 4.97\\text{ m}^3 \\implies V_{vert} = '
              '94.12 - 10.65 - 4.97 = 78.50\\text{ m}^3$$\n'
              '    $$\\text{Vertical Wall Height } H_v = \\frac{78.50}{16.0} = 4.91\\text{ m} \\approx 5.0\\text{ '
              'm}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Rankine Surcharged Coefficient ($\\beta = \\phi = '
              '25^\\circ$):</strong> $K_a = \\cos 25^\\circ = 0.906$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Vertical Bin Wall &amp; Hopper Design (M25, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Analysis ($H_v = 5.0\\text{ m}, p_h '
              '= K_a \\gamma H_v = 0.906 \\times 8.5 \\times 5.0 = 38.51\\text{ kN/m}^2$):</strong><br>&bull; Corner '
              'support moment: $M_{corner} = \\frac{38.51 \\times 4.0^2}{12} = 51.35\\text{ kN}\\cdot\\text{m/m}$; '
              'Mid-span moment $M_{mid} = 25.67\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Direct wall tension: $T = '
              '38.51 \\times 2.0 = 77.02\\text{ kN/m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness &amp; Reinforcement:</strong> Adopt '
              '$D = 220\\text{ mm}$ ($d = 185\\text{ mm}$, $d_{req} = 183\\text{ mm}$).<br>&bull; Corner inner steel: '
              '$A_{st, corner} = \\frac{51.35 \\times 10^6 - 77.02 \\times 10^3(0.075)}{130 \\times 0.861 \\times 185} '
              '+ \\frac{77.02 \\times 10^3}{130} = 2201 + 592 = 2793\\text{ mm}^2/\\text{m} \\implies$ Provide '
              '<strong>20 mm @ 110 mm c/c</strong> ($2856\\text{ mm}^2/\\text{m}$) with $150 \\times 150\\text{ mm}$ '
              'corner haunches.<br>&bull; Mid-span outer steel: Provide <strong>16 mm @ 125 mm c/c</strong> '
              '($1608\\text{ mm}^2/\\text{m}$); Vertical bars <strong>10 mm @ 180 mm c/c</strong> both faces.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Hopper Bottom ($t = 160\\text{ mm}$):</strong> '
              '$W_{total} = 800 + 80 = 880\\text{ kN} \\implies T_m = \\frac{880}{4 \\times 4.0 \\times 0.707} = '
              '77.8\\text{ kN/m}$. Provide <strong>12 mm @ 130 mm c/c</strong> horizontally and <strong>10 mm @ 130 mm '
              'c/c</strong> ($604\\text{ mm}^2/\\text{m}$) along slope.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Staging Columns, Wind Stability &amp; Isolated Footings ($q_a = '
              '160\\text{ kN/m}^2$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Columns &amp; Footing Bearing '
              'Check ($p_w = 1.5\\text{ kN/m}^2$):</strong><br>&bull; Total vertical load on 4 columns (wheat $800$ + '
              'concrete bin/hopper/columns $\\approx 750$) $= 1550\\text{ kN} \\implies P_{col} = 387.5\\text{ kN}$ '
              '(plus footing self-weight $10\\% \\approx 426\\text{ kN}$).<br>&bull; Required footing area: $A_{req} = '
              '\\frac{426}{160} = 2.66\\text{ m}^2$. Accounting for wind overturning ($M_{wind} \\approx 45\\text{ '
              'kN}\\cdot\\text{m}$/column), adopt <strong>$2.0\\text{ m} \\times 2.0\\text{ m}$</strong> square '
              'footings ($A = 4.0\\text{ m}^2, Z = \\frac{2.0^3}{6} = 1.33\\text{ m}^3$).<br>&bull; Maximum bearing '
              'pressure: $q_{max} = \\frac{426}{4.0} + \\frac{45}{1.33} = 106.5 + 33.8 = 140.3\\text{ kN/m}^2 < '
              '160\\text{ kN/m}^2$ [Safe]; $q_{min} = 72.7\\text{ kN/m}^2 > 0$ (no tension).<br>&bull; <strong>Final '
              'Answer:</strong> 4 corner columns <strong>$450 \\times 450\\text{ mm}$</strong> (8 nos. 20 mm bars), '
              'braced at mid-height, on <strong>$2.0\\text{ m} \\times 2.0\\text{ m}$</strong> footings ($D = '
              '450\\text{ mm}$, 12 mm @ 150 mm c/c both ways). [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Lateral wind pressure of $1.5\\text{ '
              'kN/m}^2$ over the elevated bin creates overturning moments that must be resisted by rigid column-brace '
              'joints.</div>',
  'topic': 'RCC Square Bunker for Wheat (SBC 160 kN/m²)',
  'topic_id': 'rcc_square_bunker_design',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_flat_slab_interior_design',
  'co': 'CO5',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Interior Panel 5 m x 6 m Two-Way Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Flat Slab Direct Design Method — Moment Distribution & '
                        'Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips and Critical Shear Planes" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column '
                        'Strip, Middle Strip & Two-Way Punching Shear Cones</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometry &amp; Loads (M20, Fe 415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Panel Sizing:</strong> $L_1 = 6.0\\text{ '
                        'm}$ (long span), $L_2 = 5.0\\text{ m}$ (short span). $D_c = 0.25 L_1 = 1.50\\text{ m}$, '
                        '$D_{col} = 500\\text{ mm}$; Drop $2.2\\text{ m} \\times 2.0\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge '
                        '\\frac{6000}{32} = 188\\text{ mm} \\implies$ Adopt <strong>$t_s = 200\\text{ mm}$</strong> '
                        '($d = 170\\text{ mm}$); Drop <strong>$D_{drop} = 260\\text{ mm}$</strong> ($d_{drop} = '
                        '225\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab ($5.00$) + '
                        'Drop avg ($0.22$) + Finish ($1.00$) + LL ($6.00$) $= 12.22\\text{ kN/m}^2 \\implies w_u = 1.5 '
                        '\\times 12.22 = 18.33\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Static Moments (Long &amp; Short Directions):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Long Span ($L_1 = 6.0\\text{ m}, L_2 = '
                        '5.0\\text{ m}$):</strong> $L_{n1} = 6.0 - 1.5 = 4.5\\text{ m}$, $W_1 = 18.33 \\times 5.0 '
                        '\\times 4.5 = 412.4\\text{ kN} \\implies M_{01} = \\frac{412.4 \\times 4.5}{8} = 232.0\\text{ '
                        'kN}\\cdot\\text{m}$.<br>&bull; $M_{u,-} = 150.8\\text{ kN}\\cdot\\text{m}$ (CS $113.1$, MS '
                        '$37.7$); $M_{u,+} = 81.2\\text{ kN}\\cdot\\text{m}$ (CS $48.7$, MS $32.5$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Short Span ($L_1\' = 5.0\\text{ m}, L_2\' '
                        '= 6.0\\text{ m}$):</strong> $L_{n2} = 5.0 - 1.5 = 3.5\\text{ m}$, $W_2 = 18.33 \\times 6.0 '
                        '\\times 3.5 = 384.9\\text{ kN} \\implies M_{02} = \\frac{384.9 \\times 3.5}{8} = 168.4\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Two-Way Steel &amp; Punching Shear Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Long-Span Strip Steel ($2.5\\text{ m}$ '
                        'width, Fe 415):</strong><br>&bull; CS Neg ($113.1\\text{ kN}\\cdot\\text{m}, d = 225$): '
                        '$A_{st} = 1471\\text{ mm}^2$ ($588\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 180 '
                        'mm c/c</strong> ($628\\text{ mm}^2/\\text{m}$) at top.<br>&bull; CS Pos ($48.7\\text{ '
                        'kN}\\cdot\\text{m}, d = 170$): $A_{st} = 824\\text{ mm}^2$ ($330\\text{ mm}^2/\\text{m}$) '
                        '$\\implies$ <strong>10 mm @ 220 mm c/c</strong> ($357\\text{ mm}^2/\\text{m}$) at '
                        'bottom.<br>&bull; Middle Strip (Top &amp; Bottom): <strong>10 mm @ 250 mm c/c</strong> '
                        '($314\\text{ mm}^2/\\text{m} \\ge 240\\text{ min}$). (Short span uses same spacing with '
                        '$d-10\\text{ mm}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear '
                        'Check ($\\tau_c = 0.25\\sqrt{20} = 1.118\\text{ N/mm}^2$):</strong><br>&bull; Plane 1: $b_0 = '
                        '\\pi(1500 + 225) = 5419\\text{ mm}$, $V_u = 18.33(30 - 2.34) = 507.0\\text{ kN} \\implies '
                        '\\tau_v = \\frac{507000}{5419 \\times 225} = 0.416\\text{ N/mm}^2 < 1.118\\text{ N/mm}^2$ '
                        '[Safe].<br>&bull; <strong>Final Answer:</strong> Slab <strong>$200\\text{ mm}$</strong>, Drop '
                        '<strong>$260\\text{ mm}$</strong>; CS Top <strong>12 mm @ 180 mm c/c</strong>, CS Bot '
                        '<strong>10 mm @ 220 mm c/c</strong>, MS <strong>10 mm @ 250 mm c/c</strong>. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Rectangular flat slabs require '
                        'independent $M_0$ evaluations along both $6.0\\text{ m}$ ($L_n = 4.5\\text{ m}$) and '
                        '$5.0\\text{ m}$ ($L_n = 3.5\\text{ m}$) axes.</div>',
  'id': 'rcc_2023_q1_or2',
  'is_or': True,
  'marks': 34,
  'obe': {'bl': 'BL3', 'co': 'CO5', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 [OR 2]',
  'qno': 'Q.1 [OR 2]',
  'question': 'Design the interior panel of flat slab (slab with drop and column with column head) 5 m * 6 m in size, '
              'for the super imposed load of 6 kN/m². Provide two way reinforcements. Use M20 concrete and Fe415 '
              'steel. Sketch the reinforcement details.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Interior Panel '
              '5 m x 6 m Two-Way Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Flat Slab Direct Design Method — Moment Distribution & '
              'Reinforcement</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips and Critical Shear Planes" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Column Strip, Middle '
              'Strip & Two-Way Punching Shear Cones</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometry &amp; Loads (M20, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Panel Sizing:</strong> $L_1 = 6.0\\text{ m}$ (long '
              'span), $L_2 = 5.0\\text{ m}$ (short span). $D_c = 0.25 L_1 = 1.50\\text{ m}$, $D_{col} = 500\\text{ '
              'mm}$; Drop $2.2\\text{ m} \\times 2.0\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge \\frac{6000}{32} = '
              '188\\text{ mm} \\implies$ Adopt <strong>$t_s = 200\\text{ mm}$</strong> ($d = 170\\text{ mm}$); Drop '
              '<strong>$D_{drop} = 260\\text{ mm}$</strong> ($d_{drop} = 225\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab ($5.00$) + Drop avg '
              '($0.22$) + Finish ($1.00$) + LL ($6.00$) $= 12.22\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 12.22 = '
              '18.33\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Static Moments (Long &amp; Short Directions):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Long Span ($L_1 = 6.0\\text{ m}, L_2 = 5.0\\text{ '
              'm}$):</strong> $L_{n1} = 6.0 - 1.5 = 4.5\\text{ m}$, $W_1 = 18.33 \\times 5.0 \\times 4.5 = '
              '412.4\\text{ kN} \\implies M_{01} = \\frac{412.4 \\times 4.5}{8} = 232.0\\text{ '
              'kN}\\cdot\\text{m}$.<br>&bull; $M_{u,-} = 150.8\\text{ kN}\\cdot\\text{m}$ (CS $113.1$, MS $37.7$); '
              '$M_{u,+} = 81.2\\text{ kN}\\cdot\\text{m}$ (CS $48.7$, MS $32.5$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Short Span ($L_1\' = 5.0\\text{ m}, L_2\' = '
              '6.0\\text{ m}$):</strong> $L_{n2} = 5.0 - 1.5 = 3.5\\text{ m}$, $W_2 = 18.33 \\times 6.0 \\times 3.5 = '
              '384.9\\text{ kN} \\implies M_{02} = \\frac{384.9 \\times 3.5}{8} = 168.4\\text{ '
              'kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Two-Way Steel &amp; Punching Shear Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Long-Span Strip Steel ($2.5\\text{ m}$ width, Fe '
              '415):</strong><br>&bull; CS Neg ($113.1\\text{ kN}\\cdot\\text{m}, d = 225$): $A_{st} = 1471\\text{ '
              'mm}^2$ ($588\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>12 mm @ 180 mm c/c</strong> ($628\\text{ '
              'mm}^2/\\text{m}$) at top.<br>&bull; CS Pos ($48.7\\text{ kN}\\cdot\\text{m}, d = 170$): $A_{st} = '
              '824\\text{ mm}^2$ ($330\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>10 mm @ 220 mm c/c</strong> '
              '($357\\text{ mm}^2/\\text{m}$) at bottom.<br>&bull; Middle Strip (Top &amp; Bottom): <strong>10 mm @ '
              '250 mm c/c</strong> ($314\\text{ mm}^2/\\text{m} \\ge 240\\text{ min}$). (Short span uses same spacing '
              'with $d-10\\text{ mm}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear Check '
              '($\\tau_c = 0.25\\sqrt{20} = 1.118\\text{ N/mm}^2$):</strong><br>&bull; Plane 1: $b_0 = \\pi(1500 + '
              '225) = 5419\\text{ mm}$, $V_u = 18.33(30 - 2.34) = 507.0\\text{ kN} \\implies \\tau_v = '
              '\\frac{507000}{5419 \\times 225} = 0.416\\text{ N/mm}^2 < 1.118\\text{ N/mm}^2$ [Safe].<br>&bull; '
              '<strong>Final Answer:</strong> Slab <strong>$200\\text{ mm}$</strong>, Drop <strong>$260\\text{ '
              'mm}$</strong>; CS Top <strong>12 mm @ 180 mm c/c</strong>, CS Bot <strong>10 mm @ 220 mm c/c</strong>, '
              'MS <strong>10 mm @ 250 mm c/c</strong>. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Rectangular flat slabs require independent '
              '$M_0$ evaluations along both $6.0\\text{ m}$ ($L_n = 4.5\\text{ m}$) and $5.0\\text{ m}$ ($L_n = '
              '3.5\\text{ m}$) axes.</div>',
  'topic': 'Interior Panel Flat Slab Design (5m x 6m)',
  'topic_id': 'rcc_flat_slab_interior_design',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_circular_tank_fixed_base',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Circular Tank Fixed at Base 450 kL Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Fixed-Base Circular Tank (450 kL) — Hoop Tension, '
                        'Cantilever Moment & Reinforcement</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Dimension Ratio ($H^2/Dt$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Capacity $V = '
                        '450\\text{ kL} = 450\\text{ m}^3$. Assume water depth $H = 4.5\\text{ m}$, Freeboard $FB = '
                        '0.3\\text{ m}$ ($H_t = 4.8\\text{ m}$).\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 450 \\implies D = \\sqrt{\\frac{400}{\\pi}} = '
                        '11.28\\text{ m} \\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Thickness:</strong> M25 '
                        'concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = '
                        '130\\text{ N/mm}^2$). Adopt wall thickness $t = 220\\text{ mm} = 0.22\\text{ m}$ ($d = '
                        '185\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Dimension Parameter:</strong> '
                        '$\\frac{H^2}{D \\cdot t} = \\frac{4.5^2}{11.5 \\times 0.22} = \\frac{20.25}{2.53} = '
                        '8.0$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for '
                        '$H^2/Dt = 8.0$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at $y = 0.6 H = '
                        '2.7\\text{ m}$):</strong> Coefficient $C_T = 0.575$:\n'
                        '    $$T_{max} = 0.575 \\times \\gamma_w H R = 0.575 \\times 10 \\times 4.5 \\times 5.75 = '
                        '148.78\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at '
                        'Base:</strong> Coefficient $C_M = -0.0146$:\n'
                        '    $$M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 \\times 10 \\times 4.5^3 = '
                        '13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Maximum Base Shear:</strong> $V_{base} = '
                        '0.174 \\times 10 \\times 4.5^2 = 35.24\\text{ kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement Design &amp; Concrete Stress Check:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong>\n'
                        '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m} \\quad '
                        '(572.3\\text{ mm}^2/\\text{m per face})$$\n'
                        '    Provide <strong>12 mm dia hoop rings @ 180 mm c/c</strong> on both faces ($A_{st, prov} = '
                        '2 \\times 628 = 1256\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Liquid Face, '
                        '$d = 185\\text{ mm}$):</strong>\n'
                        '    $$A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.861 \\times 185} = 642.8\\text{ '
                        'mm}^2/\\text{m}$$\n'
                        '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> ($A_{st} = 665\\text{ '
                        'mm}^2/\\text{m}$) anchored $45\\phi$ into base raft; 10 mm @ 240 mm c/c on outer face '
                        '($0.24\\%$ total min steel).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Uncracked Concrete '
                        'Stress Check &amp; Summary:</strong>\n'
                        '    $$\\sigma_{ct} = \\frac{148780}{1000 \\times 220 + 10 \\times 1256} = 0.640\\text{ '
                        'N/mm}^2 < 1.3\\text{ N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$\n'
                        '    <strong>Final Answer:</strong> $D = 11.5\\text{ m}, t = 220\\text{ mm}$; Hoops <strong>12 '
                        'mm @ 180 mm c/c</strong> both faces; Base vertical steel <strong>12 mm @ 170 mm c/c</strong> '
                        'inner face + PVC waterstop.</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Provide a continuous 200 mm PVC '
                        'dumbbell waterstop along the circular wall-base joint with $45\\phi$ starter dowels.</div>',
  'id': 'rcc_2023_q2',
  'is_or': False,
  'marks': 18,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.2',
  'qno': 'Q.2',
  'question': 'Design a circular tank for capacity of 450 kL resting on the ground. The walls are fixed at base and '
              'free at top. Use M25 concrete and Fe415 steel.',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Circular Tank '
              'Fixed at Base 450 kL Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Fixed-Base Circular Tank (450 kL) — Hoop Tension, Cantilever Moment '
              '& Reinforcement</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Dimension Ratio ($H^2/Dt$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Capacity $V = 450\\text{ kL} = '
              '450\\text{ m}^3$. Assume water depth $H = 4.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m}$ ($H_t = '
              '4.8\\text{ m}$).\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 450 \\implies D = \\sqrt{\\frac{400}{\\pi}} = 11.28\\text{ m} '
              '\\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Thickness:</strong> M25 concrete '
              '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$). '
              'Adopt wall thickness $t = 220\\text{ mm} = 0.22\\text{ m}$ ($d = 185\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Dimension Parameter:</strong> $\\frac{H^2}{D \\cdot '
              't} = \\frac{4.5^2}{11.5 \\times 0.22} = \\frac{20.25}{2.53} = 8.0$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for $H^2/Dt = '
              '8.0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at $y = 0.6 H = 2.7\\text{ '
              'm}$):</strong> Coefficient $C_T = 0.575$:\n'
              '    $$T_{max} = 0.575 \\times \\gamma_w H R = 0.575 \\times 10 \\times 4.5 \\times 5.75 = 148.78\\text{ '
              'kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at Base:</strong> '
              'Coefficient $C_M = -0.0146$:\n'
              '    $$M_{base} = 0.0146 \\times \\gamma_w H^3 = 0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ '
              'kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Maximum Base Shear:</strong> $V_{base} = 0.174 '
              '\\times 10 \\times 4.5^2 = 35.24\\text{ kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement Design &amp; Concrete Stress Check:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong>\n'
              '    $$A_{st, hoop} = \\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m} \\quad '
              '(572.3\\text{ mm}^2/\\text{m per face})$$\n'
              '    Provide <strong>12 mm dia hoop rings @ 180 mm c/c</strong> on both faces ($A_{st, prov} = 2 \\times '
              '628 = 1256\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Liquid Face, $d = '
              '185\\text{ mm}$):</strong>\n'
              '    $$A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.861 \\times 185} = 642.8\\text{ '
              'mm}^2/\\text{m}$$\n'
              '    Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> ($A_{st} = 665\\text{ '
              'mm}^2/\\text{m}$) anchored $45\\phi$ into base raft; 10 mm @ 240 mm c/c on outer face ($0.24\\%$ total '
              'min steel).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Uncracked Concrete Stress '
              'Check &amp; Summary:</strong>\n'
              '    $$\\sigma_{ct} = \\frac{148780}{1000 \\times 220 + 10 \\times 1256} = 0.640\\text{ N/mm}^2 < '
              '1.3\\text{ N/mm}^2 \\quad \\text{[Safe &amp; Watertight]}$$\n'
              '    <strong>Final Answer:</strong> $D = 11.5\\text{ m}, t = 220\\text{ mm}$; Hoops <strong>12 mm @ 180 '
              'mm c/c</strong> both faces; Base vertical steel <strong>12 mm @ 170 mm c/c</strong> inner face + PVC '
              'waterstop.</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Provide a continuous 200 mm PVC dumbbell '
              'waterstop along the circular wall-base joint with $45\\phi$ starter dowels.</div>',
  'topic': 'Fixed-Base Circular Water Tank Design (450 kL)',
  'topic_id': 'rcc_circular_tank_fixed_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_grid_floor_design',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Slab 9 m '
                        'x 12.6 m Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: 9 m x 12.6 m Grid Slab Plan & T-Beam Rib Reinforcement '
                        'Section</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Factored Floor Loads (M20, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L_x = 9.0\\text{ m}$, '
                        '$L_y = 12.6\\text{ m}$, Rib spacing $s = 1.8\\text{ m}$ c/c.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s '
                        '= 80\\text{ mm}$; Rib web $b_w = 150\\text{ mm}$, Total depth $D = 550\\text{ mm}$ ($d = '
                        '500\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab $2.00\\text{ '
                        'kN/m}^2$; Ribs $(0.55 - 0.08) \\times 0.15 \\times 25 \\times \\frac{3.6}{3.24} = 1.96\\text{ '
                        'kN/m}^2$; Finish $1.00\\text{ kN/m}^2$; Live $1.50\\text{ kN/m}^2 \\implies q_u = 1.5 \\times '
                        '6.46 = 9.69\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Partition &amp; Moments:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Load Sharing:</strong> $q_{ux} = 9.69 '
                        '\\times \\frac{12.6^4}{9.0^4 + 12.6^4} = 9.69 \\times 0.7934 = 7.69\\text{ kN/m}^2$, $q_{uy} '
                        '= 2.00\\text{ kN/m}^2$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Central Short Rib ($w_{ux} = 7.69 \\times '
                        '1.8 = 13.84\\text{ kN/m}$):</strong> $M_{ux} = \\frac{13.84 \\times 9.0^2}{8} = 140.13\\text{ '
                        'kN}\\cdot\\text{m}$, $V_{ux} = \\frac{13.84 \\times 9.0}{2} = 62.28\\text{ kN}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Central Long Rib ($w_{uy} = 3.60\\text{ '
                        'kN/m}$):</strong> $M_{uy} = \\frac{3.60 \\times 12.6^2}{8} = 71.44\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement Design ($b_f = 1800\\text{ mm}, d = '
                        '500\\text{ mm}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Short Rib Steel ($f_{ck} = 20, f_y = '
                        '415$):</strong>\n'
                        '    $$A_{st, x} = \\frac{0.5 \\times 20}{415}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 140.13 '
                        '\\times 10^6}{20 \\times 1800 \\times 500^2}}\\right] \\times 1800 \\times 500 = 803.0\\text{ '
                        'mm}^2$$\n'
                        '    Provide <strong>3 nos. 20 mm dia bars</strong> ($942\\text{ mm}^2$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Long Rib, Shear '
                        '&amp; Summary:</strong> Long rib $A_{st, y} = 401\\text{ mm}^2 \\implies$ <strong>3 nos. 16 '
                        'mm bars</strong> ($603\\text{ mm}^2$). $\\tau_v = \\frac{62280}{150 \\times 500} = '
                        '0.83\\text{ N/mm}^2 > \\tau_c = 0.65\\text{ N/mm}^2$.<br>&bull; <strong>Final '
                        'Answer:</strong> Ribs <strong>$150 \\times 550\\text{ mm}$</strong> with <strong>3 nos. 20 '
                        'mm</strong> (short), <strong>3 nos. 16 mm</strong> (long), <strong>8 mm stirrups @ 200 mm '
                        'c/c</strong>; Topping slab <strong>$80\\text{ mm}$</strong> with <strong>8 mm @ 150 mm '
                        'c/c</strong> mesh. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> With $L_y / L_x = 1.40$, short '
                        'ribs absorb nearly 80% of total floor gravity load.</div>',
  'id': 'rcc_2023_q3',
  'is_or': False,
  'marks': 18,
  'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.3',
  'qno': 'Q.3',
  'question': 'Design a grid slab to cover a floor area of 9 m* 12.6 m. The spacing of the ribs in mutually '
              'perpendicular direction being 1.8 m c/c. Live is load 1.5 kN/m². Adopt M20 grade of concrete and Fe 415 '
              'steel by using approximate method (Rankine Grasshoff theory).',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Slab 9 m x 12.6 m '
              'Design" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: 9 m x 12.6 m '
              'Grid Slab Plan & T-Beam Rib Reinforcement Section</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Factored Floor Loads (M20, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L_x = 9.0\\text{ m}$, $L_y = '
              '12.6\\text{ m}$, Rib spacing $s = 1.8\\text{ m}$ c/c.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s = '
              '80\\text{ mm}$; Rib web $b_w = 150\\text{ mm}$, Total depth $D = 550\\text{ mm}$ ($d = 500\\text{ '
              'mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab $2.00\\text{ kN/m}^2$; Ribs '
              '$(0.55 - 0.08) \\times 0.15 \\times 25 \\times \\frac{3.6}{3.24} = 1.96\\text{ kN/m}^2$; Finish '
              '$1.00\\text{ kN/m}^2$; Live $1.50\\text{ kN/m}^2 \\implies q_u = 1.5 \\times 6.46 = 9.69\\text{ '
              'kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Rankine-Grashoff Load Partition &amp; Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Load Sharing:</strong> $q_{ux} = 9.69 \\times '
              '\\frac{12.6^4}{9.0^4 + 12.6^4} = 9.69 \\times 0.7934 = 7.69\\text{ kN/m}^2$, $q_{uy} = 2.00\\text{ '
              'kN/m}^2$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Central Short Rib ($w_{ux} = 7.69 \\times 1.8 = '
              '13.84\\text{ kN/m}$):</strong> $M_{ux} = \\frac{13.84 \\times 9.0^2}{8} = 140.13\\text{ '
              'kN}\\cdot\\text{m}$, $V_{ux} = \\frac{13.84 \\times 9.0}{2} = 62.28\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Central Long Rib ($w_{uy} = 3.60\\text{ '
              'kN/m}$):</strong> $M_{uy} = \\frac{3.60 \\times 12.6^2}{8} = 71.44\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement Design ($b_f = 1800\\text{ mm}, d = 500\\text{ '
              'mm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Short Rib Steel ($f_{ck} = 20, f_y = '
              '415$):</strong>\n'
              '    $$A_{st, x} = \\frac{0.5 \\times 20}{415}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 140.13 \\times '
              '10^6}{20 \\times 1800 \\times 500^2}}\\right] \\times 1800 \\times 500 = 803.0\\text{ mm}^2$$\n'
              '    Provide <strong>3 nos. 20 mm dia bars</strong> ($942\\text{ mm}^2$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Long Rib, Shear &amp; '
              'Summary:</strong> Long rib $A_{st, y} = 401\\text{ mm}^2 \\implies$ <strong>3 nos. 16 mm bars</strong> '
              '($603\\text{ mm}^2$). $\\tau_v = \\frac{62280}{150 \\times 500} = 0.83\\text{ N/mm}^2 > \\tau_c = '
              '0.65\\text{ N/mm}^2$.<br>&bull; <strong>Final Answer:</strong> Ribs <strong>$150 \\times 550\\text{ '
              'mm}$</strong> with <strong>3 nos. 20 mm</strong> (short), <strong>3 nos. 16 mm</strong> (long), '
              '<strong>8 mm stirrups @ 200 mm c/c</strong>; Topping slab <strong>$80\\text{ mm}$</strong> with '
              '<strong>8 mm @ 150 mm c/c</strong> mesh. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> With $L_y / L_x = 1.40$, short ribs absorb '
              'nearly 80% of total floor gravity load.</div>',
  'topic': 'Grid Slab Design (9m x 12.6m by Rankine-Grashoff)',
  'topic_id': 'rcc_grid_floor_design',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_underground_rectangular_tank',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" '
                        'alt="Underground Rectangular Water Tank 6.4 m x 3 m x 3.2 m Design" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Underground Rectangular Water Tank '
                        '— Loading Cases (A & B) and Wall Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/rect_tank_strips_book.png" alt="Rectangular Tank Horizontal Frame vs '
                        'Vertical Cantilever Strips" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Upper Horizontal Frame Strip (H - h) & Lower Cantilever '
                        'Strip (h)</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions, Framing Action &amp; Soil Parameters:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L = 6.4\\text{ m}$, $B '
                        '= 3.0\\text{ m}$, Total Height $H = 3.2\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ '
                        'Water depth $h = 2.9\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{cbc} = 8.5\\text{ N/mm}^2$, $\\sigma_{ct} = 1.3\\text{ N/mm}^2$, $m = 11$, $Q = '
                        '1.53\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Aspect Ratio:</strong> $\\frac{L}{B} = '
                        '\\frac{6.4}{3.0} = 2.13 > 2.0 \\implies$ Long walls act as vertical cantilevers fixed at '
                        'base; short walls span horizontally between long walls (with bottom $1.0\\text{ m}$ '
                        'cantilever).</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Soil Backfill (Rankine Method, Dry '
                        'Soil):</strong> $\\gamma_s = 18\\text{ kN/m}^3$, $\\phi = 30^\\circ \\implies K_a = \\frac{1 '
                        '- \\sin 30^\\circ}{1 + \\sin 30^\\circ} = \\frac{1}{3}$.<br>&bull; Base active pressure: $p_e '
                        '= K_a \\gamma_s H = \\frac{1}{3} \\times 18 \\times 3.2 = 19.2\\text{ kN/m}^2 \\implies$ '
                        'Thrust $P_e = \\frac{1}{2}(19.2)(3.2) = 30.72\\text{ kN/m}$ at $\\bar{z}_e = \\frac{3.2}{3} = '
                        '1.067\\text{ m}$.<br>&bull; Base water pressure: $p_w = \\gamma_w h = 10 \\times 2.9 = '
                        '29.0\\text{ kN/m}^2 \\implies$ Thrust $P_w = \\frac{1}{2}(29.0)(2.9) = 42.05\\text{ kN/m}$ at '
                        '$\\bar{z}_w = \\frac{2.9}{3} = 0.967\\text{ m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Long Wall Design ($L = 6.4\\text{ m}$, Vertical '
                        'Cantilever):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Soil Outside — Outer '
                        'Face Tension):</strong>\n'
                        '    $$M_{cant, A} = P_w \\cdot \\bar{z}_w = 42.05 \\times 0.967 = 40.66\\text{ '
                        'kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Soil Backfill — '
                        'Inner Face Tension):</strong>\n'
                        '    $$M_{cant, B} = P_e \\cdot \\bar{z}_e = 30.72 \\times 1.067 = 32.78\\text{ '
                        'kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Sizing:</strong> Governing '
                        '$M = 40.65\\text{ kN}\\cdot\\text{m/m} \\implies d_{req} = \\sqrt{\\frac{40.65 \\times '
                        '10^6}{1000 \\times 1.53}} = 163.0\\text{ mm}$. Adopt <strong>$D = 250\\text{ mm}$ ($d = '
                        '210\\text{ mm}$)</strong>.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Vertical Steel (Outer Face for Case A, '
                        'Inner Face for Case B):</strong><br>&bull; Outer face ($M = 40.65\\text{ '
                        'kN}\\cdot\\text{m/m}$): $A_{st} = \\frac{40.65 \\times 10^6}{130 \\times 0.861 \\times 210} = '
                        '1729\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia @ 110 mm c/c</strong> '
                        '($1827\\text{ mm}^2/\\text{m}$).<br>&bull; Inner face ($M = 32.77\\text{ '
                        'kN}\\cdot\\text{m/m}$): $A_{st} = \\frac{32.77 \\times 10^6}{130 \\times 0.861 \\times 210} = '
                        '1394\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia @ 140 mm c/c</strong> '
                        '($1436\\text{ mm}^2/\\text{m}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Short Wall Design ($B = 3.0\\text{ m}$, Horizontal '
                        'Span):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Bending (at $1.0\\text{ '
                        'm}$ above base, depth $y = 1.9\\text{ m}$ water):</strong><br>&bull; Design pressure $p = 10 '
                        '\\times 1.9 = 19.0\\text{ kN/m}^2$ (Case A) vs $p_e = 6 \\times 2.2 = 13.2\\text{ kN/m}^2$ '
                        '(Case B).<br>&bull; Corner moment $M_{corner} = \\frac{19.0 \\times 3.0^2}{12} = 14.25\\text{ '
                        'kN}\\cdot\\text{m/m}$; Mid-span moment $M_{mid} = 7.13\\text{ kN}\\cdot\\text{m/m}$.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Short Wall Steel '
                        '&amp; Summary:</strong> $A_{st} = \\frac{14.25 \\times 10^6}{130 \\times 0.861 \\times 210} = '
                        '606\\text{ mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Wall thickness '
                        '<strong>$250\\text{ mm}$</strong>; Long wall vertical steel <strong>16 mm @ 110 mm '
                        'c/c</strong> (outer) and <strong>16 mm @ 140 mm c/c</strong> (inner); Short wall horizontal '
                        'bars <strong>12 mm @ 150 mm c/c</strong> both faces ($754\\text{ mm}^2/\\text{m}$). [Safe '
                        '&amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Keying the long wall into the '
                        'base raft with a 75 mm shear rebate prevents sliding along the base construction joint.</div>',
  'id': 'rcc_2023_q4',
  'is_or': False,
  'marks': 18,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.4',
  'qno': 'Q.4',
  'question': 'Design wall of underground rectangular water tank of dimensions 6.4 m*3 m*3.2 m with free board of 0.3 '
              'm. Use M25 grade of concrete and Fe415 steel.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Underground '
              'Rectangular Water Tank 6.4 m x 3 m x 3.2 m Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Underground Rectangular Water Tank — Loading Cases (A & B) and Wall '
              'Reinforcement</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/rect_tank_strips_book.png" alt="Rectangular Tank Horizontal Frame vs Vertical '
              'Cantilever Strips" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Upper Horizontal Frame Strip (H - h) & Lower Cantilever Strip (h)</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions, Framing Action &amp; Soil Parameters:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L = 6.4\\text{ m}$, $B = '
              '3.0\\text{ m}$, Total Height $H = 3.2\\text{ m}$, Freeboard $FB = 0.3\\text{ m} \\implies$ Water depth '
              '$h = 2.9\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{cbc} = '
              '8.5\\text{ N/mm}^2$, $\\sigma_{ct} = 1.3\\text{ N/mm}^2$, $m = 11$, $Q = 1.53\\text{ N/mm}^2$) and Fe '
              '415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Aspect Ratio:</strong> $\\frac{L}{B} = '
              '\\frac{6.4}{3.0} = 2.13 > 2.0 \\implies$ Long walls act as vertical cantilevers fixed at base; short '
              'walls span horizontally between long walls (with bottom $1.0\\text{ m}$ cantilever).</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Soil Backfill (Rankine Method, Dry Soil):</strong> '
              '$\\gamma_s = 18\\text{ kN/m}^3$, $\\phi = 30^\\circ \\implies K_a = \\frac{1 - \\sin 30^\\circ}{1 + '
              '\\sin 30^\\circ} = \\frac{1}{3}$.<br>&bull; Base active pressure: $p_e = K_a \\gamma_s H = \\frac{1}{3} '
              '\\times 18 \\times 3.2 = 19.2\\text{ kN/m}^2 \\implies$ Thrust $P_e = \\frac{1}{2}(19.2)(3.2) = '
              '30.72\\text{ kN/m}$ at $\\bar{z}_e = \\frac{3.2}{3} = 1.067\\text{ m}$.<br>&bull; Base water pressure: '
              '$p_w = \\gamma_w h = 10 \\times 2.9 = 29.0\\text{ kN/m}^2 \\implies$ Thrust $P_w = '
              '\\frac{1}{2}(29.0)(2.9) = 42.05\\text{ kN/m}$ at $\\bar{z}_w = \\frac{2.9}{3} = 0.967\\text{ m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Long Wall Design ($L = 6.4\\text{ m}$, Vertical '
              'Cantilever):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Soil Outside — Outer Face '
              'Tension):</strong>\n'
              '    $$M_{cant, A} = P_w \\cdot \\bar{z}_w = 42.05 \\times 0.967 = 40.66\\text{ '
              'kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Soil Backfill — Inner Face '
              'Tension):</strong>\n'
              '    $$M_{cant, B} = P_e \\cdot \\bar{z}_e = 30.72 \\times 1.067 = 32.78\\text{ '
              'kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Sizing:</strong> Governing $M = '
              '40.65\\text{ kN}\\cdot\\text{m/m} \\implies d_{req} = \\sqrt{\\frac{40.65 \\times 10^6}{1000 \\times '
              '1.53}} = 163.0\\text{ mm}$. Adopt <strong>$D = 250\\text{ mm}$ ($d = 210\\text{ mm}$)</strong>.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Vertical Steel (Outer Face for Case A, Inner Face '
              'for Case B):</strong><br>&bull; Outer face ($M = 40.65\\text{ kN}\\cdot\\text{m/m}$): $A_{st} = '
              '\\frac{40.65 \\times 10^6}{130 \\times 0.861 \\times 210} = 1729\\text{ mm}^2/\\text{m} \\implies$ '
              'Provide <strong>16 mm dia @ 110 mm c/c</strong> ($1827\\text{ mm}^2/\\text{m}$).<br>&bull; Inner face '
              '($M = 32.77\\text{ kN}\\cdot\\text{m/m}$): $A_{st} = \\frac{32.77 \\times 10^6}{130 \\times 0.861 '
              '\\times 210} = 1394\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia @ 140 mm c/c</strong> '
              '($1436\\text{ mm}^2/\\text{m}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Short Wall Design ($B = 3.0\\text{ m}$, Horizontal Span):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Frame Bending (at $1.0\\text{ m}$ above '
              'base, depth $y = 1.9\\text{ m}$ water):</strong><br>&bull; Design pressure $p = 10 \\times 1.9 = '
              '19.0\\text{ kN/m}^2$ (Case A) vs $p_e = 6 \\times 2.2 = 13.2\\text{ kN/m}^2$ (Case B).<br>&bull; Corner '
              'moment $M_{corner} = \\frac{19.0 \\times 3.0^2}{12} = 14.25\\text{ kN}\\cdot\\text{m/m}$; Mid-span '
              'moment $M_{mid} = 7.13\\text{ kN}\\cdot\\text{m/m}$.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Short Wall Steel &amp; '
              'Summary:</strong> $A_{st} = \\frac{14.25 \\times 10^6}{130 \\times 0.861 \\times 210} = 606\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Wall thickness <strong>$250\\text{ '
              'mm}$</strong>; Long wall vertical steel <strong>16 mm @ 110 mm c/c</strong> (outer) and <strong>16 mm @ '
              '140 mm c/c</strong> (inner); Short wall horizontal bars <strong>12 mm @ 150 mm c/c</strong> both faces '
              '($754\\text{ mm}^2/\\text{m}$). [Safe &amp; Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Keying the long wall into the base raft '
              'with a 75 mm shear rebate prevents sliding along the base construction joint.</div>',
  'topic': 'Underground Rectangular Tank Wall Design (6.4m x 3m x 3.2m)',
  'topic_id': 'rcc_underground_rectangular_tank',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_bunker_vs_silos_differences',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunker vs '
                        'Silo Engineering Differences" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Rupture Plane & Pressure Comparison Between Bunkers and '
                        'Silos</span></div>\n'
                        '<div class="sol-heading">1. Core Theoretical &amp; Structural Differences (Bunkers vs '
                        'Silos):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Plane of Rupture '
                        'Criterion:</strong><br>&bull; <strong>Bunker (Shallow Bin):</strong> The sliding wedge '
                        'rupture plane cuts the <strong>top free granular surface</strong> ($h \\le '
                        'b\\tan\\theta$).<br>&bull; <strong>Silo (Deep Bin):</strong> The rupture plane intersects the '
                        '<strong>opposite vertical wall</strong> before reaching the top surface ($h > '
                        'b\\tan\\theta$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Lateral Pressure '
                        'Distribution:</strong><br>&bull; <strong>Bunker:</strong> Linear hydrostatic-like profile '
                        "($p_h = K_a \\gamma h$) governed by Rankine's theory.<br>&bull; <strong>Silo:</strong> "
                        "Non-linear asymptotic profile ($p_h = \\frac{\\gamma R}{\\mu'}[1 - e^{-\\mu' K h / R}]$) "
                        "governed by Janssen's theory.</li>\n"
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Wall Action &amp; '
                        'Weight Transfer:</strong><br>&bull; <strong>Bunker:</strong> Negligible wall friction; bottom '
                        'hopper carries ~100% of stored load; walls resist horizontal bending + direct '
                        'tension.<br>&bull; <strong>Silo:</strong> Wall friction carries 60%–70% of material weight; '
                        'circular walls resist hoop tension + high axial compression. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> A $4\\text{ m} \\times 4\\text{ '
                        'm} \\times 4.5\\text{ m}$ coal bin behaves as a bunker, while a $4.5\\text{ m} \\times '
                        '16\\text{ m}$ wheat tower behaves as a silo.</div>',
  'id': 'rcc_2023_q5_a',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (a)',
  'qno': 'Q.5 (a)',
  'question': 'Differentiate between bunker and silos.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunker vs Silo '
              'Engineering Differences" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Rupture Plane & Pressure Comparison Between Bunkers and '
              'Silos</span></div>\n'
              '<div class="sol-heading">1. Core Theoretical &amp; Structural Differences (Bunkers vs Silos):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Plane of Rupture Criterion:</strong><br>&bull; '
              '<strong>Bunker (Shallow Bin):</strong> The sliding wedge rupture plane cuts the <strong>top free '
              'granular surface</strong> ($h \\le b\\tan\\theta$).<br>&bull; <strong>Silo (Deep Bin):</strong> The '
              'rupture plane intersects the <strong>opposite vertical wall</strong> before reaching the top surface '
              '($h > b\\tan\\theta$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Lateral Pressure Distribution:</strong><br>&bull; '
              "<strong>Bunker:</strong> Linear hydrostatic-like profile ($p_h = K_a \\gamma h$) governed by Rankine's "
              'theory.<br>&bull; <strong>Silo:</strong> Non-linear asymptotic profile ($p_h = \\frac{\\gamma '
              "R}{\\mu'}[1 - e^{-\\mu' K h / R}]$) governed by Janssen's theory.</li>\n"
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Wall Action &amp; Weight '
              'Transfer:</strong><br>&bull; <strong>Bunker:</strong> Negligible wall friction; bottom hopper carries '
              '~100% of stored load; walls resist horizontal bending + direct tension.<br>&bull; '
              '<strong>Silo:</strong> Wall friction carries 60%–70% of material weight; circular walls resist hoop '
              'tension + high axial compression. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> A $4\\text{ m} \\times 4\\text{ m} \\times '
              '4.5\\text{ m}$ coal bin behaves as a bunker, while a $4.5\\text{ m} \\times 16\\text{ m}$ wheat tower '
              'behaves as a silo.</div>',
  'topic': 'Bunker vs Silo Contrast & Failure Mechanics',
  'topic_id': 'rcc_bunker_vs_silos_differences',
  'type': 'Theory',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_carpenter_reissner_methods',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Carpenter vs Reissner Procedure for Circular Fixed-Base Tanks" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Fixed-Base Cylindrical Tank Action '
                        '— Hoop Tension Peak at ~0.6H & Base Cantilever Moment</span></div>\n'
                        '<div class="sol-heading">1. Step-by-Step Procedure — Carpenter\'s Method (Reynold\'s '
                        'Coefficients):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Trial Thickness &amp; Geometric '
                        'Ratios:</strong> Choose trial wall thickness $T = 3 H + 5\\text{ cm}$ (minimum $15\\text{ '
                        'cm}$) and compute ratios $\\frac{H}{T}$ and $\\frac{H}{D}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Interpolate Coefficients ($F, '
                        'K_1, K_2$):</strong> From design tables for fixed-base walls, linearly interpolate $F$ '
                        '(bending coefficient), $K_1$ (position factor), and $K_2$ (tension factor).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Compute Forces &amp; Design '
                        'Wall:</strong><br>&bull; Maximum cantilever B.M. at base: $M_{max} = F w H^3$.<br>&bull; '
                        'Maximum hoop tension: $T_H = \\frac{1}{2} w H D \\cdot K_2$ (or $w H \\frac{D}{2}(1 - K_1)$) '
                        'occurring at height $L = K_1 H$ above the base.<br>&bull; Check composite tensile stress '
                        '$\\sigma_{ct} = \\frac{T_H}{1000 T + (m-1)A_{sh}} \\le \\sigma_{ct, perm}$ and vertical depth '
                        '$d = \\sqrt{M_{max} / (Q b)}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step-by-Step Procedure — Reissner\'s Method (Exact Shell '
                        'Elasticity):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Shell Differential '
                        'Equation:</strong> Formulate the exact fourth-order differential equation of a circular '
                        'cylinder under triangular load:\n'
                        '    $$\\frac{d^4 w}{dy^4} + 4\\beta^4 w = \\frac{\\gamma_w (H - y)}{D_f}, \\quad K = '
                        '\\frac{12 H^4}{D^2 T^2}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Logarithmic Interpolation for '
                        'Hoop Peak &amp; Moment Distribution:</strong><br>&bull; Evaluate maximum hoop tension factor '
                        '$\\beta = \\beta_{1000} + (\\beta_{10000} - \\beta_{1000})\\frac{\\log K - \\log 1000}{\\log '
                        '10000 - \\log 1000}$ and height factor $\\gamma$.<br>&bull; Max hoop tension $T_{max} = '
                        '\\beta w H \\frac{D}{2}$ at $\\gamma H$ above base; extract exact IS 3370 Tables 9–11 '
                        'coefficients indexed by $H^2 / (D T)$ across $0.0 H$ to $1.0 H$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Reinforcement &amp; Crack '
                        'Control:</strong> Design horizontal hoops at $0.1H$ intervals, vertical cantilever steel at '
                        'base inner face ($M_{base}$), and base shear dowels ($V_{base}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Evaluation — Which Method Is Better and Why:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Reissner\'s Method '
                        'Is Distinctly Superior:</strong><br>&bull; <strong>True 3D Continuum Accuracy:</strong> '
                        'Models continuous shell membrane-bending coupling instead of decoupled 1D strips.<br>&bull; '
                        '<strong>Code Standardization:</strong> IS 3370 (Part IV) Tables 9, 10, and 11 are directly '
                        "derived from Reissner's equations.<br>&bull; <strong>Crack Control &amp; Economy:</strong> "
                        'Precisely locates zero hoop stress at the clamped base and peak hoop stress at ~$0.6H$, '
                        'avoiding over-reinforcing the base and under-reinforcing mid-height. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Carpenter\'s method gives quick '
                        "preliminary checks, whereas Reissner's method governs final structural design under IS "
                        '3370.</div>',
  'id': 'rcc_2023_q5_b',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (b)',
  'qno': 'Q.5 (b)',
  'question': "Write the procedure for Carpenter's and Reissner's method for design of circular tanks fixed at base. "
              'Comment which is better and why.',
  'rep_count': '2x',
  'rep_frequency': '2 of 5 Papers',
  'repeat_multiplier': '2x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Carpenter vs '
              'Reissner Procedure for Circular Fixed-Base Tanks" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Fixed-Base Cylindrical Tank Action — Hoop Tension Peak at ~0.6H & '
              'Base Cantilever Moment</span></div>\n'
              '<div class="sol-heading">1. Step-by-Step Procedure — Carpenter\'s Method (Reynold\'s '
              'Coefficients):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Trial Thickness &amp; Geometric '
              'Ratios:</strong> Choose trial wall thickness $T = 3 H + 5\\text{ cm}$ (minimum $15\\text{ cm}$) and '
              'compute ratios $\\frac{H}{T}$ and $\\frac{H}{D}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Interpolate Coefficients ($F, K_1, '
              'K_2$):</strong> From design tables for fixed-base walls, linearly interpolate $F$ (bending '
              'coefficient), $K_1$ (position factor), and $K_2$ (tension factor).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Compute Forces &amp; Design '
              'Wall:</strong><br>&bull; Maximum cantilever B.M. at base: $M_{max} = F w H^3$.<br>&bull; Maximum hoop '
              'tension: $T_H = \\frac{1}{2} w H D \\cdot K_2$ (or $w H \\frac{D}{2}(1 - K_1)$) occurring at height $L '
              '= K_1 H$ above the base.<br>&bull; Check composite tensile stress $\\sigma_{ct} = \\frac{T_H}{1000 T + '
              '(m-1)A_{sh}} \\le \\sigma_{ct, perm}$ and vertical depth $d = \\sqrt{M_{max} / (Q b)}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step-by-Step Procedure — Reissner\'s Method (Exact Shell '
              'Elasticity):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Step 1 — Shell Differential Equation:</strong> '
              'Formulate the exact fourth-order differential equation of a circular cylinder under triangular load:\n'
              '    $$\\frac{d^4 w}{dy^4} + 4\\beta^4 w = \\frac{\\gamma_w (H - y)}{D_f}, \\quad K = \\frac{12 H^4}{D^2 '
              'T^2}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Step 2 — Logarithmic Interpolation for Hoop Peak '
              '&amp; Moment Distribution:</strong><br>&bull; Evaluate maximum hoop tension factor $\\beta = '
              '\\beta_{1000} + (\\beta_{10000} - \\beta_{1000})\\frac{\\log K - \\log 1000}{\\log 10000 - \\log 1000}$ '
              'and height factor $\\gamma$.<br>&bull; Max hoop tension $T_{max} = \\beta w H \\frac{D}{2}$ at $\\gamma '
              'H$ above base; extract exact IS 3370 Tables 9–11 coefficients indexed by $H^2 / (D T)$ across $0.0 H$ '
              'to $1.0 H$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Step 3 — Reinforcement &amp; Crack Control:</strong> '
              'Design horizontal hoops at $0.1H$ intervals, vertical cantilever steel at base inner face ($M_{base}$), '
              'and base shear dowels ($V_{base}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Evaluation — Which Method Is Better and Why:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Reissner\'s Method Is '
              'Distinctly Superior:</strong><br>&bull; <strong>True 3D Continuum Accuracy:</strong> Models continuous '
              'shell membrane-bending coupling instead of decoupled 1D strips.<br>&bull; <strong>Code '
              "Standardization:</strong> IS 3370 (Part IV) Tables 9, 10, and 11 are directly derived from Reissner's "
              'equations.<br>&bull; <strong>Crack Control &amp; Economy:</strong> Precisely locates zero hoop stress '
              'at the clamped base and peak hoop stress at ~$0.6H$, avoiding over-reinforcing the base and '
              'under-reinforcing mid-height. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Carpenter\'s method gives quick '
              "preliminary checks, whereas Reissner's method governs final structural design under IS 3370.</div>",
  'topic': "Carpenter's vs Reissner's Method & Critical Comparison",
  'topic_id': 'rcc_carpenter_reissner_methods',
  'type': 'Theory',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2023},
 {'bl': 'BL3',
  'cluster_id': 'rcc_grid_analysis_rankine_grashoff',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2023',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" '
                        'alt="Rankine-Grashoff vs Plate Theory Comparison" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Torsion Load Shedding in Plate Theory vs '
                        'Approximate Rankine-Grashoff Action</span></div>\n'
                        '<div class="sol-heading">1. Detailed Comparison: Rankine-Grashoff vs Plate Theory:</div>\n'
                        '<div class="sol-table-wrap">\n'
                        '<table class="sol-table">\n'
                        '  <thead>\n'
                        '    <tr>\n'
                        '      <th>Comparison Basis</th>\n'
                        '      <th>Rankine-Grashoff Method</th>\n'
                        '      <th>Plate Theory (Rigorous Analysis)</th>\n'
                        '    </tr>\n'
                        '  </thead>\n'
                        '  <tbody>\n'
                        '    <tr>\n'
                        '      <td><strong>Torsional Stiffness ($GJ$)</strong></td>\n'
                        '      <td>Completely neglected ($GJ = 0$); ribs treated as independent intersecting '
                        'beams.</td>\n'
                        '      <td>Explicitly models torsional coupling $2H = \\frac{GJ_x}{s_y} + \\frac{GJ_y}{s_x}$ '
                        'transferring twisting shear.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Support Flexibility</strong></td>\n'
                        '      <td>Restricted to simply supported rectangular panels with uniform spacing.</td>\n'
                        '      <td>Handles fixed, continuous, free-edge, and column-supported boundaries via '
                        'Navier/Levy series.</td>\n'
                        '    </tr>\n'
                        '    <tr>\n'
                        '      <td><strong>Moment Economy</strong></td>\n'
                        '      <td>Overestimates mid-span bending moments by 15%–25%, requiring heavier steel.</td>\n'
                        '      <td>Yields 15%–20% lower mid-span bending moments while predicting corner twisting '
                        'moments $M_{xy}$.</td>\n'
                        '    </tr>\n'
                        '  </tbody>\n'
                        '</table>\n'
                        '</div>\n'
                        '<div class="sol-heading">2. Which Method Is Better and Why:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Plate Theory Is '
                        'Technically Superior:</strong> Because concrete ribs cast monolithically with the top slab '
                        'possess high torsional rigidity, Plate Theory captures real 2D continuum behavior, saves '
                        '15%–20% flexural steel on long spans ($>15\\text{ m}$), and sizes closed stirrups accurately '
                        'for corner torsion. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Rankine-Grashoff remains '
                        'practical for quick hand calculations and preliminary sizing, while Plate Theory governs '
                        'economical final design.</div>',
  'id': 'rcc_2023_q5_c',
  'is_or': False,
  'marks': 6,
  'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (c)',
  'qno': 'Q.5 (c)',
  'question': 'Compare Rankine-Grashoff method and plate theory method for design of grid slab and comment which is '
              'better and why.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Rankine-Grashoff '
              'vs Plate Theory Comparison" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Torsion Load Shedding in Plate Theory vs Approximate '
              'Rankine-Grashoff Action</span></div>\n'
              '<div class="sol-heading">1. Detailed Comparison: Rankine-Grashoff vs Plate Theory:</div>\n'
              '<div class="sol-table-wrap">\n'
              '<table class="sol-table">\n'
              '  <thead>\n'
              '    <tr>\n'
              '      <th>Comparison Basis</th>\n'
              '      <th>Rankine-Grashoff Method</th>\n'
              '      <th>Plate Theory (Rigorous Analysis)</th>\n'
              '    </tr>\n'
              '  </thead>\n'
              '  <tbody>\n'
              '    <tr>\n'
              '      <td><strong>Torsional Stiffness ($GJ$)</strong></td>\n'
              '      <td>Completely neglected ($GJ = 0$); ribs treated as independent intersecting beams.</td>\n'
              '      <td>Explicitly models torsional coupling $2H = \\frac{GJ_x}{s_y} + \\frac{GJ_y}{s_x}$ '
              'transferring twisting shear.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Support Flexibility</strong></td>\n'
              '      <td>Restricted to simply supported rectangular panels with uniform spacing.</td>\n'
              '      <td>Handles fixed, continuous, free-edge, and column-supported boundaries via Navier/Levy '
              'series.</td>\n'
              '    </tr>\n'
              '    <tr>\n'
              '      <td><strong>Moment Economy</strong></td>\n'
              '      <td>Overestimates mid-span bending moments by 15%–25%, requiring heavier steel.</td>\n'
              '      <td>Yields 15%–20% lower mid-span bending moments while predicting corner twisting moments '
              '$M_{xy}$.</td>\n'
              '    </tr>\n'
              '  </tbody>\n'
              '</table>\n'
              '</div>\n'
              '<div class="sol-heading">2. Which Method Is Better and Why:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Plate Theory Is Technically '
              'Superior:</strong> Because concrete ribs cast monolithically with the top slab possess high torsional '
              'rigidity, Plate Theory captures real 2D continuum behavior, saves 15%–20% flexural steel on long spans '
              '($>15\\text{ m}$), and sizes closed stirrups accurately for corner torsion. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Rankine-Grashoff remains practical for '
              'quick hand calculations and preliminary sizing, while Plate Theory governs economical final '
              'design.</div>',
  'topic': 'Rankine-Grashoff vs Plate Theory for Grid Slabs',
  'topic_id': 'rcc_grid_analysis_rankine_grashoff',
  'type': 'Theory',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2023},
 {'bl': 'BL4',
  'cluster_id': 'rcc_circular_tank_flexible_sliding_base',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" '
                        'alt="Circular Water Tank 600 kL with Flexible Base Design" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: 600 kL Flexible-Base Circular Tank '
                        '— Hoop Tension & Sliding Base Joint Detail</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/circular_flex_base_detail_book.png" alt="Circular Tank Flexible Base '
                        'Wall and Tar Felt Joint Section" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Flexible-Base Reinforcement Section — Hoop Rings, '
                        'Vertical Distribution & Tar Felt Sliding Pad</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Tank Dimensions &amp; Materials:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Diameter:</strong> Volume '
                        '$V = 6\\text{ lakh litres} = 600\\text{ m}^3$. Assume water depth $H = 4.0\\text{ m}$, '
                        'Freeboard $FB = 0.3\\text{ m}$ ($H_t = 4.3\\text{ m}$).\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 600 \\implies D = \\sqrt{\\frac{600}{\\pi}} = '
                        '13.82\\text{ m} \\implies \\text{Adopt } D = 14.0\\text{ m } (R = 7.0\\text{ m})$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M30 concrete '
                        '($\\sigma_{ct} = 1.5\\text{ N/mm}^2, m = 9.33$) and Fe 500 HYSD steel ($\\sigma_{st} = '
                        '130\\text{ N/mm}^2$ per IS 3370 for $w_k \\le 0.1\\text{ mm}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Hoop Tension, Steel &amp; Concrete Thickness:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base, $M = '
                        '0$):</strong>\n'
                        '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 7.0 = 280.0\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong>\n'
                        '    $$A_{st, hoop} = \\frac{280.0 \\times 10^3}{130} = 2153.8\\text{ mm}^2/\\text{m} \\quad '
                        '(1077\\text{ mm}^2/\\text{m per face})$$\n'
                        '    Provide <strong>16 mm dia hoop rings @ 180 mm c/c</strong> on both inner and outer faces '
                        '($A_{st, prov} = 2 \\times 1117 = 2234\\text{ mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check (Uncracked '
                        'Section):</strong>\n'
                        '    $$1000 t + 8.33(2234) \\ge \\frac{280000}{1.5} = 186667 \\implies t \\ge 168.1\\text{ '
                        'mm}$$\n'
                        '    Adopt uniform wall thickness <strong>$t = 200\\text{ mm}$</strong> ($\\sigma_{ct} = '
                        '\\frac{280000}{200000 + 18609} = 1.281\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ [Safe &amp; '
                        'Watertight]).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel '
                        '&amp; Sliding Joint:</strong> Minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times 200 = '
                        '480\\text{ mm}^2/\\text{m}$ ($240\\text{ mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final '
                        'Answer:</strong> $D = 14.0\\text{ m}, t = 200\\text{ mm}$; Hoops <strong>16 mm @ 180 mm '
                        'c/c</strong> both faces; Vertical bars <strong>10 mm @ 200 mm c/c</strong> both faces '
                        '($393\\text{ mm}^2/\\text{m}$), resting on 12 mm bitumen pad + central PVC waterstop. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Stagger lap splices of 16 mm '
                        'hoop rings by at least $1.5\\text{ m}$ circumferentially with lap length $50\\phi = '
                        '800\\text{ mm}$.</div>',
  'id': 'rcc_2022_q1_a',
  'is_or': False,
  'marks': 4,
  'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 (a)',
  'qno': 'Q.1 (a)',
  'question': 'Design a circular water tank with flexible base for a capacity of 6 lakh litres resting on ground. The '
              'materials are of M30 grade of concrete and HYSD reinforcement of grade Fe500. Sketch the details of '
              'reinforcement.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_flexible_base.svg" alt="Circular Water '
              'Tank 600 kL with Flexible Base Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: 600 kL Flexible-Base Circular Tank — Hoop Tension & Sliding Base '
              'Joint Detail</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/circular_flex_base_detail_book.png" alt="Circular Tank Flexible Base Wall and Tar '
              'Felt Joint Section" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Flexible-Base Reinforcement Section — Hoop Rings, Vertical Distribution & Tar Felt Sliding '
              'Pad</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Tank Dimensions &amp; Materials:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Diameter:</strong> Volume $V = '
              '6\\text{ lakh litres} = 600\\text{ m}^3$. Assume water depth $H = 4.0\\text{ m}$, Freeboard $FB = '
              '0.3\\text{ m}$ ($H_t = 4.3\\text{ m}$).\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 4.0 = 600 \\implies D = \\sqrt{\\frac{600}{\\pi}} = 13.82\\text{ m} '
              '\\implies \\text{Adopt } D = 14.0\\text{ m } (R = 7.0\\text{ m})$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M30 concrete ($\\sigma_{ct} = '
              '1.5\\text{ N/mm}^2, m = 9.33$) and Fe 500 HYSD steel ($\\sigma_{st} = 130\\text{ N/mm}^2$ per IS 3370 '
              'for $w_k \\le 0.1\\text{ mm}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Hoop Tension, Steel &amp; Concrete Thickness:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at Base, $M = 0$):</strong>\n'
              '    $$T_{max} = \\gamma_w H R = 10 \\times 4.0 \\times 7.0 = 280.0\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hoop Steel Required:</strong>\n'
              '    $$A_{st, hoop} = \\frac{280.0 \\times 10^3}{130} = 2153.8\\text{ mm}^2/\\text{m} \\quad '
              '(1077\\text{ mm}^2/\\text{m per face})$$\n'
              '    Provide <strong>16 mm dia hoop rings @ 180 mm c/c</strong> on both inner and outer faces ($A_{st, '
              'prov} = 2 \\times 1117 = 2234\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Wall Thickness Check (Uncracked Section):</strong>\n'
              '    $$1000 t + 8.33(2234) \\ge \\frac{280000}{1.5} = 186667 \\implies t \\ge 168.1\\text{ mm}$$\n'
              '    Adopt uniform wall thickness <strong>$t = 200\\text{ mm}$</strong> ($\\sigma_{ct} = '
              '\\frac{280000}{200000 + 18609} = 1.281\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ [Safe &amp; '
              'Watertight]).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel &amp; Sliding '
              'Joint:</strong> Minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times 200 = 480\\text{ '
              'mm}^2/\\text{m}$ ($240\\text{ mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final Answer:</strong> $D = '
              '14.0\\text{ m}, t = 200\\text{ mm}$; Hoops <strong>16 mm @ 180 mm c/c</strong> both faces; Vertical '
              'bars <strong>10 mm @ 200 mm c/c</strong> both faces ($393\\text{ mm}^2/\\text{m}$), resting on 12 mm '
              'bitumen pad + central PVC waterstop. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Stagger lap splices of 16 mm hoop rings by '
              'at least $1.5\\text{ m}$ circumferentially with lap length $50\\phi = 800\\text{ mm}$.</div>',
  'topic': 'Flexible-Base Circular Water Tank (6 Lakh Litres)',
  'topic_id': 'rcc_circular_tank_flexible_sliding_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_underground_rectangular_tank',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Covered '
                        'Underground Rectangular Water Tank 10 m x 4 m x 3 m" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Underground Rectangular Water Tank — Lateral '
                        'Pressure Cases & Corner Haunch Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/earth_pressure_water_table.png" alt="Saturated Earth Pressure + '
                        'Groundwater Table Distribution" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: External Backfill Pressure — Dry Soil vs Saturated '
                        'Backfill + Hydrostatic Water Table</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/underground_uplift_projection_book.png" alt="Covered Underground Tank '
                        'Base Slab Projection Against Floatation" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Anti-Floatation Base Slab Toe Projection (x) Mobilizing '
                        'Soil Overburden Weight</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Framing Action &amp; Design Loads:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Covered tank $L = '
                        '10.0\\text{ m}$, $B = 4.0\\text{ m}$, Total Height $H = 3.0\\text{ m}$ (with top roof '
                        'slab).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, m = 11, Q = 1.53\\text{ N/mm}^2$) and Fe 415 HYSD steel '
                        '($\\sigma_{st} = 130\\text{ N/mm}^2$ on liquid face, $190\\text{ N/mm}^2$ in dry roof slab; '
                        'or LSM for roof slab).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Framing Behavior:</strong> $\\frac{L}{B} = '
                        '\\frac{10.0}{4.0} = 2.5 > 2.0 \\implies$ Long walls behave as vertical <strong>propped '
                        'cantilevers</strong> (fixed at base raft, propped at top by roof slab); short walls span '
                        'horizontally between long walls.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Lateral Pressure Diagram &amp; Thrust '
                        'Components ($H = 3.0\\text{ m}$):</strong><br>&bull; Case A (Tank Full, No Soil): $p_w = '
                        '\\gamma_w H = 10 \\times 3.0 = 30.0\\text{ kN/m}^2$ ($P_w = 45.0\\text{ kN/m}$ at $1.0\\text{ '
                        'm}$ above base).<br>&bull; Case B (Tank Empty, Submerged Backfill $\\phi=30^\\circ \\implies '
                        "K_a=1/3, \\gamma'=10\\text{ kN/m}^3$): $p_{a1} = K_a \\gamma' H = 10.0\\text{ kN/m}^2$ ($P_1 "
                        '= 15.0\\text{ kN/m}$ at $1.0\\text{ m}$); $p_{a2} = \\gamma_w H = 30.0\\text{ kN/m}^2$ ($P_2 '
                        '= 45.0\\text{ kN/m}$ at $1.0\\text{ m}$). Total $P_{ext} = 60.0\\text{ kN/m}$ ($p_{ext} = '
                        '40.0\\text{ kN/m}^2$, Governs!).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Long Wall Design (Propped Cantilever, $H = 3.0\\text{ '
                        'm}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Moments under Triangular External Pressure '
                        '($p_{ext} = 40.0\\text{ kN/m}^2$ at base):</strong><br>&bull; Top roof prop reaction: '
                        '$R_{top} = \\frac{1}{10} p_{ext} H = \\frac{40 \\times 3}{10} = 12.0\\text{ kN/m}$.<br>&bull; '
                        'Negative fixed moment at base (inner face tension): $M_{base} = \\frac{1}{15} p_{ext} H^2 = '
                        '\\frac{40 \\times 3^2}{15} = 24.0\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Maximum positive '
                        'moment in span (at $0.55H$ from top, outer face tension): $M_{span} = 0.0298 p_{ext} H^2 = '
                        '10.73\\text{ kN}\\cdot\\text{m/m}$ (or $18.0\\text{ kN}\\cdot\\text{m/m}$ under Case A if '
                        'dry).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness &amp; Vertical '
                        'Steel:</strong> $d_{req} = \\sqrt{\\frac{24.0 \\times 10^6}{1000 \\times 1.53}} = '
                        '125.2\\text{ mm} \\implies$ Adopt <strong>$D = 250\\text{ mm}$ ($d = 210\\text{ '
                        'mm}$)</strong>.<br>&bull; Inner face base steel: $A_{st} = \\frac{24.0 \\times 10^6}{130 '
                        '\\times 0.861 \\times 210} = 1021\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia '
                        '@ 180 mm c/c</strong> ($1117\\text{ mm}^2/\\text{m}$).<br>&bull; Outer face span steel: '
                        '$A_{st} = \\frac{10.73 \\times 10^6}{130 \\times 0.861 \\times 210} = 456\\text{ '
                        'mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia @ 180 mm c/c</strong> ($628\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Short Wall &amp; Covered Top Slab Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Short Wall ($B = 4.0\\text{ m}$, '
                        'Horizontal Beam Action):</strong><br>&bull; At mid-height ($y = 1.5\\text{ m}$), external '
                        'pressure $p = 13.33 \\times 1.5 = 20.0\\text{ kN/m}^2$.<br>&bull; Corner support moment: '
                        '$M_{corner} = \\frac{20.0 \\times 4.0^2}{12} = 26.67\\text{ kN}\\cdot\\text{m/m} \\implies '
                        'A_{st} = 1135\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>16 mm dia horizontal bars @ '
                        '170 mm c/c</strong> at corners and <strong>12 mm @ 150 mm c/c</strong> at mid-span.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Roof Slab ($10\\text{ m} \\times '
                        '4\\text{ m}$, One-Way Span $L_{eff} = 4.2\\text{ m}$):</strong><br>&bull; Loads ($150\\text{ '
                        'mm}$ slab $+ 300\\text{ mm}$ earth cover $+ 2.0\\text{ kN/m}^2$ LL): $w = (0.15 \\times 25) + '
                        '(0.30 \\times 18) + 2.0 = 11.15\\text{ kN/m}^2$.<br>&bull; Factored $w_u = 1.5 \\times 11.15 '
                        '= 16.73\\text{ kN/m}^2 \\implies M_u = \\frac{16.73 \\times 4.2^2}{8} = 36.89\\text{ '
                        'kN}\\cdot\\text{m/m}$.<br>&bull; With $t_s = 160\\text{ mm}$ ($d = 130\\text{ mm}$): $A_{st} '
                        '= 885\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia @ 125 mm c/c</strong> main '
                        'steel + 8 mm @ 200 mm c/c distribution steel.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final '
                        'Summary:</strong> Wall thickness <strong>$250\\text{ mm}$</strong>, Top slab '
                        '<strong>$160\\text{ mm}$</strong>; Long wall <strong>16 mm @ 180 mm c/c</strong> (inner '
                        'base), Short wall <strong>16 mm @ 170 mm c/c</strong> (corners), Roof slab <strong>12 mm @ '
                        '125 mm c/c</strong>. [Safe &amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Propping the wall top via a '
                        'monolithic roof slab cuts base cantilever bending from $pH^2/6$ to $pH^2/15$ (a 60% moment '
                        'reduction).</div>',
  'id': 'rcc_2022_q1_b',
  'is_or': False,
  'marks': 10,
  'obe': {'bl': 'BL4', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1 (b)',
  'qno': 'Q.1 (b)',
  'question': 'Design and detail the long wall, short wall and top slab of a rectangular underground water tank having '
              'dimensions 10 m * 4m * 3m. The tank is covered at the top. The construction materials are M-25 grade of '
              'concrete and HYSD grade of steel. Sketch the details of reinforcement.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Covered '
              'Underground Rectangular Water Tank 10 m x 4 m x 3 m" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Underground Rectangular Water Tank — Lateral Pressure Cases & '
              'Corner Haunch Detailing</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/earth_pressure_water_table.png" alt="Saturated Earth Pressure + Groundwater Table '
              'Distribution" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'External Backfill Pressure — Dry Soil vs Saturated Backfill + Hydrostatic Water Table</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/book/underground_uplift_projection_book.png" alt="Covered '
              'Underground Tank Base Slab Projection Against Floatation" class="sol-diagram-img" loading="lazy" '
              '/><span class="sol-diagram-caption">Figure: Anti-Floatation Base Slab Toe Projection (x) Mobilizing '
              'Soil Overburden Weight</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Framing Action &amp; Design Loads:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Covered tank $L = 10.0\\text{ '
              'm}$, $B = 4.0\\text{ m}$, Total Height $H = 3.0\\text{ m}$ (with top roof slab).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{cbc} = '
              '8.5\\text{ N/mm}^2, m = 11, Q = 1.53\\text{ N/mm}^2$) and Fe 415 HYSD steel ($\\sigma_{st} = 130\\text{ '
              'N/mm}^2$ on liquid face, $190\\text{ N/mm}^2$ in dry roof slab; or LSM for roof slab).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Framing Behavior:</strong> $\\frac{L}{B} = '
              '\\frac{10.0}{4.0} = 2.5 > 2.0 \\implies$ Long walls behave as vertical <strong>propped '
              'cantilevers</strong> (fixed at base raft, propped at top by roof slab); short walls span horizontally '
              'between long walls.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Lateral Pressure Diagram &amp; Thrust Components ($H '
              '= 3.0\\text{ m}$):</strong><br>&bull; Case A (Tank Full, No Soil): $p_w = \\gamma_w H = 10 \\times 3.0 '
              '= 30.0\\text{ kN/m}^2$ ($P_w = 45.0\\text{ kN/m}$ at $1.0\\text{ m}$ above base).<br>&bull; Case B '
              "(Tank Empty, Submerged Backfill $\\phi=30^\\circ \\implies K_a=1/3, \\gamma'=10\\text{ kN/m}^3$): "
              "$p_{a1} = K_a \\gamma' H = 10.0\\text{ kN/m}^2$ ($P_1 = 15.0\\text{ kN/m}$ at $1.0\\text{ m}$); $p_{a2} "
              '= \\gamma_w H = 30.0\\text{ kN/m}^2$ ($P_2 = 45.0\\text{ kN/m}$ at $1.0\\text{ m}$). Total $P_{ext} = '
              '60.0\\text{ kN/m}$ ($p_{ext} = 40.0\\text{ kN/m}^2$, Governs!).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Long Wall Design (Propped Cantilever, $H = 3.0\\text{ m}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Moments under Triangular External Pressure ($p_{ext} '
              '= 40.0\\text{ kN/m}^2$ at base):</strong><br>&bull; Top roof prop reaction: $R_{top} = \\frac{1}{10} '
              'p_{ext} H = \\frac{40 \\times 3}{10} = 12.0\\text{ kN/m}$.<br>&bull; Negative fixed moment at base '
              '(inner face tension): $M_{base} = \\frac{1}{15} p_{ext} H^2 = \\frac{40 \\times 3^2}{15} = 24.0\\text{ '
              'kN}\\cdot\\text{m/m}$.<br>&bull; Maximum positive moment in span (at $0.55H$ from top, outer face '
              'tension): $M_{span} = 0.0298 p_{ext} H^2 = 10.73\\text{ kN}\\cdot\\text{m/m}$ (or $18.0\\text{ '
              'kN}\\cdot\\text{m/m}$ under Case A if dry).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Wall Thickness &amp; Vertical Steel:</strong> '
              '$d_{req} = \\sqrt{\\frac{24.0 \\times 10^6}{1000 \\times 1.53}} = 125.2\\text{ mm} \\implies$ Adopt '
              '<strong>$D = 250\\text{ mm}$ ($d = 210\\text{ mm}$)</strong>.<br>&bull; Inner face base steel: $A_{st} '
              '= \\frac{24.0 \\times 10^6}{130 \\times 0.861 \\times 210} = 1021\\text{ mm}^2/\\text{m} \\implies$ '
              'Provide <strong>16 mm dia @ 180 mm c/c</strong> ($1117\\text{ mm}^2/\\text{m}$).<br>&bull; Outer face '
              'span steel: $A_{st} = \\frac{10.73 \\times 10^6}{130 \\times 0.861 \\times 210} = 456\\text{ '
              'mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia @ 180 mm c/c</strong> ($628\\text{ '
              'mm}^2/\\text{m}$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Short Wall &amp; Covered Top Slab Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Short Wall ($B = 4.0\\text{ m}$, Horizontal Beam '
              'Action):</strong><br>&bull; At mid-height ($y = 1.5\\text{ m}$), external pressure $p = 13.33 \\times '
              '1.5 = 20.0\\text{ kN/m}^2$.<br>&bull; Corner support moment: $M_{corner} = \\frac{20.0 \\times '
              '4.0^2}{12} = 26.67\\text{ kN}\\cdot\\text{m/m} \\implies A_{st} = 1135\\text{ mm}^2/\\text{m} '
              '\\implies$ Provide <strong>16 mm dia horizontal bars @ 170 mm c/c</strong> at corners and <strong>12 mm '
              '@ 150 mm c/c</strong> at mid-span.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Roof Slab ($10\\text{ m} \\times 4\\text{ m}$, '
              'One-Way Span $L_{eff} = 4.2\\text{ m}$):</strong><br>&bull; Loads ($150\\text{ mm}$ slab $+ 300\\text{ '
              'mm}$ earth cover $+ 2.0\\text{ kN/m}^2$ LL): $w = (0.15 \\times 25) + (0.30 \\times 18) + 2.0 = '
              '11.15\\text{ kN/m}^2$.<br>&bull; Factored $w_u = 1.5 \\times 11.15 = 16.73\\text{ kN/m}^2 \\implies M_u '
              '= \\frac{16.73 \\times 4.2^2}{8} = 36.89\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; With $t_s = 160\\text{ '
              'mm}$ ($d = 130\\text{ mm}$): $A_{st} = 885\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia '
              '@ 125 mm c/c</strong> main steel + 8 mm @ 200 mm c/c distribution steel.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final Summary:</strong> Wall '
              'thickness <strong>$250\\text{ mm}$</strong>, Top slab <strong>$160\\text{ mm}$</strong>; Long wall '
              '<strong>16 mm @ 180 mm c/c</strong> (inner base), Short wall <strong>16 mm @ 170 mm c/c</strong> '
              '(corners), Roof slab <strong>12 mm @ 125 mm c/c</strong>. [Safe &amp; Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Propping the wall top via a monolithic '
              'roof slab cuts base cantilever bending from $pH^2/6$ to $pH^2/15$ (a 60% moment reduction).</div>',
  'topic': 'Rectangular Underground Water Tank (10m x 4m x 3m)',
  'topic_id': 'rcc_underground_rectangular_tank',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_intze_tank_superstructure',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze '
                        'Tank 12 m x 7.2 m Superstructure Components" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Intze Overhead Tank — All Structural Elements & Force '
                        'Balance</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section '
                        'Reinforcement Detail" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Typical Intze Superstructure Reinforcement Layout (Top '
                        'Dome to Bottom Ring Girder)</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Materials (M30, Fe 415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $D = 12.0\\text{ m}$ '
                        '($R_1 = 6.0\\text{ m}$), $H = 7.2\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome $h_1 = '
                        '1.7\\text{ m} \\implies R_{top} = \\frac{6^2+1.7^2}{3.4} = 11.44\\text{ m}$ ($\\theta_1 = '
                        '31.63^\\circ$). Bottom dome $D_0 = 7.2\\text{ m}$ ($r_0 = 3.6\\text{ m}$), $h_2 = 1.7\\text{ '
                        'm} \\implies R_{bot} = \\frac{3.6^2+1.7^2}{3.4} = 4.66\\text{ m}$ ($\\theta_2 = '
                        '50.6^\\circ$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Conical Dome:</strong> $H_c = 4.1\\text{ '
                        'm}, L_c = \\sqrt{4.1^2 + 2.4^2} = 4.75\\text{ m}$, $\\tan\\alpha = \\frac{4.1}{2.4} = 1.708 '
                        '\\implies \\alpha = 59.66^\\circ$ ($\\sin\\alpha = 0.863$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Materials:</strong> M30 concrete '
                        '($\\sigma_{cbc} = 10\\text{ N/mm}^2, \\sigma_{ct} = 1.5\\text{ N/mm}^2, m = 9.33$) and Fe 415 '
                        'steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Design of Superstructure Components:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Top Spherical Dome ($t_1 = 100\\text{ '
                        'mm}$):</strong> $w = 4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 11.44}{1 + \\cos '
                        '31.63^\\circ} = 24.72\\text{ kN/m}$ ($\\sigma = 0.247\\text{ N/mm}^2$ [Safe]). Provide '
                        '<strong>8 mm @ 180 mm c/c</strong> mesh.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $350 \\times '
                        '400\\text{ mm}$):</strong> $H_1 = 24.72 \\cos 31.63^\\circ = 21.05\\text{ kN/m} \\implies T = '
                        '21.05 \\times 6.0 = 126.3\\text{ kN} \\implies A_{st} = 972\\text{ mm}^2 \\implies$ Provide '
                        '<strong>6 nos. 16 mm dia bars</strong> ($1206\\text{ mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 7.2\\text{ m}, t = '
                        '270\\text{ mm}$):</strong><br>&bull; Max hoop tension: $T_{max} = 10 \\times 7.2 \\times 6.0 '
                        '= 432.0\\text{ kN/m} \\implies A_{st} = \\frac{432000}{130} = 3323\\text{ '
                        'mm}^2/\\text{m}$.<br>&bull; Provide <strong>20 mm hoops @ 150 mm c/c</strong> both faces '
                        '($4188\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = \\frac{432000}{270000 + 8.33(4188)} = '
                        '1.417\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ [Safe &amp; Watertight].</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Bottom Ring Beam ($B_2$) &amp; Conical '
                        'Dome ($t_c = 300\\text{ mm}$):</strong><br>&bull; Cumulative load at bottom of cone (top dome '
                        '$489$ + $B_1$ $132$ + wall $1945$ + $B_2$ $106$ + cone $1074$ + annular water above cone '
                        '$6998$) $= 10744\\text{ kN}$.<br>&bull; $V_1 = \\frac{10744}{\\pi \\times 7.2} = 475.0\\text{ '
                        'kN/m} \\implies H_{in} = \\frac{475.0}{1.708} = 278.1\\text{ kN/m}$. Provide <strong>16 mm '
                        'hoops @ 130 mm c/c</strong> + <strong>12 mm @ 140 mm c/c</strong> along slope.</li>\n'
                        '  <li><span class="sol-item-num">5.</span> <strong>Bottom Spherical Dome ($t_b = 180\\text{ '
                        'mm}$):</strong><br>&bull; Water head $7.2 + 4.1 = 11.3\\text{ m}$; total load (water $4235$ + '
                        'dome $224$) $= 4459\\text{ kN} \\implies V_2 = \\frac{4459}{\\pi \\times 7.2} = 197.1\\text{ '
                        'kN/m}, H_{out} = \\frac{197.1}{\\tan 50.6^\\circ} = 161.9\\text{ kN/m}$. Provide <strong>12 '
                        'mm @ 130 mm c/c</strong> both ways.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">6.</span> <strong>Bottom Ring Girder '
                        '($B_3$ over 8 Columns at $D_0 = 7.2\\text{ m}$):</strong><br>&bull; Net inward thrust '
                        '$H_{net} = 278.1 - 161.9 = 116.2\\text{ kN/m} \\implies$ Hoop compression $C = 116.2 \\times '
                        '3.6 = 418.3\\text{ kN}$.<br>&bull; <strong>Final Answer:</strong> Girder size '
                        '<strong>$700\\text{ mm} \\times 1200\\text{ mm}$</strong> with <strong>8 nos. 28 mm dia '
                        'bars</strong> and 12 mm 4-legged stirrups @ 120 mm c/c. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> The steep $59.7^\\circ$ cone '
                        'balances the $11.3\\text{ m}$ bottom water head so effectively that net ring compression is '
                        'kept down to $418\\text{ kN}$.</div>',
  'id': 'rcc_2022_q2',
  'is_or': False,
  'marks': 14,
  'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.2',
  'qno': 'Q.2',
  'question': 'Design the Top spherical dome, Top Ring beam, cylindrical wall, Bottom Ring Beam, Conical Dome & Bottom '
              'Spherical Dome of an Intze tank having dimensions as - Diameter of tank = 12 m. Height of Cylindrical '
              'Walls = 7.2 m. Rise of Top Dome = 1.7 m. Rise of Bottom Dome = 1.7 m. Height of Conical Dome = 4.1 m. '
              'Diameter of Ring Beam at Junction of Conical Dome & Bottom Spherical Dome = 7.2 m. The tank is '
              'supported on symmetrically placed 8 columns. Use M-30 grade of concrete & Fe 415 grade of steel. Sketch '
              'the details of reinforcement.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze Tank 12 m x '
              '7.2 m Superstructure Components" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Intze Overhead Tank — All Structural Elements & Force '
              'Balance</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section Reinforcement '
              'Detail" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Typical '
              'Intze Superstructure Reinforcement Layout (Top Dome to Bottom Ring Girder)</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Materials (M30, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $D = 12.0\\text{ m}$ ($R_1 = '
              '6.0\\text{ m}$), $H = 7.2\\text{ m}$ ($+0.3\\text{ m}$ FB). Top dome $h_1 = 1.7\\text{ m} \\implies '
              'R_{top} = \\frac{6^2+1.7^2}{3.4} = 11.44\\text{ m}$ ($\\theta_1 = 31.63^\\circ$). Bottom dome $D_0 = '
              '7.2\\text{ m}$ ($r_0 = 3.6\\text{ m}$), $h_2 = 1.7\\text{ m} \\implies R_{bot} = '
              '\\frac{3.6^2+1.7^2}{3.4} = 4.66\\text{ m}$ ($\\theta_2 = 50.6^\\circ$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Conical Dome:</strong> $H_c = 4.1\\text{ m}, L_c = '
              '\\sqrt{4.1^2 + 2.4^2} = 4.75\\text{ m}$, $\\tan\\alpha = \\frac{4.1}{2.4} = 1.708 \\implies \\alpha = '
              '59.66^\\circ$ ($\\sin\\alpha = 0.863$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Materials:</strong> M30 concrete ($\\sigma_{cbc} = '
              '10\\text{ N/mm}^2, \\sigma_{ct} = 1.5\\text{ N/mm}^2, m = 9.33$) and Fe 415 steel ($\\sigma_{st} = '
              '130\\text{ N/mm}^2$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Design of Superstructure Components:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Top Spherical Dome ($t_1 = 100\\text{ '
              'mm}$):</strong> $w = 4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 11.44}{1 + \\cos '
              '31.63^\\circ} = 24.72\\text{ kN/m}$ ($\\sigma = 0.247\\text{ N/mm}^2$ [Safe]). Provide <strong>8 mm @ '
              '180 mm c/c</strong> mesh.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $350 \\times 400\\text{ '
              'mm}$):</strong> $H_1 = 24.72 \\cos 31.63^\\circ = 21.05\\text{ kN/m} \\implies T = 21.05 \\times 6.0 = '
              '126.3\\text{ kN} \\implies A_{st} = 972\\text{ mm}^2 \\implies$ Provide <strong>6 nos. 16 mm dia '
              'bars</strong> ($1206\\text{ mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 7.2\\text{ m}, t = 270\\text{ '
              'mm}$):</strong><br>&bull; Max hoop tension: $T_{max} = 10 \\times 7.2 \\times 6.0 = 432.0\\text{ kN/m} '
              '\\implies A_{st} = \\frac{432000}{130} = 3323\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>20 mm '
              'hoops @ 150 mm c/c</strong> both faces ($4188\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = '
              '\\frac{432000}{270000 + 8.33(4188)} = 1.417\\text{ N/mm}^2 < 1.5\\text{ N/mm}^2$ [Safe &amp; '
              'Watertight].</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Bottom Ring Beam ($B_2$) &amp; Conical Dome ($t_c = '
              '300\\text{ mm}$):</strong><br>&bull; Cumulative load at bottom of cone (top dome $489$ + $B_1$ $132$ + '
              'wall $1945$ + $B_2$ $106$ + cone $1074$ + annular water above cone $6998$) $= 10744\\text{ '
              'kN}$.<br>&bull; $V_1 = \\frac{10744}{\\pi \\times 7.2} = 475.0\\text{ kN/m} \\implies H_{in} = '
              '\\frac{475.0}{1.708} = 278.1\\text{ kN/m}$. Provide <strong>16 mm hoops @ 130 mm c/c</strong> + '
              '<strong>12 mm @ 140 mm c/c</strong> along slope.</li>\n'
              '  <li><span class="sol-item-num">5.</span> <strong>Bottom Spherical Dome ($t_b = 180\\text{ '
              'mm}$):</strong><br>&bull; Water head $7.2 + 4.1 = 11.3\\text{ m}$; total load (water $4235$ + dome '
              '$224$) $= 4459\\text{ kN} \\implies V_2 = \\frac{4459}{\\pi \\times 7.2} = 197.1\\text{ kN/m}, H_{out} '
              '= \\frac{197.1}{\\tan 50.6^\\circ} = 161.9\\text{ kN/m}$. Provide <strong>12 mm @ 130 mm c/c</strong> '
              'both ways.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">6.</span> <strong>Bottom Ring Girder ($B_3$ '
              'over 8 Columns at $D_0 = 7.2\\text{ m}$):</strong><br>&bull; Net inward thrust $H_{net} = 278.1 - 161.9 '
              '= 116.2\\text{ kN/m} \\implies$ Hoop compression $C = 116.2 \\times 3.6 = 418.3\\text{ kN}$.<br>&bull; '
              '<strong>Final Answer:</strong> Girder size <strong>$700\\text{ mm} \\times 1200\\text{ mm}$</strong> '
              'with <strong>8 nos. 28 mm dia bars</strong> and 12 mm 4-legged stirrups @ 120 mm c/c. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> The steep $59.7^\\circ$ cone balances the '
              '$11.3\\text{ m}$ bottom water head so effectively that net ring compression is kept down to $418\\text{ '
              'kN}$.</div>',
  'topic': 'Intze Tank Complete Dimensioning & Design (12m dia x 7.2m ht)',
  'topic_id': 'rcc_intze_tank_superstructure',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_bunker_vs_silos_differences',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunker vs '
                        'Silo Concise Comparison" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Shallow Bin (Bunker) vs Deep Bin (Silo) — Rupture Plane & '
                        'Pressure Profile</span></div>\n'
                        '<div class="sol-heading">1. Concise Differences Between Bunkers &amp; Silos:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Rupture Plane Intersection:</strong> In a '
                        '<strong>bunker</strong> (shallow bin), the plane of rupture intersects the top free surface '
                        '($h \\le b\\tan\\theta$). In a <strong>silo</strong> (deep bin), it intersects the opposite '
                        'vertical wall ($h > b\\tan\\theta$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Pressure Law &amp; '
                        "Friction:</strong> Bunkers follow Rankine's linear pressure ($p_h = K_a \\gamma h$) with "
                        "negligible wall friction (hopper carries ~100% weight), whereas silos follow Janssen's "
                        "exponential curve ($p_h \\to \\frac{\\gamma R}{\\mu'}$) where wall friction supports 60%–70% "
                        'of stored weight. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Circular cross-sections are '
                        'standard for silos to resist uniform hoop tension, whereas bunkers are typically square or '
                        'rectangular.</div>',
  'id': 'rcc_2022_q3_a',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.3 (a)',
  'qno': 'Q.3 (a)',
  'question': 'Differentiate between Bunker & Silos?',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Bunker vs Silo '
              'Concise Comparison" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Shallow Bin (Bunker) vs Deep Bin (Silo) — Rupture Plane & Pressure Profile</span></div>\n'
              '<div class="sol-heading">1. Concise Differences Between Bunkers &amp; Silos:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Rupture Plane Intersection:</strong> In a '
              '<strong>bunker</strong> (shallow bin), the plane of rupture intersects the top free surface ($h \\le '
              'b\\tan\\theta$). In a <strong>silo</strong> (deep bin), it intersects the opposite vertical wall ($h > '
              'b\\tan\\theta$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Pressure Law &amp; '
              "Friction:</strong> Bunkers follow Rankine's linear pressure ($p_h = K_a \\gamma h$) with negligible "
              "wall friction (hopper carries ~100% weight), whereas silos follow Janssen's exponential curve ($p_h "
              "\\to \\frac{\\gamma R}{\\mu'}$) where wall friction supports 60%–70% of stored weight. [Safe]</li>\n"
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Circular cross-sections are standard for '
              'silos to resist uniform hoop tension, whereas bunkers are typically square or rectangular.</div>',
  'topic': 'Bunker vs Silo Essential Differences',
  'topic_id': 'rcc_bunker_vs_silos_differences',
  'type': 'Theory',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2022},
 {'bl': 'BL3',
  'cluster_id': 'rcc_bin_lateral_pressure_theories',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/airy_shallow_bin_geometry.svg" '
                        'alt="Airy\'s Theory Shallow Bin Critical Height Derivation" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Airy\'s Theory — Limiting Rupture '
                        'Plane Passing Through Top Opposite Corner</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/coulomb_sliding_wedge.png" alt="Sliding Wedge Equilibrium Geometry" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Sliding '
                        'Soil / Granular Wedge Equilibrium Forces (W, R, Pa)</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometric Threshold Between Shallow &amp; Deep '
                        'Bins:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Bin Parameters:</strong> Consider a '
                        'vertical-walled bin of width $b$ and depth $h$, storing granular material of unit weight $w$, '
                        "internal friction coefficient $\\mu = \\tan\\phi$, and wall friction coefficient $\\mu' = "
                        "\\tan\\phi'$.</li>\n"
                        '  <li><span class="sol-item-num">2.</span> <strong>Shallow Bin Condition:</strong> A bin acts '
                        'as a shallow bin (bunker) as long as the plane of rupture inclined at angle $\\theta$ from '
                        'the horizontal cuts the top free surface at horizontal distance $x = \\frac{h}{\\tan\\theta} '
                        '\\le b$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Limiting Boundary ($x = b$):</strong> The '
                        'exact transition occurs when the rupture plane intersects the opposite top corner:\n'
                        '    $$x = b \\implies h = b \\tan\\theta$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Maximizing Wedge Thrust to Determine Critical Angle '
                        '($\\theta$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Wall Thrust ($P_h$) from Wedge '
                        'Equilibrium:</strong> Considering equilibrium of wedge $ABC$ of height $h$ inclined at '
                        'rupture angle $\\theta$ to the horizontal (under self-weight $W = \\frac{1}{2} w h^2 '
                        "\\cot\\theta$, friction $\\mu$ on rupture plane, and $\\mu'$ on vertical wall):\n"
                        "    $$P_h = \\frac{w h^2}{2}\\left[ \\frac{\\tan\\theta - \\mu}{(\\mu + \\mu')\\tan^2\\theta "
                        "+ (1 - \\mu\\mu')\\tan\\theta} \\right]$$</li>\n"
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximizing $P_h$ ($\\frac{dP_h}{d\\theta} '
                        '= 0$):</strong> Differentiating the quotient with respect to $\\theta$ and equating numerator '
                        'derivative to ratio:\n'
                        "    $$\\frac{\\tan\\theta - \\mu}{(\\mu + \\mu')\\tan^2\\theta + (1 - \\mu\\mu')\\tan\\theta} "
                        "= \\frac{\\sec^2\\theta}{2(\\mu + \\mu')\\tan\\theta\\sec^2\\theta + (1 - "
                        "\\mu\\mu')\\sec^2\\theta}$$\n"
                        '    Canceling $\\sec^2\\theta$ and rearranging terms gives the quadratic equation:\n'
                        "    $$\\tan^2\\theta - 2\\mu\\tan\\theta - \\frac{\\mu(1 - \\mu\\mu')}{\\mu + \\mu'} = "
                        '0$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Solving the Quadratic for '
                        '$\\tan\\theta$:</strong>\n'
                        "    $$\\tan\\theta = \\mu + \\sqrt{\\mu^2 + \\frac{\\mu(1 - \\mu\\mu')}{\\mu + \\mu'}} = \\mu "
                        "+ \\sqrt{\\frac{\\mu^2(\\mu+\\mu') + \\mu - \\mu^2\\mu'}{\\mu+\\mu'}} = \\mu + "
                        "\\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}}$$</li>\n"
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Critical Shallow Bin Height:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Final Derived '
                        'Expression ($h = b \\tan\\theta$):</strong>\n'
                        "    $$h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right] \\quad "
                        '\\text{[Hence Proved]}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> For grain with $\\phi = '
                        "30^\\circ$ ($\\mu = 0.577$) and $\\phi' = 20^\\circ$ ($\\mu' = 0.364$), $h_{crit} = "
                        '1.62\\,b$.</div>',
  'id': 'rcc_2022_q3_b',
  'is_or': False,
  'marks': 4,
  'obe': {'bl': 'BL3', 'co': 'CO3', 'pi': '1.3.1'},
  'pi': '1.3.1',
  'q_no': 'Q.3 (b)',
  'qno': 'Q.3 (b)',
  'question': "Using Airy's theory, Show that the height upto which bin behaves as shallow one is given by:\n"
              "h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right]",
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/airy_shallow_bin_geometry.svg" alt="Airy\'s Theory '
              'Shallow Bin Critical Height Derivation" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Airy\'s Theory — Limiting Rupture Plane Passing Through Top '
              'Opposite Corner</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/coulomb_sliding_wedge.png" alt="Sliding Wedge Equilibrium Geometry" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Sliding Soil / '
              'Granular Wedge Equilibrium Forces (W, R, Pa)</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometric Threshold Between Shallow &amp; Deep Bins:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Bin Parameters:</strong> Consider a vertical-walled '
              'bin of width $b$ and depth $h$, storing granular material of unit weight $w$, internal friction '
              "coefficient $\\mu = \\tan\\phi$, and wall friction coefficient $\\mu' = \\tan\\phi'$.</li>\n"
              '  <li><span class="sol-item-num">2.</span> <strong>Shallow Bin Condition:</strong> A bin acts as a '
              'shallow bin (bunker) as long as the plane of rupture inclined at angle $\\theta$ from the horizontal '
              'cuts the top free surface at horizontal distance $x = \\frac{h}{\\tan\\theta} \\le b$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Limiting Boundary ($x = b$):</strong> The exact '
              'transition occurs when the rupture plane intersects the opposite top corner:\n'
              '    $$x = b \\implies h = b \\tan\\theta$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Maximizing Wedge Thrust to Determine Critical Angle '
              '($\\theta$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Horizontal Wall Thrust ($P_h$) from Wedge '
              'Equilibrium:</strong> Considering equilibrium of wedge $ABC$ of height $h$ inclined at rupture angle '
              '$\\theta$ to the horizontal (under self-weight $W = \\frac{1}{2} w h^2 \\cot\\theta$, friction $\\mu$ '
              "on rupture plane, and $\\mu'$ on vertical wall):\n"
              "    $$P_h = \\frac{w h^2}{2}\\left[ \\frac{\\tan\\theta - \\mu}{(\\mu + \\mu')\\tan^2\\theta + (1 - "
              "\\mu\\mu')\\tan\\theta} \\right]$$</li>\n"
              '  <li><span class="sol-item-num">2.</span> <strong>Maximizing $P_h$ ($\\frac{dP_h}{d\\theta} = '
              '0$):</strong> Differentiating the quotient with respect to $\\theta$ and equating numerator derivative '
              'to ratio:\n'
              "    $$\\frac{\\tan\\theta - \\mu}{(\\mu + \\mu')\\tan^2\\theta + (1 - \\mu\\mu')\\tan\\theta} = "
              "\\frac{\\sec^2\\theta}{2(\\mu + \\mu')\\tan\\theta\\sec^2\\theta + (1 - \\mu\\mu')\\sec^2\\theta}$$\n"
              '    Canceling $\\sec^2\\theta$ and rearranging terms gives the quadratic equation:\n'
              "    $$\\tan^2\\theta - 2\\mu\\tan\\theta - \\frac{\\mu(1 - \\mu\\mu')}{\\mu + \\mu'} = 0$$</li>\n"
              '  <li><span class="sol-item-num">3.</span> <strong>Solving the Quadratic for $\\tan\\theta$:</strong>\n'
              "    $$\\tan\\theta = \\mu + \\sqrt{\\mu^2 + \\frac{\\mu(1 - \\mu\\mu')}{\\mu + \\mu'}} = \\mu + "
              "\\sqrt{\\frac{\\mu^2(\\mu+\\mu') + \\mu - \\mu^2\\mu'}{\\mu+\\mu'}} = \\mu + \\sqrt{\\frac{\\mu(1 + "
              "\\mu^2)}{\\mu + \\mu'}}$$</li>\n"
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Critical Shallow Bin Height:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Final Derived Expression ($h '
              '= b \\tan\\theta$):</strong>\n'
              "    $$h = b \\left[ \\mu + \\sqrt{\\frac{\\mu(1 + \\mu^2)}{\\mu + \\mu'}} \\right] \\quad \\text{[Hence "
              'Proved]}$$</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> For grain with $\\phi = 30^\\circ$ ($\\mu '
              "= 0.577$) and $\\phi' = 20^\\circ$ ($\\mu' = 0.364$), $h_{crit} = 1.62\\,b$.</div>",
  'topic': "Airy's Theory Derivation for Shallow Bin Critical Height",
  'topic_id': 'rcc_bin_lateral_pressure_theories',
  'type': 'Derivation',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_intze_bottom_circular_girder',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_ring_girder_rf.svg" alt="Bottom '
                        'Circular Girder Bending Torsion and Shear Reinforcement" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Intze Circular Ring Girder — '
                        'Closed Torsion Stirrups & Main Longitudinal Steel</span></div><div '
                        'class="sol-diagram-box"><img src="/images/rcc/book/intze_girder_columns_book.png" alt="Bottom '
                        'Circular Girder and Supporting Column Detailing" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Elevation & Sections (CC, DD) of Circular Girder, '
                        'Columns & Foundation</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Girder Loading &amp; Column Support Geometry:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Pitch circle diameter '
                        '$D_0 = 7.2\\text{ m}$ ($R_0 = 3.6\\text{ m}$), supported on $n = 8$ symmetrical columns '
                        '($2\\theta = 45^\\circ$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Design Gravity Load (from Q.2 Intze '
                        'Superstructure):</strong> Total vertical load $W_{total} = 10744 + 4459 = 15203\\text{ kN}$ '
                        '(including girder self-weight $\\approx 700\\text{ kN} \\implies W = 15900\\text{ kN}$).\n'
                        '    $$w = \\frac{15900}{\\pi \\times 7.2} = 702.9\\text{ kN/m}, \\quad \\text{Column Reaction '
                        '} P_{col} = \\frac{15900}{8} = 1987.5\\text{ kN}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Bending Moments, Torsion &amp; Shear ($n = 8$ '
                        'Columns):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Negative Moment at Column Support '
                        '(Coeff $= 0.0083$):</strong>\n'
                        '    $$M_{sup} = -0.0083 \\times w \\cdot D_0^2 = -0.0083 \\times 702.9 \\times 7.2^2 = '
                        '-302.4\\text{ kN}\\cdot\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximum Positive Mid-Span Moment (Coeff $= '
                        '0.00415$):</strong>\n'
                        '    $$M_{span} = +0.00415 \\times 702.9 \\times 7.2^2 = +151.2\\text{ '
                        'kN}\\cdot\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Maximum Torsional Moment (at $9.5^\\circ$ '
                        'from support, Coeff $= 0.00063$):</strong>\n'
                        '    $$T_{max} = 0.00063 \\times 702.9 \\times 7.2^2 = 23.0\\text{ kN}\\cdot\\text{m}$$</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Maximum Shear Force at Column '
                        'Face:</strong> $V = \\frac{w \\pi D_0}{2 \\times 8} = \\frac{15900}{16} = 993.8\\text{ '
                        'kN}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Section Design for Combined Bending, Shear &amp; Torsion '
                        '(M30, Fe 415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Girder Size:</strong> $b = 700\\text{ '
                        'mm}$, $D = 1200\\text{ mm}$ ($d = 1120\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Equivalent Factored Moment ($M_{e1} = M_u '
                        '+ T_u \\frac{1 + D/b}{1.7}$):</strong> With $D/b = 1.71$, factor $\\frac{1 + 1.71}{1.7} = '
                        '1.60$:\n'
                        '    $$M_{e1} = (1.5 \\times 302.4) + 1.60(1.5 \\times 23.0) = 453.6 + 55.2 = 508.8\\text{ '
                        'kN}\\cdot\\text{m}$$\n'
                        '    $$A_{st} = \\frac{508.8 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 1120} = '
                        '1397\\text{ mm}^2 \\quad (\\text{min } 0.85/415 = 1605\\text{ mm}^2)$$\n'
                        '    Provide <strong>6 nos. 25 mm dia bars</strong> ($2945\\text{ mm}^2$) at top over support '
                        'and <strong>6 nos. 22 mm dia bars</strong> ($2280\\text{ mm}^2$) at bottom mid-span.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Equivalent Shear '
                        '&amp; Torsion Stirrups:</strong><br>&bull; $V_e = V_u + 1.6 \\frac{T_u}{b} = 1.5(993.8) + 1.6 '
                        '\\frac{34.5}{0.70} = 1569.6\\text{ kN} \\implies \\tau_{ve} = \\frac{1569.6 \\times 10^3}{700 '
                        '\\times 1120} = 2.00\\text{ N/mm}^2 < \\tau_{c,max} = 3.5\\text{ N/mm}^2$ [Safe].<br>&bull; '
                        '<strong>Final Answer:</strong> Provide <strong>12 mm dia 4-legged closed stirrups @ 120 mm '
                        'c/c</strong> + <strong>4 nos. 16 mm side-face bars</strong> throughout. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Curved beams supported on '
                        'discrete columns always develop twisting moments peaking near $9.5^\\circ$ from each column, '
                        'requiring closed stirrups.</div>',
  'id': 'rcc_2022_q3_c',
  'is_or': True,
  'marks': 4,
  'obe': {'bl': 'BL4', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.3 (c) [OR]',
  'qno': 'Q.3 (c) [OR]',
  'question': 'Design the Bottom Circular girder of an Intze tank given in Q2(a)',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_ring_girder_rf.svg" alt="Bottom Circular '
              'Girder Bending Torsion and Shear Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Intze Circular Ring Girder — Closed Torsion Stirrups & Main '
              'Longitudinal Steel</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_girder_columns_book.png" alt="Bottom Circular Girder and Supporting Column '
              'Detailing" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Elevation '
              '& Sections (CC, DD) of Circular Girder, Columns & Foundation</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Girder Loading &amp; Column Support Geometry:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> Pitch circle diameter $D_0 = '
              '7.2\\text{ m}$ ($R_0 = 3.6\\text{ m}$), supported on $n = 8$ symmetrical columns ($2\\theta = '
              '45^\\circ$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Design Gravity Load (from Q.2 Intze '
              'Superstructure):</strong> Total vertical load $W_{total} = 10744 + 4459 = 15203\\text{ kN}$ (including '
              'girder self-weight $\\approx 700\\text{ kN} \\implies W = 15900\\text{ kN}$).\n'
              '    $$w = \\frac{15900}{\\pi \\times 7.2} = 702.9\\text{ kN/m}, \\quad \\text{Column Reaction } P_{col} '
              '= \\frac{15900}{8} = 1987.5\\text{ kN}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Bending Moments, Torsion &amp; Shear ($n = 8$ Columns):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Negative Moment at Column Support (Coeff $= '
              '0.0083$):</strong>\n'
              '    $$M_{sup} = -0.0083 \\times w \\cdot D_0^2 = -0.0083 \\times 702.9 \\times 7.2^2 = -302.4\\text{ '
              'kN}\\cdot\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Maximum Positive Mid-Span Moment (Coeff $= '
              '0.00415$):</strong>\n'
              '    $$M_{span} = +0.00415 \\times 702.9 \\times 7.2^2 = +151.2\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Maximum Torsional Moment (at $9.5^\\circ$ from '
              'support, Coeff $= 0.00063$):</strong>\n'
              '    $$T_{max} = 0.00063 \\times 702.9 \\times 7.2^2 = 23.0\\text{ kN}\\cdot\\text{m}$$</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Maximum Shear Force at Column Face:</strong> $V = '
              '\\frac{w \\pi D_0}{2 \\times 8} = \\frac{15900}{16} = 993.8\\text{ kN}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Section Design for Combined Bending, Shear &amp; Torsion (M30, Fe '
              '415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Girder Size:</strong> $b = 700\\text{ mm}$, $D = '
              '1200\\text{ mm}$ ($d = 1120\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Equivalent Factored Moment ($M_{e1} = M_u + T_u '
              '\\frac{1 + D/b}{1.7}$):</strong> With $D/b = 1.71$, factor $\\frac{1 + 1.71}{1.7} = 1.60$:\n'
              '    $$M_{e1} = (1.5 \\times 302.4) + 1.60(1.5 \\times 23.0) = 453.6 + 55.2 = 508.8\\text{ '
              'kN}\\cdot\\text{m}$$\n'
              '    $$A_{st} = \\frac{508.8 \\times 10^6}{0.87 \\times 415 \\times 0.9 \\times 1120} = 1397\\text{ '
              'mm}^2 \\quad (\\text{min } 0.85/415 = 1605\\text{ mm}^2)$$\n'
              '    Provide <strong>6 nos. 25 mm dia bars</strong> ($2945\\text{ mm}^2$) at top over support and '
              '<strong>6 nos. 22 mm dia bars</strong> ($2280\\text{ mm}^2$) at bottom mid-span.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Equivalent Shear &amp; '
              'Torsion Stirrups:</strong><br>&bull; $V_e = V_u + 1.6 \\frac{T_u}{b} = 1.5(993.8) + 1.6 '
              '\\frac{34.5}{0.70} = 1569.6\\text{ kN} \\implies \\tau_{ve} = \\frac{1569.6 \\times 10^3}{700 \\times '
              '1120} = 2.00\\text{ N/mm}^2 < \\tau_{c,max} = 3.5\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Final '
              'Answer:</strong> Provide <strong>12 mm dia 4-legged closed stirrups @ 120 mm c/c</strong> + <strong>4 '
              'nos. 16 mm side-face bars</strong> throughout. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Curved beams supported on discrete columns '
              'always develop twisting moments peaking near $9.5^\\circ$ from each column, requiring closed '
              'stirrups.</div>',
  'topic': 'Bottom Circular Girder Design of Intze Tank',
  'topic_id': 'rcc_intze_bottom_circular_girder',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_silo_design_janssen',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Cylindrical Silo '
                        '2000 kN Wheat Design using Janssen Theory" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Cylindrical Silo — Janssen Stress Model & Wall/Conical '
                        'Hopper Reinforcement</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/conical_dome_eq_book.png" alt="Conical Shell Elemental Ring Equilibrium '
                        'Geometry" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
                        'Conical Shell Ring Equilibrium for Bottom Conical Hopper Tension</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Silo Geometry &amp; Stored Wheat Parameters:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Volume &amp; Dimensions:</strong> Capacity '
                        '$W = 2000\\text{ kN}$, Wheat $\\gamma = 8.5\\text{ kN/m}^3 \\implies V = \\frac{2000}{8.5} = '
                        '235.3\\text{ m}^3$.<br>&bull; Adopt internal diameter $D = 5.0\\text{ m}$ ($A = 19.63\\text{ '
                        'm}^2$, $R_h = \\frac{D}{4} = 1.25\\text{ m}$) and cylindrical height $H = '
                        '\\frac{235.3}{19.63} \\approx 12.0\\text{ m}$ ($H/D = 2.4$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Janssen Friction Parameters:</strong> '
                        '$\\phi = 28^\\circ \\implies K = \\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = 0.361$, '
                        "Wall friction $\\mu' = \\tan 18^\\circ = 0.325$.</li>\n"
                        '  <li><span class="sol-item-num">3.</span> <strong>Materials:</strong> M20 concrete '
                        '($\\sigma_{ct} = 1.2\\text{ N/mm}^2, m = 13$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ '
                        'N/mm}^2$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Janssen\'s Horizontal &amp; Vertical Pressures ($h = '
                        '12.0\\text{ m}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Exponent Factor:</strong>\n'
                        "    $$z = \\frac{\\mu' K h}{R_h} = \\frac{0.325 \\times 0.361 \\times 12.0}{1.25} = 1.126 "
                        '\\implies 1 - e^{-1.126} = 0.6757$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Horizontal &amp; Vertical '
                        'Pressures:</strong>\n'
                        "    $$p_h = \\frac{\\gamma R_h}{\\mu'}(1 - e^{-z}) = \\frac{8.5 \\times 1.25}{0.325} \\times "
                        '0.6757 = 22.09\\text{ kN/m}^2, \\quad p_v = \\frac{22.09}{0.361} = 61.19\\text{ kN/m}^2$$\n'
                        '    With dynamic emptying factor $1.35$: $p_{h, des} = 1.35 \\times 22.09 = 29.82\\text{ '
                        'kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Side Wall &amp; Conical Bottom Reinforcement '
                        'Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Cylindrical Side Wall ($t = 160\\text{ '
                        'mm}$):</strong><br>&bull; Max hoop tension $T = p_{h, des} \\frac{D}{2} = 29.82 \\times 2.5 = '
                        '74.55\\text{ kN/m} \\implies A_{st, hoop} = \\frac{74550}{130} = 573.5\\text{ '
                        'mm}^2/\\text{m}$.<br>&bull; Provide <strong>10 mm dia hoop rings @ 220 mm c/c</strong> on '
                        'both faces ($A_{st, prov} = 2 \\times 357 = 714\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = '
                        '0.44\\text{ N/mm}^2 < 1.2\\text{ N/mm}^2$ [Safe].<br>&bull; Vertical steel ($0.30\\%$ min) $= '
                        '480\\text{ mm}^2/\\text{m} \\implies$ <strong>10 mm @ 240 mm c/c</strong> both faces.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Conical Hopper '
                        'Bottom ($\\theta = 45^\\circ, t_c = 160\\text{ mm}$, Opening $0.5\\text{ '
                        'm}$):</strong><br>&bull; Weight carried by conical bottom: $W_b = p_v A + W_{cone\\_wheat} + '
                        'W_{self} = (61.19 \\times 19.63) + 165 + 75 = 1441\\text{ kN}$.<br>&bull; Meridional hanging '
                        'tension: $T_m = \\frac{1441}{\\pi \\times 5.0 \\times \\sin 45^\\circ} = 129.7\\text{ kN/m} '
                        '\\implies A_{st, m} = \\frac{129700}{130} = 998\\text{ mm}^2/\\text{m}$.<br>&bull; '
                        '<strong>Final Answer:</strong> Wall <strong>$160\\text{ mm}$</strong> with <strong>10 mm @ '
                        '220 mm c/c</strong> hoops; Conical bottom <strong>$160\\text{ mm}$</strong> with <strong>12 '
                        'mm @ 110 mm c/c</strong> sloping bars ($1028\\text{ mm}^2/\\text{m}$) and <strong>12 mm @ 150 '
                        'mm c/c</strong> hoop rings. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> At $12\\text{ m}$ depth, wall '
                        'friction supports over $40\\%$ of wheat weight, reducing bottom pressure $p_v$ from $\\gamma '
                        'H = 102\\text{ kN/m}^2$ down to $61.2\\text{ kN/m}^2$.</div>',
  'id': 'rcc_2022_q3_d',
  'is_or': False,
  'marks': 8,
  'obe': {'bl': 'BL4', 'co': 'CO3', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.3 (d)',
  'qno': 'Q.3 (d)',
  'question': "Design the side walls and conical bottom of a Silo using Janssen's theory to store 2000 kN of wheat. "
              'Use M-20 grade of concrete & Fe 415 grade of steel. Sketch the details of reinforcement.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/silo_janssen_rf.svg" alt="Cylindrical Silo 2000 kN '
              'Wheat Design using Janssen Theory" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Cylindrical Silo — Janssen Stress Model & Wall/Conical Hopper '
              'Reinforcement</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/conical_dome_eq_book.png" alt="Conical Shell Elemental Ring Equilibrium Geometry" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Conical Shell Ring '
              'Equilibrium for Bottom Conical Hopper Tension</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Silo Geometry &amp; Stored Wheat Parameters:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Volume &amp; Dimensions:</strong> Capacity $W = '
              '2000\\text{ kN}$, Wheat $\\gamma = 8.5\\text{ kN/m}^3 \\implies V = \\frac{2000}{8.5} = 235.3\\text{ '
              'm}^3$.<br>&bull; Adopt internal diameter $D = 5.0\\text{ m}$ ($A = 19.63\\text{ m}^2$, $R_h = '
              '\\frac{D}{4} = 1.25\\text{ m}$) and cylindrical height $H = \\frac{235.3}{19.63} \\approx 12.0\\text{ '
              'm}$ ($H/D = 2.4$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Janssen Friction Parameters:</strong> $\\phi = '
              "28^\\circ \\implies K = \\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = 0.361$, Wall friction $\\mu' "
              '= \\tan 18^\\circ = 0.325$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Materials:</strong> M20 concrete ($\\sigma_{ct} = '
              '1.2\\text{ N/mm}^2, m = 13$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Janssen\'s Horizontal &amp; Vertical Pressures ($h = 12.0\\text{ '
              'm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Exponent Factor:</strong>\n'
              "    $$z = \\frac{\\mu' K h}{R_h} = \\frac{0.325 \\times 0.361 \\times 12.0}{1.25} = 1.126 \\implies 1 - "
              'e^{-1.126} = 0.6757$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Horizontal &amp; Vertical Pressures:</strong>\n'
              "    $$p_h = \\frac{\\gamma R_h}{\\mu'}(1 - e^{-z}) = \\frac{8.5 \\times 1.25}{0.325} \\times 0.6757 = "
              '22.09\\text{ kN/m}^2, \\quad p_v = \\frac{22.09}{0.361} = 61.19\\text{ kN/m}^2$$\n'
              '    With dynamic emptying factor $1.35$: $p_{h, des} = 1.35 \\times 22.09 = 29.82\\text{ '
              'kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Side Wall &amp; Conical Bottom Reinforcement Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Cylindrical Side Wall ($t = 160\\text{ '
              'mm}$):</strong><br>&bull; Max hoop tension $T = p_{h, des} \\frac{D}{2} = 29.82 \\times 2.5 = '
              '74.55\\text{ kN/m} \\implies A_{st, hoop} = \\frac{74550}{130} = 573.5\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; Provide <strong>10 mm dia hoop rings @ 220 mm c/c</strong> on both faces '
              '($A_{st, prov} = 2 \\times 357 = 714\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = 0.44\\text{ N/mm}^2 < '
              '1.2\\text{ N/mm}^2$ [Safe].<br>&bull; Vertical steel ($0.30\\%$ min) $= 480\\text{ mm}^2/\\text{m} '
              '\\implies$ <strong>10 mm @ 240 mm c/c</strong> both faces.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Conical Hopper Bottom '
              '($\\theta = 45^\\circ, t_c = 160\\text{ mm}$, Opening $0.5\\text{ m}$):</strong><br>&bull; Weight '
              'carried by conical bottom: $W_b = p_v A + W_{cone\\_wheat} + W_{self} = (61.19 \\times 19.63) + 165 + '
              '75 = 1441\\text{ kN}$.<br>&bull; Meridional hanging tension: $T_m = \\frac{1441}{\\pi \\times 5.0 '
              '\\times \\sin 45^\\circ} = 129.7\\text{ kN/m} \\implies A_{st, m} = \\frac{129700}{130} = 998\\text{ '
              'mm}^2/\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Wall <strong>$160\\text{ mm}$</strong> with '
              '<strong>10 mm @ 220 mm c/c</strong> hoops; Conical bottom <strong>$160\\text{ mm}$</strong> with '
              '<strong>12 mm @ 110 mm c/c</strong> sloping bars ($1028\\text{ mm}^2/\\text{m}$) and <strong>12 mm @ '
              '150 mm c/c</strong> hoop rings. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> At $12\\text{ m}$ depth, wall friction '
              'supports over $40\\%$ of wheat weight, reducing bottom pressure $p_v$ from $\\gamma H = 102\\text{ '
              'kN/m}^2$ down to $61.2\\text{ kN/m}^2$.</div>',
  'topic': 'Silo Walls & Conical Bottom Design (2000 kN Wheat)',
  'topic_id': 'rcc_silo_design_janssen',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2022},
 {'bl': 'BL3',
  'cluster_id': 'rcc_grid_analysis_rankine_grashoff',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" '
                        'alt="Rankine-Grashoff Moment and Shear Derivation" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Grid Floor Intersecting Rib Geometry & Deflection '
                        'Compatibility</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Deflection Compatibility &amp; Load Division:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Grid Configuration:</strong> Rectangular '
                        'grid $L_x \\times L_y$ with uniform rib spacings $s_x, s_y$ carrying UDL $q = q_x + '
                        'q_y$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Central Intersection Compatibility '
                        '($\\delta_x = \\delta_y$):</strong>\n'
                        '    $$\\delta_x = \\frac{5 (q_x s_y) L_x^4}{384 E I_x} = \\delta_y = \\frac{5 (q_y s_x) '
                        'L_y^4}{384 E I_y}$$\n'
                        '    For identical rib sections ($I_x = I_y$) and equal spacing ($s_x = s_y$): $q_x L_x^4 = '
                        'q_y L_y^4$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Solved Load Fractions ($q_x + q_y = '
                        'q$):</strong>\n'
                        '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 '
                        '+ L_y^4}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Expressions for Maximum Moments &amp; Shears:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Line Loads on Central Ribs:</strong> $w_x '
                        '= q_x s_y$ and $w_y = q_y s_x$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximum Bending Moments ($w L^2 / '
                        '8$):</strong>\n'
                        '    $$M_{x, max} = \\frac{q s_y L_x^2}{8}\\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right), \\quad '
                        'M_{y, max} = \\frac{q s_x L_y^2}{8}\\left(\\frac{L_x^4}{L_x^4 + L_y^4}\\right)$$</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Maximum End Shear '
                        'Forces ($w L / 2$):</strong>\n'
                        '    $$V_{x, max} = \\frac{q s_y L_x}{2}\\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right), \\quad '
                        'V_{y, max} = \\frac{q s_x L_y}{2}\\left(\\frac{L_x^4}{L_x^4 + L_y^4}\\right) \\quad '
                        '\\text{[Hence Derived]}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Inverse fourth-power scaling '
                        'concentrates stiffness demand onto the shorter-span ribs.</div>',
  'id': 'rcc_2022_q4_a',
  'is_or': False,
  'marks': 4,
  'obe': {'bl': 'BL3', 'co': 'CO4', 'pi': '1.3.1'},
  'pi': '1.3.1',
  'q_no': 'Q.4 (a)',
  'qno': 'Q.4 (a)',
  'question': 'Derive the expression for Moments & Shear of Grid Slab using Rankine Grashoff theory?',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Rankine-Grashoff Moment '
              'and Shear Derivation" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Grid Floor Intersecting Rib Geometry & Deflection '
              'Compatibility</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Deflection Compatibility &amp; Load Division:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Grid Configuration:</strong> Rectangular grid $L_x '
              '\\times L_y$ with uniform rib spacings $s_x, s_y$ carrying UDL $q = q_x + q_y$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Central Intersection Compatibility ($\\delta_x = '
              '\\delta_y$):</strong>\n'
              '    $$\\delta_x = \\frac{5 (q_x s_y) L_x^4}{384 E I_x} = \\delta_y = \\frac{5 (q_y s_x) L_y^4}{384 E '
              'I_y}$$\n'
              '    For identical rib sections ($I_x = I_y$) and equal spacing ($s_x = s_y$): $q_x L_x^4 = q_y '
              'L_y^4$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Solved Load Fractions ($q_x + q_y = q$):</strong>\n'
              '    $$q_x = q \\cdot \\frac{L_y^4}{L_x^4 + L_y^4}, \\quad q_y = q \\cdot \\frac{L_x^4}{L_x^4 + '
              'L_y^4}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Expressions for Maximum Moments &amp; Shears:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Line Loads on Central Ribs:</strong> $w_x = q_x s_y$ '
              'and $w_y = q_y s_x$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Maximum Bending Moments ($w L^2 / 8$):</strong>\n'
              '    $$M_{x, max} = \\frac{q s_y L_x^2}{8}\\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right), \\quad M_{y, max} '
              '= \\frac{q s_x L_y^2}{8}\\left(\\frac{L_x^4}{L_x^4 + L_y^4}\\right)$$</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Maximum End Shear Forces ($w '
              'L / 2$):</strong>\n'
              '    $$V_{x, max} = \\frac{q s_y L_x}{2}\\left(\\frac{L_y^4}{L_x^4 + L_y^4}\\right), \\quad V_{y, max} = '
              '\\frac{q s_x L_y}{2}\\left(\\frac{L_x^4}{L_x^4 + L_y^4}\\right) \\quad \\text{[Hence Derived]}$$</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Inverse fourth-power scaling concentrates '
              'stiffness demand onto the shorter-span ribs.</div>',
  'topic': 'Rankine-Grashoff Moments & Shear Derivation for Grid Slabs',
  'topic_id': 'rcc_grid_analysis_rankine_grashoff',
  'type': 'Derivation',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_grid_floor_design',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Banquet Hall '
                        '16 m x 20 m RC Grid Roof Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: 16 m x 20 m Banquet Hall Grid Roof — Rib Grid Plan & '
                        'T-Beam R/F Section</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Roof Geometry &amp; Factored Design Load (M20, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_x = 16.0\\text{ '
                        'm}$, $L_y = 20.0\\text{ m}$, Rib spacing $s = 2.0\\text{ m}$ c/c.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s '
                        '= 100\\text{ mm}$; Rib web $b_w = 250\\text{ mm}$, Depth $D = 900\\text{ mm}$ ($d = '
                        '840\\text{ mm}$, $L_x/d = 19.0 < 20$ [OK]).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab $2.50\\text{ '
                        'kN/m}^2$; Ribs $(0.90 - 0.10) \\times 0.25 \\times 25 \\times \\frac{2+2}{4} = 5.00\\text{ '
                        'kN/m}^2$; Roof finish $1.50\\text{ kN/m}^2$; Live $1.50\\text{ kN/m}^2 \\implies q_u = 1.5 '
                        '\\times 10.50 = 15.75\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Load Partition &amp; Maximum Rib Actions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Rankine-Grashoff Sharing:</strong> $q_{ux} '
                        '= 15.75 \\times \\frac{20^4}{16^4 + 20^4} = 15.75 \\times 0.7094 = 11.17\\text{ kN/m}^2$, '
                        '$q_{uy} = 4.58\\text{ kN/m}^2$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Short-Span Rib ($w_{ux} = 22.34\\text{ '
                        'kN/m}, L_x = 16\\text{ m}$):</strong> $M_{ux} = \\frac{22.34 \\times 16^2}{8} = 714.88\\text{ '
                        'kN}\\cdot\\text{m}$, $V_{ux} = \\frac{22.34 \\times 16}{2} = 178.72\\text{ kN}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Long-Span Rib ($w_{uy} = 9.16\\text{ '
                        'kN/m}, L_y = 20\\text{ m}$):</strong> $M_{uy} = \\frac{9.16 \\times 20^2}{8} = 458.0\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Rib &amp; Topping Slab Reinforcement ($b_f = 2000\\text{ '
                        'mm}, d = 840\\text{ mm}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Short-Span Rib Steel ($x_u < D_f = '
                        '100\\text{ mm}$):</strong>\n'
                        '    $$A_{st, x} = \\frac{0.5 \\times 20}{415}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 714.88 '
                        '\\times 10^6}{20 \\times 2000 \\times 840^2}}\\right] \\times 2000 \\times 840 = 2497\\text{ '
                        'mm}^2$$\n'
                        '    Provide <strong>6 nos. 25 mm dia bars</strong> ($2945\\text{ mm}^2$) in 2 layers '
                        '($d_{act} = 830\\text{ mm}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Long-Span Rib, '
                        'Shear &amp; Slab Summary:</strong> Long rib $A_{st, y} = 1564\\text{ mm}^2 \\implies$ '
                        '<strong>4 nos. 25 mm bars</strong> ($1963\\text{ mm}^2$). $\\tau_v = \\frac{178720}{250 '
                        '\\times 830} = 0.86\\text{ N/mm}^2 > \\tau_c = 0.68\\text{ N/mm}^2$.<br>&bull; <strong>Final '
                        'Answer:</strong> Ribs <strong>$250 \\times 900\\text{ mm}$</strong> with <strong>6 nos. 25 '
                        'mm</strong> (short), <strong>4 nos. 25 mm</strong> (long), and <strong>10 mm 2-legged '
                        'stirrups @ 200 mm c/c</strong>; Topping slab <strong>$100\\text{ mm}$</strong> with <strong>8 '
                        'mm @ 150 mm c/c</strong> two-way mesh. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Coffered grid roofs span '
                        'column-free $16\\text{ m} \\times 20\\text{ m}$ banquet halls with central deflection well '
                        'below $L/350 = 45.7\\text{ mm}$.</div>',
  'id': 'rcc_2022_q4_b',
  'is_or': False,
  'marks': 10,
  'obe': {'bl': 'BL4', 'co': 'CO4', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.4 (b)',
  'qno': 'Q.4 (b)',
  'question': 'Design a reinforced concrete grid for the roof of a banquet hall of size 16 m * 20 m. The ribs are '
              'spaced at 2 m intervals in both the directions. The live load on roof is 1.5 kN/m². The construction '
              'materials used are M-20 grade of concrete & HYSD grade of steel. Design suitable reinforcements in the '
              'grid beams and slab. Sketch the details of reinforcements?',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Banquet Hall 16 m x 20 '
              'm RC Grid Roof Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: 16 m x 20 m Banquet Hall Grid Roof — Rib Grid Plan & T-Beam R/F '
              'Section</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Roof Geometry &amp; Factored Design Load (M20, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_x = 16.0\\text{ m}$, $L_y = '
              '20.0\\text{ m}$, Rib spacing $s = 2.0\\text{ m}$ c/c.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Trial Section:</strong> Topping slab $t_s = '
              '100\\text{ mm}$; Rib web $b_w = 250\\text{ mm}$, Depth $D = 900\\text{ mm}$ ($d = 840\\text{ mm}$, '
              '$L_x/d = 19.0 < 20$ [OK]).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab $2.50\\text{ kN/m}^2$; Ribs '
              '$(0.90 - 0.10) \\times 0.25 \\times 25 \\times \\frac{2+2}{4} = 5.00\\text{ kN/m}^2$; Roof finish '
              '$1.50\\text{ kN/m}^2$; Live $1.50\\text{ kN/m}^2 \\implies q_u = 1.5 \\times 10.50 = 15.75\\text{ '
              'kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Load Partition &amp; Maximum Rib Actions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Rankine-Grashoff Sharing:</strong> $q_{ux} = 15.75 '
              '\\times \\frac{20^4}{16^4 + 20^4} = 15.75 \\times 0.7094 = 11.17\\text{ kN/m}^2$, $q_{uy} = 4.58\\text{ '
              'kN/m}^2$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Short-Span Rib ($w_{ux} = 22.34\\text{ kN/m}, L_x = '
              '16\\text{ m}$):</strong> $M_{ux} = \\frac{22.34 \\times 16^2}{8} = 714.88\\text{ kN}\\cdot\\text{m}$, '
              '$V_{ux} = \\frac{22.34 \\times 16}{2} = 178.72\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Long-Span Rib ($w_{uy} = 9.16\\text{ kN/m}, L_y = '
              '20\\text{ m}$):</strong> $M_{uy} = \\frac{9.16 \\times 20^2}{8} = 458.0\\text{ '
              'kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Rib &amp; Topping Slab Reinforcement ($b_f = 2000\\text{ mm}, d = '
              '840\\text{ mm}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Short-Span Rib Steel ($x_u < D_f = 100\\text{ '
              'mm}$):</strong>\n'
              '    $$A_{st, x} = \\frac{0.5 \\times 20}{415}\\left[1 - \\sqrt{1 - \\frac{4.6 \\times 714.88 \\times '
              '10^6}{20 \\times 2000 \\times 840^2}}\\right] \\times 2000 \\times 840 = 2497\\text{ mm}^2$$\n'
              '    Provide <strong>6 nos. 25 mm dia bars</strong> ($2945\\text{ mm}^2$) in 2 layers ($d_{act} = '
              '830\\text{ mm}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Long-Span Rib, Shear &amp; '
              'Slab Summary:</strong> Long rib $A_{st, y} = 1564\\text{ mm}^2 \\implies$ <strong>4 nos. 25 mm '
              'bars</strong> ($1963\\text{ mm}^2$). $\\tau_v = \\frac{178720}{250 \\times 830} = 0.86\\text{ N/mm}^2 > '
              '\\tau_c = 0.68\\text{ N/mm}^2$.<br>&bull; <strong>Final Answer:</strong> Ribs <strong>$250 \\times '
              '900\\text{ mm}$</strong> with <strong>6 nos. 25 mm</strong> (short), <strong>4 nos. 25 mm</strong> '
              '(long), and <strong>10 mm 2-legged stirrups @ 200 mm c/c</strong>; Topping slab <strong>$100\\text{ '
              'mm}$</strong> with <strong>8 mm @ 150 mm c/c</strong> two-way mesh. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Coffered grid roofs span column-free '
              '$16\\text{ m} \\times 20\\text{ m}$ banquet halls with central deflection well below $L/350 = '
              '45.7\\text{ mm}$.</div>',
  'topic': 'Banquet Hall RC Grid Roof Design (16m x 20m)',
  'topic_id': 'rcc_grid_floor_design',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2022},
 {'bl': 'BL4',
  'cluster_id': 'rcc_flat_slab_interior_design',
  'co': 'CO5',
  'exam_session': 'Nov.-Dec. 2022',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Exterior and Interior Panel 7.2 m x 6.4 m Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Exterior & Interior Panel Moment Distribution & '
                        'Reinforcement Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips and Punching Shear Planes" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Strip '
                        'Widths & Critical Punching Shear Perimeters</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Panel Proportions &amp; Factored Load (M20, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_1 = 7.2\\text{ '
                        'm}$, $L_2 = 6.4\\text{ m}$, $D_{col} = 450\\text{ mm}$, $D_c = 0.25 L_1 = 1.80\\text{ m}$. '
                        'Drop $2.6\\text{ m} \\times 2.4\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge '
                        '\\frac{7200}{32} = 225\\text{ mm} \\implies$ Adopt <strong>$t_s = 230\\text{ mm}$</strong> '
                        '($d = 200\\text{ mm}$); Drop <strong>$D_{drop} = 310\\text{ mm}$</strong> ($d_{drop} = '
                        '275\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab ($5.75$) + Drop avg '
                        '($0.27$) + Finish ($1.00$) + LL ($4.00$) $= 11.02\\text{ kN/m}^2 \\implies w_u = 1.5 \\times '
                        '11.02 = 16.53\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Static Moment $M_0$ &amp; Interior / Exterior '
                        'Apportionment:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Clear Span &amp; $M_0$:</strong> $L_n = '
                        '7.2 - 1.8 = 5.4\\text{ m}$, $W = 16.53 \\times 6.4 \\times 5.4 = 571.28\\text{ kN} \\implies '
                        'M_0 = \\frac{571.28 \\times 5.4}{8} = 385.61\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Interior Panel:</strong> $M_{u,-} = 0.65 '
                        'M_0 = 250.65\\text{ kN}\\cdot\\text{m}$, $M_{u,+} = 0.35 M_0 = 134.96\\text{ '
                        'kN}\\cdot\\text{m}$.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Exterior Panel Stiffness Ratio Check '
                        '($\\alpha_c$):</strong><br>&bull; Equivalent square column side ($D = 450\\text{ mm}$): $D_1 '
                        '= \\sqrt{\\frac{\\pi}{4}(450^2)} = 398.8\\text{ mm}$, $I_c = \\frac{398.8^4}{12} = 2.11 '
                        '\\times 10^9\\text{ mm}^4$.<br>&bull; With upper + lower columns ($l_c = 3.35\\text{ m}$) and '
                        'slab inertia $I_s = \\frac{6400 \\times 230^3}{12} = 6.49 \\times 10^9\\text{ mm}^4$: '
                        '$\\alpha_c = \\frac{\\Sigma K_c}{\\Sigma K_s} = \\frac{2(2.11/3.35)}{6.49/7.2} = 1.40 > '
                        '\\alpha_{c, min}$.<br>&bull; Exterior Panel Moments: $M_{int,-} = 0.70 M_0 = 269.93\\text{ '
                        'kN}\\cdot\\text{m}$, $M_{pos} = 0.52 M_0 = 200.52\\text{ kN}\\cdot\\text{m}$, $M_{ext,-} = '
                        '0.26 M_0 = 100.26\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Strip Steel &amp; Punching Shear Verification:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Strip Reinforcement ($3.2\\text{ m}$ width '
                        'each, Fe 415):</strong><br>&bull; CS Interior Neg ($75\\% \\times 269.93 = 202.4\\text{ '
                        'kN}\\cdot\\text{m}, d = 275$): $A_{st} = 2167\\text{ mm}^2$ ($677\\text{ mm}^2/\\text{m}$) '
                        '$\\implies$ <strong>16 mm @ 260 mm c/c</strong> or <strong>12 mm @ 160 mm c/c</strong> '
                        '($707\\text{ mm}^2/\\text{m}$).<br>&bull; CS Exterior Neg ($100\\% = 100.3\\text{ '
                        'kN}\\cdot\\text{m}, d = 275$): $A_{st} = 1037\\text{ mm}^2$ ($324\\text{ mm}^2/\\text{m} < '
                        '372\\text{ min}$) $\\implies$ <strong>12 mm @ 250 mm c/c</strong> ($452\\text{ '
                        'mm}^2/\\text{m}$).<br>&bull; CS Exterior Pos ($60\\% \\times 200.5 = 120.3\\text{ '
                        'kN}\\cdot\\text{m}, d = 200$): $A_{st} = 1791\\text{ mm}^2$ ($560\\text{ mm}^2/\\text{m}$) '
                        '$\\implies$ <strong>12 mm @ 190 mm c/c</strong> ($595\\text{ mm}^2/\\text{m}$).<br>&bull; '
                        'Middle Strip (Top &amp; Bottom): <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear '
                        'Check ($\\tau_c = 1.118\\text{ N/mm}^2$):</strong> $b_0 = \\pi(1800 + 275) = 6519\\text{ '
                        'mm}$, $V_u = 16.53(46.08 - 3.38) = 705.8\\text{ kN} \\implies \\tau_v = \\frac{705800}{6519 '
                        '\\times 275} = 0.394\\text{ N/mm}^2 < 1.118\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Final '
                        'Answer:</strong> Slab <strong>$230\\text{ mm}$</strong>, Drop <strong>$310\\text{ '
                        'mm}$</strong>; CS Int. Neg <strong>12 mm @ 160 mm c/c</strong>, CS Pos <strong>12 mm @ 190 mm '
                        'c/c</strong>, MS <strong>10 mm @ 200 mm c/c</strong>. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Exterior panel positive moments '
                        '($0.52 M_0$) are ~49% higher than interior panel positive moments ($0.35 M_0$) due to lower '
                        'outer-edge rotational restraint.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Exterior and '
              'Interior Panel 7.2 m x 6.4 m Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Exterior & Interior Panel Moment Distribution & Reinforcement '
              'Detailing</span></div><div class="sol-diagram-box"><img src="/images/rcc/flat_slab_strips_shear.svg" '
              'alt="Flat Slab Strips and Punching Shear Planes" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Strip Widths & Critical Punching Shear Perimeters</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Panel Proportions &amp; Factored Load (M20, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $L_1 = 7.2\\text{ m}$, $L_2 = '
              '6.4\\text{ m}$, $D_{col} = 450\\text{ mm}$, $D_c = 0.25 L_1 = 1.80\\text{ m}$. Drop $2.6\\text{ m} '
              '\\times 2.4\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Thickness:</strong> $t_s \\ge \\frac{7200}{32} = '
              '225\\text{ mm} \\implies$ Adopt <strong>$t_s = 230\\text{ mm}$</strong> ($d = 200\\text{ mm}$); Drop '
              '<strong>$D_{drop} = 310\\text{ mm}$</strong> ($d_{drop} = 275\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Loads:</strong> Slab ($5.75$) + Drop avg ($0.27$) + '
              'Finish ($1.00$) + LL ($4.00$) $= 11.02\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 11.02 = 16.53\\text{ '
              'kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Static Moment $M_0$ &amp; Interior / Exterior '
              'Apportionment:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Clear Span &amp; $M_0$:</strong> $L_n = 7.2 - 1.8 = '
              '5.4\\text{ m}$, $W = 16.53 \\times 6.4 \\times 5.4 = 571.28\\text{ kN} \\implies M_0 = \\frac{571.28 '
              '\\times 5.4}{8} = 385.61\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Interior Panel:</strong> $M_{u,-} = 0.65 M_0 = '
              '250.65\\text{ kN}\\cdot\\text{m}$, $M_{u,+} = 0.35 M_0 = 134.96\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Exterior Panel Stiffness Ratio Check '
              '($\\alpha_c$):</strong><br>&bull; Equivalent square column side ($D = 450\\text{ mm}$): $D_1 = '
              '\\sqrt{\\frac{\\pi}{4}(450^2)} = 398.8\\text{ mm}$, $I_c = \\frac{398.8^4}{12} = 2.11 \\times '
              '10^9\\text{ mm}^4$.<br>&bull; With upper + lower columns ($l_c = 3.35\\text{ m}$) and slab inertia $I_s '
              '= \\frac{6400 \\times 230^3}{12} = 6.49 \\times 10^9\\text{ mm}^4$: $\\alpha_c = \\frac{\\Sigma '
              'K_c}{\\Sigma K_s} = \\frac{2(2.11/3.35)}{6.49/7.2} = 1.40 > \\alpha_{c, min}$.<br>&bull; Exterior Panel '
              'Moments: $M_{int,-} = 0.70 M_0 = 269.93\\text{ kN}\\cdot\\text{m}$, $M_{pos} = 0.52 M_0 = 200.52\\text{ '
              'kN}\\cdot\\text{m}$, $M_{ext,-} = 0.26 M_0 = 100.26\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Strip Steel &amp; Punching Shear Verification:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Strip Reinforcement ($3.2\\text{ m}$ width each, Fe '
              '415):</strong><br>&bull; CS Interior Neg ($75\\% \\times 269.93 = 202.4\\text{ kN}\\cdot\\text{m}, d = '
              '275$): $A_{st} = 2167\\text{ mm}^2$ ($677\\text{ mm}^2/\\text{m}$) $\\implies$ <strong>16 mm @ 260 mm '
              'c/c</strong> or <strong>12 mm @ 160 mm c/c</strong> ($707\\text{ mm}^2/\\text{m}$).<br>&bull; CS '
              'Exterior Neg ($100\\% = 100.3\\text{ kN}\\cdot\\text{m}, d = 275$): $A_{st} = 1037\\text{ mm}^2$ '
              '($324\\text{ mm}^2/\\text{m} < 372\\text{ min}$) $\\implies$ <strong>12 mm @ 250 mm c/c</strong> '
              '($452\\text{ mm}^2/\\text{m}$).<br>&bull; CS Exterior Pos ($60\\% \\times 200.5 = 120.3\\text{ '
              'kN}\\cdot\\text{m}, d = 200$): $A_{st} = 1791\\text{ mm}^2$ ($560\\text{ mm}^2/\\text{m}$) $\\implies$ '
              '<strong>12 mm @ 190 mm c/c</strong> ($595\\text{ mm}^2/\\text{m}$).<br>&bull; Middle Strip (Top &amp; '
              'Bottom): <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Punching Shear Check '
              '($\\tau_c = 1.118\\text{ N/mm}^2$):</strong> $b_0 = \\pi(1800 + 275) = 6519\\text{ mm}$, $V_u = '
              '16.53(46.08 - 3.38) = 705.8\\text{ kN} \\implies \\tau_v = \\frac{705800}{6519 \\times 275} = '
              '0.394\\text{ N/mm}^2 < 1.118\\text{ N/mm}^2$ [Safe].<br>&bull; <strong>Final Answer:</strong> Slab '
              '<strong>$230\\text{ mm}$</strong>, Drop <strong>$310\\text{ mm}$</strong>; CS Int. Neg <strong>12 mm @ '
              '160 mm c/c</strong>, CS Pos <strong>12 mm @ 190 mm c/c</strong>, MS <strong>10 mm @ 200 mm '
              'c/c</strong>. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Exterior panel positive moments ($0.52 '
              'M_0$) are ~49% higher than interior panel positive moments ($0.35 M_0$) due to lower outer-edge '
              'rotational restraint.</div>',
  'topic': 'Flat Slab Exterior & Interior Panel Design (7.2m x 6.4m)',
  'topic_id': 'rcc_flat_slab_interior_design',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2022},
 {'bl': 'BL3',
  'cluster_id': 'rcc_intze_tank_superstructure',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze '
                        'Overhead Water Tank 11 m x 5 m Superstructure Design" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Intze Overhead Water Tank — Superstructure '
                        'Components & Thrust Equilibrium</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section '
                        'Structural Reinforcement" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Vertical Half-Section Structural Reinforcement '
                        'Details</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Materials:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $D = 11.0\\text{ m}$ '
                        '($R_1 = 5.5\\text{ m}$), $H = 5.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Upper dome $h_1 = '
                        '2.0\\text{ m} \\implies R_{top} = 8.56\\text{ m}$ ($\\theta_1 = 40.0^\\circ$). Conical dome '
                        '$D = 11\\text{ m}$ to $D_0 = 7.0\\text{ m}$, $H_c = 2.0\\text{ m} \\implies \\alpha = '
                        '45^\\circ$. Lower dome $h_2 = 1.6\\text{ m} \\implies R_{bot} = 4.63\\text{ m}$ ($\\theta_2 = '
                        '49.13^\\circ$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{ct} = 1.3\\text{ N/mm}^2, \\sigma_{cbc} = 8.5\\text{ N/mm}^2$) and Fe 415 steel '
                        '($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Component-by-Component Structural Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Upper Dome ($t_1 = 100\\text{ '
                        'mm}$):</strong> $w = 4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 8.56}{1 + \\cos '
                        '40^\\circ} = 19.39\\text{ kN/m}$ ($\\sigma = 0.194\\text{ N/mm}^2$ [Safe]). Provide <strong>8 '
                        'mm @ 180 mm c/c</strong> mesh.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times '
                        '350\\text{ mm}$):</strong> $T = 19.39 \\cos 40^\\circ \\times 5.5 = 81.7\\text{ kN} \\implies '
                        'A_{st} = 628\\text{ mm}^2 \\implies$ Provide <strong>4 nos. 16 mm dia bars</strong> '
                        '($804\\text{ mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 5.0\\text{ m}, t = '
                        '200\\text{ mm}$):</strong> $T_{max} = 10 \\times 5.0 \\times 5.5 = 275.0\\text{ kN/m} '
                        '\\implies A_{st} = 2115\\text{ mm}^2/\\text{m}$. Provide <strong>16 mm hoops @ 180 mm '
                        'c/c</strong> both faces ($2234\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = 1.237\\text{ N/mm}^2 '
                        '< 1.3\\text{ N/mm}^2$ [Safe].</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}$) '
                        '&amp; Lower Dome ($t_b = 160\\text{ mm}$):</strong><br>&bull; Cone total load $W_{cone} = '
                        '5423.8\\text{ kN} \\implies V_1 = 246.6\\text{ kN/m}, H_{in} = 246.6\\text{ kN/m}$. Provide '
                        '<strong>16 mm hoops @ 140 mm c/c</strong> + <strong>12 mm @ 150 mm c/c</strong> along '
                        'slope.<br>&bull; Lower dome load $W_{dome} = 2550.8\\text{ kN} \\implies V_2 = 116.0\\text{ '
                        'kN/m}, H_{out} = 100.4\\text{ kN/m}$. Provide <strong>10 mm @ 150 mm c/c</strong> both '
                        'ways.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Bottom Ring Girder '
                        '($B_3$ at $D_0 = 7.0\\text{ m}$):</strong> $H_{net} = 246.6 - 100.4 = 146.2\\text{ kN/m} '
                        '\\implies C_{hoop} = 511.7\\text{ kN}$.<br>&bull; <strong>Final Answer:</strong> Girder size '
                        '<strong>$500\\text{ mm} \\times 900\\text{ mm}$</strong> with <strong>8 nos. 25 mm dia '
                        'bars</strong>, 4 nos. 16 mm side-face bars, and 10 mm 4-legged stirrups @ 150 mm c/c. '
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> This $11\\text{ m} \\times '
                        '5\\text{ m}$ Intze tank configuration is the standard recurring superstructure geometry '
                        'across examinations.</div>',
  'id': 'rcc_2019_q1_main',
  'is_or': False,
  'marks': 34,
  'obe': {'bl': 'BL3', 'co': 'CO2', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.1',
  'qno': 'Q.1',
  'question': 'Design the superstructure of Intze water tank with cylindrical walls of 11 m diameter and 5 m height. '
              'The rise of upper and lower domes is 2 m and 1.6 m respectively. The vertical height of conical dome is '
              '2 m and diameter of ring beam at junction of conical dome and bottom spherical dome is 7m.',
  'rep_count': '5x',
  'rep_frequency': '5 of 5 Papers',
  'repeat_multiplier': '5x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/intze_tank_cross_section.svg" alt="Intze Overhead '
              'Water Tank 11 m x 5 m Superstructure Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Intze Overhead Water Tank — Superstructure Components & Thrust '
              'Equilibrium</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/intze_vertical_section_book.png" alt="Intze Tank Vertical Section Structural '
              'Reinforcement" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Vertical Half-Section Structural Reinforcement Details</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometric Proportions &amp; Materials:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> $D = 11.0\\text{ m}$ ($R_1 = '
              '5.5\\text{ m}$), $H = 5.0\\text{ m}$ ($+0.3\\text{ m}$ FB). Upper dome $h_1 = 2.0\\text{ m} \\implies '
              'R_{top} = 8.56\\text{ m}$ ($\\theta_1 = 40.0^\\circ$). Conical dome $D = 11\\text{ m}$ to $D_0 = '
              '7.0\\text{ m}$, $H_c = 2.0\\text{ m} \\implies \\alpha = 45^\\circ$. Lower dome $h_2 = 1.6\\text{ m} '
              '\\implies R_{bot} = 4.63\\text{ m}$ ($\\theta_2 = 49.13^\\circ$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{ct} = '
              '1.3\\text{ N/mm}^2, \\sigma_{cbc} = 8.5\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ '
              'N/mm}^2$).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Component-by-Component Structural Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Upper Dome ($t_1 = 100\\text{ mm}$):</strong> $w = '
              '4.0\\text{ kN/m}^2 \\implies T_1 = \\frac{4.0 \\times 8.56}{1 + \\cos 40^\\circ} = 19.39\\text{ kN/m}$ '
              '($\\sigma = 0.194\\text{ N/mm}^2$ [Safe]). Provide <strong>8 mm @ 180 mm c/c</strong> mesh.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Top Ring Beam ($B_1$, $300 \\times 350\\text{ '
              'mm}$):</strong> $T = 19.39 \\cos 40^\\circ \\times 5.5 = 81.7\\text{ kN} \\implies A_{st} = 628\\text{ '
              'mm}^2 \\implies$ Provide <strong>4 nos. 16 mm dia bars</strong> ($804\\text{ mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Cylindrical Wall ($H = 5.0\\text{ m}, t = 200\\text{ '
              'mm}$):</strong> $T_{max} = 10 \\times 5.0 \\times 5.5 = 275.0\\text{ kN/m} \\implies A_{st} = '
              '2115\\text{ mm}^2/\\text{m}$. Provide <strong>16 mm hoops @ 180 mm c/c</strong> both faces '
              '($2234\\text{ mm}^2/\\text{m}$); $\\sigma_{ct} = 1.237\\text{ N/mm}^2 < 1.3\\text{ N/mm}^2$ '
              '[Safe].</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Conical Dome ($t_c = 250\\text{ mm}$) &amp; Lower '
              'Dome ($t_b = 160\\text{ mm}$):</strong><br>&bull; Cone total load $W_{cone} = 5423.8\\text{ kN} '
              '\\implies V_1 = 246.6\\text{ kN/m}, H_{in} = 246.6\\text{ kN/m}$. Provide <strong>16 mm hoops @ 140 mm '
              'c/c</strong> + <strong>12 mm @ 150 mm c/c</strong> along slope.<br>&bull; Lower dome load $W_{dome} = '
              '2550.8\\text{ kN} \\implies V_2 = 116.0\\text{ kN/m}, H_{out} = 100.4\\text{ kN/m}$. Provide <strong>10 '
              'mm @ 150 mm c/c</strong> both ways.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">5.</span> <strong>Bottom Ring Girder ($B_3$ at '
              '$D_0 = 7.0\\text{ m}$):</strong> $H_{net} = 246.6 - 100.4 = 146.2\\text{ kN/m} \\implies C_{hoop} = '
              '511.7\\text{ kN}$.<br>&bull; <strong>Final Answer:</strong> Girder size <strong>$500\\text{ mm} \\times '
              '900\\text{ mm}$</strong> with <strong>8 nos. 25 mm dia bars</strong>, 4 nos. 16 mm side-face bars, and '
              '10 mm 4-legged stirrups @ 150 mm c/c. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> This $11\\text{ m} \\times 5\\text{ m}$ '
              'Intze tank configuration is the standard recurring superstructure geometry across examinations.</div>',
  'topic': 'Superstructure Design of Intze Water Tank (11m x 5m)',
  'topic_id': 'rcc_intze_tank_superstructure',
  'type': 'Numerical',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2019},
 {'bl': 'BL3',
  'cluster_id': 'rcc_square_bunker_design',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC '
                        'Bunker 900 kN Wheat with 5 m Staging Design" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Square Bunker Elevation, Hopper Bottom & Reinforcement '
                        'Detailing</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Reinforcement '
                        'Detailing Section" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Square Bunker Section Showing Top Rib, Junction Beam, '
                        'Hopper & Staging Columns</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Bunker Dimensions &amp; Stored Wheat Properties:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Volume &amp; Geometry:</strong> $W = '
                        '900\\text{ kN}$, Wheat $\\gamma = 8.5\\text{ kN/m}^3$, $\\phi = 28^\\circ \\implies K_a = '
                        '\\frac{1 - \\sin 28^\\circ}{1 + \\sin 28^\\circ} = 0.361$. Volume $V = \\frac{900}{8.5} = '
                        '105.88\\text{ m}^3$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Plan &amp; Hopper Sizing:</strong> Square '
                        'plan $a \\times a = 4.2\\text{ m} \\times 4.2\\text{ m}$ ($A = 17.64\\text{ m}^2$), opening '
                        '$0.5\\text{ m} \\times 0.5\\text{ m}$, slope $\\theta = 45^\\circ$ ($\\ge 28^\\circ + '
                        '15^\\circ = 43^\\circ$):\n'
                        '    $$h_h = \\frac{4.2 - 0.5}{2} = 1.85\\text{ m}, \\quad V_{hopper} = \\frac{1.85}{3}(4.2^2 '
                        '+ 0.5^2 + 4.2 \\times 0.5) = 12.33\\text{ m}^3$$\n'
                        '    $$H_v = \\frac{105.88 - 12.33}{17.64} = 5.30\\text{ m}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Vertical Wall, Hopper &amp; Edge Beam Design (M25, Fe '
                        '415):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Vertical Walls ($H_v = 5.3\\text{ '
                        'm}$):</strong> Max lateral pressure $p_h = 0.361 \\times 8.5 \\times 5.30 = 16.26\\text{ '
                        'kN/m}^2$.<br>&bull; Corner moment $M_{corner} = \\frac{16.26 \\times 4.2^2}{12} = '
                        '23.90\\text{ kN}\\cdot\\text{m/m}$; Mid-span $M_{mid} = 11.95\\text{ kN}\\cdot\\text{m/m}$; '
                        'Direct tension $T = 16.26 \\times 2.1 = 34.15\\text{ kN/m}$.<br>&bull; Wall thickness $t = '
                        '180\\text{ mm}$ ($d = 145\\text{ mm}$): $A_{st, corner} = \\frac{23.90 \\times 10^6 - 34.15 '
                        '\\times 10^3(0.055)}{130 \\times 0.861 \\times 145} + \\frac{34150}{130} = 1357 + 263 = '
                        '1620\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>16 mm @ 120 mm c/c</strong> at '
                        'corners ($1675\\text{ mm}^2/\\text{m}$) with haunches, <strong>12 mm @ 140 mm c/c</strong> at '
                        'mid-span, and <strong>10 mm @ 180 mm c/c</strong> vertical steel both faces.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Hopper Bottom ($t = 160\\text{ '
                        'mm}$):</strong> Total load $W_t = 900 + 95 = 995\\text{ kN} \\implies T_m = \\frac{995}{4 '
                        '\\times 4.2 \\times 0.707} = 83.8\\text{ kN/m} \\implies A_{st, m} = 645\\text{ '
                        'mm}^2/\\text{m}$.<br>&bull; Provide <strong>12 mm @ 150 mm c/c</strong> ($754\\text{ '
                        'mm}^2/\\text{m}$) sloping hanging bars and <strong>12 mm @ 130 mm c/c</strong> horizontal '
                        'bars.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Staging Columns ($5.0\\text{ m}$ Clear Height) &amp; '
                        'Footings ($q_a = 200\\text{ kN/m}^2$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Columns &amp; '
                        'Footing Bearing Check:</strong><br>&bull; Total vertical load on 4 columns $= 1680\\text{ kN} '
                        '\\implies P_{col} = 420\\text{ kN}$ ($+10\\%$ footing weight $= 462\\text{ kN}$).<br>&bull; '
                        'Required footing area: $A_{req} = \\frac{462}{200} = 2.31\\text{ m}^2$. Adopt '
                        '<strong>$1.6\\text{ m} \\times 1.6\\text{ m}$</strong> square footings ($A = 2.56\\text{ m}^2 '
                        '\\implies q = \\frac{462}{2.56} = 180.5\\text{ kN/m}^2 < 200\\text{ kN/m}^2$ '
                        '[Safe]).<br>&bull; <strong>Final Answer:</strong> Provide 4 corner columns <strong>$400 '
                        '\\times 400\\text{ mm}$</strong> (8 nos. 20 mm bars + 8 mm ties @ 200 mm c/c), braced at '
                        '$2.5\\text{ m}$ mid-height, resting on <strong>$1.6\\text{ m} \\times 1.6\\text{ m}$</strong> '
                        'footings ($D = 400\\text{ mm}$, 12 mm @ 150 mm c/c both ways). [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> The $5.0\\text{ m}$ clear '
                        'staging height provides unobstructed truck/wagon drive-through clearance beneath the '
                        'discharge gate.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/square_bunker_hopper_rf.svg" alt="RCC Bunker 900 kN '
              'Wheat with 5 m Staging Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Square Bunker Elevation, Hopper Bottom & Reinforcement '
              'Detailing</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/square_bunker_detail_book.png" alt="Square Bunker Reinforcement Detailing '
              'Section" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Square '
              'Bunker Section Showing Top Rib, Junction Beam, Hopper & Staging Columns</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Bunker Dimensions &amp; Stored Wheat Properties:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Volume &amp; Geometry:</strong> $W = 900\\text{ '
              'kN}$, Wheat $\\gamma = 8.5\\text{ kN/m}^3$, $\\phi = 28^\\circ \\implies K_a = \\frac{1 - \\sin '
              '28^\\circ}{1 + \\sin 28^\\circ} = 0.361$. Volume $V = \\frac{900}{8.5} = 105.88\\text{ m}^3$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Plan &amp; Hopper Sizing:</strong> Square plan $a '
              '\\times a = 4.2\\text{ m} \\times 4.2\\text{ m}$ ($A = 17.64\\text{ m}^2$), opening $0.5\\text{ m} '
              '\\times 0.5\\text{ m}$, slope $\\theta = 45^\\circ$ ($\\ge 28^\\circ + 15^\\circ = 43^\\circ$):\n'
              '    $$h_h = \\frac{4.2 - 0.5}{2} = 1.85\\text{ m}, \\quad V_{hopper} = \\frac{1.85}{3}(4.2^2 + 0.5^2 + '
              '4.2 \\times 0.5) = 12.33\\text{ m}^3$$\n'
              '    $$H_v = \\frac{105.88 - 12.33}{17.64} = 5.30\\text{ m}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Vertical Wall, Hopper &amp; Edge Beam Design (M25, Fe 415):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Vertical Walls ($H_v = 5.3\\text{ m}$):</strong> Max '
              'lateral pressure $p_h = 0.361 \\times 8.5 \\times 5.30 = 16.26\\text{ kN/m}^2$.<br>&bull; Corner moment '
              '$M_{corner} = \\frac{16.26 \\times 4.2^2}{12} = 23.90\\text{ kN}\\cdot\\text{m/m}$; Mid-span $M_{mid} = '
              '11.95\\text{ kN}\\cdot\\text{m/m}$; Direct tension $T = 16.26 \\times 2.1 = 34.15\\text{ '
              'kN/m}$.<br>&bull; Wall thickness $t = 180\\text{ mm}$ ($d = 145\\text{ mm}$): $A_{st, corner} = '
              '\\frac{23.90 \\times 10^6 - 34.15 \\times 10^3(0.055)}{130 \\times 0.861 \\times 145} + '
              '\\frac{34150}{130} = 1357 + 263 = 1620\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>16 mm @ 120 '
              'mm c/c</strong> at corners ($1675\\text{ mm}^2/\\text{m}$) with haunches, <strong>12 mm @ 140 mm '
              'c/c</strong> at mid-span, and <strong>10 mm @ 180 mm c/c</strong> vertical steel both faces.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Hopper Bottom ($t = 160\\text{ mm}$):</strong> Total '
              'load $W_t = 900 + 95 = 995\\text{ kN} \\implies T_m = \\frac{995}{4 \\times 4.2 \\times 0.707} = '
              '83.8\\text{ kN/m} \\implies A_{st, m} = 645\\text{ mm}^2/\\text{m}$.<br>&bull; Provide <strong>12 mm @ '
              '150 mm c/c</strong> ($754\\text{ mm}^2/\\text{m}$) sloping hanging bars and <strong>12 mm @ 130 mm '
              'c/c</strong> horizontal bars.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Staging Columns ($5.0\\text{ m}$ Clear Height) &amp; Footings '
              '($q_a = 200\\text{ kN/m}^2$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Columns &amp; Footing Bearing '
              'Check:</strong><br>&bull; Total vertical load on 4 columns $= 1680\\text{ kN} \\implies P_{col} = '
              '420\\text{ kN}$ ($+10\\%$ footing weight $= 462\\text{ kN}$).<br>&bull; Required footing area: $A_{req} '
              '= \\frac{462}{200} = 2.31\\text{ m}^2$. Adopt <strong>$1.6\\text{ m} \\times 1.6\\text{ m}$</strong> '
              'square footings ($A = 2.56\\text{ m}^2 \\implies q = \\frac{462}{2.56} = 180.5\\text{ kN/m}^2 < '
              '200\\text{ kN/m}^2$ [Safe]).<br>&bull; <strong>Final Answer:</strong> Provide 4 corner columns '
              '<strong>$400 \\times 400\\text{ mm}$</strong> (8 nos. 20 mm bars + 8 mm ties @ 200 mm c/c), braced at '
              '$2.5\\text{ m}$ mid-height, resting on <strong>$1.6\\text{ m} \\times 1.6\\text{ m}$</strong> footings '
              '($D = 400\\text{ mm}$, 12 mm @ 150 mm c/c both ways). [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> The $5.0\\text{ m}$ clear staging height '
              'provides unobstructed truck/wagon drive-through clearance beneath the discharge gate.</div>',
  'topic': 'RC Bunker Design (900 kN Wheat Storage)',
  'topic_id': 'rcc_square_bunker_design',
  'type': 'Numerical',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2019},
 {'bl': 'BL3',
  'cluster_id': 'rcc_grid_floor_design',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Floor 10 '
                        'm x 12 m Approximate vs Rigorous Analysis" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Grid Floor Plan & T-Beam Rib Reinforcement '
                        'Section</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/grid_rigorous_deflection.svg" alt="Rigorous Orthotropic Plate Torsion '
                        'Coupling" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
                        'Plate Theory Torsional Load Shedding vs Deflection Limits</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Factored Load (Assume M25, Fe '
                        '500):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L_x = 10.0\\text{ m}$, '
                        '$L_y = 12.0\\text{ m}$, Rib spacing $s = 2.0\\text{ m}$ c/c. Topping slab $t_s = 80\\text{ '
                        'mm}$, Ribs $180 \\times 600\\text{ mm}$ ($d = 550\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Total Factored Load:</strong> Slab '
                        '($2.00$) + Ribs ($2.34$) + Finish ($1.00$) + Live ($1.50$) $= 6.84\\text{ kN/m}^2 \\implies '
                        'q_u = 1.5 \\times 6.84 = 10.26\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — (a) Approximate Method (Rankine-Grashoff) vs (b) '
                        'Rigorous Analysis:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Part (a) — Approximate Method:</strong> '
                        '$q_{ux} = 10.26 \\times \\frac{12^4}{10^4 + 12^4} = 6.92\\text{ kN/m}^2$, $q_{uy} = '
                        '3.34\\text{ kN/m}^2$.<br>&bull; Short rib ($w_{ux} = 13.84\\text{ kN/m}$): $M_{ux, approx} = '
                        '\\frac{13.84 \\times 10^2}{8} = 173.0\\text{ kN}\\cdot\\text{m}$, $V_{ux, approx} = '
                        '69.2\\text{ kN}$.<br>&bull; Long rib ($w_{uy} = 6.68\\text{ kN/m}$): $M_{uy, approx} = '
                        '\\frac{6.68 \\times 12^2}{8} = 120.2\\text{ kN}\\cdot\\text{m}$, $V_{uy, approx} = '
                        '40.1\\text{ kN}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Part (b) — Rigorous Orthotropic Plate '
                        'Analysis ($M_x, M_y, M_{xy}$):</strong><br>&bull; Flexural rigidities $D_x = D_y = \\frac{E '
                        'I}{2.0}$ and torsional rigidity $2H = \\frac{G J_x}{2} + \\frac{G J_y}{2}$.<br>&bull; '
                        'Accounting for torsional load shedding ($M_{xy}$): $M_{ux, rig} \\approx 0.85 M_{ux, approx} '
                        '= 147.1\\text{ kN}\\cdot\\text{m}$, $M_{uy, rig} \\approx 102.2\\text{ kN}\\cdot\\text{m}$, '
                        'edge torsional moment $T_u \\approx 18.5\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement at Critical Sections:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Flexural &amp; '
                        'Torsion Steel ($b_f = 2000, d = 550$):</strong> Short rib ($M_{ux} = 173.0\\text{ '
                        'kN}\\cdot\\text{m}$) $\\implies A_{st, x} = 744\\text{ mm}^2 \\implies$ <strong>3 nos. 20 mm '
                        'bars</strong> ($942\\text{ mm}^2$). Long rib $\\implies$ <strong>3 nos. 16 mm bars</strong> '
                        '($603\\text{ mm}^2$).<br>&bull; <strong>Final Answer:</strong> Provide <strong>8 mm 2-legged '
                        'closed stirrups @ 140 mm c/c</strong> near corners/ends (resisting shear + torsion) and '
                        '<strong>8 mm @ 150 mm c/c</strong> topping mesh. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous plate analysis lowers '
                        'mid-span bending moments by ~15% while explicitly sizing edge ribs for diagonal corner '
                        'torsion.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_floor_plan_rf.svg" alt="Grid Floor 10 m x 12 m '
              'Approximate vs Rigorous Analysis" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Grid Floor Plan & T-Beam Rib Reinforcement Section</span></div><div '
              'class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Rigorous Orthotropic '
              'Plate Torsion Coupling" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Plate Theory Torsional Load Shedding vs Deflection '
              'Limits</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Factored Load (Assume M25, Fe 500):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Geometry:</strong> $L_x = 10.0\\text{ m}$, $L_y = '
              '12.0\\text{ m}$, Rib spacing $s = 2.0\\text{ m}$ c/c. Topping slab $t_s = 80\\text{ mm}$, Ribs $180 '
              '\\times 600\\text{ mm}$ ($d = 550\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Total Factored Load:</strong> Slab ($2.00$) + Ribs '
              '($2.34$) + Finish ($1.00$) + Live ($1.50$) $= 6.84\\text{ kN/m}^2 \\implies q_u = 1.5 \\times 6.84 = '
              '10.26\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — (a) Approximate Method (Rankine-Grashoff) vs (b) Rigorous '
              'Analysis:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Part (a) — Approximate Method:</strong> $q_{ux} = '
              '10.26 \\times \\frac{12^4}{10^4 + 12^4} = 6.92\\text{ kN/m}^2$, $q_{uy} = 3.34\\text{ '
              'kN/m}^2$.<br>&bull; Short rib ($w_{ux} = 13.84\\text{ kN/m}$): $M_{ux, approx} = \\frac{13.84 \\times '
              '10^2}{8} = 173.0\\text{ kN}\\cdot\\text{m}$, $V_{ux, approx} = 69.2\\text{ kN}$.<br>&bull; Long rib '
              '($w_{uy} = 6.68\\text{ kN/m}$): $M_{uy, approx} = \\frac{6.68 \\times 12^2}{8} = 120.2\\text{ '
              'kN}\\cdot\\text{m}$, $V_{uy, approx} = 40.1\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Part (b) — Rigorous Orthotropic Plate Analysis '
              '($M_x, M_y, M_{xy}$):</strong><br>&bull; Flexural rigidities $D_x = D_y = \\frac{E I}{2.0}$ and '
              'torsional rigidity $2H = \\frac{G J_x}{2} + \\frac{G J_y}{2}$.<br>&bull; Accounting for torsional load '
              'shedding ($M_{xy}$): $M_{ux, rig} \\approx 0.85 M_{ux, approx} = 147.1\\text{ kN}\\cdot\\text{m}$, '
              '$M_{uy, rig} \\approx 102.2\\text{ kN}\\cdot\\text{m}$, edge torsional moment $T_u \\approx 18.5\\text{ '
              'kN}\\cdot\\text{m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement at Critical Sections:</div>\n'
              '<ul class="sol-list">\n'
              '  <li class="sol-item-final"><span class="sol-item-num">1.</span> <strong>Flexural &amp; Torsion Steel '
              '($b_f = 2000, d = 550$):</strong> Short rib ($M_{ux} = 173.0\\text{ kN}\\cdot\\text{m}$) $\\implies '
              'A_{st, x} = 744\\text{ mm}^2 \\implies$ <strong>3 nos. 20 mm bars</strong> ($942\\text{ mm}^2$). Long '
              'rib $\\implies$ <strong>3 nos. 16 mm bars</strong> ($603\\text{ mm}^2$).<br>&bull; <strong>Final '
              'Answer:</strong> Provide <strong>8 mm 2-legged closed stirrups @ 140 mm c/c</strong> near corners/ends '
              '(resisting shear + torsion) and <strong>8 mm @ 150 mm c/c</strong> topping mesh. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Rigorous plate analysis lowers mid-span '
              'bending moments by ~15% while explicitly sizing edge ribs for diagonal corner torsion.</div>',
  'topic': 'RC Grid Floor Design (10m x 12m, Approximate vs Rigorous)',
  'topic_id': 'rcc_grid_floor_design',
  'type': 'Numerical',
  'unit': 4,
  'unit_name': 'Grid Floors / Grid Slabs',
  'year': 2019},
 {'bl': 'BL3',
  'cluster_id': 'rcc_circular_tank_fixed_base',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" '
                        'alt="Circular R.C. Water Tank 460 kL Fixed at Base Design" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: 460 kL Fixed-Base Circular Water '
                        'Tank — Hoop & Vertical Moment Distribution</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Dimensions &amp; Dimension Parameter ($H^2/Dt$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Plan Sizing:</strong> $V = '
                        '460\\text{ kL} = 460\\text{ m}^3$. Assume water depth $H = 4.5\\text{ m}$, Freeboard $FB = '
                        '0.3\\text{ m}$ ($H_t = 4.8\\text{ m}$).\n'
                        '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 460 \\implies D = \\sqrt{\\frac{408.9}{\\pi}} = '
                        '11.41\\text{ m} \\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Wall Thickness:</strong> '
                        'M25 concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = '
                        '130\\text{ N/mm}^2$). Adopt $t = 220\\text{ mm} = 0.22\\text{ m}$ ($d = 185\\text{ '
                        'mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Dimension Ratio:</strong> $\\frac{H^2}{D '
                        '\\cdot t} = \\frac{4.5^2}{11.5 \\times 0.22} = 8.0$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for '
                        '$H^2/Dt = 8.0$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at $y = 0.6 H = '
                        '2.7\\text{ m}$):</strong> $C_T = 0.575$:\n'
                        '    $$T_{max} = 0.575 \\times 10 \\times 4.5 \\times 5.75 = 148.78\\text{ kN/m}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at Fixed '
                        'Base:</strong> $C_M = -0.0146$:\n'
                        '    $$M_{base} = 0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Maximum Shear at Base:</strong> $V_{base} '
                        '= 0.174 \\times 10 \\times 4.5^2 = 35.24\\text{ kN/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Concrete Stress Verification:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong> $A_{st, '
                        'hoop} = \\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m} \\implies$ Provide '
                        '<strong>12 mm dia hoop rings @ 180 mm c/c</strong> on both faces ($A_{st, prov} = 1256\\text{ '
                        'mm}^2/\\text{m}$).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Face, $d = '
                        '185\\text{ mm}$):</strong> $A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.861 '
                        '\\times 185} = 642.8\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia vertical '
                        'bars @ 170 mm c/c</strong> ($665\\text{ mm}^2/\\text{m}$) anchored $45\\phi$ into base slab; '
                        'minimum 10 mm @ 240 mm c/c outer face.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Concrete Stress '
                        '&amp; Summary:</strong> $\\sigma_{ct} = \\frac{148780}{220000 + 10(1256)} = 0.640\\text{ '
                        'N/mm}^2 < 1.3\\text{ N/mm}^2$ [Safe &amp; Watertight].<br>&bull; <strong>Final '
                        'Answer:</strong> $D = 11.5\\text{ m}, t = 220\\text{ mm}$; Hoops <strong>12 mm @ 180 mm '
                        'c/c</strong> both faces; Base vertical bars <strong>12 mm @ 170 mm c/c</strong> inner '
                        'face.</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Fixed-base walls need starter '
                        'dowels extending $45\\phi$ ($540\\text{ mm}$) from the base raft along with a central PVC '
                        'waterstop.</div>',
  'id': 'rcc_2019_q2',
  'is_or': False,
  'marks': 15,
  'obe': {'bl': 'BL3', 'co': 'CO1', 'pi': '1.4.1'},
  'pi': '1.4.1',
  'q_no': 'Q.2',
  'qno': 'Q.2',
  'question': 'Design a Circular R.C. water tank open at top and fixed at base resting on the ground for a capacity of '
              '460 kL by any method. Use M25 concrete and Fe 415 steel.',
  'rep_count': '4x',
  'rep_frequency': '4 of 5 Papers',
  'repeat_multiplier': '4x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/circular_tank_fixed_base.svg" alt="Circular R.C. '
              'Water Tank 460 kL Fixed at Base Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: 460 kL Fixed-Base Circular Water Tank — Hoop & Vertical Moment '
              'Distribution</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Dimensions &amp; Dimension Parameter ($H^2/Dt$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Capacity &amp; Plan Sizing:</strong> $V = 460\\text{ '
              'kL} = 460\\text{ m}^3$. Assume water depth $H = 4.5\\text{ m}$, Freeboard $FB = 0.3\\text{ m}$ ($H_t = '
              '4.8\\text{ m}$).\n'
              '    $$\\frac{\\pi}{4} D^2 \\times 4.5 = 460 \\implies D = \\sqrt{\\frac{408.9}{\\pi}} = 11.41\\text{ m} '
              '\\implies \\text{Adopt } D = 11.5\\text{ m } (R = 5.75\\text{ m})$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials &amp; Wall Thickness:</strong> M25 '
              'concrete ($\\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ '
              'N/mm}^2$). Adopt $t = 220\\text{ mm} = 0.22\\text{ m}$ ($d = 185\\text{ mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Dimension Ratio:</strong> $\\frac{H^2}{D \\cdot t} = '
              '\\frac{4.5^2}{11.5 \\times 0.22} = 8.0$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Internal Forces (IS 3370 Part IV Tables 9 &amp; 10 for $H^2/Dt = '
              '8.0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Maximum Hoop Tension (at $y = 0.6 H = 2.7\\text{ '
              'm}$):</strong> $C_T = 0.575$:\n'
              '    $$T_{max} = 0.575 \\times 10 \\times 4.5 \\times 5.75 = 148.78\\text{ kN/m}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Maximum Vertical Bending Moment at Fixed '
              'Base:</strong> $C_M = -0.0146$:\n'
              '    $$M_{base} = 0.0146 \\times 10 \\times 4.5^3 = 13.31\\text{ kN}\\cdot\\text{m/m}$$</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Maximum Shear at Base:</strong> $V_{base} = 0.174 '
              '\\times 10 \\times 4.5^2 = 35.24\\text{ kN/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Reinforcement &amp; Concrete Stress Verification:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Hoop Steel (at $0.6H$):</strong> $A_{st, hoop} = '
              '\\frac{148.78 \\times 10^3}{130} = 1144.5\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia '
              'hoop rings @ 180 mm c/c</strong> on both faces ($A_{st, prov} = 1256\\text{ mm}^2/\\text{m}$).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Vertical Steel at Base (Inner Face, $d = 185\\text{ '
              'mm}$):</strong> $A_{st, vert} = \\frac{13.31 \\times 10^6}{130 \\times 0.861 \\times 185} = '
              '642.8\\text{ mm}^2/\\text{m} \\implies$ Provide <strong>12 mm dia vertical bars @ 170 mm c/c</strong> '
              '($665\\text{ mm}^2/\\text{m}$) anchored $45\\phi$ into base slab; minimum 10 mm @ 240 mm c/c outer '
              'face.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Concrete Stress &amp; '
              'Summary:</strong> $\\sigma_{ct} = \\frac{148780}{220000 + 10(1256)} = 0.640\\text{ N/mm}^2 < 1.3\\text{ '
              'N/mm}^2$ [Safe &amp; Watertight].<br>&bull; <strong>Final Answer:</strong> $D = 11.5\\text{ m}, t = '
              '220\\text{ mm}$; Hoops <strong>12 mm @ 180 mm c/c</strong> both faces; Base vertical bars <strong>12 mm '
              '@ 170 mm c/c</strong> inner face.</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Fixed-base walls need starter dowels '
              'extending $45\\phi$ ($540\\text{ mm}$) from the base raft along with a central PVC waterstop.</div>',
  'topic': 'Fixed-Base Circular Water Tank Design (460 kL)',
  'topic_id': 'rcc_circular_tank_fixed_base',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2019},
 {'bl': 'BL3',
  'cluster_id': 'rcc_underground_rectangular_tank',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" '
                        'alt="Underground Rectangular Tank 5.5 m x 3.5 m x 3.0 m Wall Design" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Underground Rectangular Tank — '
                        'Loading Cases (A & B) and Corner Haunch Detailing</span></div><div '
                        'class="sol-diagram-box"><img src="/images/rcc/book/rect_tank_strips_book.png" '
                        'alt="Rectangular Tank Horizontal Frame vs Cantilever Pressure Distribution" '
                        'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Horizontal '
                        'Frame (H - h) & Bottom Cantilever Strip (h)</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/rect_eccentric_tension_book.png" alt="Wall Section Under Combined '
                        'Bending Moment and Direct Tension" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Eccentricity of Direct Tension About Compression Zone '
                        'Centroid</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Geometry, Soil Parameters &amp; Framing Action:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> $L = 5.5\\text{ '
                        'm}$, $B = 3.5\\text{ m}$, Total Height $H = 3.0\\text{ m}$, Freeboard $FB = 0.25\\text{ m} '
                        '\\implies$ Water depth $h = 2.75\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete '
                        '($\\sigma_{cbc} = 8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11, Q = '
                        '1.53\\text{ N/mm}^2$) and Fe 415 steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Soil Parameters (Assumed Dry '
                        'Backfill):</strong> $\\gamma_s = 18\\text{ kN/m}^3, \\phi = 30^\\circ \\implies K_a = '
                        '\\frac{1}{3}$.</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>Framing Behavior:</strong> $\\frac{L}{B} = '
                        '\\frac{5.5}{3.5} = 1.57 < 2.0 \\implies$ Upper $(H - h_c) = 3.0 - 1.0 = 2.0\\text{ m}$ spans '
                        'horizontally as continuous frame; lower $h_c = 1.0\\text{ m}$ acts as vertical cantilever '
                        'fixed at base.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Critical Loading Cases &amp; Bending Moments:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Soil — Governs '
                        'Horizontal Frame):</strong><br>&bull; Hydrostatic pressure at top of cantilever zone ($y = '
                        '2.0\\text{ m}$): $p_w = 10 \\times 2.0 = 20.0\\text{ kN/m}^2$.<br>&bull; Corner support '
                        'moment: $M_{corner} = \\frac{p_w (L^2 + B^2)}{24}$ or $M_F(AB) = \\frac{20 \\times 5.5^2}{12} '
                        '= 50.42$, $M_F(BC) = \\frac{20 \\times 3.5^2}{12} = 20.42 \\implies M_{corner} = 38.75\\text{ '
                        'kN}\\cdot\\text{m/m}$.<br>&bull; Mid-span positive moment (Long Wall): $M_{mid, L} = '
                        '\\frac{20 \\times 5.5^2}{8} - 38.75 = 75.63 - 38.75 = 36.88\\text{ '
                        'kN}\\cdot\\text{m/m}$.<br>&bull; Direct tensions: $T_L = 20 \\times 1.75 = 35.0\\text{ '
                        'kN/m}$, $T_B = 20 \\times 2.75 = 55.0\\text{ kN/m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Backfill '
                        'Outside):</strong><br>&bull; At $y = 2.0\\text{ m}$: $p_e = \\frac{1}{3} \\times 18 \\times '
                        '2.0 = 12.0\\text{ kN/m}^2 < 20.0\\text{ kN/m}^2$. At base ($H = 3.0\\text{ m}$): $p_{e, max} '
                        '= \\frac{1}{3} \\times 18 \\times 3.0 = 18.0\\text{ kN/m}^2$.<br>&bull; Base cantilever '
                        'moments ($h_c = 1.0\\text{ m}$): $M_{cant, A} = \\frac{1}{6}(10)(1.0)^3 = 1.67\\text{ '
                        'kN}\\cdot\\text{m/m}$; $M_{cant, B} = \\frac{1}{6}(18)(1.0)^2 = 3.0\\text{ '
                        'kN}\\cdot\\text{m/m}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Wall Thickness &amp; Reinforcement Design:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness:</strong> $d_{req} = '
                        '\\sqrt{\\frac{38.75 \\times 10^6}{1000 \\times 1.53}} = 159.1\\text{ mm} \\implies$ Adopt '
                        '<strong>$D = 260\\text{ mm}$ ($d = 220\\text{ mm}$)</strong>.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Corner Negative Steel (Inner Face, $M = '
                        '38.75\\text{ kN}\\cdot\\text{m/m}, T_B = 55.0\\text{ kN/m}$):</strong>\n'
                        '    $$A_{st, corner} = \\frac{38.75 \\times 10^6 - 55 \\times 10^3(0.09)}{130 \\times 0.861 '
                        '\\times 220} + \\frac{55 \\times 10^3}{130} = 1372 + 423 = 1795\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm dia horizontal bars @ 110 mm c/c</strong> ($1827\\text{ '
                        'mm}^2/\\text{m}$) with $150 \\times 150\\text{ mm}$ corner haunches.</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Mid-Span Long Wall Steel (Outer '
                        'Face):</strong>\n'
                        '    $$A_{st, mid} = \\frac{36.88 \\times 10^6 - 35 \\times 10^3(0.09)}{130 \\times 0.861 '
                        '\\times 220} + \\frac{35 \\times 10^3}{130} = 1369 + 269 = 1638\\text{ mm}^2/\\text{m}$$\n'
                        '    Provide <strong>16 mm dia horizontal bars @ 120 mm c/c</strong> ($1675\\text{ '
                        'mm}^2/\\text{m}$) on outer face.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel '
                        '&amp; Summary:</strong> Governed by minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times '
                        '260 = 624\\text{ mm}^2/\\text{m}$ ($312\\text{ mm}^2/\\text{m}$ per face).<br>&bull; '
                        '<strong>Final Answer:</strong> Wall thickness <strong>$260\\text{ mm}$</strong>; Corner bars '
                        '<strong>16 mm @ 110 mm c/c</strong>, Mid-span bars <strong>16 mm @ 120 mm c/c</strong>, '
                        'Vertical bars <strong>10 mm @ 200 mm c/c</strong> ($393\\text{ mm}^2/\\text{m}$ both faces). '
                        '[Safe &amp; Watertight]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> When $L/B < 2$, corner haunches '
                        'of 150 mm × 150 mm with diagonal 16 mm ties accommodate negative steel smoothly around the '
                        '90° bend.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/underground_rect_tank_rf.svg" alt="Underground '
              'Rectangular Tank 5.5 m x 3.5 m x 3.0 m Wall Design" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Underground Rectangular Tank — Loading Cases (A & B) and Corner '
              'Haunch Detailing</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/rect_tank_strips_book.png" alt="Rectangular Tank Horizontal Frame vs Cantilever '
              'Pressure Distribution" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Horizontal Frame (H - h) & Bottom Cantilever Strip '
              '(h)</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/rect_eccentric_tension_book.png" alt="Wall Section Under Combined Bending Moment '
              'and Direct Tension" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Eccentricity of Direct Tension About Compression Zone Centroid</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Geometry, Soil Parameters &amp; Framing Action:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Tank Geometry:</strong> $L = 5.5\\text{ m}$, $B = '
              '3.5\\text{ m}$, Total Height $H = 3.0\\text{ m}$, Freeboard $FB = 0.25\\text{ m} \\implies$ Water depth '
              '$h = 2.75\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Materials:</strong> M25 concrete ($\\sigma_{cbc} = '
              '8.5\\text{ N/mm}^2, \\sigma_{ct} = 1.3\\text{ N/mm}^2, m = 11, Q = 1.53\\text{ N/mm}^2$) and Fe 415 '
              'steel ($\\sigma_{st} = 130\\text{ N/mm}^2$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Soil Parameters (Assumed Dry Backfill):</strong> '
              '$\\gamma_s = 18\\text{ kN/m}^3, \\phi = 30^\\circ \\implies K_a = \\frac{1}{3}$.</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>Framing Behavior:</strong> $\\frac{L}{B} = '
              '\\frac{5.5}{3.5} = 1.57 < 2.0 \\implies$ Upper $(H - h_c) = 3.0 - 1.0 = 2.0\\text{ m}$ spans '
              'horizontally as continuous frame; lower $h_c = 1.0\\text{ m}$ acts as vertical cantilever fixed at '
              'base.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Critical Loading Cases &amp; Bending Moments:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Case A (Tank Full, No Soil — Governs Horizontal '
              'Frame):</strong><br>&bull; Hydrostatic pressure at top of cantilever zone ($y = 2.0\\text{ m}$): $p_w = '
              '10 \\times 2.0 = 20.0\\text{ kN/m}^2$.<br>&bull; Corner support moment: $M_{corner} = \\frac{p_w (L^2 + '
              'B^2)}{24}$ or $M_F(AB) = \\frac{20 \\times 5.5^2}{12} = 50.42$, $M_F(BC) = \\frac{20 \\times 3.5^2}{12} '
              '= 20.42 \\implies M_{corner} = 38.75\\text{ kN}\\cdot\\text{m/m}$.<br>&bull; Mid-span positive moment '
              '(Long Wall): $M_{mid, L} = \\frac{20 \\times 5.5^2}{8} - 38.75 = 75.63 - 38.75 = 36.88\\text{ '
              'kN}\\cdot\\text{m/m}$.<br>&bull; Direct tensions: $T_L = 20 \\times 1.75 = 35.0\\text{ kN/m}$, $T_B = '
              '20 \\times 2.75 = 55.0\\text{ kN/m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Case B (Tank Empty, Full Backfill '
              'Outside):</strong><br>&bull; At $y = 2.0\\text{ m}$: $p_e = \\frac{1}{3} \\times 18 \\times 2.0 = '
              '12.0\\text{ kN/m}^2 < 20.0\\text{ kN/m}^2$. At base ($H = 3.0\\text{ m}$): $p_{e, max} = \\frac{1}{3} '
              '\\times 18 \\times 3.0 = 18.0\\text{ kN/m}^2$.<br>&bull; Base cantilever moments ($h_c = 1.0\\text{ '
              'm}$): $M_{cant, A} = \\frac{1}{6}(10)(1.0)^3 = 1.67\\text{ kN}\\cdot\\text{m/m}$; $M_{cant, B} = '
              '\\frac{1}{6}(18)(1.0)^2 = 3.0\\text{ kN}\\cdot\\text{m/m}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Wall Thickness &amp; Reinforcement Design:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Wall Thickness:</strong> $d_{req} = '
              '\\sqrt{\\frac{38.75 \\times 10^6}{1000 \\times 1.53}} = 159.1\\text{ mm} \\implies$ Adopt <strong>$D = '
              '260\\text{ mm}$ ($d = 220\\text{ mm}$)</strong>.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Corner Negative Steel (Inner Face, $M = 38.75\\text{ '
              'kN}\\cdot\\text{m/m}, T_B = 55.0\\text{ kN/m}$):</strong>\n'
              '    $$A_{st, corner} = \\frac{38.75 \\times 10^6 - 55 \\times 10^3(0.09)}{130 \\times 0.861 \\times '
              '220} + \\frac{55 \\times 10^3}{130} = 1372 + 423 = 1795\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm dia horizontal bars @ 110 mm c/c</strong> ($1827\\text{ mm}^2/\\text{m}$) '
              'with $150 \\times 150\\text{ mm}$ corner haunches.</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Mid-Span Long Wall Steel (Outer Face):</strong>\n'
              '    $$A_{st, mid} = \\frac{36.88 \\times 10^6 - 35 \\times 10^3(0.09)}{130 \\times 0.861 \\times 220} + '
              '\\frac{35 \\times 10^3}{130} = 1369 + 269 = 1638\\text{ mm}^2/\\text{m}$$\n'
              '    Provide <strong>16 mm dia horizontal bars @ 120 mm c/c</strong> ($1675\\text{ mm}^2/\\text{m}$) on '
              'outer face.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Vertical Steel &amp; '
              'Summary:</strong> Governed by minimum steel ($0.24\\%$) $= 0.0024 \\times 1000 \\times 260 = 624\\text{ '
              'mm}^2/\\text{m}$ ($312\\text{ mm}^2/\\text{m}$ per face).<br>&bull; <strong>Final Answer:</strong> Wall '
              'thickness <strong>$260\\text{ mm}$</strong>; Corner bars <strong>16 mm @ 110 mm c/c</strong>, Mid-span '
              'bars <strong>16 mm @ 120 mm c/c</strong>, Vertical bars <strong>10 mm @ 200 mm c/c</strong> '
              '($393\\text{ mm}^2/\\text{m}$ both faces). [Safe &amp; Watertight]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> When $L/B < 2$, corner haunches of 150 mm '
              '× 150 mm with diagonal 16 mm ties accommodate negative steel smoothly around the 90° bend.</div>',
  'topic': 'Underground Rectangular Tank Walls (5.5m x 3.5m x 3m)',
  'topic_id': 'rcc_underground_rectangular_tank',
  'type': 'Numerical',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2019},
 {'bl': 'BL3',
  'cluster_id': 'rcc_flat_slab_interior_design',
  'co': 'CO5',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab '
                        'Interior Panel Long Span Moments" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Flat Slab Direct Design Method — Interior Panel Strip '
                        'Moment Distribution</span></div>\n'
                        '<div class="sol-heading">1. Step 1 — Panel Geometry &amp; Factored Load (Long Span '
                        'Direction):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Long span $L_1 = '
                        '6.5\\text{ m}$, Transverse span $L_2 = 5.5\\text{ m}$. Column head dia $D_c = 0.25 L_1 = '
                        '1.625\\text{ m}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Clear Span:</strong> $L_n = L_1 - D_c = '
                        '6.5 - 1.625 = 4.875\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m}$ [OK].</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab ($t_s = '
                        '200\\text{ mm} \\to 5.00\\text{ kN/m}^2$) + Drop avg ($0.30$) + Finish ($1.00$) + LL ($8.00$) '
                        '$= 14.30\\text{ kN/m}^2 \\implies w_u = 1.5 \\times 14.30 = 21.45\\text{ kN/m}^2$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Step 2 — Total Design Static Moment ($M_0$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Total Panel Load ($W$):</strong> $W = w_u '
                        'L_2 L_n = 21.45 \\times 5.5 \\times 4.875 = 575.13\\text{ kN}$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Total Static Design Moment (IS 456 Cl. '
                        '31.4.2.2):</strong>\n'
                        '    $$M_0 = \\frac{W L_n}{8} = \\frac{575.13 \\times 4.875}{8} = 350.47\\text{ '
                        'kN}\\cdot\\text{m}$$</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">3. Step 3 — Longitudinal &amp; Strip Moment Distribution (Column '
                        'Strip $= 2.75\\text{ m}$, Middle Strip $= 2.75\\text{ m}$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Total Negative Moment ($M_{u,-} = 0.65 M_0 '
                        '= 227.81\\text{ kN}\\cdot\\text{m}$):</strong><br>&bull; Column Strip Negative ($75\\%$): '
                        '$M_{cs,-} = 0.75 \\times 227.81 = 170.86\\text{ kN}\\cdot\\text{m}$.<br>&bull; Middle Strip '
                        'Negative ($25\\%$): $M_{ms,-} = 0.25 \\times 227.81 = 56.95\\text{ kN}\\cdot\\text{m}$.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Total Positive '
                        'Moment ($M_{u,+} = 0.35 M_0 = 122.66\\text{ kN}\\cdot\\text{m}$):</strong><br>&bull; Column '
                        'Strip Positive ($60\\%$): $M_{cs,+} = 0.60 \\times 122.66 = 73.60\\text{ '
                        'kN}\\cdot\\text{m}$.<br>&bull; Middle Strip Positive ($40\\%$): $M_{ms,+} = 0.40 \\times '
                        '122.66 = 49.06\\text{ kN}\\cdot\\text{m}$.<br>&bull; <strong>Final Answer:</strong> Long-span '
                        'moments are $M_{cs,-} = 170.9\\text{ kN}\\cdot\\text{m}$, $M_{ms,-} = 57.0\\text{ '
                        'kN}\\cdot\\text{m}$, $M_{cs,+} = 73.6\\text{ kN}\\cdot\\text{m}$, $M_{ms,+} = 49.1\\text{ '
                        'kN}\\cdot\\text{m}$. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Under heavy $8\\text{ kN/m}^2$ '
                        'live loads, column-line negative moments absorb nearly half of the entire static panel moment '
                        '$M_0$.</div>',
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
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_ddm_rf.svg" alt="Flat Slab Interior Panel '
              'Long Span Moments" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: '
              'Flat Slab Direct Design Method — Interior Panel Strip Moment Distribution</span></div>\n'
              '<div class="sol-heading">1. Step 1 — Panel Geometry &amp; Factored Load (Long Span Direction):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Dimensions:</strong> Long span $L_1 = 6.5\\text{ '
              'm}$, Transverse span $L_2 = 5.5\\text{ m}$. Column head dia $D_c = 0.25 L_1 = 1.625\\text{ m}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Clear Span:</strong> $L_n = L_1 - D_c = 6.5 - 1.625 '
              '= 4.875\\text{ m} \\ge 0.65 L_1 = 4.225\\text{ m}$ [OK].</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>Factored Load:</strong> Slab ($t_s = 200\\text{ mm} '
              '\\to 5.00\\text{ kN/m}^2$) + Drop avg ($0.30$) + Finish ($1.00$) + LL ($8.00$) $= 14.30\\text{ kN/m}^2 '
              '\\implies w_u = 1.5 \\times 14.30 = 21.45\\text{ kN/m}^2$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Step 2 — Total Design Static Moment ($M_0$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Total Panel Load ($W$):</strong> $W = w_u L_2 L_n = '
              '21.45 \\times 5.5 \\times 4.875 = 575.13\\text{ kN}$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Total Static Design Moment (IS 456 Cl. '
              '31.4.2.2):</strong>\n'
              '    $$M_0 = \\frac{W L_n}{8} = \\frac{575.13 \\times 4.875}{8} = 350.47\\text{ '
              'kN}\\cdot\\text{m}$$</li>\n'
              '</ul>\n'
              '<div class="sol-heading">3. Step 3 — Longitudinal &amp; Strip Moment Distribution (Column Strip $= '
              '2.75\\text{ m}$, Middle Strip $= 2.75\\text{ m}$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Total Negative Moment ($M_{u,-} = 0.65 M_0 = '
              '227.81\\text{ kN}\\cdot\\text{m}$):</strong><br>&bull; Column Strip Negative ($75\\%$): $M_{cs,-} = '
              '0.75 \\times 227.81 = 170.86\\text{ kN}\\cdot\\text{m}$.<br>&bull; Middle Strip Negative ($25\\%$): '
              '$M_{ms,-} = 0.25 \\times 227.81 = 56.95\\text{ kN}\\cdot\\text{m}$.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Total Positive Moment '
              '($M_{u,+} = 0.35 M_0 = 122.66\\text{ kN}\\cdot\\text{m}$):</strong><br>&bull; Column Strip Positive '
              '($60\\%$): $M_{cs,+} = 0.60 \\times 122.66 = 73.60\\text{ kN}\\cdot\\text{m}$.<br>&bull; Middle Strip '
              'Positive ($40\\%$): $M_{ms,+} = 0.40 \\times 122.66 = 49.06\\text{ kN}\\cdot\\text{m}$.<br>&bull; '
              '<strong>Final Answer:</strong> Long-span moments are $M_{cs,-} = 170.9\\text{ kN}\\cdot\\text{m}$, '
              '$M_{ms,-} = 57.0\\text{ kN}\\cdot\\text{m}$, $M_{cs,+} = 73.6\\text{ kN}\\cdot\\text{m}$, $M_{ms,+} = '
              '49.1\\text{ kN}\\cdot\\text{m}$. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Under heavy $8\\text{ kN/m}^2$ live loads, '
              'column-line negative moments absorb nearly half of the entire static panel moment $M_0$.</div>',
  'topic': 'Flat Slab Long Span Moments (5.5m x 6.5m, LL=8 kN/m²)',
  'topic_id': 'rcc_flat_slab_interior_design',
  'type': 'Numerical',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2019},
 {'bl': 'BL2',
  'cluster_id': 'rcc_bin_lateral_pressure_theories',
  'co': 'CO3',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Lateral '
                        'Pressure Theories for Bunkers and Silos" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Rankine Linear Pressure (Bunkers) vs Janssen Asymptotic '
                        'Pressure (Silos)</span></div>\n'
                        '<div class="sol-heading">1. Governing Lateral Pressure Theories &amp; Expressions:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Rankine\'s Theory (for Bunkers / Shallow '
                        'Bins):</strong>\n'
                        '    $$p_h = K_a \\gamma h = \\left( \\frac{1 - \\sin\\phi}{1 + \\sin\\phi} \\right) \\gamma '
                        'h$$\n'
                        '    Assumes zero wall friction; lateral pressure grows linearly with depth $h$.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Janssen\'s Theory (for Silos / Deep '
                        'Bins):</strong>\n'
                        "    $$p_h = \\frac{\\gamma R_h}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R_h}} \\right]$$\n"
                        "    where $R_h = A/U$ is hydraulic radius, $\\mu' = \\tan\\phi'$ is wall friction, and $K = "
                        '\\frac{1 - \\sin\\phi}{1 + \\sin\\phi}$.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Airy\'s Theory '
                        '(Sliding Wedge Theory for Bins):</strong>\n'
                        "    $$p_h = \\frac{w b}{\\mu + \\mu'} \\left[ 1 - \\frac{\\sqrt{1 + "
                        "\\mu^2}}{\\sqrt{\\frac{2h}{b}(\\mu + \\mu') + (1 - \\mu\\mu')}} \\right]$$\n"
                        "    Models failure wedge friction along both rupture surface ($\\mu$) and bin wall ($\\mu'$). "
                        '[Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Rankine\'s formula applies up to '
                        "$h_{crit} = b[\\mu + \\sqrt{\\mu(1+\\mu^2)/(\\mu+\\mu')}]$, beyond which Janssen's or Airy's "
                        'formula governs.</div>',
  'id': 'rcc_2019_q5_a',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO3', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (a)',
  'qno': 'Q.5 (a)',
  'question': 'List the theories along with expressions to determine the intensity of lateral pressure on the sides of '
              'Bunkers and Silos.',
  'rep_count': '3x',
  'rep_frequency': '3 of 5 Papers',
  'repeat_multiplier': '3x',
  'repeated': True,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/bunker_vs_silo_rupture.svg" alt="Lateral Pressure '
              'Theories for Bunkers and Silos" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Rankine Linear Pressure (Bunkers) vs Janssen Asymptotic Pressure '
              '(Silos)</span></div>\n'
              '<div class="sol-heading">1. Governing Lateral Pressure Theories &amp; Expressions:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Rankine\'s Theory (for Bunkers / Shallow '
              'Bins):</strong>\n'
              '    $$p_h = K_a \\gamma h = \\left( \\frac{1 - \\sin\\phi}{1 + \\sin\\phi} \\right) \\gamma h$$\n'
              '    Assumes zero wall friction; lateral pressure grows linearly with depth $h$.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Janssen\'s Theory (for Silos / Deep Bins):</strong>\n'
              "    $$p_h = \\frac{\\gamma R_h}{\\mu'} \\left[ 1 - e^{-\\frac{\\mu' K h}{R_h}} \\right]$$\n"
              "    where $R_h = A/U$ is hydraulic radius, $\\mu' = \\tan\\phi'$ is wall friction, and $K = \\frac{1 - "
              '\\sin\\phi}{1 + \\sin\\phi}$.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Airy\'s Theory (Sliding Wedge '
              'Theory for Bins):</strong>\n'
              "    $$p_h = \\frac{w b}{\\mu + \\mu'} \\left[ 1 - \\frac{\\sqrt{1 + \\mu^2}}{\\sqrt{\\frac{2h}{b}(\\mu "
              "+ \\mu') + (1 - \\mu\\mu')}} \\right]$$\n"
              "    Models failure wedge friction along both rupture surface ($\\mu$) and bin wall ($\\mu'$). "
              '[Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Rankine\'s formula applies up to $h_{crit} '
              "= b[\\mu + \\sqrt{\\mu(1+\\mu^2)/(\\mu+\\mu')}]$, beyond which Janssen's or Airy's formula "
              'governs.</div>',
  'topic': 'Theories for Lateral Pressure in Bunkers and Silos',
  'topic_id': 'rcc_bin_lateral_pressure_theories',
  'type': 'Theory',
  'unit': 3,
  'unit_name': 'Storage Structures (Bunkers & Silos)',
  'year': 2019},
 {'bl': 'BL2',
  'cluster_id': 'rcc_is_codes_water_tanks_bins',
  'co': 'CO1',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Water '
                        'Retaining Structures and Storage Bins Design Standards" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Classification of RC '
                        'Liquid-Retaining Structures Governed by IS 3370 & IS 1893</span></div>\n'
                        '<div class="sol-heading">1. Indian Standard Codes for Water Retaining R.C. Structures:</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>IS 3370 (Part 1): 2009</strong> — Code of '
                        'Practice for Concrete Structures for the Storage of Liquids: General Requirements '
                        '(durability, permeability, crack width, joint details).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>IS 3370 (Part 2): 2009</strong> — '
                        'Reinforced Concrete Structures (Limit State &amp; Working Stress design criteria, $w_k \\le '
                        '0.1\\text{–}0.2\\text{ mm}$).</li>\n'
                        '  <li><span class="sol-item-num">3.</span> <strong>IS 3370 (Part 4): 1967 '
                        '(Reaffirmed)</strong> — Design Tables for Cylindrical and Rectangular Tanks (moment, shear, '
                        'and ring tension coefficients).</li>\n'
                        '  <li><span class="sol-item-num">4.</span> <strong>IS 1893 (Part 2): 2014</strong> — Criteria '
                        'for Earthquake Resistant Design of Liquid Retaining Tanks (impulsive &amp; convective '
                        'hydrodynamic modes).</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Indian Standard Codes for Bunkers and Silos (Storage '
                        'Bins):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>IS 4995 (Part 1): 1997</strong> — Criteria '
                        'for Design of Reinforced Concrete Bins for Storage of Granular and Powdery Materials: General '
                        'Requirements &amp; Assessment of Bin Loads (Janssen/Airy factors).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>IS 4995 (Part 2): 1997</strong> — Criteria '
                        'for Design of Reinforced Concrete Bins: Design Criteria (wall thickness, crack control, '
                        'hopper reinforcement).</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>IS 456: '
                        '2000</strong> — Plain and Reinforced Concrete Code of Practice (general flexure, shear, '
                        'anchorage, and column staging design). [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> IS 3370 (Part 2):2009 introduced '
                        'Limit State Design for water tanks while capping liquid-face crack width at $0.1\\text{ mm}$ '
                        '(or $0.2\\text{ mm}$ for sheltered faces).</div>',
  'id': 'rcc_2019_q5_b',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO1', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (b)',
  'qno': 'Q.5 (b)',
  'question': 'List the various IS codes used for water retaining R.C. structures and Bunkers and Silos.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/tank_types_comparison.svg" alt="Water Retaining '
              'Structures and Storage Bins Design Standards" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Classification of RC Liquid-Retaining Structures Governed by IS '
              '3370 & IS 1893</span></div>\n'
              '<div class="sol-heading">1. Indian Standard Codes for Water Retaining R.C. Structures:</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>IS 3370 (Part 1): 2009</strong> — Code of Practice '
              'for Concrete Structures for the Storage of Liquids: General Requirements (durability, permeability, '
              'crack width, joint details).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>IS 3370 (Part 2): 2009</strong> — Reinforced '
              'Concrete Structures (Limit State &amp; Working Stress design criteria, $w_k \\le 0.1\\text{–}0.2\\text{ '
              'mm}$).</li>\n'
              '  <li><span class="sol-item-num">3.</span> <strong>IS 3370 (Part 4): 1967 (Reaffirmed)</strong> — '
              'Design Tables for Cylindrical and Rectangular Tanks (moment, shear, and ring tension '
              'coefficients).</li>\n'
              '  <li><span class="sol-item-num">4.</span> <strong>IS 1893 (Part 2): 2014</strong> — Criteria for '
              'Earthquake Resistant Design of Liquid Retaining Tanks (impulsive &amp; convective hydrodynamic '
              'modes).</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Indian Standard Codes for Bunkers and Silos (Storage Bins):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>IS 4995 (Part 1): 1997</strong> — Criteria for '
              'Design of Reinforced Concrete Bins for Storage of Granular and Powdery Materials: General Requirements '
              '&amp; Assessment of Bin Loads (Janssen/Airy factors).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>IS 4995 (Part 2): 1997</strong> — Criteria for '
              'Design of Reinforced Concrete Bins: Design Criteria (wall thickness, crack control, hopper '
              'reinforcement).</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>IS 456: 2000</strong> — Plain '
              'and Reinforced Concrete Code of Practice (general flexure, shear, anchorage, and column staging '
              'design). [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> IS 3370 (Part 2):2009 introduced Limit '
              'State Design for water tanks while capping liquid-face crack width at $0.1\\text{ mm}$ (or $0.2\\text{ '
              'mm}$ for sheltered faces).</div>',
  'topic': 'Indian Standard Codes for Water Tanks, Bunkers & Silos',
  'topic_id': 'rcc_is_codes_water_tanks_bins',
  'type': 'Theory',
  'unit': 1,
  'unit_name': 'Water Tanks (Ground & Underground)',
  'year': 2019},
 {'bl': 'BL2',
  'cluster_id': 'rcc_flat_slab_shear_critical_planes',
  'co': 'CO5',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab '
                        'Strips and Critical Shear Planes with Drops and Capitals" class="sol-diagram-img" '
                        'loading="lazy" /><span class="sol-diagram-caption">Figure: Column Strip, Middle Strip & '
                        'Two-Way Critical Punching Shear Planes (Plane 1 & Plane 2)</span></div>\n'
                        '<div class="sol-heading">1. Flat Slab Strip Divisions (IS 456 Cl. 31.2):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Column Strip:</strong> A design strip of '
                        'width $0.25 L_2$ on each side of the column centerline (total width $= 0.5 L_2$, or $0.5 L_1$ '
                        'whichever is smaller).</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Middle Strip:</strong> A design strip '
                        'bounded by two column strips, having remaining width $L_2 - \\text{Column Strip '
                        'Width}$.</li>\n'
                        '</ul>\n'
                        '<div class="sol-heading">2. Critical Planes for Shear with Drops &amp; Capitals (IS 456 Cl. '
                        '31.6):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Two-Way (Punching) Shear — Plane 1 (Around '
                        'Column Capital):</strong> Located at a distance of <strong>$d_{drop}/2$</strong> from the '
                        'periphery of the column capital ($b_0 = \\pi(D_c + d_{drop})$), where $d_{drop}$ is the '
                        'effective depth through the drop panel.</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Two-Way (Punching) Shear — Plane 2 (Around '
                        'Drop Panel):</strong> Located at a distance of <strong>$d_{slab}/2$</strong> from the outer '
                        'edge of the drop panel, where $d_{slab}$ is the thinner slab effective depth.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>One-Way (Beam) '
                        'Shear Plane:</strong> Located across the full panel width at distance <strong>$d$</strong> '
                        'from the face of the drop panel or column capital. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Punching failure at Plane 1 '
                        'requires enlarging the column capital or drop thickness; failure at Plane 2 requires '
                        'increasing the drop panel plan size.</div>',
  'id': 'rcc_2019_q5_c',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO5', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (c)',
  'qno': 'Q.5 (c)',
  'question': 'Show the various strips and critical planes for shear in flat slab when the drops and capitals are '
              'provided.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/flat_slab_strips_shear.svg" alt="Flat Slab Strips '
              'and Critical Shear Planes with Drops and Capitals" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Column Strip, Middle Strip & Two-Way Critical Punching Shear Planes '
              '(Plane 1 & Plane 2)</span></div>\n'
              '<div class="sol-heading">1. Flat Slab Strip Divisions (IS 456 Cl. 31.2):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Column Strip:</strong> A design strip of width $0.25 '
              'L_2$ on each side of the column centerline (total width $= 0.5 L_2$, or $0.5 L_1$ whichever is '
              'smaller).</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Middle Strip:</strong> A design strip bounded by two '
              'column strips, having remaining width $L_2 - \\text{Column Strip Width}$.</li>\n'
              '</ul>\n'
              '<div class="sol-heading">2. Critical Planes for Shear with Drops &amp; Capitals (IS 456 Cl. '
              '31.6):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Two-Way (Punching) Shear — Plane 1 (Around Column '
              'Capital):</strong> Located at a distance of <strong>$d_{drop}/2$</strong> from the periphery of the '
              'column capital ($b_0 = \\pi(D_c + d_{drop})$), where $d_{drop}$ is the effective depth through the drop '
              'panel.</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Two-Way (Punching) Shear — Plane 2 (Around Drop '
              'Panel):</strong> Located at a distance of <strong>$d_{slab}/2$</strong> from the outer edge of the drop '
              'panel, where $d_{slab}$ is the thinner slab effective depth.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>One-Way (Beam) Shear '
              'Plane:</strong> Located across the full panel width at distance <strong>$d$</strong> from the face of '
              'the drop panel or column capital. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Punching failure at Plane 1 requires '
              'enlarging the column capital or drop thickness; failure at Plane 2 requires increasing the drop panel '
              'plan size.</div>',
  'topic': 'Strips and Critical Shear Planes in Flat Slabs',
  'topic_id': 'rcc_flat_slab_shear_critical_planes',
  'type': 'Theory',
  'unit': 5,
  'unit_name': 'Flat Slabs',
  'year': 2019},
 {'bl': 'BL2',
  'cluster_id': 'rcc_spherical_dome_stresses',
  'co': 'CO2',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/spherical_dome_stresses.svg" '
                        'alt="Spherical Dome Meridional and Hoop Stresses" class="sol-diagram-img" loading="lazy" '
                        '/><span class="sol-diagram-caption">Figure: Spherical Dome Stress Distribution — Meridional '
                        'Compression (T1) & Hoop Transition at 51°49\'</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/spherical_dome_eq_book.png" alt="Spherical Dome Elemental Ring '
                        'Equilibrium" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Elemental Ring Forces (T, T + dT, δW) on Thin Spherical '
                        'Dome</span></div><div class="sol-diagram-box"><img '
                        'src="/images/rcc/book/spherical_dome_rf_book.png" alt="Spherical Dome Reinforcement and Edge '
                        'Ring Beam Detail" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: Typical Spherical Dome Shell & Ring Beam Reinforcement '
                        'Detailing</span></div>\n'
                        '<div class="sol-heading">1. Equilibrium Derivation &amp; Membrane Stress Expressions (Dead '
                        'Load $w$):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Meridional Thrust ($T_1$ — Always '
                        'Compressive):</strong><br>&bull; Vertical load of dome cap above latitude angle $\\theta$: $W '
                        '= 2\\pi r^2 w (1 - \\cos\\theta)$.<br>&bull; Equating vertical component of ring thrust '
                        '$(2\\pi r \\sin\\theta) T_1 \\sin\\theta = W$:\n'
                        '    $$T_1 = \\frac{w r (1 - \\cos\\theta)}{\\sin^2\\theta} = \\frac{w r}{1 + \\cos\\theta} '
                        '\\implies \\text{Stress } = \\frac{w r}{t(1 + \\cos\\theta)}$$\n'
                        '    At crown ($\\theta = 0^\\circ$): $T_1 = \\frac{w r}{2}$. Remains strictly '
                        '<strong>compressive</strong> throughout.</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Circumferential / '
                        "Hoop Force ($T_2$ — Compression above $51^\\circ 49'$, Tension below):</strong><br>&bull; "
                        'From radial equilibrium of elemental ring $ABDC$:\n'
                        '    $$T_2 = w r \\left( \\cos\\theta - \\frac{1}{1 + \\cos\\theta} \\right) \\implies '
                        '\\text{Stress } = \\frac{w r}{t}\\left(\\cos\\theta - \\frac{1}{1 + \\cos\\theta}\\right)$$\n'
                        '    &bull; Zero hoop stress transition ($\\cos^2\\theta + \\cos\\theta - 1 = 0 \\implies '
                        "\\cos\\theta = 0.618$): occurs at <strong>$\\theta = 51^\\circ 49'$</strong>.<br>&bull; For "
                        "$\\theta < 51^\\circ 49'$: Hoop stress is <strong>Compressive</strong>; for $\\theta > "
                        "51^\\circ 49'$: Hoop stress becomes <strong>Tensile</strong>. [Safe]</li>\n"
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> Water tank roof domes keep '
                        '$\\theta \\le 45^\\circ$ so the entire dome stays under pure membrane compression, preventing '
                        'tensile cracking.</div>',
  'id': 'rcc_2019_q5_d',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO2', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (d)',
  'qno': 'Q.5 (d)',
  'question': 'Write the nature of stresses and their expressions in spherical dome due to dead load.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/spherical_dome_stresses.svg" alt="Spherical Dome '
              'Meridional and Hoop Stresses" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: Spherical Dome Stress Distribution — Meridional Compression (T1) & '
              'Hoop Transition at 51°49\'</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/spherical_dome_eq_book.png" alt="Spherical Dome Elemental Ring Equilibrium" '
              'class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Elemental Ring '
              'Forces (T, T + dT, δW) on Thin Spherical Dome</span></div><div class="sol-diagram-box"><img '
              'src="/images/rcc/book/spherical_dome_rf_book.png" alt="Spherical Dome Reinforcement and Edge Ring Beam '
              'Detail" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Typical '
              'Spherical Dome Shell & Ring Beam Reinforcement Detailing</span></div>\n'
              '<div class="sol-heading">1. Equilibrium Derivation &amp; Membrane Stress Expressions (Dead Load '
              '$w$):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Meridional Thrust ($T_1$ — Always '
              'Compressive):</strong><br>&bull; Vertical load of dome cap above latitude angle $\\theta$: $W = 2\\pi '
              'r^2 w (1 - \\cos\\theta)$.<br>&bull; Equating vertical component of ring thrust $(2\\pi r \\sin\\theta) '
              'T_1 \\sin\\theta = W$:\n'
              '    $$T_1 = \\frac{w r (1 - \\cos\\theta)}{\\sin^2\\theta} = \\frac{w r}{1 + \\cos\\theta} \\implies '
              '\\text{Stress } = \\frac{w r}{t(1 + \\cos\\theta)}$$\n'
              '    At crown ($\\theta = 0^\\circ$): $T_1 = \\frac{w r}{2}$. Remains strictly '
              '<strong>compressive</strong> throughout.</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Circumferential / Hoop Force '
              "($T_2$ — Compression above $51^\\circ 49'$, Tension below):</strong><br>&bull; From radial equilibrium "
              'of elemental ring $ABDC$:\n'
              '    $$T_2 = w r \\left( \\cos\\theta - \\frac{1}{1 + \\cos\\theta} \\right) \\implies \\text{Stress } = '
              '\\frac{w r}{t}\\left(\\cos\\theta - \\frac{1}{1 + \\cos\\theta}\\right)$$\n'
              '    &bull; Zero hoop stress transition ($\\cos^2\\theta + \\cos\\theta - 1 = 0 \\implies \\cos\\theta = '
              "0.618$): occurs at <strong>$\\theta = 51^\\circ 49'$</strong>.<br>&bull; For $\\theta < 51^\\circ 49'$: "
              "Hoop stress is <strong>Compressive</strong>; for $\\theta > 51^\\circ 49'$: Hoop stress becomes "
              '<strong>Tensile</strong>. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> Water tank roof domes keep $\\theta \\le '
              '45^\\circ$ so the entire dome stays under pure membrane compression, preventing tensile cracking.</div>',
  'topic': 'Nature of Stresses & Expressions in Spherical Domes',
  'topic_id': 'rcc_spherical_dome_stresses',
  'type': 'Theory',
  'unit': 2,
  'unit_name': 'Overhead Water Tanks & Intze Tanks',
  'year': 2019},
 {'bl': 'BL2',
  'cluster_id': 'rcc_grid_deflection_criteria',
  'co': 'CO4',
  'exam_session': 'Nov.-Dec. 2019',
  'figure_caption': None,
  'figure_image': None,
  'formatted_solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Grid '
                        'Slab Maximum Deflection Criteria IS 456" class="sol-diagram-img" loading="lazy" /><span '
                        'class="sol-diagram-caption">Figure: IS 456 Serviceability Deflection Check for Grid Floor '
                        'Ribs</span></div>\n'
                        '<div class="sol-heading">1. Deflection Limits &amp; Verification Criteria (IS 456 Cl. '
                        '23.2):</div>\n'
                        '<ul class="sol-list">\n'
                        '  <li><span class="sol-item-num">1.</span> <strong>Total Long-Term Deflection Limit:</strong> '
                        'Final deflection under all loads (including creep, shrinkage, and temperature) must not '
                        'exceed:\n'
                        '    $$\\delta_{total} \\le \\frac{\\text{Span}}{250}$$</li>\n'
                        '  <li><span class="sol-item-num">2.</span> <strong>Post-Partition / Finish Deflection '
                        'Limit:</strong> Deflection occurring after erection of partitions and application of finishes '
                        'must not exceed:\n'
                        '    $$\\delta_{fin} \\le \\frac{\\text{Span}}{350} \\quad \\text{or} \\quad 20\\text{ mm '
                        '(whichever is less)}$$</li>\n'
                        '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Theoretical Rib '
                        'Deflection &amp; $L/d$ Ratio:</strong> Short-span central rib deflection $\\delta = \\frac{5 '
                        'w_x L_x^4}{384 E_c I_{eff}}$ (where $E_c = 5000\\sqrt{f_{ck}}$ and $I_{eff}$ is cracked '
                        'transformed inertia), or satisfy modified basic $L/d$ ratio ($20\\text{–}24$) per IS 456 Fig. '
                        '4 &amp; Fig. 6. [Safe]</li>\n'
                        '</ul>\n'
                        '<div class="sol-example"><span class="example-tag">Eg</span> For a $12\\text{ m}$ grid span, '
                        'total deflection cannot exceed $12000/250 = 48\\text{ mm}$ and post-partition deflection is '
                        'capped at $20\\text{ mm}$.</div>',
  'id': 'rcc_2019_q5_e',
  'is_or': False,
  'marks': 2,
  'obe': {'bl': 'BL2', 'co': 'CO4', 'pi': '1.2.1'},
  'pi': '1.2.1',
  'q_no': 'Q.5 (e)',
  'qno': 'Q.5 (e)',
  'question': 'Explain the criteria to check the maximum deflection of grid slab.',
  'rep_count': '1x',
  'rep_frequency': '1 of 5 Papers',
  'repeat_multiplier': '1x',
  'repeated': False,
  'solution': '<div class="sol-diagram-box"><img src="/images/rcc/grid_rigorous_deflection.svg" alt="Grid Slab Maximum '
              'Deflection Criteria IS 456" class="sol-diagram-img" loading="lazy" /><span '
              'class="sol-diagram-caption">Figure: IS 456 Serviceability Deflection Check for Grid Floor '
              'Ribs</span></div>\n'
              '<div class="sol-heading">1. Deflection Limits &amp; Verification Criteria (IS 456 Cl. 23.2):</div>\n'
              '<ul class="sol-list">\n'
              '  <li><span class="sol-item-num">1.</span> <strong>Total Long-Term Deflection Limit:</strong> Final '
              'deflection under all loads (including creep, shrinkage, and temperature) must not exceed:\n'
              '    $$\\delta_{total} \\le \\frac{\\text{Span}}{250}$$</li>\n'
              '  <li><span class="sol-item-num">2.</span> <strong>Post-Partition / Finish Deflection Limit:</strong> '
              'Deflection occurring after erection of partitions and application of finishes must not exceed:\n'
              '    $$\\delta_{fin} \\le \\frac{\\text{Span}}{350} \\quad \\text{or} \\quad 20\\text{ mm (whichever is '
              'less)}$$</li>\n'
              '  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Theoretical Rib Deflection '
              '&amp; $L/d$ Ratio:</strong> Short-span central rib deflection $\\delta = \\frac{5 w_x L_x^4}{384 E_c '
              'I_{eff}}$ (where $E_c = 5000\\sqrt{f_{ck}}$ and $I_{eff}$ is cracked transformed inertia), or satisfy '
              'modified basic $L/d$ ratio ($20\\text{–}24$) per IS 456 Fig. 4 &amp; Fig. 6. [Safe]</li>\n'
              '</ul>\n'
              '<div class="sol-example"><span class="example-tag">Eg</span> For a $12\\text{ m}$ grid span, total '
              'deflection cannot exceed $12000/250 = 48\\text{ mm}$ and post-partition deflection is capped at '
              '$20\\text{ mm}$.</div>',
  'topic': 'Criteria for Maximum Deflection in Grid Slabs',
  'topic_id': 'rcc_grid_deflection_criteria',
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
