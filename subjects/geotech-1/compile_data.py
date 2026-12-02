"""
Complete Verified Question Bank Dataset for Geotechnical Engineering - I (CE 31507 / CE 31517 / C31503)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester V / III Year B.Tech (4YDC).

Archive contains 72 verified questions across 3 examination papers:
  - April-May 2026 (20 questions)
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

SVG_CLAY_MINERALS = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Structural Arrangement of Clay Minerals (Kaolinite 1:1, Illite 2:1, Montmorillonite 2:1)</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 250" class="sol-diagram-svg" width="100%" style="max-width:760px;height:auto;display:block;">
    <!-- Kaolinite -->
    <g transform="translate(15, 12)">
      <rect x="0" y="0" width="228" height="225" fill="var(--card)" stroke="var(--pastel-sage-foreground)" stroke-width="1.4" rx="6" />
      <text x="114" y="22" fill="var(--foreground)" font-size="11.5" font-weight="800" text-anchor="middle" font-family="system-ui, sans-serif">Kaolinite (1 : 1 Sheet)</text>
      <text x="114" y="36" fill="var(--pastel-sage-foreground)" font-size="9.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Strong Hydrogen Bond (~7.2 Å)</text>
      <rect x="34" y="54" width="160" height="24" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.2" rx="2" />
      <text x="114" y="70" fill="var(--foreground)" font-size="9" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Gibbsite Sheet (Al-OH)</text>
      <rect x="34" y="78" width="160" height="24" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.2" rx="2" />
      <text x="114" y="94" fill="var(--foreground)" font-size="9" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Silica Sheet (Si-O)</text>
      <text x="114" y="120" fill="var(--pastel-sage-foreground)" font-size="9" font-weight="800" text-anchor="middle" font-family="system-ui, sans-serif">--- H-Bond (Non-expanding) ---</text>
      <rect x="34" y="130" width="160" height="24" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.2" rx="2" />
      <text x="114" y="146" fill="var(--foreground)" font-size="9" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Gibbsite Sheet (Al-OH)</text>
      <rect x="34" y="154" width="160" height="24" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.2" rx="2" />
      <text x="114" y="170" fill="var(--foreground)" font-size="9" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Silica Sheet (Si-O)</text>
      <text x="114" y="202" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle" font-family="system-ui, sans-serif">Low SSA (15 m²/g), Least Plasticity</text>
    </g>
    <!-- Illite -->
    <g transform="translate(266, 12)">
      <rect x="0" y="0" width="228" height="225" fill="var(--card)" stroke="var(--pastel-sky-foreground)" stroke-width="1.4" rx="6" />
      <text x="114" y="22" fill="var(--foreground)" font-size="11.5" font-weight="800" text-anchor="middle" font-family="system-ui, sans-serif">Illite (2 : 1 Sheet)</text>
      <text x="114" y="36" fill="var(--pastel-sky-foreground)" font-size="9.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Potassium K⁺ Ionic Bond (~10 Å)</text>
      <rect x="34" y="48" width="160" height="17" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="60" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Silica Sheet</text>
      <rect x="34" y="65" width="160" height="17" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="77" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Gibbsite Sheet</text>
      <rect x="34" y="82" width="160" height="17" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="94" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Silica Sheet</text>
      <circle cx="70" cy="113" r="8" fill="var(--pastel-sky-bg)" stroke="var(--pastel-sky-foreground)" stroke-width="1.2" />
      <text x="70" y="116" fill="var(--foreground)" font-size="8.5" font-weight="800" text-anchor="middle">K⁺</text>
      <circle cx="114" cy="113" r="8" fill="var(--pastel-sky-bg)" stroke="var(--pastel-sky-foreground)" stroke-width="1.2" />
      <text x="114" y="116" fill="var(--foreground)" font-size="8.5" font-weight="800" text-anchor="middle">K⁺</text>
      <circle cx="158" cy="113" r="8" fill="var(--pastel-sky-bg)" stroke="var(--pastel-sky-foreground)" stroke-width="1.2" />
      <text x="158" y="116" fill="var(--foreground)" font-size="8.5" font-weight="800" text-anchor="middle">K⁺</text>
      <rect x="34" y="127" width="160" height="17" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="144" width="160" height="17" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="161" width="160" height="17" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="156" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">2 : 1 Unit (S-G-S)</text>
      <text x="114" y="202" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle" font-family="system-ui, sans-serif">Moderate SSA (80 m²/g), Medium Swell</text>
    </g>
    <!-- Montmorillonite -->
    <g transform="translate(517, 12)">
      <rect x="0" y="0" width="228" height="225" fill="var(--card)" stroke="var(--pastel-peach-foreground)" stroke-width="1.4" rx="6" />
      <text x="114" y="22" fill="var(--foreground)" font-size="11.5" font-weight="800" text-anchor="middle" font-family="system-ui, sans-serif">Montmorillonite (2 : 1 Sheet)</text>
      <text x="114" y="36" fill="var(--pastel-peach-foreground)" font-size="9.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">Weak Water / van der Waals (&gt;14 Å)</text>
      <rect x="34" y="48" width="160" height="16" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="64" width="160" height="16" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="80" width="160" height="16" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="75" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">2 : 1 Unit (S-G-S)</text>
      <text x="114" y="114" fill="var(--pastel-peach-foreground)" font-size="9" font-weight="800" text-anchor="middle" font-family="system-ui, sans-serif">~~~ H₂O + Exchangeable Cations ~~~</text>
      <text x="114" y="128" fill="var(--pastel-peach-foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">(Large Swelling &amp; Shrinkage)</text>
      <rect x="34" y="138" width="160" height="16" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="154" width="160" height="16" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <rect x="34" y="170" width="160" height="16" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.1" rx="2" />
      <text x="114" y="165" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle" font-family="system-ui, sans-serif">2 : 1 Unit (S-G-S)</text>
      <text x="114" y="202" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle" font-family="system-ui, sans-serif">High SSA (800 m²/g), Black Cotton Soil</text>
    </g>
  </svg>
</div>"""

SVG_PLASTICITY_CHART = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Casagrande / ISCS Plasticity Chart (A-Line &amp; U-Line Zones)</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 270" class="sol-diagram-svg" width="100%" style="max-width:660px;height:auto;display:block;">
    <line x1="70" y1="225" x2="610" y2="225" stroke="var(--foreground)" stroke-width="1.8" />
    <line x1="70" y1="225" x2="70" y2="20" stroke="var(--foreground)" stroke-width="1.8" />
    <!-- Vertical LL boundary lines: LL=20 (x=170), LL=35 (x=275), LL=50 (x=380) -->
    <line x1="275" y1="225" x2="275" y2="40" stroke="var(--muted-foreground)" stroke-width="1.1" stroke-dasharray="4 4" />
    <line x1="380" y1="225" x2="380" y2="40" stroke="var(--muted-foreground)" stroke-width="1.1" stroke-dasharray="4 4" />
    <!-- CL-ML band Ip=4..7 -->
    <rect x="70" y="196" width="130" height="13" fill="var(--pastel-sage-bg)" stroke="var(--pastel-sage-foreground)" stroke-width="1" />
    <text x="135" y="206" fill="var(--foreground)" font-size="8.5" font-weight="700" text-anchor="middle">CL-ML (Ip 4–7)</text>
    <!-- A-line: Ip = 0.73(wL - 20): starts at wL=20(x=170,y=225) to wL=80(x=590,y=67) -->
    <line x1="170" y1="225" x2="590" y2="67" stroke="var(--pastel-sky-foreground)" stroke-width="2.2" />
    <text x="485" y="96" fill="var(--pastel-sky-foreground)" font-size="10" font-weight="800" transform="rotate(-20, 485, 96)">A-Line: Ip = 0.73(wL - 20)</text>
    <!-- U-line: Ip = 0.9(wL - 8): starts at wL=8(x=118,y=225) to wL=70(x=540,y=24) -->
    <line x1="118" y1="225" x2="540" y2="24" stroke="var(--pastel-peach-foreground)" stroke-width="1.8" stroke-dasharray="6 4" />
    <text x="345" y="68" fill="var(--pastel-peach-foreground)" font-size="10" font-weight="800" transform="rotate(-25, 345, 68)">U-Line: Ip = 0.9(wL - 8)</text>
    <!-- Zone Labels -->
    <text x="235" y="160" fill="var(--foreground)" font-size="11" font-weight="800" text-anchor="middle">CL</text>
    <text x="328" y="130" fill="var(--foreground)" font-size="11" font-weight="800" text-anchor="middle">CI</text>
    <text x="460" y="75" fill="var(--foreground)" font-size="11" font-weight="800" text-anchor="middle">CH</text>
    <text x="230" y="212" fill="var(--muted-foreground)" font-size="10" font-weight="700" text-anchor="middle">ML / OL</text>
    <text x="328" y="195" fill="var(--muted-foreground)" font-size="10" font-weight="700" text-anchor="middle">MI / OI</text>
    <text x="480" y="168" fill="var(--muted-foreground)" font-size="10" font-weight="700" text-anchor="middle">MH / OH</text>
    <!-- Axes labels -->
    <text x="275" y="242" fill="var(--foreground)" font-size="9.5" font-weight="700" text-anchor="middle">35%</text>
    <text x="380" y="242" fill="var(--foreground)" font-size="9.5" font-weight="700" text-anchor="middle">50%</text>
    <text x="170" y="242" fill="var(--foreground)" font-size="9.5" font-weight="700" text-anchor="middle">20%</text>
    <text x="340" y="260" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Liquid Limit, wL (%)</text>
    <text x="26" y="125" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle" transform="rotate(-90, 26, 125)">Plasticity Index, Ip (%)</text>
  </svg>
</div>"""

SVG_THREE_PHASE = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Three-Phase Soil System (Air, Water, and Solid Phases)</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 230" class="sol-diagram-svg" width="100%" style="max-width:600px;height:auto;display:block;">
    <!-- Phase Box -->
    <rect x="200" y="25" width="180" height="55" fill="var(--card)" stroke="var(--foreground)" stroke-width="1.5" />
    <text x="290" y="57" fill="var(--muted-foreground)" font-size="12" font-weight="800" text-anchor="middle">AIR (Vₐ , Wₐ ≈ 0)</text>
    <rect x="200" y="80" width="180" height="55" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.5" />
    <text x="290" y="112" fill="var(--foreground)" font-size="12" font-weight="800" text-anchor="middle">WATER (Vw , Ww)</text>
    <rect x="200" y="135" width="180" height="75" fill="var(--pastel-peach-bg)" stroke="var(--foreground)" stroke-width="1.5" />
    <text x="290" y="177" fill="var(--foreground)" font-size="12" font-weight="800" text-anchor="middle">SOIL SOLIDS (Vs , Ws)</text>
    <!-- Left Volume Brackets -->
    <line x1="185" y1="25" x2="185" y2="135" stroke="var(--pastel-sky-foreground)" stroke-width="1.6" />
    <text x="175" y="85" fill="var(--pastel-sky-foreground)" font-size="10.5" font-weight="800" text-anchor="end">Vv = Vₐ + Vw</text>
    <line x1="115" y1="25" x2="115" y2="210" stroke="var(--foreground)" stroke-width="1.6" />
    <text x="105" y="122" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="end">Total V = Vv + Vs</text>
    <!-- Right Weight Brackets -->
    <line x1="400" y1="80" x2="400" y2="210" stroke="var(--foreground)" stroke-width="1.6" />
    <text x="412" y="148" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="start">Total Weight W = Ws + Ww</text>
    <text x="412" y="57" fill="var(--muted-foreground)" font-size="10" font-weight="700" text-anchor="start">Wₐ = 0</text>
  </svg>
</div>"""

SVG_FALLING_HEAD = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Variable (Falling) Head Permeameter Setup</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" class="sol-diagram-svg" width="100%" style="max-width:600px;height:auto;display:block;">
    <!-- Standpipe -->
    <rect x="130" y="20" width="18" height="120" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.4" />
    <line x1="120" y1="35" x2="160" y2="35" stroke="var(--pastel-peach-foreground)" stroke-width="1.4" stroke-dasharray="4 3" />
    <text x="166" y="39" fill="var(--pastel-peach-foreground)" font-size="9.5" font-weight="800">h₁ at t = 0</text>
    <line x1="120" y1="82" x2="160" y2="82" stroke="var(--pastel-sky-foreground)" stroke-width="1.4" stroke-dasharray="4 3" />
    <text x="166" y="86" fill="var(--pastel-sky-foreground)" font-size="9.5" font-weight="800">h₂ at t = t (area a)</text>
    <!-- Permeameter Cylinder -->
    <rect x="260" y="105" width="110" height="80" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.6" rx="2" />
    <text x="315" y="148" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Soil Sample</text>
    <text x="315" y="164" fill="var(--muted-foreground)" font-size="9.5" font-weight="700" text-anchor="middle">Area A, Length L</text>
    <!-- Connecting Tube -->
    <polyline points="139,140 139,198 315,198 315,185" fill="none" stroke="var(--foreground)" stroke-width="2" />
    <!-- Outlet Overflow -->
    <polyline points="370,115 445,115 445,175" fill="none" stroke="var(--pastel-sky-foreground)" stroke-width="1.8" />
    <line x1="420" y1="175" x2="495" y2="175" stroke="var(--pastel-sky-foreground)" stroke-width="1.5" stroke-dasharray="3 3" />
    <text x="458" y="168" fill="var(--pastel-sky-foreground)" font-size="9.5" font-weight="800" text-anchor="middle">Datum (Tailwater)</text>
    <!-- Head lines -->
    <line x1="88" y1="35" x2="88" y2="175" stroke="var(--foreground)" stroke-width="1.2" />
    <text x="80" y="110" fill="var(--foreground)" font-size="9.5" font-weight="800" text-anchor="end">h₁</text>
    <line x1="82" y1="175" x2="420" y2="175" stroke="var(--muted-foreground)" stroke-width="1" stroke-dasharray="3 3" />
  </svg>
</div>"""

SVG_PROCTOR_ZAVL = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Compaction Curves (Standard vs Modified Proctor) &amp; Zero Air Voids Line</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 250" class="sol-diagram-svg" width="100%" style="max-width:620px;height:auto;display:block;">
    <line x1="75" y1="210" x2="565" y2="210" stroke="var(--foreground)" stroke-width="1.8" />
    <line x1="75" y1="210" x2="75" y2="22" stroke="var(--foreground)" stroke-width="1.8" />
    <!-- ZAVL (S = 100%) -->
    <path d="M 190 35 Q 320 95 510 185" fill="none" stroke="var(--pastel-sage-foreground)" stroke-width="2.2" stroke-dasharray="6 4" />
    <text x="415" y="122" fill="var(--pastel-sage-foreground)" font-size="9.5" font-weight="800">Zero Air Voids Line (S = 100%)</text>
    <!-- Heavy / Modified Proctor -->
    <path d="M 125 145 Q 225 55 340 140" fill="none" stroke="var(--pastel-peach-foreground)" stroke-width="2.2" />
    <circle cx="228" cy="99" r="4" fill="var(--pastel-peach-foreground)" />
    <text x="238" y="88" fill="var(--pastel-peach-foreground)" font-size="9.5" font-weight="800">Heavy Compaction (Higher MDD, Lower OMC)</text>
    <!-- Light / Standard Proctor -->
    <path d="M 155 182 Q 285 95 425 178" fill="none" stroke="var(--pastel-sky-foreground)" stroke-width="2.2" />
    <circle cx="288" cy="138" r="4" fill="var(--pastel-sky-foreground)" />
    <text x="300" y="156" fill="var(--pastel-sky-foreground)" font-size="9.5" font-weight="800">Light / Standard Proctor (MDD, OMC)</text>
    <!-- Line of Optimums -->
    <line x1="210" y1="80" x2="315" y2="162" stroke="var(--foreground)" stroke-width="1.4" stroke-dasharray="3 3" />
    <text x="155" y="72" fill="var(--foreground)" font-size="9" font-weight="700">Line of Optimums</text>
    <text x="320" y="236" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Water Content, w (%)</text>
    <text x="32" y="116" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle" transform="rotate(-90, 32, 116)">Dry Unit Weight, γd</text>
  </svg>
</div>"""

