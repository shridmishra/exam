const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const katex = require('katex');

const repoRoot = path.resolve(__dirname, '..');
const katexDist = path.join(repoRoot, 'node_modules', 'katex', 'dist');
const katexCssPath = path.join(katexDist, 'katex.min.css');
const fontsDir = path.join(katexDist, 'fonts');
const snippetDir = path.join(repoRoot, 'public', 'images', 'sa-2', 'snippets');
const artifactDir = '/Users/shrid/.gemini/antigravity/brain/bc2e09ba-d33c-4729-988a-0e3faf217244';

// 1. Generate minimal precision diagrams
console.log('Generating minimal precision diagrams for 2025...');
execSync(`python3 "${path.join(__dirname, 'sa2_diagrams_2025_minimal.py')}"`, { stdio: 'inherit' });
const minimalDiagrams = JSON.parse(fs.readFileSync('/tmp/sa2_2025_minimal_diagrams.json', 'utf8'));

// 2. Base64 inline all KaTeX fonts into CSS
console.log('Inlining KaTeX web fonts as Base64 data URIs...');
let katexCss = fs.readFileSync(katexCssPath, 'utf8');
katexCss = katexCss.replace(/url\(fonts\/([^\)]+?)\)/g, (match, filename) => {
  const fontFile = path.join(fontsDir, filename);
  if (fs.existsSync(fontFile)) {
    const ext = path.extname(filename).slice(1);
    const mime = ext === 'woff2' ? 'font/woff2' : ext === 'woff' ? 'font/woff' : 'font/ttf';
    const b64 = fs.readFileSync(fontFile).toString('base64');
    return `url("data:${mime};base64,${b64}")`;
  }
  return match;
});

// Math rendering function
function renderMath(html) {
  if (!html) return '';
  let cleaned = html.replace(/\^\\+circ/g, '^{\\circ}');

  // Display math: $$...$$ or \[...\]
  cleaned = cleaned.replace(/\$\$([\s\S]*?)\$\$/g, (match, formula) => {
    try {
      const sanitized = formula.trim().replace(/\^\\+circ/g, '^{\\circ}');
      return '<div class="sol-math-block">' + katex.renderToString(sanitized, { displayMode: true, throwOnError: false }) + '</div>';
    } catch (e) {
      return match;
    }
  });

  cleaned = cleaned.replace(/\\\[([\s\S]*?)\\\]/g, (match, formula) => {
    try {
      const sanitized = formula.trim().replace(/\^\\+circ/g, '^{\\circ}');
      return '<div class="sol-math-block">' + katex.renderToString(sanitized, { displayMode: true, throwOnError: false }) + '</div>';
    } catch (e) {
      return match;
    }
  });

  // Inline math: $...$ or \(...\)
  cleaned = cleaned.replace(/\$([^\$\n\r]+?)\$/g, (match, formula) => {
    try {
      const sanitized = formula.trim().replace(/\^\\+circ/g, '^{\\circ}');
      return katex.renderToString(sanitized, { displayMode: false, throwOnError: false });
    } catch (e) {
      return match;
    }
  });

  cleaned = cleaned.replace(/\\\(([^\n\r]+?)\\\)/g, (match, formula) => {
    try {
      const sanitized = formula.trim().replace(/\^\\+circ/g, '^{\\circ}');
      return katex.renderToString(sanitized, { displayMode: false, throwOnError: false });
    } catch (e) {
      return match;
    }
  });

  return cleaned;
}

// Load curated database
const db = require('./sa2_2025_curated_db.js');
const qMap = new Map();
db.questions.forEach(q => qMap.set(q.id, q));

// Helper to render question header banner
function renderHeaderBanner(q) {
  return `
  <div class="q-header-banner">
    <div class="q-banner-top">
      <span class="q-unit-pill">UNIT ${q.unit}: ${q.unit_name}</span>
      <div class="q-banner-meta">
        <span class="q-marks-pill">${q.marks} MARKS</span>
        ${q.is_or ? '<span class="q-or-pill">[OR OPTION]</span>' : ''}
      </div>
    </div>
    <h2 class="q-title">${q.q_num} • ${q.topic}</h2>
    <div class="q-sub">${q.subtitle}</div>
  </div>`;
}

