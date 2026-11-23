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
const artifactDir = '/Users/shrid/.gemini/antigravity/brain/df0330d7-79c7-403f-8647-4b64c1cd9c1e';

// 1. Generate minimal precision diagrams
console.log('Generating minimal precision diagrams...');
execSync(`python3 "${path.join(__dirname, 'sa2_diagrams_2026_minimal.py')}"`, { stdio: 'inherit' });
const minimalDiagrams = JSON.parse(fs.readFileSync('/tmp/sa2_2026_minimal_diagrams.json', 'utf8'));

// 2. Base64 inline all KaTeX web fonts into CSS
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

// Math rendering function using KaTeX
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

// Question Header Banner (Rendered strictly ONCE per question)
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

// Snippet image with Base64 embedding
function renderSnippet(qid, extraFig = false) {
  const p = path.join(snippetDir, `${qid}.png`);
  if (!fs.existsSync(p)) return '';
  const b64 = fs.readFileSync(p).toString('base64');
  if (extraFig && fs.existsSync(fig6Path)) {
    const fig6B64 = fs.readFileSync(fig6Path).toString('base64');
    return `
    <div class="snippet-card">
      <div class="snippet-card-label"><span class="snippet-dot"></span> QUESTION SCAN & FIGURE 6</div>
      <div class="snippet-image-container-split">
        <img src="data:image/png;base64,${b64}" class="q-snippet-img-split" alt="Question scan" />
        <div class="snippet-fig-wrap">
          <span class="snippet-fig-tag">Fig. 6: T-Section</span>
          <img src="data:image/png;base64,${fig6B64}" class="q-snippet-fig-img" alt="Fig. 6" />
        </div>
      </div>
    </div>`;
  }
  return `
  <div class="snippet-card">
    <div class="snippet-card-label"><span class="snippet-dot"></span> EXAMINATION QUESTION SCAN</div>
    <div class="snippet-image-container">
      <img src="data:image/png;base64,${b64}" class="q-snippet-img" alt="Question scan" />
    </div>
  </div>`;
}

// Step Card rendering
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

// Precision Vector Diagram
function renderDiagram(qid) {
  if (minimalDiagrams[qid]) {
    return minimalDiagrams[qid];
  }
  return '';
}