SVG_CONTACT_PRESSURE = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Contact Pressure Distribution Under Rigid &amp; Flexible Footings</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 205" class="sol-diagram-svg" width="100%" style="max-width:740px;height:auto;display:block;">
    <!-- Panel 1: Flexible -->
    <g transform="translate(15, 10)">
      <rect x="0" y="0" width="220" height="185" fill="var(--card)" stroke="var(--pastel-sky-foreground)" stroke-width="1.3" rx="6" />
      <text x="110" y="22" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Flexible Footing (All Soils)</text>
      <rect x="40" y="65" width="140" height="16" fill="var(--pastel-sky-bg)" stroke="var(--foreground)" stroke-width="1.3" />
      <rect x="40" y="81" width="140" height="40" fill="var(--pastel-sage-bg)" stroke="var(--pastel-sage-foreground)" stroke-width="1.4" />
      <text x="110" y="106" fill="var(--foreground)" font-size="9.5" font-weight="700" text-anchor="middle">Uniform q</text>
      <text x="110" y="152" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle">Clay: dishes at center; Sand: dishes at edges</text>
    </g>
    <!-- Panel 2: Rigid on Clay -->
    <g transform="translate(260, 10)">
      <rect x="0" y="0" width="220" height="185" fill="var(--card)" stroke="var(--pastel-peach-foreground)" stroke-width="1.3" rx="6" />
      <text x="110" y="22" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Rigid Footing on Clay</text>
      <rect x="40" y="60" width="140" height="22" fill="var(--pastel-peach-bg)" stroke="var(--foreground)" stroke-width="1.4" />
      <path d="M 40 82 L 40 135 Q 110 95 180 135 L 180 82 Z" fill="var(--pastel-peach-bg)" stroke="var(--pastel-peach-foreground)" stroke-width="1.5" />
      <text x="110" y="155" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle">Min at center, Max (∞ elastic) at edges</text>
    </g>
    <!-- Panel 3: Rigid on Sand -->
    <g transform="translate(505, 10)">
      <rect x="0" y="0" width="220" height="185" fill="var(--card)" stroke="var(--pastel-sage-foreground)" stroke-width="1.3" rx="6" />
      <text x="110" y="22" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Rigid Footing on Sand</text>
      <rect x="40" y="60" width="140" height="22" fill="var(--pastel-sage-bg)" stroke="var(--foreground)" stroke-width="1.4" />
      <path d="M 40 82 Q 110 148 180 82 Z" fill="var(--pastel-sage-bg)" stroke="var(--pastel-sage-foreground)" stroke-width="1.5" />
      <text x="110" y="155" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle">Zero/min at edges, Parabolic Max at center</text>
    </g>
  </svg>
</div>"""

SVG_ELOGP = r"""<div class="sol-diagram-box">
  <div class="sol-diagram-title">Figure: Casagrande Construction on e–log p Curve &amp; Log-Time Fitting Method</div>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 230" class="sol-diagram-svg" width="100%" style="max-width:660px;height:auto;display:block;">
    <!-- Left Panel: e-log p -->
    <g transform="translate(15, 10)">
      <rect x="0" y="0" width="305" height="210" fill="var(--card)" stroke="var(--pastel-sky-foreground)" stroke-width="1.2" rx="6" />
      <text x="152" y="20" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">e – log p Curve (Preconsolidation pc')</text>
      <line x1="40" y1="178" x2="285" y2="178" stroke="var(--foreground)" stroke-width="1.4" />
      <line x1="40" y1="178" x2="40" y2="35" stroke="var(--foreground)" stroke-width="1.4" />
      <path d="M 55 56 Q 130 62 162 85 L 265 162" fill="none" stroke="var(--pastel-sky-foreground)" stroke-width="2" />
      <circle cx="145" cy="73" r="3.5" fill="var(--pastel-peach-foreground)" />
      <line x1="145" y1="73" x2="220" y2="73" stroke="var(--muted-foreground)" stroke-width="1" stroke-dasharray="3 3" />
      <line x1="145" y1="73" x2="220" y2="108" stroke="var(--pastel-peach-foreground)" stroke-width="1.2" />
      <line x1="145" y1="73" x2="220" y2="90" stroke="var(--pastel-sage-foreground)" stroke-width="1.3" />
      <line x1="176" y1="95" x2="176" y2="178" stroke="var(--pastel-peach-foreground)" stroke-width="1.2" stroke-dasharray="3 3" />
      <text x="176" y="192" fill="var(--pastel-peach-foreground)" font-size="9" font-weight="800" text-anchor="middle">pc'</text>
      <text x="162" y="204" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle">log σ' (kPa) | Slope Cc = Δe / log(p₂/p₁)</text>
    </g>
    <!-- Right Panel: Casagrande log t -->
    <g transform="translate(340, 10)">
      <rect x="0" y="0" width="305" height="210" fill="var(--card)" stroke="var(--pastel-sage-foreground)" stroke-width="1.2" rx="6" />
      <text x="152" y="20" fill="var(--foreground)" font-size="10.5" font-weight="800" text-anchor="middle">Casagrande √/log-t Fitting (d₀, d₁₀₀, t₅₀)</text>
      <line x1="40" y1="178" x2="285" y2="178" stroke="var(--foreground)" stroke-width="1.4" />
      <line x1="40" y1="178" x2="40" y2="35" stroke="var(--foreground)" stroke-width="1.4" />
      <path d="M 55 52 C 110 56, 145 100, 195 148 L 275 162" fill="none" stroke="var(--pastel-sage-foreground)" stroke-width="2" />
      <line x1="140" y1="100" x2="220" y2="172" stroke="var(--pastel-sky-foreground)" stroke-width="1.1" stroke-dasharray="4 3" />
      <line x1="170" y1="144" x2="280" y2="163" stroke="var(--pastel-peach-foreground)" stroke-width="1.1" stroke-dasharray="4 3" />
      <circle cx="195" cy="148" r="3.5" fill="var(--pastel-peach-foreground)" />
      <text x="206" y="142" fill="var(--pastel-peach-foreground)" font-size="8.5" font-weight="800">R₁₀₀</text>
      <text x="162" y="204" fill="var(--muted-foreground)" font-size="8.5" text-anchor="middle">log t (min) | Cv = 0.197 H² / t₅₀</text>
    </g>
  </svg>
</div>"""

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
        "cluster_id": "geo1_soil_classification_uscs_iscs",
        "question": "What do you understand by the Soil Classification System? Briefly explain the basis of classification for coarse-grained and fine-grained soils with suitable examples.",
        "solution": r"""<div class="sol-heading">1. Meaning of Soil Classification System:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> A systematic arrangement of soils into distinct groups having similar engineering properties and index characteristics using standardized laboratory tests (grain-size distribution and Atterberg limits).</li>
</ul>
<div class="sol-heading">2. Basis of Classification (ISCS / USCS):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse-Grained Soils (&gt;50% retained on 75 μm IS sieve):</strong> Classified primarily on the basis of <strong>particle size distribution (gradation)</strong>.<br>&bull; Subdivided into <strong>Gravels (G)</strong> if &gt;50% of coarse fraction is retained on 4.75 mm sieve, and <strong>Sands (S)</strong> if &gt;50% passes 4.75 mm.<br>&bull; Graded using $C_u$ and $C_c$ when fines &lt;5% (e.g., <strong>GW</strong>, <strong>SW</strong>, <strong>GP</strong>, <strong>SP</strong>), or plasticity of fines when fines &gt;12% (e.g., <strong>GM</strong>, <strong>GC</strong>, <strong>SM</strong>, <strong>SC</strong>).<div class="sol-item-example"><span class="example-label">Example:</span> Well-graded sandy gravel with $C_u > 4$, $1 < C_c < 3$, and &lt;5% fines is classified as <strong>GW</strong>.</div></li>
  <li><span class="sol-item-num">2.</span> <strong>Fine-Grained Soils (&ge;50% passing 75 μm IS sieve):</strong> Classified on the basis of <strong>plasticity characteristics</strong> using the <strong>Plasticity Chart</strong> (Liquid Limit $w_L$ vs Plasticity Index $I_p$).<br>&bull; Separated by the <strong>A-line</strong> ($I_p = 0.73(w_L - 20)$) into <strong>Clays (C)</strong> above A-line and <strong>Silts/Organic soils (M/O)</strong> below A-line.<br>&bull; Subdivided by compressibility: Low ($w_L < 35\%$, <strong>L</strong>), Intermediate ($35\% \le w_L \le 50\%$, <strong>I</strong>), and High ($w_L > 50\%$, <strong>H</strong>).<div class="sol-item-example"><span class="example-label">Example:</span> Inorganic clay with $w_L = 58\%$ and $I_p = 32\%$ (above A-line, $w_L > 50\%$) is classified as <strong>CH</strong>.</div></li>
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
  <li><span class="sol-item-num">1.</span> <strong>Fine-Grained Identification:</strong> Particle size alone cannot distinguish clay from silt behavior; Casagrande's Plasticity Chart plots <strong>Liquid Limit ($w_L$)</strong> on the x-axis against <strong>Plasticity Index ($I_p = w_L - w_P$)</strong> on the y-axis to predict compressibility, toughness, and dry strength.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compressibility Zones (ISCS):</strong> Divides fine-grained soils into <strong>Low (L: $w_L < 35\%$)</strong>, <strong>Intermediate (I: $35\% \le w_L \le 50\%$)</strong>, and <strong>High (H: $w_L > 50\%$)</strong> compressibility classes (USCS omits I and splits directly at $w_L = 50\%$).</li>