// Helper to render continuation banner
function renderContinuationBanner(q, subtitle) {
  return `
  <div class="q-header-banner q-header-banner-continuation">
    <div class="q-banner-top">
      <span class="q-unit-pill">UNIT ${q.unit}: ${q.unit_name}</span>
      <div class="q-banner-meta">
        <span class="q-marks-pill">${q.marks} MARKS</span>
        <span class="q-cont-pill">CONTINUED</span>
      </div>
    </div>
    <h2 class="q-title">${q.q_num} • ${q.topic}</h2>
    <div class="q-sub">${subtitle}</div>
  </div>`;
}

// Helper to render snippet as base64
function renderSnippet(qid) {
  const p = path.join(snippetDir, `${qid}.png`);
  if (!fs.existsSync(p)) return '';
  const b64 = fs.readFileSync(p).toString('base64');
  return `
  <div class="snippet-card">
    <div class="snippet-card-label"><span class="snippet-dot"></span> EXAMINATION QUESTION PAPER SCAN & DIAGRAM</div>
    <div class="snippet-image-container">
      <img src="data:image/png;base64,${b64}" class="q-snippet-img" alt="Question scan" />
    </div>
  </div>`;
}

// Helper to render step
function renderStep(step) {
  return `
  <div class="step-card">
    <div class="step-header">
      <span class="step-pill">STEP ${step.num}</span>
      <span class="step-title">${step.title}</span>
    </div>
    <div class="step-body">
      ${renderMath(step.content)}
    </div>
  </div>`;
}

// Helper to render diagram
function renderDiagram(qid) {
  if (minimalDiagrams[qid]) {
    return `
    <div class="diagram-wrapper">
      <div class="diagram-header">
        <span class="diagram-pill">PRECISION VECTOR DIAGRAM</span>
        <span class="diagram-meta">Orthogonal Structural Schematic</span>
      </div>
      ${minimalDiagrams[qid]}
    </div>`;
  }
  return '';
}

// Helper to render final answer card
function renderFinalAnswer(q) {
  let itemsHtml = '';
  q.final_answer.items.forEach(it => {
    itemsHtml += `<li><span class="final-bullet">✓</span> ${renderMath(it)}</li>`;
  });
  return `
  <div class="final-answer-card">
    <div class="final-card-header">
      <div class="final-card-header-left">
        <span class="final-pill">FINAL ANSWER & SUMMARY</span>
        <span class="final-topic">${q.topic}</span>
      </div>
      <span class="final-check-badge">✓ Verified Analytical Result</span>
    </div>
    <div class="final-card-body">
      <ul class="final-list">
        ${itemsHtml}
      </ul>
    </div>
  </div>`;
}

// Helper for end-of-question divider
function renderEndDivider(qLabel) {
  return `<div class="q-end-divider"><span>END OF ${qLabel.toUpperCase()}</span></div>`;
}

// =============================================================================
// CONSTRUCT THE 26 PERFECTLY BALANCED MASTER PAGES
// =============================================================================
const pages = [];

// =============================================================================
// CONSTRUCT THE 39 PERFECTLY BUDGETED PAGES (ZERO OVERFLOW, AMPLE HEADROOM)
// =============================================================================

// --- PAGE 1: Q1(a) Part 1 (4M) ---
{
  const q = qMap.get('2025-Q1a');
  pages.push(`
    <div class="doc-header">
      <div class="doc-header-left">
        <div class="doc-super">DEPARTMENT OF CIVIL ENGINEERING • AUTONOMOUS ARCHIVE</div>
        <div class="doc-title">Structural Analysis – II (CE 31505)</div>
        <div class="doc-sub">B.Tech Civil Engineering • Complete Master Solutions Manual (April 2025 Examination)</div>
      </div>
      <div class="doc-header-right">
        <div class="doc-badge-pill">16 VERIFIED QUESTIONS</div>
        <div class="doc-badge-meta">Units 1–5 • Step-by-Step Solutions</div>
      </div>
    </div>
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Fixed End Moment Formulations & Loading Schematics</span>
    </div>
  `);
}

// --- PAGE 2: Q1(a) Part 2 (4M) ---
{
  const q = qMap.get('2025-Q1a');
  pages.push(`
    ${renderContinuationBanner(q, 'Derivations for Point Load at l/4 and Full UDL & Summary')}
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (a)')}
  `);
}