// Final Answer Summary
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
      <span class="final-check-badge">✓ Verified Result</span>
    </div>
    <div class="final-card-body">
      <ul class="final-list">
        ${itemsHtml}
      </ul>
    </div>
  </div>`;
}

// Step rendering with intelligent pairing of Step 1 & 2 for dense problems
function renderStepsContainer(q) {
  const pairFirstTwo = ['2026-Q1d', '2026-Q2b', '2026-Q2b_OR'].includes(q.id);
  if (pairFirstTwo && q.steps.length >= 2) {
    const step1Html = renderStep(q.steps[0]);
    const step2Html = renderStep(q.steps[1]);
    const remainingStepsHtml = q.steps.slice(2).map(renderStep).join('\n');
    return `
    <div class="steps-container">
      <div class="steps-row-2col">
        <div class="steps-col-half">${step1Html}</div>
        <div class="steps-col-half">${step2Html}</div>
      </div>
      ${remainingStepsHtml}
    </div>`;
  }

  return `
  <div class="steps-container">
    ${q.steps.map(renderStep).join('\n')}
  </div>`;
}

// Bottom Results Row: Combines Diagram (left) and Final Answer Card (right) side-by-side
function renderBottomResults(q) {
  const diagHtml = renderDiagram(q.id);
  const finalHtml = renderFinalAnswer(q);

  if (diagHtml) {
    return `
    <div class="bottom-results-row">
      <div class="bottom-diagram-col">${diagHtml}</div>
      <div class="bottom-final-col">${finalHtml}</div>
    </div>`;
  }

  return `<div class="bottom-results-row-full">${finalHtml}</div>`;
}

// Build Question Blocks with Each Question Starting on a Fresh New Page
let questionsHtml = '';

db.questions.forEach((q, idx) => {
  questionsHtml += `
  <article class="question-block${idx === 0 ? ' first-question' : ''}" id="${q.id}">
    ${renderHeaderBanner(q)}
    ${renderSnippet(q.id, q.id === '2026-Q5_OR_i')}
    ${renderStepsContainer(q)}
    ${renderBottomResults(q)}
  </article>`;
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
      margin: 4mm 6mm 4mm 6mm;
      @bottom-center {
        content: "Structural Analysis – II (CE 31505) • 2026 Master Solutions Manual | Page " counter(page);
        font-size: 7pt;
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
      font-size: 7.5pt;
      line-height: 1.32;
      color: #0f172a;
      background: #ffffff;
      margin: 0;
      padding: 0;
    }

    /* Document Header on Page 1 Only */
    .doc-header {
      border-bottom: 1.5px solid #0f172a;
      padding-bottom: 2px;
      margin-bottom: 4px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }

    .doc-super {
      font-size: 6.5pt;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #2563eb;
      margin-bottom: 1px;
    }

    .doc-title {
      font-size: 11.5pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.02em;
      line-height: 1.1;
    }

    .doc-sub {
      font-size: 6.8pt;
      font-weight: 500;
      color: #475569;
      margin-top: 1px;
    }

    .doc-badge-pill {
      font-size: 6.5pt;
      font-weight: 800;
      background: #0f172a;
      color: #ffffff;
      padding: 1.5px 5px;
      border-radius: 2.5px;
      text-align: right;
    }

    .doc-badge-meta {
      font-size: 6pt;
      color: #64748b;
      margin-top: 1px;
      text-align: right;
    }

    /* Every Question Starts on a Fresh New Page */
    .question-block {
      margin-bottom: 0;
      break-before: page;
      page-break-before: always;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
    }

    .question-block.first-question {
      break-before: avoid;
      page-break-before: avoid;
    }

    /* Question Header Banner (Strictly ONCE per question) */
    .q-header-banner {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-left: 3.5px solid #2563eb;
      padding: 3px 6px;
      border-radius: 0 3px 3px 0;
      margin-bottom: 3px;
      break-inside: avoid;
      break-after: avoid;
      page-break-after: avoid;
    }

    .q-banner-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.5px;
    }

    .q-unit-pill {
      font-size: 6.2pt;
      font-weight: 800;
      text-transform: uppercase;
      color: #2563eb;
      letter-spacing: 0.05em;
    }

    .q-banner-meta {
      display: flex;
      align-items: center;
      gap: 3px;
    }

    .q-marks-pill {
      font-size: 6pt;
      font-weight: 800;
      color: #0369a1;
      background: #e0f2fe;
      padding: 0.5px 3.5px;
      border-radius: 2.5px;
      border: 1px solid #bae6fd;
    }

    .q-or-pill {
      font-size: 6pt;
      font-weight: 800;
      color: #92400e;
      background: #fef3c7;
      padding: 0.5px 3.5px;
      border-radius: 2.5px;
      border: 1px solid #fde68a;
    }

    .q-title {
      font-size: 8.8pt;
      font-weight: 800;
      color: #0f172a;
      margin: 0.5px 0;
      letter-spacing: -0.01em;
      line-height: 1.15;
    }

    .q-sub {
      font-size: 6.6pt;
      font-weight: 500;
      color: #475569;
      line-height: 1.15;
    }

    /* Snippet Card */
    .snippet-card {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 2.5px;
      padding: 1.5px 4px;
      margin-bottom: 2.5px;
      break-inside: avoid;
      page-break-inside: avoid;
    }

    .snippet-card-label {
      font-size: 5.5pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #64748b;
      margin-bottom: 1px;
      display: flex;
      align-items: center;
      gap: 2.5px;
    }

    .snippet-dot {
      width: 3.5px;
      height: 3.5px;
      border-radius: 50%;
      background: #ef4444;
      display: inline-block;
    }

    .q-snippet-img {
      display: block;
      max-width: 100%;
      max-height: 38px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 2px;
      margin: 0 auto;
    }

    .snippet-image-container-split {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 5px;
    }

    .q-snippet-img-split {
      max-width: 74%;
      max-height: 38px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 2px;
    }

    .snippet-fig-wrap {
      max-width: 24%;
      text-align: center;
    }

    .snippet-fig-tag {
      display: block;
      font-size: 5.5pt;
      font-weight: 700;
      color: #64748b;
      margin-bottom: 0.5px;
    }

    .q-snippet-fig-img {
      max-width: 100%;
      max-height: 36px;
      object-fit: contain;
      border: 1px solid #e2e8f0;
      border-radius: 2px;
      padding: 1px;
      background: #ffffff;
    }

    /* Steps Layout & 2-Column Pairing */
    .steps-row-2col {
      display: flex;
      gap: 5px;
      margin-bottom: 2px;
    }

    .steps-col-half {
      flex: 1;
      min-width: 0;
    }

    .steps-col-half .step-card {
      margin-bottom: 0;
      height: 100%;
    }

    /* Step Card */
    .step-card {
      margin-bottom: 2px;
      break-inside: auto;
      page-break-inside: auto;
    }

    .step-header {
      display: flex;
      align-items: center;
      gap: 3.5px;
      margin-bottom: 1px;
      break-after: avoid;
      page-break-after: avoid;
    }

    .step-pill {
      background: #1e3a8a;
      color: #ffffff;
      font-size: 5.5pt;
      font-weight: 800;
      padding: 0.5px 3px;
      border-radius: 2px;
      letter-spacing: 0.04em;
    }

    .step-title {
      font-size: 7.8pt;
      font-weight: 700;
      color: #0f172a;
    }

    .step-body {
      border-left: 1.5px solid #cbd5e1;
      padding-left: 5px;
      margin-left: 2px;
      font-size: 7.3pt;
      line-height: 1.3;
      color: #1e293b;
    }

    .step-body p {
      margin: 0.5px 0 1.5px 0;
    }

    .step-body ul {
      margin: 0.5px 0 1.5px 0;
      padding-left: 9px;
    }

    .step-body li {
      margin-bottom: 0.5px;
    }

    /* Math Blocks */
    .sol-math-block {
      margin: 0.5px 0;
      padding: 0.5px 2px;
      background: #f8fafc;
      border-radius: 2px;
      border: 1px solid #f1f5f9;
      overflow-x: hidden;
      break-inside: avoid;
      page-break-inside: avoid;
    }

    .step-body .katex-display {
      margin: 0.5px 0 !important;
    }

    /* Tables */
    .step-body table {
      width: 100%;
      border-collapse: collapse;
      margin: 1.5px 0;
      font-size: 6.8pt;
      line-height: 1.22;
      break-inside: avoid;
      page-break-inside: avoid;
    }

    .step-body th {
      background: #f1f5f9;
      color: #0f172a;
      font-weight: 700;
      border: 1px solid #cbd5e1;
      padding: 1px 3px;
      text-align: left;
    }

    .step-body td {
      border: 1px solid #cbd5e1;
      padding: 1px 3px;
      color: #334155;
    }

    /* Bottom Results Row: Side-by-Side Diagram & Final Answer Card */
    .bottom-results-row {
      display: flex;
      align-items: stretch;
      gap: 5px;
      margin-top: 2px;
      break-inside: avoid;
      page-break-inside: avoid;
    }

    .bottom-diagram-col {
      flex: 0 0 44%;
      max-width: 44%;
      display: flex;
      flex-direction: column;
    }

    .bottom-final-col {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
    }

    .bottom-results-row-full {
      margin-top: 2px;
      break-inside: avoid;
      page-break-inside: avoid;
    }

    /* Vector Diagrams */
    .sol-diagram-wrap, .sol-diagram-box {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 2.5px;
      padding: 1.5px 3px;
      margin: 0;
      text-align: center;
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
    }

    .sol-diagram-svg {
      display: block;
      margin: 0 auto;
      max-width: 98%;
      max-height: 54px;
    }

    .sol-diagram-caption {
      font-size: 5.8pt;
      font-weight: 600;
      color: #64748b;
      margin-top: 0.5px;
      display: block;
    }

    /* Final Answer Card */
    .final-answer-card {
      background: #f0fdf4;
      border: 1px solid #bbf7d0;
      border-left: 3px solid #16a34a;
      border-radius: 0 2.5px 2.5px 0;
      padding: 2.5px 5px;
      margin: 0;
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }

    .final-card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.5px;
    }

    .final-card-header-left {
      display: flex;
      align-items: center;
      gap: 3px;
    }

    .final-pill {
      background: #166534;
      color: #ffffff;
      font-size: 5.2pt;
      font-weight: 800;
      padding: 0.5px 2.5px;
      border-radius: 1.5px;
      letter-spacing: 0.04em;
    }

    .final-topic {
      font-size: 6.5pt;
      font-weight: 700;
      color: #166534;
    }

    .final-check-badge {
      font-size: 5.2pt;
      font-weight: 700;
      color: #15803d;
      background: #dcfce7;
      padding: 0.5px 2.5px;
      border-radius: 1.5px;
    }

    .final-list {
      list-style: none;
      padding-left: 0;
      margin: 0.5px 0 0 0;
      font-size: 7pt;
      color: #14532d;
      line-height: 1.28;
    }

    .final-list li {
      margin-bottom: 0.5px;
    }

    .final-bullet {
      color: #16a34a;
      font-weight: 800;
      margin-right: 2px;
    }
  </style>
</head>
<body>

  <!-- Top Document Header (Page 1 Only) -->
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

  <!-- Solutions Stream with Every Question Starting on a Fresh Page -->
  <main class="solutions-document">
    ${questionsHtml}
  </main>

</body>
</html>`;