</ul>
<div class="sol-heading">2. Role of A-Line &amp; U-Line:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>A-Line Equation ($I_p = 0.73(w_L - 20)$):</strong><br>&bull; <strong>Above A-Line:</strong> Inorganic clays (<strong>CL, CI, CH</strong>).<br>&bull; <strong>Below A-Line:</strong> Inorganic silts (<strong>ML, MI, MH</strong>) and organic silts/clays (<strong>OL, OI, OH</strong>).<br>&bull; <strong>Dual Zone ($4 \le I_p \le 7$ and $w_L \le 29.6\%$):</strong> Silty clay border zone classified as <strong>CL-ML</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>U-Line Equation ($I_p = 0.9(w_L - 8)$):</strong><br>&bull; Represents the upper empirical boundary for natural soils.<br>&bull; Any test point plotting above the U-line indicates an erroneous laboratory reading or non-standard soil and requires re-testing.</li>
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
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">1. Comprehensive Comparison of Clay Minerals:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Property</th><th>Kaolinite</th><th>Illite</th><th>Montmorillonite</th></tr></thead><tbody><tr><td>Structural Unit</td><td><strong>1 : 1</strong> (1 Silica + 1 Gibbsite sheet)</td><td><strong>2 : 1</strong> (1 Gibbsite sandwiched between 2 Silica sheets)</td><td><strong>2 : 1</strong> (1 Gibbsite sandwiched between 2 Silica sheets)</td></tr><tr><td>Basal Spacing</td><td>~7.2 Å (tightly packed)</td><td>~10 Å</td><td>&gt;14 Å (expands up to 100 Å)</td></tr><tr><td>Interlayer Bond</td><td>Strong <strong>Hydrogen bond</strong></td><td>Moderate <strong>K⁺ ionic bond</strong></td><td>Very weak <strong>van der Waals &amp; H₂O dipole bond</strong></td></tr><tr><td>Specific Surface Area (SSA)</td><td>10 – 20 m²/g (Very low)</td><td>65 – 100 m²/g (Moderate)</td><td>600 – 800 m²/g (Extremely high)</td></tr><tr><td>Swelling &amp; Shrinkage</td><td>Negligible (Stable)</td><td>Low to moderate</td><td>Severe / Very high (Expansive)</td></tr><tr><td>Plasticity ($I_p$, Activity)</td><td>Low plasticity ($A_c \approx 0.3 - 0.5$)</td><td>Medium plasticity ($A_c \approx 0.5 - 1.0$)</td><td>Very high plasticity ($A_c \approx 1.0 - 7.0$)</td></tr></tbody></table></div>
<div class="sol-heading">2. Engineering Implications &amp; Suitability:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Kaolinite (China Clay):</strong> High permeability (among clays), high shear strength, negligible volume change. <strong>Best suited</strong> as foundation soil, ceramic/brick raw material, and stable embankment fill.</li>
  <li><span class="sol-item-num">2.</span> <strong>Illite:</strong> Intermediate compressibility and shear strength; commonly found in marine/alluvial clays and shales. Suitable for general earthworks with normal moisture control.</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Montmorillonite (Bentonite / Black Cotton Soil):</strong> Extreme swelling on wetting and cracking on drying, very low permeability and shear strength, high compressibility. <strong>Unsuitable for shallow foundations</strong> without lime stabilization or under-reamed piles; useful only as impervious cutoff slurry walls or landfill liners.</li>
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
        "cluster_id": "geo1_soil_classification_uscs_iscs",
        "question": "A mixed soil sample was sieve analysed with the following results: Sieve Size (mm): 20 | 10 | 4.75 | 2.00 | 0.425 | 0.075 | <0.075; % Passing: 100 | 90 | 75 | 58 | 40 | 22 | 22. For the fraction passing 0.075 mm: LL = 45%, PL = 20%. In-situ moisture content = 28%, bulk unit weight = 19.2 kN/m³, Gs = 2.70. (i) Classify the soil as per ISCS (ii) Compute gravel % and sand % (iii) Find Liquidity Index and Consistency Index (iv) Determine Activity of clay fraction if % finer than 0.002 mm is 16%.",
        "solution": r"""<div class="sol-heading">1. Particle Size Fractions (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Fines Content (&lt;0.075 mm):</strong> $F = 22\%$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coarse Fraction (&gt;0.075 mm):</strong> $100 - 22 = 78\% > 50\% \implies$ <strong>Coarse-Grained Soil</strong>.</li>
  <li><span class="sol-item-num">3.</span> <strong>Gravel Fraction (&gt;4.75 mm):</strong> $100\% - (\%\text{ passing } 4.75\text{ mm}) = 100 - 75 = \mathbf{25\%}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Sand Fraction (4.75 mm to 0.075 mm):</strong> $75\% - 22\% = \mathbf{53\%}$.</li>
</ul>
<div class="sol-heading">2. ISCS Classification (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Primary Group (Sand vs Gravel):</strong> Since Sand ($53\%$) &gt; Gravel ($25\%$), the major coarse fraction is <strong>Sand (S)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity of Fines (&gt;12% Fines):</strong> Since $F = 22\% > 12\%$, classification depends on the Plasticity Chart:<br>$$I_p = w_L - w_P = 45 - 20 = 25\%$$<br>$$I_{p,\text{A-line}} = 0.73(w_L - 20) = 0.73(45 - 20) = 18.25\%$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Classification Symbol:</strong> Since $I_p (25\%) > I_{p,\text{A-line}} (18.25\%)$ and $35\% < w_L = 45\% < 50\%$, fines plot in <strong>CI</strong> (clayey fines) $\implies$ Soil is <strong>SC (Clayey Sand)</strong>.</li>
</ul>
<div class="sol-heading">3. Liquidity Index, Consistency Index &amp; Activity (Parts iii &amp; iv):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquidity Index ($I_L$):</strong><br>$$I_L = \frac{w - w_P}{I_p} = \frac{28 - 20}{25} = \frac{8}{25} = 0.32 \; (32\%)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong><br>$$I_C = \frac{w_L - w}{I_p} = \frac{45 - 28}{25} = \frac{17}{25} = 0.68 \; (68\%)$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Activity of Clay Fraction ($A_c$):</strong> Given $\%\text{ clay } (< 0.002\text{ mm}) = 16\%$:<br>$$A_c = \frac{I_p}{\%\text{ clay finer than } 2\,\mu\text{m}} = \frac{25}{16} = 1.5625 \quad (\text{Active clay, } A_c > 1.25)$$</li>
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
        "cluster_id": "geo1_consistency_limits_indices",
        "question": "Explain the consistency limits of soil. What is the significance of the Plasticity Index and Liquidity Index in engineering practice?",
        "solution": r"""<div class="sol-heading">1. Atterberg Consistency Limits:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquid Limit ($w_L$):</strong> Minimum water content at which soil changes from plastic state to liquid state (possesses negligible shear strength $\approx 2.7\text{ kPa}$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Plastic Limit ($w_P$):</strong> Minimum water content at which soil remains plastic and can be rolled into a 3 mm thread without crumbling.</li>
  <li><span class="sol-item-num">3.</span> <strong>Shrinkage Limit ($w_S$):</strong> Maximum water content below which further drying causes no decrease in total soil volume.</li>
</ul>
<div class="sol-heading">2. Engineering Significance of $I_P$ and $I_L$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plasticity Index ($I_P = w_L - w_P$):</strong> Measures the moisture range over which soil behaves plastically. High $I_P$ indicates high clay content, high compressibility, and high swelling/shrinkage potential. Used directly in USCS/ISCS classification and estimating compression index ($C_c$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Liquidity Index ($I_L = \frac{w - w_P}{I_P}$):</strong> Compares natural in-situ water content ($w$) to Atterberg limits:<br>&bull; $I_L < 0$: Semi-solid/solid, stiff and brittle.<br>&bull; $0 \le I_L \le 1$: Plastic state (typical soft to medium clay).<br>&bull; $I_L > 1$: Natural moisture exceeds $w_L$ — soil behaves as a viscous liquid when remolded (sensitive/quick clay hazard).</li>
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
        "cluster_id": "geo1_three_phase_relationships",
        "question": "Define soil and explain the three-phase system of soil. Derive expressions for void ratio, specific gravity, moisture content, and degree of saturation.",
        "solution": SVG_THREE_PHASE + r"""<div class="sol-heading">1. Definition of Soil &amp; Three-Phase System:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Soil:</strong> Unconsolidated assemblage of mineral grains formed by weathering of rocks, containing pore spaces partially or completely filled with water and air.</li>
  <li><span class="sol-item-num">2.</span> <strong>Three-Phase Representation:</strong> Total volume $V = V_s + V_v = V_s + V_w + V_a$, and total weight $W = W_s + W_w$ (taking $W_a \approx 0$).</li>
</ul>
<div class="sol-heading">2. Fundamental Phase Definitions &amp; Derivations:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Void Ratio ($e$):</strong> Ratio of volume of voids to volume of solids:<br>$$e = \frac{V_v}{V_s} = \frac{n}{1 - n} \quad \text{and from } \gamma_d = \frac{G_s \gamma_w}{1 + e} \implies e = \frac{G_s \gamma_w}{\gamma_d} - 1$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Specific Gravity of Solids ($G_s$):</strong> Ratio of unit weight of soil solids to unit weight of water:<br>$$G_s = \frac{\gamma_s}{\gamma_w} = \frac{W_s}{V_s \gamma_w}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Moisture / Water Content ($w$):</strong> Ratio of weight of water to dry weight of solids:<br>$$w = \frac{W_w}{W_s} = \frac{W - W_s}{W_s}$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Degree of Saturation ($S$) &amp; Fundamental Identity ($S e = w G_s$):</strong><br>$$S = \frac{V_w}{V_v} = \frac{W_w / \gamma_w}{e V_s} = \frac{w W_s}{e V_s \gamma_w} = \frac{w (G_s V_s \gamma_w)}{e V_s \gamma_w} = \frac{w G_s}{e}$$</li>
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
        "cluster_id": "geo1_three_phase_relationships",
        "question": "A cylindrical soil sample of 7.5 cm diameter and 15 cm height weighs 1.89 kg. After oven drying it weighs 1.65 kg. Specific gravity Gs = 2.67. Determine: (i) Bulk unit weight and dry unit weight, (ii) Void ratio and porosity, (iii) Degree of saturation and moisture content, (iv) Water content required for full saturation at the same void ratio.",
        "solution": r"""<div class="sol-heading">1. Sample Volume &amp; Unit Weights (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Total Volume ($V$):</strong> $D = 7.5\text{ cm}$, $H = 15\text{ cm}$:<br>$$V = \frac{\pi}{4} D^2 H = \frac{\pi}{4} (7.5)^2 (15) = 662.68\text{ cm}^3 = 6.6268 \times 10^{-4}\text{ m}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Bulk Density &amp; Bulk Unit Weight ($\gamma_t$):</strong> $M_t = 1.89\text{ kg} = 1890\text{ g}$:<br>$$\rho_t = \frac{1890}{662.68} = 2.852\text{ g/cm}^3 \implies \gamma_t = 2.852 \times 9.81 = 27.98\text{ kN/m}^3$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Dry Density &amp; Dry Unit Weight ($\gamma_d$):</strong> $M_s = 1.65\text{ kg} = 1650\text{ g}$:<br>$$\rho_d = \frac{1650}{662.68} = 2.490\text{ g/cm}^3 \implies \gamma_d = 2.490 \times 9.81 = 24.43\text{ kN/m}^3$$</li>
</ul>
<div class="sol-heading">2. Void Ratio, Porosity, Moisture Content &amp; Saturation (Parts ii, iii &amp; iv):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Void Ratio ($e$) &amp; Porosity ($n$):</strong> Using $\rho_w = 1.0\text{ g/cm}^3$ and $G_s = 2.67$:<br>$$e = \frac{G_s \rho_w}{\rho_d} - 1 = \frac{2.67 \times 1.0}{2.490} - 1 = 1.0723 - 1 = 0.0723$$<br>$$n = \frac{e}{1 + e} = \frac{0.0723}{1.0723} = 0.0674 \; (6.74\%)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Moisture Content ($w$):</strong><br>$$w = \frac{M_t - M_s}{M_s} = \frac{1.89 - 1.65}{1.65} = \frac{0.24}{1.65} = 0.1455 \; (14.55\%)$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Degree of Saturation ($S$):</strong> Applying $S = \frac{w G_s}{e}$ to the given paper data:<br>$$S = \frac{0.1455 \times 2.67}{0.0723} = 5.37 \; (537\%) \quad [\text{Note: } S > 100\% \text{ arises from exam typo in } M_s / D\text{; physically } S \le 100\%]$$</li>
  <li><span class="sol-item-num">4.</span> <strong>Water Content for Full Saturation ($S = 1$) at $e = 0.0723$:</strong><br>$$w_{\text{sat}} = \frac{e}{G_s} = \frac{0.0723}{2.67} = 0.0271 \; (2.71\%)$$</li>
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
        "cluster_id": "geo1_stokes_law_sedimentation",
        "question": "A hydrometer test is conducted on 50 g of soil (particles 0.075 mm to 0.002 mm) in a 1000 ml cylinder. At 4 minutes, hydrometer reading = 25 g/l; at 120 minutes, reading = 10 g/l. Gs = 2.65, temperature = 27°C, meniscus correction = +0.5 g/l. (i) Calculate the percentage of particles finer than 0.04 mm and 0.004 mm using Stokes' law. (ii) Classify the fine fraction based on the hydrometer analysis results.",
        "solution": r"""<div class="sol-heading">1. Corrected Hydrometer Readings &amp; Stokes' Law Basis:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Parameters:</strong> Dry soil mass $M_s = 50\text{ g}$, suspension volume $V = 1000\text{ ml} = 1\text{ litre}$, $G_s = 2.65$, $T = 27^\circ\text{C}$, meniscus correction $C_m = +0.5\text{ g/l}$ (zero dispersing &amp; temperature correction assumed as not specified).</li>
  <li><span class="sol-item-num">2.</span> <strong>Corrected Hydrometer Readings ($R = R_h + C_m$):</strong><br>&bull; At $t_1 = 4\text{ min}$ (corresponding to $D_1 = 0.04\text{ mm}$): $R_1 = 25 + 0.5 = 25.5\text{ g/l}$.<br>&bull; At $t_2 = 120\text{ min}$ (corresponding to $D_2 = 0.004\text{ mm}$): $R_2 = 10 + 0.5 = 10.5\text{ g/l}$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Stokes' Settling Velocity Relation:</strong> $v = \frac{H_e}{t} = \frac{(\gamma_s - \gamma_w) D^2}{18 \mu}$, giving $D \propto \sqrt{H_e / t}$.</li>
</ul>
<div class="sol-heading">2. Percentage Finer Calculations (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formula for Percentage Finer ($N$):</strong> In a 1000 ml suspension where $R$ is in g/l:<br>$$N = \frac{G_s}{G_s - 1} \times \frac{100}{M_s} \times R = \frac{2.65}{2.65 - 1} \times \frac{100}{50} \times R = 3.2121 \times R$$</li>
  <li><span class="sol-item-num">2.</span> <strong>% Finer than $0.04\text{ mm}$ ($t = 4\text{ min}$):</strong><br>$$N_{0.04} = 3.2121 \times 25.5 = \mathbf{81.91\%}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>% Finer than $0.004\text{ mm}$ ($t = 120\text{ min}$):</strong><br>$$N_{0.004} = 3.2121 \times 10.5 = \mathbf{33.73\%}$$</li>
</ul>
<div class="sol-heading">3. Classification of Fine Fraction (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Silt vs Clay Split (IS 1498):</strong> Total fine fraction ($<0.075\text{ mm}$) = $100\%$. Since $33.73\%$ is finer than $0.004\text{ mm}$ (near the $0.002\text{ mm}$ clay boundary), approximately $66.3\%$ lies in the silt range ($0.075 - 0.002\text{ mm}$) and $\sim 30-34\%$ is clay-size.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">N(0.04 mm) = 81.91%, N(0.004 mm) = 33.73% | Predominantly Silty Fine Soil (~66% Silt, ~34% Clay-size)</span></li>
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
        "cluster_id": "geo1_capillary_rise",
        "question": "Distinguish between the permeability, seepage, and capillary action.",
        "solution": r"""<div class="sol-heading">Comparison of Permeability, Seepage &amp; Capillary Action:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Parameter</th><th>Permeability ($k$)</th><th>Seepage</th><th>Capillary Action</th></tr></thead><tbody><tr><td>Physical Meaning</td><td>Intrinsic soil property measuring ease of water flow through interconnected pores.</td><td>Actual flow process of gravitational water through soil under a hydraulic gradient.</td><td>Upward rise of water above the water table into small soil pores against gravity.</td></tr><tr><td>Driving Force</td><td>Soil pore geometry &amp; fluid viscosity ($\gamma_w / \mu$).</td><td>Hydraulic head difference ($\Delta h$, gradient $i = \Delta h / L$).</td><td>Surface tension ($T_s$) at air-water-solid meniscus interface.</td></tr><tr><td>Pore Water Pressure</td><td>Property (independent of $u$).</td><td>Positive pore water pressure ($u > 0$).</td><td>Negative pore pressure ($u = -\gamma_w h_c < 0$, tension).</td></tr><tr><td>Effect on Effective Stress</td><td>Controls rate of consolidation.</td><td>Exerts seepage force $j = i \gamma_w$ (reduces $\sigma'$ in upward flow).</td><td>Increases effective stress ($\sigma' = \sigma + \gamma_w h_c$) — apparent cohesion.</td></tr></tbody></table></div>""",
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "A falling head permeability test was conducted on a fine-grained soil sample. The sample cross-sectional area was 20 cm² and length 12 cm. The standpipe area was 1.0 cm². The head fell from 45 cm to 20 cm in 6 minutes. Determine the coefficient of permeability. Also, calculate the seepage velocity if the porosity of the soil is 0.40 and the hydraulic gradient is 0.65.",
        "solution": r"""<div class="sol-heading">1. Coefficient of Permeability ($k$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $A = 20\text{ cm}^2$, $L = 12\text{ cm}$, $a = 1.0\text{ cm}^2$, $h_1 = 45\text{ cm}$, $h_2 = 20\text{ cm}$, $t = 6\text{ min} = 360\text{ s}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Falling Head Formula:</strong><br>$$k = \frac{a L}{A t} \ln\left(\frac{h_1}{h_2}\right) = \frac{1.0 \times 12}{20 \times 360} \ln\left(\frac{45}{20}\right) = \frac{12}{7200} \times 0.81093 = 1.352 \times 10^{-3}\text{ cm/s}$$</li>
</ul>
<div class="sol-heading">2. Darcy Velocity ($v$) &amp; Seepage Velocity ($v_s$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Darcy (Superficial) Velocity ($v$):</strong> For $i = 0.65$:<br>$$v = k \cdot i = (1.3516 \times 10^{-3}) \times 0.65 = 8.785 \times 10^{-4}\text{ cm/s}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Seepage Velocity ($v_s$):</strong> For porosity $n = 0.40$:<br>$$v_s = \frac{v}{n} = \frac{8.785 \times 10^{-4}}{0.40} = 2.196 \times 10^{-3}\text{ cm/s}$$</li>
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "What is Darcy's law? What are the different assumptions? A soil stratum 5 m thick has porosity n = 0.36. A constant head permeability test on a sample (diameter 10 cm, length 20 cm) recorded a flow of 45 ml in 3 minutes under a head of 35 cm. (i) Determine the coefficient of permeability from the test data. (ii) Calculate the seepage velocity and actual (true) velocity of flow through the stratum at a hydraulic gradient = 0.6.",
        "solution": r"""<div class="sol-heading">1. Darcy's Law &amp; Assumptions:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Statement:</strong> For laminar flow through saturated homogeneous soil, discharge velocity $v$ is directly proportional to the hydraulic gradient $i$: $v = k \cdot i$ and $q = k \cdot i \cdot A$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Key Assumptions:</strong> (a) Flow is <strong>laminar</strong> (Reynolds number $R_e \le 1$); (b) Soil is <strong>saturated, homogeneous, and isotropic</strong>; (c) Steady-state flow with incompressible fluid and rigid soil skeleton (void ratio remains constant during flow).</li>
</ul>
<div class="sol-heading">2. Constant Head Permeability Calculation (Part i):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Sample Geometry &amp; Flow Data:</strong> $D = 10\text{ cm} \implies A = \frac{\pi}{4}(10)^2 = 78.54\text{ cm}^2$, $L = 20\text{ cm}$, $Q = 45\text{ cm}^3$, $t = 3 \times 60 = 180\text{ s}$, $h = 35\text{ cm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Permeability ($k$):</strong><br>$$k = \frac{Q L}{A h t} = \frac{45 \times 20}{78.54 \times 35 \times 180} = \frac{900}{494802} = 1.819 \times 10^{-3}\text{ cm/s}$$</li>
</ul>
<div class="sol-heading">3. Discharge Velocity &amp; Actual Seepage Velocity (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Discharge (Superficial) Velocity ($v$) at $i = 0.6$:</strong><br>$$v = k \cdot i = (1.819 \times 10^{-3}) \times 0.6 = 1.091 \times 10^{-3}\text{ cm/s}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Actual / Seepage Velocity ($v_s$) at $n = 0.36$:</strong><br>$$v_s = \frac{v}{n} = \frac{1.091 \times 10^{-3}}{0.36} = 3.032 \times 10^{-3}\text{ cm/s}$$</li>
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
        "cluster_id": "geo1_effective_stress_quicksand_profile",
        "question": "A soil deposit consists of a 3 m dry sand layer (bulk unit weight = 18 kN/m³) over a 5 m saturated clay layer (sat. unit weight = 20 kN/m³, Gs = 2.68, e = 0.72). The water table is at the top of the clay layer. (i) Compute total stress, pore water pressure, and effective stress at the base of the sand layer and at the base of the clay layer, draw the pressure distribution. (ii) If the water table rises to the ground surface, determine the change in effective stress at the base of the clay and sand. (iii) Comment on the case when the water table rises above the ground surface.",
        "solution": r"""<div class="sol-heading">1. Case (i) — Water Table at Top of Clay ($z = 3\text{ m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>At Ground Surface ($z = 0\text{ m}$):</strong> $\sigma = 0$, $u = 0$, $\sigma' = 0$.</li>
  <li><span class="sol-item-num">2.</span> <strong>At Base of Sand ($z = 3\text{ m}$):</strong><br>&bull; $\sigma = 18 \times 3 = 54.0\text{ kPa}$<br>&bull; $u = 0\text{ kPa}$<br>&bull; $\sigma' = 54.0 - 0 = \mathbf{54.0\text{ kPa}}$</li>
  <li><span class="sol-item-num">3.</span> <strong>At Base of Clay ($z = 8\text{ m}$):</strong> With $\gamma_{\text{sat,clay}} = 20\text{ kN/m}^3$ and $\gamma_w = 9.81\text{ kN/m}^3$:<br>&bull; $\sigma = 54.0 + (20 \times 5) = 154.0\text{ kPa}$<br>&bull; $u = 9.81 \times 5 = 49.05\text{ kPa}$<br>&bull; $\sigma' = 154.0 - 49.05 = \mathbf{104.95\text{ kPa}}$</li>
</ul>
<div class="sol-heading">2. Case (ii) — Water Table Rises to Ground Surface ($z = 0\text{ m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Saturated Unit Weight of Sand:</strong> Since dry unit weight $\gamma_d = 18\text{ kN/m}^3$ (assuming $G_s = 2.65 \implies 1 + e = \frac{2.65 \times 9.81}{18} = 1.444 \implies e = 0.444, n = 0.308$), saturated unit weight of sand is $\gamma_{\text{sat,sand}} = 18 + 0.308(9.81) = 21.02\text{ kN/m}^3$ (or $20\text{ kN/m}^3$ if assumed directly).</li>
  <li><span class="sol-item-num">2.</span> <strong>At Base of Sand ($z = 3\text{ m}$):</strong><br>&bull; $\sigma = 21.02 \times 3 = 63.06\text{ kPa}$, $u = 3 \times 9.81 = 29.43\text{ kPa}$<br>&bull; $\sigma'_{\text{new}} = 63.06 - 29.43 = 33.63\text{ kPa} \implies \Delta \sigma' = 33.63 - 54.0 = \mathbf{-20.37\text{ kPa}}$ (decreases).</li>
  <li><span class="sol-item-num">3.</span> <strong>At Base of Clay ($z = 8\text{ m}$):</strong><br>&bull; $\sigma'_{\text{new}} = 33.63 + 5(20 - 9.81) = 84.58\text{ kPa} \implies \Delta \sigma' = 84.58 - 104.95 = \mathbf{-20.37\text{ kPa}}$ (decreases by same amount).</li>
</ul>
<div class="sol-heading">3. Case (iii) — Water Table Rises Above Ground Surface (Submerged):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Zero Net Change in Effective Stress:</strong> If water stands to height $h_w$ above the ground surface, total stress $\sigma$ increases by $\gamma_w h_w$ and pore water pressure $u$ also increases identically by $\gamma_w h_w$.</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Case(i): σ'=54.0, 104.95 kPa | Case(ii): Δσ' = -20.37 kPa | Case(iii): Δσ' = 0 (submergence above GL has no effect)</span></li>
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
        "cluster_id": "geo1_terzaghi_consolidation_theory",
        "question": "Explain the phenomenon of consolidation. Distinguish between primary and secondary consolidation.",
        "solution": r"""<div class="sol-heading">1. Phenomenon of Consolidation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Consolidation is the gradual, time-dependent reduction in volume (settlement) of a saturated fine-grained soil under a sustained static load, caused by expulsion of pore water from voids.</li>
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
        "cluster_id": "geo1_compaction_proctor_zavl",
        "question": "Describe the Standard Proctor compaction test procedure. Explain with a labelled diagram how compaction energy affects OMC and MDD. What is the Zero Air Voids line and how is it plotted?",
        "solution": SVG_PROCTOR_ZAVL + r"""<div class="sol-heading">1. Standard Proctor Test Procedure (IS 2720 Part VII):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Apparatus:</strong> Cylindrical mould of $1000\text{ cm}^3$ volume ($100\text{ mm}$ dia, $127.3\text{ mm}$ height) and $2.6\text{ kg}$ rammer falling through $310\text{ mm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compaction Steps:</strong> Compact air-dried soil mixed with water in <strong>3 equal layers</strong>, giving <strong>25 blows per layer</strong>. Measure bulk density $\gamma_t$ and water content $w$, compute $\gamma_d = \frac{\gamma_t}{1+w}$, and repeat for 5–6 water contents to plot $\gamma_d$ vs $w$ and locate <strong>MDD</strong> and <strong>OMC</strong>.</li>
</ul>
<div class="sol-heading">2. Effect of Compaction Energy &amp; Zero Air Voids Line (ZAVL):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Effect of Higher Compaction Energy:</strong> Increasing compactive effort (e.g., Heavy / Modified Proctor) shifts the peak upward and to the left — <strong>MDD increases</strong> and <strong>OMC decreases</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Zero Air Voids Line (ZAVL):</strong> Theoretical upper-limit curve corresponding to $100\%$ saturation ($S = 1.0$, air content $n_a = 0$), plotted using:<br>$$\gamma_{d,\text{ZAV}} = \frac{G_s \gamma_w}{1 + w G_s}$$</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Given Data:</strong> $H_0 = 8\text{ m} = 8000\text{ mm}$, $e_0 = 0.85$, $C_c = 0.30$, $\sigma'_0 = 90\text{ kPa}$, $\Delta \sigma' = 60\text{ kPa} \implies \sigma'_1 = 90 + 60 = 150\text{ kPa}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Settlement Formula:</strong><br>$$S_c = \frac{C_c H_0}{1 + e_0} \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_0}\right) = \frac{0.30 \times 8000}{1 + 0.85} \log_{10}\left(\frac{150}{90}\right) = 1297.30 \times 0.22185 = \mathbf{287.80\text{ mm}}$$</li>
</ul>
<div class="sol-heading">2. Time Required for 50%, 70%, and 90% Consolidation (Part ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Drainage Path ($d$):</strong> Since drained on both sides (double drainage), $d = \frac{H_0}{2} = \frac{800\text{ cm}}{2} = 400\text{ cm}$, with $C_v = 0.025\text{ cm}^2/\text{s}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>For $U = 50\%$ ($T_v = \frac{\pi}{4}(0.50)^2 = 0.197$):</strong><br>$$t_{50} = \frac{T_v d^2}{C_v} = \frac{0.197 \times (400)^2}{0.025} = 1,260,800\text{ s} = \mathbf{14.59\text{ days}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>For $U = 70\%$ ($T_v = 1.781 - 0.933\log_{10}(100 - 70) = 0.403$):</strong><br>$$t_{70} = \frac{0.403 \times (400)^2}{0.025} = 2,579,200\text{ s} = \mathbf{29.85\text{ days}}$$</li>
  <li><span class="sol-item-num">4.</span> <strong>For $U = 90\%$ ($T_v = 1.781 - 0.933\log_{10}(100 - 90) = 0.848$):</strong><br>$$t_{90} = \frac{0.848 \times (400)^2}{0.025} = 5,427,200\text{ s} = \mathbf{62.81\text{ days}}$$</li>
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
        "cluster_id": "geo1_terzaghi_consolidation_theory",
        "question": "Derive Terzaghi's one-dimensional differential equation of consolidation from first principles, stating all assumptions clearly. Explain the concept of degree of consolidation and the pressure-void ratio relationship. How is the Pressure Void Ratio (e-log p) curve used to determine the compression index Cc and pre-consolidation pressure? Illustrate with a neat sketch.",
        "solution": SVG_ELOGP + r"""<div class="sol-heading">1. Assumptions of Terzaghi's 1D Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil is homogeneous, isotropic, and $100\%$ saturated; soil grains and pore water are incompressible.</li>
  <li><span class="sol-item-num">2.</span> Compression and drainage are strictly one-dimensional (vertical).</li>
  <li><span class="sol-item-num">3.</span> Darcy's law is valid; coefficient of permeability $k$ and coefficient of volume compressibility $m_v$ remain constant.</li>
</ul>
<div class="sol-heading">2. Derivation of 1D Consolidation Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Continuity of Flow:</strong> For an element of thickness $dz$ and unit area, net outflow rate equals rate of volume decrease:<br>$$-\frac{\partial v}{\partial z} dz = -\frac{\partial V}{\partial t} \implies \frac{\partial}{\partial z}\left(k \frac{\partial h}{\partial z}\right) = \frac{k}{\gamma_w} \frac{\partial^2 u}{\partial z^2}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Rate of Volume Change:</strong> With $\Delta V / V = m_v \Delta \sigma' = -m_v \Delta u$ (since total stress $\sigma$ is constant, $\partial\sigma'/\partial t = -\partial u/\partial t$):<br>$$\frac{1}{1+e_0} \frac{\partial e}{\partial t} = m_v \frac{\partial u}{\partial t}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Governing PDE:</strong> Equating the two gives:<br>$$\frac{\partial u}{\partial t} = C_v \frac{\partial^2 u}{\partial z^2}, \quad \text{where } C_v = \frac{k}{m_v \gamma_w}$$</li>
</ul>
<div class="sol-heading">3. Degree of Consolidation &amp; $e$–$\log p$ Curve Usage:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Degree of Consolidation ($U$):</strong> $U_z = 1 - \frac{u_z}{u_i}$ (local) and average $U = \frac{S_t}{S_c} = f(T_v)$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compression Index ($C_c$):</strong> Slope of the straight-line virgin compression portion on $e$–$\log p$: $C_c = \frac{e_1 - e_2}{\log_{10}(p_2/p_1)}$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Casagrande Pre-Consolidation Pressure ($p_c'$):</strong> Locate point of maximum curvature $\to$ draw horizontal line &amp; tangent $\to$ bisect angle $\to$ extend virgin compression line backward to intersect bisector $\to$ abscissa gives $p_c'$.</li>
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
  <li><span class="sol-item-num">1.</span> Soil mass is <strong>semi-infinite</strong> (extends indefinitely horizontally and downward below a horizontal surface).</li>
  <li><span class="sol-item-num">2.</span> Soil is <strong>homogeneous, isotropic</strong> (equal $E$ and $\nu$ in all directions), and <strong>linearly elastic</strong> (obeys Hooke's law).</li>
  <li><span class="sol-item-num">3.</span> Soil is weightless and initially unstressed prior to load application; superposition holds.</li>
</ul>
<div class="sol-heading">2. Boussinesq vs Westergaard Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Key Difference:</strong> Boussinesq assumes <strong>isotropic</strong> soil allowing lateral strain, whereas Westergaard assumes an elastic soil mass reinforced by closely spaced, infinitesimally thin rigid horizontal sheets that permit <strong>vertical deformation only (zero lateral strain)</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>When Westergaard is More Applicable:</strong> Better suited for <strong>stratified / layered sedimentary deposits</strong> (e.g., alternating thin sand lenses and clay strata). Note that for $r/z < 1.5$, Westergaard gives lower stress values than Boussinesq.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Construction:</strong> Based on Boussinesq's uniformly loaded circular area equation $\sigma_z = q\left[1 - \frac{1}{(1 + (r/z)^2)^{3/2}}\right]$. Concentric circles are drawn for influence increments (e.g., $0.1, 0.2, \dots$) using $r/z = \sqrt{(1 - \sigma_z/q)^{-2/3} - 1}$, and divided by radial lines (e.g., $20$) to form equal-influence area blocks (e.g., $N_t = 200 \implies I_f = 1/200 = 0.005$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Use:</strong> Draw footing plan to a scale where chart scale line $AB$ equals target depth $z$; place the point of interest at chart center; count enclosed blocks $N_a$ and compute $\sigma_z = I_f \cdot N_a \cdot q$.</li>
</ul>
<div class="sol-heading">2. Vertical Stress Calculation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Influence Factor ($I_f$):</strong> $I_f = \frac{1}{\text{Total squares}} = \frac{1}{200} = 0.005$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Vertical Stress Increment ($\sigma_z$):</strong> For $N_a = 52$ and $q = 180\text{ kPa}$:<br>$$\sigma_z = I_f \times N_a \times q = 0.005 \times 52 \times 180 = \mathbf{46.80\text{ kPa}}$$</li>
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
        "cluster_id": "geo1_circular_rectangular_loaded_area",
        "question": "A rectangular footing 4 m × 2 m carries a uniformly distributed load of 150 kN/m². Calculate the vertical stress increment at a point 3 m directly below the centre of the footing using: (i) Boussinesq's equation (ii) 2:1 approximation method. Compare the two results and comment on the difference. Also, determine the stress at the same depth below the corner of the footing using Boussinesq's method.",
        "solution": r"""<div class="sol-heading">1. Boussinesq's Influence Factor for Corner of a Rectangle:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Newmark's Formula ($m = b/z$, $n = l/z$):</strong><br>$$I = \frac{1}{4\pi}\left[\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+m^2n^2+1} \cdot \frac{m^2+n^2+2}{m^2+n^2+1} + \tan^{-1}\!\left(\frac{2mn\sqrt{m^2+n^2+1}}{m^2+n^2+1-m^2n^2}\right)\right]$$</li>
</ul>
<div class="sol-heading">2. Stress Below Centre of Footing (Parts i &amp; ii):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Boussinesq's Method (4 Equal Quadrants):</strong> Divide $4\text{ m} \times 2\text{ m}$ into 4 rectangles of $b = 1\text{ m}$, $l = 2\text{ m}$ at $z = 3\text{ m}$:<br>&bull; $m = \frac{1}{3} = 0.333$, $n = \frac{2}{3} = 0.667 \implies I_{\text{quad}} = 0.07322$<br>&bull; $\sigma_{z,\text{centre}} = 4 \times I_{\text{quad}} \times q = 4 \times 0.07322 \times 150 = \mathbf{43.93\text{ kPa}}$</li>
  <li><span class="sol-item-num">2.</span> <strong>2 : 1 Approximate Method:</strong><br>$$\sigma_{z,2:1} = \frac{q \cdot B \cdot L}{(B + z)(L + z)} = \frac{150 \times 2 \times 4}{(2 + 3)(4 + 3)} = \frac{1200}{35} = \mathbf{34.29\text{ kPa}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Comparison &amp; Comment:</strong> Boussinesq gives $43.93\text{ kPa}$, whereas 2:1 gives $34.29\text{ kPa}$ (~$22\%$ lower) because the 2:1 method distributes the load uniformly across an enlarged rectangle $(B+z)(L+z)$ and represents the <em>average</em> stress across that plane rather than the peak stress directly under the centre.</li>
</ul>
<div class="sol-heading">3. Stress Below Corner of Footing:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Full Rectangle Dimensions:</strong> $b = 2\text{ m}$, $l = 4\text{ m}$, $z = 3\text{ m} \implies m = \frac{2}{3} = 0.667$, $n = \frac{4}{3} = 1.333$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Stress at Corner:</strong> $I_{\text{corner}} = 0.15611 \implies \sigma_{z,\text{corner}} = 0.15611 \times 150 = \mathbf{23.42\text{ kPa}}$.</li>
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
        "cluster_id": "geo1_boussinesq_point_line_superposition",
        "question": "A line load of 80 kN/m acts on the ground surface. A point load of 200 kN acts at 2 m from the line load. Determine the resultant vertical stress at a point P located at 2.5 m depth and 1 m horizontal distance from the line load (in the plane containing both loads). Use Boussinesq's equations for both loads and superimpose the results.",
        "solution": r"""<div class="sol-heading">1. Stress Due to Line Load ($q' = 80\text{ kN/m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coordinates Relative to Line Load:</strong> Depth $z = 2.5\text{ m}$, horizontal distance $x = 1.0\text{ m}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Line Load Formula:</strong><br>$$\sigma_{z,\text{line}} = \frac{2 q'}{\pi} \frac{z^3}{(x^2 + z^2)^2} = \frac{2 \times 80}{\pi} \times \frac{2.5^3}{(1.0^2 + 2.5^2)^2} = 50.930 \times \frac{15.625}{(7.25)^2} = \mathbf{15.14\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">2. Stress Due to Point Load ($Q = 200\text{ kN}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Radial Offset ($r$):</strong> Taking point $P$ between the line load and point load, horizontal distance from point load is $r = 2.0 - 1.0 = 1.0\text{ m}$ at $z = 2.5\text{ m}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Point Load Formula:</strong><br>$$\sigma_{z,\text{point}} = \frac{3 Q}{2 \pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2} = \frac{3 \times 200}{2\pi (2.5)^2} \left[\frac{1}{1 + (1.0/2.5)^2}\right]^{2.5} = 15.279 \times (1.16)^{-2.5} = \mathbf{10.54\text{ kPa}}$$<br>(Note: If $P$ lies on the opposite side of the line load, $r = 2 + 1 = 3.0\text{ m} \implies \sigma_{z,\text{point}} = 1.64\text{ kPa}$, total $= 16.78\text{ kPa}$.)</li>
</ul>
<div class="sol-heading">3. Principle of Superposition:</div>
<ul class="sol-list">
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = 15.14 + 10.54 = 25.68 kPa (between loads)</span></li>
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
        "solution": r"""<div class="sol-heading">Honeycomb Soil Structure:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Formation:</strong> Formed when fine sands and silts ($0.02\text{ mm}$ to $0.002\text{ mm}$) settle gently in water; interparticle surface forces (van der Waals) balance gravitational force, creating arched chains enclosing large voids.</li>
  <li><span class="sol-item-num">2.</span> <strong>Characteristics:</strong> High void ratio, capable of carrying small static loads without collapse, but undergoes sudden structural collapse and large settlement under shock or vibration.</li>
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
        "cluster_id": "geo1_soil_classification_uscs_iscs",
        "question": "Following are the observations of gradation & consistency tests performed on a soil: (i) +75μ fraction = 35%, (ii) +4.75 mm fraction = Nil, (iii) Liquid Limit = 58% & (iv) Plastic Limit = 33%. Classify the soil as per USCS.",
        "solution": r"""<div class="sol-heading">USCS Classification Steps:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse vs Fine Fraction:</strong> Retained on $75\,\mu\text{m}$ = $35\% \implies$ Passing $75\,\mu\text{m} = 100 - 35 = 65\% > 50\% \implies$ <strong>Fine-Grained Soil</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Chart Check:</strong> $w_L = 58\% > 50\%$ (High plasticity, <strong>H</strong>); $I_p = 58 - 33 = 25\%$.</li>
  <li><span class="sol-item-num">3.</span> <strong>A-Line Comparison:</strong> $I_{p,\text{A-line}} = 0.73(58 - 20) = 27.74\%$. Since $I_p (25\%) < I_{p,\text{A-line}} (27.74\%)$, the soil plots <strong>below the A-line</strong>.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Borrow Material &amp; Zoning:</strong> Identifying impervious clayey core materials and pervious sandy/gravelly shell materials through gradation, Atterberg limits, and compaction tests.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compaction Control:</strong> Specifying OMC, MDD, and field lift thickness to minimize post-construction settlement and cracking.</li>
  <li><span class="sol-item-num">3.</span> <strong>Seepage &amp; Piping Control:</strong> Designing phreatic line position, cut-off trenches, and graded filters to prevent piping failure.</li>
  <li><span class="sol-item-num">4.</span> <strong>Slope &amp; Foundation Stability:</strong> Evaluating upstream/downstream slope stability (steady seepage, sudden drawdown) and foundation bearing/settlement.</li>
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
        "solution": r"""<div class="sol-heading">1. Textural Classification System (USDA Triangular Chart):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Basis:</strong> Classifies soils purely by relative percentages of <strong>Sand ($2.0 - 0.05\text{ mm}$)</strong>, <strong>Silt ($0.05 - 0.002\text{ mm}$)</strong>, and <strong>Clay ($< 0.002\text{ mm}$)</strong> plotted on an equilateral triangle.</li>
  <li><span class="sol-item-num">2.</span> <strong>Use &amp; Limitation:</strong> Gives descriptive names (Sandy Loam, Silty Clay, Clay, etc.). Neglects plasticity and gravel (&gt;2 mm), so it is unsuitable alone for structural foundations.</li>
</ul>
<div class="sol-heading">2. Highway Research Board (HRB / AASHTO) Classification:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Basis:</strong> Used primarily for highway subgrades based on sieve analysis ($2.0\text{ mm}$, $0.425\text{ mm}$, $75\,\mu\text{m}$) and Atterberg limits ($w_L, I_p$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Groups (A-1 to A-8):</strong><br>&bull; <strong>Granular Soils ($\le 35\%$ passing $75\,\mu\text{m}$):</strong> <strong>A-1</strong> (stone/gravel-sand), <strong>A-3</strong> (fine sand), <strong>A-2</strong> (silty/clayey gravel and sand: A-2-4 to A-2-7).<br>&bull; <strong>Silt-Clay Soils (&gt;$35\%$ passing $75\,\mu\text{m}$):</strong> <strong>A-4, A-5</strong> (silty), <strong>A-6, A-7</strong> (clayey), and <strong>A-8</strong> (peat/muck).</li>
  <li><span class="sol-item-num">3.</span> <strong>Group Index ($GI$):</strong> Evaluates subgrade quality ($GI = 0$ excellent, $GI \ge 20$ very poor):<br>$$GI = 0.2a + 0.005ac + 0.01bd$$<br>where $a = F - 35$ ($0 \le a \le 40$), $b = F - 15$ ($0 \le b \le 40$), $c = w_L - 40$ ($0 \le c \le 20$), $d = I_p - 10$ ($0 \le d \le 20$).</li>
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
        "solution": SVG_CLAY_MINERALS + r"""<div class="sol-heading">1. Basic Structural Building Blocks:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Silica Tetrahedral Sheet:</strong> Silicon atom surrounded by 4 oxygen atoms forming a tetrahedron linked into hexagonal sheets.</li>
  <li><span class="sol-item-num">2.</span> <strong>Gibbsite (Octahedral) Sheet:</strong> Aluminium (or Mg in Brucite) surrounded by 6 hydroxyls ($\text{OH}^-$) forming octahedral sheets.</li>
</ul>
<div class="sol-heading">2. Principal Clay Minerals:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Kaolinite (1:1):</strong> One silica + one gibbsite sheet held by strong <strong>hydrogen bonds</strong>; basal spacing $7.2\text{ Å}$. Low SSA ($15\text{ m}^2/\text{g}$), lowest plasticity, negligible swelling.</li>
  <li><span class="sol-item-num">2.</span> <strong>Illite (2:1):</strong> One gibbsite sheet sandwiched between two silica sheets, bonded by non-exchangeable <strong>potassium ($\text{K}^+$) ions</strong>; spacing $10\text{ Å}$. Moderate SSA ($80\text{ m}^2/\text{g}$) and moderate swelling.</li>
  <li><span class="sol-item-num">3.</span> <strong>Montmorillonite (2:1):</strong> Silica-Gibbsite-Silica units separated by weak <strong>van der Waals &amp; dipolar water bonds</strong>; spacing expands freely ($>14\text{ Å}$). Very high SSA ($800\text{ m}^2/\text{g}$), severe swelling/shrinkage (Black Cotton Soil).</li>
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
        "cluster_id": "geo1_stokes_law_sedimentation",
        "question": "Discuss Limitations of Stoke's law.",
        "solution": r"""<div class="sol-heading">Limitations of Stokes' Law in Sedimentation Analysis:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Particle Shape:</strong> Assumes all grains are perfect spheres, whereas clay particles are flaky/plate-like.</li>
  <li><span class="sol-item-num">2.</span> <strong>Size Limits ($0.2\text{ mm}$ to $0.0002\text{ mm}$):</strong> Particles $&gt;0.2\text{ mm}$ cause turbulent flow; particles $&lt;0.0002\text{ mm}$ remain in Brownian motion.</li>
  <li><span class="sol-item-num">3.</span> <strong>Infinite Medium &amp; No Interference:</strong> Container walls and mutual particle hindrance affect terminal velocity unless soil concentration is kept low ($\le 50\text{ g/l}$).</li>
  <li><span class="sol-item-num">4.</span> <strong>Constant $G_s$:</strong> Assumes identical specific gravity for all mineral grains in the sample.</li>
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
        "cluster_id": "geo1_consistency_limits_indices",
        "question": "Discuss Consistency Limits.",
        "solution": r"""<div class="sol-heading">Atterberg Consistency Limits:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquid Limit ($w_L$):</strong> Water content boundary between plastic and liquid states (shear strength $\approx 2.7\text{ kPa}$, closed 25 blows in Casagrande cup).</li>
  <li><span class="sol-item-num">2.</span> <strong>Plastic Limit ($w_P$):</strong> Water content boundary between semi-solid and plastic states (soil crumbles when rolled to a $3\text{ mm}$ diameter thread).</li>
  <li><span class="sol-item-num">3.</span> <strong>Shrinkage Limit ($w_S$):</strong> Water content boundary between solid and semi-solid states below which further drying causes no volume reduction.</li>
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
        "cluster_id": "geo1_three_phase_relationships",
        "question": "A moist soil sample weighs 635 g and the volume is found to be 300 cm³ at a moisture content of 12%. Assume G = 2.65, determine percentage air voids, degree of saturation, air content and water voids ratio.",
        "solution": r"""<div class="sol-heading">1. Bulk &amp; Dry Densities and Void Ratio:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Bulk &amp; Dry Density:</strong> $\rho_t = \frac{635}{300} = 2.1167\text{ g/cm}^3$; $\rho_d = \frac{\rho_t}{1 + w} = \frac{2.1167}{1 + 0.12} = 1.8899\text{ g/cm}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Void Ratio ($e$) &amp; Porosity ($n$):</strong><br>$$e = \frac{G \rho_w}{\rho_d} - 1 = \frac{2.65 \times 1.0}{1.8899} - 1 = 0.4022, \qquad n = \frac{e}{1+e} = \frac{0.4022}{1.4022} = 0.2868 \; (28.68\%)$$</li>
</ul>
<div class="sol-heading">2. Required Parameters:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Degree of Saturation ($S$):</strong> $S = \frac{w G}{e} = \frac{0.12 \times 2.65}{0.4022} = 0.7906 \; (\mathbf{79.06\%})$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Air Content ($a_c$):</strong> $a_c = 1 - S = 1 - 0.7906 = 0.2094 \; (\mathbf{20.94\%})$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Percentage Air Voids ($n_a$):</strong> $n_a = n \cdot a_c = 0.2868 \times 0.2094 = 0.0601 \; (\mathbf{6.01\%})$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Water Voids Ratio ($e_w = V_w/V_s$):</strong> $e_w = S \cdot e = w \cdot G = 0.12 \times 2.65 = \mathbf{0.318}$ (and volumetric water content $n_w = n \cdot S = 22.68\%$).</li>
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
        "solution": r"""<div class="sol-heading">1. Methods of Finding In-Situ Density:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Core Cutter Method (IS 2720 Part XXIX):</strong> Cylindrical steel cutter ($100\text{ mm}$ dia, $130\text{ mm}$ high, $V \approx 1000\text{ cm}^3$) is driven into cohesive/soft fine-grained soil with a dolly and rammer; trimmed soil mass divided by cutter volume gives $\rho_t$. Unsuitable for gravelly/stony soils.</li>
  <li><span class="sol-item-num">2.</span> <strong>Sand Replacement Method (IS 2720 Part XXVIII):</strong> Suitable for all soils (including gravelly/sandy). A calibrated hole is excavated ($10\text{ cm}$ dia $\times 15\text{ cm}$ deep), excavated wet soil weighed, and hole volume determined by filling it with calibrated uniform dry sand from a sand-pouring cylinder.</li>
  <li><span class="sol-item-num">3.</span> <strong>Water Displacement / Rubber Balloon Method:</strong> Excavated chunk coated in paraffin wax (for cohesive soils) or hole lined with rubber membrane filled with water to measure volume $V$.</li>
</ul>
<div class="sol-heading">2. Different Terms Associated with Density &amp; Proof:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Bulk ($\rho_t$), Dry ($\rho_d$), Saturated ($\rho_{\text{sat}}$), Solids ($\rho_s$), and Submerged ($\rho'$):</strong><br>&bull; $\rho_t = \frac{(G + Se)\rho_w}{1+e}$, $\quad \rho_d = \frac{G \rho_w}{1+e}$, $\quad \rho_{\text{sat}} = \frac{(G+e)\rho_w}{1+e}$, $\quad \rho' = \rho_{\text{sat}} - \rho_w = \frac{(G - 1)\rho_w}{1+e}$.</li>
  <li class="sol-item-final"><span class="sol-item-num">2.</span> <strong>Proof that Submerged Density ($\rho'$) is Lowest:</strong> Comparing numerators for the common denominator $(1+e)$:<br>Since $G \approx 2.65$, $(G - 1) \approx 1.65 < G < (G + Se) < (G + e)$, we have:<br>$$\rho' < \rho_d < \rho_t < \rho_{\text{sat}} < \rho_s$$<span class="sol-badge-safe">Hence Proved: Submerged density ρ' is lowest</span></li>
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
        "cluster_id": "geo1_consistency_limits_indices",
        "question": "The Atterberg's Limits of a soil are found to be 65%, 32% and 18% respectively. The natural moisture content is 18%. Determine different indices. If the soil specimen shrinks from 12 cm³ at Liquid Limit to 5.54 cm³ when the specimen is oven dried. Determine shrinkage factors.",
        "solution": r"""<div class="sol-heading">1. Consistency Indices:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Given Limits:</strong> $w_L = 65\%$, $w_P = 32\%$, $w_S = 18\%$, natural moisture content $w_n = 18\%$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Plasticity Index ($I_p$):</strong> $I_p = w_L - w_P = 65 - 32 = \mathbf{33\%}$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Consistency Index ($I_c$):</strong> $I_c = \frac{w_L - w_n}{I_p} = \frac{65 - 18}{33} = \mathbf{1.424}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Liquidity Index ($I_L$):</strong> $I_L = \frac{w_n - w_P}{I_p} = \frac{18 - 32}{33} = \mathbf{-0.424}$ (solid/semi-solid state).</li>
</ul>
<div class="sol-heading">2. Shrinkage Factors ($V_1 = 12\text{ cm}^3$ at $w_L = 65\%$, $V_d = 5.54\text{ cm}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Volumetric Shrinkage ($VS$) at Liquid Limit:</strong><br>$$VS = \frac{V_1 - V_d}{V_d} \times 100 = \frac{12 - 5.54}{5.54} \times 100 = \mathbf{116.61\%}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Shrinkage Ratio ($SR$):</strong><br>$$SR = \frac{VS}{w_L - w_S} = \frac{116.61}{65 - 18} = \frac{116.61}{47} = \mathbf{2.481}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Linear Shrinkage ($LS$):</strong><br>$$LS = \left[1 - \left(\frac{V_d}{V_1}\right)^{1/3}\right] \times 100 = \left[1 - \left(\frac{5.54}{12}\right)^{1/3}\right] \times 100 = \mathbf{22.71\%}$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Ip = 33%, Ic = 1.424, IL = -0.424 | VS = 116.61%, SR = 2.481, LS = 22.71%</span></li>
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
        "cluster_id": "geo1_capillary_rise",
        "question": "Describe Capillary Rise.",
        "solution": r"""<div class="sol-heading">Capillary Rise in Soils:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Phenomenon:</strong> Upward movement of water above the groundwater table into fine interconnected soil pores due to surface tension ($T_s$) and adhesion between water and mineral grains.</li>
  <li><span class="sol-item-num">2.</span> <strong>Governing Formula:</strong> $h_c = \frac{4 T_s \cos\alpha}{\gamma_w d}$ (for soil voids, Hazen's empirical relation: $h_c = \frac{C}{e D_{10}}$). Capillary water exerts negative pore pressure ($u = -\gamma_w h_c$), increasing effective stress ($\sigma' = \sigma + \gamma_w h_c$).</li>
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "Define Permeability.",
        "solution": r"""<div class="sol-heading">Definition of Permeability:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Permeability:</strong> The engineering property of a porous soil mass that permits water (or any fluid) to flow through its interconnected pore spaces under a hydraulic gradient.</li>
  <li><span class="sol-item-num">2.</span> <strong>Coefficient of Permeability ($k$):</strong> Defined by Darcy's law ($v = k \cdot i$) as the discharge velocity of water under a <strong>unit hydraulic gradient ($i = 1$)</strong>, expressed in $\text{cm/s}$ or $\text{m/day}$.</li>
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
        "cluster_id": "geo1_effective_stress_quicksand_profile",
        "question": "Differentiate between total stress, effective stress and neutral stress. What do you understand by quick sand phenomena?",
        "solution": r"""<div class="sol-heading">1. Total, Effective &amp; Neutral Stress (Terzaghi's Principle):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Total Stress ($\sigma$):</strong> Total vertical stress per unit gross area exerted by overburden soil and surface loads ($\sigma = \sum \gamma_i z_i$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Neutral / Pore Water Pressure ($u$):</strong> Hydrostatic or excess pressure transmitted equally in all directions through pore water ($u = \gamma_w h_w$); cannot carry shear stress.</li>
  <li><span class="sol-item-num">3.</span> <strong>Effective Stress ($\sigma'$):</strong> Intergranular stress transmitted solely through solid particle contacts ($\sigma' = \sigma - u$); controls shear strength and compression.</li>
</ul>
<div class="sol-heading">2. Quick Sand Phenomenon (Boiling Condition):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Mechanism:</strong> A hydraulic condition (not a type of sand) occurring in fine cohesionless sands/silts under upward seepage when upward seepage pressure ($i \gamma_w$) equals submerged unit weight ($\gamma'$), reducing <strong>effective stress $\sigma' = 0$</strong> and causing complete loss of shear strength.</li>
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "What are the different methods of determining coefficient of permeability? With neat sketch derive an expression for computation of coefficient of permeability using falling head method.",
        "solution": SVG_FALLING_HEAD + r"""<div class="sol-heading">1. Methods of Determining Coefficient of Permeability ($k$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Laboratory Methods:</strong> Constant Head Test (coarse-grained soils), Falling/Variable Head Test (fine-grained soils), and Consolidation Test ($k = C_v m_v \gamma_w$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Field Methods:</strong> Pumping-out tests (confined/unconfined aquifers) and Pumping-in (borehole) tests.</li>
  <li><span class="sol-item-num">3.</span> <strong>Indirect Empirical Methods:</strong> Allen Hazen's formula ($k = C D_{10}^2$), Kozeny-Carman equation.</li>
</ul>
<div class="sol-heading">2. Derivation of Falling Head Permeability Equation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Continuity in Time $dt$:</strong> Let head drop by $-dh$ in small time $dt$ inside standpipe of area $a$. Volume flowing down standpipe equals Darcy flow through soil sample of area $A$ and length $L$:<br>$$-a \, dh = k \cdot i \cdot A \, dt = k \left(\frac{h}{L}\right) A \, dt$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Separation of Variables &amp; Integration ($h_1 \to h_2$, $0 \to t$):</strong><br>$$-\int_{h_1}^{h_2} \frac{dh}{h} = \frac{k A}{a L} \int_0^t dt \implies \ln\left(\frac{h_1}{h_2}\right) = \frac{k A t}{a L}$$</li>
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
        "cluster_id": "geo1_effective_stress_quicksand_profile",
        "question": "The subsoil profile of a particular site shows the presence of sandy soil up to 4.50 m below ground (having G = 2.66 & e = 0.65) and from 4.50 m to 7.50 m clayey soil (having γ_sat = 19.6 kN/m³). The water table lies at 1.0 m below ground. Determine the total, neutral and effective stresses at 1.50 m, 3.00 m, 4.50 m and 6.50 m below the ground.",
        "solution": r"""<div class="sol-heading">1. Unit Weights of Soil Layers ($\gamma_w = 9.81\text{ kN/m}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Sand Above WT ($0 - 1.0\text{ m}$):</strong> $\gamma_{d,\text{sand}} = \frac{G \gamma_w}{1 + e} = \frac{2.66 \times 9.81}{1 + 0.65} = 15.815\text{ kN/m}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Saturated Sand Below WT ($1.0 - 4.5\text{ m}$):</strong> $\gamma_{\text{sat,sand}} = \frac{(G + e)\gamma_w}{1 + e} = \frac{(2.66 + 0.65) \times 9.81}{1.65} = 19.679\text{ kN/m}^3$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Saturated Clay ($4.5 - 7.5\text{ m}$):</strong> Given $\gamma_{\text{sat,clay}} = 19.60\text{ kN/m}^3$.</li>
</ul>
<div class="sol-heading">2. Stress Computation at Required Depths ($\sigma' = \sigma - u$):</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Depth $z$ (m)</th><th>Total Stress $\sigma$ (kPa)</th><th>Pore Pressure $u = \gamma_w (z-1)$ (kPa)</th><th>Effective Stress $\sigma'$ (kPa)</th></tr></thead><tbody><tr><td><strong>1.50 m</strong></td><td>$1.0(15.815) + 0.5(19.679) = 25.65$</td><td>$9.81 \times 0.5 = 4.91$</td><td><strong>20.75 kPa</strong></td></tr><tr><td><strong>3.00 m</strong></td><td>$1.0(15.815) + 2.0(19.679) = 55.17$</td><td>$9.81 \times 2.0 = 19.62$</td><td><strong>35.55 kPa</strong></td></tr><tr><td><strong>4.50 m</strong></td><td>$1.0(15.815) + 3.5(19.679) = 84.69$</td><td>$9.81 \times 3.5 = 34.34$</td><td><strong>50.36 kPa</strong></td></tr><tr><td><strong>6.50 m</strong></td><td>$84.69 + 2.0(19.60) = 123.89$</td><td>$9.81 \times 5.5 = 53.96$</td><td><strong>69.94 kPa</strong></td></tr></tbody></table></div>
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
        "cluster_id": "geo1_terzaghi_consolidation_theory",
        "question": "Define Coefficient of Compression & Compression Index.",
        "solution": r"""<div class="sol-heading">Compressibility Parameters:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coefficient of Compressibility ($a_v$):</strong> Slope of the linear void ratio vs effective stress ($e$–$\sigma'$) curve: $a_v = -\frac{\Delta e}{\Delta \sigma'}$ (units: $\text{m}^2/\text{kN}$). Decreases with increasing effective stress.</li>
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
        "cluster_id": "geo1_compaction_proctor_zavl",
        "question": "Differentiate between Light & Heavy Compaction.",
        "solution": r"""<div class="sol-heading">Light vs Heavy Compaction (IS 2720 Part VII vs VIII):</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Specification</th><th>Light (Standard Proctor)</th><th>Heavy (Modified Proctor)</th></tr></thead><tbody><tr><td>Rammer Mass &amp; Drop</td><td>$2.6\text{ kg}$ falling $310\text{ mm}$</td><td>$4.9\text{ kg}$ falling $450\text{ mm}$</td></tr><tr><td>Number of Layers</td><td>3 layers (25 blows/layer)</td><td>5 layers (25 blows/layer)</td></tr><tr><td>Compactive Energy</td><td>$\sim 595\text{ kJ/m}^3$</td><td>$\sim 2700\text{ kJ/m}^3$ (~4.5 times higher)</td></tr><tr><td>Resulting MDD &amp; OMC</td><td>Lower MDD, Higher OMC</td><td>Higher MDD, Lower OMC (used for highways/airports)</td></tr></tbody></table></div>""",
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
  <li><span class="sol-item-num">1.</span> <strong>Drainage Paths ($d$):</strong><br>&bull; Lab (double drainage): $d_{\text{lab}} = \frac{20}{2} = 10\text{ mm} = 1.0\text{ cm}$.<br>&bull; Field (single drainage): $d_{\text{field}} = 6.0\text{ m} = 6000\text{ mm} = 600\text{ cm}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Scaling Law ($T_v$ same for $U = 80\%$):</strong><br>$$t_{\text{field}} = t_{\text{lab}} \left(\frac{d_{\text{field}}}{d_{\text{lab}}}\right)^2 = 4.5 \times \left(\frac{6000}{10}\right)^2 = 1.62 \times 10^6\text{ min} = 1125\text{ days} = \mathbf{3.08\text{ years}}$$</li>
</ul>
<div class="sol-heading">2. Coefficient of Consolidation ($C_v$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Time Factor for $U = 80\%$ ($>60\%$):</strong> $T_v = 1.781 - 0.933\log_{10}(100 - 80) = 0.5671$.</li>
  <li><span class="sol-item-num">2.</span> <strong>$C_v$ Calculation ($t_{\text{lab}} = 4.5 \times 60 = 270\text{ s}$):</strong><br>$$C_v = \frac{T_v d_{\text{lab}}^2}{t_{\text{lab}}} = \frac{0.5671 \times (1.0)^2}{270} = \mathbf{2.10 \times 10^{-3}\text{ cm}^2/\text{s}}$$</li>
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
        "solution": SVG_ELOGP + r"""<div class="sol-heading">Casagrande Logarithm of Time Fitting Method (Determining $C_v$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plot Dial Reading vs $\log_{10} t$:</strong> Record compression dial readings at $0.25, 0.5, 1, 2, 4, 8, \dots, 1440\text{ min}$ and plot dial reading $R$ on natural scale against $\log_{10} t$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Locate Initial Compression ($R_0$ for $U = 0\%$):</strong> Pick two times $t_1$ and $t_2 = 4 t_1$ on the initial parabolic curve (e.g., $0.25\text{ min}$ and $1\text{ min}$). Measure vertical difference $\Delta R = R_1 - R_2$, and step upward by $\Delta R$ above $R_1$ to fix $R_0 = R_1 - \Delta R$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Locate 100% Primary Consolidation ($R_{100}$):</strong> Extend the steep straight-line middle segment (primary tangent) and flat tail segment (secondary compression tangent) to intersect — the ordinate of intersection gives $R_{100}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Determine $t_{50}$ &amp; $C_v$:</strong> Compute $R_{50} = \frac{R_0 + R_{100}}{2}$, read corresponding $t_{50}$ from the curve, and compute:<br>$$C_v = \frac{T_{50} \, d^2}{t_{50}} = \frac{0.197 \, d^2}{t_{50}}$$</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Cross-Sectional Area ($A$):</strong> Height $H = 8.0\text{ m}$, top width $b = 4.0\text{ m}$, side slopes $1\text{V}:2\text{H}$ ($s = 2$):<br>$$B_{\text{bottom}} = 4.0 + 2(2 \times 8.0) = 36.0\text{ m} \implies A = \frac{4.0 + 36.0}{2} \times 8.0 = 160\text{ m}^2$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Embankment Volume ($L = 3.50\text{ km} = 3500\text{ m}$):</strong><br>$$V_e = A \times L = 160 \times 3500 = 560,000\text{ m}^3$$</li>
</ul>
<div class="sol-heading">2. Borrow Pit Volume ($V_b$) &amp; Compensation Cost:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Density of Borrow Soil ($\rho_{d,b}$):</strong> Assuming standard $G_s = 2.70$ (given $e_b = 0.85$):<br>$$\rho_{d,b} = \frac{G_s \rho_w}{1 + e_b} = \frac{2.70 \times 1.0}{1 + 0.85} = 1.4595\text{ g/cm}^3$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Mass Conservation of Solids ($V_b \rho_{d,b} = V_e \rho_{d,e}$):</strong><br>$$V_b = V_e \left(\frac{\rho_{d,e}}{\rho_{d,b}}\right) = 560,000 \times \frac{1.80}{1.4595} = \mathbf{690,666.67\text{ m}^3}$$<br>(Note: If $G_s = 2.65$ is assumed, $\rho_{d,b} = 1.4324\text{ g/cm}^3$, $V_b = 703,698.1\text{ m}^3$, Cost = Rs. 31,66,641.51.)</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Cost = 690,666.67 × 4.50 = Rs. 31,08,000 (assuming Gs = 2.70)</span></li>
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
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> The upward reactive pressure exerted by the supporting soil at the interface (base) of a loaded foundation.</li>
  <li><span class="sol-item-num">2.</span> <strong>Flexible Footings (Sand &amp; Clay):</strong> Contact pressure is <strong>uniform</strong> ($q$) everywhere; settlement dishes downward at the center in clay and at the edges in sand.</li>
  <li><span class="sol-item-num">3.</span> <strong>Rigid Footings:</strong> Uniform settlement everywhere, causing non-uniform pressure: <strong>minimum at center, high at edges</strong> on cohesive clay; <strong>maximum (parabolic) at center, zero/min at edges</strong> on cohesionless sand.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Stress Distribution:</strong> Determination of incremental normal and shear stresses induced inside a soil mass at any depth and radial offset due to external surface or subsurface structural loads.</li>
  <li><span class="sol-item-num">2.</span> <strong>Key Elastic Assumptions (Boussinesq):</strong> (a) Semi-infinite soil medium; (b) Homogeneous and isotropic; (c) Linearly elastic (Hooke's law valid, constant $E$ and $\nu$); (d) Weightless and initially unstressed; (e) Small deformations so superposition holds.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Principle:</strong> Graphical tool built from Boussinesq's circular load equation consisting of concentric circles divided by radial lines into equal-influence area segments (typically $200$ blocks, influence factor $I_f = 0.005$).</li>
  <li><span class="sol-item-num">2.</span> <strong>How It Helps:</strong> Enables exact estimation of vertical stress $\sigma_z$ under <strong>arbitrarily / irregularly shaped footings</strong> (L-shaped, T-shaped, overlapping pads) at any depth $z$ without complex integration: draw plan using chart scale $AB = z$, count covered blocks $N_a$, and compute $\sigma_z = I_f \cdot N_a \cdot q$.</li>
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
        "cluster_id": "geo1_boussinesq_point_line_superposition",
        "question": "A concentrated load of 200 kN acts at the ground surface. Find the intensity of vertical pressure at a depth of 10 m below the ground surface and situated on the axis of the loading. What will be the vertical pressure at a point at a depth of 5 m and at a distance of 2 m from the axis of loading? Use Boussinesq analysis.",
        "solution": r"""<div class="sol-heading">1. Vertical Stress on Load Axis ($z = 10\text{ m}, r = 0$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Boussinesq Point Load Equation:</strong><br>$$\sigma_z = \frac{3 Q}{2 \pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>At $r = 0$, $z = 10\text{ m}$, $Q = 200\text{ kN}$:</strong><br>$$\sigma_z = \frac{3 \times 200}{2\pi (10)^2} = \frac{600}{628.319} = \mathbf{0.955\text{ kPa}}$$</li>
</ul>
<div class="sol-heading">2. Vertical Stress at Offset ($z = 5\text{ m}, r = 2\text{ m}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Compute $r/z = 2/5 = 0.4$:</strong><br>$$\sigma_z = \frac{3 \times 200}{2\pi (5)^2} \left[\frac{1}{1 + (0.4)^2}\right]^{5/2} = 3.8197 \times (1.16)^{-2.5} = 3.8197 \times 0.6901 = \mathbf{2.636\text{ kPa}}$$</li>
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
        "cluster_id": "geo1_circular_rectangular_loaded_area",
        "question": "Derive an expression for the vertical stresses for a uniformly loaded circular area.",
        "solution": r"""<div class="sol-heading">Derivation of Vertical Stress Under Uniformly Loaded Circular Area:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Elemental Ring Load ($dQ$):</strong> Consider a circular loaded area of radius $R$ carrying uniform pressure $q$. Take an elementary concentric ring of radius $r$ and thickness $dr$ at depth $z$ below the center:<br>$$dQ = q \cdot (2\pi r \, dr)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Elemental Vertical Stress ($d\sigma_z$) by Boussinesq:</strong><br>$$d\sigma_z = \frac{3 \, dQ}{2\pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2} = \frac{3 q z^3 \, r \, dr}{(r^2 + z^2)^{5/2}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Integration from $r = 0$ to $r = R$:</strong> Substitute $u = r^2 + z^2 \implies du = 2r \, dr$:<br>$$\sigma_z = \frac{3 q z^3}{2} \int_{z^2}^{R^2+z^2} u^{-5/2} \, du = \frac{3 q z^3}{2} \left[-\frac{2}{3} u^{-3/2}\right]_{z^2}^{R^2+z^2} = q z^3 \left[\frac{1}{z^3} - \frac{1}{(R^2 + z^2)^{3/2}}\right]$$</li>
  <li class="sol-item-final"><span class="sol-item-num">4.</span> <strong>Final Expression:</strong><br>$$\sigma_z = q \left[1 - \frac{1}{\left(1 + (R/z)^2\right)^{3/2}}\right] = q (1 - \cos^3\theta)$$<span class="sol-badge-safe">Circular Loaded Area Stress Derived</span></li>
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
  <li><span class="sol-item-num">1.</span> <strong>Subgrade Characterization:</strong> Classifying subgrade soils (HRB/AASHTO &amp; ISCS) and evaluating strength via CBR, Plate Load Test ($k$-value), and Resilient Modulus.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compaction &amp; Earthwork Control:</strong> Determining OMC and MDD (Heavy Proctor) to ensure high subgrade density and prevent differential rutting.</li>
  <li><span class="sol-item-num">3.</span> <strong>Subsurface Drainage &amp; Frost Control:</strong> Controlling groundwater table, capillary rise, and frost heave using granular filter blankets and sub-drains.</li>
  <li><span class="sol-item-num">4.</span> <strong>Expansive Subgrade Stabilization:</strong> Treating weak or expansive clays (Montmorillonite) with lime, cement, or geosynthetics to eliminate pavement cracking.</li>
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
        "solution": r"""<div class="sol-heading">Principal Soil Structures:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Structure Type</th><th>Soil &amp; Size</th><th>Arrangement &amp; Engineering Behaviour</th></tr></thead><tbody><tr><td><strong>Single-Grained</strong></td><td>Coarse gravels &amp; sands ($>0.02\text{ mm}$)</td><td>Grain-to-grain contact governed by gravity; stable under static loads, vibrates to denser packing.</td></tr><tr><td><strong>Honeycomb</strong></td><td>Fine sands &amp; silts ($0.02 - 0.002\text{ mm}$)</td><td>Arched chains with large voids held by surface attraction; collapses suddenly under shock/vibration.</td></tr><tr><td><strong>Flocculent</strong></td><td>Marine clays ($<0.002\text{ mm}$)</td><td>Edge-to-face attraction (card-house); high void ratio, high strength if undisturbed, high sensitivity on remolding.</td></tr><tr><td><strong>Dispersed</strong></td><td>Remolded / freshwater clays</td><td>Face-to-face parallel orientation due to repulsion; low permeability, anisotropic strength, high shrinkage.</td></tr><tr><td><strong>Coarse-Skeleton / Composite</strong></td><td>Sand-clay mixtures</td><td>Coarse grains form load-bearing skeleton bridged by clay/silt matrix.</td></tr></tbody></table></div>""",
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
        "solution": r"""<div class="sol-heading">Illite Clay Mineral (2 : 1 Non-Expanding Mineral):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Structural Arrangement:</strong> Each basic unit consists of one octahedral <strong>Gibbsite sheet</strong> sandwiched between two tetrahedral <strong>Silica sheets</strong> (total thickness $\sim 10\text{ Å}$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Interlayer Bonding:</strong> Isomorphous substitution of $\text{Si}^{4+}$ by $\text{Al}^{3+}$ creates a net negative charge balanced by non-exchangeable <strong>Potassium ($\text{K}^+$) ions</strong> tightly linking adjacent sheets.</li>
  <li><span class="sol-item-num">3.</span> <strong>Properties &amp; Engineering Behaviour:</strong> Specific surface area $\sim 80\text{ m}^2/\text{g}$, moderate plasticity ($A_c \approx 0.5 - 1.0$), and medium swelling/compressibility — intermediate between Kaolinite and Montmorillonite.</li>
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
        "cluster_id": "geo1_soil_classification_uscs_iscs",
        "question": "Describe ISCS in detail.",
        "solution": r"""<div class="sol-heading">Indian Standard Soil Classification System (IS 1498 : 1970):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Coarse-Grained Soils (&gt;50% retained on 75 μm sieve):</strong><br>&bull; <strong>Gravels (G)</strong> if &gt;50% of coarse fraction &gt; $4.75\text{ mm}$; <strong>Sands (S)</strong> if &gt;50% &lt; $4.75\text{ mm}$.<br>&bull; Fines &lt;5%: <strong>W</strong> (well-graded: $C_u > 4$ for gravel / $>6$ for sand, $1 \le C_c \le 3$) or <strong>P</strong> (poorly graded).<br>&bull; Fines &gt;12%: <strong>M</strong> (silty) or <strong>C</strong> (clayey) from Plasticity Chart. Fines 5–12%: dual symbols (e.g., SW-SC).</li>
  <li><span class="sol-item-num">2.</span> <strong>Fine-Grained Soils (&ge;50% passing 75 μm sieve):</strong> Classified on Casagrande's Plasticity Chart into 3 compressibility sub-zones:<br>&bull; <strong>Low (L):</strong> $w_L < 35\%$ (CL, ML, OL)<br>&bull; <strong>Intermediate (I):</strong> $35\% \le w_L \le 50\%$ (CI, MI, OI)<br>&bull; <strong>High (H):</strong> $w_L > 50\%$ (CH, MH, OH)</li>
  <li><span class="sol-item-num">3.</span> <strong>Peat &amp; Highly Organic Soils (Pt):</strong> Identified by fibrous texture, dark colour, and organic odour.</li>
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
        "cluster_id": "geo1_soil_classification_uscs_iscs",
        "question": "Following are the observations of gradation & consistency tests performed on a soil: (i) +75μ fraction = 66%, (ii) 4.75 mm fraction = 35%, (iii) Liquid Limit = 28% & (iv) Plastic Limit = 15%. Classify the soil as per USCS.",
        "solution": r"""<div class="sol-heading">USCS Classification Steps:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Soil Fractions:</strong> Retained on $75\,\mu\text{m} = 66\% > 50\% \implies$ <strong>Coarse-Grained Soil</strong>; Fines $= 100 - 66 = 34\% > 12\%$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Gravel vs Sand:</strong> Gravel ($+4.75\text{ mm}$) $= 35\%$, Sand $= 66 - 35 = 31\%$. Since Gravel ($35\%$) &gt; Sand ($31\%$), major group is <strong>Gravel (G)</strong>.</li>
  <li><span class="sol-item-num">3.</span> <strong>Plasticity Check:</strong> $I_p = 28 - 15 = 13\%$; $I_{p,\text{A-line}} = 0.73(28 - 20) = 5.84\%$. Since $I_p (13\%) > I_{p,\text{A-line}} (5.84\%)$ and $I_p > 7\%$, fines are clayey (<strong>C</strong>).</li>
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
        "cluster_id": "geo1_consistency_limits_indices",
        "question": "The liquid limit & plastic limit of a soil are respectively 45% and 28%. The percentage volume change from liquid limit to dry state is 40% of the dry volume while the percentage volume change from plastic limit to dry state is 18% of the dry volume. Determine the shrinkage limit and shrinkage ratio.",
        "solution": r"""<div class="sol-heading">1. Linear Volumetric Shrinkage Relation:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Equation:</strong> Above the shrinkage limit ($w_S$), volumetric shrinkage relative to dry volume $V_d$ varies linearly with water content:<br>$$VS(\%) = \frac{V - V_d}{V_d} \times 100 = SR \cdot (w - w_S)$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Form Two Equations:</strong><br>&bull; At $w_L = 45\%$: $40 = SR(45 - w_S)$ --- (i)<br>&bull; At $w_P = 28\%$: $18 = SR(28 - w_S)$ --- (ii)</li>
</ul>
<div class="sol-heading">2. Solve for $w_S$ and $SR$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Divide (i) by (ii):</strong><br>$$\frac{40}{18} = \frac{45 - w_S}{28 - w_S} \implies 40(28 - w_S) = 18(45 - w_S) \implies 1120 - 40 w_S = 810 - 18 w_S \implies 22 w_S = 310 \implies w_S = \mathbf{14.09\%}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Shrinkage Ratio ($SR$):</strong> Substitute $w_S = 14.09\%$ into (i):<br>$$SR = \frac{40}{45 - 14.09} = \mathbf{1.294}$$</li>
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
        "cluster_id": "geo1_three_phase_relationships",
        "question": "Derive a relationship between dry density, percentage air void, specific gravity & water content.",
        "solution": r"""<div class="sol-heading">Derivation of $\rho_d$ in terms of $n_a, G_s, w$:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Volume Decomposition:</strong> Total volume $V = V_a + V_w + V_s$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Divide Throughout by $V$:</strong><br>$$1 = \frac{V_a}{V} + \frac{V_w}{V} + \frac{V_s}{V}$$<br>Substitute $n_a = \frac{V_a}{V}$, $V_w = \frac{M_w}{\rho_w} = \frac{w M_s}{\rho_w}$, and $V_s = \frac{M_s}{G_s \rho_w}$:<br>$$1 - n_a = \frac{w M_s}{V \rho_w} + \frac{M_s}{V G_s \rho_w} = \frac{\rho_d}{\rho_w}\left(w + \frac{1}{G_s}\right) = \frac{\rho_d}{G_s \rho_w}(1 + w G_s)$$</li>
  <li class="sol-item-final"><span class="sol-item-num">3.</span> <strong>Final Expression:</strong><br>$$\rho_d = \frac{(1 - n_a) \, G_s \, \rho_w}{1 + w \, G_s} \quad \left(\text{and } \gamma_d = \frac{(1 - n_a) G_s \gamma_w}{1 + w G_s}\right)$$<span class="sol-badge-safe">Relationship Derived</span></li>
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
        "cluster_id": "geo1_stokes_law_sedimentation",
        "question": "Discuss Stoke's law. How it is useful in sedimentation analysis?",
        "solution": r"""<div class="sol-heading">1. Statement of Stokes' Law:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Terminal Velocity Equation:</strong> A spherical particle of diameter $D$ and unit weight $\gamma_s$ falling freely in an infinite liquid of unit weight $\gamma_w$ and dynamic viscosity $\mu$ attains terminal velocity $v$:<br>$$v = \frac{\gamma_s - \gamma_w}{18 \mu} D^2 = \frac{(G_s - 1)\gamma_w}{18 \mu} D^2$$</li>
</ul>
<div class="sol-heading">2. Use in Sedimentation Analysis (Pipette &amp; Hydrometer Methods):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Particle Size Determination:</strong> Sieve analysis cannot separate particles finer than $75\,\mu\text{m}$. By measuring settling time $t$ through effective depth $H_e$ ($v = H_e / t$), maximum particle diameter remaining in suspension is computed directly:<br>$$D = \sqrt{\frac{18 \mu H_e}{(G_s - 1)\gamma_w t}}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Silt vs Clay Fractionation:</strong> Measuring suspension density via pipette or hydrometer at chosen intervals gives percentage finer $N$ vs $D$ down to $0.002\text{ mm}$.</li>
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
        "cluster_id": "geo1_consistency_limits_indices",
        "question": "Define liquidity index, consistency index, toughness index and flow index.",
        "solution": r"""<div class="sol-heading">Soil Consistency &amp; Atterberg Indices:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Liquidity Index ($I_L$):</strong> $I_L = \frac{w - w_P}{I_p}$. Indicates closeness of natural water content $w$ to the liquid limit ($I_L = 0$ at $w_P$, $I_L = 1$ at $w_L$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Consistency Index ($I_C$):</strong> $I_C = \frac{w_L - w}{I_p} = 1 - I_L$. Measures relative consistency/stiffness of cohesive soil in its natural state.</li>
  <li><span class="sol-item-num">3.</span> <strong>Flow Index ($I_f$):</strong> Slope of the flow curve ($w$ vs $\log_{10} N$) in the Casagrande liquid limit test: $I_f = \frac{w_1 - w_2}{\log_{10}(N_2 / N_1)}$; indicates rate of shear strength loss with water content.</li>
  <li><span class="sol-item-num">4.</span> <strong>Toughness Index ($I_t$):</strong> $I_t = \frac{I_p}{I_f}$ (typically $0 - 3$). Measures shear strength of soil at its plastic limit.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Water / Moisture Content ($w$)</strong> — affects unit weight, consistency, and compaction.</li>
  <li><span class="sol-item-num">2.</span> <strong>Specific Gravity of Solids ($G_s$)</strong> — essential for phase relationships and hydrometer calculations.</li>
  <li><span class="sol-item-num">3.</span> <strong>Particle Size Distribution (Gradation: $C_u, C_c$)</strong> — governs coarse-grained classification.</li>
  <li><span class="sol-item-num">4.</span> <strong>Consistency / Atterberg Limits ($w_L, w_P, w_S$)</strong> — governs fine-grained classification and compressibility.</li>
  <li><span class="sol-item-num">5.</span> <strong>In-Situ Unit Weight / Relative Density ($I_D$)</strong> — controls compactness and shear resistance of cohesionless soils.</li>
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "Describe the variable head method of determining the coefficient of permeability. Draw the neat sketch of the apparatus.",
        "solution": SVG_FALLING_HEAD + r"""<div class="sol-heading">Variable (Falling) Head Permeability Method (Fine-Grained Soils):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Test Principle:</strong> Used for low-permeability soils (silts and clays) where discharge is too small for accurate volumetric collection in a constant head test.</li>
  <li><span class="sol-item-num">2.</span> <strong>Procedure:</strong> Saturate sample of cross-sectional area $A$ and length $L$ inside a permeameter; fill standpipe of area $a$ with water, record initial head $h_1$ at $t=0$ and final head $h_2$ after elapsed time $t$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Governing Equation:</strong><br>$$k = \frac{2.303 \, a L}{A t} \log_{10}\left(\frac{h_1}{h_2}\right)$$</li>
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
        "cluster_id": "geo1_effective_stress_quicksand_profile",
        "question": "Differentiate between total stress, effective stress and neutral stress. What do you understand by quick sand phenomena?",
        "solution": r"""<div class="sol-heading">1. Total, Effective &amp; Neutral Stress:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Total Stress ($\sigma$):</strong> Gross vertical pressure carried jointly by soil skeleton and pore water ($\sigma = \sum \gamma_i z_i$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Neutral Stress / Pore Water Pressure ($u$):</strong> Hydrostatic pressure in pore water ($u = \gamma_w h_w$); acts isotropically and carries zero shear stress.</li>
  <li><span class="sol-item-num">3.</span> <strong>Effective Stress ($\sigma'$):</strong> Net intergranular contact stress ($\sigma' = \sigma - u$) controlling shear strength, compressibility, and stability.</li>
</ul>
<div class="sol-heading">2. Quick Sand Phenomenon:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Loss of shear strength in fine cohesionless sand/silt when upward seepage pressure ($j = i \gamma_w$) balances the submerged unit weight ($\gamma'$), making effective stress $\sigma' = 0$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Critical Gradient:</strong> $i_c = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e} \approx 1.0$.</li>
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
        "cluster_id": "geo1_permeability_falling_constant_head",
        "question": "What is Darcy law? What do you understand by seepage pressure? What is its importance?",
        "solution": r"""<div class="sol-heading">1. Darcy's Law:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Statement:</strong> For laminar flow in saturated soils, discharge velocity $v$ is proportional to hydraulic gradient $i$: $v = k \cdot i$ and $q = k \cdot i \cdot A$.</li>
</ul>
<div class="sol-heading">2. Seepage Pressure &amp; Its Engineering Importance:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Seepage Pressure ($p_s$):</strong> Drag force exerted by percolating water on soil grains due to viscous friction, equal to $p_s = h \gamma_w$ (or seepage force per unit volume $j = i \gamma_w$ acting in the direction of flow).</li>
  <li><span class="sol-item-num">2.</span> <strong>Importance:</strong><br>&bull; <strong>Downward seepage</strong> adds $j$ to $\gamma'$, increasing effective stress and soil stability.<br>&bull; <strong>Upward seepage</strong> subtracts $j$ from $\gamma'$, reducing effective stress and causing <strong>boiling / piping / quick sand</strong> under dams and sheet piles when $i \ge i_c$.</li>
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
        "cluster_id": "geo1_effective_stress_quicksand_profile",
        "question": "The subsoil profile of a particular site shows the presence of sandy soil up to 4.0 m below ground (having G = 2.66 & e = 0.65) and from 4.0 m to 8.0 m clayey soil (having γ_sat = 19.6 kN/m³). The water table lies at 1.0 m below ground. Determine the total, neutral and effective stresses at 1.50 m, 3.50 m and 5.50 m below the ground.",
        "solution": r"""<div class="sol-heading">1. Layer Unit Weights ($\gamma_w = 9.81\text{ kN/m}^3$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Dry Sand ($0 - 1.0\text{ m}$):</strong> $\gamma_{d,\text{sand}} = \frac{2.66 \times 9.81}{1 + 0.65} = 15.815\text{ kN/m}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Saturated Sand ($1.0 - 4.0\text{ m}$):</strong> $\gamma_{\text{sat,sand}} = \frac{(2.66 + 0.65) \times 9.81}{1.65} = 19.679\text{ kN/m}^3$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Saturated Clay ($4.0 - 8.0\text{ m}$):</strong> $\gamma_{\text{sat,clay}} = 19.60\text{ kN/m}^3$.</li>
</ul>
<div class="sol-heading">2. Stress Computation at Required Depths:</div>
<div class="sol-table-wrap"><table class="sol-table"><thead><tr><th>Depth $z$ (m)</th><th>Total Stress $\sigma$ (kPa)</th><th>Pore Pressure $u$ (kPa)</th><th>Effective Stress $\sigma' = \sigma - u$ (kPa)</th></tr></thead><tbody><tr><td><strong>1.50 m</strong></td><td>$1.0(15.815) + 0.5(19.679) = 25.65$</td><td>$9.81 \times 0.5 = 4.91$</td><td><strong>20.75 kPa</strong></td></tr><tr><td><strong>3.50 m</strong></td><td>$1.0(15.815) + 2.5(19.679) = 65.01$</td><td>$9.81 \times 2.5 = 24.53$</td><td><strong>40.49 kPa</strong></td></tr><tr><td><strong>5.50 m</strong></td><td>$1.0(15.815) + 3.0(19.679) + 1.5(19.60) = 104.25$</td><td>$9.81 \times 4.5 = 44.15$</td><td><strong>60.11 kPa</strong></td></tr></tbody></table></div>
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
        "cluster_id": "geo1_capillary_rise",
        "question": "The capillary rise in a soil A with D₁₀ = 0.075 mm is 75 cm. Determine the capillary rise in another soil B having D₁₀ = 0.25 mm, assuming both soils have same void ratio.",
        "solution": r"""<div class="sol-heading">Capillary Rise Calculation (Hazen's Formula):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Relation:</strong> $h_c = \frac{C}{e D_{10}}$. Since void ratio $e$ and constant $C$ are identical for both soils, $h_{c,A} \cdot D_{10,A} = h_{c,B} \cdot D_{10,B}$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Substitution:</strong><br>$$h_{c,B} = h_{c,A} \left(\frac{D_{10,A}}{D_{10,B}}\right) = 75 \times \left(\frac{0.075}{0.25}\right) = \mathbf{22.50\text{ cm}}$$</li>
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
        "cluster_id": "geo1_terzaghi_consolidation_theory",
        "question": "Discuss various assumptions of Terzaghi's theory of consolidation.",
        "solution": r"""<div class="sol-heading">Assumptions of Terzaghi's 1D Consolidation Theory:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> Soil is homogeneous, isotropic, and $100\%$ saturated with incompressible solids and water.</li>
  <li><span class="sol-item-num">2.</span> Compression and drainage occur solely in the vertical (1D) direction.</li>
  <li><span class="sol-item-num">3.</span> Darcy's law is valid throughout consolidation, with constant $k$ and $m_v$ during a load increment.</li>
  <li><span class="sol-item-num">4.</span> Excess pore water pressure causes consolidation independently of secondary creep.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Drainage Paths ($d$):</strong> $d_{\text{lab}} = \frac{20}{2} = 10\text{ mm}$ (double drainage); $d_{\text{field}} = 6.0\text{ m} = 6000\text{ mm}$ (single drainage).</li>
  <li><span class="sol-item-num">2.</span> <strong>Time Scaling ($T_{90}$ and $C_v$ identical):</strong><br>$$t_{\text{field}} = t_{\text{lab}} \left(\frac{d_{\text{field}}}{d_{\text{lab}}}\right)^2 = 5.5 \times \left(\frac{6000}{10}\right)^2 = 1.98 \times 10^6\text{ min} = 1375\text{ days} = \mathbf{3.77\text{ years}}$$</li>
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
        "bl": "BL2",
        "pi": "1.3.1",
        "topic": "Casagrande Logarithm of Time Fitting Method",
        "cluster_id": "geo1_casagrande_log_time_fitting",
        "question": "Discuss Casagrande Logarithmic of time fitting method.",
        "solution": r"""<div class="sol-heading">Casagrande Log-Time Fitting Procedure:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Plot Curve:</strong> Plot compression dial reading vs $\log_{10} t$ for a given load increment.</li>
  <li><span class="sol-item-num">2.</span> <strong>Find $R_0$ ($U=0\%$):</strong> Using two points $t_1$ and $t_2 = 4t_1$ on the initial parabola, step up by $(R_2 - R_1)$ above $R_1$ to get $R_0$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Find $R_{100}$ ($U=100\%$):</strong> Intersect the primary straight-line tangent and the secondary compression straight tail to obtain $R_{100}$.</li>
  <li><span class="sol-item-num">4.</span> <strong>Compute $C_v$:</strong> Locate $R_{50} = \frac{R_0 + R_{100}}{2}$, read $t_{50}$, and evaluate $C_v = \frac{0.197 \, d^2}{t_{50}}$.</li>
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
        "cluster_id": "geo1_compaction_proctor_zavl",
        "question": "Discuss the effect of amount & method of compaction on the compaction parameters.",
        "solution": r"""<div class="sol-heading">Effect of Compaction Effort &amp; Method on OMC and MDD:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Amount of Compaction Energy:</strong> Increasing compactive energy (heavier rammer, greater drop, more blows) expels more air and packs grains closer — <strong>MDD increases</strong> and <strong>OMC decreases</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Method of Compaction:</strong><br>&bull; <em>Kneading / Sheepsfoot roller:</em> Most effective for cohesive clays (breaks clods, disperses structure on wet side of OMC).<br>&bull; <em>Vibratory compaction:</em> Best for cohesionless sands and gravels.<br>&bull; <em>Static / Smooth-wheel compaction:</em> Used for finishing granular road bases.</li>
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
        "cluster_id": "geo1_compaction_proctor_zavl",
        "question": "Define zero air void line and line of optimum. How a zero air void line is drawn?",
        "solution": r"""<div class="sol-heading">1. Zero Air Voids Line (ZAVL) &amp; Line of Optimums:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Zero Air Voids Line (ZAVL):</strong> Theoretical curve showing maximum possible dry density for $100\%$ saturation ($S = 1.0$, $n_a = 0$). No compaction curve can cross to the right of ZAVL.</li>
  <li><span class="sol-item-num">2.</span> <strong>Line of Optimums:</strong> Smooth line connecting the peaks (MDD, OMC) of compaction curves obtained at different compactive efforts; roughly parallel to ZAVL (typically at $S \approx 80-85\%$).</li>
</ul>
<div class="sol-heading">2. Plotting ZAVL:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Governing Formula:</strong> Choose several water contents $w$ (e.g., $10\%, 15\%, 20\%, 25\%$) and compute $\gamma_d$ for $G_s$:<br>$$\gamma_{d,\text{ZAV}} = \frac{G_s \gamma_w}{1 + w G_s}$$</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Cross-Sectional Area ($A$):</strong> $H = 5.0\text{ m}$, top width $= 6.0\text{ m}$, side slopes $1\text{V}:2\text{H}$:<br>$$B_{\text{bottom}} = 6.0 + 2(2 \times 5.0) = 26.0\text{ m} \implies A = \frac{6.0 + 26.0}{2} \times 5.0 = 80\text{ m}^2$$</li>
  <li><span class="sol-item-num">2.</span> <strong>Total Embankment Volume ($L = 2.0\text{ km} = 2000\text{ m}$):</strong> $V_e = 80 \times 2000 = 160,000\text{ m}^3$.</li>
</ul>
<div class="sol-heading">2. Borrow Volume ($V_b$) &amp; Compensation Cost:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Borrow Dry Density:</strong> Assuming $G_s = 2.70$ ($e_b = 0.85$): $\rho_{d,b} = \frac{2.70}{1.85} = 1.4595\text{ g/cm}^3$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Borrow Excavation Volume ($V_b$):</strong><br>$$V_b = 160,000 \times \frac{1.80}{1.4595} = \mathbf{197,333.33\text{ m}^3}$$<br>(Note: With $G_s = 2.65$, $V_b = 201,056.6\text{ m}^3$ and Cost = Rs. 9,04,754.72.)</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">Cost = 197,333.33 × 4.50 = Rs. 8,88,000 (assuming Gs = 2.70)</span></li>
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
        "cluster_id": "geo1_compaction_proctor_zavl",
        "question": "Differentiate between light & heavy compaction (any two difference).",
        "solution": r"""<div class="sol-heading">Key Differences — Light vs Heavy Compaction:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Rammer &amp; Drop:</strong> Light compaction uses a $2.6\text{ kg}$ rammer dropped from $310\text{ mm}$ in <strong>3 layers</strong>; Heavy compaction uses a $4.9\text{ kg}$ rammer dropped from $450\text{ mm}$ in <strong>5 layers</strong>.</li>
  <li><span class="sol-item-num">2.</span> <strong>Compactive Effort &amp; Results:</strong> Heavy compaction imparts $\sim 4.5$ times more energy ($2700$ vs $595\text{ kJ/m}^3$), yielding a <strong>higher MDD</strong> and <strong>lower OMC</strong>.</li>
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
        "cluster_id": "geo1_terzaghi_consolidation_theory",
        "question": "Discuss various types of soils based upon consolidation pressure.",
        "solution": r"""<div class="sol-heading">Classification of Soils by Consolidation Stress History ($OCR = p_c' / \sigma_0'$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Normally Consolidated (NC, $OCR = 1$):</strong> Present effective overburden stress $\sigma_0'$ equals the maximum past pressure $p_c'$ experienced by the soil.</li>
  <li><span class="sol-item-num">2.</span> <strong>Overconsolidated (OC, $OCR > 1$):</strong> Present overburden $\sigma_0' < p_c'$ (due to erosion, glacier melt, or excavation); stiff and less compressible below $p_c'$.</li>
  <li><span class="sol-item-num">3.</span> <strong>Underconsolidated ($OCR < 1$):</strong> Recently deposited soils (e.g., fresh marine/estuarine fills) still consolidating under their own weight ($u > 0$).</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Definition:</strong> Evaluation of the vertical, radial, and shear stress increments ($\Delta\sigma_z, \Delta\sigma_r, \tau_{rz}$) transmitted at depth $z$ and offset $r$ inside a soil mass due to foundation surface loads.</li>
</ul>
<div class="sol-heading">2. Assumptions of Elastic Theory (Boussinesq):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Semi-Infinite Mass:</strong> Bounded on top by a horizontal plane and extending infinitely downward and laterally.</li>
  <li><span class="sol-item-num">2.</span> <strong>Homogeneous &amp; Isotropic:</strong> Identical elastic constants ($E, \nu$) throughout in all directions.</li>
  <li><span class="sol-item-num">3.</span> <strong>Linearly Elastic:</strong> Obeys Hooke's law; deformations are small so the principle of superposition holds.</li>
  <li><span class="sol-item-num">4.</span> <strong>Weightless &amp; Initially Unstressed:</strong> Self-weight is calculated separately; initial residual stresses are zero.</li>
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
  <li><span class="sol-item-num">1.</span> <strong>Chart Structure:</strong> Consists of concentric circles (from Boussinesq's circular load formula) intersected by radial rays dividing the chart into equal-influence area units (e.g., $200$ units, $I_f = 1/200 = 0.005$).</li>
  <li><span class="sol-item-num">2.</span> <strong>Step-by-Step Usage:</strong><br>&bull; Draw the foundation footprint on tracing paper such that the chart's scale bar $AB$ represents the desired depth $z$.<br>&bull; Place the point where $\sigma_z$ is required directly over the chart center.<br>&bull; Count total influence units $N_a$ covered by the plan and compute $\sigma_z = I_f \cdot N_a \cdot q$.</li>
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
        "cluster_id": "geo1_boussinesq_point_line_superposition",
        "question": "A concentrated load of 200 kN acts at the ground surface. Find the intensity of vertical pressure at a depth of 10 m below the ground surface and situated on the axis of the loading. What will be the vertical pressure at a point at a depth of 5 m and at a distance of 2 m from the axis of loading? Use Boussinesq analysis.",
        "solution": r"""<div class="sol-heading">Boussinesq Point Load Analysis ($Q = 200\text{ kN}$):</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>On Load Axis ($z = 10\text{ m}, r = 0$):</strong><br>$$\sigma_z = \frac{3 Q}{2 \pi z^2} = \frac{3 \times 200}{2\pi (10)^2} = \mathbf{0.955\text{ kPa}}$$</li>
  <li><span class="sol-item-num">2.</span> <strong>At Offset ($z = 5\text{ m}, r = 2\text{ m}$):</strong> With $r/z = 0.4$:<br>$$\sigma_z = \frac{3 \times 200}{2\pi (5)^2} \left[\frac{1}{1 + 0.4^2}\right]^{5/2} = 3.8197 \times 0.6901 = \mathbf{2.636\text{ kPa}}$$</li>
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
        "cluster_id": "geo1_circular_rectangular_loaded_area",
        "question": "Derive an expression for the vertical stresses for a uniformly loaded circular area.",
        "solution": r"""<div class="sol-heading">Derivation of Vertical Stress Under Uniformly Loaded Circular Area:</div>
<ul class="sol-list">
  <li><span class="sol-item-num">1.</span> <strong>Elementary Ring Load:</strong> Take a concentric ring of radius $r$ and width $dr$ on a circle of radius $R$ with uniform pressure $q$: $dQ = q \cdot 2\pi r \, dr$.</li>
  <li><span class="sol-item-num">2.</span> <strong>Boussinesq Integral at Depth $z$:</strong><br>$$\sigma_z = \int_0^R \frac{3 (2\pi r \, dr) q}{2\pi z^2} \left[\frac{1}{1 + (r/z)^2}\right]^{5/2} = 3 q z^3 \int_0^R \frac{r \, dr}{(r^2 + z^2)^{5/2}}$$</li>
  <li><span class="sol-item-num">3.</span> <strong>Evaluate with $u = r^2 + z^2$, $du = 2r \, dr$:</strong><br>$$\sigma_z = q z^3 \left[-u^{-3/2}\right]_{z^2}^{R^2 + z^2} = q \left[1 - \frac{1}{\left(1 + (R/z)^2\right)^{3/2}}\right]$$</li>
  <li class="sol-item-final"><span class="sol-ans-tag"><span class="sol-ans-tag-dot"></span>Ans</span> <span class="sol-badge-safe">σz = q [ 1 - (1 + (R/z)²)^(-3/2) ]</span></li>
</ul>""",
    },
]