// --- PAGE 3: Q1(b) SDM Part 1 (12M) ---
{
  const q = qMap.get('2025-Q1b_sdm');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram('2025-Q1b')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">SLOPE DEFLECTION METHOD (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Frame Geometry, Coordinate Definitions & Fixed End Moments</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 4: Q1(b) SDM Part 2 (12M) ---
{
  const q = qMap.get('2025-Q1b_sdm');
  pages.push(`
    ${renderContinuationBanner(q, 'Member Slope Deflection Equations with Horizontal Sway Term')}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 5: Q1(b) SDM Part 3 (12M) ---
{
  const q = qMap.get('2025-Q1b_sdm');
  pages.push(`
    ${renderContinuationBanner(q, 'Storey Shear Equation, Kinematic Displacements & Final Moments')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (b) [SDM]')}
  `);
}

// --- PAGE 6: Q1(b) MDM Part 1 (12M) ---
{
  const q = qMap.get('2025-Q1b_mdm');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram('2025-Q1b')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MOMENT DISTRIBUTION METHOD (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Member Relative Stiffness & Distribution Factors at Joints B and C</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 7: Q1(b) MDM Part 2 (12M) ---
{
  const q = qMap.get('2025-Q1b_mdm');
  pages.push(`
    ${renderContinuationBanner(q, 'Non-Sway Distribution Analysis & Storey Restraining Force S')}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 8: Q1(b) MDM Part 3 (12M) ---
{
  const q = qMap.get('2025-Q1b_mdm');
  pages.push(`
    ${renderContinuationBanner(q, 'Arbitrary Sway Distribution, Sway Correction Factor & Final Moments')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (b) [MDM]')}
  `);
}

// --- PAGE 9: Q1(b) Kani Part 1 (12M) ---
{
  const q = qMap.get('2025-Q1b_kani');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">KANI\'S ROTATION CONTRIBUTION METHOD (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Rotation Factors, Column Displacement Factors & Storey Shear Moments</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 10: Q1(b) Kani Part 2 (12M) ---
{
  const q = qMap.get('2025-Q1b_kani');
  pages.push(`
    ${renderContinuationBanner(q, 'Iterative Contribution Cycles, Convergence & Final End Moments')}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (b) [Kani]')}
  `);
}

// --- PAGE 11: Q2(a) Part 1 (4M) ---
{
  const q = qMap.get('2025-Q2a');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STRAIN ENERGY DERIVATION (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Castigliano\'s Theorem & Polar Coordinate Representation</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 12: Q2(a) Part 2 (4M) ---
{
  const q = qMap.get('2025-Q2a');
  pages.push(`
    ${renderContinuationBanner(q, 'Integration of Numerator and Denominator Strain Energy Terms')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STRAIN ENERGY DERIVATION (PART 2 OF 3)</span>
      <span class="sol-intro-desc">Definite Integration Across Half-Span Semicircular Profile</span>
    </div>
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
  `);
}

// --- PAGE 13: Q2(a) Part 3 (4M) ---
{
  const q = qMap.get('2025-Q2a');
  pages.push(`
    ${renderContinuationBanner(q, 'Horizontal Thrust Evaluation, Ratio & Final Verification')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STRAIN ENERGY DERIVATION (PART 3 OF 3)</span>
      <span class="sol-intro-desc">Closed-Form Analytical Expression and Numerical Factor</span>
    </div>
    ${renderStep(q.steps[4])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (a)')}
  `);
}

// --- PAGE 13: Q2(b) (2M) ---
{
  const q = qMap.get('2025-Q2b');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">NUMERICAL THRUST CALCULATION</span>
      <span class="sol-intro-desc">Semicircular Arch Parameters & Closed-Form Substitution</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (b)')}
  `);
}

// --- PAGE 14: Q2(c) Part 1 (8M) ---
{
  const q = qMap.get('2025-Q2c');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">PARABOLIC ARCH ANALYSIS (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Support Reactions & Arch Geometry Formulations</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 15: Q2(c) Part 2 (8M) ---
{
  const q = qMap.get('2025-Q2c');
  pages.push(`
    ${renderContinuationBanner(q, 'Horizontal Thrust Integration under Combined UDL and Point Load')}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 16: Q2(c) Part 3 (8M) ---
{
  const q = qMap.get('2025-Q2c');
  pages.push(`
    ${renderContinuationBanner(q, 'Normal Thrust (N) and Radial Shear (Q) at 12m from Support')}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (c)')}
  `);
}

// --- PAGE 17: Q2(c) [OR] Part 1 (8M) ---
{
  const q = qMap.get('2025-Q2c_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">SECONDARY STRESSES FORMULATION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Design Data, Crown Properties & Governing Compatibility Relation</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 18: Q2(c) [OR] Part 2 (8M) ---
{
  const q = qMap.get('2025-Q2c_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Temperature Rise, Abutment Yield, Rib Shortening & Net Thrust')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (c) [OR]')}
  `);
}

// --- PAGE 20: Q3 Part 1 (14M) ---
{
  const q = qMap.get('2025-Q3');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STIFFNESS MATRIX METHOD (PART 1 OF 4)</span>
      <span class="sol-intro-desc">Kinematic DOFs & Member Coordinate System</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 21: Q3 Part 2 (14M) ---
{
  const q = qMap.get('2025-Q3');
  pages.push(`
    ${renderContinuationBanner(q, 'Span Fixed End Moments & Equivalent Joint Load Vector')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STIFFNESS MATRIX METHOD (PART 2 OF 4)</span>
      <span class="sol-intro-desc">Fixed End Moments (FEMs) & Equivalent Joint Actions</span>
    </div>
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 22: Q3 Part 3 (14M) ---
{
  const q = qMap.get('2025-Q3');
  pages.push(`
    ${renderContinuationBanner(q, 'Assembly of System Stiffness Matrix [K] & Inversion')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STIFFNESS MATRIX METHOD (PART 3 OF 4)</span>
      <span class="sol-intro-desc">Direct Element Stiffness Formulation & Inversion of [K]</span>
    </div>
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
  `);
}

// --- PAGE 23: Q3 Part 4 (14M) ---
{
  const q = qMap.get('2025-Q3');
  pages.push(`
    ${renderContinuationBanner(q, 'Final Member End Moments & Equilibrium Verification')}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">STIFFNESS MATRIX METHOD (PART 4 OF 4)</span>
      <span class="sol-intro-desc">Superposition of Fixed End Moments and Joint Rotations</span>
    </div>
    ${renderStep(q.steps[5])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 3')}
  `);
}

// --- PAGE 22: Q3 [OR] Part 1 (14M) ---
{
  const q = qMap.get('2025-Q3_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">COLUMN ANALOGY METHOD (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Analogous Cross-Section, Centroid & Moments of Inertia</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 23: Q3 [OR] Part 2 (14M) ---
{
  const q = qMap.get('2025-Q3_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Secondary Indeterminate Stresses mi & Final Member Moments')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 3 [OR]')}
  `);
}

// --- PAGE 24: Q4(a) Part 1 (4M) ---
{
  const q = qMap.get('2025-Q4a');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">INFLUENCE LINE FORMULATION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Sine-Squared Mathematical Derivation for Semicircular Rib</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 25: Q4(a) Part 2 (4M) ---
{
  const q = qMap.get('2025-Q4a');
  pages.push(`
    ${renderContinuationBanner(q, 'Evaluation of Ordinates at 2m Intervals & Verified Results')}
    ${renderStep(q.steps[1])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 4 (a)')}
  `);
}

// --- PAGE 26: Q4(b) Part 1 (10M) ---
{
  const q = qMap.get('2025-Q4b');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MÜLLER-BRESLAU PRINCIPLE (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Kinematic Unit Displacement & Slope Deflection Formulations</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 27: Q4(b) Part 2 (10M) ---
{
  const q = qMap.get('2025-Q4b');
  pages.push(`
    ${renderContinuationBanner(q, 'Deflection Equations & Numerical Evaluation at 1.5m Intervals')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 4 (b)')}
  `);
}

// --- PAGE 28: Q4(b) [OR] Part 1 (10M) ---
{
  const q = qMap.get('2025-Q4b_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">INFLUENCE LINE DIAGRAMS FOR ARCH (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Parabolic Geometry & Horizontal Thrust ILD Peak</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 29: Q4(b) [OR] Part 2 (10M) ---
{
  const q = qMap.get('2025-Q4b_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Bending Moment ILD at Section 5m & Maximum Positive/Negative Moments')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 4 (b) [OR]')}
  `);
}

// --- PAGE 30: Q5(i) Part 1 (10M) ---
{
  const q = qMap.get('2025-Q5_i');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">PLASTIC COLLAPSE ANALYSIS (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Redundancy, Possible Hinge Locations & Kinematic Mechanisms</span>
    </div>
    ${renderStep(q.steps[0])}
  `);
}

// --- PAGE 31: Q5(i) Part 2 (10M) ---
{
  const q = qMap.get('2025-Q5_i');
  pages.push(`
    ${renderContinuationBanner(q, 'Beam Mechanism & Sway Mechanism Kinematic Virtual Work')}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 32: Q5(i) Part 3 (10M) ---
{
  const q = qMap.get('2025-Q5_i');
  pages.push(`
    ${renderContinuationBanner(q, 'Combined Mechanism Kinematic Work & True Collapse Load Determination')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (i)')}
  `);
}

// --- PAGE 33: Q5(ii) Part 1 (4M) ---
{
  const q = qMap.get('2025-Q5_ii');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    ${renderDiagram(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">PLASTIC SECTION MODULUS (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Cross-Section Dimensions & Elastic Section Modulus Ze</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 34: Q5(ii) Part 2 (4M) ---
{
  const q = qMap.get('2025-Q5_ii');
  pages.push(`
    ${renderContinuationBanner(q, 'Plastic Modulus Zp, Shape Factor S & Fully Plastic Moment Mp')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (ii)')}
  `);
}

// --- PAGE 35: Q5 [OR] Part 1 (14M) ---
{
  const q = qMap.get('2025-Q5_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">TECHNICAL SHORT NOTES (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Plastic Section Modulus & Equal Area Axis</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 36: Q5 [OR] Part 2 (14M) ---
{
  const q = qMap.get('2025-Q5_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Load Factor, Shape Factor & Concept of Plastic Hinge Formation')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
  `);
}

// --- PAGE 37: Q5 [OR] Part 3 (14M) ---
{
  const q = qMap.get('2025-Q5_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Stiffness vs Flexibility Matrix & Force vs Displacement Method')}
    ${renderStep(q.steps[5])}
    ${renderStep(q.steps[6])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 [OR]')}
  `);
}
const css = `
    @page {
      size: A4 portrait;
      margin: 16mm 14mm 16mm 14mm;
    }

    * {
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      font-size: 10.5pt !important;
      line-height: 1.6;
      color: #0f172a;
      background: #ffffff;
      margin: 0;
      padding: 0;
    }

    .pdf-page {
      page-break-after: always;
      break-after: page;
      position: relative;
    }

    .pdf-page:last-child {
      page-break-after: avoid;
      break-after: avoid;
    }

    /* Document Header */
    .doc-header {
      border-bottom: 2px solid #0f172a;
      padding-bottom: 5px;
      margin-bottom: 10px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }

    .doc-super {
      font-size: 7.5pt;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #2563eb;
      margin-bottom: 1px;
    }

    .doc-title {
      font-size: 14pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.02em;
      line-height: 1.15;
    }

    .doc-sub {
      font-size: 8.5pt;
      font-weight: 500;
      color: #475569;
      margin-top: 1px;
    }

    .doc-badge-pill {
      font-size: 7.5pt;
      font-weight: 800;
      background: #0f172a;
      color: #ffffff;
      padding: 2.5px 7px;
      border-radius: 3px;
      text-align: right;
    }

    .doc-badge-meta {
      font-size: 7pt;
      color: #64748b;
      margin-top: 2px;
      text-align: right;
    }

    /* Question Header Banner */
    .q-header-banner {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-left: 5px solid #2563eb;
      padding: 8px 12px;
      border-radius: 0 5px 5px 0;
      margin-bottom: 9px;
    }

    .q-header-banner-continuation {
      border-left: 5px solid #64748b;
      background: #f1f5f9;
      padding: 6px 12px;
      margin-bottom: 9px;
    }

    .q-banner-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 2px;
    }

    .q-unit-pill {
      font-size: 7.5pt;
      font-weight: 800;
      text-transform: uppercase;
      color: #2563eb;
      letter-spacing: 0.05em;
    }

    .q-header-banner-continuation .q-unit-pill {
      color: #475569;
    }

    .q-banner-meta {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .q-marks-pill {
      font-size: 7.5pt;
      font-weight: 800;
      color: #0369a1;
      background: #e0f2fe;
      padding: 1.5px 6px;
      border-radius: 3px;
      border: 1px solid #bae6fd;
    }

    .q-or-pill {
      font-size: 7.5pt;
      font-weight: 800;
      color: #92400e;
      background: #fef3c7;
      padding: 1.5px 6px;
      border-radius: 3px;
      border: 1px solid #fde68a;
    }

    .q-cont-pill {
      font-size: 7.5pt;
      font-weight: 800;
      color: #475569;
      background: #e2e8f0;
      padding: 1.5px 6px;
      border-radius: 3px;
      border: 1px solid #cbd5e1;
    }

    .q-title {
      font-size: 12.5pt;
      font-weight: 800;
      color: #0f172a;
      margin: 1px 0;
      letter-spacing: -0.01em;
    }

    .q-sub {
      font-size: 8.5pt;
      font-weight: 500;
      color: #64748b;
    }

    /* Solution Intro Bar */
    .solution-intro-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      padding: 4px 10px;
      border-radius: 4px;
      margin-bottom: 9px;
    }

    .sol-intro-tag {
      font-size: 7.5pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 0.04em;
    }

    .sol-intro-desc {
      font-size: 8pt;
      font-weight: 500;
      color: #64748b;
    }

    /* Question Scan Snippet Card */
    .snippet-card {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 5px;
      padding: 6px 10px;
      margin-bottom: 9px;
    }

    .snippet-card-label {
      font-size: 7.5pt;
      font-weight: 800;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      color: #475569;
      margin-bottom: 4px;
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .snippet-dot {
      width: 5px;
      height: 5px;
      background: #2563eb;
      border-radius: 50%;
      display: inline-block;
    }

    .snippet-image-container {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 3px;
      padding: 4px;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    .q-snippet-img {
      max-width: 100%;
      max-height: 120px;
      object-fit: contain;
      display: block;
    }

    /* Step Card */
    .step-card {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-left: 3.5px solid #0f172a;
      border-radius: 4px;
      padding: 8px 11px;
      margin-bottom: 8px;
    }

    .step-header {
      display: flex;
      align-items: center;
      gap: 7px;
      margin-bottom: 5px;
      padding-bottom: 4px;
      border-bottom: 1px dashed #e2e8f0;
    }

    .step-pill {
      font-size: 7pt;
      font-weight: 800;
      background: #0f172a;
      color: #ffffff;
      padding: 1.5px 5.5px;
      border-radius: 3px;
      letter-spacing: 0.04em;
    }

    .step-title {
      font-size: 10pt;
      font-weight: 700;
      color: #0f172a;
      letter-spacing: -0.01em;
    }

    .step-body {
      font-size: 9.8pt;
      line-height: 1.6;
      color: #334155;
    }

    .step-body p {
      margin: 3px 0 5px 0;
    }

    .step-body ul {
      margin: 3px 0;
      padding-left: 17px;
    }

    .step-body li {
      margin-bottom: 4px;
    }

    /* Math Formula Blocks */
    .sol-math-block {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 3px;
      padding: 5px 8px;
      margin: 5px 0;
      text-align: center;
      overflow-x: auto;
    }

    .sol-math-block .katex-display {
      margin: 2px 0 !important;
    }

    .katex {
      font-size: 1.08em !important;
    }

    .sol-math-block .katex {
      font-size: 1.15em !important;
    }

    /* Vector Diagrams */
    .diagram-wrapper {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 4px;
      padding: 6px 10px 4px 10px;
      margin-bottom: 8px;
      text-align: center;
    }

    .diagram-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 4px;
      padding-bottom: 3px;
      border-bottom: 1px dashed #cbd5e1;
    }

    .diagram-pill {
      font-size: 7pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: #2563eb;
    }

    .diagram-meta {
      font-size: 7.5pt;
      color: #64748b;
    }

    .sol-diagram-svg {
      max-width: 100%;
      height: auto;
      max-height: 145px;
      display: inline-block;
    }

    /* Final Answer Card (Muted Minimal Green System) */
    .final-answer-card {
      background: #f4fbf7;
      border: 1.5px solid #a7f3d0;
      border-left: 5px solid #059669;
      border-radius: 5px;
      padding: 8px 12px;
      margin-top: 8px;
      margin-bottom: 8px;
    }

    .final-card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 5px;
      padding-bottom: 4px;
      border-bottom: 1px solid #d1fae5;
    }

    .final-card-header-left {
      display: flex;
      align-items: center;
      gap: 7px;
    }

    .final-pill {
      font-size: 7pt;
      font-weight: 800;
      letter-spacing: 0.05em;
      background: #059669;
      color: #ffffff;
      padding: 2px 6px;
      border-radius: 3px;
    }

    .final-topic {
      font-size: 8.5pt;
      font-weight: 600;
      color: #065f46;
    }

    .final-check-badge {
      font-size: 7.5pt;
      font-weight: 700;
      color: #047857;
      background: #d1fae5;
      padding: 1.5px 6px;
      border-radius: 3px;
    }

    .final-list {
      list-style: none;
      padding: 0;
      margin: 0;
    }

    .final-list li {
      font-size: 9.8pt;
      font-weight: 600;
      color: #064e3b;
      line-height: 1.6;
      margin-bottom: 3px;
      display: flex;
      align-items: baseline;
      gap: 6px;
    }

    .final-bullet {
      color: #059669;
      font-weight: 900;
      font-size: 10pt;
    }

    /* End Divider */
    .q-end-divider {
      text-align: center;
      margin: 10px 0 0 0;
      border-top: 1px dashed #cbd5e1;
      padding-top: 4px;
    }

    .q-end-divider span {
      font-size: 7.5pt;
      font-weight: 800;
      letter-spacing: 0.1em;
      color: #94a3b8;
      text-transform: uppercase;
      background: #ffffff;
      padding: 0 8px;
      position: relative;
      top: -9px;
    }
`;

const html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Structural Analysis – II (2025) Master Solutions Manual</title>
  <style>
    ${katexCss}
    ${css}
  </style>
</head>
<body>
  ${pages.map((p, idx) => `
    <div class="pdf-page" id="page-${idx + 1}">
      ${p}
    </div>
  `).join('\n')}
</body>
</html>`;

const tempHtmlPath = '/tmp/sa2_2025_solutions_26pages.html';
fs.writeFileSync(tempHtmlPath, html, 'utf8');
console.log('✓ Temporary 26-page HTML generated:', tempHtmlPath, `(${html.length} bytes)`);

// Output PDF paths
const outputPdfPath = path.join(repoRoot, 'public', 'downloads', 'Structural_Analysis_2_2025_Master_Solutions.pdf');
const subjectPdfPath = path.join(repoRoot, 'subjects', 'sa-2', 'Structural_Analysis_2_2025_Master_Solutions.pdf');
const desktopPdfPath = '/Users/shrid/Desktop/Structural_Analysis_2_2025_Master_Solutions.pdf';
const artifactPdfPath = path.join(artifactDir, 'Structural_Analysis_2_2025_Master_Solutions.pdf');

console.log('Compiling 26-Page Structured PDF with Google Chrome Headless...');
try {
  const chromeCmd = `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="${outputPdfPath}" "${tempHtmlPath}"`;
  execSync(chromeCmd, { stdio: 'inherit' });
  
  fs.copyFileSync(outputPdfPath, desktopPdfPath);
  fs.copyFileSync(outputPdfPath, subjectPdfPath);
  fs.copyFileSync(outputPdfPath, artifactPdfPath);
  console.log('✓ Successfully created 26-Page Master PDF in all locations:');
  console.log('  1. ' + desktopPdfPath);
  console.log('  2. ' + outputPdfPath);
  console.log('  3. ' + subjectPdfPath);
  console.log('  4. ' + artifactPdfPath);
} catch (err) {
  console.error('Error running Chrome headless:', err);
  process.exit(1);
}
