const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const katex = require('katex');

const repoRoot = path.resolve(__dirname, '..');
const katexDist = path.join(repoRoot, 'node_modules', 'katex', 'dist');
const katexCssPath = path.join(katexDist, 'katex.min.css');
const fontsDir = path.join(katexDist, 'fonts');
const snippetDir = path.join(repoRoot, 'public', 'images', 'sa-2', 'snippets');
const fig6Path = path.join(repoRoot, 'public', 'images', 'sa-2', '2026-Q5_OR_i_fig6.png');
const artifactDir = '/Users/shrid/.gemini/antigravity/brain/bc2e09ba-d33c-4729-988a-0e3faf217244';

// 1. Generate minimal precision diagrams
console.log('Generating minimal precision diagrams...');
execSync(`python3 "${path.join(__dirname, 'sa2_diagrams_2026_minimal.py')}"`, { stdio: 'inherit' });
const minimalDiagrams = JSON.parse(fs.readFileSync('/tmp/sa2_2026_minimal_diagrams.json', 'utf8'));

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
const db = require('./sa2_2026_curated_db.js');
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

// Helper to render snippet
function renderSnippet(qid, extraFig = false) {
  const p = path.join(snippetDir, `${qid}.png`);
  if (!fs.existsSync(p)) return '';
  if (extraFig && fs.existsSync(fig6Path)) {
    return `
    <div class="snippet-card">
      <div class="snippet-card-label"><span class="snippet-dot"></span> EXAMINATION QUESTION PAPER SCAN & FIGURE 6</div>
      <div class="snippet-image-container-split">
        <img src="file://${p}" class="q-snippet-img-split" alt="Question scan" />
        <div class="snippet-fig-wrap">
          <span class="snippet-fig-tag">Fig. 6: T-Section</span>
          <img src="file://${fig6Path}" class="q-snippet-fig-img" alt="Fig. 6" />
        </div>
      </div>
    </div>`;
  }
  return `
  <div class="snippet-card">
    <div class="snippet-card-label"><span class="snippet-dot"></span> EXAMINATION QUESTION PAPER SCAN</div>
    <div class="snippet-image-container">
      <img src="file://${p}" class="q-snippet-img" alt="Question scan" />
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
    return minimalDiagrams[qid];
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
// CONSTRUCT THE 34 HIGH-LEGIBILITY BALANCED PAGES
// =============================================================================
const pages = [];

// --- PAGE 1: Q1(a) Part 1 (2M) ---
{
  const q = qMap.get('2026-Q1a');
  pages.push(`
    <div class="doc-header">
      <div class="doc-header-left">
        <div class="doc-super">DEPARTMENT OF CIVIL ENGINEERING • AUTONOMOUS ARCHIVE</div>
        <div class="doc-title">Structural Analysis – II (CE 31505)</div>
        <div class="doc-sub">B.Tech Civil Engineering • Complete Master Solutions Manual (April–May 2026 Examination)</div>
      </div>
      <div class="doc-header-right">
        <div class="doc-badge-pill">17 VERIFIED QUESTIONS</div>
        <div class="doc-badge-meta">Units 1–5 • Step-by-Step Solutions</div>
      </div>
    </div>
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Arch Geometry & Strain Energy Closed-Form Integral</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 2: Q1(a) Part 2 (2M) ---
{
  const q = qMap.get('2026-Q1a');
  pages.push(`
    ${renderContinuationBanner(q, 'Numerical Substitution, Reaction Thrust & Verification')}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (a)')}
  `);
}

// --- PAGE 3: Q1(b) (2M) ---
{
  const q = qMap.get('2026-Q1b');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION</span>
      <span class="sol-intro-desc">Kinematic Energy Compatibility & Governing Formulas</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (b)')}
  `);
}

// --- PAGE 4: Q1(c) Part 1 (3M) ---
{
  const q = qMap.get('2026-Q1c');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Reaction Locus Definition & Equilibrium Geometry</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 5: Q1(c) Part 2 (3M) ---
{
  const q = qMap.get('2026-Q1c');
  pages.push(`
    ${renderContinuationBanner(q, 'Reaction Locus Derivation, Engineering Vector Diagram & Verification')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (c)')}
  `);
}

// --- PAGE 6: Q1(d) Part 1 (7M) ---
{
  const q = qMap.get('2026-Q1d');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Arch Geometry & Vertical Support Reactions</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 7: Q1(d) Part 2 (7M) ---
{
  const q = qMap.get('2026-Q1d');
  pages.push(`
    ${renderContinuationBanner(q, 'Horizontal Thrust Evaluation by Superposition of Load Components')}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 8: Q1(d) Part 3 (7M) ---
{
  const q = qMap.get('2026-Q1d');
  pages.push(`
    ${renderContinuationBanner(q, 'Resultant Bending Moments, Parabolic Arch BMD & Final Summary')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (d)')}
  `);
}

// --- PAGE 9: Q1(d) OR Part 1 (7M) ---
{
  const q = qMap.get('2026-Q1d_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Parabolic Arch Profile & Vertical Support Reactions</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 10: Q1(d) OR Part 2 (7M) ---
{
  const q = qMap.get('2026-Q1d_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Horizontal Thrust Formulation for Quarter-Span UDL')}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 11: Q1(d) OR Part 3 (7M) ---
{
  const q = qMap.get('2026-Q1d_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Section Kinematics, Resolution of Normal Thrust (N) & Radial Shear (Q)')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 1 (d) OR')}
  `);
}

// --- PAGE 12: Q2(a) (4M) ---
{
  const q = qMap.get('2026-Q2a');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION</span>
      <span class="sol-intro-desc">Comprehensive 6-Point Comparison Matrix & Implementation Criteria</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (a)')}
  `);
}

// --- PAGE 13: Q2(b) Part 1 (10M) ---
{
  const q = qMap.get('2026-Q2b');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 3)</span>
      <span class="sol-intro-desc">Frame Geometry, Member Stiffnesses & Fixed End Moments</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 14: Q2(b) Part 2 (10M) ---
{
  const q = qMap.get('2026-Q2b');
  pages.push(`
    ${renderContinuationBanner(q, 'Iterative Moment Distribution Balancing Table & Joint B Equilibrium')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
  `);
}

// --- PAGE 15: Q2(b) Part 3 (10M) ---
{
  const q = qMap.get('2026-Q2b');
  pages.push(`
    ${renderContinuationBanner(q, 'Span Free Bending Moments, Frame Bending Moment Diagram & Final Summary')}
    ${renderStep(q.steps[5])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (b)')}
  `);
}

// --- PAGE 16: Q2(b) OR Part 1 (10M) ---
{
  const q = qMap.get('2026-Q2b_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Fixed End Moments, Support Settlement Chord Rotations & Equations</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 17: Q2(b) OR Part 2 (10M) ---
{
  const q = qMap.get('2026-Q2b_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Joint B Equilibrium, Support Moments & Continuous Beam BMD')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 2 (b) OR')}
  `);
}

// --- PAGE 18: Q3(a) (4M) ---
{
  const q = qMap.get('2026-Q3a');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION</span>
      <span class="sol-intro-desc">Mathematical Duality, Coefficient Definitions & Comparison</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 3 (a)')}
  `);
}

// --- PAGE 19: Q3(b) Part 1 (10M) ---
{
  const q = qMap.get('2026-Q3b');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Kinematic Degrees of Freedom, Equivalent Load Vector & Stiffness Matrix</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 20: Q3(b) Part 2 (10M) ---
{
  const q = qMap.get('2026-Q3b');
  pages.push(`
    ${renderContinuationBanner(q, 'Equilibrium Rotation Solution, Support Moments & Continuous Beam BMD')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 3 (b)')}
  `);
}

// --- PAGE 21: Q3(b) OR Part 1 (10M) ---
{
  const q = qMap.get('2026-Q3b_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Static Indeterminacy, Primary Cantilever & Flexibility Matrix Assembly</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 22: Q3(b) OR Part 2 (10M) ---
{
  const q = qMap.get('2026-Q3b_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Compatibility Matrix Solution, Redundant Reactions & Propped Cantilever BMD')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 3 (b) OR')}
  `);
}

// --- PAGE 23: Q4(a) Part 1 (14M) ---
{
  const q = qMap.get('2026-Q4a');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Arch Geometry, Thrust ILD Equation & Station Ordinates</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 24: Q4(a) Part 2 (14M) ---
{
  const q = qMap.get('2026-Q4a');
  pages.push(`
    ${renderContinuationBanner(q, 'Bending Moment ILD at Section x = 4m, Rolling Loads & Dual ILD Panels')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 4 (a)')}
  `);
}

// --- PAGE 25: Q4(a) OR Part 1 (14M) ---
{
  const q = qMap.get('2026-Q4a_OR');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Müller-Breslau Principle Formulation & Conjugate Beam Model</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 26: Q4(a) OR Part 2 (14M) ---
{
  const q = qMap.get('2026-Q4a_OR');
  pages.push(`
    ${renderContinuationBanner(q, 'Reaction Influence Line Ordinates (RA, RB), Vehicle Moving Loads & ILD Panels')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 4 (a) OR')}
  `);
}

// --- PAGE 27: Q5(a)(i) Part 1 (4M) ---
{
  const q = qMap.get('2026-Q5a_i');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Definition & Derivation of Shape Factor for Rectangular Cross-Section</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 28: Q5(a)(i) Part 2 (4M) ---
{
  const q = qMap.get('2026-Q5a_i');
  pages.push(`
    ${renderContinuationBanner(q, 'Circular Cross-Section Derivation, Engineering Comparison & Stress Blocks')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (a)(i)')}
  `);
}

// --- PAGE 29: Q5(a)(ii) Part 1 (10M) ---
{
  const q = qMap.get('2026-Q5a_ii');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Frame Configuration, Independent Beam & Sway Plastic Collapse Mechanisms</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
    ${renderStep(q.steps[2])}
  `);
}

// --- PAGE 30: Q5(a)(ii) Part 2 (10M) ---
{
  const q = qMap.get('2026-Q5a_ii');
  pages.push(`
    ${renderContinuationBanner(q, 'Combined Mechanism Virtual Work, Upper Bound Theorem & Kinematic Mechanisms Diagram')}
    ${renderStep(q.steps[3])}
    ${renderStep(q.steps[4])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (a)(ii)')}
  `);
}

// --- PAGE 31: Q5(OR)(i) Part 1 (4M) ---
{
  const q = qMap.get('2026-Q5_OR_i');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id, true)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Cross-Section Dimensions & Determination of Equal Area Axis (PNA)</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 32: Q5(OR)(i) Part 2 (4M) ---
{
  const q = qMap.get('2026-Q5_OR_i');
  pages.push(`
    ${renderContinuationBanner(q, 'Plastic Modulus (Zp), Elastic Modulus (Ze), Shape Factor & Stress Block')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderDiagram(q.id)}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (OR)(i)')}
  `);
}

// --- PAGE 33: Q5(OR)(ii) Part 1 (10M) ---
{
  const q = qMap.get('2026-Q5_OR_ii');
  pages.push(`
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id)}
    <div class="solution-intro-bar">
      <span class="sol-intro-tag">MASTER ANALYTICAL SOLUTION (PART 1 OF 2)</span>
      <span class="sol-intro-desc">Equal Area Axis Mechanics & Load Factor Formulations</span>
    </div>
    ${renderStep(q.steps[0])}
    ${renderStep(q.steps[1])}
  `);
}

// --- PAGE 34: Q5(OR)(ii) Part 2 (10M) ---
{
  const q = qMap.get('2026-Q5_OR_ii');
  pages.push(`
    ${renderContinuationBanner(q, 'Plastic Hinge Formation Mechanics, Length of Hinge & Finite Element Method (FEM)')}
    ${renderStep(q.steps[2])}
    ${renderStep(q.steps[3])}
    ${renderFinalAnswer(q)}
    ${renderEndDivider('Question 5 (OR)(ii) • End of Examination Paper')}
  `);
}

console.log(`✓ Assembled exactly ${pages.length} planned pages.`);

// Build Full HTML Document
let pagesHtml = '';
pages.forEach((pContent, idx) => {
  pagesHtml += `
  <div class="pdf-page" id="page-${idx + 1}">
    ${pContent}
  </div>`;
});

const fullHtml = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Structural Analysis – II (CE 31505) • 2026 Master Examination Solutions</title>
  <style>
    ${katexCss}

    @page {
      size: A4 portrait;
      margin: 9mm 13mm 11mm 13mm;
      @bottom-center {
        content: "Structural Analysis – II (CE 31505) • 2026 Master Solutions Manual | Page " counter(page) " of 34";
        font-size: 8pt;
        color: #64748b;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      }
    }

    * {
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      font-size: 10pt !important;
      line-height: 1.55;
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
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }

    .doc-super {
      font-size: 7pt;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #2563eb;
      margin-bottom: 1px;
    }

    .doc-title {
      font-size: 13.5pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.02em;
      line-height: 1.15;
    }

    .doc-sub {
      font-size: 8pt;
      font-weight: 500;
      color: #475569;
      margin-top: 1px;
    }

    .doc-badge-pill {
      font-size: 7pt;
      font-weight: 800;
      background: #0f172a;
      color: #ffffff;
      padding: 2px 6px;
      border-radius: 3px;
      text-align: right;
    }

    .doc-badge-meta {
      font-size: 6.5pt;
      color: #64748b;
      margin-top: 2px;
      text-align: right;
    }

    /* Question Header Banner */
    .q-header-banner {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-left: 5px solid #2563eb;
      padding: 7px 11px;
      border-radius: 0 5px 5px 0;
      margin-bottom: 7px;
    }

    .q-header-banner-continuation {
      border-left: 5px solid #64748b;
      background: #f1f5f9;
      padding: 5px 11px;
      margin-bottom: 7px;
    }

    .q-banner-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 2px;
    }

    .q-unit-pill {
      font-size: 7pt;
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
      font-size: 7pt;
      font-weight: 800;
      color: #0369a1;
      background: #e0f2fe;
      padding: 1px 5px;
      border-radius: 3px;
      border: 1px solid #bae6fd;
    }

    .q-or-pill {
      font-size: 7pt;
      font-weight: 800;
      color: #92400e;
      background: #fef3c7;
      padding: 1px 5px;
      border-radius: 3px;
      border: 1px solid #fde68a;
    }

    .q-cont-pill {
      font-size: 7pt;
      font-weight: 800;
      color: #475569;
      background: #e2e8f0;
      padding: 1px 5px;
      border-radius: 3px;
      border: 1px solid #cbd5e1;
    }

    .q-title {
      font-size: 12pt;
      font-weight: 800;
      color: #0f172a;
      margin: 1px 0;
      letter-spacing: -0.01em;
    }

    .q-sub {
      font-size: 8pt;
      font-weight: 500;
      color: #475569;
    }

    /* Snippet Card */
    .snippet-card {
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 5px;
      padding: 4px 7px;
      margin-bottom: 7px;
    }

    .snippet-card-label {
      font-size: 6.5pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #64748b;
      margin-bottom: 2px;
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .snippet-dot {
      width: 5px;
      height: 5px;
      border-radius: 50%;
      background: #ef4444;
      display: inline-block;
    }

    .q-snippet-img {
      display: block;
      max-width: 100%;
      max-height: 105px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
      margin: 0 auto;
    }

    .snippet-image-container-split {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .q-snippet-img-split {
      max-width: 72%;
      max-height: 95px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
    }

    .snippet-fig-wrap {
      max-width: 26%;
      text-align: center;
    }

    .snippet-fig-tag {
      display: block;
      font-size: 6.5pt;
      font-weight: 700;
      color: #64748b;
      margin-bottom: 1px;
    }

    .q-snippet-fig-img {
      max-width: 100%;
      max-height: 85px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
      padding: 2px;
      background: #ffffff;
    }

    /* Solution Intro Bar */
    .solution-intro-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 3.5px 7px;
      background: #f1f5f9;
      border-radius: 4px;
      margin-bottom: 7px;
    }

    .sol-intro-tag {
      font-size: 7pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #1e293b;
    }

    .sol-intro-desc {
      font-size: 7pt;
      font-weight: 600;
      color: #64748b;
    }

    /* Structured Step Cards */
    .step-card {
      margin-bottom: 8px;
    }

    .step-header {
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 2px;
    }

    .step-pill {
      background: #1e3a8a;
      color: #ffffff;
      font-size: 7pt;
      font-weight: 800;
      padding: 1px 5px;
      border-radius: 3px;
      letter-spacing: 0.04em;
    }

    .step-title {
      font-size: 10pt;
      font-weight: 700;
      color: #0f172a;
    }

    .step-body {
      border-left: 2px solid #cbd5e1;
      padding-left: 9px;
      margin-left: 3px;
      font-size: 9.5pt;
      line-height: 1.5;
      color: #1e293b;
    }

    .step-body p {
      margin: 1px 0 4px 0;
    }

    .step-body ul {
      margin: 1px 0 4px 0;
      padding-left: 15px;
    }

    .step-body li {
      margin-bottom: 2.5px;
    }

    .step-body strong {
      color: #0f172a;
    }

    /* KaTeX Math */
    .katex {
      font-size: 1.15em !important;
    }

    .katex .mfrac .frac-line {
      border-bottom-style: solid !important;
      border-bottom-width: max(1.3px, 0.06em) !important;
      border-bottom-color: currentColor !important;
      min-height: 1.3px !important;
    }

    .sol-math-block {
      font-size: 1.2em !important;
      text-align: center;
      margin: 5px 0;
      padding: 4px 8px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
      overflow-x: visible;
    }

    /* Vector Diagrams */
    .sol-diagram-wrap {
      text-align: center;
      margin: 6px auto;
      padding: 5px 8px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 5px;
      max-width: 460px;
    }

    .sol-diagram-svg {
      display: block;
      margin: 0 auto;
      max-width: 440px;
      width: 100%;
      max-height: 140px;
      height: auto;
    }

    .sol-diagram-caption {
      font-size: 7pt;
      font-weight: 700;
      color: #334155;
      margin-top: 3px;
      line-height: 1.2;
    }

    /* Tables */
    .sol-table-wrap {
      margin: 5px 0;
    }

    .sol-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 8pt;
    }

    .sol-table th, .sol-table td {
      border: 1px solid #cbd5e1;
      padding: 3.5px 5px;
      text-align: left;
    }

    .sol-table th {
      background: #f1f5f9;
      font-weight: 700;
      color: #0f172a;
    }

    .sol-table tr:nth-child(even) td {
      background: #f8fafc;
    }

    /* Final Answer Card */
    .final-answer-card {
      margin-top: 6px;
      margin-bottom: 5px;
      padding: 6px 10px;
      background: #f0fdf4;
      border: 1.5px solid #86efac;
      border-left: 4px solid #16a34a;
      border-radius: 5px;
    }

    .final-card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 3px;
      padding-bottom: 2px;
      border-bottom: 1px solid #bbf7d0;
    }

    .final-card-header-left {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .final-pill {
      background: #16a34a;
      color: #ffffff;
      font-size: 7pt;
      font-weight: 800;
      padding: 1px 5px;
      border-radius: 3px;
      letter-spacing: 0.04em;
    }

    .final-topic {
      font-size: 8pt;
      font-weight: 700;
      color: #166534;
    }

    .final-check-badge {
      font-size: 6.5pt;
      font-weight: 700;
      color: #15803d;
      background: #dcfce7;
      padding: 1px 4px;
      border-radius: 3px;
    }

    .final-list {
      list-style: none;
      padding-left: 0;
      margin: 2px 0 0 0;
      font-size: 9pt;
      color: #14532d;
      line-height: 1.45;
    }

    .final-list li {
      margin-bottom: 2px;
    }

    .final-bullet {
      color: #16a34a;
      font-weight: 800;
      margin-right: 3px;
    }

    /* End-of-Question Divider */
    .q-end-divider {
      text-align: center;
      margin: 8px 0 3px 0;
      position: relative;
    }

    .q-end-divider::before {
      content: "";
      position: absolute;
      top: 50%;
      left: 0;
      right: 0;
      height: 1px;
      background: #e2e8f0;
      z-index: 1;
    }

    .q-end-divider span {
      position: relative;
      z-index: 2;
      background: #ffffff;
      padding: 0 8px;
      font-size: 6.5pt;
      font-weight: 800;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #94a3b8;
    }
  </style>
</head>
<body>
  ${pagesHtml}
</body>
</html>`;

const tempHtmlPath = '/tmp/sa2_2026_solutions_34pages.html';
fs.writeFileSync(tempHtmlPath, fullHtml, 'utf8');
console.log('✓ Temporary 34-page HTML generated:', tempHtmlPath, `(${fullHtml.length} bytes)`);

// Output PDF paths
const outputPdfPath = path.join(repoRoot, 'public', 'downloads', 'Structural_Analysis_2_2026_Master_Solutions.pdf');
const subjectPdfPath = path.join(repoRoot, 'subjects', 'sa-2', 'Structural_Analysis_2_2026_Master_Solutions.pdf');
const desktopPdfPath = '/Users/shrid/Desktop/Structural_Analysis_2_2026_Master_Solutions.pdf';
const artifactPdfPath = path.join(artifactDir, 'Structural_Analysis_2_2026_Master_Solutions.pdf');

console.log('Compiling 34-Page Structured PDF with Google Chrome Headless...');
try {
  const chromeCmd = `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="${outputPdfPath}" "${tempHtmlPath}"`;
  execSync(chromeCmd, { stdio: 'inherit' });
  
  fs.copyFileSync(outputPdfPath, desktopPdfPath);
  fs.copyFileSync(outputPdfPath, subjectPdfPath);
  fs.copyFileSync(outputPdfPath, artifactPdfPath);
  console.log('✓ Successfully created 34-Page Master PDF in all locations:');
  console.log('  1. ' + desktopPdfPath);
  console.log('  2. ' + outputPdfPath);
  console.log('  3. ' + subjectPdfPath);
  console.log('  4. ' + artifactPdfPath);
} catch (err) {
  console.error('Error running Chrome headless:', err);
  process.exit(1);
}
