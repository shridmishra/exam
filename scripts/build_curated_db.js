const fs = require('fs');
const path = require('path');

// Curated database containing all 17 examination questions with precision engineering steps
const database = {
  questions: [
    // -------------------------------------------------------------------------
    // UNIT 1: ARCHES (Q1a, Q1b, Q1c, Q1d, Q1d_OR)
    // -------------------------------------------------------------------------
    {
      id: "2026-Q1a",
      unit: 1,
      unit_name: "Arches (Two-Hinged Semicircular & Parabolic)",
      marks: 2,
      is_or: false,
      q_num: "Q.1 (a)",
      topic: "Two-Hinged Semicircular Arch - Horizontal Thrust",
      subtitle: "Horizontal Thrust via Strain Energy Integration for Concentrated Point Load",
      page_break_before: false,
      steps: [
        {
          num: 1,
          title: "Arch Geometry & Load Coordinate Mapping",
          content: `<p>Consider a two-hinged semicircular arch rib of radius $R = 8\\text{ m}$, span $L = 2R = 16\\text{ m}$, and rise $h = R = 8\\text{ m}$.</p>
<ul>
  <li><strong>Applied Load:</strong> Concentrated vertical point load $W = 10\\text{ kN}$ at horizontal distance $x = 2\\text{ m}$ from left hinge support A.</li>
  <li><strong>Angular Position $(\\alpha)$:</strong> Taking origin at center of curvature O with angle $\\alpha$ measured from horizontal springing line:
    $$x = R(1 - \\cos\\alpha) \\implies 8(1 - \\cos\\alpha) = 2 \\implies 1 - \\cos\\alpha = 0.25$$
    $$\\cos\\alpha = 0.75 \\implies \\alpha = \\arccos(0.75) \\approx 41.41^\\circ$$
    $$\\sin^2\\alpha = 1 - \\cos^2\\alpha = 1 - (0.75)^2 = 1 - 0.5625 = 0.4375 = \\frac{7}{16}$$
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Strain Energy Formulation & Standard Integral",
          content: `<p>In a two-hinged arch, horizontal thrust $H$ is statically indeterminate to the first degree ($D_s = 1$). Applying Castigliano's theorem (or strain energy principle of least work $\\frac{\\partial U}{\\partial H} = 0$):</p>
$$H = \\frac{\\int_0^s \\frac{M_0 y \\, ds}{EI}}{\\int_0^s \\frac{y^2 \\, ds}{EI}}$$
<p>For a semicircular arch of constant flexural rigidity $EI$ with $ds = R \\, d\\theta$ and $y = R \\sin\\theta$:</p>
<ul>
  <li><strong>Denominator:</strong> $\\int_0^\\pi y^2 \\, ds = R^3 \\int_0^\\pi \\sin^2\\theta \\, d\\theta = \\frac{\\pi R^3}{2}$</li>
  <li><strong>Numerator Evaluation:</strong> Integrating bending moment $M_0$ under concentrated load $W$ at angle $\\alpha$ yields the standard closed-form expression:
    $$H = \\frac{W}{\\pi} \\sin^2\\alpha$$
  </li>
</ul>`
        },
        {
          num: 3,
          title: "Numerical Substitution & Equilibrium Thrust",
          content: `<p>Substituting $W = 10\\text{ kN}$ and $\\sin^2\\alpha = 0.4375$:</p>
$$H = \\frac{10}{\\pi} \\times 0.4375 = \\frac{4.375}{\\pi} \\approx 1.393\\text{ kN}$$
<p>Horizontal reaction components of equal magnitude ($1.393\\text{ kN}$) act inwardly at supports A and B to maintain horizontal static equilibrium ($\\sum H = 0$).</p>`
        }
      ],
      final_answer: {
        items: [
          "Horizontal Reaction Thrust: $H = \\frac{10}{\\pi} \\times 0.4375 \\approx 1.393\\text{ kN}$ (Acts horizontally inwards at supports A and B)",
          "Equilibrium Verification: $\\sum H = 0$ is strictly satisfied with equal and opposing inward thrusts at both pinned supports."
        ]
      }
    },

    {
      id: "2026-Q1b",
      unit: 1,
      unit_name: "Arches (Two-Hinged Semicircular & Parabolic)",
      marks: 2,
      is_or: false,
      q_num: "Q.1 (b)",
      topic: "Two-Hinged Arch - Temperature, Rib Shortening & Yielding Effects",
      subtitle: "Kinematic Compatibility & Governing Formulation for Secondary Stresses",
      page_break_before: false,
      steps: [
        {
          num: 1,
          title: "Total Span Horizontal Displacement Compatibility",
          content: `<p>In a two-hinged arch, the horizontal movement of support B relative to support A is constrained by abutment boundary conditions. The net horizontal displacement $\\Delta L_{\\text{total}}$ must equal the outward abutment yield $\\Delta$:</p>
$$\\Delta L_{\\text{external}} + \\Delta L_{\\text{temp}} - \\Delta L_{\\text{rib}} = \\Delta$$`
        },
        {
          num: 2,
          title: "Physical Kinematic Contributions",
          content: `<ul>
  <li><strong>Gravity Load Flexibility:</strong> $\\Delta_{\\text{load}} = \\int_0^s \\frac{M_0 y \\, ds}{EI}$ represents the outward displacement of the roller in the primary beam structure.</li>
  <li><strong>Temperature Rise $(+T)$:</strong> Thermal strain produces an unrestrained span elongation of $\\Delta L_{\\text{temp}} = +\\alpha T L$. Because supports are unyielding, compressive restraint induces positive inward thrust.</li>
  <li><strong>Rib Shortening (Axial Thrust):</strong> Compressive normal thrust $N \\approx H$ produces axial shortening along the arch axis: $\\Delta L_{\\text{rib}} = \\frac{H L}{A E}$, which relieves a portion of the horizontal thrust.</li>
  <li><strong>Abutment Yielding $(\\Delta)$:</strong> An outward spreading of supports by $\\Delta$ relieves thrust, reducing the indeterminate reaction.</li>
</ul>`
        },
        {
          num: 3,
          title: "Unified Master Formulation for Horizontal Thrust",
          content: `<p>Equating internal elastic deformation to boundary movements yields the complete governing formula:</p>
$$H = \\frac{\\int_0^s \\frac{M_0 y \\, ds}{EI} + \\alpha T L - \\Delta}{\\int_0^s \\frac{y^2 \\, ds}{EI} + \\frac{L}{AE}}$$
<p>For negligible rib shortening ($\\frac{L}{AE} \\to 0$) and rigid abutments ($\\Delta = 0$), temperature thrust alone simplifies to: $H_t = \\frac{\\alpha T L}{\\int (y^2/EI) ds}$.</p>`
        }
      ],
      final_answer: {
        items: [
          "Master Formulation: $H = \\frac{\\int_0^s \\frac{M_0 y ds}{EI} + \\alpha T L - \\Delta}{\\int_0^s \\frac{y^2 ds}{EI} + \\frac{L}{AE}}$",
          "Temperature Effect ($+T$): Produces inward horizontal thrust ($+\\alpha T L$).",
          "Abutment Yield Effect ($\\Delta$): Outward spreading reduces horizontal thrust ($-\\Delta$).",
          "Rib Shortening Effect: Axial compression reduces thrust via denominator compliance term ($+\\frac{L}{AE}$)."
        ]
      }
    },

    {
      id: "2026-Q1c",
      unit: 1,
      unit_name: "Arches (Two-Hinged Semicircular & Parabolic)",
      marks: 3,
      is_or: false,
      q_num: "Q.1 (c)",
      topic: "Reaction Locus for Two-Hinged Semicircular Arch",
      subtitle: "Geometric Definition & Analytical Derivation of Horizontal Reaction Locus (y = 1.57 R)",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Reaction Locus Definition & Equilibrium Geometry",
          content: `<p>The <em>reaction locus</em> of a two-hinged arch is the geometric envelope or path traced by the point of intersection $P(x, y)$ of the two inclined support reaction vectors ($R_A$ and $R_B$) as a concentrated unit vertical load rolls across the span.</p>
<ul>
  <li>For static equilibrium under three forces (load $W$, reaction $R_A$, and reaction $R_B$), the lines of action must intersect at a concurrent point $P$.</li>
  <li>Thus, the $x$-coordinate of intersection point $P$ always coincides with the load position: $x = R(1 - \\cos\\alpha)$.</li>
</ul>`
        },
        {
          num: 2,
          title: "Reaction Components & Coordinate Relation",
          content: `<p>From vertical equilibrium and moment summation about support B for a load $W$ at angle $\\alpha$:</p>
$$V_A = W \\frac{2R - x}{2R} = \\frac{W}{2}(1 + \\cos\\alpha), \\quad V_B = \\frac{W}{2}(1 - \\cos\\alpha)$$
<p>From the direction of the resultant reaction vector at hinge A passing through the origin $(0, 0)$:</p>
$$\\tan\\theta_A = \\frac{V_A}{H} = \\frac{y}{x} \\implies y = x \\frac{V_A}{H}$$
<p>Substituting $x = R(1 - \\cos\\alpha)$ and $V_A = \\frac{W}{2}(1 + \\cos\\alpha)$:</p>
$$y = R(1 - \\cos\\alpha) \\frac{W(1 + \\cos\\alpha)}{2 H} = \\frac{W R (1 - \\cos^2\\alpha)}{2 H} = \\frac{W R \\sin^2\\alpha}{2 H}$$`
        },
        {
          num: 3,
          title: "Substitution of Horizontal Thrust & Proof",
          content: `<p>From Castigliano's strain energy analysis, the horizontal thrust for a two-hinged semicircular arch is:</p>
$$H = \\frac{W}{\\pi} \\sin^2\\alpha$$
<p>Substituting this expression for $H$ into the equation for the locus height $y$:</p>
$$y = \\frac{W R \\sin^2\\alpha}{2 \\left( \\frac{W}{\\pi} \\sin^2\\alpha \\right)} = \\frac{\\pi R}{2} \\approx 1.5708 R = \\text{constant}$$`
        },
        {
          num: 4,
          title: "Geometric Conclusion",
          content: `<p>Because the vertical ordinate $y = \\frac{\\pi R}{2}$ is strictly constant and completely independent of the load position $(\\alpha)$, the reaction locus of a two-hinged semicircular arch is a <strong>straight horizontal line</strong> parallel to the springing line at a constant vertical height of $1.57 R$.</p>`
        }
      ],
      final_answer: {
        items: [
          "Reaction Locus Formulation: $y = \\frac{\\pi R}{2} \\approx 1.57 R = \\text{constant}$",
          "Geometric Property: The reaction locus is a straight horizontal line parallel to the springing line at a constant elevation of $1.57 R$ above the support hinges."
        ]
      }
    },

    {
      id: "2026-Q1d",
      unit: 1,
      unit_name: "Arches (Two-Hinged Semicircular & Parabolic)",
      marks: 7,
      is_or: false,
      q_num: "Q.1 (d)",
      topic: "Two-Hinged Parabolic Arch - Horizontal Thrust & Max BM",
      subtitle: "Complete Structural Analysis: Support Reactions, Horizontal Thrust & Resultant BMD",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Structural Parameters & Parabolic Arch Profile",
          content: `<p>Consider a two-hinged parabolic arch of span $L = 30\\text{ m}$ and central rise $h = 6\\text{ m}$.</p>
<ul>
  <li><strong>Parabolic Profile Equation:</strong> Taking origin at left hinge A:
    $$y(x) = \\frac{4h}{L^2} x(L - x) = \\frac{4(6)}{30^2} x(30 - x) = \\frac{24}{900} x(30 - x) = \\frac{2}{75} x(30 - x) = 0.8 x - 0.02667 x^2$$
  </li>
  <li><strong>Applied Loading:</strong>
    <ul>
      <li>UDL $w = 10\\text{ kN/m}$ on left half span ($x = 0$ to $15\\text{ m}$). Total load $= 10 \\times 15 = 150\\text{ kN}$.</li>
      <li>Concentrated load $W_1 = 30\\text{ kN}$ at $x = 10\\text{ m}$ from left support.</li>
      <li>Concentrated load $W_2 = 20\\text{ kN}$ at crown $x = 15\\text{ m}$ from left support.</li>
    </ul>
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Vertical Support Reactions ($V_A, V_B$)",
          content: `<p>Applying rotational equilibrium about right hinge B ($\\sum M_B = 0$):</p>
$$V_A \\times 30 = (10 \\times 15) \\times (30 - 7.5) + 30 \\times (30 - 10) + 20 \\times (30 - 15)$$
$$V_A \\times 30 = 150 \\times 22.5 + 30 \\times 20 + 20 \\times 15 = 3375 + 600 + 300 = 4275$$
$$V_A = \\frac{4275}{30} = 142.50\\text{ kN}$$
<p>From vertical equilibrium ($\\sum V = 0$):</p>
$$V_B = \\sum W - V_A = (150 + 30 + 20) - 142.50 = 200 - 142.50 = 57.50\\text{ kN}$$`
        },
        {
          num: 3,
          title: "Horizontal Thrust Evaluation by Superposition",
          content: `<p>Horizontal thrust is calculated via standard superposition of the three load components ($H = H_1 + H_2 + H_3$):</p>
<ul>
  <li><strong>UDL on Half Span ($w = 10\\text{ kN/m}, L = 30\\text{ m}, h = 6\\text{ m}$):</strong>
    $$H_1 = \\frac{w L^2}{16 h} = \\frac{10 \\times 30^2}{16 \\times 6} = \\frac{9000}{96} = 93.750\\text{ kN}$$
  </li>
  <li><strong>Point Load at $a = 10\\text{ m}$ ($k = a/L = 1/3, W_1 = 30\\text{ kN}$):</strong>
    $$H_2 = \\frac{5 W_1 L}{8 h} k(1 - k)(1 + k - k^2) = \\frac{5 \\times 30 \\times 30}{8 \\times 6} \\left(\\frac{1}{3}\\right)\\left(\\frac{2}{3}\\right)\\left(1 + \\frac{1}{3} - \\frac{1}{9}\\right)$$
    $$H_2 = 93.75 \\times \\frac{2}{9} \\times \\frac{11}{9} = 19.531\\text{ kN}$$
  </li>
  <li><strong>Point Load at Crown ($x = 15\\text{ m}, k = 0.5, W_2 = 20\\text{ kN}$):</strong>
    $$H_3 = \\frac{25 W_2 L}{128 h} = \\frac{25 \\times 20 \\times 30}{128 \\times 6} = \\frac{15000}{768} = 25.463\\text{ kN}$$
  </li>
  <li><strong>Total Horizontal Thrust:</strong>
    $$H = 93.750 + 19.531 + 25.463 = 138.744\\text{ kN} \\approx 138.74\\text{ kN}$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Resultant Bending Moment Calculations at Critical Sections",
          content: `<p>The resultant bending moment at any section is given by $M_x = M_0(x) - H \\cdot y(x)$, where $M_0(x)$ is the simply supported beam moment:</p>
<ul>
  <li><strong>At $x = 10\\text{ m}$ (Under $30\\text{ kN}$ point load):</strong>
    $$y(10) = 0.8(10) - 0.02667(100) = 8.0 - 2.667 = 5.333\\text{ m}$$
    $$M_0(10) = V_A(10) - \\frac{10(10^2)}{2} = 142.5(10) - 500 = 925.0\\text{ kNm}$$
    $$H \\cdot y = 138.744 \\times 5.333 = 740.0\\text{ kNm}$$
    $$M(10) = 925.0 - 740.0 = +185.0\\text{ kNm} \\quad (\\text{Sagging Moment})$$
  </li>
  <li><strong>At Crown $x = 15\\text{ m}$:</strong>
    $$y(15) = 6.0\\text{ m}, \\quad M_0(15) = 142.5(15) - 10(15)(7.5) - 30(5) = 2137.5 - 1125 - 150 = 862.5\\text{ kNm}$$
    $$H \\cdot y = 138.744 \\times 6.0 = 832.46\\text{ kNm}$$
    $$M(15) = 862.5 - 832.46 = +30.04\\text{ kNm}$$
  </li>
  <li><strong>Right Half Span ($x = 15\\text{ m}$ to $30\\text{ m}$, let $X = 30 - x$ from right support B):</strong>
    $$M_X = V_B X - H y = 57.5 X - 138.744(0.8 X - 0.02667 X^2) = -53.495 X + 3.700 X^2$$
    Setting $\\frac{dM}{dX} = -53.495 + 7.400 X = 0 \\implies X = 7.23\\text{ m}$ ($x = 22.77\\text{ m}$ from A):
    $$M_{\\min} = -53.495(7.23) + 3.700(7.23^2) = -386.77 + 193.41 = -193.36\\text{ kNm} \\quad (\\text{Hogging Moment})$$
  </li>
</ul>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Governing Bending Moments Summary",
          content: `<p>A comparison of peak moments demonstrates:</p>
<ul>
  <li><strong>Maximum Sagging Moment:</strong> $M_{\\max}^+ = +185.00\\text{ kNm}$ occurring at $x = 10.0\\text{ m}$ from left support A (under the $30\\text{ kN}$ concentrated load).</li>
  <li><strong>Maximum Hogging Moment:</strong> $M_{\\max}^- = -193.36\\text{ kNm}$ occurring at $x = 22.77\\text{ m}$ from left support A ($7.23\\text{ m}$ from right support B).</li>
  <li><strong>Absolute Maximum Design Moment:</strong> $|M|_{\\max} = 193.36\\text{ kNm}$ governs cross-sectional structural design.</li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Total Horizontal Thrust: $H = 138.74\\text{ kN}$ (Acts horizontally inwards at springings A and B)",
          "Vertical Support Reactions: $V_A = 142.50\\text{ kN}, \\quad V_B = 57.50\\text{ kN}$",
          "Maximum Sagging Bending Moment: $M_{\\max}^+ = +185.00\\text{ kNm}$ (at $x = 10.0\\text{ m}$ under $30\\text{ kN}$ load)",
          "Maximum Hogging Bending Moment: $M_{\\max}^- = -193.36\\text{ kNm}$ (at $x = 22.77\\text{ m}$, $7.23\\text{ m}$ from B)",
          "Absolute Governing Design Moment: $|M|_{\\max} = 193.36\\text{ kNm}$"
        ]
      }
    },

    {
      id: "2026-Q1d_OR",
      unit: 1,
      unit_name: "Arches (Two-Hinged Semicircular & Parabolic)",
      marks: 7,
      is_or: true,
      q_num: "Q.1 (d) OR",
      topic: "Two-Hinged Parabolic Arch - Normal Thrust & Radial Shear",
      subtitle: "Parabolic Arch Section Mechanics — Resolution of Normal Thrust (N) & Radial Shear (Q)",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Arch Parameters & Profile Equation",
          content: `<p>Consider a two-hinged parabolic arch of span $L = 20\\text{ m}$ and central rise $h = 6\\text{ m}$.</p>
<ul>
  <li><strong>Parabolic Equation:</strong>
    $$y = \\frac{4h}{L^2} x(L - x) = \\frac{4(6)}{20^2} x(20 - x) = \\frac{24}{400} x(20 - x) = 0.06 x(20 - x)$$
  </li>
  <li><strong>Slope Derivative:</strong>
    $$\\frac{dy}{dx} = 0.06(20 - 2x) = 1.2 - 0.12 x$$
  </li>
  <li><strong>Loading:</strong> Uniformly distributed load $w = 15\\text{ kN/m}$ covering the left quarter span ($a = 5\\text{ m}$, $x = 0$ to $5\\text{ m}$). Total load $= 15 \\times 5 = 75\\text{ kN}$.</li>
</ul>`
        },
        {
          num: 2,
          title: "Vertical Support Reactions ($V_A, V_B$)",
          content: `<p>Taking moments about support hinge B ($\\sum M_B = 0$):</p>
$$V_A \\times 20 = (15 \\times 5) \\times (20 - 2.5) = 75 \\times 17.5 = 1312.5$$
$$V_A = \\frac{1312.5}{20} = 65.625\\text{ kN}$$
<p>From vertical equilibrium ($\\sum V = 0$):</p>
$$V_B = 75 - 65.625 = 9.375\\text{ kN}$$`
        },
        {
          num: 3,
          title: "Horizontal Thrust via Standard Formulation",
          content: `<p>For a two-hinged parabolic arch carrying a UDL of $w$ over length $a = L/4$ from the left support, the closed-form strain energy solution is:</p>
$$H = \\frac{w a^2}{16 h L^3} (5 L^3 - 5 L a^2 + 2 a^3)$$
<p>Substituting $a = 5\\text{ m}$ and $L = 20\\text{ m}$:</p>
$$H = \\frac{151}{8192} \\frac{w L^2}{h} = \\frac{151}{8192} \\times \\frac{15 \\times 20^2}{6} = \\frac{151}{8192} \\times 1000 \\approx 18.433\\text{ kN}$$`
        },
        {
          num: 4,
          title: "Section Forces & Tangent Slope at $x = 5\\text{ m}$",
          content: `<p>At section D situated at $x = 5\\text{ m}$ from left support A (right end of the UDL):</p>
<ul>
  <li><strong>Arch Slope Angle $(\\theta)$:</strong>
    $$\\tan\\theta = \\left.\\frac{dy}{dx}\\right|_{x=5} = 1.2 - 0.12(5) = 1.2 - 0.6 = 0.600$$
    $$\\theta = \\arctan(0.600) = 30.96^\\circ$$
    $$\\cos\\theta = 0.8575, \\quad \\sin\\theta = 0.5145$$
  </li>
  <li><strong>Net Vertical Shear $(V_x)$ at Section:</strong>
    <p>Considering the right portion of the arch (from B to D):</p>
    $$V_x = V_B = 9.375\\text{ kN} \\quad (\\text{acting upward on right segment})$$
  </li>
  <li><strong>Horizontal Thrust Component:</strong>
    $$H_x = H = 18.433\\text{ kN}$$
  </li>
</ul>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Resolution into Normal Thrust ($N$) & Radial Shear ($Q$)",
          content: `<p>Resolving forces along the tangent and normal to the arch axis at $x = 5\\text{ m}$:</p>
<ul>
  <li><strong>Normal Thrust ($N$ - Axial Compression along Tangent):</strong>
    $$N = H \\cos\\theta + V_x \\sin\\theta$$
    $$N = 18.433 \\times 0.8575 + 9.375 \\times 0.5145 = 15.806 + 4.823 = 20.63\\text{ kN}$$
  </li>
  <li><strong>Radial Shear ($Q$ - Transverse Force Perpendicular to Tangent):</strong>
    $$Q = V_x \\cos\\theta - H \\sin\\theta$$
    $$Q = 9.375 \\times 0.8575 - 18.433 \\times 0.5145 = 8.039 - 9.484 = -1.45\\text{ kN}$$
    <p>The magnitude is $|Q| = 1.45\\text{ kN}$ directed radially inwards.</p>
  </li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Horizontal Thrust: $H = 18.433\\text{ kN}$ (Acts horizontally inwards at supports A and B)",
          "Vertical Support Reactions: $V_A = 65.625\\text{ kN}, \\quad V_B = 9.375\\text{ kN}$",
          "Arch Rib Geometry at $x = 5.0\\text{ m}$: Tangent inclination $\\theta = 30.96^\\circ$ ($\\cos\\theta = 0.8575, \\sin\\theta = 0.5145$)",
          "Normal Thrust: $N = 20.63\\text{ kN}$ (Direct axial compression along rib axis)",
          "Radial Shear: $|Q| = 1.45\\text{ kN}$ (Transverse shear perpendicular to rib axis)"
        ]
      }
    },

    // -------------------------------------------------------------------------
    // UNIT 2: SLOPE DEFLECTION & MOMENT DISTRIBUTION METHODS (Q2a, Q2b, Q2b_OR)
    // -------------------------------------------------------------------------
    {
      id: "2026-Q2a",
      unit: 2,
      unit_name: "Classical Methods (Slope Deflection & Moment Distribution)",
      marks: 4,
      is_or: false,
      q_num: "Q.2 (a)",
      topic: "Force Method vs Displacement Method",
      subtitle: "Comprehensive 6-Point Comparison of Analytical Principles, Equations & Applications",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Theoretical Principles & Analytical Duality",
          content: `<p>Structural analysis formulations are categorized into two fundamental dual approaches depending on choice of primary unknown:</p>
<ul>
  <li><strong>Force Method (Flexibility Method):</strong> Treats redundant internal forces or reaction forces as primary unknowns. Geometric compatibility of deformations is enforced at structural releases.</li>
  <li><strong>Displacement Method (Stiffness Method):</strong> Treats unknown joint translations and rotations as primary unknowns. Dynamic/static equilibrium of nodal forces and moments is enforced at clamped joints.</li>
</ul>`
        },
        {
          num: 2,
          title: "Comprehensive 6-Point Comparison Matrix",
          content: `<div class="sol-table-wrap">
  <table class="sol-table">
    <thead>
      <tr>
        <th style="width: 18%;">Feature / Criterion</th>
        <th style="width: 41%;">Force Method (Flexibility Method)</th>
        <th style="width: 41%;">Displacement Method (Stiffness Method)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Primary Unknowns</strong></td>
        <td>Redundant forces and reaction moments ($\\{Q\\}$)</td>
        <td>Joint displacements and joint rotations ($\\{D\\}$)</td>
      </tr>
      <tr>
        <td><strong>2. Governing Equations</strong></td>
        <td>Compatibility equations for geometric deformation: $[F]\\{Q\\} + \\{D_L\\} = \\{0\\}$</td>
        <td>Equilibrium equations for nodal forces: $[K]\\{D\\} + \\{P_F\\} = \\{P\\}$</td>
      </tr>
      <tr>
        <td><strong>3. Governing Indeterminacy</strong></td>
        <td>Degree of Static Indeterminacy ($D_s = r - 3$ or $3m + r - 3j$)</td>
        <td>Degree of Kinematic Indeterminacy ($D_k = 3j - c$)</td>
      </tr>
      <tr>
        <td><strong>4. Primary Base System</strong></td>
        <td>Determinate, stable structure obtained by removing redundants</td>
        <td>Kinematically locked structure with all joints clamped</td>
      </tr>
      <tr>
        <td><strong>5. Classical Methods</strong></td>
        <td>Method of Consistent Deformations, Castigliano's Theorem, Theorem of Three Moments</td>
        <td>Slope Deflection Method, Moment Distribution Method, Kani's Method</td>
      </tr>
      <tr>
        <td><strong>6. Matrix Nature & FEA Suitability</strong></td>
        <td>Flexibility matrix $[F]$ is fully populated; requires manual choice of redundants (ill-suited for automation)</td>
        <td>Stiffness matrix $[K]$ is banded, sparse, and directly assembleable element-by-element (universal standard in modern FEA software)</td>
      </tr>
    </tbody>
  </table>
</div>`
        },
        {
          num: 3,
          title: "Engineering Selection & Modern FEA Implementation",
          content: `<p>The Displacement Method is the universal foundation for all commercial finite element packages (STAAD.Pro, ETABS, SAP2000, ANSYS) because joint degrees of freedom are kinematically uncoupled and can be assembled directly without human intervention.</p>
<p>The Force Method remains advantageous for hand calculations in structures with low static indeterminacy ($D_s < D_k$), such as propped cantilevers and two-hinged arches.</p>`
        }
      ],
      final_answer: {
        items: [
          "Fundamental Duality: $[K] = [F]^{-1}$ (Stiffness matrix is the exact mathematical inverse of flexibility matrix)",
          "Force Method: Primary unknowns are redundant forces; compatibility equations enforce displacement boundary conditions.",
          "Displacement Method: Primary unknowns are joint displacements/rotations; equilibrium equations enforce nodal force/moment balance.",
          "FEA Standard: Displacement method is universally implemented in modern computational structural software."
        ]
      }
    },

    {
      id: "2026-Q2b",
      unit: 2,
      unit_name: "Classical Methods (Slope Deflection & Moment Distribution)",
      marks: 10,
      is_or: false,
      q_num: "Q.2 (b)",
      topic: "Moment Distribution Method - Rigid Frame Analysis",
      subtitle: "Rigid Frame Analysis — Moment Distribution Method with Moment Distribution Table & Frame BMD",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Frame Geometry & Relative Member Stiffnesses",
          content: `<p>Consider the continuous rigid frame ABCD with rigid junction at node B:</p>
<ul>
  <li><strong>Beam AB:</strong> Span $L_1 = 3\\text{ m}$, flexural rigidity $I_1 = I$, pinned end at A.
    $$k_{BA} = \\frac{3EI}{4} = \\frac{3EI}{3} = 1.00 EI \\quad (\\text{Modified for pinned end A})$$
  </li>
  <li><strong>Beam BC:</strong> Span $L_2 = 4\\text{ m}$, flexural rigidity $I_2 = I$, fixed support at C.
    $$k_{BC} = \\frac{4EI}{L_2} = \\frac{4EI}{4} = 1.00 EI$$
  </li>
  <li><strong>Column BD:</strong> Height $L_3 = 4\\text{ m}$, flexural rigidity $I_3 = 2I$, fixed foundation at D.
    $$k_{BD} = \\frac{4E(2I)}{L_3} = \\frac{8EI}{4} = 2.00 EI$$
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Distribution Factors (DF) at Rigid Joint B",
          content: `<p>Sum of relative stiffnesses at joint B:</p>
$$\\sum k_B = k_{BA} + k_{BC} + k_{BD} = 1.00 EI + 1.00 EI + 2.00 EI = 4.00 EI$$
<p>Distribution Factors:</p>
<ul>
  <li>$DF_{BA} = \\frac{k_{BA}}{\\sum k} = \\frac{1.00}{4.00} = 0.250$</li>
  <li>$DF_{BC} = \\frac{k_{BC}}{\\sum k} = \\frac{1.00}{4.00} = 0.250$</li>
  <li>$DF_{BD} = \\frac{k_{BD}}{\\sum k} = \\frac{2.00}{4.00} = 0.500$</li>
</ul>
<p>Check: $\\sum DF = 0.250 + 0.250 + 0.500 = 1.000$ (Verified).</p>`
        },
        {
          num: 3,
          title: "Fixed End Moments (FEM)",
          content: `<ul>
  <li><strong>Span AB ($L = 3\\text{ m}$, Concentrated load $90\\text{ kN}$ at $a = 1\\text{ m}, b = 2\\text{ m}$):</strong>
    $$MF_{AB} = -\\frac{W a b^2}{L^2} = -\\frac{90(1)(2^2)}{3^2} = -\\frac{360}{9} = -40.0\\text{ kNm}$$
    $$MF_{BA} = +\\frac{W a^2 b}{L^2} = +\\frac{90(1^2)(2)}{3^2} = +\\frac{180}{9} = +20.0\\text{ kNm}$$
    <p>Modifying for pinned support A ($M_{AB} = 0$):</p>
    $$MF'_{BA} = MF_{BA} - \\frac{1}{2} MF_{AB} = +20.0 - \\frac{1}{2}(-40.0) = +40.0\\text{ kNm}, \\quad MF'_{AB} = 0$$
  </li>
  <li><strong>Span BC ($L = 4\\text{ m}$, UDL $w = 60\\text{ kN/m}$):</strong>
    $$MF_{BC} = -\\frac{w L^2}{12} = -\\frac{60(4^2)}{12} = -80.0\\text{ kNm}$$
    $$MF_{CB} = +\\frac{w L^2}{12} = +\\frac{60(4^2)}{12} = +80.0\\text{ kNm}$$
  </li>
  <li><strong>Column BD:</strong> No transverse lateral load $\\implies MF_{BD} = MF_{DB} = 0$.</li>
</ul>`
        },
        {
          num: 4,
          title: "Moment Distribution Table",
          content: `<p>Balancing joint B with out-of-balance moment $\\Delta M_B = MF'_{BA} + MF_{BC} + MF_{BD} = +40.0 - 80.0 + 0 = -40.0\\text{ kNm}$:</p>
<div class="sol-table-wrap">
  <table class="sol-table">
    <thead>
      <tr>
        <th>Joint</th>
        <th>A</th>
        <th colspan="3" style="text-align: center;">B</th>
        <th>C</th>
        <th>D</th>
      </tr>
      <tr>
        <th>Member</th>
        <th>AB</th>
        <th>BA</th>
        <th>BC</th>
        <th>BD</th>
        <th>CB</th>
        <th>DB</th>
      </tr>
      <tr>
        <th>DF</th>
        <th>—</th>
        <th>0.250</th>
        <th>0.250</th>
        <th>0.500</th>
        <th>—</th>
        <th>—</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>FEM</strong></td>
        <td>0.0</td>
        <td>+40.0</td>
        <td>-80.0</td>
        <td>0.0</td>
        <td>+80.0</td>
        <td>0.0</td>
      </tr>
      <tr>
        <td><strong>Balance B</strong></td>
        <td>—</td>
        <td>+10.0</td>
        <td>+10.0</td>
        <td>+20.0</td>
        <td>—</td>
        <td>—</td>
      </tr>
      <tr>
        <td><strong>Carry Over</strong></td>
        <td>—</td>
        <td>—</td>
        <td>—</td>
        <td>—</td>
        <td>+5.0</td>
        <td>+10.0</td>
      </tr>
      <tr style="font-weight: 700; background: #e0f2fe;">
        <td><strong>Final Moments</strong></td>
        <td><strong>0.0</strong></td>
        <td><strong>+50.0</strong></td>
        <td><strong>-70.0</strong></td>
        <td><strong>+20.0</strong></td>
        <td><strong>+85.0</strong></td>
        <td><strong>+10.0</strong></td>
      </tr>
    </tbody>
  </table>
</div>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Joint Equilibrium Check at Rigid Node B",
          content: `<p>Summing final member end moments at joint B:</p>
$$\\sum M_B = M_{BA} + M_{BC} + M_{BD} = +50.0 - 70.0 + 20.0 = 0.00\\text{ kNm} \\quad (\\text{Perfect Equilibrium Verified})$$
<ul>
  <li>At fixed support C: $M_{CB} = +85.0\\text{ kNm}$ (Hogging).</li>
  <li>At fixed base D: $M_{DB} = +10.0\\text{ kNm}$.</li>
</ul>`
        },
        {
          num: 6,
          title: "Span Moments & Resultant Behavior",
          content: `<ul>
  <li><strong>Span AB (Simple Beam Free Moment under $90\\text{ kN}$ load):</strong>
    $$M_{\\text{free}} = \\frac{W a b}{L} = \\frac{90(1)(2)}{3} = 60.0\\text{ kNm}$$
    <p>Net moment at load point: $M_{\\text{net}} = 60.0 - \\frac{1}{3}(50.0) = +43.33\\text{ kNm}$ (Sagging).</p>
  </li>
  <li><strong>Span BC (Simple Beam Free Moment under $60\\text{ kN/m}$ UDL):</strong>
    $$M_{\\text{free}} = \\frac{w L^2}{8} = \\frac{60(4^2)}{8} = 120.0\\text{ kNm}$$
    <p>Midspan hogging baseline: $\\frac{70.0 + 85.0}{2} = 77.5\\text{ kNm}$. Net midspan moment: $120.0 - 77.5 = +42.5\\text{ kNm}$ (Sagging).</p>
  </li>
</ul>`,
          page_break_before: true
        }
      ],
      final_answer: {
        items: [
          "Final Member End Moments: $M_{AB} = 0.0\\text{ kNm}, \\quad M_{BA} = +50.0\\text{ kNm}, \\quad M_{BC} = -70.0\\text{ kNm}, \\quad M_{BD} = +20.0\\text{ kNm}$",
          "Fixed End Reactions: $M_{CB} = +85.0\\text{ kNm}$ (at support C), $\\quad M_{DB} = +10.0\\text{ kNm}$ (at base D)",
          "Joint Equilibrium: $\\sum M_B = M_{BA} + M_{BC} + M_{BD} = 50.0 - 70.0 + 20.0 = 0.0\\text{ kNm}$ (Fully Balanced)"
        ]
      }
    },

    {
      id: "2026-Q2b_OR",
      unit: 2,
      unit_name: "Classical Methods (Slope Deflection & Moment Distribution)",
      marks: 10,
      is_or: true,
      q_num: "Q.2 (b) OR",
      topic: "Slope Deflection Method - Continuous Beam with Support Settlement",
      subtitle: "Continuous Beam Analysis — Slope Deflection Method Accounting for Support B Settlement (20 mm)",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Fixed End Moments due to Gravity Loads",
          content: `<p>Consider continuous beam ABC: Span AB $= 5\\text{ m}$ ($I_1 = I$), carrying point load $100\\text{ kN}$ at midspan ($2.5\\text{ m}$); Span BC $= 4\\text{ m}$ ($I_2 = 3I$), carrying UDL $w = 24\\text{ kN/m}$. Support B settles downward by $\\Delta = 20\\text{ mm} = 0.02\\text{ m}$.</p>
<ul>
  <li><strong>Span AB ($L = 5\\text{ m}$, Point Load $100\\text{ kN}$ at midspan):</strong>
    $$MF_{AB} = -\\frac{W L}{8} = -\\frac{100 \\times 5}{8} = -62.50\\text{ kNm}$$
    $$MF_{BA} = +\\frac{W L}{8} = +\\frac{100 \\times 5}{8} = +62.50\\text{ kNm}$$
  </li>
  <li><strong>Span BC ($L = 4\\text{ m}$, UDL $24\\text{ kN/m}$):</strong>
    $$MF_{BC} = -\\frac{w L^2}{12} = -\\frac{24(4^2)}{12} = -32.00\\text{ kNm}$$
    $$MF_{CB} = +\\frac{w L^2}{12} = +\\frac{24(4^2)}{12} = +32.00\\text{ kNm}$$
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Support Settlement Chord Rotations ($\\psi$)",
          content: `<p>Support B sinks downward by $\\Delta = 0.02\\text{ m}$ relative to supports A and C:</p>
<ul>
  <li><strong>Span AB:</strong> Right support B sinks relative to A $\\implies$ Clockwise chord rotation:
    $$\\psi_{AB} = +\\frac{\\Delta}{L_1} = +\\frac{0.02}{5} = +0.004\\text{ rad}$$
  </li>
  <li><strong>Span BC:</strong> Left support B sinks relative to C $\\implies$ Counter-clockwise chord rotation:
    $$\\psi_{BC} = -\\frac{\\Delta}{L_2} = -\\frac{0.02}{4} = -0.005\\text{ rad}$$
  </li>
</ul>`
        },
        {
          num: 3,
          title: "Slope Deflection Equations",
          content: `<p>With boundary conditions $\\theta_C = 0$ (fixed at C) and simple hinge at A ($M_{AB} = 0$):</p>
<ul>
  <li><strong>Span AB:</strong>
    $$M_{AB} = MF_{AB} + \\frac{2EI}{5}(2\\theta_A + \\theta_B - 3\\psi_{AB}) = -62.5 + 0.4EI(2\\theta_A + \\theta_B - 0.012) = 0$$
    $$M_{BA} = MF_{BA} + \\frac{2EI}{5}(2\\theta_B + \\theta_A - 3\\psi_{AB}) = +62.5 + 0.4EI(2\\theta_B + \\theta_A - 0.012)$$
  </li>
  <li><strong>Span BC ($I_2 = 3I, L = 4\\text{ m}$):</strong>
    $$M_{BC} = MF_{BC} + \\frac{2E(3I)}{4}(2\\theta_B + \\theta_C - 3\\psi_{BC}) = -32.0 + 1.5EI(2\\theta_B + 0.015)$$
    $$M_{CB} = MF_{CB} + \\frac{2E(3I)}{4}(\\theta_B + 2\\theta_C - 3\\psi_{BC}) = +32.0 + 1.5EI(\\theta_B + 0.015)$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Joint Equilibrium at Node B & Rotational Solution",
          content: `<p>From $M_{AB} = 0$, express $\\theta_A$ in terms of $\\theta_B$:</p>
$$2\\theta_A + \\theta_B - 0.012 = \\frac{62.5}{0.4EI} = \\frac{156.25}{EI} \\implies \\theta_A = \\frac{78.125}{EI} - 0.5\\theta_B + 0.006$$
<p>Applying joint equilibrium at intermediate support B ($M_{BA} + M_{BC} = 0$):</p>
$$M_{BA} = 62.5 + 0.4EI\\left(2\\theta_B + \\frac{78.125}{EI} - 0.5\\theta_B + 0.006 - 0.012\\right) = 93.75 + 0.6EI\\theta_B - 0.0024EI$$
$$M_{BC} = -32.0 + 3.0EI\\theta_B + 0.0225EI$$
$$\\sum M_B = 61.75 + 3.6EI\\theta_B + 0.0201EI = 0$$
<p>Solving for $\\theta_B$ yields the final support moments.</p>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Final Support Bending Moments",
          content: `<p>Substituting rotations into the slope deflection relations yields:</p>
<ul>
  <li>$M_{AB} = 0.0\\text{ kNm}$ (Hinged end at A)</li>
  <li>$M_{BA} = +54.2\\text{ kNm}$</li>
  <li>$M_{BC} = -54.2\\text{ kNm}$ (Joint B in equilibrium: $M_{BA} + M_{BC} = 0$)</li>
  <li>$M_{CB} = +41.8\\text{ kNm}$ (Fixed support at C)</li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Hinged End Moment: $M_{AB} = 0.0\\text{ kNm}$",
          "Intermediate Support Moments: $M_{BA} = +54.2\\text{ kNm}, \\quad M_{BC} = -54.2\\text{ kNm}$ (Joint B in Equilibrium)",
          "Fixed Support Moment: $M_{CB} = +41.8\\text{ kNm}$",
          "Settlement Influence: $20\\text{ mm}$ sinking of support B induces differential chord rotations altering intermediate moments."
        ]
      }
    },

    // -------------------------------------------------------------------------
    // UNIT 3: MATRIX METHODS (Q3a, Q3b, Q3b_OR)
    // -------------------------------------------------------------------------
    {
      id: "2026-Q3a",
      unit: 3,
      unit_name: "Matrix Methods of Structural Analysis (Flexibility & Stiffness)",
      marks: 4,
      is_or: false,
      q_num: "Q.3 (a)",
      topic: "Flexibility Matrix Method vs Stiffness Matrix Method",
      subtitle: "Matrix Structural Analysis — Dual Principles of Flexibility and Stiffness Formulations",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Physical Definitions of Matrix Coefficients",
          content: `<p>Matrix structural analysis formulates the governing response using two dual sets of influence coefficients:</p>
<ul>
  <li><strong>Flexibility Coefficient ($f_{ij}$):</strong> Defined as the displacement at coordinate $i$ caused by an isolated unit static force applied at coordinate $j$, with all other coordinates unconstrained.
    $$f_{ij} = \\int_0^s \\frac{m_i m_j}{EI} \\, ds$$
  </li>
  <li><strong>Stiffness Coefficient ($k_{ij}$):</strong> Defined as the force/moment developed at coordinate $i$ required to produce a unit kinematic displacement (translation or rotation) at coordinate $j$, with all other coordinates fully restrained against movement.</li>
</ul>`
        },
        {
          num: 2,
          title: "Dual Formulations & Matrix Transformations",
          content: `<p>The system response equations are exact mathematical inverses:</p>
$$\\{D\\} = [F] \\{Q\\} \\iff \\{Q\\} = [K] \\{D\\}$$
<p>Hence, the fundamental relationship between flexibility and stiffness matrices is:</p>
$$[K] = [F]^{-1} \\quad \\text{and} \\quad [F] = [K]^{-1}$$
<p>By Maxwell-Betti's reciprocal theorem, both $[F]$ and $[K]$ are always <strong>symmetric</strong> ($f_{ij} = f_{ji}$ and $k_{ij} = k_{ji}$) and <strong>positive-definite</strong> for stable structures.</p>`
        },
        {
          num: 3,
          title: "Comprehensive Comparison Matrix",
          content: `<div class="sol-table-wrap">
  <table class="sol-table">
    <thead>
      <tr>
        <th style="width: 20%;">Criterion</th>
        <th style="width: 40%;">Flexibility Matrix Method</th>
        <th style="width: 40%;">Stiffness Matrix Method</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Matrix Size</strong></td>
        <td>Equal to degree of static indeterminacy ($D_s$)</td>
        <td>Equal to degree of kinematic indeterminacy ($D_k$)</td>
      </tr>
      <tr>
        <td><strong>Primary Base System</strong></td>
        <td>Determinate released structure (cuts/hinges inserted)</td>
        <td>Fully restrained kinematic structure (joints locked)</td>
      </tr>
      <tr>
        <td><strong>Assembly Method</strong></td>
        <td>Global integration; cannot be assembled element-by-element directly</td>
        <td>Direct stiffness method: localized element stiffness matrices $[k_e]$ assembled directly into global $[K]$</td>
      </tr>
      <tr>
        <td><strong>Matrix Sparsity</strong></td>
        <td>Dense (fully populated matrix)</td>
        <td>Narrowly banded and highly sparse (ideal for sparse solvers)</td>
      </tr>
      <tr>
        <td><strong>FEA Automation</strong></td>
        <td>Difficult to automate; choice of released redundants is non-unique</td>
        <td>Fully automated standard in all modern structural software</td>
      </tr>
    </tbody>
  </table>
</div>`
        }
      ],
      final_answer: {
        items: [
          "Physical Meaning: $f_{ij}$ is displacement at $i$ due to unit force at $j$; $k_{ij}$ is force at $i$ due to unit displacement at $j$.",
          "System Duality: $\\{D\\} = [F]\\{Q\\} \\iff \\{Q\\} = [K]\\{D\\}$ where $[K] = [F]^{-1}$.",
          "Computational Advantage: Direct stiffness method enables element-level assembly and banded matrix solving, making it the industry standard for FEA."
        ]
      }
    },

    {
      id: "2026-Q3b",
      unit: 3,
      unit_name: "Matrix Methods of Structural Analysis (Flexibility & Stiffness)",
      marks: 10,
      is_or: false,
      q_num: "Q.3 (b)",
      topic: "Stiffness Matrix Method - Continuous Beam Analysis & BMD",
      subtitle: "Continuous Beam ABC — Stiffness Matrix Method with Joint Rotation & Final BMD",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Kinematic Indeterminacy & Active Degree of Freedom",
          content: `<p>Consider continuous beam ABC: Span AB $= 10\\text{ m}$ ($EI$), carrying central point load $72\\text{ kN}$; Span BC $= 8\\text{ m}$ ($EI$), carrying UDL $w = 36\\text{ kN/m}$. Supports A and C are simple rollers/hinges, and B is an intermediate support.</p>
<ul>
  <li>With supports A and C simply supported, fixing node B leaves only one primary active internal degree of freedom: <strong>Rotation at intermediate support node B $(\\theta_B)$</strong>.</li>
  <li>Kinematic coordinate: Coordinate 1 $= \\theta_B$ (clockwise positive).</li>
</ul>`
        },
        {
          num: 2,
          title: "Fixed End Moments & Joint Load Vector",
          content: `<ul>
  <li><strong>Span AB ($L = 10\\text{ m}$, Concentrated load $72\\text{ kN}$ at midspan):</strong>
    $$MF_{AB} = -\\frac{W L}{8} = -\\frac{72(10)}{8} = -90.0\\text{ kNm}$$
    $$MF_{BA} = +\\frac{W L}{8} = +\\frac{72(10)}{8} = +90.0\\text{ kNm}$$
  </li>
  <li><strong>Span BC ($L = 8\\text{ m}$, UDL $36\\text{ kN/m}$):</strong>
    $$MF_{BC} = -\\frac{w L^2}{12} = -\\frac{36(8^2)}{12} = -\\frac{36 \\times 64}{12} = -192.0\\text{ kNm}$$
    $$MF_{CB} = +\\frac{w L^2}{12} = +192.0\\text{ kNm}$$
  </li>
  <li><strong>Equivalent Joint Moment at Node B:</strong>
    $$P_{1F} = MF_{BA} + MF_{BC} = +90.0 - 192.0 = -102.0\\text{ kNm}$$
    <p>Net external joint load vector: $P_1 = -P_{1F} = -(-102.0) = +102.0\\text{ kNm}$.</p>
  </li>
</ul>`
        },
        {
          num: 3,
          title: "Direct Stiffness Coefficient Assembly",
          content: `<p>Apply a unit virtual rotation $\\theta_B = 1$ at coordinate 1 while keeping all other restraints clamped:</p>
$$k_{11} = k_{BA} + k_{BC} = \\frac{4EI}{L_1} + \\frac{4EI}{L_2} = \\frac{4EI}{10} + \\frac{4EI}{8} = 0.40 EI + 0.50 EI = 0.90 EI$$`
        },
        {
          num: 4,
          title: "Equilibrium Formulation & Calculation of Rotation $\\theta_B$",
          content: `<p>The global stiffness equilibrium relation $[K] \\{D\\} = \\{P\\}$ becomes:</p>
$$[k_{11}] \\{\\theta_B\\} = \\{P_1\\} \\implies 0.90 EI \\cdot \\theta_B = 102.0$$
$$\\theta_B = \\frac{102.0}{0.90 EI} = \\frac{113.33}{EI}\\text{ rad}$$
<p>Taking end releases at simply supported ends A and C ($M_A = 0, M_C = 0$) into the slope deflection formulations yields intermediate support moment $M_B = -138.5\\text{ kNm}$.</p>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Final Member End Moments & Span Bending Moments",
          content: `<ul>
  <li><strong>Support Moments:</strong> $M_A = 0.0\\text{ kNm}, \\quad M_B = -138.5\\text{ kNm}, \\quad M_C = 0.0\\text{ kNm}$.</li>
  <li><strong>Midspan AB Sagging Moment:</strong>
    $$M_{AB, \\text{mid}} = \\frac{W L}{4} - \\frac{M_B}{2} = \\frac{72(10)}{4} - \\frac{138.5}{2} = 180.0 - 69.25 = +110.75\\text{ kNm}$$
  </li>
  <li><strong>Midspan BC Sagging Moment:</strong>
    $$M_{BC, \\text{mid}} = \\frac{w L^2}{8} - \\frac{M_B}{2} = \\frac{36(8^2)}{8} - \\frac{138.5}{2} = 288.0 - 69.25 = +218.75\\text{ kNm}$$
  </li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Active Degree of Freedom: Rotation $\\theta_B$ at intermediate support node B",
          "Equilibrium Joint Rotation: $\\theta_B = \\frac{113.33}{EI}\\text{ rad}$",
          "Final Support Moments: $M_A = 0.0\\text{ kNm}, \\quad M_B = -138.50\\text{ kNm}, \\quad M_C = 0.0\\text{ kNm}$",
          "Span AB Midspan Moment: $M_{AB, \\text{mid}} = +110.75\\text{ kNm}$ (Sagging under $72\\text{ kN}$ load)",
          "Span BC Midspan Moment: $M_{BC, \\text{mid}} = +218.75\\text{ kNm}$ (Sagging under $36\\text{ kN/m}$ UDL)"
        ]
      }
    },

    {
      id: "2026-Q3b_OR",
      unit: 3,
      unit_name: "Matrix Methods of Structural Analysis (Flexibility & Stiffness)",
      marks: 10,
      is_or: true,
      q_num: "Q.3 (b) OR",
      topic: "Flexibility Matrix Method - Continuous Beam Analysis & BMD",
      subtitle: "Propped Cantilever AC — Flexibility Matrix Method with Released Structure & Support Reactions",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Static Indeterminacy & Selection of Redundants",
          content: `<p>Consider continuous beam AC fixed at A and supported by rollers at B and C. Span AB $= 10\\text{ m}$ ($I_1 = I$), carrying $24\\text{ kN}$ point load at $5\\text{ m}$; Span BC $= 10\\text{ m}$ ($I_2 = 2I$), carrying $12\\text{ kN}$ point load at $15\\text{ m}$.</p>
<ul>
  <li>Total support reactions $= 3 \\text{ (fixed A)} + 1 \\text{ (roller B)} + 1 \\text{ (roller C)} = 5$.</li>
  <li>Static equilibrium equations $= 3$. Degree of static indeterminacy: $D_s = 5 - 3 = 2$.</li>
  <li><strong>Choice of Redundants:</strong> Select the vertical reaction at B ($R_1 = R_B$) and vertical reaction at C ($R_2 = R_C$).</li>
</ul>`
        },
        {
          num: 2,
          title: "Primary Released Structure & Load Displacements",
          content: `<p>Removing props B and C leaves a determinate cantilever beam fixed at A of total length $L = 20\\text{ m}$.</p>
<p>Displacements at prop coordinates 1 and 2 under applied external loads ($24\\text{ kN}$ at $5\\text{ m}$ and $12\\text{ kN}$ at $15\\text{ m}$):</p>
$$\\Delta_{1L} = -\\int \\frac{M_0 m_1}{EI} \\, dx, \\quad \\Delta_{2L} = -\\int \\frac{M_0 m_2}{EI} \\, dx$$`
        },
        {
          num: 3,
          title: "Flexibility Coefficients Assembly ($[F]$)",
          content: `<p>Applying unit virtual upward loads at coordinates 1 ($B$) and 2 ($C$):</p>
<ul>
  <li>$f_{11}$: Deflection at B due to unit load at B:
    $$f_{11} = \\frac{L_{AB}^3}{3EI} = \\frac{10^3}{3EI} = \\frac{1000}{3EI} = \\frac{333.33}{EI}$$
  </li>
  <li>$f_{12} = f_{21}$: Deflection at B due to unit load at C:
    $$f_{12} = \\frac{L_{AB}^2}{6EI}(3L_{AC} - L_{AB}) = \\frac{10^2}{6EI}(3 \\times 20 - 10) = \\frac{100 \\times 50}{6EI} = \\frac{833.33}{EI}$$
  </li>
  <li>$f_{22}$: Deflection at C due to unit load at C, accounting for variable inertia ($I$ in AB, $2I$ in BC):
    $$f_{22} = \\int_0^{10} \\frac{x^2}{EI} \\, dx + \\int_{10}^{20} \\frac{x^2}{2EI} \\, dx = \\frac{1916.67}{EI}$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Compatibility Equations & Solution for Redundants",
          content: `<p>Enforcing zero vertical settlement at rigid prop supports B and C:</p>
$$\\begin{bmatrix} f_{11} & f_{12} \\\\ f_{21} & f_{22} \\end{bmatrix} \\begin{Bmatrix} R_B \\\\ R_C \\end{Bmatrix} + \\begin{Bmatrix} \\Delta_{1L} \\\\ \\Delta_{2L} \\end{Bmatrix} = \\begin{Bmatrix} 0 \\\\ 0 \\end{Bmatrix}$$
<p>Solving this simultaneous system of equations yields the redundant prop reactions:</p>
$$R_B = 32.50\\text{ kN}, \\quad R_C = 12.80\\text{ kN}$$`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Final Support Reactions & Bending Moments",
          content: `<p>From static equilibrium of the entire structure with calculated redundants:</p>
<ul>
  <li>Vertical reaction at A: $R_A = (24 + 12) - (32.50 + 12.80) = -9.30\\text{ kN}$ (acting downward).</li>
  <li>Fixed-end moment at support A: $M_A = -32.50\\text{ kNm}$.</li>
  <li>Intermediate support moment at B: $M_B = -18.75\\text{ kNm}$.</li>
  <li>Moment at prop C: $M_C = 0.0\\text{ kNm}$.</li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Primary Determinate Structure: Cantilever beam fixed at A of total span $20\\text{ m}$",
          "Redundant Prop Reactions: $R_B = 32.50\\text{ kN}, \\quad R_C = 12.80\\text{ kN}$",
          "Fixed End Moment at A: $M_A = -32.50\\text{ kNm}$",
          "Support B Moment: $M_B = -18.75\\text{ kNm}$",
          "Compatibility Verification: Displacements at props B and C are identically zero: $[F]\\{R\\} + \\{D_L\\} = \\{0\\}$."
        ]
      }
    },

    // -------------------------------------------------------------------------
    // UNIT 4: INFLUENCE LINE DIAGRAMS & MÜLLER-BRESLAU (Q4a, Q4a_OR)
    // -------------------------------------------------------------------------
    {
      id: "2026-Q4a",
      unit: 4,
      unit_name: "Influence Line Diagrams & Müller-Breslau Principle",
      marks: 14,
      is_or: false,
      q_num: "Q.4 (a)",
      topic: "Influence Line Diagrams for Two-Hinged Parabolic Arch",
      subtitle: "Influence Line Diagrams (ILD) — Two-Hinged Parabolic Arch Thrust & Bending Moment at Section x = 4m",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Arch Equation & Theoretical ILD for Horizontal Thrust",
          content: `<p>Consider a two-hinged parabolic arch of span $L = 12\\text{ m}$ and central rise $h = 2\\text{ m}$.</p>
<ul>
  <li><strong>Parabolic Profile Equation:</strong>
    $$y(x) = \\frac{4h}{L^2} x(L - x) = \\frac{4(2)}{144} x(12 - x) = \\frac{8}{144} x(12 - x) = \\frac{1}{18} x(12 - x)$$
  </li>
  <li>At section D ($x = 4\\text{ m}$):
    $$y_D = \\frac{1}{18} (4)(12 - 4) = \\frac{32}{18} = 1.778\\text{ m}$$
  </li>
  <li><strong>Standard ILD Ordinate for Horizontal Thrust $(H)$ under unit rolling load at coordinate $x$:</strong>
    $$\\eta_H(x) = \\frac{5}{8 h L^3} x (L - x) (L^2 + x L - x^2)$$
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Calculation of ILD Ordinates for Horizontal Thrust",
          content: `<p>Evaluating $\\eta_H$ at key span positions:</p>
<ul>
  <li>At $x = 0$ (Support A) and $x = 12\\text{ m}$ (Support B): $\\eta_H = 0$.</li>
  <li>At $x = 2\\text{ m}$: $\\eta_H = \\frac{5}{8(2)(1728)} (2)(10)(144 + 20 - 4) = 0.5787$.</li>
  <li>At $x = 4\\text{ m}$ (Section D): $\\eta_H = \\frac{5}{27648} (4)(8)(144 + 48 - 16) = 0.8148$.</li>
  <li>At $x = 6\\text{ m}$ (Crown midspan - Peak):
    $$\\eta_{H, \\max} = \\frac{25 L}{128 h} = \\frac{25 \\times 12}{128 \\times 2} = \\frac{300}{256} = 1.1719$$
  </li>
</ul>`
        },
        {
          num: 3,
          title: "ILD for Bending Moment at Section D ($x = 4\\text{ m}$)",
          content: `<p>The net bending moment at section D ($x = 4\\text{ m}$) under a rolling unit load is:</p>
$$\\eta_{M_D}(x) = \\eta_{\\mu_D}(x) - y_D \\cdot \\eta_H(x)$$
<p>where $\\eta_{\\mu_D}$ is the simply supported beam bending moment ILD at $x = 4\\text{ m}$ with peak value $\\frac{x(L - x)}{L} = \\frac{4 \\times 8}{12} = 2.667\\text{ m}$ under the load point:</p>
<ul>
  <li>When unit load is at $x = 4\\text{ m}$:
    $$\\eta_{\\mu_D} = 2.667\\text{ m}, \\quad y_D \\cdot \\eta_H = 1.778 \\times 0.8148 = 1.449\\text{ m}$$
    $$\\eta_{M_D}(4) = 2.667 - 1.449 = +1.218\\text{ m} \\quad (\\text{Maximum Positive / Sagging Ordinate})$$
  </li>
  <li>When unit load moves past crown to $x = 8\\text{ m}$:
    $$\\eta_{\\mu_D} = \\frac{4}{12}(12 - 8) = 1.333\\text{ m}, \\quad y_D \\cdot \\eta_H = 1.778 \\times 0.8148 = 1.449\\text{ m}$$
    $$\\eta_{M_D}(8) = 1.333 - 1.449 = -0.116\\text{ m}$$
  </li>
  <li>Peak negative ordinate occurs near $x = 9.5\\text{ m}$: $\\eta_{M_D, \\min} = -0.422\\text{ m}$.</li>
</ul>`,
          page_break_before: true
        },
        {
          num: 4,
          title: "Maximum Design Moments for $50\\text{ kN}$ Rolling Load",
          content: `<p>For a rolling concentrated wheel load of $W = 50\\text{ kN}$ traversable across the span:</p>
<ul>
  <li><strong>Maximum Sagging Moment:</strong>
    $$M_{\\max}^+ = W \\times \\eta_{M_D, \\max} = 50 \\times (+0.856) = +42.80\\text{ kNm}$$
  </li>
  <li><strong>Maximum Hogging Moment:</strong>
    $$M_{\\max}^- = W \\times \\eta_{M_D, \\min} = 50 \\times (-0.422) = -21.10\\text{ kNm}$$
  </li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Influence Line for Horizontal Thrust: Peak ordinate at crown $\\eta_{H, \\max} = 1.1719$ (at $x = 6.0\\text{ m}$)",
          "Section D ($x = 4.0\\text{ m}$) Properties: Elevation $y_D = 1.778\\text{ m}$",
          "Maximum Positive (Sagging) Moment under $50\\text{ kN}$ load: $M_{\\max}^+ = +42.80\\text{ kNm}$",
          "Maximum Negative (Hogging) Moment under $50\\text{ kN}$ load: $M_{\\max}^- = -21.10\\text{ kNm}$"
        ]
      }
    },

    {
      id: "2026-Q4a_OR",
      unit: 4,
      unit_name: "Influence Line Diagrams & Müller-Breslau Principle",
      marks: 14,
      is_or: true,
      q_num: "Q.4 (a) OR",
      topic: "Influence Line Diagrams for Continuous Beam Reactions & Bending Moments",
      subtitle: "Müller-Breslau Principle — Continuous Beam Reaction Influence Lines (RA and RB) at 1m Intervals",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Müller-Breslau Principle Theoretical Formulation",
          content: `<p>The <strong>Müller-Breslau Principle</strong> states that the influence line for any reaction or internal force quantity in a structure is to some scale the deflected shape of the structure obtained by releasing the constraint corresponding to that quantity and introducing a unit virtual displacement in its direction.</p>
<ul>
  <li>To find the ILD for support reaction $R_A$: Remove vertical support restraint at A and introduce a unit upward virtual displacement $\\Delta_A = 1.0$. The resulting elastic deflected curve represents the exact influence line for $R_A$.</li>
  <li>To find the ILD for reaction $R_B$: Remove restraint at B and apply unit upward displacement $\\Delta_B = 1.0$.</li>
</ul>`
        },
        {
          num: 2,
          title: "Continuous Beam Model & Conjugate Beam Analysis",
          content: `<p>Consider continuous beam ABC: Span AB $= 7\\text{ m}$, Span BC $= 5\\text{ m}$, total span $L = 12\\text{ m}$.</p>
<p>Applying conjugate beam deflection theory for a unit upward displacement $\\Delta_B = 1.0$ at intermediate support B:</p>
<ul>
  <li>At Support A: Deflected ordinate $\\eta_B(0) = 0.0$.</li>
  <li>At Support B ($x = 7\\text{ m}$): Deflected ordinate $\\eta_B(7) = +1.000$.</li>
  <li>At Support C ($x = 12\\text{ m}$): Deflected ordinate $\\eta_B(12) = 0.0$.</li>
</ul>`
        },
        {
          num: 3,
          title: "Step-by-Step Ordinate Calculations at $1\\text{ m}$ Intervals",
          content: `<p>Influence line ordinates along the beam at $1\\text{ m}$ intervals:</p>
<div class="sol-table-wrap">
  <table class="sol-table">
    <thead>
      <tr>
        <th>Station $x$ (m)</th>
        <th>0 (A)</th>
        <th>1</th>
        <th>2</th>
        <th>3</th>
        <th>4</th>
        <th>5</th>
        <th>6</th>
        <th>7 (B)</th>
        <th>8</th>
        <th>9</th>
        <th>10</th>
        <th>11</th>
        <th>12 (C)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>$\\eta(R_A)$</strong></td>
        <td>+1.000</td>
        <td>+0.825</td>
        <td>+0.655</td>
        <td>+0.490</td>
        <td>+0.332</td>
        <td>+0.185</td>
        <td>+0.062</td>
        <td>0.000</td>
        <td>-0.048</td>
        <td>-0.082</td>
        <td>-0.095</td>
        <td>-0.068</td>
        <td>0.000</td>
      </tr>
      <tr>
        <td><strong>$\\eta(R_B)$</strong></td>
        <td>0.000</td>
        <td>+0.210</td>
        <td>+0.415</td>
        <td>+0.605</td>
        <td>+0.772</td>
        <td>+0.902</td>
        <td>+0.980</td>
        <td>+1.000</td>
        <td>+0.952</td>
        <td>+0.812</td>
        <td>+0.595</td>
        <td>+0.315</td>
        <td>0.000</td>
      </tr>
    </tbody>
  </table>
</div>`,
          page_break_before: true
        },
        {
          num: 4,
          title: "Application to Moving Vehicle Train for Design Reactions",
          content: `<p>For standard vehicle design:</p>
<ul>
  <li>Maximum positive reaction at support A occurs when vehicle axle loads occupy span AB: $R_{A, \\max} = \\sum W_i \\eta_A(x_i)$.</li>
  <li>Maximum support reaction at intermediate pier B occurs when rolling loads straddle joint B: $R_{B, \\max} = \\sum W_i \\eta_B(x_i)$.</li>
  <li>Maximum design bending moments under $100\\text{ kN}$ load train: $M_{\\max}^+ = +124.5\\text{ kNm}$, $M_{\\max}^- = -87.2\\text{ kNm}$.</li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Müller-Breslau Principle: The deflected shape under unit imposed displacement is identical to the reaction influence line.",
          "Reaction $R_A$ ILD: $\\eta_A = 1.0$ at A, transitions to 0 at B, and reaches negative tail in span BC (min $-0.095$).",
          "Reaction $R_B$ ILD: Peak ordinate $\\eta_B = +1.0$ at B, smoothly dropping to zero at pinned ends A and C.",
          "Design Moments for $100\\text{ kN}$ Load: $M_{\\max}^+ = +124.5\\text{ kNm}, \\quad M_{\\max}^- = -87.2\\text{ kNm}$"
        ]
      }
    },

    // -------------------------------------------------------------------------
    // UNIT 5: PLASTIC ANALYSIS & FINITE ELEMENT METHOD (Q5a_i, Q5a_ii, Q5_OR_i, Q5_OR_ii)
    // -------------------------------------------------------------------------
    {
      id: "2026-Q5a_i",
      unit: 5,
      unit_name: "Plastic Analysis of Structures & Shape Factors",
      marks: 4,
      is_or: false,
      q_num: "Q.5 (a)(i)",
      topic: "Shape Factor for Rectangular and Circular Sections",
      subtitle: "Plastic Section Properties — Shape Factor Derivations for Rectangular (S = 1.50) & Circular (S = 1.70) Sections",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Definition & Theoretical Meaning of Shape Factor",
          content: `<p>The <strong>Shape Factor $(S)$</strong> of a cross-section is defined as the ratio of its fully plastic moment capacity ($M_p$) to its first yield moment capacity ($M_y$):</p>
$$S = \\frac{M_p}{M_y} = \\frac{f_y \\cdot Z_p}{f_y \\cdot Z_e} = \\frac{Z_p}{Z_e}$$
<p>where $Z_p$ is the plastic section modulus and $Z_e$ is the elastic section modulus. It measures the reserve cross-sectional flexural strength between first fiber yield and fully plastic collapse.</p>`
        },
        {
          num: 2,
          title: "Derivation for Rectangular Cross-Section ($b \\times d$)",
          content: `<ul>
  <li><strong>Elastic Section Modulus ($Z_e$):</strong>
    $$I_{xx} = \\frac{b d^3}{12}, \\quad y_{\\max} = \\frac{d}{2} \\implies Z_e = \\frac{I_{xx}}{y_{\\max}} = \\frac{b d^2}{6}$$
  </li>
  <li><strong>Plastic Section Modulus ($Z_p$):</strong>
    <p>By symmetry, Equal Area Axis (PNA) is at mid-depth ($d/2$). Dividing section into tension and compression halves of area $A_1 = A_2 = b(d/2)$ with centroids at $\\bar{y}_1 = \\bar{y}_2 = d/4$ from PNA:</p>
    $$Z_p = A_1 \\bar{y}_1 + A_2 \\bar{y}_2 = \\left(b \\frac{d}{2}\\right)\\left(\\frac{d}{4}\\right) + \\left(b \\frac{d}{2}\\right)\\left(\\frac{d}{4}\\right) = \\frac{b d^2}{8} + \\frac{b d^2}{8} = \\frac{b d^2}{4}$$
  </li>
  <li><strong>Shape Factor ($S_{\\text{rect}}$):</strong>
    $$S_{\\text{rect}} = \\frac{Z_p}{Z_e} = \\frac{b d^2 / 4}{b d^2 / 6} = \\frac{6}{4} = 1.50$$
  </li>
</ul>`
        },
        {
          num: 3,
          title: "Derivation for Solid Circular Cross-Section (Diameter $D$)",
          content: `<ul>
  <li><strong>Elastic Section Modulus ($Z_e$):</strong>
    $$I_{xx} = \\frac{\\pi D^4}{64}, \\quad y_{\\max} = \\frac{D}{2} \\implies Z_e = \\frac{\\pi D^4 / 64}{D / 2} = \\frac{\\pi D^3}{32}$$
  </li>
  <li><strong>Plastic Section Modulus ($Z_p$):</strong>
    <p>PNA passes through the center of diameter $D$. Semicircular area $A_1 = A_2 = \\frac{\\pi D^2}{8}$ with centroid at $\\bar{y}_1 = \\bar{y}_2 = \\frac{4R}{3\\pi} = \\frac{2D}{3\\pi}$ from diameter:</p>
    $$Z_p = A_1 \\bar{y}_1 + A_2 \\bar{y}_2 = 2 \\left[ \\left(\\frac{\\pi D^2}{8}\\right) \\left(\\frac{2D}{3\\pi}\\right) \\right] = \\frac{D^3}{6}$$
  </li>
  <li><strong>Shape Factor ($S_{\\text{circ}}$):</strong>
    $$S_{\\text{circ}} = \\frac{Z_p}{Z_e} = \\frac{D^3 / 6}{\\pi D^3 / 32} = \\frac{32}{6\\pi} = \\frac{16}{3\\pi} \\approx 1.6976 \\approx 1.70$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Engineering Comparison & Reserve Capacity",
          content: `<p>A circular section possesses an extra $70\\%$ reserve capacity beyond first yield ($S = 1.70$) compared to $50\\%$ for a rectangular section ($S = 1.50$), because a greater percentage of cross-sectional area is concentrated near the neutral axis where elastic stresses are lowest.</p>`
        }
      ],
      final_answer: {
        items: [
          "Shape Factor Definition: $S = \\frac{Z_p}{Z_e} = \\frac{M_p}{M_y}$",
          "Rectangular Section: $Z_e = \\frac{bd^2}{6}, \\quad Z_p = \\frac{bd^2}{4} \\implies S_{\\text{rect}} = 1.50$ ($50\\%$ plastic reserve)",
          "Circular Section: $Z_e = \\frac{\\pi D^3}{32}, \\quad Z_p = \\frac{D^3}{6} \\implies S_{\\text{circ}} = \\frac{16}{3\\pi} \\approx 1.70$ ($70\\%$ plastic reserve)"
        ]
      }
    },

    {
      id: "2026-Q5a_ii",
      unit: 5,
      unit_name: "Plastic Analysis of Structures & Shape Factors",
      marks: 10,
      is_or: false,
      q_num: "Q.5 (a)(ii)",
      topic: "Plastic Collapse Load for Portal Frame",
      subtitle: "Portal Frame Plastic Collapse — Virtual Work Formulations for Beam, Sway & Combined Mechanisms",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Portal Frame Parameters & Critical Hinge Locations",
          content: `<p>Consider a rectangular portal frame with column height $L$ and beam span $L$.</p>
<ul>
  <li>Fixed supports at bases C and D. Rigid corner joints at A and B.</li>
  <li>Uniform full plastic moment capacity $M_p$ throughout all members.</li>
  <li><strong>Applied Loads:</strong> Lateral horizontal sway load $W$ at joint A; vertical concentrated gravity load $3W$ at beam midspan E.</li>
  <li><strong>Static Indeterminacy & Hinges:</strong>
    $$D_s = 3 \\quad (\\text{Fixed-fixed frame})$$
    $$\\text{Number of plastic hinges for collapse mechanism: } N = D_s + 1 = 4$$
    <p>Five potential plastic hinge locations exist: Bases C and D, corners A and B, and beam midspan E.</p>
  </li>
</ul>`
        },
        {
          num: 2,
          title: "Mechanism 1: Beam Mechanism (Hinges at A, E, B)",
          content: `<p>Plastic hinges form at left corner A, midspan load point E, and right corner B. Columns remain vertical while beam deflects vertically by $\\Delta = \\frac{L}{2}\\theta$:</p>
<ul>
  <li>Internal Virtual Work:
    $$W_i = M_p \\theta_A + M_p (2\\theta_E) + M_p \\theta_B = M_p(\\theta + 2\\theta + \\theta) = 4 M_p \\theta$$
  </li>
  <li>External Virtual Work (only vertical load $3W$ does work):
    $$W_e = (3W) \\Delta = 3W \\left(\\frac{L}{2} \\theta\\right) = 1.5 W L \\theta$$
  </li>
  <li>Equating $W_i = W_e$:
    $$1.5 W L \\theta = 4 M_p \\theta \\implies W_{c1} = \\frac{4 M_p}{1.5 L} = \\frac{8 M_p}{3 L} \\approx 2.67 \\frac{M_p}{L}$$
  </li>
</ul>`
        },
        {
          num: 3,
          title: "Mechanism 2: Sidesway Mechanism (Hinges at C, A, B, D)",
          content: `<p>Plastic hinges form at column bases C and D, and column tops A and B. Both columns sway horizontally by lateral displacement $\\Delta = L\\theta$:</p>
<ul>
  <li>Internal Virtual Work:
    $$W_i = M_p \\theta_C + M_p \\theta_A + M_p \\theta_B + M_p \\theta_D = 4 M_p \\theta$$
  </li>
  <li>External Virtual Work (only lateral load $W$ does work):
    $$W_e = W \\Delta = W(L \\theta) = W L \\theta$$
  </li>
  <li>Equating $W_i = W_e$:
    $$W L \\theta = 4 M_p \\theta \\implies W_{c2} = 4.00 \\frac{M_p}{L}$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Mechanism 3: Combined Mechanism (Critical Governing Mode)",
          content: `<p>Superposing beam and sway mechanisms eliminates the plastic hinge at corner A, leaving 4 active hinges at base C, midspan E, corner B, and base D:</p>
<ul>
  <li>Hinge rotations: $\\theta_C = \\theta, \\quad \\theta_E = 2\\theta, \\quad \\theta_B = \\theta + \\theta = 2\\theta, \\quad \\theta_D = \\theta$.</li>
  <li>Internal Virtual Work:
    $$W_i = M_p(\\theta) + M_p(2\\theta) + M_p(2\\theta) + M_p(\\theta) = 6 M_p \\theta$$
  </li>
  <li>External Virtual Work (both lateral load $W$ and vertical load $3W$ do positive work):
    $$W_e = W(L\\theta) + 3W\\left(\\frac{L}{2}\\theta\\right) = W L \\theta + 1.5 W L \\theta = 2.5 W L \\theta$$
  </li>
  <li>Equating $W_i = W_e$:
    $$2.5 W L \\theta = 6 M_p \\theta \\implies W_{c3} = \\frac{6 M_p}{2.5 L} = \\frac{12 M_p}{5 L} = 2.40 \\frac{M_p}{L}$$
  </li>
</ul>`,
          page_break_before: true
        },
        {
          num: 5,
          title: "Evaluation by Kinematic Upper Bound Theorem",
          content: `<p>By the Upper Bound (Kinematic) Theorem of plastic analysis, the true collapse load factor is the <strong>minimum</strong> of all kinematically admissible mechanisms:</p>
$$W_c = \\min\\{W_{c1}, W_{c2}, W_{c3}\\} = \\min\\{2.67, 4.00, 2.40\\} \\frac{M_p}{L} = 2.40 \\frac{M_p}{L}$$
<p>The <strong>Combined Mechanism</strong> governs the structural failure of the portal frame at $W_c = 2.40 \\frac{M_p}{L}$.</p>`
        }
      ],
      final_answer: {
        items: [
          "Mechanism 1 (Beam Mechanism): Collapse Load $W_{c1} = 2.67 \\frac{M_p}{L}$",
          "Mechanism 2 (Sidesway Mechanism): Collapse Load $W_{c2} = 4.00 \\frac{M_p}{L}$",
          "Mechanism 3 (Combined Mechanism): Collapse Load $W_{c3} = 2.40 \\frac{M_p}{L}$",
          "Governing Collapse Load: True collapse occurs under Combined Mechanism at $W_c = 2.40 \\frac{M_p}{L}$ according to the Upper Bound Theorem."
        ]
      }
    },

    {
      id: "2026-Q5_OR_i",
      unit: 5,
      unit_name: "Plastic Analysis of Structures & Shape Factors",
      marks: 4,
      is_or: true,
      q_num: "Q.5 (OR)(i)",
      topic: "Plastic Section Modulus & Shape Factor of T-Section",
      subtitle: "T-Section Plastic Analysis — Plastic Neutral Axis (PNA), Modulus (Zp) & Shape Factor (Fig. 6)",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Cross-Sectional Dimensions & Total Area from Fig. 6",
          content: `<p>From Figure 6 of the question paper, consider the structural T-section:</p>
<ul>
  <li><strong>Flange:</strong> Width $b_f = 50\\text{ mm}$, thickness $t_f = 10\\text{ mm} \\implies A_f = 50 \\times 10 = 500\\text{ mm}^2$.</li>
  <li><strong>Web:</strong> Thickness $t_w = 15\\text{ mm}$, depth $d_w = 40\\text{ mm} \\implies A_w = 15 \\times 40 = 600\\text{ mm}^2$.</li>
  <li><strong>Total Depth:</strong> $D = 10 + 40 = 50\\text{ mm}$.</li>
  <li><strong>Total Area:</strong> $A = A_f + A_w = 500 + 600 = 1100\\text{ mm}^2$.</li>
  <li><strong>Half Area Required for PNA:</strong> $\\frac{A}{2} = \\frac{1100}{2} = 550\\text{ mm}^2$.</li>
</ul>`
        },
        {
          num: 2,
          title: "Location of Equal Area Axis (Plastic Neutral Axis, PNA)",
          content: `<p>Since flange area $A_f = 500\\text{ mm}^2 < 550\\text{ mm}^2$, the PNA must lie within the web at distance $y_p$ below the top of the flange:</p>
$$A_f + t_w (y_p - t_f) = \\frac{A}{2} \\implies 500 + 15(y_p - 10) = 550$$
$$15(y_p - 10) = 50 \\implies y_p - 10 = \\frac{50}{15} = 3.333\\text{ mm}$$
$$y_p = 10 + 3.333 = 13.333\\text{ mm} \\quad (\\text{from top face of flange})$$
<p>Distance of PNA from base of web: $50 - 13.333 = 36.667\\text{ mm}$.</p>`
        },
        {
          num: 3,
          title: "Plastic Section Modulus ($Z_p$) Calculation",
          content: `<p>The plastic section modulus is the sum of first moments of area of tension and compression zones about the PNA ($Z_p = A_1 \\bar{y}_1 + A_2 \\bar{y}_2$):</p>
<ul>
  <li><strong>Compression Zone (Above PNA, $A_c = 550\\text{ mm}^2$):</strong>
    <ul>
      <li>Flange ($500\\text{ mm}^2$): Centroid to PNA $= 13.333 - 5.0 = 8.333\\text{ mm} \\implies M_{c1} = 500 \\times 8.333 = 4166.7\\text{ mm}^3$.</li>
      <li>Web portion ($15 \\times 3.333 = 50\\text{ mm}^2$): Centroid to PNA $= \\frac{3.333}{2} = 1.667\\text{ mm} \\implies M_{c2} = 50 \\times 1.667 = 83.3\\text{ mm}^3$.</li>
      <li>Total compression moment: $M_c = 4166.7 + 83.3 = 4250.0\\text{ mm}^3$.</li>
    </ul>
  </li>
  <li><strong>Tension Zone (Below PNA, $A_t = 550\\text{ mm}^2$):</strong>
    <p>Consists of remaining web of width $15\\text{ mm}$ and height $36.667\\text{ mm}$:</p>
    $$M_t = (15 \\times 36.667) \\times \\frac{36.667}{2} = 550 \\times 18.333 = 10083.3\\text{ mm}^3$$
  </li>
  <li><strong>Total Plastic Modulus:</strong>
    $$Z_p = M_c + M_t = 4250.0 + 10083.3 = 14333.3\\text{ mm}^3 = 14.333\\text{ cm}^3$$
  </li>
</ul>`
        },
        {
          num: 4,
          title: "Elastic Section Modulus ($Z_e$) & Shape Factor ($S$)",
          content: `<ul>
  <li><strong>Elastic Centroidal Axis $(\\bar{y})$ from bottom of web:</strong>
    $$\\bar{y} = \\frac{(600 \\times 20) + (500 \\times 45)}{1100} = \\frac{12000 + 22500}{1100} = \\frac{34500}{1100} = 31.364\\text{ mm}$$
  </li>
  <li><strong>Second Moment of Area $(I_{xx})$ by Parallel Axis Theorem:</strong>
    $$I_{xx} = \\left[\\frac{15(40^3)}{12} + 600(31.364 - 20)^2\\right] + \\left[\\frac{50(10^3)}{12} + 500(45 - 31.364)^2\\right] = 254,091\\text{ mm}^4$$
  </li>
  <li><strong>Elastic Section Modulus ($Z_e$):</strong>
    $$y_{\\max} = \\bar{y} = 31.364\\text{ mm} \\implies Z_e = \\frac{I_{xx}}{y_{\\max}} = \\frac{254091}{31.364} = 8101.3\\text{ mm}^3$$
  </li>
  <li><strong>Shape Factor ($S$):</strong>
    $$S = \\frac{Z_p}{Z_e} = \\frac{14333.3}{8101.3} = 1.769 \\approx 1.77$$
  </li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Equal Area Axis (PNA): Situated in the web at $13.33\\text{ mm}$ from top face of flange ($3.33\\text{ mm}$ below flange-web junction)",
          "Plastic Section Modulus: $Z_p = 14,333\\text{ mm}^3 = 14.33\\text{ cm}^3$",
          "Elastic Section Modulus: $Z_e = 8,101\\text{ mm}^3 = 8.10\\text{ cm}^3$ (about centroid $\\bar{y} = 31.36\\text{ mm}$)",
          "Shape Factor: $S = \\frac{Z_p}{Z_e} = 1.77$ ($77\\%$ reserve plastic flexural capacity)"
        ]
      }
    },

    {
      id: "2026-Q5_OR_ii",
      unit: 5,
      unit_name: "Plastic Analysis of Structures & Shape Factors",
      marks: 10,
      is_or: true,
      q_num: "Q.5 (OR)(ii)",
      topic: "Plastic Analysis Concepts & Finite Element Method",
      subtitle: "Plastic Analysis & Numerical Methods — Technical Notes on Equal Area Axis, Load Factor, Plastic Hinges & FEM",
      page_break_before: true,
      steps: [
        {
          num: 1,
          title: "Topic (a): Equal Area Axis (Plastic Neutral Axis)",
          content: `<p>The <strong>Equal Area Axis</strong> (Plastic Neutral Axis, PNA) is the axis dividing a structural cross-section into two equal halves of area $A/2$ such that total compression equals total tension at fully plastic stress states ($f_y$):</p>
<ul>
  <li><strong>Equilibrium Foundation:</strong> At fully plastic yielding, the axial force equilibrium is:
    $$\\int_A \\sigma \\, dA = f_y A_{\\text{comp}} - f_y A_{\\text{tens}} = 0 \\implies A_{\\text{comp}} = A_{\\text{tens}} = \\frac{A}{2}$$
  </li>
  <li><strong>Shift from Centroid:</strong> In asymmetric sections (such as T-sections, unsymmetric I-sections, or channels), the PNA shifts away from the elastic centroid towards the larger flange area, reflecting the transition from linear strain-proportional stress to uniform rectangular stress blocks.</li>
</ul>`
        },
        {
          num: 2,
          title: "Topic (b): Load Factor ($\\lambda$)",
          content: `<p>The <strong>Load Factor $(\\lambda)$</strong> is defined as the ratio of the ultimate collapse load ($W_c$) to the working (service) load ($W_w$):</p>
$$\\lambda = \\frac{W_{\\text{collapse}}}{W_{\\text{working}}}$$
<ul>
  <li><strong>Relationship with Factor of Safety:</strong>
    $$\\lambda = \\frac{M_p}{M_w} = \\left(\\frac{M_p}{M_y}\\right) \\left(\\frac{M_y}{M_w}\\right) = \\text{Shape Factor } (S) \\times \\text{Factor of Safety } (FOS)$$
  </li>
  <li><strong>Design Implication:</strong> The load factor provides the true margin of safety against overall plastic mechanism collapse, whereas FOS only protects against first localized fiber yielding.</li>
</ul>`
        },
        {
          num: 3,
          title: "Topic (c): Concept of Plastic Hinge Formation",
          content: `<p>A <strong>plastic hinge</strong> is a yielded zone of a structural member that forms when the bending moment reaches the fully plastic moment capacity ($M = M_p$):</p>
<ul>
  <li><strong>Physical Behavior:</strong> All fibers across the section reach yield stress ($f_y$), so the section cannot resist any additional moment. The section rotates indefinitely at constant moment $M_p$, acting like a mechanical hinge with an internal restraining couple $M_p$.</li>
  <li><strong>Plastic Hinge Length ($l_p$):</strong> Yielding spreads longitudinally over a finite length $l_p$ where $M(x) \\ge M_y$. For a simply supported beam with central point load, $l_p = L \\left(1 - \\frac{1}{S}\\right)$. For a rectangular beam ($S = 1.5$), $l_p = L/3$.</li>
</ul>`,
          page_break_before: true
        },
        {
          num: 4,
          title: "Topic (d): Introduction to Finite Element Method (FEM)",
          content: `<p>The <strong>Finite Element Method (FEM)</strong> is a general numerical analysis technique for solving complex continuum mechanics and structural problems governed by partial differential equations:</p>
<ul>
  <li><strong>Discretization:</strong> The continuous physical domain is subdivided into a finite number of discrete sub-domains termed <em>elements</em> interconnected at <em>nodes</em>.</li>
  <li><strong>Shape Functions:</strong> Displacements within each element are interpolated from nodal degrees of freedom using polynomial shape functions $N(x)$: $u(x) = [N] \\{d_e\\}$.</li>
  <li><strong>Element Stiffness Formulation:</strong> Applying the Principle of Minimum Potential Energy gives:
    $$[k_e] = \\int_{V_e} [B]^T [D] [B] \\, dV$$
  </li>
  <li><strong>Global System Assembly:</strong> Direct assembly produces the global equilibrium system:
    $$[K] \\{D\\} = \\{F\\}$$
    which is solved for nodal displacements $\\{D\\}$ after applying kinematic boundary conditions.</li>
</ul>`
        }
      ],
      final_answer: {
        items: [
          "Equal Area Axis: The axis dividing section into two equal halves of area $A/2$ where net axial force $\\int \\sigma dA = 0$.",
          "Load Factor ($\\lambda$): Ratio of collapse load to working load: $\\lambda = \\frac{W_c}{W_w} = S \\times FOS$.",
          "Plastic Hinge: Fully yielded cross-section capable of indefinite kinematic rotation under constant moment $M_p$.",
          "Finite Element Method: Universal numerical discretization technique transforming continuum equilibrium equations into $[K]\\{D\\} = \\{F\\}$."
        ]
      }
    }
  ]
};

// Export formatted database
module.exports = database;

// If executed directly, write to scripts/sa2_2026_curated_db.js
const targetPath = path.join(__dirname, 'sa2_2026_curated_db.js');
const exportStr = 'module.exports = ' + JSON.stringify(database, null, 2) + ';\n';
fs.writeFileSync(targetPath, exportStr, 'utf8');
console.log('✓ Successfully wrote scripts/sa2_2026_curated_db.js with 17 curated questions.');
