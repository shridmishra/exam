"""
Complete Verified Question Bank Dataset for Geotechnical Engineering - I (CE 31507 / CE 31517 / C31503)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester V / III Year B.Tech (4YDC).

Archive contains 92 verified questions across 4 examination papers:
  - April-May 2026 (20 questions)
  - April-May 2025 (20 questions)
  - April 2024 (25 questions)
  - April-May 2023 (27 questions)
"""

UNIT_NAMES = {
    1: "Soil Origin, Clay Minerals & Classification",
    2: "Phase Relationships, Index Properties & Consistency",
    3: "Permeability, Capillarity & Effective Stress",
    4: "Soil Compaction & Consolidation",
    5: "Stress Distribution in Soils",
}

SVG_CLAY_MINERALS = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/clay_minerals.jpg" alt="Crystal Structure of Kaolinite, Illite, and Montmorillonite Clay Minerals" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Structural Arrangement of Clay Minerals — Kaolinite (1:1), Illite (2:1), and Montmorillonite / Smectites (2:1)</span></div>"""

SVG_SOIL_STRUCTURES = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/soil_structures.svg" alt="Principal Soil Structures — Single-Grained, Honeycomb, Flocculent, and Dispersed" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Principal Soil Structures (Single-Grained, Honeycomb, Flocculent &amp; Dispersed)</span></div>"""

SVG_PLASTICITY_CHART = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/plasticity_chart_iscs.svg" alt="ISCS Plasticity Chart with A-line and U-line" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: ISCS Plasticity Chart showing A-Line, U-Line, CL-ML Dual Zone, and Low/Intermediate/High Compressibility Zones</span></div>"""

SVG_THREE_PHASE = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/three_phase.png" alt="Three-Phase Soil System Diagram" class="sol-diagram-img" loading="lazy" style="max-width:260px;" /><span class="sol-diagram-caption">Figure: Three-Phase Soil System (Air, Water, and Soil Solids)</span></div>"""

SVG_FALLING_HEAD = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/falling_head.png" alt="Falling Head Permeameter Apparatus" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Falling (Variable) Head Permeameter Test Apparatus</span></div>"""

SVG_SHEET_PILE = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/sheet_pile_flow_net.svg" alt="Flow Net Under Sheet Pile Wall" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Flow Net Around Sheet Pile Wall Embedded 3 m in 8 m Permeable Stratum</span></div>"""

SVG_EFFECTIVE_STRESS_2026 = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/effective_stress_profile_2026.svg" alt="Total, Neutral, and Effective Stress Distribution Profile" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Total Stress ($\sigma$), Pore Water Pressure ($u$), and Effective Stress ($\sigma'$) Profile (Case i)</span></div>"""

SVG_PROCTOR_ZAVL = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/proctor_zavl.jpg" alt="Proctor Compaction Curves and Zero Air Voids Line" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Soil Compaction Curves &amp; Zero Air Voids Line (S = 100%)</span></div>
<div class="sol-diagram-box"><img src="/images/geotech-1/proctor_energy.png" alt="Effect of Compactive Effort on OMC and MDD" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Effect of Increasing Compactive Effort on MDD and OMC</span></div>"""

SVG_PROCTOR_ENERGY = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/proctor_energy.png" alt="Effect of Compactive Effort on OMC and MDD" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Effect of Compactive Effort on Maximum Dry Density (MDD) and Optimum Moisture Content (OMC)</span></div>"""

SVG_CONTACT_PRESSURE = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/contact_pressure.svg" alt="Contact Pressure and Settlement Distribution Under Flexible and Rigid Footings" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Contact Pressure &amp; Settlement Profiles for Flexible and Rigid Footings on Clay &amp; Sand</span></div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Footing Rigidity</th><th>Soil Type</th><th>Contact Pressure Distribution</th><th>Settlement Profile</th></tr></thead><tbody><tr><td><strong>Flexible Footing</strong></td><td>Clay (Cohesive)</td><td>Uniform across base ($p = q$)</td><td>Non-uniform: maximum at center (dish/bowl shape)</td></tr><tr><td><strong>Flexible Footing</strong></td><td>Sand (Cohesionless)</td><td>Uniform across base ($p = q$)</td><td>Non-uniform: maximum at edges, minimum at center</td></tr><tr><td><strong>Rigid Footing</strong></td><td>Clay (Cohesive)</td><td>Minimum at center, high at edges</td><td>Uniform (flat)</td></tr><tr><td><strong>Rigid Footing</strong></td><td>Sand (Cohesionless)</td><td>Maximum (parabolic) at center, zero/min at edges</td><td>Uniform (flat)</td></tr></tbody></table></div>"""

SVG_ELOGP = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/preconsolidation_casagrande.svg" alt="Casagrande Construction on e-log p Curve" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Casagrande Graphical Construction on e–log p Curve for Preconsolidation Pressure ($\sigma'_c$)</span></div>"""

SVG_TIME_SETTLEMENT = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/casagrande_log_time.svg" alt="Casagrande Logarithm of Time Fitting Curve" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Casagrande Logarithm-of-Time Fitting Method (Dial Reading vs $\log_{10} t$)</span></div>"""

SVG_TAYLOR_SQRT = r"""<div class="sol-diagram-box"><img src="/images/geotech-1/taylor_sqrt_time.svg" alt="Taylor Square Root of Time Fitting Method" class="sol-diagram-img" loading="lazy" /><span class="sol-diagram-caption">Figure: Taylor's Square-Root-of-Time Fitting Method (Dial Reading vs $\sqrt{t}$)</span></div>"""