const tempHtmlPath = '/tmp/sa2_2026_solutions_page_per_question.html';
fs.writeFileSync(tempHtmlPath, fullHtml, 'utf8');
console.log('✓ Clean page-per-question HTML generated:', tempHtmlPath, `(${fullHtml.length} bytes)`);

// Output PDF paths
const outputPdfPath = path.join(repoRoot, 'public', 'downloads', 'Structural_Analysis_2_2026_Master_Solutions.pdf');
const subjectPdfPath = path.join(repoRoot, 'subjects', 'sa-2', 'Structural_Analysis_2_2026_Master_Solutions.pdf');
const desktopPdfPath = '/Users/shrid/Desktop/Structural_Analysis_2_2026_Master_Solutions.pdf';
const desktopSa2PdfPath = '/Users/shrid/Desktop/sa2/Structural_Analysis_2_2026_Master_Solutions.pdf';
const artifactPdfPath = path.join(artifactDir, 'Structural_Analysis_2_2026_Master_Solutions.pdf');

// Ensure parent dirs exist
fs.mkdirSync(path.dirname(outputPdfPath), { recursive: true });
fs.mkdirSync(path.dirname(subjectPdfPath), { recursive: true });
fs.mkdirSync(path.dirname(artifactPdfPath), { recursive: true });
if (fs.existsSync('/Users/shrid/Desktop/sa2')) {
  fs.mkdirSync('/Users/shrid/Desktop/sa2', { recursive: true });
}

console.log('Compiling Master PDF with Google Chrome Headless...');
try {
  const chromeCmd = `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="${outputPdfPath}" "${tempHtmlPath}"`;
  execSync(chromeCmd, { stdio: 'inherit' });
  
  fs.copyFileSync(outputPdfPath, desktopPdfPath);
  fs.copyFileSync(outputPdfPath, subjectPdfPath);
  fs.copyFileSync(outputPdfPath, artifactPdfPath);
  if (fs.existsSync('/Users/shrid/Desktop/sa2')) {
    fs.copyFileSync(outputPdfPath, desktopSa2PdfPath);
  }
  console.log('✓ Successfully created Master PDF in all locations:');
  console.log('  1. ' + desktopPdfPath);
  console.log('  2. ' + desktopSa2PdfPath);
  console.log('  3. ' + outputPdfPath);
  console.log('  4. ' + subjectPdfPath);
  console.log('  5. ' + artifactPdfPath);
} catch (err) {
  console.error('Error running Chrome headless:', err);
  process.exit(1);
}
