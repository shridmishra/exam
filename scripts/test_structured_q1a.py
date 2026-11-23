import sys

def format_q1a():
    return """
    <div class="step-card">
      <div class="step-header">
        <span class="step-num-pill">STEP 1</span>
        <span class="step-heading-text">Arch Geometry & Angular Load Position</span>
      </div>
      <div class="step-content">
        <ul class="step-list">
          <li><strong>Arch Radius:</strong> $R = 8\\text{ m}$. Total horizontal span $L = 2R = 16\\text{ m}$.</li>
          <li><strong>Applied Loading:</strong> Concentrated point load $W = 10\\text{ kN}$ at horizontal distance $x = 2\\text{ m}$ from left support A.</li>
          <li><strong>Angular Coordinate ($\\alpha$):</strong> Horizontal distance from left springing is given by:
            <div class="sol-math-block">$$x = R(1 - \\cos\\alpha) \\implies 8(1 - \\cos\\alpha) = 2 \\implies 1 - \\cos\\alpha = 0.25 \\implies \\cos\\alpha = 0.75$$</div>
          </li>
          <li><strong>Trigonometric Identity:</strong>
            <div class="sol-math-block">$$\\sin^2\\alpha = 1 - \\cos^2\\alpha = 1 - (0.75)^2 = 1 - 0.5625 = 0.4375$$</div>
          </li>
        </ul>
      </div>
    </div>

    <div class="step-card">
      <div class="step-header">
        <span class="step-num-pill">STEP 2</span>
        <span class="step-heading-text">Horizontal Thrust Formulation (Castigliano's Theorem)</span>
      </div>
      <div class="step-content">
        <p>By strain energy minimization $\\frac{\\partial U}{\\partial H} = 0$, the standard closed-form expression for horizontal thrust in a two-hinged semicircular arch under a concentrated load is:</p>
        <div class="sol-math-block formula-highlight">
          $$H = \\frac{2W}{\\pi} \\sin^2\\alpha$$
        </div>
      </div>
    </div>

    <div class="step-card">
      <div class="step-header">
        <span class="step-num-pill">STEP 3</span>
        <span class="step-heading-text">Numerical Substitution & Calculation</span>
      </div>
      <div class="step-content">
        <p>Substituting $W = 10\\text{ kN}$ and $\\sin^2\\alpha = 0.4375$:</p>
        <div class="sol-math-block">
          $$H = \\frac{2(10)}{\\pi} \\times 0.4375 = \\frac{8.75}{\\pi} \\approx 2.785\\text{ kN}$$
        </div>
      </div>
    </div>

    <div class="final-answer-card">
      <div class="final-card-header">
        <span class="final-check-icon">✓</span>
        <span class="final-card-title">FINAL ANSWER</span>
      </div>
      <div class="final-card-body">
        <strong>Horizontal Thrust:</strong> $H = 2.785\\text{ kN}$ (Acts horizontally inwards at supports A and B).
      </div>
    </div>
    """

print("Test structured Q1a defined successfully.")