questions = [
    # =========================================================================
    # APRIL-MAY 2026 EXAMINATION (20 QUESTIONS)
    # =========================================================================
    {
        "id": "2026-Q1a",
        "year": "2026",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_iscs_classification_theory",
        "question": "What do you understand by the Soil Classification System? Briefly explain the basis of classification for coarse-grained and fine-grained soils with suitable examples.",
        "solution": r"""<div class="sol-heading">1. Meaning of Soil Classification System:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> A standardized system that groups soils with similar engineering behaviour and index properties into well-defined categories using grain-size distribution and Atterberg consistency limits, enabling reliable communication and preliminary design.</li>
</ul>
<div class="sol-heading">2. Basis of Classification (ISCS — IS 1498 / USCS):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse-Grained Soils (&gt;50% retained on 75 &mu;m IS sieve):</strong> Classified primarily by <strong>particle size distribution (gradation)</strong> and percentage of fines.<br>&bull; Subdivided into <strong>Gravels (G)</strong> if &gt;50% of coarse fraction is retained on $4.75\text{ mm}$ sieve, and <strong>Sands (S)</strong> if &gt;50% passes $4.75\text{ mm}$.<br>&bull; Clean (&lt;5% fines): graded via $C_u$ and $C_c$ into <strong>GW, SW</strong> (well-graded) or <strong>GP, SP</strong> (poorly graded).<br>&bull; Dirty (&gt;12% fines): classified by fines plasticity into <strong>GM, GC, SM, SC</strong>; 5–12% fines take dual symbols (e.g., <strong>SW-SC</strong>).<div class="sol-item-example"><span class="example-label">Example:</span> Well-graded sandy gravel with $C_u > 4$, $1 \le C_c \le 3$, and &lt;5% fines is classified as <strong>GW</strong>.</div></li>
  <li><span class="sol-item-num">2.</span> <strong>Fine-Grained Soils (&ge;50% passing 75 &mu;m IS sieve):</strong> Classified strictly by <strong>plasticity characteristics</strong> on Casagrande's <strong>Plasticity Chart</strong> ($w_L$ vs $I_p$).<br>&bull; Separated by the <strong>A-line</strong> ($I_p = 0.73(w_L - 20)$) into inorganic <strong>Clays (C)</strong> above A-line and <strong>Silts / Organic soils (M / O)</strong> below A-line.<br>&bull; ISCS subdivides compressibility into <strong>Low (L: $w_L < 35\%$)</strong>, <strong>Intermediate (I: $35\% \le w_L \le 50\%$)</strong>, and <strong>High (H: $w_L > 50\%$)</strong> (USCS uses only L and H split at $w_L = 50\%$).<div class="sol-item-example"><span class="example-label">Example:</span> Inorganic clay with $w_L = 58\%$ and $I_p = 32\%$ (above A-line, $w_L > 50\%$) is classified as <strong>CH</strong>.</div></li>
</ul>""",
    },
    {
        "id": "2026-Q1b",
        "year": "2026",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (b)",
        "marks": 4,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Plasticity Chart, A-Line & U-Line in Soil Classification",
        "cluster_id": "geo1_plasticity_chart",
        "question": "Explain the significance of the Plasticity Chart in soil classification. How are the A-line and U-line used to classify fine-grained soils?",
        "solution": SVG_PLASTICITY_CHART + r"""<div class="sol-heading">1. Significance of the Plasticity Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Beyond Particle Size:</strong> Fine-grained soils (&ge;50% passing $75\,\mu\text{m}$) cannot be distinguished by sieve size alone because clay mineral surface forces govern behaviour; Casagrande's chart plots <strong>Liquid Limit ($w_L$)</strong> on the x-axis against <strong>Plasticity Index ($I_p = w_L - w_P$)</strong> on the y-axis.</li>
  <li><span class="sol-item-num">2.</span> <strong>Engineering Correlation:</strong> Soils plotting at identical locations exhibit similar compressibility ($C_c$), dry strength, toughness near plastic limit, and permeability.</li>
  <li><span class="sol-item-num">3.</span> <strong>Compressibility Divisions (ISCS):</strong> Vertical boundaries divide fine soils into <strong>Low (L: $w_L < 35\%$)</strong>, <strong>Intermediate (I: $35\% \le w_L \le 50\%$)</strong>, and <strong>High (H: $w_L > 50\%$)</strong> compressibility classes (USCS splits only at $w_L = 50\%$).</li>
</ul>
<div class="sol-heading">2. Role of A-Line &amp; U-Line in Classification:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>A-Line ($I_p = 0.73(w_L - 20)$):</strong><br>&bull; <strong>Above A-Line:</strong> Inorganic clays (<strong>CL, CI, CH</strong>) — high dry strength, low dilatancy.<br>&bull; <strong>Below A-Line:</strong> Inorganic silts (<strong>ML, MI, MH</strong>) and organic silts/clays (<strong>OL, OI, OH</strong> — distinguished by dark colour, odour, and $w_L$ dropping &ge;30% upon oven drying).<br>&bull; <strong>Dual Zone ($4 \le I_p \le 7$ above A-line):</strong> Silty-clay border zone assigned dual symbol <strong>CL-ML</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>U-Line ($I_p = 0.9(w_L - 8)$):</strong><br>&bull; Represents the upper empirical bound for natural soils.<br>&bull; Any test point plotting <strong>above the U-line</strong> signals laboratory testing error or non-standard soil and requires re-testing.</li>
</ul>""",
    },
    {
        "id": "2026-Q1c",
        "year": "2026",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (c)",
        "marks": 7,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Clay Minerals (Kaolinite, Illite & Montmorillonite)",
        "cluster_id": "geo1_clay_minerals",
        "question": "Compare the characteristics of Kaolinite, Illite, and Montmorillonite clay minerals based on structural arrangement (with a neat sketch), type of bond, SSA, swelling behaviour, plasticity characteristics, and engineering implications (Comment on suitability).",
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">1. Structural &amp; Mineralogical Comparison:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Property</th><th>Kaolinite</th><th>Illite</th><th>Montmorillonite</th></tr></thead><tbody><tr><td>Structural Unit</td><td><strong>1 : 1</strong> (1 Silica tetrahedral + 1 Gibbsite octahedral sheet)</td><td><strong>2 : 1</strong> (1 Gibbsite sandwiched between 2 Silica sheets)</td><td><strong>2 : 1</strong> (1 Gibbsite sandwiched between 2 Silica sheets)</td></tr><tr><td>Basal Spacing</td><td>~7.2 Å (fixed, tight)</td><td>~10 Å (non-expanding)</td><td>&gt;14 Å (expands up to 100 Å)</td></tr><tr><td>Interlayer Bond</td><td>Strong <strong>Hydrogen bond</strong> + secondary valence</td><td>Moderate <strong>non-exchangeable K⁺ ionic bond</strong></td><td>Very weak <strong>van der Waals &amp; dipolar H₂O bond</strong></td></tr><tr><td>Isomorphous Substitution</td><td>Minimal / negligible</td><td>Partial ($\text{Si}^{4+} \to \text{Al}^{3+}$)</td><td>Extensive ($\text{Al}^{3+} \to \text{Mg}^{2+}$)</td></tr><tr><td>Specific Surface Area (SSA)</td><td>10 – 20 m²/g (Very low)</td><td>65 – 100 m²/g (Moderate)</td><td>600 – 800 m²/g (Extremely high)</td></tr><tr><td>Swelling &amp; Shrinkage</td><td>Negligible (Stable)</td><td>Low to moderate</td><td>Severe / Very high (Expansive)</td></tr><tr><td>Plasticity ($I_p$, Activity $A_c$)</td><td>Low ($w_L \approx 30–70\%$, $A_c \approx 0.3–0.5$)</td><td>Medium ($w_L \approx 60–120\%$, $A_c \approx 0.5–1.0$)</td><td>Very high ($w_L \approx 100–900\%$, $A_c \approx 1.0–7.0$)</td></tr></tbody></table></div>
<div class="sol-heading">2. Engineering Implications &amp; Suitability:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Kaolinite (China Clay):</strong> Highest permeability among clays, high angle of internal friction, low compressibility, and negligible volume change. <strong>Suitable</strong> for shallow foundations, stable embankments, highway subgrades, and ceramic manufacturing.</li>
  <li><span class="sol-item-num">2.</span> <strong>Illite:</strong> Intermediate permeability, shear strength, and compressibility; common in marine/alluvial clays and shales. <strong>Moderately suitable</strong> for earthworks and foundations with normal settlement and moisture checks.</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Montmorillonite (Bentonite / Black Cotton Soil):</strong> Huge diffuse double layer causes extreme swelling pressure on wetting, deep shrinkage cracks on drying, very low permeability, and very low shear strength. <strong>Unsuitable for untreated shallow foundations or pavements</strong> (requires lime stabilization, sand cushion, or under-reamed piles); ideal only as drilling mud, slurry cut-off trenches, and landfill impervious liners.</li>
</ul>""",
    },
    {
        "id": "2026-Q1c_OR",
        "year": "2026",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (c) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_sieve_iscs_activity_numerical",
        "question": "A mixed soil sample was sieve analysed with the following results: Sieve Size (mm): 20 | 10 | 4.75 | 2.00 | 0.425 | 0.075 | <0.075; % Passing: 100 | 90 | 75 | 58 | 40 | 22 | 22. For the fraction passing 0.075 mm: LL = 45%, PL = 20%. In-situ moisture content = 28%, bulk unit weight = 19.2 kN/m³, Gs = 2.70. (i) Classify the soil as per ISCS (ii) Compute gravel % and sand % (iii) Find Liquidity Index and Consistency Index (iv) Determine Activity of clay fraction if % finer than 0.002 mm is 16%.",
        "solution": r"""<div class="sol-heading">1. Particle Size Fractions (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Fines Content ($F$, passing $0.075\text{ mm}$):</strong> From given sieve data, $F = 22\%$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coarse Fraction ($C$, retained on $0.075\text{ mm}$):</strong><br>Formula: $C = 100 - F$<br>Substituting PYQ values: $C = 100 - 22 = \mathbf{78\%} > 50\% \implies$ <strong>Coarse-Grained Soil</strong>.</li>
  <li><span class="sol-item-num">3.</span> <strong>Gravel Fraction ($G$, retained on $4.75\text{ mm}$):</strong><br>Formula: $G = 100 - (\%\text{ passing } 4.75\text{ mm})$<br>Substituting PYQ values: $G = 100 - 75 = \mathbf{25\%}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Sand Fraction ($S_f$, between $4.75\text{ mm}$ and $0.075\text{ mm}$):</strong><br>Formula: $S_f = (\%\text{ passing } 4.75\text{ mm}) - F$<br>Substituting PYQ values: $S_f = 75 - 22 = \mathbf{53\%}$. (Check: $25\% + 53\% + 22\% = 100\%$.)</li>
</ul>
<div class="sol-heading">2. ISCS Classification (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Major Coarse Group:</strong> Since Sand ($53\%$) &gt; Gravel ($25\%$), primary group symbol is <strong>S (Sand)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Index &amp; Plasticity Chart Equations ($F = 22\% > 12\%$):</strong><br>Formulas: $$I_p = w_L - w_P, \qquad I_{p,\text{A-line}} = 0.73(w_L - 20), \qquad I_{p,\text{U-line}} = 0.90(w_L - 8)$$<br>Substituting PYQ values ($w_L = 45\%, w_P = 20\%$):<br>$$I_p = 45 - 20 = 25\%, \qquad I_{p,\text{A-line}} = 0.73(45 - 20) = 18.25\%, \qquad I_{p,\text{U-line}} = 0.90(45 - 8) = 33.3\%$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Classification Symbol:</strong> Since $I_p (25\%) > I_{p,\text{A-line}} (18.25\%)$ (and $< 33.3\%$, valid) with $35\% \le w_L = 45\% \le 50\%$, fines are intermediate-plasticity inorganic clay (<strong>CI</strong>) $\implies$ Soil is <strong>SC (Clayey Sand)</strong>.</li>
</ul>
<div class="sol-heading">3. Liquidity Index, Consistency Index, Activity &amp; In-Situ State (Parts iii &amp; iv):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquidity Index ($I_L$):</strong><br>Formula: $$I_L = \frac{w - w_P}{I_p}$$<br>Substituting PYQ values ($w = 28\%, w_P = 20\%, I_p = 25\%$):<br>$$I_L = \frac{28 - 20}{25} = \frac{8}{25} = \mathbf{0.32} \; (32\%)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong><br>Formula: $$I_C = \frac{w_L - w}{I_p}$$<br>Substituting PYQ values ($w_L = 45\%, w = 28\%, I_p = 25\%$):<br>$$I_C = \frac{45 - 28}{25} = \frac{17}{25} = \mathbf{0.68} \; (68\%) \quad (\text{Check: } I_L + I_C = 1.00)$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Activity of Clay Fraction ($A_c$):</strong><br>Formula: $$A_c = \frac{I_p}{\%\text{ clay finer than } 0.002\text{ mm}}$$<br>Substituting PYQ values ($I_p = 25\%, \%\text{ clay} = 16\%$):<br>$$A_c = \frac{25}{16} = \mathbf{1.5625} \quad (\text{Active clay, } A_c > 1.25)$$</li>
  <li><span class="sol-item-num">4.</span> <strong>In-Situ Phase State Check ($\gamma_t = 19.2\text{ kN/m}^3, w = 0.28, G_s = 2.70$):</strong><br>Formulas: $$\gamma_d = \frac{\gamma_t}{1 + w}, \qquad e = \frac{G_s \gamma_w}{\gamma_d} - 1, \qquad S = \frac{w G_s}{e}$$<br>Substituting PYQ values:<br>$$\gamma_d = \frac{19.2}{1 + 0.28} = 15.0\text{ kN/m}^3, \qquad e = \frac{2.70 \times 9.81}{15.0} - 1 = 0.766, \qquad S = \frac{0.28 \times 2.70}{0.766} = 98.7\%$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">ISCS: SC (Clayey Sand) | Gravel = 25%, Sand = 53% | LI = 0.32, CI = 0.68 | Activity = 1.56</span></li>
</ul>""",
    },
    {
        "id": "2026-Q2a",
        "year": "2026",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_consistency_limits_indices_theory",
        "question": "Explain the consistency limits of soil. What is the significance of the Plasticity Index and Liquidity Index in engineering practice?",
        "solution": r"""<div class="sol-heading">1. Atterberg Consistency Limits:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquid Limit ($w_L$):</strong> Minimum water content at which soil passes from the plastic state to the liquid state, possessing negligible shear strength ($\approx 2.7\text{ kPa}$; closes $12\text{ mm}$ groove in $25$ blows in Casagrande apparatus).</li>
  <li><span class="sol-item-num">2.</span> <strong>Plastic Limit ($w_P$):</strong> Minimum water content at which soil behaves plastically and just begins to crumble when rolled into a $3\text{ mm}$ diameter thread.</li>
  <li><span class="sol-item-num">3.</span> <strong>Shrinkage Limit ($w_S$):</strong> Maximum water content below which further drying produces no decrease in total soil volume (soil remains saturated at $w_S$).</li>
</ul>
<div class="sol-heading">2. Engineering Significance of $I_P$ and $I_L$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plasticity Index ($I_P = w_L - w_P$):</strong> Represents the range of water content over which soil remains plastic. Higher $I_P$ indicates higher clay fraction, higher compressibility, and higher swelling/shrinkage potential. Used in ISCS/USCS classification and empirical compression index ($C_c$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Liquidity Index ($I_L = \frac{w - w_P}{I_P}$):</strong> Compares natural in-situ water content ($w$) against Atterberg limits:<br>&bull; $I_L < 0$: Soil is in semi-solid/solid state (stiff, brittle).<br>&bull; $0 \le I_L \le 1$: Soil is in plastic state (soft to stiff clay).<br>&bull; $I_L > 1$: Natural moisture exceeds $w_L$ — soil liquefies on remolding (sensitive / quick clay hazard).</li>
</ul>""",
    },
    {
        "id": "2026-Q2b",
        "year": "2026",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (b)",
        "marks": 4,
        "type": "Derivation",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_derivations",
        "question": "Define soil and explain the three-phase system of soil. Derive expressions for void ratio, specific gravity, moisture content, and degree of saturation.",
        "solution": SVG_THREE_PHASE + r"""<div class="sol-heading">1. Definition of Soil &amp; Three-Phase System:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Soil:</strong> Unconsolidated accumulation of mineral particles formed by physical and chemical weathering of rocks, containing void spaces that may hold water, air, or both.</li>
  <li><span class="sol-item-num">2.</span> <strong>Three-Phase Model:</strong> Partially saturated soil consists of <strong>Solids ($V_s, W_s$)</strong>, <strong>Water ($V_w, W_w$)</strong>, and <strong>Air ($V_a, W_a \approx 0$)</strong>, so total volume $V = V_s + V_v = V_s + V_w + V_a$ and total weight $W = W_s + W_w$.</li>
</ul>
<div class="sol-heading">2. Fundamental Phase Definitions &amp; Derivations:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Void Ratio ($e$):</strong> Ratio of volume of voids to volume of solids:<br>$$e = \frac{V_v}{V_s} = \frac{V - V_s}{V_s} = \frac{n}{1 - n}, \qquad \text{and since } \gamma_d = \frac{G_s \gamma_w}{1 + e} \implies e = \frac{G_s \gamma_w}{\gamma_d} - 1$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Specific Gravity of Solids ($G_s$):</strong> Ratio of unit weight of solid mineral grains to unit weight of water:<br>$$G_s = \frac{\gamma_s}{\gamma_w} = \frac{W_s}{V_s \gamma_w}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Moisture / Water Content ($w$):</strong> Ratio of weight of pore water to dry weight of solids:<br>$$w = \frac{W_w}{W_s} = \frac{W - W_s}{W_s}$$</li>
  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Degree of Saturation ($S$) &amp; Fundamental Identity ($S e = w G_s$):</strong><br>$$S = \frac{V_w}{V_v} = \frac{W_w / \gamma_w}{e V_s} = \frac{w W_s}{e V_s \gamma_w} = \frac{w (G_s V_s \gamma_w)}{e V_s \gamma_w} = \frac{w G_s}{e}$$<span class="sol-badge-safe">All Phase Relations &amp; Se = wGs Derived</span></li>
</ul>""",
    },
    {
        "id": "2026-Q2c",
        "year": "2026",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (c)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_numerical",
        "question": "A cylindrical soil sample of 7.5 cm diameter and 15 cm height weighs 1.89 kg. After oven drying it weighs 1.65 kg. Specific gravity Gs = 2.67. Determine: (i) Bulk unit weight and dry unit weight, (ii) Void ratio and porosity, (iii) Degree of saturation and moisture content, (iv) Water content required for full saturation at the same void ratio.",
        "solution": r"""<div class="sol-heading">1. Sample Volume &amp; Unit Weights (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $D = 7.5\text{ cm}$, $H = 15\text{ cm}$, $M_t = 1.89\text{ kg} = 1890\text{ g}$, $M_s = 1.65\text{ kg} = 1650\text{ g}$, $G_s = 2.67$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Volume ($V$):</strong><br>Formula: $$V = \frac{\pi}{4} D^2 H$$<br>Substituting PYQ values:<br>$$V = \frac{\pi}{4} (7.5)^2 (15) = 662.68\text{ cm}^3 = 6.6268 \times 10^{-4}\text{ m}^3$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Bulk Density ($\rho_t$) &amp; Bulk Unit Weight ($\gamma_t$):</strong><br>Formulas: $$\rho_t = \frac{M_t}{V}, \qquad \gamma_t = \rho_t \cdot g$$<br>Substituting PYQ values:<br>$$\rho_t = \frac{1890}{662.68} = 2.852\text{ g/cm}^3 \implies \gamma_t = 2.852 \times 9.81 = \mathbf{27.98\text{ kN/m}^3}$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Dry Density ($\rho_d$) &amp; Dry Unit Weight ($\gamma_d$):</strong><br>Formulas: $$\rho_d = \frac{M_s}{V}, \qquad \gamma_d = \rho_d \cdot g$$<br>Substituting PYQ values:<br>$$\rho_d = \frac{1650}{662.68} = 2.490\text{ g/cm}^3 \implies \gamma_d = 2.490 \times 9.81 = \mathbf{24.43\text{ kN/m}^3}$$</li>
</ul>
<div class="sol-heading">2. Void Ratio, Porosity, Moisture Content &amp; Saturation (Parts ii, iii &amp; iv):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Void Ratio ($e$) &amp; Porosity ($n$):</strong><br>Formulas: $$e = \frac{G_s \rho_w}{\rho_d} - 1, \qquad n = \frac{e}{1 + e}$$<br>Substituting PYQ values ($\rho_w = 1.0\text{ g/cm}^3, G_s = 2.67$):<br>$$e = \frac{2.67 \times 1.0}{2.490} - 1 = 1.0723 - 1 = \mathbf{0.0723}, \qquad n = \frac{0.0723}{1 + 0.0723} = \mathbf{0.0674 \; (6.74\%)}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Moisture Content ($w$):</strong><br>Formula: $$w = \frac{M_t - M_s}{M_s}$$<br>Substituting PYQ values:<br>$$w = \frac{1.89 - 1.65}{1.65} = \frac{0.24}{1.65} = \mathbf{0.1455 \; (14.55\%)}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Degree of Saturation ($S$):</strong><br>Formula: $$S = \frac{w G_s}{e}$$<br>Substituting PYQ values:<br>$$S = \frac{0.1455 \times 2.67}{0.0723} = 5.37 \; (537\%)$$<br><strong>Exam Data Note:</strong> Physically $S \le 100\%$; $S > 100\%$ here results from an exam printing typo in diameter/mass (for $D = 10\text{ cm}$ instead of $7.5\text{ cm}$, $V = 1178.1\text{ cm}^3, \rho_d = 1.401\text{ g/cm}^3, e = 0.906, S = 42.9\%$).</li>
  <li><span class="sol-item-num">4.</span> <strong>Water Content for Full Saturation ($S = 1$) at Same Void Ratio:</strong><br>Formula: $$w_{\text{sat}} = \frac{S \cdot e}{G_s} = \frac{e}{G_s}$$<br>Substituting PYQ values ($e = 0.0723, G_s = 2.67$):<br>$$w_{\text{sat}} = \frac{0.0723}{2.67} = \mathbf{0.0271 \; (2.71\%)}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">γt = 27.98 kN/m³, γd = 24.43 kN/m³ | e = 0.0723, n = 6.74% | w = 14.55%, wsat = 2.71%</span></li>
</ul>""",
    },
    {
        "id": "2026-Q2c_OR",
        "year": "2026",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (c) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL3",
        "pi": "2.2.2",
        "topic": "Stokes' Law & Sedimentation (Hydrometer) Analysis",
        "cluster_id": "geo1_hydrometer_analysis_numerical",
        "question": "A hydrometer test is conducted on 50 g of soil (particles 0.075 mm to 0.002 mm) in a 1000 ml cylinder. At 4 minutes, hydrometer reading = 25 g/l; at 120 minutes, reading = 10 g/l. Gs = 2.65, temperature = 27°C, meniscus correction = +0.5 g/l. (i) Calculate the percentage of particles finer than 0.04 mm and 0.004 mm using Stokes' law. (ii) Classify the fine fraction based on the hydrometer analysis results.",
        "solution": r"""<div class="sol-heading">1. Corrected Hydrometer Readings &amp; Stokes' Law Basis:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Parameters:</strong> Dry soil mass $M_s = 50\text{ g}$, suspension volume $V = 1000\text{ ml} = 1\text{ litre}$, $G_s = 2.65$, $T = 27^\circ\text{C}$ (IS 2720 Part IV standard calibration temperature $\implies$ temperature correction $C_t = 0$; dispersing correction $C_d = 0$ as none specified), meniscus correction $C_m = +0.5\text{ g/l}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Stokes' Settling Velocity Formula:</strong><br>$$v = \frac{H_e}{t} = \frac{(G_s - 1)\gamma_w D^2}{18 \mu} \implies D = \sqrt{\frac{18 \mu H_e}{(G_s - 1)\gamma_w t}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Corrected Hydrometer Readings:</strong><br>Formula: $$R = R_h + C_m$$<br>Substituting PYQ values:<br>&bull; At $t_1 = 4\text{ min}$ ($D_1 = 0.04\text{ mm}$): $R_1 = 25 + 0.5 = \mathbf{25.5\text{ g/l}}$.<br>&bull; At $t_2 = 120\text{ min}$ ($D_2 = 0.004\text{ mm}$): $R_2 = 10 + 0.5 = \mathbf{10.5\text{ g/l}}$.</li>
</ul>
<div class="sol-heading">2. Percentage Finer Calculations (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formula for Percentage Finer ($N$) in $1000\text{ ml}$ Suspension:</strong><br>$$N(\%) = \frac{G_s}{G_s - 1} \times \frac{100}{M_s} \times R$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Percentage Finer than $0.04\text{ mm}$ ($t = 4\text{ min}$):</strong><br>Substituting PYQ values ($G_s = 2.65, M_s = 50\text{ g}, R_1 = 25.5\text{ g/l}$):<br>$$N_{0.04} = \frac{2.65}{2.65 - 1} \times \frac{100}{50} \times 25.5 = 3.2121 \times 25.5 = \mathbf{81.91\%}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Percentage Finer than $0.004\text{ mm}$ ($t = 120\text{ min}$):</strong><br>Substituting PYQ values ($R_2 = 10.5\text{ g/l}$):<br>$$N_{0.004} = \frac{2.65}{2.65 - 1} \times \frac{100}{50} \times 10.5 = 3.2121 \times 10.5 = \mathbf{33.73\%}$$</li>
</ul>
<div class="sol-heading">3. Classification of Fine Fraction (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Size Distribution Breakdown:</strong> Since the entire $50\text{ g}$ sample lies in $0.075\text{ mm} - 0.002\text{ mm}$:<br>&bull; Coarse silt ($0.075 - 0.04\text{ mm}$): $100 - 81.91 = 18.09\%$.<br>&bull; Medium-to-fine silt ($0.04 - 0.004\text{ mm}$): $81.91 - 33.73 = 48.18\%$.<br>&bull; Total silt fraction dominates ($\sim 66.3\%$), with $\sim 33.7\%$ in the fine silt / clay-size range ($<0.004\text{ mm}$).</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">N(0.04 mm) = 81.91%, N(0.004 mm) = 33.73% | Predominantly Silty Fine Soil (~66% Silt)</span></li>
</ul>""",
    },
    {
        "id": "2026-Q3a",
        "year": "2026",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Capillary Rise & Surface Tension in Soils",
        "cluster_id": "geo1_permeability_seepage_capillary_diff",
        "question": "Distinguish between the permeability, seepage, and capillary action.",
        "solution": r"""<div class="sol-heading">Comparison of Permeability, Seepage &amp; Capillary Action:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Parameter</th><th>Permeability ($k$)</th><th>Seepage</th><th>Capillary Action</th></tr></thead><tbody><tr><td>Physical Meaning</td><td>Intrinsic soil property measuring ease of water flow through interconnected pores.</td><td>Actual flow process of gravitational water through soil under a hydraulic gradient.</td><td>Upward rise of water above the water table into small soil pores against gravity.</td></tr><tr><td>Driving Force</td><td>Soil pore geometry &amp; fluid properties ($k \propto D_{10}^2 \gamma_w / \mu$).</td><td>Hydraulic head difference ($\Delta h$, gradient $i = \Delta h / L$).</td><td>Surface tension ($T_s$) at air–water–solid meniscus interface.</td></tr><tr><td>Pore Water Pressure</td><td>Soil property (independent of $u$).</td><td>Positive pore water pressure ($u > 0$).</td><td>Negative pore pressure / tension ($u = -\gamma_w h_c < 0$).</td></tr><tr><td>Effect on Effective Stress</td><td>Governs rate of pore pressure dissipation (consolidation).</td><td>Exerts seepage force $j = i \gamma_w$ (reduces $\sigma'$ in upward flow, increases in downward flow).</td><td>Increases effective stress ($\sigma' = \sigma + \gamma_w h_c$) — produces apparent cohesion.</td></tr></tbody></table></div>""",
    },
    {
        "id": "2026-Q3b",
        "year": "2026",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (b)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_falling_head_numerical",
        "question": "A falling head permeability test was conducted on a fine-grained soil sample. The sample cross-sectional area was 20 cm² and length 12 cm. The standpipe area was 1.0 cm². The head fell from 45 cm to 20 cm in 6 minutes. Determine the coefficient of permeability. Also, calculate the seepage velocity if the porosity of the soil is 0.40 and the hydraulic gradient is 0.65.",
        "solution": r"""<div class="sol-heading">1. Coefficient of Permeability ($k$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $A = 20\text{ cm}^2$, $L = 12\text{ cm}$, $a = 1.0\text{ cm}^2$, $h_1 = 45\text{ cm}$, $h_2 = 20\text{ cm}$, $t = 6\text{ min} = 360\text{ s}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Falling Head Formula:</strong><br>$$k = \frac{a L}{A t} \ln\left(\frac{h_1}{h_2}\right)$$<br>Substituting PYQ values:<br>$$k = \frac{1.0 \times 12}{20 \times 360} \ln\left(\frac{45}{20}\right) = \frac{12}{7200} \times 0.81093 = \mathbf{1.352 \times 10^{-3}\text{ cm/s}}$$</li>
</ul>
<div class="sol-heading">2. Darcy Velocity ($v$) &amp; Seepage Velocity ($v_s$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Darcy (Superficial) Velocity ($v$):</strong><br>Formula: $$v = k \cdot i$$<br>Substituting PYQ values ($k = 1.3516 \times 10^{-3}\text{ cm/s}, i = 0.65$):<br>$$v = (1.3516 \times 10^{-3}) \times 0.65 = 8.785 \times 10^{-4}\text{ cm/s}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Seepage (Actual) Velocity ($v_s$):</strong><br>Formula: $$v_s = \frac{v}{n}$$<br>Substituting PYQ values ($n = 0.40$):<br>$$v_s = \frac{8.785 \times 10^{-4}}{0.40} = \mathbf{2.196 \times 10^{-3}\text{ cm/s}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">k = 1.352 × 10⁻³ cm/s | Seepage Velocity vs = 2.196 × 10⁻³ cm/s</span></li>
</ul>""",
    },
    {
        "id": "2026-Q3c",
        "year": "2026",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (c)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_darcy_law_seepage",
        "question": "What is Darcy's law? What are the different assumptions? A soil stratum 5 m thick has porosity n = 0.36. A constant head permeability test on a sample (diameter 10 cm, length 20 cm) recorded a flow of 45 ml in 3 minutes under a head of 35 cm. (i) Determine the coefficient of permeability from the test data. (ii) Calculate the seepage velocity and actual (true) velocity of flow through the stratum at a hydraulic gradient = 0.6.",
        "solution": r"""<div class="sol-heading">1. Darcy's Law &amp; Assumptions:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Statement:</strong> For laminar flow through saturated homogeneous soil, discharge velocity $v$ is directly proportional to the hydraulic gradient $i$: $v = k \cdot i$ and $q = k \cdot i \cdot A$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Assumptions of Darcy's Law:</strong><br>&bull; Flow is strictly <strong>laminar</strong> (Reynolds number $R_e \le 1$; valid for fine gravels, sands, silts, and clays).<br>&bull; Soil is <strong>100% saturated</strong>, homogeneous, and isotropic.<br>&bull; Flow is steady-state, fluid is incompressible, and soil skeleton is rigid (void ratio remains constant during flow).</li>
</ul>
<div class="sol-heading">2. Constant Head Permeability Calculation (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data &amp; Cross-Sectional Area ($A$):</strong> $D = 10\text{ cm}$, $L = 20\text{ cm}$, $Q = 45\text{ cm}^3$, $t = 3\text{ min} = 180\text{ s}$, $h = 35\text{ cm}$.<br>Formula: $$A = \frac{\pi}{4} D^2$$<br>Substituting PYQ values: $$A = \frac{\pi}{4}(10)^2 = 78.54\text{ cm}^2$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Permeability ($k$):</strong><br>Formula: $$k = \frac{Q L}{A h t}$$<br>Substituting PYQ values:<br>$$k = \frac{45 \times 20}{78.54 \times 35 \times 180} = \frac{900}{494802} = \mathbf{1.819 \times 10^{-3}\text{ cm/s}}$$</li>
</ul>
<div class="sol-heading">3. Discharge Velocity &amp; Actual Seepage Velocity (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Discharge (Superficial) Velocity ($v$):</strong><br>Formula: $$v = k \cdot i$$<br>Substituting PYQ values ($k = 1.819 \times 10^{-3}\text{ cm/s}, i = 0.6$):<br>$$v = (1.819 \times 10^{-3}) \times 0.6 = \mathbf{1.091 \times 10^{-3}\text{ cm/s}}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Actual / Seepage Velocity ($v_s$):</strong> Water flows only through interconnected pore area ($n A$):<br>Formula: $$v_s = \frac{v}{n}$$<br>Substituting PYQ values ($n = 0.36$):<br>$$v_s = \frac{1.091 \times 10^{-3}}{0.36} = \mathbf{3.032 \times 10^{-3}\text{ cm/s}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">k = 1.819 × 10⁻³ cm/s | v = 1.091 × 10⁻³ cm/s, Actual Seepage vs = 3.032 × 10⁻³ cm/s</span></li>
</ul>""",
    },
    {
        "id": "2026-Q3c_OR",
        "year": "2026",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (c) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Effective Stress Profile & Quick Sand Phenomenon",
        "cluster_id": "geo1_subsoil_effective_stress_numerical",
        "question": "A soil deposit consists of a 3 m dry sand layer (bulk unit weight = 18 kN/m³) over a 5 m saturated clay layer (sat. unit weight = 20 kN/m³, Gs = 2.68, e = 0.72). The water table is at the top of the clay layer. (i) Compute total stress, pore water pressure, and effective stress at the base of the sand layer and at the base of the clay layer, draw the pressure distribution. (ii) If the water table rises to the ground surface, determine the change in effective stress at the base of the clay and sand. (iii) Comment on the case when the water table rises above the ground surface.",
        "solution": SVG_EFFECTIVE_STRESS_2026 + r"""<div class="sol-heading">1. Governing Stress Formulas &amp; Case (i) — Water Table at $z = 3\text{ m}$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Equations:</strong> $$\sigma = \sum \gamma_i \Delta z_i, \qquad u = \gamma_w h_w, \qquad \sigma' = \sigma - u \quad (\gamma_w = 9.81\text{ kN/m}^3)$$</li>
</ul>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Depth $z$ (m)</th><th>Total Stress $\sigma$ (kPa)</th><th>Pore Pressure $u$ (kPa)</th><th>Effective Stress $\sigma' = \sigma - u$ (kPa)</th></tr></thead><tbody><tr><td><strong>0.0 m (GL)</strong></td><td>$0$</td><td>$0$</td><td><strong>0.00 kPa</strong></td></tr><tr><td><strong>3.0 m (Base of Sand)</strong></td><td>$18 \times 3 = 54.00$</td><td>$0$</td><td><strong>54.00 kPa</strong></td></tr><tr><td><strong>8.0 m (Base of Clay)</strong></td><td>$54.00 + (20 \times 5) = 154.00$</td><td>$9.81 \times 5 = 49.05$</td><td><strong>104.95 kPa</strong></td></tr></tbody></table></div>
<div class="sol-heading">2. Case (ii) — Water Table Rises to Ground Surface ($z = 0\text{ m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Saturated Unit Weight of Sand ($\gamma_{\text{sat,sand}}$):</strong> Since dry sand has $\gamma_d = 18\text{ kN/m}^3$, assuming typical quartz $G_s = 2.65$:<br>Formulas: $$1 + e = \frac{G_s \gamma_w}{\gamma_d}, \qquad \gamma_{\text{sat}} = \frac{(G_s + e)\gamma_w}{1 + e}, \qquad \gamma' = \gamma_{\text{sat}} - \gamma_w$$<br>Substituting PYQ values:<br>$$1 + e = \frac{2.65 \times 9.81}{18} = 1.4443 \implies e = 0.4443 \implies \gamma_{\text{sat,sand}} = \frac{(2.65 + 0.4443) \times 9.81}{1.4443} = 21.02\text{ kN/m}^3$$<br>(Effective submerged unit weight $\gamma'_{\text{sand}} = 21.02 - 9.81 = 11.21\text{ kN/m}^3$.)</li>
  <li><span class="sol-item-num">2.</span> <strong>At Base of Sand ($z = 3\text{ m}$):</strong><br>Formulas: $\sigma = \gamma_{\text{sat,sand}} z$, $\quad u = \gamma_w z$, $\quad \sigma'_{\text{new}} = \sigma - u$, $\quad \Delta \sigma' = \sigma'_{\text{new}} - \sigma'_{\text{old}}$.<br>Substituting PYQ values:<br>&bull; $\sigma = 21.02 \times 3 = 63.06\text{ kPa}$, $\quad u = 3 \times 9.81 = 29.43\text{ kPa}$<br>&bull; $\sigma'_{\text{new}} = 63.06 - 29.43 = 33.63\text{ kPa} \implies \Delta \sigma' = 33.63 - 54.00 = \mathbf{-20.37\text{ kPa}}$ (decreases).</li>
  <li><span class="sol-item-num">3.</span> <strong>At Base of Clay ($z = 8\text{ m}$):</strong><br>Formula: $\sigma'_{\text{new}} = \sigma'_{\text{sand base}} + (\gamma_{\text{sat,clay}} - \gamma_w) H_{\text{clay}}$.<br>Substituting PYQ values:<br>&bull; $\sigma'_{\text{new}} = 33.63 + 5(20 - 9.81) = 84.58\text{ kPa} \implies \Delta \sigma' = 84.58 - 104.95 = \mathbf{-20.37\text{ kPa}}$ (decreases identically).</li>
</ul>
<div class="sol-heading">3. Case (iii) — Water Table Rises Above Ground Surface (Submerged):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Zero Net Change in Effective Stress ($\Delta\sigma' = 0$):</strong> If standing water of height $h_w$ floods above ground level, total stress increases by $\Delta\sigma = +\gamma_w h_w$ and pore water pressure increases identically by $\Delta u = +\gamma_w h_w$, leaving $\sigma' = (\sigma + \gamma_w h_w) - (u + \gamma_w h_w)$ completely unchanged.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Case(i): σ'=54.00, 104.95 kPa | Case(ii): Δσ' = -20.37 kPa | Case(iii): Δσ' = 0 (no effect)</span></li>
</ul>""",
    },
    {
        "id": "2026-Q4a",
        "year": "2026",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_primary_vs_secondary_consolidation",
        "question": "Explain the phenomenon of consolidation. Distinguish between primary and secondary consolidation.",
        "solution": r"""<div class="sol-heading">1. Phenomenon of Consolidation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Consolidation is the gradual, time-dependent reduction in volume (settlement) of a saturated fine-grained soil under a sustained static load, caused by the slow expulsion of pore water from the voids and progressive transfer of stress from pore water pressure ($u$) to effective stress ($\sigma'$).</li>
</ul>
<div class="sol-heading">2. Primary vs Secondary Consolidation:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Aspect</th><th>Primary Consolidation</th><th>Secondary Consolidation (Creep)</th></tr></thead><tbody><tr><td>Governing Mechanism</td><td>Expulsion of excess pore water pressure ($u$) from soil voids.</td><td>Plastic readjustment and viscous creep of clay mineral particles and adsorbed water films.</td></tr><tr><td>Effective Stress State</td><td>Occurs while excess pore pressure $u$ dissipates and $\sigma'$ increases.</td><td>Occurs at <strong>constant effective stress</strong> after $u = 0$ ($100\%$ primary consolidation complete).</td></tr><tr><td>Dominant Soil Type</td><td>Inorganic saturated clays and silts.</td><td>Highly plastic clays, organic soils, and peat.</td></tr><tr><td>Controlling Parameter</td><td>Compression index ($C_c$) and coefficient of consolidation ($C_v$).</td><td>Secondary compression index ($C_\alpha$).</td></tr></tbody></table></div>""",
    },
    {
        "id": "2026-Q4b",
        "year": "2026",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)",
        "marks": 4,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL3",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_proctor_energy_zavl",
        "question": "Describe the Standard Proctor compaction test procedure. Explain with a labelled diagram how compaction energy affects OMC and MDD. What is the Zero Air Voids line and how is it plotted?",
        "solution": SVG_PROCTOR_ZAVL + r"""<div class="sol-heading">1. Standard Proctor Test Procedure (IS 2720 Part VII):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Apparatus:</strong> Cylindrical mould of $1000\text{ cm}^3$ volume ($100\text{ mm}$ dia $\times$ $127.3\text{ mm}$ height) with detachable collar, and a $2.6\text{ kg}$ rammer with $310\text{ mm}$ free fall.</li>
  <li><span class="sol-item-num">2.</span> <strong>Procedure:</strong> Mix air-dried soil (&lt;20 mm) thoroughly with water; compact in <strong>3 equal layers</strong> with <strong>25 uniformly distributed blows per layer</strong> (compactive energy $\approx 593.5\text{ kJ/m}^3$). Trim level, weigh compacted soil to get $\gamma_t$, take sample for water content $w$, compute $\gamma_d = \frac{\gamma_t}{1+w}$, and repeat for 5–6 increasing moisture contents to plot $\gamma_d$ vs $w$ and locate peak <strong>MDD</strong> and <strong>OMC</strong>.</li>
</ul>
<div class="sol-heading">2. Effect of Compaction Energy &amp; Zero Air Voids Line (ZAVL):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Effect of Compactive Effort:</strong> Increasing compactive energy (e.g., Heavy/Modified Proctor at $\approx 2700\text{ kJ/m}^3$) shifts the compaction peak upward and to the left — <strong>MDD increases</strong> and <strong>OMC decreases</strong>; the locus of peaks forms the <strong>Line of Optimums</strong> roughly parallel to ZAVL.</li>
  <li><span class="sol-item-num">2.</span> <strong>Zero Air Voids Line (ZAVL):</strong> Theoretical upper boundary representing $100\%$ saturation ($S = 1.0$, $n_a = 0$); no compaction curve can cross to the right of ZAVL. Plotted by choosing 4–5 water contents ($w$) for known $G_s$:<br>$$\gamma_{d,\text{ZAV}} = \frac{G_s \gamma_w}{1 + w G_s}$$</li>
</ul>""",
    },
    {
        "id": "2026-Q4c",
        "year": "2026",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL4",
        "pi": "2.2.2",
        "topic": "Consolidation Settlement & Time-Rate Calculations",
        "cluster_id": "geo1_consolidation_time_rate",
        "question": "A saturated clay layer of 8 m thickness (drained on both sides) has the following properties: Initial void ratio e₀ = 0.85, Compression index Cc = 0.30, Coefficient of consolidation Cv = 0.025 cm²/s. The current effective overburden pressure is 90 kPa and it is expected to increase by 60 kPa due to a new construction. (i) Calculate the total primary consolidation settlement. (ii) Determine the time required to achieve 50%, 70%, and 90% consolidation.",
        "solution": r"""<div class="sol-heading">1. Primary Consolidation Settlement (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $H_0 = 8\text{ m} = 8000\text{ mm}$, $e_0 = 0.85$, $C_c = 0.30$, $\sigma'_0 = 90\text{ kPa}$, $\Delta \sigma' = 60\text{ kPa} \implies \sigma'_1 = \sigma'_0 + \Delta\sigma' = 90 + 60 = 150\text{ kPa}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Primary Settlement ($S_c$):</strong><br>Formula: $$S_c = \frac{C_c H_0}{1 + e_0} \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_0}\right)$$<br>Substituting PYQ values:<br>$$S_c = \frac{0.30 \times 8000}{1 + 0.85} \log_{10}\left(\frac{150}{90}\right) = 1297.30 \times 0.22185 = \mathbf{287.80\text{ mm}}$$</li>
</ul>
<div class="sol-heading">2. Time Required for 50%, 70%, and 90% Consolidation (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Drainage Path ($d$) &amp; Time Equations:</strong> Double drainage (both sides) gives $d = \frac{H_0}{2} = \frac{800\text{ cm}}{2} = 400\text{ cm}$, with $C_v = 0.025\text{ cm}^2/\text{s}$.<br>Formulas: $$T_v = \begin{cases} \frac{\pi}{4} U^2 & (U \le 60\%) \\ 1.781 - 0.933\log_{10}(100 - U\%) & (U > 60\%) \end{cases}, \qquad t = \frac{T_v d^2}{C_v}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>For $U = 50\%$ ($U \le 60\%$):</strong><br>Substituting PYQ values: $T_{50} = \frac{\pi}{4}(0.50)^2 = 0.1963 \approx 0.197$<br>$$t_{50} = \frac{0.197 \times (400)^2}{0.025} = 1,260,800\text{ s} = \mathbf{14.59\text{ days}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>For $U = 70\%$ ($U > 60\%$):</strong><br>Substituting PYQ values: $T_{70} = 1.781 - 0.933\log_{10}(100 - 70) = 0.403$<br>$$t_{70} = \frac{0.403 \times (400)^2}{0.025} = 2,579,200\text{ s} = \mathbf{29.85\text{ days}}$$</li>
  <li><span class="sol-item-num">4.</span> <strong>For $U = 90\%$ ($U > 60\%$):</strong><br>Substituting PYQ values: $T_{90} = 1.781 - 0.933\log_{10}(100 - 90) = 0.848$<br>$$t_{90} = \frac{0.848 \times (400)^2}{0.025} = 5,427,200\text{ s} = \mathbf{62.81\text{ days}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Sc = 287.80 mm | t₅₀ = 14.59 days, t₇₀ = 29.85 days, t₉₀ = 62.81 days</span></li>
</ul>""",
    },
    {
        "id": "2026-Q4c_OR",
        "year": "2026",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c) OR",
        "marks": 7,
        "type": "Derivation",
        "co": "CO4",
        "bl": "BL5",
        "pi": "1.3.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_terzaghi_consolidation_theory_derivation",
        "question": "Derive Terzaghi's one-dimensional differential equation of consolidation from first principles, stating all assumptions clearly. Explain the concept of degree of consolidation and the pressure-void ratio relationship. How is the Pressure Void Ratio (e-log p) curve used to determine the compression index Cc and pre-consolidation pressure? Illustrate with a neat sketch.",
        "solution": SVG_ELOGP + r"""<div class="sol-heading">1. Assumptions of Terzaghi's 1D Consolidation Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil is homogeneous, isotropic, and $100\%$ saturated; soil mineral grains and pore water are incompressible.</li>
  <li><span class="sol-item-num">2.</span> Both water drainage and soil compression are strictly one-dimensional (vertical).</li>
  <li><span class="sol-item-num">3.</span> Darcy's law is valid throughout consolidation, with constant $k$, $m_v$, and $C_v$ over the load increment.</li>
  <li><span class="sol-item-num">4.</span> Void ratio varies linearly with effective stress ($\Delta e = -a_v \Delta\sigma'$) for small increments; secondary compression is neglected.</li>
</ul>
<div class="sol-heading">2. Derivation of 1D Consolidation Differential Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Continuity of Pore Water Flow:</strong> Consider a saturated soil element of unit plan area ($A = 1$) and thickness $dz$. By Darcy's law, vertical velocity $v = -k \frac{\partial h}{\partial z} = -\frac{k}{\gamma_w}\frac{\partial u}{\partial z}$. Net rate of water leaving the element is:<br>$$\text{Outflow} - \text{Inflow} = \frac{\partial v}{\partial z}\,dz = -\frac{k}{\gamma_w}\frac{\partial^2 u}{\partial z^2}\,dz$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Rate of Void Volume Decrease:</strong> Since total stress $\sigma$ is constant, $\Delta\sigma' = -\Delta u$ and $\Delta V_v = \frac{\Delta e}{1+e_0}dz = -m_v \Delta u \, dz$. Thus, rate of volume decrease is:<br>$$-\frac{\partial V_v}{\partial t} = -\frac{1}{1+e_0}\frac{\partial e}{\partial t}\,dz = -m_v \frac{\partial u}{\partial t}\,dz$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Governing PDE:</strong> Equating net water outflow rate to rate of volume decrease gives:<br>$$-\frac{k}{\gamma_w}\frac{\partial^2 u}{\partial z^2}\,dz = -m_v \frac{\partial u}{\partial t}\,dz \implies \frac{\partial u}{\partial t} = C_v \frac{\partial^2 u}{\partial z^2}, \qquad \text{where } C_v = \frac{k}{m_v \gamma_w}$$</li>
</ul>
<div class="sol-heading">3. Degree of Consolidation, $e$–$\sigma'$ &amp; $e$–$\log p$ Curve Usage:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Degree of Consolidation ($U$):</strong> Local consolidation ratio $U_z = 1 - \frac{u_z}{u_i}$, and average degree of consolidation across the stratum $U = \frac{S_t}{S_c} = f(T_v)$ where $T_v = \frac{C_v t}{d^2}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Pressure–Void Ratio Relationship:</strong> Plotting equilibrium void ratio $e$ against effective pressure $\sigma'$ gives coefficient of compressibility $a_v = -\frac{\Delta e}{\Delta \sigma'}$ and volume compressibility $m_v = \frac{a_v}{1+e_0}$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Compression Index ($C_c$) from $e$–$\log p$:</strong> Slope of the linear virgin compression line:<br>$$C_c = \frac{e_1 - e_2}{\log_{10}(\sigma'_2 / \sigma'_1)}$$</li>
  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Casagrande Pre-Consolidation Pressure ($\sigma'_c$):</strong> Locate point of maximum curvature ($A$) $\to$ draw horizontal line ($AB$) and tangent ($AC$) $\to$ draw angle bisector ($AD$) $\to$ extend straight virgin line backward to intersect bisector ($E$) $\to$ abscissa of $E$ gives $\sigma'_c$.<span class="sol-badge-safe">Terzaghi PDE Derived &amp; Casagrande Method Explained</span></li>
</ul>""",
    },
    {
        "id": "2026-Q5a",
        "year": "2026",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Elastic Theory Assumptions (Boussinesq vs Westergaard)",
        "cluster_id": "geo1_elastic_theory_boussinesq_westergaard",
        "question": "State the assumptions of Boussinesq's theory for stress distribution in soil. How does the Westergaard theory differ from Boussinesq's theory, and when is it more applicable?",
        "solution": r"""<div class="sol-heading">1. Assumptions of Boussinesq's Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil mass is <strong>semi-infinite</strong> (bounded above by a horizontal plane and extending infinitely laterally and downward).</li>
  <li><span class="sol-item-num">2.</span> Soil is <strong>homogeneous</strong> and <strong>isotropic</strong> (identical $E$ and $\nu$ in all directions).</li>
  <li><span class="sol-item-num">3.</span> Soil is <strong>linearly elastic</strong> (obeys Hooke's law; small strains allow superposition).</li>
  <li><span class="sol-item-num">4.</span> Soil is <strong>weightless</strong> and initially unstressed prior to load application.</li>
</ul>
<div class="sol-heading">2. Boussinesq vs Westergaard Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Key Difference:</strong> Boussinesq assumes an <strong>isotropic</strong> medium allowing lateral deformation, whereas Westergaard models an elastic soil reinforced by closely spaced, infinitesimally thin rigid horizontal sheets permitting <strong>vertical strain only (zero lateral strain)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Applicability:</strong> Westergaard is more realistic for <strong>horizontally stratified / layered sedimentary deposits</strong> (alternating sand and clay seams). For $r/z < 1.5$, Westergaard predicts lower stress than Boussinesq (at $r=0$: $I_W = \frac{1}{2\pi} = 0.159$ vs $I_B = \frac{3}{2\pi} = 0.478$ for $\nu=0$).</li>
</ul>""",
    },
    {
        "id": "2026-Q5b",
        "year": "2026",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (b)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Newmark's Influence Chart",
        "cluster_id": "geo1_newmark_influence_chart",
        "question": "Explain the construction and use of Newmark's influence chart for estimating vertical stress below an irregularly shaped loaded area. A Newmark's chart with 200 squares is used; 52 squares fall under a loaded area exerting 180 kPa uniform pressure. Find the vertical stress increment at the point of interest.",
        "solution": r"""<div class="sol-heading">1. Construction &amp; Use of Newmark's Influence Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Mathematical Basis:</strong> Derived from Boussinesq's uniformly loaded circular area equation:<br>$$\frac{\sigma_z}{q} = 1 - \frac{1}{\left[1 + (r/z)^2\right]^{3/2}} \implies \frac{r}{z} = \sqrt{\left(1 - \frac{\sigma_z}{q}\right)^{-2/3} - 1}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Chart Construction:</strong> Draw $10$ concentric circles for stress ratios $\sigma_z/q = 0.1, 0.2, \dots, 0.9$ (giving $r/z = 0.270, 0.401, 0.518, \dots, 1.908$) using a chosen unit length $AB$ to represent depth $z$. Divide into $20$ radial sectors to form $10 \times 20 = 200$ equal-influence blocks ($I_f = 1/200 = 0.005$).</li>
  <li><span class="sol-item-num">3.</span> <strong>Procedure to Use:</strong> Trace the footing plan to a scale where scale line $AB$ equals target depth $z$; place the point of interest at chart center; count enclosed blocks $N_a$ and evaluate $\sigma_z = I_f \cdot N_a \cdot q$.</li>
</ul>
<div class="sol-heading">2. Vertical Stress Calculation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Influence Factor ($I_f$):</strong><br>Formula: $$I_f = \frac{1}{N_{\text{total}}}$$<br>Substituting PYQ values ($N_{\text{total}} = 200$):<br>$$I_f = \frac{1}{200} = 0.005$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Vertical Stress Increment ($\sigma_z$):</strong><br>Formula: $$\sigma_z = I_f \cdot N_a \cdot q$$<br>Substituting PYQ values ($N_a = 52, q = 180\text{ kPa}$):<br>$$\sigma_z = 0.005 \times 52 \times 180 = \mathbf{46.80\text{ kPa}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = 46.80 kPa</span></li>
</ul>""",
    },
    {
        "id": "2026-Q5c",
        "year": "2026",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (c)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Vertical Stress Under Circular & Rectangular Loaded Areas",
        "cluster_id": "geo1_rectangular_footing_2_to_1",
        "question": "A rectangular footing 4 m × 2 m carries a uniformly distributed load of 150 kN/m². Calculate the vertical stress increment at a point 3 m directly below the centre of the footing using: (i) Boussinesq's equation (ii) 2:1 approximation method. Compare the two results and comment on the difference. Also, determine the stress at the same depth below the corner of the footing using Boussinesq's method.",
        "solution": r"""<div class="sol-heading">1. Boussinesq's Corner Influence Factor (Newmark's Formula):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Influence Factor ($m = b/z$, $n = l/z$):</strong><br>$$I = \frac{1}{4\pi}\left[\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+m^2n^2+1} \cdot \frac{m^2+n^2+2}{m^2+n^2+1} + \tan^{-1}\!\left(\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+1-m^2n^2}\right)\right]$$</li>
</ul>
<div class="sol-heading">2. Stress Below Centre of Footing (Parts i &amp; ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Boussinesq's Method (4 Equal Quadrants):</strong> Divide $B \times L = 2\text{ m} \times 4\text{ m}$ into 4 equal quadrants meeting at the centre:<br>Formulas: $$b = \frac{B}{2}, \quad l = \frac{L}{2}, \quad m = \frac{b}{z}, \quad n = \frac{l}{z}, \qquad \sigma_{z,\text{centre}} = 4 \cdot I_{\text{quad}} \cdot q$$<br>Substituting PYQ values ($B = 2\text{ m}, L = 4\text{ m}, z = 3\text{ m}, q = 150\text{ kN/m}^2$):<br>&bull; $b = \frac{2}{2} = 1\text{ m}, \quad l = \frac{4}{2} = 2\text{ m} \implies m = \frac{1}{3} = 0.3333, \quad n = \frac{2}{3} = 0.6667 \implies I_{\text{quad}} = 0.07322$<br>&bull; $\sigma_{z,\text{centre}} = 4 \times 0.07322 \times 150 = \mathbf{43.93\text{ kPa}}$</li>
  <li><span class="sol-item-num">2.</span> <strong>2 : 1 Approximate Method:</strong><br>Formula: $$\sigma_{z,2:1} = \frac{q \cdot B \cdot L}{(B + z)(L + z)}$$<br>Substituting PYQ values:<br>$$\sigma_{z,2:1} = \frac{150 \times 2 \times 4}{(2 + 3)(4 + 3)} = \frac{1200}{35} = \mathbf{34.29\text{ kPa}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Comparison &amp; Explanation:</strong> Boussinesq gives $43.93\text{ kPa}$, whereas the 2:1 method gives $34.29\text{ kPa}$ ($\approx 22\%$ lower). The 2:1 approximation spreads the load uniformly across an enlarged rectangle $(B+z)(L+z)$, yielding the <strong>average</strong> stress over that horizontal plane, whereas Boussinesq captures the true concentrated peak directly beneath the footing centre.</li>
</ul>
<div class="sol-heading">3. Stress Below Corner of Footing:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Corner Dimensions &amp; Stress Formula:</strong><br>Formulas: $$m = \frac{B}{z}, \qquad n = \frac{L}{z}, \qquad \sigma_{z,\text{corner}} = I_{\text{corner}} \cdot q$$<br>Substituting PYQ values ($B = 2\text{ m}, L = 4\text{ m}, z = 3\text{ m}$):<br>&bull; $m = \frac{2}{3} = 0.6667, \quad n = \frac{4}{3} = 1.3333 \implies I_{\text{corner}} = 0.15611$<br>&bull; $\sigma_{z,\text{corner}} = 0.15611 \times 150 = \mathbf{23.42\text{ kPa}}$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Centre: Boussinesq = 43.93 kPa, 2:1 = 34.29 kPa | Corner: 23.42 kPa</span></li>
</ul>""",
    },
    {
        "id": "2026-Q5c_OR",
        "year": "2026",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (c) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "2.2.2",
        "topic": "Boussinesq Point & Line Load Superposition Numericals",
        "cluster_id": "geo1_boussinesq_line_point_superposition",
        "question": "A line load of 80 kN/m acts on the ground surface. A point load of 200 kN acts at 2 m from the line load. Determine the resultant vertical stress at a point P located at 2.5 m depth and 1 m horizontal distance from the line load (in the plane containing both loads). Use Boussinesq's equations for both loads and superimpose the results.",
        "solution": r"""<div class="sol-heading">1. Stress Due to Line Load ($q' = 80\text{ kN/m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Coordinates Relative to Line Load:</strong> Depth $z = 2.5\text{ m}$, perpendicular horizontal distance $x = 1.0\text{ m}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Line Load Stress ($\sigma_{z,\text{line}}$):</strong><br>Formula: $$\sigma_{z,\text{line}} = \frac{2 q'}{\pi} \frac{z^3}{(x^2 + z^2)^2}$$<br>Substituting PYQ values:<br>$$\sigma_{z,\text{line}} = \frac{2 \times 80}{\pi} \times \frac{2.5^3}{(1.0^2 + 2.5^2)^2} = 50.930 \times \frac{15.625}{(7.25)^2} = \mathbf{15.14\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">2. Stress Due to Point Load ($Q = 200\text{ kN}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Boussinesq Point Load Equation:</strong><br>$$\sigma_{z,\text{point}} = \frac{3 Q}{2 \pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Case A — Point $P$ Lies Between Line Load &amp; Point Load ($r = 2.0 - 1.0 = 1.0\text{ m}$):</strong><br>Substituting PYQ values ($Q = 200\text{ kN}, z = 2.5\text{ m}, r = 1.0\text{ m}$):<br>$$\sigma_{z,\text{point}} = \frac{3 \times 200}{2\pi (2.5)^2} \left[\frac{1}{1 + (1.0/2.5)^2}\right]^{5/2} = 15.279 \times (1.16)^{-2.5} = \mathbf{10.54\text{ kPa}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Case B — Point $P$ Lies on Opposite Side of Line Load ($r = 2.0 + 1.0 = 3.0\text{ m}$):</strong><br>Substituting PYQ values ($r = 3.0\text{ m}$):<br>$$\sigma_{z,\text{point}} = \frac{3 \times 200}{2\pi (2.5)^2} \left[\frac{1}{1 + (3.0/2.5)^2}\right]^{5/2} = 15.279 \times (2.44)^{-2.5} = \mathbf{1.64\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">3. Principle of Superposition:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Resultant Vertical Stress Formula:</strong> $\sigma_z = \sigma_{z,\text{line}} + \sigma_{z,\text{point}}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Substituting PYQ Values:</strong><br>&bull; Case A (Between Loads): $\sigma_z = 15.14 + 10.54 = \mathbf{25.68\text{ kPa}}$.<br>&bull; Case B (Opposite Side): $\sigma_z = 15.14 + 1.64 = \mathbf{16.78\text{ kPa}}$.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = 25.68 kPa (between loads) | 16.78 kPa (opposite side)</span></li>
</ul>""",
    },

    # =========================================================================
    # APRIL-MAY 2025 EXAMINATION (20 QUESTIONS)
    # =========================================================================
    {
        "id": "2025-Q1a",
        "year": "2025",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.1 (a)",
        "marks": 3,
        "type": "Derivation",
        "co": "CO1",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_derivations",
        "question": "Describe the three-phase diagram of soil and derive the relationship between void ratio and porosity. How void ratio is useful in geotechnical engineering?",
        "solution": SVG_THREE_PHASE + r"""<div class="sol-heading">1. Three-Phase Diagram of Soil:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Phase Representation:</strong> A natural partially saturated soil mass comprises three distinct constituents arranged in an idealized block diagram: <strong>Soil Solids</strong> ($V_s, W_s$), <strong>Pore Water</strong> ($V_w, W_w$), and <strong>Pore Air</strong> ($V_a, W_a \approx 0$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Volume &amp; Weight:</strong> Total void volume $V_v = V_w + V_a$, total volume $V = V_s + V_v$, and total weight $W = W_s + W_w$. Fully saturated ($V_a = 0$) and completely dry ($V_w = 0$) soils simplify to two-phase systems.</li>
</ul>
<div class="sol-heading">2. Derivation of Relationship Between Void Ratio ($e$) and Porosity ($n$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definitions:</strong> $e = \frac{V_v}{V_s}$ and $n = \frac{V_v}{V}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Express $n$ in terms of $e$:</strong> Substitute $V = V_s + V_v$:<br>$$n = \frac{V_v}{V_s + V_v} = \frac{V_v / V_s}{1 + V_v / V_s} = \mathbf{\frac{e}{1 + e}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Express $e$ in terms of $n$:</strong> Rearranging $n(1 + e) = e \implies n = e(1 - n)$:<br>$$e = \mathbf{\frac{n}{1 - n}}$$</li>
</ul>
<div class="sol-heading">3. Usefulness of Void Ratio in Geotechnical Engineering:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Invariable Reference Base ($V_s$):</strong> Unlike porosity ($n$, based on changing total volume $V$), void ratio ($e$) divides by constant solid volume $V_s$, making $\Delta e$ directly proportional to volumetric strain during consolidation ($\frac{\Delta H}{H_0} = \frac{\Delta e}{1 + e_0}$).</li>
  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Engineering Indicators:</strong> Directly governs soil permeability, compressibility, shear strength, critical hydraulic gradient ($i_c = \frac{G_s - 1}{1 + e}$), and relative density ($I_D$) of sands.<span class="sol-badge-safe">n = e/(1+e), e = n/(1-n) Derived</span></li>
</ul>""",
    },
    {
        "id": "2025-Q1b",
        "year": "2025",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (b)",
        "marks": 5,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Clay Minerals (Kaolinite, Illite & Montmorillonite)",
        "cluster_id": "geo1_clay_minerals",
        "question": "Compare the structural characteristics of Kaolinite, Illite, and Montmorillonite clay minerals. How do these characteristics affect their engineering behavior?",
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">1. Comparison of Structural Characteristics:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Characteristic</th><th>Kaolinite</th><th>Illite</th><th>Montmorillonite</th></tr></thead><tbody><tr><td>Layer Structure</td><td><strong>1 : 1</strong> (1 Silica + 1 Gibbsite sheet)</td><td><strong>2 : 1</strong> (1 Gibbsite between 2 Silica sheets)</td><td><strong>2 : 1</strong> (1 Gibbsite between 2 Silica sheets)</td></tr><tr><td>Basal Spacing</td><td>~7.2 Å (tightly stacked)</td><td>~10 Å</td><td>&gt;14 Å (swells up to 100 Å)</td></tr><tr><td>Interlayer Bond</td><td>Strong <strong>Hydrogen bond</strong></td><td>Moderate <strong>K⁺ ionic bond</strong></td><td>Very weak <strong>van der Waals &amp; dipolar H₂O bond</strong></td></tr><tr><td>Isomorphous Substitution</td><td>Negligible</td><td>Moderate ($\text{Si}^{4+} \to \text{Al}^{3+}$)</td><td>High ($\text{Al}^{3+} \to \text{Mg}^{2+}$)</td></tr><tr><td>Specific Surface Area</td><td>10 – 20 m²/g</td><td>65 – 100 m²/g</td><td>600 – 800 m²/g</td></tr></tbody></table></div>
<div class="sol-heading">2. Effect on Engineering Behavior:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Kaolinite:</strong> Strong hydrogen bonds prevent water entry between sheets, resulting in thick platy crystals, low plasticity ($A_c \approx 0.4$), negligible swelling/shrinkage, higher permeability, and high shear strength — ideal for foundations and embankments.</li>
  <li><span class="sol-item-num">2.</span> <strong>Illite:</strong> Potassium ($\text{K}^+$) ions restrict interlayer expansion, yielding intermediate plasticity ($A_c \approx 0.5–1.0$), moderate compressibility, and moderate shear strength.</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Montmorillonite:</strong> Weak interlayer bonds and huge SSA attract thick adsorbed water layers, causing extreme swelling on wetting, severe cracking on drying, very low permeability, and very low shear strength (e.g., Black Cotton Soil; requires lime stabilization or deep foundations).</li>
</ul>""",
    },
    {
        "id": "2025-Q1c",
        "year": "2025",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (c)",
        "marks": 6,
        "type": "Numerical",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_sieve_iscs_activity_numerical",
        "question": "A mixed soil sample was tested in the laboratory with the following sieve analysis results: Sieve Size (mm): 20 | 10 | 4.75 | 2.00 | 0.425 | 0.075 | <0.075; % Passing: 100 | 92 | 78 | 65 | 48 | 26 | 26. For the fraction passing 0.075 mm sieve, the liquid limit was 42% and plastic limit was 18%. The soil has an in-situ moisture content of 22% and in-situ bulk unit weight of 19.8 kN/m³. The specific gravity of soil is 2.72. (i) Classify this soil as per ISCS (ii) compute the gravel and sand % (iii) find out the liquidity and consistency index (iv) Determine the activity of the clay fraction if the percentage of particles smaller than 0.002 mm is 14%.",
        "solution": r"""<div class="sol-heading">1. Gravel, Sand &amp; Fines Percentages (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Fines Fraction ($F$, passing $0.075\text{ mm}$):</strong> From given sieve data, $F = \mathbf{26\%}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coarse Fraction ($C$, retained on $0.075\text{ mm}$):</strong><br>Formula: $C = 100 - F$<br>Substituting PYQ values: $C = 100 - 26 = \mathbf{74\%} > 50\% \implies$ <strong>Coarse-Grained Soil</strong>.</li>
  <li><span class="sol-item-num">3.</span> <strong>Gravel Percentage ($G$, retained on $4.75\text{ mm}$):</strong><br>Formula: $G = 100 - (\%\text{ passing } 4.75\text{ mm})$<br>Substituting PYQ values: $G = 100 - 78 = \mathbf{22\%}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Sand Percentage ($S_f$, between $4.75\text{ mm}$ and $0.075\text{ mm}$):</strong><br>Formula: $S_f = (\%\text{ passing } 4.75\text{ mm}) - F$<br>Substituting PYQ values: $S_f = 78 - 26 = \mathbf{52\%}$. (Check: $22\% + 52\% + 26\% = 100\%$.)</li>
</ul>
<div class="sol-heading">2. ISCS Soil Classification (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Major Coarse Fraction:</strong> Since Sand ($52\%$) &gt; Gravel ($22\%$), the primary group symbol is <strong>S (Sand)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Index &amp; Plasticity Chart Equations ($F = 26\% > 12\%$):</strong><br>Formulas: $$I_p = w_L - w_P, \qquad I_{p,\text{A-line}} = 0.73(w_L - 20), \qquad I_{p,\text{U-line}} = 0.90(w_L - 8)$$<br>Substituting PYQ values ($w_L = 42\%, w_P = 18\%$):<br>$$I_p = 42 - 18 = 24\%, \qquad I_{p,\text{A-line}} = 0.73(42 - 20) = 16.06\%, \qquad I_{p,\text{U-line}} = 0.90(42 - 8) = 30.6\%$$</li>
  <li><span class="sol-item-num">3.</span> <strong>ISCS Symbol:</strong> Since $I_p (24\%) > I_{p,\text{A-line}} (16.06\%)$ (below U-line $30.6\%$) and $35\% \le w_L = 42\% \le 50\%$, fines are intermediate-plasticity inorganic clay (<strong>CI</strong>) $\implies$ Soil is <strong>SC (Clayey Sand)</strong>.</li>
</ul>
<div class="sol-heading">3. Liquidity Index, Consistency Index &amp; Activity (Parts iii &amp; iv):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquidity Index ($I_L$):</strong><br>Formula: $$I_L = \frac{w - w_P}{I_p}$$<br>Substituting PYQ values ($w = 22\%, w_P = 18\%, I_p = 24\%$):<br>$$I_L = \frac{22 - 18}{24} = \frac{4}{24} = \mathbf{0.167} \; (16.67\%)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong><br>Formula: $$I_C = \frac{w_L - w}{I_p}$$<br>Substituting PYQ values ($w_L = 42\%, w = 22\%, I_p = 24\%$):<br>$$I_C = \frac{42 - 22}{24} = \frac{20}{24} = \mathbf{0.833} \; (83.33\%) \quad (\text{Check: } I_L + I_C = 1.00)$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Activity of Clay Fraction ($A_c$):</strong><br>Formula: $$A_c = \frac{I_p}{\%\text{ clay } (< 0.002\text{ mm})}$$<br>Substituting PYQ values ($I_p = 24\%, \%\text{ clay} = 14\%$):<br>$$A_c = \frac{24}{14} = \mathbf{1.714} \quad (\text{Active clay, } A_c > 1.25)$$</li>
  <li><span class="sol-item-num">4.</span> <strong>In-Situ Phase Verification ($\gamma_t = 19.8\text{ kN/m}^3, w = 0.22, G_s = 2.72$):</strong><br>Formulas: $$\gamma_d = \frac{\gamma_t}{1 + w}, \qquad e = \frac{G_s \gamma_w}{\gamma_d} - 1, \qquad S = \frac{w G_s}{e}$$<br>Substituting PYQ values:<br>$$\gamma_d = \frac{19.8}{1 + 0.22} = 16.23\text{ kN/m}^3, \qquad e = \frac{2.72 \times 9.81}{16.23} - 1 = 0.644, \qquad S = \frac{0.22 \times 2.72}{0.644} = 92.9\%$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">ISCS: SC (Clayey Sand) | Gravel = 22%, Sand = 52% | LI = 0.167, CI = 0.833 | Activity = 1.714</span></li>
</ul>""",
    },
    {
        "id": "2025-Q2a",
        "year": "2025",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_consistency_limits_indices_theory",
        "question": "Discuss consistency of soil.",
        "solution": r"""<div class="sol-heading">1. Meaning of Soil Consistency:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Consistency denotes the relative ease with which a cohesive fine-grained soil can be deformed (firmness, softness, or fluidity), governed primarily by its water content and clay mineral adsorbed water films.</li>
</ul>
<div class="sol-heading">2. Four Consistency States &amp; Atterberg Boundaries:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Solid State ($w < w_S$):</strong> Soil is hard, brittle, and undergoes no further volume decrease on drying; separated from semi-solid state by <strong>Shrinkage Limit ($w_S$)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Semi-Solid State ($w_S \le w < w_P$):</strong> Soil cracks on remolding; separated from plastic state by <strong>Plastic Limit ($w_P$)</strong> ($3\text{ mm}$ rolled thread crumbles).</li>
  <li><span class="sol-item-num">3.</span> <strong>Plastic State ($w_P \le w < w_L$):</strong> Soil can be molded into any shape without cracking or rupturing; plasticity range is quantified by $I_p = w_L - w_P$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Liquid State ($w \ge w_L$):</strong> Soil flows like a viscous fluid with negligible shear strength ($\approx 2.7\text{ kPa}$); boundary is <strong>Liquid Limit ($w_L$)</strong>.</li>
</ul>
<div class="sol-heading">3. Engineering Quantification:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Consistency Index ($I_C = \frac{w_L - w}{I_p}$) &amp; Liquidity Index ($I_L = \frac{w - w_P}{I_p}$):</strong> Classify natural field stiffness ($I_C > 1$: very stiff; $0.5 < I_C < 0.75$: medium; $I_C < 0$: liquid/quick clay).</li>
</ul>""",
    },
    {
        "id": "2025-Q2b",
        "year": "2025",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.2 (b)",
        "marks": 3,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Plasticity Chart, A-Line & U-Line in Soil Classification",
        "cluster_id": "geo1_plasticity_chart",
        "question": "Explain the significance of the Plasticity Chart in soil classification. How are A-line and U-line used to classify fine-grained soils?",
        "solution": SVG_PLASTICITY_CHART + r"""<div class="sol-heading">1. Significance of the Plasticity Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Classification of Fine Soils:</strong> Plots Liquid Limit ($w_L$) against Plasticity Index ($I_p = w_L - w_P$) to differentiate clays, silts, and organic soils whose particle sizes are too small for sieve differentiation.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compressibility &amp; Behaviour Prediction:</strong> Vertical lines ($w_L = 35\%$ and $50\%$ in ISCS) divide compressibility into <strong>Low (L)</strong>, <strong>Intermediate (I)</strong>, and <strong>High (H)</strong> zones; toughness and dry strength increase with $I_p$.</li>
</ul>
<div class="sol-heading">2. Use of A-Line &amp; U-Line:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>A-Line ($I_p = 0.73(w_L - 20)$):</strong><br>&bull; Plots <strong>above A-line</strong> $\implies$ Inorganic clays (<strong>CL, CI, CH</strong>).<br>&bull; Plots <strong>below A-line</strong> $\implies$ Inorganic silts (<strong>ML, MI, MH</strong>) or organic soils (<strong>OL, OI, OH</strong>).<br>&bull; Dual zone ($4 \le I_p \le 7$ above A-line) $\implies$ <strong>CL-ML</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>U-Line ($I_p = 0.9(w_L - 8)$):</strong> Upper empirical boundary for natural soils; test data plotting above the U-line indicate erroneous lab measurements and must be re-tested.</li>
</ul>""",
    },
    {
        "id": "2025-Q2c",
        "year": "2025",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (c)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_numerical",
        "question": "A cylindrical soil sample of 10 cm diameter and 15 cm height weighs 2.65 kg in its natural state. After oven drying, it weighs 2.32 kg. The specific gravity of soil is 2.68. Calculate: (i) Bulk density, dry density, and void ratio (ii) Degree of saturation and moisture content (iii) determine the water content required for full saturation at same void ratio.",
        "solution": r"""<div class="sol-heading">1. Sample Volume, Densities &amp; Void Ratio (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $D = 10\text{ cm}$, $H = 15\text{ cm}$, $M_t = 2.65\text{ kg} = 2650\text{ g}$, $M_s = 2.32\text{ kg} = 2320\text{ g}$, $G_s = 2.68$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Volume ($V$):</strong><br>Formula: $$V = \frac{\pi}{4} D^2 H$$<br>Substituting PYQ values:<br>$$V = \frac{\pi}{4}(10)^2(15) = \mathbf{1178.10\text{ cm}^3}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Bulk Density ($\rho_t$):</strong><br>Formula: $$\rho_t = \frac{M_t}{V}$$<br>Substituting PYQ values:<br>$$\rho_t = \frac{2650}{1178.10} = \mathbf{2.249\text{ g/cm}^3} \quad (\gamma_t = \rho_t \cdot g = 22.07\text{ kN/m}^3)$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Dry Density ($\rho_d$):</strong><br>Formula: $$\rho_d = \frac{M_s}{V}$$<br>Substituting PYQ values:<br>$$\rho_d = \frac{2320}{1178.10} = \mathbf{1.969\text{ g/cm}^3} \quad (\gamma_d = \rho_d \cdot g = 19.32\text{ kN/m}^3)$$</li>
  <li><span class="sol-item-num">5.</span> <strong>Void Ratio ($e$):</strong><br>Formula: $$e = \frac{G_s \rho_w}{\rho_d} - 1$$<br>Substituting PYQ values ($\rho_w = 1.0\text{ g/cm}^3, G_s = 2.68$):<br>$$e = \frac{2.68 \times 1.0}{1.9693} - 1 = 1.3609 - 1 = \mathbf{0.3609}$$</li>
</ul>
<div class="sol-heading">2. Moisture Content, Degree of Saturation &amp; Full Saturation Moisture (Parts ii &amp; iii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Moisture Content ($w$):</strong><br>Formula: $$w = \frac{M_t - M_s}{M_s}$$<br>Substituting PYQ values:<br>$$w = \frac{2.65 - 2.32}{2.32} = \frac{0.33}{2.32} = \mathbf{0.1422 \; (14.22\%)}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Degree of Saturation ($S$):</strong><br>Formula: $$S = \frac{w G_s}{e}$$<br>Substituting PYQ values:<br>$$S = \frac{0.14224 \times 2.68}{0.3609} = 1.0563 \; (105.63\%)$$<br><strong>Physical Note:</strong> Since $S$ cannot exceed $100\%$ physically, the sample is <strong>fully saturated ($S \approx 100\%$)</strong> and the slight $5.6\%$ excess reflects minor rounding/inconsistency in the given exam figures.</li>
  <li><span class="sol-item-num">3.</span> <strong>Water Content for Full Saturation ($S = 1$) at Same Void Ratio:</strong><br>Formula: $$w_{\text{sat}} = \frac{S \cdot e}{G_s} = \frac{e}{G_s}$$<br>Substituting PYQ values ($e = 0.3609, G_s = 2.68$):<br>$$w_{\text{sat}} = \frac{0.3609}{2.68} = \mathbf{0.1347 \; (13.47\%)}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">ρt = 2.249 g/cm³, ρd = 1.969 g/cm³, e = 0.3609 | w = 14.22%, S = 100% (calc 105.6%) | wsat = 13.47%</span></li>
</ul>""",
    },
    {
        "id": "2025-Q2d",
        "year": "2025",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (d)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL3",
        "pi": "2.2.2",
        "topic": "Stokes' Law & Sedimentation (Hydrometer) Analysis",
        "cluster_id": "geo1_hydrometer_analysis_numerical",
        "question": "A soil sample contains particles ranging from 0.075 mm to 0.002 mm in diameter. A hydrometer test is conducted on 50 g of this soil in a 1000 ml sedimentation cylinder. At 2 minutes after the start of sedimentation, the hydrometer reading is 28 g/l, and at 60 minutes, it is 12 g/l. Given that the specific gravity of soil particles is 2.65, temperature is 27°C, and the meniscus correction is +0.5 g/l: Calculate the percentage of particles finer than 0.03 mm and 0.005 mm using Stokes' law.",
        "solution": r"""<div class="sol-heading">1. Corrected Hydrometer Readings &amp; Stokes' Law Basis:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Parameters:</strong> $M_s = 50\text{ g}$, $V = 1000\text{ ml} = 1\text{ litre}$, $G_s = 2.65$, $T = 27^\circ\text{C}$ (IS 2720 Part IV standard calibration temperature $\implies$ temperature correction $C_t = 0$; dispersing correction $C_d = 0$ as not given), meniscus correction $C_m = +0.5\text{ g/l}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Stokes' Law Settling Diameter Formula:</strong><br>$$v = \frac{H_e}{t} = \frac{(G_s - 1)\gamma_w D^2}{18 \mu} \implies D = \sqrt{\frac{18 \mu H_e}{(G_s - 1)\gamma_w t}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Corrected Hydrometer Readings:</strong><br>Formula: $$R = R_h + C_m$$<br>Substituting PYQ values:<br>&bull; At $t_1 = 2\text{ min}$ ($D_1 = 0.03\text{ mm}$): $R_1 = 28 + 0.5 = \mathbf{28.5\text{ g/l}}$.<br>&bull; At $t_2 = 60\text{ min}$ ($D_2 = 0.005\text{ mm}$): $R_2 = 12 + 0.5 = \mathbf{12.5\text{ g/l}}$.</li>
</ul>
<div class="sol-heading">2. Percentage Finer Calculations:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formula for Percentage Finer ($N$) in $1000\text{ ml}$ Suspension:</strong><br>$$N(\%) = \frac{G_s}{G_s - 1} \times \frac{100}{M_s} \times R$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Percentage Finer than $0.03\text{ mm}$ ($t = 2\text{ min}$):</strong><br>Substituting PYQ values ($G_s = 2.65, M_s = 50\text{ g}, R_1 = 28.5\text{ g/l}$):<br>$$N_{0.03} = \frac{2.65}{2.65 - 1} \times \frac{100}{50} \times 28.5 = 3.2121 \times 28.5 = \mathbf{91.55\%}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Percentage Finer than $0.005\text{ mm}$ ($t = 60\text{ min}$):</strong><br>Substituting PYQ values ($R_2 = 12.5\text{ g/l}$):<br>$$N_{0.005} = \frac{2.65}{2.65 - 1} \times \frac{100}{50} \times 12.5 = 3.2121 \times 12.5 = \mathbf{40.15\%}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">N(0.03 mm) = 91.55% | N(0.005 mm) = 40.15%</span></li>
</ul>""",
    },
    {
        "id": "2025-Q3a",
        "year": "2025",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)",
        "marks": 2,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_darcy_law_seepage",
        "question": "A soil sample has a coefficient of permeability of 4.5 × 10⁻⁴ cm/s. Calculate the seepage velocity when the hydraulic gradient is 0.75. Assume the porosity of the soil is 0.38.",
        "solution": r"""<div class="sol-heading">Seepage Velocity Calculation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $k = 4.5 \times 10^{-4}\text{ cm/s}$, $i = 0.75$, $n = 0.38$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Darcy (Discharge) Velocity ($v$):</strong><br>Formula: $$v = k \cdot i$$<br>Substituting PYQ values:<br>$$v = (4.5 \times 10^{-4}) \times 0.75 = 3.375 \times 10^{-4}\text{ cm/s}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Seepage (Actual Pore) Velocity ($v_s$):</strong><br>Formula: $$v_s = \frac{v}{n}$$<br>Substituting PYQ values:<br>$$v_s = \frac{3.375 \times 10^{-4}}{0.38} = \mathbf{8.882 \times 10^{-4}\text{ cm/s}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Seepage Velocity vs = 8.882 × 10⁻⁴ cm/s</span></li>
</ul>""",
    },
    {
        "id": "2025-Q3b",
        "year": "2025",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (b)",
        "marks": 3,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_darcy_law_seepage",
        "question": "What do you understand by seepage pressure in soils, and how does it affect the effective stress?",
        "solution": r"""<div class="sol-heading">1. Seepage Pressure &amp; Seepage Force:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> When water percolates through soil pores, it exerts a viscous frictional drag on the soil grains in the direction of flow. The resulting hydraulic pressure transferred to the soil skeleton under head loss $h$ is called <strong>seepage pressure ($p_s = h \gamma_w$)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Seepage Force per Unit Volume ($j$):</strong> Over flow path length $L$ ($i = h/L$):<br>$$j = \frac{p_s}{L} = i \gamma_w \quad (\text{acts strictly in direction of flow})$$</li>
</ul>
<div class="sol-heading">2. Effect on Effective Stress ($\sigma'$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Downward Seepage:</strong> Seepage force acts downward with gravity, <strong>increasing effective stress</strong>: $\sigma' = \gamma' z + i \gamma_w z$ (stabilizes soil).</li>
  <li><span class="sol-item-num">2.</span> <strong>Upward Seepage:</strong> Seepage force acts upward against gravity, <strong>decreasing effective stress</strong>: $\sigma' = \gamma' z - i \gamma_w z$. When $i$ reaches critical hydraulic gradient $i_c = \frac{\gamma'}{\gamma_w}$, $\sigma' = 0$ and <strong>quick sand / boiling</strong> occurs.</li>
  <li><span class="sol-item-num">3.</span> <strong>Horizontal Seepage:</strong> Does not alter vertical effective stress directly, but induces lateral drag causing internal erosion/piping at exit faces.</li>
</ul>""",
    },
    {
        "id": "2025-Q3c",
        "year": "2025",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (c)",
        "marks": 5,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_darcy_law_seepage",
        "question": "Discuss the effect of temperature variations on the permeability of soil. A constant head permeability test was conducted on a soil sample with a diameter of 10 cm and a height of 15 cm. When a hydraulic head difference of 40 cm was applied, the flow rate was measured as 30 ml/min. (i) Calculate the coefficient of permeability in cm/s (ii) If the same soil is used in a field situation where a hydraulic gradient of 0.5 exists across a soil layer of 8 m thickness and 2000 m² area, calculate the total discharge per day.",
        "solution": r"""<div class="sol-heading">1. Effect of Temperature Variations on Permeability ($k$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Viscosity Dependence (Kozeny–Carman):</strong> Coefficient of permeability $k \propto \frac{\gamma_w}{\mu}$. As temperature increases, dynamic viscosity $\mu$ of water decreases sharply while $\gamma_w$ changes negligibly — therefore <strong>permeability $k$ increases with rising temperature</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Standard Temperature Correction ($27^\circ\text{C}$ IS Standard):</strong><br>$$k_{27} = k_T \left(\frac{\mu_T}{\mu_{27}}\right)\left(\frac{\gamma_{w,27}}{\gamma_{w,T}}\right) \approx k_T \left(\frac{\mu_T}{\mu_{27}}\right)$$</li>
</ul>
<div class="sol-heading">2. Constant Head Permeability Calculation (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data &amp; Cross-Sectional Area ($A$):</strong> $D = 10\text{ cm}$, $L = 15\text{ cm}$, $h = 40\text{ cm}$, $Q/t = 30\text{ ml/min}$.<br>Formulas: $$A = \frac{\pi}{4} D^2, \qquad q = \frac{Q}{t}$$<br>Substituting PYQ values:<br>$$A = \frac{\pi}{4}(10)^2 = 78.54\text{ cm}^2, \qquad q = \frac{30}{60} = 0.50\text{ cm}^3/\text{s}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Permeability ($k$):</strong><br>Formula: $$k = \frac{q L}{A h}$$<br>Substituting PYQ values:<br>$$k = \frac{0.50 \times 15}{78.54 \times 40} = \frac{7.5}{3141.59} = \mathbf{2.387 \times 10^{-3}\text{ cm/s}} = 2.387 \times 10^{-5}\text{ m/s}$$</li>
</ul>
<div class="sol-heading">3. Field Total Discharge per Day (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Darcy Discharge ($Q_{\text{sec}}$):</strong> Given $i = 0.5$ across the $8\text{ m}$ layer and $A_{\text{field}} = 2000\text{ m}^2$ (note: $i = 0.5$ already incorporates the layer thickness $L = 8\text{ m}$):<br>Formula: $$Q_{\text{sec}} = k \cdot i \cdot A_{\text{field}}$$<br>Substituting PYQ values:<br>$$Q_{\text{sec}} = (2.3873 \times 10^{-5}) \times 0.5 \times 2000 = 0.023873\text{ m}^3/\text{s}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Discharge per Day:</strong><br>Formula: $$Q_{\text{day}} = Q_{\text{sec}} \times 86,400$$<br>Substituting PYQ values:<br>$$Q_{\text{day}} = 0.023873 \times 86,400 = \mathbf{2062.65\text{ m}^3/\text{day}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">k = 2.387 × 10⁻³ cm/s | Field Discharge Q = 2062.65 m³/day</span></li>
</ul>""",
    },
    {
        "id": "2025-Q3d",
        "year": "2025",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (d)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "2.1.2",
        "topic": "Flow Net Seepage Loss, Exit Gradient & Piping Safety",
        "cluster_id": "geo1_flow_net_sheet_pile",
        "question": "A sheet pile wall penetrates 3 m into a permeable soil layer of 8 m depth. The difference in water levels on the two sides of the wall is 4 m. For analysis purposes, assume a flow net with 5 flow channels and 12 equipotential drops: (i) Determine the seepage loss per meter length of the wall if the permeability of soil is 5 × 10⁻⁵ m/s (ii) Calculate the exit gradient and evaluate the factor of safety against piping if the critical gradient is 1.2.",
        "solution": SVG_SHEET_PILE + r"""<div class="sol-heading">1. Seepage Loss per Meter Length (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Flow Net Data:</strong> $H = 4\text{ m}$, $N_f = 5$, $N_d = 12$, $k = 5 \times 10^{-5}\text{ m/s}$, embedment $d = 3\text{ m}$, stratum depth $T = 8\text{ m}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Flow Net Discharge ($q$):</strong><br>Formula: $$q = k \cdot H \cdot \frac{N_f}{N_d}$$<br>Substituting PYQ values:<br>$$q = (5 \times 10^{-5}) \times 4 \times \frac{5}{12} = \mathbf{8.333 \times 10^{-5}\text{ m}^3/\text{s/m}} = \mathbf{7.20\text{ m}^3/\text{day/m}}$$</li>
</ul>
<div class="sol-heading">2. Exit Gradient &amp; Factor of Safety Against Piping (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Head Drop per Equipotential Interval ($\Delta h$):</strong><br>Formula: $$\Delta h = \frac{H}{N_d}$$<br>Substituting PYQ values:<br>$$\Delta h = \frac{4}{12} = 0.3333\text{ m}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Exit Gradient ($i_e$) &amp; Factor of Safety ($FS$, given $i_c = 1.2$):</strong><br>Formulas: $$i_e = \frac{\Delta h}{l_{\text{exit}}}, \qquad i_{e,\text{analytical}} \approx \frac{H}{\pi d}, \qquad FS = \frac{i_c}{i_e}$$<br>Substituting PYQ values (since the exit flow-field length $l_{\text{exit}}$ is not plotted on the exam sheet):<br>&bull; <strong>Using Flow Net Exit Element (assuming square exit field $l_{\text{exit}} = 1.0\text{ m}$, i.e., $d/3$ along the $3\text{ m}$ exit face):</strong><br>$$i_e = \frac{0.3333}{1.0} = \mathbf{0.333} \implies FS = \frac{1.2}{0.3333} = \mathbf{3.60}$$<br>&bull; <strong>Using Analytical Single Sheet-Pile Formula:</strong><br>$$i_e = \frac{4}{\pi \times 3} = \mathbf{0.424} \implies FS = \frac{1.2}{0.4244} = \mathbf{2.83}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">q = 8.33 × 10⁻⁵ m³/s/m (7.20 m³/day/m) | ie = 0.333 (or 0.424), FS = 3.60 (or 2.83) — Safe against piping</span></li>
</ul>""",
    },
    {
        "id": "2025-Q4a",
        "year": "2025",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_primary_vs_secondary_consolidation",
        "question": "Explain the phenomenon of consolidation.",
        "solution": r"""<div class="sol-heading">Phenomenon of Consolidation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Consolidation is the gradual, time-dependent compression (volume reduction) of a saturated fine-grained soil subjected to a sustained static load, caused by slow expulsion of pore water from soil voids.</li>
  <li><span class="sol-item-num">2.</span> <strong>Stress-Transfer Mechanism:</strong> Immediately upon loading ($t = 0$), total stress increment $\Delta\sigma$ is carried entirely by excess pore water pressure ($\Delta u = \Delta\sigma$). As water drains out, $\Delta u$ dissipates and effective stress increases ($\Delta\sigma' = \Delta\sigma - \Delta u$) until full load rests on the soil skeleton.</li>
  <li><span class="sol-item-num">3.</span> <strong>Example:</strong> Long-term progressive settlement of bridge piers or buildings founded over saturated marine clay strata.<div class="sol-item-example"><span class="example-label">Example:</span> Gradual settlement of structures founded on saturated soft clay deposits over months or years.</div></li>
</ul>""",
    },
    {
        "id": "2025-Q4b",
        "year": "2025",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_proctor_energy_zavl",
        "question": "Explain the standard compaction test.",
        "solution": r"""<div class="sol-heading">Standard Proctor Compaction Test (IS 2720 Part VII):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Apparatus:</strong> Cylindrical mould of $1000\text{ cm}^3$ capacity ($100\text{ mm}$ dia $\times$ $127.3\text{ mm}$ height) and a $2.6\text{ kg}$ rammer falling freely through $310\text{ mm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Procedure:</strong> Air-dried soil mixed with water is compacted in <strong>3 equal layers</strong> with <strong>25 blows per layer</strong>. Bulk density $\rho_t$ and moisture content $w$ are measured to compute dry density $\rho_d = \frac{\rho_t}{1+w}$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Result:</strong> Repeat for 5–6 increasing water contents to plot the $\rho_d$ vs $w$ curve; its peak gives <strong>Maximum Dry Density (MDD)</strong> and corresponding <strong>Optimum Moisture Content (OMC)</strong>.</li>
</ul>""",
    },
    {
        "id": "2025-Q4c",
        "year": "2025",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_proctor_energy_zavl",
        "question": "How compaction energy affects the compaction parameters?",
        "solution": SVG_PROCTOR_ENERGY + r"""<div class="sol-heading">Effect of Compaction Energy on Compaction Parameters:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>MDD &amp; OMC Shift:</strong> Increasing compactive energy (heavier rammer, larger drop, more blows/layers — e.g. Heavy Proctor at $\approx 2700\text{ kJ/m}^3$ vs Standard at $\approx 595\text{ kJ/m}^3$) expels more pore air and forces grains closer, so <strong>MDD increases</strong> and <strong>OMC decreases</strong> (peak shifts upward and left).</li>
  <li><span class="sol-item-num">2.</span> <strong>Line of Optimums:</strong> The smooth curve joining the peaks of compaction curves at different compactive efforts runs roughly parallel to the Zero Air Voids Line ($S \approx 80–85\%$).</li>
  <li><span class="sol-item-num">3.</span> <strong>Effect on Engineering Properties:</strong> Higher compactive effort reduces void ratio, lowers permeability, reduces compressibility, and increases shear strength (more pronounced on the dry side of OMC).</li>
</ul>""",
    },
    {
        "id": "2025-Q4d",
        "year": "2025",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (d)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL4",
        "pi": "2.2.2",
        "topic": "Consolidation Settlement & Time-Rate Calculations",
        "cluster_id": "geo1_consolidation_time_rate",
        "question": "A clay layer 6 m thick has a compression index (Cc) of 0.25 and an initial void ratio of 0.9. The current effective overburden pressure is 80 kPa. Calculate the settlement if the effective pressure increases by 100 kPa. The layer is drained at the top only. If the coefficient of consolidation is 0.2 m²/year, how long will it take to achieve different degree of consolidation ranging from 45% to 90% at an interval of 15%.",
        "solution": r"""<div class="sol-heading">1. Primary Consolidation Settlement ($S_c$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Parameters:</strong> $H_0 = 6\text{ m} = 6000\text{ mm}$, $C_c = 0.25$, $e_0 = 0.9$, $\sigma'_0 = 80\text{ kPa}$, $\Delta\sigma' = 100\text{ kPa} \implies \sigma'_1 = \sigma'_0 + \Delta\sigma' = 80 + 100 = 180\text{ kPa}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Primary Settlement ($S_c$):</strong><br>Formula: $$S_c = \frac{C_c H_0}{1 + e_0}\log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_0}\right)$$<br>Substituting PYQ values:<br>$$S_c = \frac{0.25 \times 6000}{1 + 0.9}\log_{10}\left(\frac{180}{80}\right) = 789.47 \times 0.35218 = \mathbf{278.04\text{ mm}}$$</li>
</ul>
<div class="sol-heading">2. Time Required for $U = 45\%, 60\%, 75\%, 90\%$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Drainage &amp; Time Factor Formulas:</strong> Since drained at the top only (single drainage), $d = H_0 = 6.0\text{ m}$, with $C_v = 0.2\text{ m}^2/\text{year}$:<br>Formulas: $$T_v = \begin{cases} \frac{\pi}{4} U^2 & (U \le 60\%) \\ 1.781 - 0.933\log_{10}(100 - U\%) & (U > 60\%) \end{cases}, \qquad t = \frac{T_v \, d^2}{C_v}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Substituting PYQ Values ($d^2 / C_v = 6.0^2 / 0.2 = 180\text{ years}$):</strong></li>
</ul>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Degree of Consolidation $U$</th><th>Substitution for $T_v$</th><th>Time Factor $T_v$</th><th>Elapsed Time $t = 180 T_v$</th></tr></thead><tbody><tr><td><strong>45%</strong></td><td>$\frac{\pi}{4}(0.45)^2$</td><td>$0.1590$</td><td><strong>28.63 years</strong></td></tr><tr><td><strong>60%</strong></td><td>$\frac{\pi}{4}(0.60)^2$</td><td>$0.2827$</td><td><strong>50.89 years</strong></td></tr><tr><td><strong>75%</strong></td><td>$1.781 - 0.933\log_{10}(100 - 75)$</td><td>$0.4767$</td><td><strong>85.81 years</strong></td></tr><tr><td><strong>90%</strong></td><td>$1.781 - 0.933\log_{10}(100 - 90)$</td><td>$0.8480$</td><td><strong>152.64 years</strong></td></tr></tbody></table></div>
<ul class="sol-list"><li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Sc = 278.04 mm | t₄₅ = 28.63 yr, t₆₀ = 50.89 yr, t₇₅ = 85.81 yr, t₉₀ = 152.64 yr</span></li></ul>""",
    },
    {
        "id": "2025-Q4d_OR",
        "year": "2025",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (d) OR",
        "marks": 7,
        "type": "Derivation",
        "co": "CO4",
        "bl": "BL5",
        "pi": "1.3.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_terzaghi_consolidation_theory_derivation",
        "question": "Derive the Terzaghi's equation of consolidation. Explain the Taylor's square root of time fitting method.",
        "solution": SVG_TAYLOR_SQRT + r"""<div class="sol-heading">1. Derivation of Terzaghi's 1D Consolidation Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Key Assumptions:</strong> Homogeneous, isotropic, $100\%$ saturated clay; incompressible grains &amp; water; 1D vertical flow and compression; Darcy's law valid; constant $k$ and $m_v$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Continuity of Flow:</strong> For an element of unit area ($A = 1$) and thickness $dz$, $v = -k \frac{\partial h}{\partial z} = -\frac{k}{\gamma_w}\frac{\partial u}{\partial z}$. Net outflow rate from the element is:<br>$$\frac{\partial v}{\partial z}\,dz = -\frac{k}{\gamma_w}\frac{\partial^2 u}{\partial z^2}\,dz$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Rate of Volume Change:</strong> At constant total stress $\sigma$, $\frac{\partial\sigma'}{\partial t} = -\frac{\partial u}{\partial t}$, and void volume change is $\Delta V_v = -m_v \Delta u \, dz$, so rate of volume decrease is:<br>$$-\frac{\partial V_v}{\partial t} = -m_v \frac{\partial u}{\partial t}\,dz$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Governing PDE:</strong> Equating net outflow rate to rate of volume decrease:<br>$$-\frac{k}{\gamma_w}\frac{\partial^2 u}{\partial z^2}\,dz = -m_v \frac{\partial u}{\partial t}\,dz \implies \mathbf{\frac{\partial u}{\partial t} = C_v \frac{\partial^2 u}{\partial z^2}}, \qquad C_v = \frac{k}{m_v \gamma_w}$$</li>
</ul>
<div class="sol-heading">2. Taylor's Square-Root-of-Time Fitting Method (Determining $C_v$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plot Dial Reading vs $\sqrt{t}$:</strong> Plot oedometer dial gauge readings ($R$) on the y-axis against $\sqrt{t}$ (in $\text{min}^{1/2}$) on the x-axis. The initial consolidation curve ($U \le 60\%$) is linear because $T_v = \frac{\pi}{4}U^2 \implies U \propto \sqrt{t}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Locate $R_0$ and Line $AB$:</strong> Draw a straight line through the linear portion of the curve and extend it back to intersect the $\sqrt{t} = 0$ axis to obtain the corrected zero-consolidation reading $R_0$. Call this line $AB$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Draw $1.15 \times$ Line $AC$:</strong> From $R_0$, draw a second straight line $AC$ whose horizontal abscissa at every dial reading is $1.15$ times the corresponding abscissa of line $AB$ ($OC = 1.15\,OB$, corresponding to the theoretical ratio between $\sqrt{T_{90}}$ and linear tangent intercept).</li>
  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Determine $t_{90}$ &amp; Compute $C_v$:</strong> The intersection of line $AC$ with the laboratory curve gives $(R_{90}, \sqrt{t_{90}})$. Square $\sqrt{t_{90}}$ to obtain $t_{90}$, and compute ($T_{90} = 0.848$):<br>$$C_v = \frac{T_{90} \, d^2}{t_{90}} = \mathbf{\frac{0.848 \, d^2}{t_{90}}}$$<span class="sol-badge-safe">Terzaghi PDE Derived &amp; Taylor √t Method Explained</span></li>
</ul>""",
    },
    {
        "id": "2025-Q5a",
        "year": "2025",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)",
        "marks": 3,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Elastic Theory Assumptions (Boussinesq vs Westergaard)",
        "cluster_id": "geo1_elastic_theory_boussinesq_westergaard",
        "question": "What are the various assumptions of Boussinesq and Westergaard's theory?",
        "solution": r"""<div class="sol-heading">1. Assumptions of Boussinesq's Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil mass is <strong>semi-infinite</strong> (bounded on top by a horizontal plane and extending infinitely downward and laterally).</li>
  <li><span class="sol-item-num">2.</span> Soil is <strong>homogeneous</strong> and <strong>isotropic</strong> (constant $E$ and $\nu$ in all directions).</li>
  <li><span class="sol-item-num">3.</span> Soil is <strong>linearly elastic</strong> (obeys Hooke's law; small strains allow principle of superposition).</li>
  <li><span class="sol-item-num">4.</span> Soil is <strong>weightless</strong> and initially free of residual stresses prior to surface point-load application.</li>
</ul>
<div class="sol-heading">2. Assumptions of Westergaard's Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil mass is semi-infinite, linearly elastic, and weightless, but <strong>non-isotropic (stratified)</strong>.</li>
  <li><span class="sol-item-num">2.</span> Soil contains numerous closely spaced, infinitesimally thin <strong>rigid horizontal reinforcing sheets</strong> that prevent lateral deformation completely ($\varepsilon_x = \varepsilon_y = 0$), allowing <strong>vertical strain only</strong>.</li>
  <li><span class="sol-item-num">3.</span> Applicable to layered sedimentary soils (e.g., alternating thin sand and clay lenses); yields lower vertical stresses than Boussinesq for $r/z < 1.5$.</li>
</ul>""",
    },
    {
        "id": "2025-Q5b",
        "year": "2025",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (b)",
        "marks": 3,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Newmark's Influence Chart",
        "cluster_id": "geo1_newmark_influence_chart",
        "question": "Explain the construction of Newmark's chart. How is it useful in determining the stress distribution in soil?",
        "solution": r"""<div class="sol-heading">1. Construction of Newmark's Influence Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formula:</strong> From Boussinesq's circular loaded area equation, the relative radius $r/z$ producing influence ratio $I_c = \sigma_z / q$ is:<br>$$\frac{r}{z} = \sqrt{\left(1 - \frac{\sigma_z}{q}\right)^{-2/3} - 1}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Circles &amp; Radial Sectors:</strong> Using a chosen reference scale bar $AB = z$, draw concentric circles for $\sigma_z/q = 0.1, 0.2, \dots, 0.9$ (e.g., $r/z = 0.270, 0.401, 0.518, \dots, 1.908$) and divide into equal radial sectors (e.g., $20$ rays) to create $N_{\text{total}} = 200$ equal-influence blocks ($I_f = 1/N_{\text{total}} = 0.005$).</li>
</ul>
<div class="sol-heading">2. Usefulness in Stress Distribution:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Arbitrary / Irregular Shapes:</strong> Evaluates vertical stress beneath L-shaped, T-shaped, circular, or multi-footing foundations without complex analytical integration.</li>
  <li><span class="sol-item-num">2.</span> <strong>Simple Graphical Execution:</strong> Draw footing plan on tracing paper to scale $AB = z$, place target point over chart center, count covered blocks $N_a$, and compute $\sigma_z = I_f \cdot N_a \cdot q$ (valid for points inside, on edges, or outside the loaded area).</li>
</ul>""",
    },
    {
        "id": "2025-Q5c",
        "year": "2025",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (c)",
        "marks": 3,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Newmark's Influence Chart",
        "cluster_id": "geo1_newmark_influence_chart",
        "question": "A Newmark's influence chart with 100 squares is used to determine the vertical stress at a point beneath a loaded area. If 28 squares are covered by an irregularly shaped foundation exerting a uniform pressure of 240 kPa, calculate the vertical stress increment at the point of interest.",
        "solution": r"""<div class="sol-heading">Vertical Stress Increment Using Newmark's Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> Total chart units $N_{\text{total}} = 100$, covered units $N_a = 28$, uniform pressure $q = 240\text{ kPa}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Influence Factor ($I_f$):</strong><br>Formula: $$I_f = \frac{1}{N_{\text{total}}}$$<br>Substituting PYQ values:<br>$$I_f = \frac{1}{100} = 0.01$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Vertical Stress Increment ($\sigma_z$):</strong><br>Formula: $$\sigma_z = I_f \cdot N_a \cdot q$$<br>Substituting PYQ values:<br>$$\sigma_z = 0.01 \times 28 \times 240 = \mathbf{67.20\text{ kPa}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Vertical Stress Increment σz = 67.20 kPa</span></li>
</ul>""",
    },
    {
        "id": "2025-Q5c_OR",
        "year": "2025",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (c) OR",
        "marks": 3,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "2.2.2",
        "topic": "Boussinesq Point & Line Load Superposition Numericals",
        "cluster_id": "geo1_boussinesq_line_point_superposition",
        "question": "A line load of 100 kN/m is acting parallel to a strip footing of 2 m width at 1.5 m from the edge of the footing. If the footing carries a uniform pressure of 200 kN/m², determine the resultant vertical stress at a point 3 m below the center of the footing.",
        "solution": r"""<div class="sol-heading">1. Stress Due to Strip Footing ($B = 2\text{ m}$, $q = 200\text{ kN/m}^2$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Subtended Angle ($\alpha$) at $z = 3\text{ m}$ Below Center ($\delta = 0$):</strong><br>Formulas: $$b = \frac{B}{2}, \qquad \alpha = 2\tan^{-1}\!\left(\frac{b}{z}\right)$$<br>Substituting PYQ values ($B = 2\text{ m}, z = 3\text{ m}$):<br>$$b = \frac{2}{2} = 1.0\text{ m}, \qquad \alpha = 2\tan^{-1}\!\left(\frac{1.0}{3.0}\right) = 2 \times 18.435^\circ = 36.870^\circ = 0.6435\text{ rad}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Strip Load Vertical Stress ($\sigma_{z,\text{strip}}$):</strong><br>Formula: $$\sigma_{z,\text{strip}} = \frac{q}{\pi}\left(\alpha + \sin\alpha\right)$$<br>Substituting PYQ values:<br>$$\sigma_{z,\text{strip}} = \frac{200}{\pi}\left(0.6435 + \sin 36.870^\circ\right) = 63.662 \times (0.6435 + 0.6000) = \mathbf{79.16\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">2. Stress Due to Parallel Line Load ($q' = 100\text{ kN/m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Horizontal Offset ($x$) from Footing Center:</strong><br>Formula: $$x = \frac{B}{2} + d_{\text{edge}}$$<br>Substituting PYQ values ($B/2 = 1.0\text{ m}, d_{\text{edge}} = 1.5\text{ m}$):<br>$$x = 1.0 + 1.5 = 2.5\text{ m}, \qquad z = 3.0\text{ m}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Line Load Stress ($\sigma_{z,\text{line}}$):</strong><br>Formula: $$\sigma_{z,\text{line}} = \frac{2 q'}{\pi}\frac{z^3}{(x^2 + z^2)^2}$$<br>Substituting PYQ values:<br>$$\sigma_{z,\text{line}} = \frac{2 \times 100}{\pi}\times\frac{3.0^3}{(2.5^2 + 3.0^2)^2} = 63.662 \times \frac{27}{(15.25)^2} = \mathbf{7.39\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">3. Resultant Vertical Stress by Superposition:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Superposition Formula:</strong> $\sigma_z = \sigma_{z,\text{strip}} + \sigma_{z,\text{line}}$.<br>Substituting PYQ results: $\sigma_z = 79.16 + 7.39 = \mathbf{86.55\text{ kPa}}$.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = 79.16 + 7.39 = 86.55 kPa</span></li>
</ul>""",
    },
    {
        "id": "2025-Q5d",
        "year": "2025",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (d)",
        "marks": 5,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Vertical Stress Under Circular & Rectangular Loaded Areas",
        "cluster_id": "geo1_rectangular_footing_2_to_1",
        "question": "A rectangular footing 3 m × 1.5 m carries a uniformly distributed load of 200 kN/m². Calculate the vertical stress increment at a point 4 m directly below the center of the footing using: (i) Boussinesq's equation (ii) 2:1 approximate method Compare the results and explain the difference.",
        "solution": r"""<div class="sol-heading">1. Boussinesq's Equation (Part i — 4 Equal Quadrants):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Quadrant Dimensions &amp; Ratios ($m, n$):</strong> Split footing $B \times L$ into 4 equal quadrants meeting at the center:<br>Formulas: $$b = \frac{B}{2}, \qquad l = \frac{L}{2}, \qquad m = \frac{b}{z}, \qquad n = \frac{l}{z}$$<br>Substituting PYQ values ($B = 1.5\text{ m}, L = 3.0\text{ m}, z = 4.0\text{ m}$):<br>$$b = \frac{1.5}{2} = 0.75\text{ m}, \quad l = \frac{3.0}{2} = 1.50\text{ m} \implies m = \frac{0.75}{4.0} = 0.1875, \quad n = \frac{1.50}{4.0} = 0.375$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Newmark's Corner Influence Factor ($I_{\text{quad}}$):</strong><br>Formula: $$I_{\text{quad}} = \frac{1}{4\pi}\left[\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+m^2n^2+1} \cdot \frac{m^2+n^2+2}{m^2+n^2+1} + \tan^{-1}\!\left(\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+1-m^2n^2}\right)\right]$$<br>Substituting PYQ values ($m = 0.1875, n = 0.375$): $I_{\text{quad}} = 0.02932$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Vertical Stress Below Center:</strong><br>Formula: $$\sigma_{z,\text{Boussinesq}} = 4 \cdot I_{\text{quad}} \cdot q$$<br>Substituting PYQ values ($q = 200\text{ kN/m}^2$):<br>$$\sigma_{z,\text{Boussinesq}} = 4 \times 0.02932 \times 200 = \mathbf{23.46\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">2. 2 : 1 Approximate Method (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Load Dispersion Formula:</strong><br>$$\sigma_{z,2:1} = \frac{q \cdot B \cdot L}{(B + z)(L + z)}$$<br>Substituting PYQ values ($B = 1.5\text{ m}, L = 3.0\text{ m}, z = 4.0\text{ m}, q = 200\text{ kN/m}^2$):<br>$$\sigma_{z,2:1} = \frac{200 \times 1.5 \times 3.0}{(1.5 + 4.0)(3.0 + 4.0)} = \frac{900}{5.5 \times 7.0} = \frac{900}{38.5} = \mathbf{23.38\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">3. Comparison &amp; Engineering Explanation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Close Agreement at Depth ($0.34\%$ difference):</strong> At $z = 4\text{ m}$ ($z/B = 2.67$, deep below the footing), the Boussinesq center stress ($23.46\text{ kPa}$) and the 2:1 stress ($23.38\text{ kPa}$) are nearly identical.</li>
  <li><span class="sol-item-num">2.</span> <strong>Why They Differ in General:</strong> The 2:1 method gives the <strong>average</strong> stress over the enlarged trapezoidal zone $(B+z)(L+z)$ rather than the peak centerline stress; at shallow depths ($z < B$) it underestimates the Boussinesq peak, whereas at deep depths ($z \ge 2B$) the stress bulb flattens and both converge closely.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Boussinesq = 23.46 kPa | 2:1 Method = 23.38 kPa (0.34% difference at z = 4 m)</span></li>
</ul>""",
    },

    # =========================================================================
    # APRIL 2024 EXAMINATION (25 QUESTIONS)
    # =========================================================================
    {
        "id": "2024-Q1a",
        "year": "2024",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Soil Structures (Single-Grained, Honeycomb & Flocculent)",
        "cluster_id": "geo1_soil_structures",
        "question": "Discuss Honeycomb soil structures.",
        "solution": r"""<div class="sol-diagram-box"><img src="/images/geotech-1/honeycomb_structure.png" alt="Honeycomb Soil Structure" class="sol-diagram-img" loading="lazy" style="max-width:240px;" /><span class="sol-diagram-caption">Figure: Honeycomb Soil Structure in Fine Sands and Silts</span></div><div class="sol-heading">Honeycomb Soil Structure:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Formation:</strong> Formed when fine sands and silts ($0.02\text{ mm}$ to $0.002\text{ mm}$) settle gently in water; interparticle surface attraction (van der Waals forces) balances particle weight, creating arched grain chains enclosing large voids.</li>
  <li><span class="sol-item-num">2.</span> <strong>Engineering Behaviour:</strong> Possesses a high void ratio and supports light static loads without collapse, but undergoes sudden structural collapse and large settlement under vibration, shock, or saturation.<div class="sol-item-example"><span class="example-label">Example:</span> Loose alluvial silt and fine silty-sand deposits susceptible to liquefaction during earthquakes.</div></li>
</ul>""",
    },
    {
        "id": "2024-Q1b",
        "year": "2024",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (b)",
        "marks": 2,
        "type": "Numerical",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_uscs_classification_numerical",
        "question": "Following are the observations of gradation & consistency tests performed on a soil: (i) +75μ fraction = 35%, (ii) +4.75 mm fraction = Nil, (iii) Liquid Limit = 58% & (iv) Plastic Limit = 33%. Classify the soil as per USCS.",
        "solution": r"""<div class="sol-heading">USCS Classification Steps:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse vs Fine Fraction:</strong><br>Formula: $$F = 100 - (\%\text{ retained on } 75\,\mu\text{m})$$<br>Substituting PYQ values: $F = 100 - 35 = \mathbf{65\%} > 50\% \implies$ <strong>Fine-Grained Soil</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Index &amp; A-Line Equations:</strong><br>Formulas: $$I_p = w_L - w_P, \qquad I_{p,\text{A-line}} = 0.73(w_L - 20)$$<br>Substituting PYQ values ($w_L = 58\%, w_P = 33\%$):<br>$$I_p = 58 - 33 = \mathbf{25\%}, \qquad I_{p,\text{A-line}} = 0.73(58 - 20) = \mathbf{27.74\%}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Chart Position:</strong> Since $w_L = 58\% > 50\%$ (High plasticity, <strong>H</strong>) and $I_p (25\%) < I_{p,\text{A-line}} (27.74\%)$, the soil plots <strong>below the A-line</strong>.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">USCS Symbol: MH (Inorganic Silt of High Plasticity)</span></li>
</ul>""",
    },
    {
        "id": "2024-Q1c",
        "year": "2024",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (c)",
        "marks": 3,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Scope of Geotechnical Engineering in Civil Works",
        "cluster_id": "geo1_scope_geotechnical_engineering",
        "question": "Discuss the scope of Geotechnical Engineering from view point of Earthen Dam Construction.",
        "solution": r"""<div class="sol-heading">Scope of Geotechnical Engineering in Earthen Dam Construction:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Borrow Area Exploration &amp; Zoning:</strong> Identifying impervious clayey core soils (low $k$) and pervious sandy/gravelly shell materials using sieve analysis, Atterberg limits, and permeability tests.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compaction Quality Control:</strong> Establishing laboratory OMC and MDD (Standard/Modified Proctor) and field dry density (Core Cutter / Sand Replacement) to prevent post-construction settlement and cracking.</li>
  <li><span class="sol-item-num">3.</span> <strong>Seepage &amp; Piping Mitigation:</strong> Constructing flow nets to locate the phreatic line, designing cut-off trenches, chimney drains, and graded filters to prevent internal piping erosion.</li>
  <li><span class="sol-item-num">4.</span> <strong>Slope &amp; Foundation Stability:</strong> Analysing upstream and downstream slope stability under steady seepage, sudden drawdown, and end-of-construction conditions, along with foundation bearing capacity.</li>
</ul>""",
    },
    {
        "id": "2024-Q1d",
        "year": "2024",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (d)",
        "marks": 7,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Textural & HRB (AASHTO) Soil Classification Systems",
        "cluster_id": "geo1_textural_hrb_classification",
        "question": "Describe Textural & HRB Classifications in detail.",
        "solution": r"""<div class="sol-heading">1. Textural Classification System (U.S. Bureau of Soils / USDA Triangular Chart):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Basis &amp; Size Fractions:</strong> Classifies soils purely by relative percentages (summing to $100\%$ after removing gravel $> 2.0\text{ mm}$) of <strong>Sand ($2.0 - 0.05\text{ mm}$)</strong>, <strong>Silt ($0.05 - 0.002\text{ mm}$)</strong>, and <strong>Clay ($< 0.002\text{ mm}$)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Reading the Triangular Chart:</strong> Three sides of an equilateral triangle represent $0–100\%$ of Sand, Silt, and Clay; lines drawn parallel to the three sides intersect at a unique point naming the soil (e.g., <strong>Sandy Loam, Silty Clay Loam, Clay</strong>).</li>
  <li><span class="sol-item-num">3.</span> <strong>Limitations:</strong> Ignores particle shape, clay mineralogy, and plasticity characteristics, so two soils with the same texture may behave very differently in foundations.</li>
</ul>
<div class="sol-heading">2. Highway Research Board (HRB / AASHTO) Classification System:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Basis:</strong> Developed specifically for highway subgrades using sieve analysis ($2.0\text{ mm}$, $0.425\text{ mm}$, and $75\,\mu\text{m}$ sieves) and Atterberg limits ($w_L$ and $I_p$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Major Soil Groups (A-1 to A-8):</strong></li>
</ul>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Group</th><th>Fines (&lt;75 &mu;m)</th><th>Typical Material &amp; Subgrade Quality</th></tr></thead><tbody><tr><td><strong>A-1 (A-1-a, A-1-b)</strong></td><td>$\le 15–25\%$</td><td>Stone fragments, gravel and coarse sand — <strong>Excellent</strong> subgrade</td></tr><tr><td><strong>A-3</strong></td><td>$\le 10\%$ (NP)</td><td>Fine clean sand — <strong>Excellent to Good</strong> subgrade</td></tr><tr><td><strong>A-2 (A-2-4 to A-2-7)</strong></td><td>$\le 35\%$</td><td>Silty or clayey gravel and sand — <strong>Good to Fair</strong> subgrade</td></tr><tr><td><strong>A-4, A-5</strong></td><td>$&gt; 35\%$ ($I_p \le 10$)</td><td>Silty soils (A-5 elastic/micaceous, $w_L \ge 41\%$) — <strong>Fair to Poor</strong></td></tr><tr><td><strong>A-6, A-7 (A-7-5, A-7-6)</strong></td><td>$&gt; 35\%$ ($I_p \ge 11$)</td><td>Plastic clayey soils — <strong>Poor</strong> subgrade</td></tr><tr><td><strong>A-8</strong></td><td>Organic</td><td>Peat and highly organic muck — <strong>Unsuitable</strong></td></tr></tbody></table></div>
<ul class="sol-list">
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Group Index ($GI$):</strong> Evaluates relative subgrade quality within a group ($GI = 0$ excellent, $GI \ge 20$ very poor):<br>$$GI = 0.2a + 0.005ac + 0.01bd$$<br>where $a = (F - 35)$ [$0 \le a \le 40$], $b = (F - 15)$ [$0 \le b \le 40$], $c = (w_L - 40)$ [$0 \le c \le 20$], $d = (I_p - 10)$ [$0 \le d \le 20$], and $F = \%$ passing $75\,\mu\text{m}$.<span class="sol-badge-safe">Complete Textural &amp; HRB/AASHTO Systems Explained</span></li>
</ul>""",
    },
    {
        "id": "2024-Q1d_OR",
        "year": "2024",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (d) OR",
        "marks": 7,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Clay Minerals (Kaolinite, Illite & Montmorillonite)",
        "cluster_id": "geo1_clay_minerals",
        "question": "Explain various Clay Minerals.",
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">1. Fundamental Structural Building Blocks:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Silica Tetrahedral Sheet:</strong> A silicon atom ($\text{Si}^{4+}$) coordinated with 4 oxygen ions forming a tetrahedron, linked laterally into hexagonal silica sheets ($\text{Si}_2\text{O}_5^{2-}$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Gibbsite / Brucite Octahedral Sheet:</strong> Aluminium ($\text{Al}^{3+}$ in Gibbsite) or Magnesium ($\text{Mg}^{2+}$ in Brucite) surrounded by 6 hydroxyl ions ($\text{OH}^-$) forming octahedral sheets.</li>
  <li><span class="sol-item-num">3.</span> <strong>Isomorphous Substitution &amp; Diffuse Double Layer:</strong> Replacement of $\text{Si}^{4+}$ or $\text{Al}^{3+}$ by lower-valence cations leaves a net negative surface charge on clay plates, attracting exchangeable cations and dipolar water molecules.</li>
</ul>
<div class="sol-heading">2. Principal Clay Minerals Comparison:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Property</th><th>Kaolinite</th><th>Illite</th><th>Montmorillonite</th></tr></thead><tbody><tr><td>Structural Unit</td><td><strong>1 : 1</strong> (1 Silica + 1 Gibbsite)</td><td><strong>2 : 1</strong> (1 Gibbsite between 2 Silica)</td><td><strong>2 : 1</strong> (1 Gibbsite between 2 Silica)</td></tr><tr><td>Basal Spacing</td><td>~7.2 Å (fixed)</td><td>~10 Å</td><td>&gt;14 Å (expands up to 100 Å)</td></tr><tr><td>Interlayer Bond</td><td>Strong <strong>Hydrogen bond</strong></td><td>Moderate <strong>K⁺ ionic bond</strong></td><td>Weak <strong>van der Waals &amp; H₂O dipole</strong></td></tr><tr><td>SSA &amp; Activity</td><td>$10–20\text{ m}^2/\text{g}$ ($A_c \approx 0.4$)</td><td>$65–100\text{ m}^2/\text{g}$ ($A_c \approx 0.5–1.0$)</td><td>$600–800\text{ m}^2/\text{g}$ ($A_c \approx 1–7$)</td></tr><tr><td>Engineering Behaviour</td><td>Non-swelling, stable, high shear strength</td><td>Moderate swelling &amp; compressibility</td><td>Extreme swelling/shrinkage (Black Cotton Soil)</td></tr></tbody></table></div>
<div class="sol-heading">3. Note on Halloysite:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Halloysite (1:1 Hydrated):</strong> Similar to Kaolinite ($10.1\text{ Å}$ hydrated) with a single layer of water molecules curled into tubular particles; loses water irreversibly upon drying.</li>
</ul>""",
    },
    {
        "id": "2024-Q2a",
        "year": "2024",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL2",
        "pi": "1.3.1",
        "topic": "Stokes' Law & Sedimentation (Hydrometer) Analysis",
        "cluster_id": "geo1_stokes_law_theory",
        "question": "Discuss Limitations of Stoke's law.",
        "solution": r"""<div class="sol-heading">Limitations of Stokes' Law in Sedimentation Analysis:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Non-Spherical Clay Plates:</strong> Assumes grains are perfect spheres, whereas clay particles are thin flaky plates whose settling velocity is slower.</li>
  <li><span class="sol-item-num">2.</span> <strong>Particle Size Bounds ($0.2\text{ mm}$ to $0.0002\text{ mm}$):</strong> Grains $&gt;0.2\text{ mm}$ create turbulent eddies; colloids $&lt;0.0002\text{ mm}$ stay suspended due to Brownian motion.</li>
  <li><span class="sol-item-num">3.</span> <strong>Boundary &amp; Mutual Interference:</strong> Container walls and adjacent falling particles retard settling unless suspension concentration is kept dilute ($\le 50\text{ g/l}$).</li>
  <li><span class="sol-item-num">4.</span> <strong>Uniform Specific Gravity &amp; Temperature:</strong> Assumes identical $G_s$ for all grains and constant fluid viscosity $\mu$ (requires constant-temperature bath).</li>
</ul>""",
    },
    {
        "id": "2024-Q2b",
        "year": "2024",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL2",
        "pi": "1.4.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_consistency_limits_indices_theory",
        "question": "Discuss Consistency Limits.",
        "solution": r"""<div class="sol-heading">Atterberg Consistency Limits:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquid Limit ($w_L$):</strong> Water content separating plastic and liquid states (soil has negligible shear strength $\approx 2.7\text{ kPa}$; closes $12\text{ mm}$ groove in $25$ blows in Casagrande cup).</li>
  <li><span class="sol-item-num">2.</span> <strong>Plastic Limit ($w_P$):</strong> Water content separating semi-solid and plastic states (soil crumbles when rolled into a $3\text{ mm}$ diameter thread).</li>
  <li><span class="sol-item-num">3.</span> <strong>Shrinkage Limit ($w_S$):</strong> Water content separating solid and semi-solid states below which further drying causes no volume reduction.</li>
</ul>""",
    },
    {
        "id": "2024-Q2c",
        "year": "2024",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (c)",
        "marks": 3,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.2.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_numerical",
        "question": "A moist soil sample weighs 635 g and the volume is found to be 300 cm³ at a moisture content of 12%. Assume G = 2.65, determine percentage air voids, degree of saturation, air content and water voids ratio.",
        "solution": r"""<div class="sol-heading">1. Bulk &amp; Dry Densities and Void Ratio:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $M_t = 635\text{ g}$, $V = 300\text{ cm}^3$, $w = 12\% = 0.12$, $G = 2.65$, $\rho_w = 1.0\text{ g/cm}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Bulk Density ($\rho_t$) &amp; Dry Density ($\rho_d$):</strong><br>Formulas: $$\rho_t = \frac{M_t}{V}, \qquad \rho_d = \frac{\rho_t}{1 + w}$$<br>Substituting PYQ values:<br>$$\rho_t = \frac{635}{300} = 2.1167\text{ g/cm}^3, \qquad \rho_d = \frac{2.1167}{1 + 0.12} = 1.8899\text{ g/cm}^3$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Void Ratio ($e$) &amp; Porosity ($n$):</strong><br>Formulas: $$e = \frac{G \rho_w}{\rho_d} - 1, \qquad n = \frac{e}{1 + e}$$<br>Substituting PYQ values:<br>$$e = \frac{2.65 \times 1.0}{1.8899} - 1 = 0.4022, \qquad n = \frac{0.4022}{1 + 0.4022} = 0.2868 \; (28.68\%)$$</li>
</ul>
<div class="sol-heading">2. Required Void &amp; Saturation Parameters:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Degree of Saturation ($S$):</strong><br>Formula: $$S = \frac{w G}{e}$$<br>Substituting PYQ values:<br>$$S = \frac{0.12 \times 2.65}{0.4022} = 0.7906 \; (\mathbf{79.06\%})$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Air Content ($a_c = V_a / V_v$):</strong><br>Formula: $$a_c = 1 - S$$<br>Substituting PYQ values:<br>$$a_c = 1 - 0.7906 = 0.2094 \; (\mathbf{20.94\%})$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Percentage Air Voids ($n_a = V_a / V$):</strong><br>Formula: $$n_a = n \cdot a_c$$<br>Substituting PYQ values:<br>$$n_a = 0.2868 \times 0.2094 = 0.0601 \; (\mathbf{6.01\%})$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Water Voids Ratio ($e_w = V_w / V_s$):</strong><br>Formula: $$e_w = S \cdot e = w \cdot G$$<br>Substituting PYQ values:<br>$$e_w = 0.12 \times 2.65 = \mathbf{0.318} \quad (\text{volumetric water content } n_w = n \cdot S = 22.68\%)$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">na = 6.01% | S = 79.06% | ac = 20.94% | ew = 0.318</span></li>
</ul>""",
    },
    {
        "id": "2024-Q2d",
        "year": "2024",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (d)",
        "marks": 7,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "In-Situ Density Methods & Density Terms",
        "cluster_id": "geo1_insitu_density_methods",
        "question": "Discuss the methods of finding Insitu density of soils. Discuss different terms associated with density. Prove that submerged density is lowest.",
        "solution": r"""<div class="sol-heading">1. Methods of Determining In-Situ Density:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Core Cutter Method (IS 2720 Part XXIX):</strong> A cylindrical steel cutter ($100\text{ mm}$ dia $\times 130\text{ mm}$ height, $V \approx 1000\text{ cm}^3$) is driven vertically into soft/cohesive soil using a dolly and rammer; trimmed soil mass divided by cutter volume gives $\rho_t = M_t / V$. Unsuitable for stony or gravelly soils.</li>
  <li><span class="sol-item-num">2.</span> <strong>Sand Replacement Method (IS 2720 Part XXVIII):</strong> Suitable for all soils (including gravelly/stiff soils). Excavate a cylindrical hole ($10\text{ cm}$ dia $\times 15\text{ cm}$ deep), weigh excavated wet soil ($M_t$), and find hole volume $V = M_{\text{sand}} / \rho_{\text{sand}}$ by filling the hole from a pre-calibrated sand-pouring cylinder.</li>
  <li><span class="sol-item-num">3.</span> <strong>Water Displacement &amp; Rubber Balloon Methods:</strong> Coat an undisturbed cohesive lump with paraffin wax and submerge in water (Archimedes displacement) to find $V$, or line the excavated pit with a flexible rubber balloon filled with water under measured volume.</li>
</ul>
<div class="sol-heading">2. Density Terms &amp; Proof That Submerged Density ($\rho'$) Is Lowest:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Five Standard Density Definitions:</strong><br>&bull; <strong>Bulk Density:</strong> $\rho_t = \frac{M}{V} = \frac{(G_s + Se)\rho_w}{1 + e}$<br>&bull; <strong>Dry Density:</strong> $\rho_d = \frac{M_s}{V} = \frac{G_s \rho_w}{1 + e}$<br>&bull; <strong>Saturated Density ($S=1$):</strong> $\rho_{\text{sat}} = \frac{(G_s + e)\rho_w}{1 + e}$<br>&bull; <strong>Solids (Grain) Density:</strong> $\rho_s = \frac{M_s}{V_s} = G_s \rho_w$<br>&bull; <strong>Submerged (Buoyant) Density:</strong> $\rho' = \rho_{\text{sat}} - \rho_w = \frac{(G_s - 1)\rho_w}{1 + e}$</li>
  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Proof That $\rho'$ Is Lowest:</strong> Since $G_s \approx 2.65 > 1$, $e > 0$, and $0 \le S \le 1$, comparing all numerators over common denominator $(1 + e)$:<br>$$(G_s - 1) < G_s \le (G_s + Se) \le (G_s + e) < G_s(1 + e)$$<br>Multiplying by $\frac{\rho_w}{1+e}$ gives strictly:<br>$$\rho' < \rho_d \le \rho_t \le \rho_{\text{sat}} < \rho_s$$<span class="sol-badge-safe">Hence Proved: Submerged density ρ' is always the lowest</span></li>
</ul>""",
    },
    {
        "id": "2024-Q2d_OR",
        "year": "2024",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (d) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_shrinkage_limit_ratio_numerical",
        "question": "The Atterberg's Limits of a soil are found to be 65%, 32% and 18% respectively. The natural moisture content is 18%. Determine different indices. If the soil specimen shrinks from 12 cm³ at Liquid Limit to 5.54 cm³ when the specimen is oven dried. Determine shrinkage factors.",
        "solution": r"""<div class="sol-heading">1. Consistency Indices ($w_L = 65\%, w_P = 32\%, w_S = 18\%, w_n = 18\%$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plasticity Index ($I_p$) &amp; Shrinkage Index ($I_S$):</strong><br>Formulas: $$I_p = w_L - w_P, \qquad I_S = w_P - w_S$$<br>Substituting PYQ values:<br>$$I_p = 65 - 32 = \mathbf{33\%}, \qquad I_S = 32 - 18 = \mathbf{14\%}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong><br>Formula: $$I_C = \frac{w_L - w_n}{I_p}$$<br>Substituting PYQ values:<br>$$I_C = \frac{65 - 18}{33} = \mathbf{1.424}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Liquidity Index ($I_L$):</strong><br>Formula: $$I_L = \frac{w_n - w_P}{I_p}$$<br>Substituting PYQ values:<br>$$I_L = \frac{18 - 32}{33} = \mathbf{-0.424} \quad (\text{semi-solid/solid boundary since } w_n = w_S)$$</li>
</ul>
<div class="sol-heading">2. Shrinkage Factors ($V_1 = 12\text{ cm}^3$ at $w_L = 65\%$, $V_d = 5.54\text{ cm}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Volumetric Shrinkage ($VS$) at Liquid Limit:</strong><br>Formula: $$VS = \frac{V_1 - V_d}{V_d} \times 100$$<br>Substituting PYQ values:<br>$$VS = \frac{12 - 5.54}{5.54} \times 100 = \mathbf{116.61\%}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Shrinkage Ratio ($SR$):</strong><br>Formula: $$SR = \frac{VS}{w_L - w_S}$$<br>Substituting PYQ values:<br>$$SR = \frac{116.61}{65 - 18} = \frac{116.61}{47} = \mathbf{2.481}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Linear Shrinkage ($LS$):</strong><br>Formula: $$LS = \left[1 - \left(\frac{V_d}{V_1}\right)^{1/3}\right] \times 100$$<br>Substituting PYQ values:<br>$$LS = \left[1 - \left(\frac{5.54}{12}\right)^{1/3}\right] \times 100 = \mathbf{22.71\%}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Ip = 33%, IS = 14%, Ic = 1.424, IL = -0.424 | VS = 116.61%, SR = 2.481, LS = 22.71%</span></li>
</ul>""",
    },
    {
        "id": "2024-Q3a",
        "year": "2024",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Capillary Rise & Surface Tension in Soils",
        "cluster_id": "geo1_capillary_rise_theory",
        "question": "Describe Capillary Rise.",
        "solution": r"""<div class="sol-heading">Capillary Rise in Soils:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Phenomenon:</strong> Upward rise of groundwater above the phreatic surface into fine interconnected soil pores against gravity, driven by surface tension ($T_s$) and adhesion between water and mineral surfaces.</li>
  <li><span class="sol-item-num">2.</span> <strong>Governing Equations &amp; Stress Effect:</strong> $h_c = \frac{4 T_s \cos\alpha}{\gamma_w d}$ (Hazen approximation: $h_c = \frac{C}{e D_{10}}$). Capillary water carries negative pore pressure ($u = -\gamma_w h_c$), increasing effective stress ($\sigma' = \sigma + \gamma_w h_c$) and creating apparent cohesion.</li>
</ul>""",
    },
    {
        "id": "2024-Q3b",
        "year": "2024",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_define_permeability",
        "question": "Define Permeability.",
        "solution": r"""<div class="sol-heading">Definition of Permeability:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Permeability:</strong> The engineering property of a porous soil mass that allows water (or other fluids) to flow through its interconnected void spaces under a hydraulic gradient.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Permeability ($k$):</strong> Defined from Darcy's law ($v = k \cdot i$) as the superficial discharge velocity of water under a <strong>unit hydraulic gradient ($i = 1$)</strong>, expressed in $\text{cm/s}$ or $\text{m/day}$.</li>
</ul>""",
    },
    {
        "id": "2024-Q3c",
        "year": "2024",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (c)",
        "marks": 3,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL3",
        "pi": "1.2.1",
        "topic": "Effective Stress Profile & Quick Sand Phenomenon",
        "cluster_id": "geo1_effective_stress_quicksand_theory",
        "question": "Differentiate between total stress, effective stress and neutral stress. What do you understand by quick sand phenomena?",
        "solution": r"""<div class="sol-heading">1. Total, Effective &amp; Neutral Stress (Terzaghi's Principle: $\sigma = \sigma' + u$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Total Stress ($\sigma$):</strong> Gross vertical stress per unit area due to self-weight of soil and surface loads ($\sigma = \sum \gamma_i z_i$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Neutral / Pore Water Pressure ($u$):</strong> Hydrostatic or excess pressure transmitted equally in all directions through pore water ($u = \gamma_w h_w$); offers zero shear resistance.</li>
  <li><span class="sol-item-num">3.</span> <strong>Effective Stress ($\sigma'$):</strong> Intergranular stress transmitted solely through solid grain-to-grain contacts ($\sigma' = \sigma - u$); governs shear strength and compression.</li>
</ul>
<div class="sol-heading">2. Quick Sand Phenomenon (Boiling Condition):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Mechanism:</strong> A hydraulic condition (not a soil type) occurring in fine cohesionless sands/silts under upward seepage when upward seepage pressure ($i \gamma_w$) balances submerged unit weight ($\gamma'$), reducing <strong>effective stress $\sigma' = 0$</strong> and causing total loss of shear strength.</li>
  <li><span class="sol-item-num">2.</span> <strong>Critical Hydraulic Gradient ($i_c$):</strong> $i_c = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e} \approx 1.0$.</li>
</ul>""",
    },
    {
        "id": "2024-Q3d",
        "year": "2024",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (d)",
        "marks": 7,
        "type": "Derivation",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.2.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_falling_head_derivation",
        "question": "What are the different methods of determining coefficient of permeability? With neat sketch derive an expression for computation of coefficient of permeability using falling head method.",
        "solution": SVG_FALLING_HEAD + r"""<div class="sol-heading">1. Methods of Determining Coefficient of Permeability ($k$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Laboratory Methods:</strong> Constant Head Permeability Test (coarse-grained sands/gravels), Falling/Variable Head Test (fine-grained silts/clays), and Consolidation Oedometer Test ($k = C_v m_v \gamma_w$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Field Methods:</strong> Pumping-out tests (Thiem/Dupuit equations for confined &amp; unconfined aquifers) and Pumping-in (borehole/packer) tests.</li>
  <li><span class="sol-item-num">3.</span> <strong>Indirect Empirical Methods:</strong> Allen Hazen's formula ($k = C D_{10}^2$), Kozeny–Carman equation ($k \propto \frac{e^3}{1+e} D_{10}^2$).</li>
</ul>
<div class="sol-heading">2. Derivation of Falling Head Permeability Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Continuity in Time $dt$:</strong> Consider a saturated soil specimen of cross-sectional area $A$ and length $L$ connected to a standpipe of area $a$. When head drops by $-dh$ in small time $dt$, water volume leaving the standpipe equals Darcy flow through the specimen:<br>$$-a \, dh = k \cdot i \cdot A \, dt = k \left(\frac{h}{L}\right) A \, dt$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Separation of Variables &amp; Integration ($h = h_1$ at $t=0$ to $h = h_2$ at $t$):</strong><br>$$-\int_{h_1}^{h_2} \frac{dh}{h} = \frac{k A}{a L} \int_0^t dt \implies \ln\left(\frac{h_1}{h_2}\right) = \frac{k A t}{a L}$$</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final Expression:</strong><br>$$k = \frac{a L}{A t} \ln\left(\frac{h_1}{h_2}\right) = \frac{2.303 \, a L}{A t} \log_{10}\left(\frac{h_1}{h_2}\right)$$<span class="sol-badge-safe">Falling Head Formula Derived</span></li>
</ul>""",
    },
    {
        "id": "2024-Q3d_OR",
        "year": "2024",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (d) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Effective Stress Profile & Quick Sand Phenomenon",
        "cluster_id": "geo1_subsoil_effective_stress_numerical",
        "question": "The subsoil profile of a particular site shows the presence of sandy soil up to 4.50 m below ground (having G = 2.66 & e = 0.65) and from 4.50 m to 7.50 m clayey soil (having γ_sat = 19.6 kN/m³). The water table lies at 1.0 m below ground. Determine the total, neutral and effective stresses at 1.50 m, 3.00 m, 4.50 m and 6.50 m below the ground.",
        "solution": r"""<div class="sol-heading">1. Unit Weights of Soil Layers ($\gamma_w = 9.81\text{ kN/m}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Sand Above WT ($0 - 1.0\text{ m}$, $G = 2.66, e = 0.65$):</strong><br>Formula: $$\gamma_{d,\text{sand}} = \frac{G \gamma_w}{1 + e}$$<br>Substituting PYQ values: $$\gamma_{d,\text{sand}} = \frac{2.66 \times 9.81}{1 + 0.65} = 15.815\text{ kN/m}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Saturated Sand Below WT ($1.0 - 4.5\text{ m}$):</strong><br>Formula: $$\gamma_{\text{sat,sand}} = \frac{(G + e)\gamma_w}{1 + e}$$<br>Substituting PYQ values: $$\gamma_{\text{sat,sand}} = \frac{(2.66 + 0.65) \times 9.81}{1 + 0.65} = 19.679\text{ kN/m}^3$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Saturated Clay ($4.5 - 7.5\text{ m}$):</strong> Given $\gamma_{\text{sat,clay}} = 19.60\text{ kN/m}^3$.</li>
</ul>
<div class="sol-heading">2. Stress Computation at Required Depths:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Stress Formulas:</strong> $$\sigma = \sum \gamma_i \Delta z_i, \qquad u = \gamma_w (z - z_{\text{WT}}) \quad (\text{for } z > z_{\text{WT}}), \qquad \sigma' = \sigma - u$$</li>
</ul>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Depth $z$ (m)</th><th>Total Stress $\sigma$ (kPa)</th><th>Pore Pressure $u$ (kPa)</th><th>Effective Stress $\sigma' = \sigma - u$ (kPa)</th></tr></thead><tbody><tr><td><strong>1.50 m</strong></td><td>$1.0(15.815) + 0.5(19.679) = 25.65$</td><td>$9.81 \times (1.5 - 1.0) = 4.91$</td><td><strong>20.75 kPa</strong></td></tr><tr><td><strong>3.00 m</strong></td><td>$1.0(15.815) + 2.0(19.679) = 55.17$</td><td>$9.81 \times (3.0 - 1.0) = 19.62$</td><td><strong>35.55 kPa</strong></td></tr><tr><td><strong>4.50 m</strong></td><td>$1.0(15.815) + 3.5(19.679) = 84.69$</td><td>$9.81 \times (4.5 - 1.0) = 34.34$</td><td><strong>50.36 kPa</strong></td></tr><tr><td><strong>6.50 m</strong></td><td>$84.69 + 2.0(19.60) = 123.89$</td><td>$9.81 \times (6.5 - 1.0) = 53.96$</td><td><strong>69.94 kPa</strong></td></tr></tbody></table></div>
<ul class="sol-list"><li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σ' at 1.5m, 3.0m, 4.5m, 6.5m = 20.75, 35.55, 50.36, 69.94 kPa</span></li></ul>""",
    },
    {
        "id": "2024-Q4a",
        "year": "2024",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_compression_coefficients",
        "question": "Define Coefficient of Compression & Compression Index.",
        "solution": r"""<div class="sol-heading">Compressibility Parameters:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coefficient of Compressibility ($a_v$):</strong> Slope of the linear void ratio vs effective stress ($e$–$\sigma'$) curve: $a_v = -\frac{\Delta e}{\Delta \sigma'}$ (units: $\text{m}^2/\text{kN}$); decreases with increasing effective stress.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compression Index ($C_c$):</strong> Slope of the straight-line virgin compression portion on a semi-log $e$–$\log_{10}\sigma'$ plot: $C_c = \frac{e_1 - e_2}{\log_{10}(\sigma'_2/\sigma'_1)}$ (dimensionless; constant for normally consolidated clay).</li>
</ul>""",
    },
    {
        "id": "2024-Q4b",
        "year": "2024",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_light_vs_heavy_compaction",
        "question": "Differentiate between Light & Heavy Compaction.",
        "solution": r"""<div class="sol-heading">Light vs Heavy Compaction (IS 2720 Part VII vs Part VIII):</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Specification</th><th>Light (Standard Proctor)</th><th>Heavy (Modified Proctor)</th></tr></thead><tbody><tr><td>Rammer Mass &amp; Drop</td><td>$2.6\text{ kg}$ falling $310\text{ mm}$</td><td>$4.9\text{ kg}$ falling $450\text{ mm}$</td></tr><tr><td>Compaction Layers</td><td>3 layers (25 blows/layer)</td><td>5 layers (25 blows/layer)</td></tr><tr><td>Compactive Energy</td><td>$\sim 595\text{ kJ/m}^3$</td><td>$\sim 2700\text{ kJ/m}^3$ (~4.5 times higher)</td></tr><tr><td>Resulting MDD &amp; OMC</td><td>Lower MDD, Higher OMC</td><td>Higher MDD, Lower OMC (used for highways/airports)</td></tr></tbody></table></div>""",
    },
    {
        "id": "2024-Q4c",
        "year": "2024",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c)",
        "marks": 3,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL3",
        "pi": "1.4.1",
        "topic": "Consolidation Settlement & Time-Rate Calculations",
        "cluster_id": "geo1_consolidation_time_rate",
        "question": "The undisturbed soil sample of soil having field thickness of 6.0 m was tested in the laboratory. The 20 mm thick sample gains 80% consolidation in 4.5 minute under double drainage condition. Determine the time required to achieve same consolidation in the field under single drainage condition. Also determine the coefficient of consolidation.",
        "solution": r"""<div class="sol-heading">1. Time Required in Field ($U = 80\%$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Drainage Paths ($d$):</strong><br>&bull; Lab (double drainage): $d_{\text{lab}} = \frac{H_{\text{lab}}}{2} = \frac{20}{2} = 10\text{ mm} = 1.0\text{ cm}$.<br>&bull; Field (single drainage): $d_{\text{field}} = H_{\text{field}} = 6.0\text{ m} = 6000\text{ mm} = 600\text{ cm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Time Scaling Law ($T_v$ and $C_v$ identical for $U = 80\%$):</strong><br>Formula: $$t_{\text{field}} = t_{\text{lab}} \left(\frac{d_{\text{field}}}{d_{\text{lab}}}\right)^2$$<br>Substituting PYQ values ($t_{\text{lab}} = 4.5\text{ min}$):<br>$$t_{\text{field}} = 4.5 \times \left(\frac{6000}{10}\right)^2 = 1.62 \times 10^6\text{ min} = 1125\text{ days} = \mathbf{3.08\text{ years}}$$</li>
</ul>
<div class="sol-heading">2. Coefficient of Consolidation ($C_v$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Time Factor ($T_v$) for $U = 80\%$ ($U > 60\%$):</strong><br>Formula: $$T_v = 1.781 - 0.933\log_{10}(100 - U\%)$$<br>Substituting PYQ value ($U = 80\%$):<br>$$T_{80} = 1.781 - 0.933\log_{10}(100 - 80) = 0.5671$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Consolidation ($C_v$):</strong><br>Formula: $$C_v = \frac{T_v \, d_{\text{lab}}^2}{t_{\text{lab}}}$$<br>Substituting PYQ values ($d_{\text{lab}} = 1.0\text{ cm}, t_{\text{lab}} = 4.5 \times 60 = 270\text{ s}$):<br>$$C_v = \frac{0.5671 \times (1.0)^2}{270} = \mathbf{2.10 \times 10^{-3}\text{ cm}^2/\text{s}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">tfield = 1125 days (3.08 years) | Cv = 2.10 × 10⁻³ cm²/s</span></li>
</ul>""",
    },
    {
        "id": "2024-Q4d",
        "year": "2024",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (d)",
        "marks": 7,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Casagrande Logarithm of Time Fitting Method",
        "cluster_id": "geo1_casagrande_log_time_fitting",
        "question": "Discuss Casagrande Logarithmic of time fitting method.",
        "solution": SVG_TIME_SETTLEMENT + r"""<div class="sol-heading">Casagrande Logarithm of Time Fitting Method (Determination of $C_v$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plot Dial Reading vs $\log_{10} t$:</strong> During a consolidometer load increment, record dial gauge compression readings ($R$) at $0.25, 0.5, 1, 2, 4, 8, \dots, 1440\text{ min}$ and plot $R$ (increasing downward) against $\log_{10} t$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Determine Corrected Zero Consolidation ($R_0$ for $U = 0\%$):</strong> Because the initial curve ($U < 60\%$) is parabolic ($R \propto \sqrt{t}$), choose two early times $t_1$ and $t_2 = 4 t_1$ (e.g., $0.25\text{ min}$ and $1\text{ min}$) with readings $R_1$ and $R_2$. Measure vertical increment $\Delta R = |R_2 - R_1|$, and mark $R_0$ at a distance $\Delta R$ <strong>above $R_1$</strong> ($R_0 = R_1 - \Delta R$ when $R$ increases downward).</li>
  <li><span class="sol-item-num">3.</span> <strong>Determine $100\%$ Primary Consolidation ($R_{100}$):</strong> Extend the steep straight-line middle segment (primary consolidation tangent) downward to intersect the backward extension of the flat final straight tail (secondary compression tangent); the ordinate of intersection gives $R_{100}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Compute $R_{50}$, Read $t_{50}$ &amp; Evaluate $C_v$:</strong> Locate $R_{50} = \frac{R_0 + R_{100}}{2}$ on the curve to read $t_{50}$ (with double drainage $d = H/2$, $T_{50} = 0.197$):<br>$$C_v = \frac{T_{50} \, d^2}{t_{50}} = \mathbf{\frac{0.197 \, d^2}{t_{50}}}$$</li>
</ul>""",
    },
    {
        "id": "2024-Q4d_OR",
        "year": "2024",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (d) OR",
        "marks": 7,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Embankment & Borrow Pit Earthwork Cost Numericals",
        "cluster_id": "geo1_embankment_borrow_pit",
        "question": "An embankment of 8.0 m height having top width of 4.0 m and side slopes of 1 vertical to 2 horizontal is to be constructed at a dry density of 1.8 gm/cm³. The soil collected from a borrow area is having a void ratio of 0.85. If the owner of borrow area is to be compensated at Rs. 4.50 per cubic meter of excavation, determine the cost of compensation for the embankment of 3.50 km length.",
        "solution": r"""<div class="sol-heading">1. Compacted Embankment Volume ($V_e$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $H = 8.0\text{ m}$, top width $b = 4.0\text{ m}$, side slope $s:1 = 2:1$ ($s = 2$), $L = 3.50\text{ km} = 3500\text{ m}$, $\rho_{d,e} = 1.8\text{ g/cm}^3$, $e_b = 0.85$, rate $= \text{Rs. } 4.50/\text{m}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Cross-Sectional Area ($A$):</strong><br>Formulas: $$B_{\text{bottom}} = b + 2 s H, \qquad A = \frac{b + B_{\text{bottom}}}{2} \times H = (b + sH)H$$<br>Substituting PYQ values:<br>$$B_{\text{bottom}} = 4.0 + 2(2 \times 8.0) = 36.0\text{ m}, \qquad A = \frac{4.0 + 36.0}{2} \times 8.0 = 160\text{ m}^2$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Total Embankment Volume ($V_e$):</strong><br>Formula: $$V_e = A \times L$$<br>Substituting PYQ values:<br>$$V_e = 160 \times 3500 = \mathbf{560,000\text{ m}^3}$$</li>
</ul>
<div class="sol-heading">2. Borrow Pit Volume ($V_b$) &amp; Compensation Cost:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Density of Borrow Soil ($\rho_{d,b}$):</strong> Assuming standard $G_s = 2.70$:<br>Formula: $$\rho_{d,b} = \frac{G_s \rho_w}{1 + e_b}$$<br>Substituting PYQ values ($e_b = 0.85, \rho_w = 1.0\text{ g/cm}^3$):<br>$$\rho_{d,b} = \frac{2.70 \times 1.0}{1 + 0.85} = 1.4595\text{ g/cm}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Borrow Pit Excavation Volume ($V_b$) via Mass Conservation ($V_b \rho_{d,b} = V_e \rho_{d,e}$):</strong><br>Formula: $$V_b = V_e \left(\frac{\rho_{d,e}}{\rho_{d,b}}\right)$$<br>Substituting PYQ values:<br>$$V_b = 560,000 \times \frac{1.80}{1.45946} = \mathbf{690,666.67\text{ m}^3}$$<br>(Note: If $G_s = 2.65$ is assumed, $\rho_{d,b} = 1.4324\text{ g/cm}^3$, $V_b = 703,698.1\text{ m}^3$, Cost = Rs. 31,66,641.51.)</li>
  <li><span class="sol-item-num">3.</span> <strong>Total Compensation Cost:</strong><br>Formula: $$\text{Cost} = V_b \times \text{Rate}$$<br>Substituting PYQ values:<br>$$\text{Cost} = 690,666.67 \times 4.50 = \mathbf{\text{Rs. } 31,08,000}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Cost = Rs. 31,08,000 (assuming Gs = 2.70)</span></li>
</ul>""",
    },
    {
        "id": "2024-Q5a",
        "year": "2024",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)",
        "marks": 2,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.3.1",
        "topic": "Contact Pressure Distribution Under Footings",
        "cluster_id": "geo1_contact_pressure_distribution",
        "question": "Define contact pressure. Show its distribution for different types of soils.",
        "solution": SVG_CONTACT_PRESSURE + r"""<div class="sol-heading">Contact Pressure Distribution:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Contact pressure is the upward reactive pressure exerted by the supporting soil on the underside of a loaded footing.</li>
  <li><span class="sol-item-num">2.</span> <strong>Flexible Footings (Sand &amp; Clay):</strong> Contact pressure is <strong>uniform</strong> ($p = q$) everywhere; settlement dishes downward at the center in clay and at the edges in sand.</li>
  <li><span class="sol-item-num">3.</span> <strong>Rigid Footings:</strong> Settlement is uniform everywhere, causing non-uniform contact pressure: <strong>minimum at center, high at edges</strong> on cohesive clay; <strong>maximum (parabolic) at center, zero/min at edges</strong> on cohesionless sand.</li>
</ul>""",
    },
    {
        "id": "2024-Q5b",
        "year": "2024",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Elastic Theory Assumptions (Boussinesq vs Westergaard)",
        "cluster_id": "geo1_elastic_theory_boussinesq_westergaard",
        "question": "What do you understand by stress distribution in soil? Enumerate the assumptions made in theory of elasticity to derive stresses in soil.",
        "solution": r"""<div class="sol-heading">Stress Distribution &amp; Elastic Theory Assumptions:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Stress Distribution:</strong> Determination of incremental vertical, horizontal, and shear stresses ($\Delta\sigma_z, \Delta\sigma_r, \tau_{rz}$) induced within a soil mass at any depth and offset due to surface foundation loads.</li>
  <li><span class="sol-item-num">2.</span> <strong>Assumptions of Elastic Theory (Boussinesq):</strong><br>&bull; Soil is <strong>semi-infinite</strong>, bounded above by a horizontal surface.<br>&bull; Soil is <strong>homogeneous</strong> and <strong>isotropic</strong> ($E, \nu$ constant in all directions).<br>&bull; Soil is <strong>linearly elastic</strong> (obeys Hooke's law; superposition holds).<br>&bull; Soil is <strong>weightless</strong> and initially unstressed prior to load application.</li>
</ul>""",
    },
    {
        "id": "2024-Q5c",
        "year": "2024",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (c)",
        "marks": 3,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Newmark's Influence Chart",
        "cluster_id": "geo1_newmark_influence_chart",
        "question": "Explain Newmarks' influence chart. How does it help in determining stresses in soils?",
        "solution": r"""<div class="sol-heading">Newmark's Influence Chart:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Construction Principle:</strong> Built from Boussinesq's circular load equation ($r/z = \sqrt{(1 - \sigma_z/q)^{-2/3} - 1}$), featuring concentric circles divided by radial rays into equal-influence area blocks (typically $200$ units, influence factor $I_f = 1/200 = 0.005$).</li>
  <li><span class="sol-item-num">2.</span> <strong>How It Helps:</strong> Evaluates vertical stress $\sigma_z$ under <strong>arbitrarily / irregularly shaped footings</strong> at any depth $z$ without integration: trace the footing plan using chart scale $AB = z$, place the point of interest at chart center, count covered blocks $N_a$, and compute $\sigma_z = I_f \cdot N_a \cdot q$.</li>
</ul>""",
    },
    {
        "id": "2024-Q5d",
        "year": "2024",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (d)",
        "marks": 7,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Boussinesq Point & Line Load Superposition Numericals",
        "cluster_id": "geo1_boussinesq_point_load_numerical",
        "question": "A concentrated load of 200 kN acts at the ground surface. Find the intensity of vertical pressure at a depth of 10 m below the ground surface and situated on the axis of the loading. What will be the vertical pressure at a point at a depth of 5 m and at a distance of 2 m from the axis of loading? Use Boussinesq analysis.",
        "solution": r"""<div class="sol-heading">1. Governing Boussinesq Point Load Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Formula:</strong> $$\sigma_z = \frac{3 Q}{2 \pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2}$$</li>
</ul>
<div class="sol-heading">2. Vertical Stress on Load Axis ($z = 10\text{ m}, r = 0$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Simplified On-Axis Formula ($r = 0$):</strong><br>$$\sigma_z = \frac{3 Q}{2 \pi z^2}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Substituting PYQ Values ($Q = 200\text{ kN}, z = 10\text{ m}$):</strong><br>$$\sigma_z = \frac{3 \times 200}{2\pi (10)^2} = \frac{600}{628.319} = \mathbf{0.955\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">3. Vertical Stress at Offset ($z = 5\text{ m}, r = 2\text{ m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Offset Ratio ($r/z$):</strong> $\frac{r}{z} = \frac{2}{5} = 0.4$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Substituting PYQ Values ($Q = 200\text{ kN}, z = 5\text{ m}, r/z = 0.4$) into Governing Formula:</strong><br>$$\sigma_z = \frac{3 \times 200}{2\pi (5)^2} \left[\frac{1}{1 + (0.4)^2}\right]^{5/2} = 3.8197 \times (1.16)^{-2.5} = 3.8197 \times 0.6901 = \mathbf{2.636\text{ kPa}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">At (z=10m, r=0): 0.955 kPa | At (z=5m, r=2m): 2.636 kPa</span></li>
</ul>""",
    },
    {
        "id": "2024-Q5d_OR",
        "year": "2024",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (d) OR",
        "marks": 7,
        "type": "Derivation",
        "co": "CO5",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Vertical Stress Under Circular & Rectangular Loaded Areas",
        "cluster_id": "geo1_circular_area_stress_derivation",
        "question": "Derive an expression for the vertical stresses for a uniformly loaded circular area.",
        "solution": r"""<div class="sol-heading">Derivation of Vertical Stress Under Uniformly Loaded Circular Area:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Elemental Ring Load ($dQ$):</strong> Consider a circular loaded area of radius $R$ carrying uniform pressure $q$. Take an elementary concentric ring of radius $r$ and thickness $dr$ at depth $z$ below the center:<br>$$dQ = q \cdot (2\pi r \, dr)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Elemental Vertical Stress ($d\sigma_z$) by Boussinesq:</strong><br>$$d\sigma_z = \frac{3 \, dQ}{2\pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2} = \frac{3 q z^3 \, r \, dr}{(r^2 + z^2)^{5/2}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Integration from $r = 0$ to $r = R$:</strong> Let $u = r^2 + z^2 \implies du = 2r \, dr$ (limits $u = z^2$ to $R^2 + z^2$):<br>$$\sigma_z = \frac{3 q z^3}{2} \int_{z^2}^{R^2+z^2} u^{-5/2} \, du = \frac{3 q z^3}{2} \left[-\frac{2}{3} u^{-3/2}\right]_{z^2}^{R^2+z^2} = q z^3 \left[\frac{1}{z^3} - \frac{1}{(R^2 + z^2)^{3/2}}\right]$$</li>
  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Final Expression (with half-cone angle $\cos\theta = \frac{z}{\sqrt{R^2 + z^2}}$):</strong><br>$$\sigma_z = q \left[1 - \frac{1}{\left(1 + (R/z)^2\right)^{3/2}}\right] = q \left(1 - \cos^3\theta\right)$$<span class="sol-badge-safe">Circular Loaded Area Stress Derived</span></li>
</ul>""",
    },

    # =========================================================================
    # APRIL-MAY 2023 EXAMINATION (27 QUESTIONS)
    # =========================================================================
    {
        "id": "2023-Q1a_i",
        "year": "2023",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)(i)",
        "marks": 4,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Scope of Geotechnical Engineering in Civil Works",
        "cluster_id": "geo1_scope_geotechnical_engineering",
        "question": "Discuss the scope of Geotechnical Engineering from view point of pavement design.",
        "solution": r"""<div class="sol-heading">Scope of Geotechnical Engineering in Pavement Design:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Subgrade Characterization:</strong> Classifying subgrade soils (HRB/AASHTO &amp; ISCS) and evaluating bearing stiffness via CBR (flexible pavements) and Modulus of Subgrade Reaction $k$ from Plate Load Tests (rigid pavements).</li>
  <li><span class="sol-item-num">2.</span> <strong>Compaction &amp; Earthwork Control:</strong> Determining Heavy Proctor MDD and OMC to compact subgrades and granular sub-bases against traffic rutting and differential settlement.</li>
  <li><span class="sol-item-num">3.</span> <strong>Subsurface Drainage &amp; Frost Control:</strong> Managing groundwater table, capillary rise, and frost heave using drainage blankets and filter layers.</li>
  <li><span class="sol-item-num">4.</span> <strong>Soil Stabilization:</strong> Treating weak or expansive subgrades (Montmorillonite / Black Cotton Soil) with lime, cement, fly ash, or geosynthetics to prevent pavement cracking.</li>
</ul>""",
    },
    {
        "id": "2023-Q1a_ii",
        "year": "2023",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)(ii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Soil Structures (Single-Grained, Honeycomb & Flocculent)",
        "cluster_id": "geo1_soil_structures",
        "question": "Discuss various soil structures.",
        "solution": SVG_SOIL_STRUCTURES + r"""<div class="sol-heading">Principal Soil Structures:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Structure Type</th><th>Soil &amp; Particle Size</th><th>Arrangement &amp; Engineering Behaviour</th></tr></thead><tbody><tr><td><strong>Single-Grained</strong></td><td>Coarse gravels &amp; sands ($&gt;0.02\text{ mm}$)</td><td>Grain-to-grain contact governed by gravity; stable under static load, densifies under vibration.</td></tr><tr><td><strong>Honeycomb</strong></td><td>Fine sands &amp; silts ($0.02 - 0.002\text{ mm}$)</td><td>Arched chains with large voids held by surface attraction; collapses suddenly under shock/vibration.</td></tr><tr><td><strong>Flocculent</strong></td><td>Marine clays ($&lt;0.002\text{ mm}$)</td><td>Edge-to-face attraction (card-house); high void ratio, high undisturbed strength, high sensitivity on remolding.</td></tr><tr><td><strong>Dispersed</strong></td><td>Remolded / freshwater clays</td><td>Face-to-face parallel orientation due to repulsion; low permeability, anisotropic strength, high shrinkage.</td></tr><tr><td><strong>Coarse-Skeleton / Composite</strong></td><td>Sand–clay mixtures</td><td>Coarse grains form a load-bearing skeleton bridged by clay/silt matrix.</td></tr></tbody></table></div>""",
    },
    {
        "id": "2023-Q1a_iii",
        "year": "2023",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)(iii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Clay Minerals (Kaolinite, Illite & Montmorillonite)",
        "cluster_id": "geo1_clay_minerals",
        "question": "Write a note on Illite clay mineral.",
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">Illite Clay Mineral (2 : 1 Non-Expanding Mineral):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Structural Arrangement:</strong> Each $2:1$ unit consists of one octahedral <strong>Gibbsite sheet</strong> sandwiched between two tetrahedral <strong>Silica sheets</strong> (basal spacing $\sim 10\text{ Å}$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Interlayer Bonding:</strong> Isomorphous substitution of $\text{Si}^{4+}$ by $\text{Al}^{3+}$ produces a net negative charge neutralized by non-exchangeable <strong>Potassium ($\text{K}^+$) ions</strong> fitting snugly into hexagonal oxygen rings, holding adjacent sheets firmly.</li>
  <li><span class="sol-item-num">3.</span> <strong>Physical Properties:</strong> Specific surface area $\sim 65–100\text{ m}^2/\text{g}$, activity $A_c \approx 0.5–1.0$, liquid limit $\sim 60–120\%$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Engineering Behaviour &amp; Occurrence:</strong> Exhibits moderate swelling, shrinkage, compressibility, and shear strength — intermediate between Kaolinite and Montmorillonite; commonly occurs in alluvial clays and shales.</li>
</ul>""",
    },
    {
        "id": "2023-Q1a_iv",
        "year": "2023",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (a)(iv)",
        "marks": 4,
        "type": "Theory",
        "co": "CO1",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_iscs_classification_theory",
        "question": "Describe ISCS in detail.",
        "solution": r"""<div class="sol-heading">Indian Standard Soil Classification System (IS 1498 : 1970):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse-Grained Soils (&gt;50% retained on 75 &mu;m sieve):</strong><br>&bull; <strong>Gravels (G)</strong> if &gt;50% of coarse fraction $&gt; 4.75\text{ mm}$; <strong>Sands (S)</strong> if &gt;50% $&lt; 4.75\text{ mm}$.<br>&bull; <strong>Fines &lt;5%:</strong> <strong>W</strong> (well-graded: $C_u > 4$ for G / $>6$ for S, $1 \le C_c \le 3$) or <strong>P</strong> (poorly graded).<br>&bull; <strong>Fines &gt;12%:</strong> <strong>M</strong> (silty, below A-line) or <strong>C</strong> (clayey, above A-line).<br>&bull; <strong>Fines 5–12%:</strong> Dual boundary symbols (e.g., <strong>GW-GC, SW-SM</strong>).</li>
  <li><span class="sol-item-num">2.</span> <strong>Fine-Grained Soils (&ge;50% passing 75 &mu;m sieve):</strong> Classified on Casagrande's Plasticity Chart ($I_p = 0.73(w_L - 20)$) into 3 compressibility sub-zones:<br>&bull; <strong>Low (L):</strong> $w_L < 35\%$ (CL, ML, OL)<br>&bull; <strong>Intermediate (I):</strong> $35\% \le w_L \le 50\%$ (CI, MI, OI)<br>&bull; <strong>High (H):</strong> $w_L > 50\%$ (CH, MH, OH)</li>
  <li><span class="sol-item-num">3.</span> <strong>Peat &amp; Highly Organic Soils (Pt):</strong> Identified visually by fibrous organic texture, dark colour, spongy feel, and organic odour.</li>
</ul>""",
    },
    {
        "id": "2023-Q1b",
        "year": "2023",
        "unit": 1,
        "unit_name": UNIT_NAMES[1],
        "q_no": "Q.1 (b)",
        "marks": 2,
        "type": "Numerical",
        "co": "CO1",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Soil Classification System (USCS / ISCS)",
        "cluster_id": "geo1_uscs_classification_numerical",
        "question": "Following are the observations of gradation & consistency tests performed on a soil: (i) +75μ fraction = 66%, (ii) 4.75 mm fraction = 35%, (iii) Liquid Limit = 28% & (iv) Plastic Limit = 15%. Classify the soil as per USCS.",
        "solution": r"""<div class="sol-heading">USCS Classification Steps:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Soil Fractions:</strong><br>Formulas: $$F = 100 - (\%\text{ retained on } 75\,\mu\text{m}), \qquad S_f = (\%\text{ retained on } 75\,\mu\text{m}) - G$$<br>Substituting PYQ values ($+75\,\mu\text{m} = 66\%, G = +4.75\text{ mm} = 35\%$):<br>&bull; Coarse fraction $= 66\% > 50\% \implies$ <strong>Coarse-Grained Soil</strong>; Fines $F = 100 - 66 = 34\% > 12\%$.<br>&bull; Gravel $G = 35\%$, Sand $S_f = 66 - 35 = 31\%$. Since Gravel ($35\%$) &gt; Sand ($31\%$), major group is <strong>Gravel (G)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Index &amp; A-Line Check:</strong><br>Formulas: $$I_p = w_L - w_P, \qquad I_{p,\text{A-line}} = 0.73(w_L - 20)$$<br>Substituting PYQ values ($w_L = 28\%, w_P = 15\%$):<br>$$I_p = 28 - 15 = 13\%, \qquad I_{p,\text{A-line}} = 0.73(28 - 20) = 5.84\%$$<br>Since $I_p (13\%) > I_{p,\text{A-line}} (5.84\%)$ and $I_p > 7\%$, fines are clayey (<strong>C</strong>).</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">USCS Symbol: GC (Clayey Gravel)</span></li>
</ul>""",
    },
    {
        "id": "2023-Q2a_i",
        "year": "2023",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)(i)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO2",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_shrinkage_limit_ratio_numerical",
        "question": "The liquid limit & plastic limit of a soil are respectively 45% and 28%. The percentage volume change from liquid limit to dry state is 40% of the dry volume while the percentage volume change from plastic limit to dry state is 18% of the dry volume. Determine the shrinkage limit and shrinkage ratio.",
        "solution": r"""<div class="sol-heading">1. Linear Volumetric Shrinkage Relation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Equation:</strong> Above the shrinkage limit ($w_S$), volumetric shrinkage relative to dry volume $V_d$ varies linearly with water content:<br>$$VS(\%) = \frac{V - V_d}{V_d} \times 100 = SR \cdot (w - w_S)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Form Two Simultaneous Equations:</strong><br>&bull; At $w_L = 45\%$: $40 = SR(45 - w_S)$ --- (i)<br>&bull; At $w_P = 28\%$: $18 = SR(28 - w_S)$ --- (ii)</li>
</ul>
<div class="sol-heading">2. Solve for $w_S$ and $SR$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Divide (i) by (ii):</strong><br>$$\frac{40}{18} = \frac{45 - w_S}{28 - w_S} \implies 40(28 - w_S) = 18(45 - w_S) \implies 1120 - 40 w_S = 810 - 18 w_S \implies 22 w_S = 310 \implies w_S = \mathbf{14.09\%}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Shrinkage Ratio ($SR$):</strong><br>Formula: $$SR = \frac{VS_L}{w_L - w_S}$$<br>Substituting PYQ values ($VS_L = 40\%, w_L = 45\%, w_S = 14.09\%$):<br>$$SR = \frac{40}{45 - 14.09} = \mathbf{1.294}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Shrinkage Limit wS = 14.09% | Shrinkage Ratio SR = 1.294</span></li>
</ul>""",
    },
    {
        "id": "2023-Q2a_ii",
        "year": "2023",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)(ii)",
        "marks": 4,
        "type": "Derivation",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.2.1",
        "topic": "Three-Phase Soil System & Phase Relationships",
        "cluster_id": "geo1_three_phase_derivations",
        "question": "Derive a relationship between dry density, percentage air void, specific gravity & water content.",
        "solution": SVG_THREE_PHASE + r"""<div class="sol-heading">Derivation of $\rho_d$ in terms of $n_a, G_s, w$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Volume Decomposition:</strong> Total soil volume $V = V_a + V_w + V_s$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Divide Throughout by $V$:</strong><br>$$1 = \frac{V_a}{V} + \frac{V_w}{V} + \frac{V_s}{V}$$<br>Substitute percentage air voids $n_a = \frac{V_a}{V}$, $V_w = \frac{M_w}{\rho_w} = \frac{w M_s}{\rho_w}$, and $V_s = \frac{M_s}{G_s \rho_w}$:<br>$$1 - n_a = \frac{w M_s}{V \rho_w} + \frac{M_s}{V G_s \rho_w} = \frac{\rho_d}{\rho_w}\left(w + \frac{1}{G_s}\right) = \frac{\rho_d}{G_s \rho_w}(1 + w G_s)$$</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final Expression:</strong><br>$$\rho_d = \frac{(1 - n_a) \, G_s \, \rho_w}{1 + w \, G_s} \quad \left(\text{and in unit weight: } \gamma_d = \frac{(1 - n_a) G_s \gamma_w}{1 + w G_s}\right)$$<span class="sol-badge-safe">Relationship Derived</span></li>
</ul>""",
    },
    {
        "id": "2023-Q2a_iii",
        "year": "2023",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)(iii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL2",
        "pi": "1.3.1",
        "topic": "Stokes' Law & Sedimentation (Hydrometer) Analysis",
        "cluster_id": "geo1_stokes_law_theory",
        "question": "Discuss Stoke's law. How it is useful in sedimentation analysis?",
        "solution": r"""<div class="sol-heading">1. Statement of Stokes' Law:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Terminal Velocity Equation:</strong> A spherical particle of diameter $D$ and unit weight $\gamma_s$ falling freely in an infinite quiescent liquid of unit weight $\gamma_w$ and dynamic viscosity $\mu$ attains a constant terminal velocity $v$:<br>$$v = \frac{\gamma_s - \gamma_w}{18 \mu} D^2 = \frac{(G_s - 1)\gamma_w}{18 \mu} D^2$$</li>
</ul>
<div class="sol-heading">2. Use in Sedimentation Analysis (Pipette &amp; Hydrometer Methods):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Particle Size Determination ($&lt;75\,\mu\text{m}$):</strong> Sieve analysis cannot separate silt and clay particles finer than $75\,\mu\text{m}$. By measuring settling time $t$ through effective depth $H_e$ ($v = H_e / t$), maximum particle diameter remaining in suspension is computed directly:<br>$$D = \sqrt{\frac{18 \mu H_e}{(G_s - 1)\gamma_w t}}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Grain-Size Distribution Curve:</strong> Measuring suspension density via pipette or hydrometer at standard intervals yields percentage finer $N$ vs $D$ down to $0.002\text{ mm}$ to separate silt and clay fractions.</li>
</ul>""",
    },
    {
        "id": "2023-Q2a_iv",
        "year": "2023",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (a)(iv)",
        "marks": 4,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Consistency Limits, Indices & Shrinkage Factors",
        "cluster_id": "geo1_consistency_limits_indices_theory",
        "question": "Define liquidity index, consistency index, toughness index and flow index.",
        "solution": r"""<div class="sol-heading">Soil Consistency &amp; Atterberg Indices:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquidity Index ($I_L$):</strong> $I_L = \frac{w - w_P}{I_p}$. Indicates closeness of natural water content $w$ to the liquid limit ($I_L = 0$ at $w_P$, $I_L = 1$ at $w_L$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong> $I_C = \frac{w_L - w}{I_p} = 1 - I_L$. Measures relative firmness/stiffness of undisturbed cohesive soil ($I_C > 1$ stiff, $I_C < 0$ liquid).</li>
  <li><span class="sol-item-num">3.</span> <strong>Flow Index ($I_f$):</strong> Slope of the semi-log flow curve ($w$ vs $\log_{10} N$) from Casagrande liquid limit test: $I_f = \frac{w_1 - w_2}{\log_{10}(N_2 / N_1)}$; measures rate of shear strength loss with increasing water content.</li>
  <li><span class="sol-item-num">4.</span> <strong>Toughness Index ($I_t$):</strong> $I_t = \frac{I_p}{I_f}$ (normally $0–3$). Indicates shear strength of soil at its plastic limit (crumbling resistance).</li>
</ul>""",
    },
    {
        "id": "2023-Q2b",
        "year": "2023",
        "unit": 2,
        "unit_name": UNIT_NAMES[2],
        "q_no": "Q.2 (b)",
        "marks": 2,
        "type": "Theory",
        "co": "CO2",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Index Properties of Soils",
        "cluster_id": "geo1_index_properties_list",
        "question": "List any five index properties.",
        "solution": r"""<div class="sol-heading">Five Important Index Properties of Soil:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Water / Moisture Content ($w$)</strong> — governs unit weight, consistency, and compaction behaviour.</li>
  <li><span class="sol-item-num">2.</span> <strong>Specific Gravity of Solids ($G_s$)</strong> — essential for phase calculations and sedimentation analysis.</li>
  <li><span class="sol-item-num">3.</span> <strong>Particle Size Distribution (Gradation: $C_u, C_c$)</strong> — classifies coarse-grained soils and filter criteria.</li>
  <li><span class="sol-item-num">4.</span> <strong>Atterberg Consistency Limits ($w_L, w_P, w_S$)</strong> — classifies fine-grained soils and predicts compressibility.</li>
  <li><span class="sol-item-num">5.</span> <strong>In-Situ Unit Weight &amp; Relative Density ($I_D$)</strong> — indicates compactness and shear resistance of granular deposits.</li>
</ul>""",
    },
    {
        "id": "2023-Q3a_i",
        "year": "2023",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)(i)",
        "marks": 4,
        "type": "Derivation",
        "co": "CO3",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_falling_head_derivation",
        "question": "Describe the variable head method of determining the coefficient of permeability. Draw the neat sketch of the apparatus.",
        "solution": SVG_FALLING_HEAD + r"""<div class="sol-heading">Variable (Falling) Head Permeability Method (Fine-Grained Soils):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Applicability:</strong> Used for low-permeability soils (fine sands, silts, and clays) where discharge volume is too small for accurate measurement in a constant-head test.</li>
  <li><span class="sol-item-num">2.</span> <strong>Test Procedure:</strong> Place saturated soil specimen (cross-sectional area $A$, length $L$) in the permeameter cylinder connected to a narrow graduated standpipe (area $a$). Allow water to flow through the specimen and record initial head $h_1$ at $t=0$ and final head $h_2$ after elapsed time $t$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Derivation &amp; Governing Equation:</strong> Equating standpipe drop rate $-a\,dh$ to Darcy flow $k\left(\frac{h}{L}\right)A\,dt$ and integrating from $h_1$ to $h_2$ over $0$ to $t$:<br>$$k = \frac{a L}{A t} \ln\left(\frac{h_1}{h_2}\right) = \mathbf{\frac{2.303 \, a L}{A t} \log_{10}\left(\frac{h_1}{h_2}\right)}$$</li>
</ul>""",
    },
    {
        "id": "2023-Q3a_ii",
        "year": "2023",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)(ii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Effective Stress Profile & Quick Sand Phenomenon",
        "cluster_id": "geo1_effective_stress_quicksand_theory",
        "question": "Differentiate between total stress, effective stress and neutral stress. What do you understand by quick sand phenomena?",
        "solution": r"""<div class="sol-heading">1. Total, Effective &amp; Neutral Stress ($\sigma = \sigma' + u$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Total Stress ($\sigma$):</strong> Gross vertical pressure carried jointly by soil skeleton and pore water ($\sigma = \sum \gamma_i z_i$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Neutral Stress / Pore Water Pressure ($u$):</strong> Hydrostatic pressure in pore water ($u = \gamma_w h_w$); acts equally in all directions and cannot sustain shear stress.</li>
  <li><span class="sol-item-num">3.</span> <strong>Effective Stress ($\sigma'$):</strong> Net intergranular contact stress ($\sigma' = \sigma - u$) controlling shear strength, compressibility, and stability.</li>
</ul>
<div class="sol-heading">2. Quick Sand Phenomenon (Boiling):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Mechanism:</strong> Complete loss of shear strength in fine cohesionless sand/silt when upward seepage force ($j = i \gamma_w$) equals submerged unit weight ($\gamma'$), reducing effective stress $\sigma' = 0$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Critical Hydraulic Gradient ($i_c$):</strong> $i_c = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e} \approx 1.0$.</li>
</ul>""",
    },
    {
        "id": "2023-Q3a_iii",
        "year": "2023",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)(iii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO3",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Permeability Tests (Falling Head, Constant Head) & Darcy's Law",
        "cluster_id": "geo1_darcy_law_seepage",
        "question": "What is Darcy law? What do you understand by seepage pressure? What is its importance?",
        "solution": r"""<div class="sol-heading">1. Darcy's Law:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Statement:</strong> For steady laminar flow through saturated homogeneous soil, discharge velocity $v$ is directly proportional to hydraulic gradient $i$: $v = k \cdot i$ and discharge $q = k \cdot i \cdot A$.</li>
</ul>
<div class="sol-heading">2. Seepage Pressure &amp; Its Engineering Importance:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Seepage Pressure ($p_s$):</strong> Viscous drag force exerted by percolating water on soil grains in the direction of flow, equal to $p_s = h \gamma_w$ (seepage force per unit volume $j = i \gamma_w$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Engineering Importance:</strong><br>&bull; <strong>Downward seepage</strong> adds $j$ to $\gamma'$ ($\sigma' = \gamma' z + i \gamma_w z$), increasing effective stress and slope stability.<br>&bull; <strong>Upward seepage</strong> subtracts $j$ from $\gamma'$ ($\sigma' = \gamma' z - i \gamma_w z$), causing <strong>boiling / piping / quick sand</strong> beneath cofferdams, sheet piles, and weirs when $i \ge i_c$.</li>
</ul>""",
    },
    {
        "id": "2023-Q3a_iv",
        "year": "2023",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (a)(iv)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Effective Stress Profile & Quick Sand Phenomenon",
        "cluster_id": "geo1_subsoil_effective_stress_numerical",
        "question": "The subsoil profile of a particular site shows the presence of sandy soil up to 4.0 m below ground (having G = 2.66 & e = 0.65) and from 4.0 m to 8.0 m clayey soil (having γ_sat = 19.6 kN/m³). The water table lies at 1.0 m below ground. Determine the total, neutral and effective stresses at 1.50 m, 3.50 m and 5.50 m below the ground.",
        "solution": r"""<div class="sol-heading">1. Layer Unit Weights ($\gamma_w = 9.81\text{ kN/m}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Sand ($0 - 1.0\text{ m}$, $G = 2.66, e = 0.65$):</strong><br>Formula: $$\gamma_{d,\text{sand}} = \frac{G \gamma_w}{1 + e}$$<br>Substituting PYQ values: $$\gamma_{d,\text{sand}} = \frac{2.66 \times 9.81}{1 + 0.65} = 15.815\text{ kN/m}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Saturated Sand ($1.0 - 4.0\text{ m}$):</strong><br>Formula: $$\gamma_{\text{sat,sand}} = \frac{(G + e)\gamma_w}{1 + e}$$<br>Substituting PYQ values: $$\gamma_{\text{sat,sand}} = \frac{(2.66 + 0.65) \times 9.81}{1 + 0.65} = 19.679\text{ kN/m}^3$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Saturated Clay ($4.0 - 8.0\text{ m}$):</strong> Given $\gamma_{\text{sat,clay}} = 19.60\text{ kN/m}^3$.</li>
</ul>
<div class="sol-heading">2. Stress Computation at Required Depths:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Stress Formulas:</strong> $$\sigma = \sum \gamma_i \Delta z_i, \qquad u = \gamma_w (z - z_{\text{WT}}) \quad (\text{for } z > z_{\text{WT}}), \qquad \sigma' = \sigma - u$$</li>
</ul>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Depth $z$ (m)</th><th>Total Stress $\sigma$ (kPa)</th><th>Pore Pressure $u$ (kPa)</th><th>Effective Stress $\sigma' = \sigma - u$ (kPa)</th></tr></thead><tbody><tr><td><strong>1.50 m</strong></td><td>$1.0(15.815) + 0.5(19.679) = 25.65$</td><td>$9.81 \times (1.5 - 1.0) = 4.91$</td><td><strong>20.75 kPa</strong></td></tr><tr><td><strong>3.50 m</strong></td><td>$1.0(15.815) + 2.5(19.679) = 65.01$</td><td>$9.81 \times (3.5 - 1.0) = 24.53$</td><td><strong>40.49 kPa</strong></td></tr><tr><td><strong>5.50 m</strong></td><td>$1.0(15.815) + 3.0(19.679) + 1.5(19.60) = 104.25$</td><td>$9.81 \times (5.5 - 1.0) = 44.15$</td><td><strong>60.11 kPa</strong></td></tr></tbody></table></div>
<ul class="sol-list"><li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σ' at 1.5m, 3.5m, 5.5m = 20.75, 40.49, 60.11 kPa</span></li></ul>""",
    },
    {
        "id": "2023-Q3b",
        "year": "2023",
        "unit": 3,
        "unit_name": UNIT_NAMES[3],
        "q_no": "Q.3 (b)",
        "marks": 2,
        "type": "Numerical",
        "co": "CO3",
        "bl": "BL4",
        "pi": "1.3.1",
        "topic": "Capillary Rise & Surface Tension in Soils",
        "cluster_id": "geo1_capillary_rise_numerical",
        "question": "The capillary rise in a soil A with D₁₀ = 0.075 mm is 75 cm. Determine the capillary rise in another soil B having D₁₀ = 0.25 mm, assuming both soils have same void ratio.",
        "solution": r"""<div class="sol-heading">Capillary Rise Calculation (Hazen's Formula):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formulas:</strong> Since void ratio $e$ and constant $C$ are identical for both soils:<br>$$h_c = \frac{C}{e D_{10}} \implies h_{c,A} \cdot D_{10,A} = h_{c,B} \cdot D_{10,B} \implies h_{c,B} = h_{c,A} \left(\frac{D_{10,A}}{D_{10,B}}\right)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Substituting PYQ Values ($h_{c,A} = 75\text{ cm}, D_{10,A} = 0.075\text{ mm}, D_{10,B} = 0.25\text{ mm}$):</strong><br>$$h_{c,B} = 75 \times \left(\frac{0.075}{0.25}\right) = \mathbf{22.50\text{ cm}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Capillary Rise hc,B = 22.50 cm</span></li>
</ul>""",
    },
    {
        "id": "2023-Q4a_i",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)(i)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_terzaghi_consolidation_theory_derivation",
        "question": "Discuss various assumptions of Terzaghi's theory of consolidation.",
        "solution": r"""<div class="sol-heading">Assumptions of Terzaghi's 1D Consolidation Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Homogeneous &amp; Fully Saturated:</strong> Soil mass is homogeneous, isotropic, and $100\%$ saturated.</li>
  <li><span class="sol-item-num">2.</span> <strong>Incompressible Constituents:</strong> Soil mineral grains and pore water are completely incompressible; volume change equals pore water expelled.</li>
  <li><span class="sol-item-num">3.</span> <strong>1D Flow &amp; Compression:</strong> Drainage of pore water and soil compression occur strictly along the vertical direction.</li>
  <li><span class="sol-item-num">4.</span> <strong>Validity of Darcy's Law &amp; Constant Parameters:</strong> Darcy's law holds throughout consolidation; $k$, $m_v$, and $C_v$ stay constant during a given pressure increment.</li>
  <li><span class="sol-item-num">5.</span> <strong>Linear $e$–$\sigma'$ &amp; No Creep:</strong> Void ratio varies linearly with effective stress over small increments, and secondary compression is neglected.</li>
</ul>""",
    },
    {
        "id": "2023-Q4a_ii",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)(ii)",
        "marks": 3,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Consolidation Settlement & Time-Rate Calculations",
        "cluster_id": "geo1_consolidation_time_rate",
        "question": "The undisturbed soil sample of soil having field thickness of 6.0 m was tested in the laboratory. The 20 mm thick sample gains 90% consolidation in 5.5 minute under double drainage condition. Determine the time required to achieve 90% consolidation in the field under single drainage condition.",
        "solution": r"""<div class="sol-heading">Field Consolidation Time Calculation ($U = 90\%$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Drainage Paths ($d$):</strong><br>Formulas: $d_{\text{lab}} = \frac{H_{\text{lab}}}{2}$ (double drainage); $\quad d_{\text{field}} = H_{\text{field}}$ (single drainage).<br>Substituting PYQ values: $d_{\text{lab}} = \frac{20}{2} = 10\text{ mm}$, $\quad d_{\text{field}} = 6.0\text{ m} = 6000\text{ mm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Time Scaling Law ($T_{90}$ and $C_v$ identical):</strong><br>Formula: $$t_{\text{field}} = t_{\text{lab}} \left(\frac{d_{\text{field}}}{d_{\text{lab}}}\right)^2$$<br>Substituting PYQ values ($t_{\text{lab}} = 5.5\text{ min}$):<br>$$t_{\text{field}} = 5.5 \times \left(\frac{6000}{10}\right)^2 = 1.98 \times 10^6\text{ min} = 1375\text{ days} = \mathbf{3.77\text{ years}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">tfield = 1375 days (3.77 years)</span></li>
</ul>""",
    },
    {
        "id": "2023-Q4a_iii",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (a)(iii)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Casagrande Logarithm of Time Fitting Method",
        "cluster_id": "geo1_casagrande_log_time_fitting",
        "question": "Discuss Casagrande Logarithmic of time fitting method.",
        "solution": SVG_TIME_SETTLEMENT + r"""<div class="sol-heading">Casagrande Log-Time Fitting Procedure:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plot Curve:</strong> Plot compression dial reading ($R$, increasing downward) vs $\log_{10} t$ for a given load increment.</li>
  <li><span class="sol-item-num">2.</span> <strong>Find $R_0$ ($U=0\%$):</strong> Pick two times $t_1$ and $t_2 = 4t_1$ on the initial parabolic curve; measure $\Delta R = |R_2 - R_1|$ and mark $R_0 = R_1 - \Delta R$ upward above $R_1$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Find $R_{100}$ ($U=100\%$):</strong> Intersect the steep primary straight-line tangent and the flat secondary compression straight tail to obtain $R_{100}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Compute $C_v$:</strong> Locate $R_{50} = \frac{R_0 + R_{100}}{2}$, read $t_{50}$ from the curve, and evaluate $C_v = \frac{0.197 \, d^2}{t_{50}}$.</li>
</ul>""",
    },
    {
        "id": "2023-Q4b_i",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)(i)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_proctor_energy_zavl",
        "question": "Discuss the effect of amount & method of compaction on the compaction parameters.",
        "solution": SVG_PROCTOR_ENERGY + r"""<div class="sol-heading">Effect of Compaction Effort &amp; Method on OMC and MDD:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Amount of Compaction Energy:</strong> Increasing compactive effort (heavier rammer, higher drop, more blows) expels more air and packs grains closer — <strong>MDD increases</strong> and <strong>OMC decreases</strong> (peaks align along the Line of Optimums).</li>
  <li><span class="sol-item-num">2.</span> <strong>Method of Compaction:</strong><br>&bull; <strong>Kneading / Sheepsfoot roller:</strong> Most effective for cohesive clays (breaks clods, produces dispersed structure on wet side of OMC).<br>&bull; <strong>Vibratory compaction:</strong> Best for cohesionless sands and gravels.<br>&bull; <strong>Static / Smooth-wheel compaction:</strong> Used for finishing granular road bases and thin lifts.</li>
</ul>""",
    },
    {
        "id": "2023-Q4b_ii",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)(ii)",
        "marks": 3,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_proctor_energy_zavl",
        "question": "Define zero air void line and line of optimum. How a zero air void line is drawn?",
        "solution": SVG_PROCTOR_ZAVL + r"""<div class="sol-heading">1. Zero Air Voids Line (ZAVL) &amp; Line of Optimums:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Zero Air Voids Line (ZAVL):</strong> Theoretical upper-bound curve showing maximum attainable dry unit weight at $100\%$ saturation ($S = 1.0$, air content $n_a = 0$). No laboratory compaction curve can lie to the right of ZAVL.</li>
  <li><span class="sol-item-num">2.</span> <strong>Line of Optimums:</strong> Smooth line connecting the peaks (MDD, OMC) of compaction curves obtained at varying compactive efforts; lies roughly parallel to ZAVL (typically around $S \approx 80–85\%$).</li>
</ul>
<div class="sol-heading">2. Plotting the Zero Air Voids Line:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Equation:</strong> Select several water contents $w$ (e.g., $10\%, 15\%, 20\%, 25\%$) and compute $\gamma_{d,\text{ZAV}}$ for known $G_s$:<br>$$\gamma_{d,\text{ZAV}} = \frac{G_s \gamma_w}{1 + w G_s}$$</li>
</ul>""",
    },
    {
        "id": "2023-Q4b_iii",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (b)(iii)",
        "marks": 3,
        "type": "Numerical",
        "co": "CO4",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Embankment & Borrow Pit Earthwork Cost Numericals",
        "cluster_id": "geo1_embankment_borrow_pit",
        "question": "An embankment of 5.0 m height having top width of 6.0 m and side slopes of 1 vertical to 2 horizontal is to be constructed at a dry density of 1.8 gm/cm³. The soil collected from a borrow area is having a void ratio of 0.85. If the owner of borrow area is to be compensated at Rs. 4.50 per cubic meter of excavation, determine the cost of compensation for the embankment of 2.0 km length.",
        "solution": r"""<div class="sol-heading">1. Compacted Embankment Volume ($V_e$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $H = 5.0\text{ m}$, top width $b = 6.0\text{ m}$, side slope $s:1 = 2:1$ ($s = 2$), $L = 2.0\text{ km} = 2000\text{ m}$, $\rho_{d,e} = 1.8\text{ g/cm}^3$, $e_b = 0.85$, rate $= \text{Rs. } 4.50/\text{m}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Cross-Sectional Area ($A$):</strong><br>Formulas: $$B_{\text{bottom}} = b + 2 s H, \qquad A = \frac{b + B_{\text{bottom}}}{2} \times H$$<br>Substituting PYQ values:<br>$$B_{\text{bottom}} = 6.0 + 2(2 \times 5.0) = 26.0\text{ m}, \qquad A = \frac{6.0 + 26.0}{2} \times 5.0 = 80\text{ m}^2$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Total Embankment Volume ($V_e$):</strong><br>Formula: $$V_e = A \times L$$<br>Substituting PYQ values: $$V_e = 80 \times 2000 = \mathbf{160,000\text{ m}^3}$$</li>
</ul>
<div class="sol-heading">2. Borrow Volume ($V_b$) &amp; Compensation Cost:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Borrow Dry Density ($\rho_{d,b}$):</strong> Assuming $G_s = 2.70$:<br>Formula: $$\rho_{d,b} = \frac{G_s \rho_w}{1 + e_b}$$<br>Substituting PYQ values ($e_b = 0.85, \rho_w = 1.0\text{ g/cm}^3$):<br>$$\rho_{d,b} = \frac{2.70 \times 1.0}{1 + 0.85} = 1.4595\text{ g/cm}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Borrow Excavation Volume ($V_b$) via Mass Conservation ($V_b \rho_{d,b} = V_e \rho_{d,e}$):</strong><br>Formula: $$V_b = V_e \left(\frac{\rho_{d,e}}{\rho_{d,b}}\right)$$<br>Substituting PYQ values:<br>$$V_b = 160,000 \times \frac{1.80}{1.45946} = \mathbf{197,333.33\text{ m}^3}$$<br>(Note: With $G_s = 2.65$, $\rho_{d,b} = 1.4324\text{ g/cm}^3$, $V_b = 201,056.6\text{ m}^3$ and Cost = Rs. 9,04,754.72.)</li>
  <li><span class="sol-item-num">3.</span> <strong>Total Compensation Cost:</strong><br>Formula: $$\text{Cost} = V_b \times \text{Rate}$$<br>Substituting PYQ values:<br>$$\text{Cost} = 197,333.33 \times 4.50 = \mathbf{\text{Rs. } 8,88,000}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Cost = Rs. 8,88,000 (assuming Gs = 2.70)</span></li>
</ul>""",
    },
    {
        "id": "2023-Q4c",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c)",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Proctor Compaction, OMC/MDD & Zero Air Voids Line",
        "cluster_id": "geo1_light_vs_heavy_compaction",
        "question": "Differentiate between light & heavy compaction (any two difference).",
        "solution": r"""<div class="sol-heading">Key Differences — Light vs Heavy Compaction:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Rammer, Drop &amp; Layers:</strong> Light (Standard Proctor) uses a $2.6\text{ kg}$ rammer dropped $310\text{ mm}$ in <strong>3 layers</strong> ($25$ blows/layer); Heavy (Modified Proctor) uses a $4.9\text{ kg}$ rammer dropped $450\text{ mm}$ in <strong>5 layers</strong> ($25$ blows/layer).</li>
  <li><span class="sol-item-num">2.</span> <strong>Compactive Effort &amp; Results:</strong> Heavy compaction imparts $\sim 4.5$ times greater energy ($\sim 2700$ vs $595\text{ kJ/m}^3$), achieving a <strong>higher MDD</strong> and <strong>lower OMC</strong>.</li>
</ul>""",
    },
    {
        "id": "2023-Q4c_OR",
        "year": "2023",
        "unit": 4,
        "unit_name": UNIT_NAMES[4],
        "q_no": "Q.4 (c) OR",
        "marks": 2,
        "type": "Theory",
        "co": "CO4",
        "bl": "BL1",
        "pi": "1.2.1",
        "topic": "Terzaghi's 1D Consolidation Theory & Soil Types",
        "cluster_id": "geo1_consolidation_soil_types",
        "question": "Discuss various types of soils based upon consolidation pressure.",
        "solution": r"""<div class="sol-heading">Classification of Soils by Consolidation Stress History ($OCR = \sigma'_c / \sigma'_0$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Normally Consolidated (NC, $OCR = 1$):</strong> Present effective overburden stress $\sigma'_0$ equals the maximum past effective stress $\sigma'_c$ experienced by the deposit.</li>
  <li><span class="sol-item-num">2.</span> <strong>Overconsolidated (OC, $OCR > 1$):</strong> Present overburden $\sigma'_0 < \sigma'_c$ (caused by erosion, glacier retreat, or excavation); stiffer and less compressible below $\sigma'_c$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Underconsolidated ($OCR < 1$):</strong> Newly deposited soils (e.g., fresh marine/hydraulic fills) still consolidating under self-weight with excess pore pressure $u > 0$.</li>
</ul>""",
    },
    {
        "id": "2023-Q5a_i",
        "year": "2023",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)(i)",
        "marks": 4,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Elastic Theory Assumptions (Boussinesq vs Westergaard)",
        "cluster_id": "geo1_elastic_theory_boussinesq_westergaard",
        "question": "What do you understand by stress distribution in soil? Enumerate the assumptions made in theory of elasticity to derive stresses in soil.",
        "solution": r"""<div class="sol-heading">1. Meaning of Stress Distribution:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Evaluation of incremental normal and shear stresses ($\Delta\sigma_z, \Delta\sigma_r, \tau_{rz}$) transmitted at depth $z$ and horizontal offset $r$ inside a soil mass due to surface structural loads.</li>
</ul>
<div class="sol-heading">2. Assumptions of Elastic Theory (Boussinesq):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Semi-Infinite Medium:</strong> Bounded on top by a horizontal ground plane and extending infinitely downward and laterally.</li>
  <li><span class="sol-item-num">2.</span> <strong>Homogeneous &amp; Isotropic:</strong> Identical elastic constants ($E, \nu$) throughout in all directions.</li>
  <li><span class="sol-item-num">3.</span> <strong>Linearly Elastic:</strong> Obeys Hooke's law; deformations are small so the principle of superposition holds.</li>
  <li><span class="sol-item-num">4.</span> <strong>Weightless &amp; Initially Unstressed:</strong> Self-weight stresses are treated separately; initial residual stress is zero.</li>
</ul>""",
    },
    {
        "id": "2023-Q5a_ii",
        "year": "2023",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)(ii)",
        "marks": 4,
        "type": "Theory",
        "co": "CO5",
        "bl": "BL2",
        "pi": "1.2.1",
        "topic": "Newmark's Influence Chart",
        "cluster_id": "geo1_newmark_influence_chart",
        "question": "Explain Newmarks' influence chart. How does it help in determining stresses in soils?",
        "solution": r"""<div class="sol-heading">Newmark's Influence Chart &amp; Application:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Chart Structure:</strong> Constructed from Boussinesq's circular load formula ($r/z = \sqrt{(1 - I_c)^{-2/3} - 1}$), consisting of concentric circles intersected by radial rays dividing the chart into equal-influence area blocks (e.g., $200$ blocks, $I_f = 1/200 = 0.005$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Step-by-Step Usage:</strong><br>&bull; Draw the foundation plan on tracing paper to a scale where the chart's scale bar $AB$ equals target depth $z$.<br>&bull; Place the point where $\sigma_z$ is required directly over the chart center.<br>&bull; Count total enclosed influence units $N_a$ and compute $\sigma_z = I_f \cdot N_a \cdot q$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Utility:</strong> Accurately evaluates vertical stress beneath <strong>any irregular, L-shaped, or multi-footing layout</strong> at any interior or exterior point.</li>
</ul>""",
    },
    {
        "id": "2023-Q5a_iii",
        "year": "2023",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (a)(iii)",
        "marks": 4,
        "type": "Numerical",
        "co": "CO5",
        "bl": "BL4",
        "pi": "1.4.1",
        "topic": "Boussinesq Point & Line Load Superposition Numericals",
        "cluster_id": "geo1_boussinesq_point_load_numerical",
        "question": "A concentrated load of 200 kN acts at the ground surface. Find the intensity of vertical pressure at a depth of 10 m below the ground surface and situated on the axis of the loading. What will be the vertical pressure at a point at a depth of 5 m and at a distance of 2 m from the axis of loading? Use Boussinesq analysis.",
        "solution": r"""<div class="sol-heading">Boussinesq Point Load Analysis ($Q = 200\text{ kN}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Boussinesq Point Load Formula:</strong><br>$$\sigma_z = \frac{3 Q}{2 \pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>On Load Axis ($r = 0, z = 10\text{ m}$):</strong><br>Formula ($r = 0$): $$\sigma_z = \frac{3 Q}{2 \pi z^2}$$<br>Substituting PYQ values ($Q = 200\text{ kN}, z = 10\text{ m}$):<br>$$\sigma_z = \frac{3 \times 200}{2\pi (10)^2} = \mathbf{0.955\text{ kPa}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>At Offset ($r = 2\text{ m}, z = 5\text{ m}$):</strong><br>Ratio: $\frac{r}{z} = \frac{2}{5} = 0.4$.<br>Substituting PYQ values into the governing formula:<br>$$\sigma_z = \frac{3 \times 200}{2\pi (5)^2} \left[\frac{1}{1 + (0.4)^2}\right]^{5/2} = 3.8197 \times 0.6901 = \mathbf{2.636\text{ kPa}}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">At (z=10m, r=0): 0.955 kPa | At (z=5m, r=2m): 2.636 kPa</span></li>
</ul>""",
    },
    {
        "id": "2023-Q5b",
        "year": "2023",
        "unit": 5,
        "unit_name": UNIT_NAMES[5],
        "q_no": "Q.5 (b)",
        "marks": 6,
        "type": "Derivation",
        "co": "CO5",
        "bl": "BL3",
        "pi": "1.3.1",
        "topic": "Vertical Stress Under Circular & Rectangular Loaded Areas",
        "cluster_id": "geo1_circular_area_stress_derivation",
        "question": "Derive an expression for the vertical stresses for a uniformly loaded circular area.",
        "solution": r"""<div class="sol-heading">Derivation of Vertical Stress Under Uniformly Loaded Circular Area:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Elementary Ring Load ($dQ$):</strong> Take a concentric ring of radius $r$ and width $dr$ on a circular area of radius $R$ carrying uniform pressure $q$: $dQ = q \cdot 2\pi r \, dr$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Integral at Depth $z$ Below Center:</strong><br>$$\sigma_z = \int_0^R \frac{3 (2\pi r \, dr) q}{2\pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2} = 3 q z^3 \int_0^R \frac{r \, dr}{(r^2 + z^2)^{5/2}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Evaluate Using Substitution $u = r^2 + z^2$, $du = 2r \, dr$ (limits $u = z^2$ to $R^2 + z^2$):</strong><br>$$\sigma_z = \frac{3 q z^3}{2} \int_{z^2}^{R^2+z^2} u^{-5/2} \, du = q z^3 \left[-u^{-3/2}\right]_{z^2}^{R^2 + z^2} = q \left[1 - \frac{1}{\left(1 + (R/z)^2\right)^{3/2}}\right]$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = q [ 1 - (1 + (R/z)²)^(-3/2) ] = q (1 - cos³θ)</span></li>
</ul>""",
    },
]
