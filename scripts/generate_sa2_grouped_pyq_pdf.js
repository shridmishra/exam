/**
 * scripts/generate_sa2_grouped_pyq_pdf.js
 * Generates the space-optimized, topic-grouped Structural Analysis-II PYQ comparison PDF.
 * Adheres strictly to user instructions:
 * - Fill 100% of each page (ZERO wasted space, NO large white voids)
 * - Flexible auto-expanding cards that utilize all vertical and horizontal page space
 * - Similar/repeating questions grouped strictly together by canonical topic
 * - In each page, keep their group only
 * - 4-mark and short questions packed 3-5 per page; 14-mark problems packed 2-3 per page
 * - High-contrast, clean 2025 scans
 * - Clean headers with Year, Question number, and Marks
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 1. Load canonical clusters and question database
const canonical = JSON.parse(fs.readFileSync('src/data/sa_2_canonical.json', 'utf8'));
const questions = JSON.parse(fs.readFileSync('src/data/sa_2_questions.json', 'utf8'));
const qMap = {};
questions.forEach(q => { qMap[q.id] = q; });

// Helper to encode image to base64
function getBase64Image(relPath) {
  const fullPath = path.join(process.cwd(), relPath.replace(/^\//, ''));
  if (!fs.existsSync(fullPath)) {
    console.error(`Warning: Missing file ${fullPath}`);
    return '';
  }
  const ext = path.extname(fullPath).toLowerCase().replace('.', '');
  const mime = ext === 'jpg' || ext === 'jpeg' ? 'image/jpeg' : 'image/png';
  const data = fs.readFileSync(fullPath).toString('base64');
  return `data:${mime};base64,${data}`;
}

// 2. High-Density, Space-Optimized Page Layout
// Every page is packed to capacity with zero empty white void.
const clusterPageLayouts = [
  // -------------------------------------------------------------
  // Group 1: Two-Hinged Parabolic Arch (6 Qs -> 2 Pages)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_two_hinged_parabolic_arch',
    title: 'Two-Hinged Parabolic Arch (Horizontal Thrust, Normal Thrust, Radial Shear & Max BM)',
    unit: 1,
    multiplier: '4x',
    frequency: '100% Guaranteed (4/4 Papers)',
    pages: [
      { qids: ['2026-Q1d', '2026-Q1d_OR', '2025-Q2c'], subtitle: '2026 & 2025 Problem Formulations: Thrust, Shear & Section Rise (7M - 8M)' },
      { qids: ['2025-Q2c_OR', '2024-Q3', '2023-Q3'], subtitle: '2025 (OR), 2024 & 2023 Examination Problems with Full Arch Diagrams (8M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 2: Semicircular Arch Formulations & Thrust (5 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_semicircular_arch',
    title: 'Two-Hinged Semicircular Arch (Point Loads, UDL & Reaction Locus)',
    unit: 1,
    multiplier: '2x',
    frequency: '50% Frequency (2/4 Papers)',
    pages: [
      { qids: ['2026-Q1a', '2026-Q1b', '2026-Q1c', '2025-Q2a', '2025-Q2b'], subtitle: 'Complete Cross-Year Semicircular Arch Questions & Thrust Derivations (2M - 4M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 3: Moment Distribution & Kani\'s Method for Frames (6 Qs -> 2 Pages)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_moment_distribution_frame',
    title: "Moment Distribution & Kani's Method for Rigid Frames & Beams",
    unit: 2,
    multiplier: '4x',
    frequency: '100% Guaranteed (4/4 Papers)',
    pages: [
      { qids: ['2026-Q2b', '2025-Q1a', '2025-Q1b_mdm', '2025-Q1b_kani'], subtitle: "2026 Rigid Frame & 2025 Solutions: Fixed End Moments, MDM & Kani's Method (4M - 12M)" },
      { qids: ['2024-Q2', '2023-Q2'], subtitle: '2024 & 2023 Sway Portal Frames with Column Side Loads and UDL (14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 4: Slope Deflection Method for Frames (4 Qs -> 2 Pages)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_slope_deflection_method',
    title: 'Slope Deflection Method for Frames & Support Settlement',
    unit: 2,
    multiplier: '4x',
    frequency: '100% Guaranteed (4/4 Papers)',
    pages: [
      { qids: ['2026-Q2b_OR', '2025-Q1b_sdm'], subtitle: '2026 Continuous Beam Settlement & 2025 Rigid Portal Frame Analysis (10M - 12M)' },
      { qids: ['2024-Q1', '2023-Q1'], subtitle: '2024 & 2023 Rigid Portal Frames with Transverse Beam Loads & Column UDL (14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 5: Flexibility Matrix Method for Continuous Beams & Frames (3 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_flexibility_matrix_beams',
    title: 'Flexibility Matrix Method for Continuous Beams & Frames',
    unit: 3,
    multiplier: '3x',
    frequency: '75% High Probability (3/4 Papers)',
    pages: [
      { qids: ['2026-Q3b_OR', '2024-Q4', '2023-Q4'], subtitle: 'Complete Cross-Year Flexibility Matrix Continuous Beams & Support Settlement (10M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 6: Stiffness Matrix Method for Continuous Beams (2 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_stiffness_matrix_method',
    title: 'Stiffness Matrix Method for Continuous Beams',
    unit: 3,
    multiplier: '2x',
    frequency: '50% Frequency (2/4 Papers)',
    pages: [
      { qids: ['2026-Q3b', '2025-Q3'], subtitle: 'Complete Cross-Year Stiffness Matrix Formulations & Beam Displacements (10M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 7: Flexibility vs Stiffness Matrix Method Comparison (3 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_matrix_comparisons',
    title: 'Flexibility vs Stiffness Matrix Method Comparison & Matrix Symmetry',
    unit: 3,
    multiplier: '3x',
    frequency: '75% High Probability (3/4 Papers)',
    pages: [
      { qids: ['2026-Q3a', '2024-Q8b', '2023-Q8b'], subtitle: 'Complete Cross-Year Comparative Matrix Theory & Symmetry Principles (4M - 6M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 8: Column Analogy Method for Portal Frames (3 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_column_analogy',
    title: 'Column Analogy Method for Portal Frames',
    unit: 3,
    multiplier: '3x',
    frequency: '75% High Probability (3/4 Papers)',
    pages: [
      { qids: ['2025-Q3_OR', '2024-Q5', '2023-Q5'], subtitle: 'Complete Cross-Year Column Analogy Portal Frames under Distributed & Concentrated Loads (14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 9: Influence Line Diagrams for Continuous Beams (4 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_ild_continuous_beams',
    title: 'Influence Line Diagrams for Continuous Beams (Müller-Breslau Principle)',
    unit: 4,
    multiplier: '4x',
    frequency: '100% Guaranteed (4/4 Papers)',
    pages: [
      { qids: ['2026-Q4a_OR', '2025-Q4b', '2024-Q6', '2023-Q6'], subtitle: 'Complete Cross-Year Reaction & Bending Moment ILDs at 1.5m / 2m Intervals (10M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 10: Influence Line Diagrams for Two-Hinged Arches (3 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_ild_arches',
    title: 'Influence Line Diagrams for Two-Hinged Arches',
    unit: 4,
    multiplier: '2x',
    frequency: '50% Frequency (2/4 Papers)',
    pages: [
      { qids: ['2026-Q4a', '2025-Q4a', '2025-Q4b_OR'], subtitle: 'Complete Cross-Year Parabolic & Semicircular Arch Influence Line Diagrams (4M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 11: Shape Factor & Plastic Modulus for Sections (4 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_shape_factor_sections',
    title: 'Shape Factor & Plastic Modulus for Structural Sections',
    unit: 5,
    multiplier: '3x',
    frequency: '75% High Probability (3/4 Papers)',
    pages: [
      { qids: ['2026-Q5a_i', '2026-Q5_OR_i', '2025-Q5_ii', '2024-Q7b'], subtitle: 'Complete Cross-Year Section Modulus, Hollow Box Section & Plastic Zone Length (4M - 7M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 12: Plastic Collapse Load Analysis of Portal Frames (4 Qs -> 2 Pages)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_plastic_collapse_frames',
    title: 'Plastic Collapse Load Analysis of Portal Frames',
    unit: 5,
    multiplier: '4x',
    frequency: '100% Guaranteed (4/4 Papers)',
    pages: [
      { qids: ['2026-Q5a_ii', '2025-Q5_i', '2024-Q7a'], subtitle: '2026 & 2025 Collapse Mechanisms & 2024 ISLB 300 Beam Section (7M - 10M)' },
      { qids: ['2023-Q7'], subtitle: '2023 Collapse Load Analysis for Portal / Gable Frame with Complete Kinematic Mechanisms (14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 13: Force Method vs Displacement Method (2 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_force_vs_displacement',
    title: 'Force Method vs Displacement Method (Direct vs Iterative Analysis)',
    unit: 2,
    multiplier: '2x',
    frequency: '50% Frequency (2/4 Papers)',
    pages: [
      { qids: ['2026-Q2a', '2025-Q5_OR'], subtitle: 'Complete Cross-Year Comparison & Comprehensive Technical Short Notes (4M - 14M)' }
    ]
  },

  // -------------------------------------------------------------
  // Group 14: Finite Element Method Formulation (3 Qs -> 1 Page!)
  // -------------------------------------------------------------
  {
    clusterId: 'sa2_fem_formulation',
    title: 'Finite Element Method (Concepts, Steps & Applications)',
    unit: 5,
    multiplier: '3x',
    frequency: '75% High Probability (3/4 Papers)',
    pages: [
      { qids: ['2026-Q5_OR_ii', '2024-Q8a', '2023-Q8a'], subtitle: 'Complete Cross-Year FEM Systematic Steps & Engineering Formulation (8M - 10M)' }
    ]
  }
];

// Helper to get year badge style
function getYearBadge(year) {
  switch (String(year)) {
    case '2026':
      return { bg: '#eaf4ed', border: '#bbf7d0', text: '#15803d' };
    case '2025':
      return { bg: '#ecfdf5', border: '#a7f3d0', text: '#065f46' };
    case '2024':
      return { bg: '#e0f2fe', border: '#bae6fd', text: '#0369a1' };
    case '2023':
      return { bg: '#ede9fe', border: '#ddd6fe', text: '#5b21b6' };
    default:
      return { bg: '#f1f5f9', border: '#cbd5e1', text: '#475569' };
  }
}

// 3. Generate HTML
let totalGeneratedPages = 1; // 1 for cover
clusterPageLayouts.forEach(c => { totalGeneratedPages += c.pages.length; });

let html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Structural Analysis-II • Topic-Grouped PYQ Comparison</title>
<style>
  @page {
    size: A4 portrait;
    margin: 8mm 10mm 8mm 10mm;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }
  body {
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    background: #ffffff;
    font-size: 11.5px;
    line-height: 1.35;
  }
  .pdf-page {
    width: 100%;
    height: 100%;
    min-height: 281mm;
    max-height: 281mm;
    page-break-after: always;
    page-break-inside: avoid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-sizing: border-box;
    position: relative;
    overflow: hidden;
  }
  
  /* COVER PAGE */
  .cover-container {
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 4mm 4mm 2mm 4mm;
  }
  .cover-header {
    border-bottom: 2px solid #0f172a;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }
  .cover-overline {
    font-size: 9.5px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 700;
    color: #0369a1;
    margin-bottom: 4px;
  }
  .cover-title {
    font-size: 24px;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.2;
    margin: 0 0 4px 0;
  }
  .cover-subtitle {
    font-size: 12.5px;
    color: #475569;
    font-weight: 500;
    margin: 0;
  }
  .cover-meta-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 10px 0 14px 0;
  }
  .cover-meta-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 7px 10px;
  }
  .cover-meta-label {
    font-size: 9px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    font-weight: 600;
    color: #64748b;
  }
  .cover-meta-val {
    font-size: 13.5px;
    font-weight: 700;
    color: #0f172a;
    margin-top: 2px;
  }
  
  .toc-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 10.5px;
  }
  .toc-table th {
    background: #f1f5f9;
    color: #334155;
    text-align: left;
    padding: 4px 8px;
    font-weight: 700;
    font-size: 9.5px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    border-bottom: 1px solid #cbd5e1;
  }
  .toc-table td {
    padding: 4px 8px;
    border-bottom: 1px solid #f1f5f9;
    color: #1e293b;
  }
  .toc-table tr:nth-child(even) td {
    background: #fafafa;
  }
  .toc-rep-tag {
    display: inline-block;
    padding: 1px 6px;
    border-radius: 10px;
    font-size: 9px;
    font-weight: 700;
  }
  .toc-rep-4x { background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }
  .toc-rep-3x { background: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }
  .toc-rep-2x { background: #fef3c7; color: #b45309; border: 1px solid #fde68a; }

  /* GROUP HEADER ON CONTENT PAGES */
  .group-header {
    border-bottom: 1.5px solid #0f172a;
    padding-bottom: 3px;
    margin-bottom: 5px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    flex-shrink: 0;
  }
  .group-header-left {
    flex: 1;
  }
  .group-header-badges {
    display: flex;
    gap: 5px;
    align-items: center;
    margin-bottom: 2px;
  }
  .group-unit-badge {
    background: #0f172a;
    color: #ffffff;
    font-size: 8.5px;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }
  .group-num-badge {
    background: #f1f5f9;
    color: #475569;
    font-size: 9px;
    font-weight: 600;
    padding: 1px 5px;
    border-radius: 3px;
    border: 1px solid #e2e8f0;
  }
  .group-freq-badge {
    font-size: 9px;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 10px;
  }
  .group-title {
    font-size: 13.5px;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.2;
    margin: 1px 0 0 0;
  }
  .group-subtitle {
    font-size: 10px;
    color: #64748b;
    font-weight: 500;
    margin-top: 1px;
  }
  .group-header-right {
    text-align: right;
    font-size: 9.5px;
    font-weight: 700;
    color: #475569;
    white-space: nowrap;
    padding-left: 10px;
  }
  
  /* CARDS CONTAINER - FULL VERTICAL SPACE UTILIZATION */
  .cards-container {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 5px;
    min-height: 0;
    overflow: hidden;
  }
  
  .q-card {
    flex: 1;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 3px 5px 4px 5px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    min-height: 0;
    overflow: hidden;
  }
  .q-card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 2px;
    border-bottom: 1px solid #f1f5f9;
    margin-bottom: 2px;
    flex-shrink: 0;
  }
  .q-card-meta-left {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .q-year-pill {
    font-size: 10px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 10px;
    letter-spacing: 0.02em;
  }
  .q-no-badge {
    font-size: 12px;
    font-weight: 800;
    color: #0f172a;
  }
  .q-topic-hint {
    font-size: 10px;
    color: #64748b;
    font-weight: 500;
    max-width: 440px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .q-marks-pill {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    color: #1e293b;
    font-size: 10px;
    font-weight: 700;
    padding: 1px 7px;
    border-radius: 10px;
  }

  /* IMAGE CONTAINER & SIZING - FULL ADAPTIVE FIT */
  .q-img-wrap {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 0;
    overflow: hidden;
    width: 100%;
  }
  .q-img {
    max-width: 100%;
    max-height: 100%;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
    margin: 0 auto;
  }

  /* PAGE FOOTER */
  .pdf-footer {
    border-top: 1px solid #e2e8f0;
    padding-top: 3px;
    margin-top: 3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 8.5px;
    color: #94a3b8;
    font-weight: 500;
    flex-shrink: 0;
  }
  .pdf-footer-brand {
    font-weight: 700;
    color: #475569;
  }
</style>
</head>
<body>
`;

// -------------------------------------------------------------
// RENDER COVER & TOC PAGE (Page 1)
// -------------------------------------------------------------
html += `
<div class="pdf-page">
  <div class="cover-container">
    <div>
      <div class="cover-header">
        <div class="cover-overline">Department of Civil Engineering • Semester Examination Intelligence</div>
        <h1 class="cover-title">Structural Analysis - II (CE31505 / CE31504)</h1>
        <p class="cover-subtitle">Topic-Grouped PYQ Question Comparison • 4 Active Examination Papers (2026, 2025, 2024, 2023)</p>
      </div>

      <div class="cover-meta-grid">
        <div class="cover-meta-card">
          <div class="cover-meta-label">Total Verified Papers</div>
          <div class="cover-meta-val">4 Papers (2026, \'25, \'24, \'23)</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">Canonical Topic Clusters</div>
          <div class="cover-meta-val">14 Core Subject Topics</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">Total PYQ Questions</div>
          <div class="cover-meta-val">52 Verified PYQ Questions</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">High-Probability Multiplier</div>
          <div class="cover-meta-val">4x (100% Repetition Guarantee)</div>
        </div>
      </div>

      <h3 style="font-size: 11.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: #334155; margin: 10px 0 5px 0;">
        Index of Topic Clusters & Repeating Examination Questions
      </h3>

      <table class="toc-table">
        <thead>
          <tr>
            <th style="width: 25px;">#</th>
            <th style="width: 45px;">Unit</th>
            <th>Topic Cluster Name</th>
            <th style="width: 60px; text-align: center;">Frequency</th>
            <th style="width: 50px; text-align: center;">Questions</th>
          </tr>
        </thead>
        <tbody>
`;

clusterPageLayouts.forEach((c, idx) => {
  const repClass = c.multiplier === '4x' ? 'toc-rep-4x' : (c.multiplier === '3x' ? 'toc-rep-3x' : 'toc-rep-2x');
  const qCount = c.pages.reduce((acc, p) => acc + p.qids.length, 0);
  html += `
          <tr>
            <td style="font-weight: 700; color: #64748b;">${idx + 1}</td>
            <td><span style="font-weight: 700; color: #0f172a;">Unit ${c.unit}</span></td>
            <td><strong>${c.title}</strong></td>
            <td style="text-align: center;"><span class="toc-rep-tag ${repClass}">${c.multiplier}</span></td>
            <td style="text-align: center; font-weight: 700;">${qCount} Qs</td>
          </tr>
  `;
});

html += `
        </tbody>
      </table>
    </div>

    <div class="pdf-footer">
      <span class="pdf-footer-brand">Structural Analysis - II • Topic-Grouped PYQ Question Bank</span>
      <span>Page 1 of ${totalGeneratedPages}</span>
    </div>
  </div>
</div>
`;

// -------------------------------------------------------------
// RENDER CLUSTER PAGES (Pages 2 through totalGeneratedPages)
// -------------------------------------------------------------
let currentPageNumber = 1;

clusterPageLayouts.forEach((cluster, clusterIdx) => {
  const totalPagesInCluster = cluster.pages.length;
  const repClass = cluster.multiplier === '4x' ? 'toc-rep-4x' : (cluster.multiplier === '3x' ? 'toc-rep-3x' : 'toc-rep-2x');

  cluster.pages.forEach((pageInfo, pageIdx) => {
    currentPageNumber++;

    html += `
<div class="pdf-page">
  <!-- GROUP TOP HEADER -->
  <div class="group-header">
    <div class="group-header-left">
      <div class="group-header-badges">
        <span class="group-unit-badge">Unit ${cluster.unit}</span>
        <span class="group-num-badge">Group ${clusterIdx + 1} of 14</span>
        <span class="toc-rep-tag ${repClass}">${cluster.multiplier} Repeat</span>
        <span style="font-size: 9px; color: #64748b; font-weight: 600;">${cluster.frequency}</span>
      </div>
      <div class="group-title">${cluster.title}</div>
      <div class="group-subtitle">${pageInfo.subtitle}</div>
    </div>
    <div class="group-header-right">
      <span>Part ${pageIdx + 1} of ${totalPagesInCluster}</span>
    </div>
  </div>

  <!-- CARDS CONTAINER - AUTO-FILL PAGE HEIGHT -->
  <div class="cards-container">
`;

    pageInfo.qids.forEach(qid => {
      const q = qMap[qid] || {};
      const yearBadge = getYearBadge(q.year || '2026');
      const snippetPath = `public/images/sa-2/snippets/${qid}.png`;
      const base64Img = getBase64Image(snippetPath);

      html += `
    <div class="q-card">
      <div class="q-card-header">
        <div class="q-card-meta-left">
          <span class="q-year-pill" style="background: ${yearBadge.bg}; border: 1px solid ${yearBadge.border}; color: ${yearBadge.text};">
            ${q.year || '2026'} Paper
          </span>
          <span class="q-no-badge">${q.q_no || qid}</span>
          <span class="q-topic-hint">${q.topic || ''}</span>
        </div>
        <div>
          <span class="q-marks-pill">${q.marks || 14} Marks</span>
        </div>
      </div>
      <div class="q-img-wrap">
        <img class="q-img" src="${base64Img}" alt="${qid} Question Snippet" />
      </div>
    </div>
`;
    });

    html += `
  </div>

  <!-- FOOTER -->
  <div class="pdf-footer">
    <span class="pdf-footer-brand">Structural Analysis - II • Group ${clusterIdx + 1}: ${cluster.title}</span>
    <span>Page ${currentPageNumber} of ${totalGeneratedPages}</span>
  </div>
</div>
`;
  });
});

html += `
</body>
</html>
`;

// 4. Save HTML to temporary file
const htmlPath = '/tmp/sa2_grouped_pyq.html';
fs.writeFileSync(htmlPath, html, 'utf8');
console.log(`Generated HTML at ${htmlPath} (${Math.round(html.length / 1024)} KB)`);

// 5. Render PDF using headless Chrome
const outPdfDesktop = '/Users/shrid/Desktop/Structural_Analysis_2_Grouped_PYQ_Comparison.pdf';
const outPdfPublic = 'public/downloads/Structural_Analysis_2_Grouped_PYQ_Comparison.pdf';

fs.mkdirSync('public/downloads', { recursive: true });

console.log('Rendering PDF via Headless Chrome...');
const chromeCmd = `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="${outPdfDesktop}" "${htmlPath}"`;
execSync(chromeCmd, { stdio: 'inherit' });

// Also mirror to public/downloads/
fs.copyFileSync(outPdfDesktop, outPdfPublic);

console.log(`Successfully compiled PDF to:`);
console.log(`- ${outPdfDesktop}`);
console.log(`- ${outPdfPublic}`);
