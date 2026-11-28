/**
 * scripts/generate_sa1_grouped_pyq_pdf.js
 * Generates the space-optimized, topic-grouped Structural Analysis-I PYQ comparison PDF
 * combining all 69 enhanced full-question images (with figures) across 2026, 2025, 2024, 2023, and 2022.
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 1. Load base SA-1 question database and merge the 2024 paper questions
const questions = JSON.parse(fs.readFileSync('src/data/sa_1_questions.json', 'utf8'));
const q2024 = [
  { id: '2024-Q1a', year: '2024', q_no: 'Q.1 (a)', marks: 6, unit: 1, topic: 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames' },
  { id: '2024-Q1b', year: '2024', q_no: 'Q.1 (b)', marks: 8, unit: 2, topic: 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)' },
  { id: '2024-Q1b_OR', year: '2024', q_no: 'Q.1 (b) OR', marks: 8, unit: 1, topic: 'Method of Consistent Deformation (Propped Cantilever)' },
  { id: '2024-Q2', year: '2024', q_no: 'Q.2', marks: 14, unit: 3, topic: "Clapeyron's Three Moment Equation for Continuous Beams" },
  { id: '2024-Q2_OR_a', year: '2024', q_no: 'Q.2 OR (a)', marks: 4, unit: 2, topic: "Castigliano's Theorems (Strain Energy)" },
  { id: '2024-Q2_OR_b', year: '2024', q_no: 'Q.2 OR (b)', marks: 10, unit: 1, topic: 'Method of Consistent Deformation (Frame Analysis)' },
  { id: '2024-Q3a', year: '2024', q_no: 'Q.3 (a)', marks: 7, unit: 4, topic: 'Rolling Point Loads (Max BM & SF at Section)' },
  { id: '2024-Q3b', year: '2024', q_no: 'Q.3 (b)', marks: 7, unit: 4, topic: 'Influence Lines for Reactions, SF & BM in Beam' },
  { id: '2024-Q3c', year: '2024', q_no: 'Q.3 (c)', marks: 7, unit: 4, topic: 'Influence Line Diagrams for Forces in Bridge Truss' },
  { id: '2024-Q4a', year: '2024', q_no: 'Q.4 (a)', marks: 4, unit: 5, topic: 'Three-Hinged Parabolic Arch under Full UDL (Zero BM Proof)' },
  { id: '2024-Q4b', year: '2024', q_no: 'Q.4 (b)', marks: 10, unit: 5, topic: 'Three-Hinged Parabolic Arch (Reactions, Thrust, Radial Shear & Max BM)' },
  { id: '2024-Q5a', year: '2024', q_no: 'Q.5 (a)', marks: 4, unit: 5, topic: 'Cable Suspension Bridge Components (Neat Sketch)' },
  { id: '2024-Q5b', year: '2024', q_no: 'Q.5 (b)', marks: 10, unit: 5, topic: 'Suspension Bridge with Three-Hinged Stiffening Girder' },
  { id: '2024-Q5b_OR', year: '2024', q_no: 'Q.5 (b) OR', marks: 10, unit: 5, topic: 'Suspension Cable Stiffened by Three-Hinged Girder' }
];

const allQuestions = [...questions, ...q2024];
const qMap = {};
allQuestions.forEach(q => { qMap[q.id] = q; });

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

// 2. Space-Optimized Topic-Grouped Page Layout covering all 69 SA-1 questions (5 Papers)
const clusterPageLayouts = [
  {
    clusterId: 'sa1_static_kinematic_indeterminacy',
    title: 'Static and Kinematic Indeterminacy of Beams, Trusses & Frames',
    unit: 1,
    multiplier: '5x',
    frequency: '100% Guaranteed (5/5 Papers)',
    pages: [
      { qids: ['2026-Q1a', '2025-Q1a', '2024-Q1a'], subtitle: '2026, 2025 & 2024 Multi-Structure Indeterminacy Problems (Frames, Trusses & Beams) (6M)' },
      { qids: ['2023-Q1a', '2022-Q1a'], subtitle: '2023 & 2022 Multi-Structure Indeterminacy Problems (4M)' }
    ]
  },
  {
    clusterId: 'sa1_consistent_deformation_beams_frames',
    title: 'Method of Consistent Deformation (Propped Cantilevers, Continuous Beams & Frames)',
    unit: 1,
    multiplier: '4x',
    frequency: '80% High Probability (4/5 Papers)',
    pages: [
      { qids: ['2026-Q1b', '2026-Q1c_OR'], subtitle: '2026 Continuous Beam & Portal Frame Consistent Deformation Problems (8M)' },
      { qids: ['2025-Q2b', '2024-Q1b_OR', '2024-Q2_OR_b'], subtitle: '2025 & 2024 Propped Cantilever and Frame Consistent Deformation Problems (7M - 10M)' },
      { qids: ['2023-Q1b', '2023-Q1c_OR'], subtitle: '2023 Continuous Beam & Portal Frame Consistent Deformation Problems (10M)' }
    ]
  },
  {
    clusterId: 'sa1_strain_energy_least_work',
    title: "Strain Energy & Principle of Least Work (Castigliano's Second Theorem)",
    unit: 2,
    multiplier: '4x',
    frequency: '80% High Probability (4/5 Papers)',
    pages: [
      { qids: ['2026-Q2a', '2026-Q2b'], subtitle: '2026 Propped Beam & Portal Frame via Principle of Least Work (7M)' },
      { qids: ['2026-Q2c_OR', '2025-Q3a', '2025-Q4b', '2024-Q2_OR_a', '2022-Q2'], subtitle: "2026–2022 Castigliano's Theorems, Least Work Derivations & Portal Frame Analysis (3M - 14M)" }
    ]
  },
  {
    clusterId: 'sa1_truss_deflection_strain_energy',
    title: 'Deflection & Member Forces of Pin-Jointed Trusses (Unit Load Method)',
    unit: 2,
    multiplier: '4x',
    frequency: '80% High Probability (4/5 Papers)',
    pages: [
      { qids: ['2025-Q2a', '2025-Q4a'], subtitle: '2025 Truss Deflection & Indeterminate Truss Member Forces (7M)' },
      { qids: ['2024-Q1b', '2023-Q2c_OR'], subtitle: '2024 & 2023 Truss Member Forces Problems (8M - 10M)' },
      { qids: ['2023-Q2a', '2022-Q3'], subtitle: '2023 Lack of Fit / Temperature Notes & 2022 Vertical Truss Deflection (4M - 14M)' }
    ]
  },
  {
    clusterId: 'sa1_deflection_frames_lamp_post',
    title: 'Deflection of Rigid Bent Columns & Lamp Posts (Unit Load / Strain Energy)',
    unit: 2,
    multiplier: '2x',
    frequency: '40% Frequency (2/5 Papers)',
    pages: [
      { qids: ['2025-Q1b', '2022-Q1b'], subtitle: '2025 & 2022 Bent Column / Lamp Post Horizontal & Vertical Tip Deflection (8M - 10M)' }
    ]
  },
  {
    clusterId: 'sa1_three_moment_equation',
    title: "Clapeyron's Three Moment Equation for Continuous Beams",
    unit: 3,
    multiplier: '4x',
    frequency: '80% High Probability (4/5 Papers)',
    pages: [
      { qids: ['2026-Q3b_OR', '2025-Q3b', '2024-Q2'], subtitle: '2026, 2025 & 2024 Multi-Span Continuous Beam SFD & BMD Analysis (11M - 14M)' },
      { qids: ['2023-Q2b'], subtitle: '2023 Continuous Beam Three Moment Equation Analysis (10M)' }
    ]
  },
  {
    clusterId: 'sa1_moment_area_method',
    title: "Moment Area Method (Mohr's Theorems) for Indeterminate Beams",
    unit: 3,
    multiplier: '1x',
    frequency: '20% Frequency (1/5 Papers)',
    pages: [
      { qids: ['2026-Q3a'], subtitle: '2026 Fixed Beam SFD & BMD Analysis via Moment Area Method (14M)' }
    ]
  },
  {
    clusterId: 'sa1_moving_loads_max_bm_derivation',
    title: 'Maximum Bending Moment Under Moving UDL (Derivation & Criteria)',
    unit: 4,
    multiplier: '3x',
    frequency: '60% High Probability (3/5 Papers)',
    pages: [
      { qids: ['2025-Q5b', '2023-Q3b', '2022-Q4a'], subtitle: '2025, 2023 & 2022 Moving UDL Condition Derivations & Max BM/SF Numericals (7M)' }
    ]
  },
  {
    clusterId: 'sa1_rolling_point_loads_wheel_trains',
    title: 'Rolling Wheel Load Trains & Absolute Maximum Bending Moment',
    unit: 4,
    multiplier: '3x',
    frequency: '60% High Probability (3/5 Papers)',
    pages: [
      { qids: ['2026-Q4b', '2024-Q3a', '2023-Q3c'], subtitle: '2026 Multi-Wheel Train, 2024 Concentrated Loads & 2023 Moving Point Loads Theory (7M)' }
    ]
  },
  {
    clusterId: 'sa1_influence_line_diagrams_beams_girders',
    title: 'Influence Lines for Reactions, Shear Force & BM in Girders',
    unit: 4,
    multiplier: '3x',
    frequency: '60% High Probability (3/5 Papers)',
    pages: [
      { qids: ['2025-Q5a', '2024-Q3b', '2022-Q4b'], subtitle: '2025 Continuous Girder, 2024 Overhanging Beam & 2022 Hinged Beam ILD Problems (7M)' }
    ]
  },
  {
    clusterId: 'sa1_influence_line_diagrams_trusses',
    title: 'Influence Line Diagrams for Forces in Pin-Jointed Trusses',
    unit: 4,
    multiplier: '4x',
    frequency: '80% High Probability (4/5 Papers)',
    pages: [
      { qids: ['2026-Q4c_OR', '2024-Q3c'], subtitle: '2026 N-Type Truss & 2024 Bridge Truss Bottom-Chord Loaded ILD Problems (7M)' },
      { qids: ['2023-Q3a', '2022-Q5'], subtitle: '2023 Top-Chord Truss & 2022 Pratt/Warren Truss ILD Problems (7M - 14M)' }
    ]
  },
  {
    clusterId: 'sa1_three_hinged_parabolic_arches',
    title: 'Three-Hinged Parabolic Arches (Reactions, Thrust, Radial Shear & ILD)',
    unit: 5,
    multiplier: '5x',
    frequency: '100% Guaranteed (5/5 Papers)',
    pages: [
      { qids: ['2026-Q5c_OR', '2025-Q6a', '2025-Q6b', '2024-Q4a', '2024-Q4b'], subtitle: '2026, 2025 & 2024 Three-Hinged Parabolic Arch & ILD Questions (4M - 10M)' },
      { qids: ['2023-Q4b', '2022-Q7'], subtitle: '2023 & 2022 Half-UDL Three-Hinged Parabolic Arch Problems (10M - 14M)' }
    ]
  },
  {
    clusterId: 'sa1_three_hinged_semicircular_arches',
    title: 'Three-Hinged Semicircular Arches (Point Loads & Geometry)',
    unit: 5,
    multiplier: '1x',
    frequency: '20% Frequency (1/5 Papers)',
    pages: [
      { qids: ['2026-Q5a', '2026-Q5b'], subtitle: '2026 Temperature Change Short Note & Eccentric 3-Hinge Semicircular Arch (6M - 8M)' }
    ]
  },
  {
    clusterId: 'sa1_general_cable_theorem_behavior',
    title: 'General Cable Theorem & Mechanics of Flexible Cables',
    unit: 5,
    multiplier: '3x',
    frequency: '60% High Probability (3/5 Papers)',
    pages: [
      { qids: ['2025-Q7a', '2023-Q4a', '2022-Q8'], subtitle: '2025, 2023 & 2022 General Cable Theorem & Comprehensive Short Notes (4M - 14M)' }
    ]
  },
  {
    clusterId: 'sa1_suspension_bridges_stiffening_girders',
    title: 'Suspension Bridges with Three-Hinged Stiffening Girders',
    unit: 5,
    multiplier: '5x',
    frequency: '100% Guaranteed (5/5 Papers)',
    pages: [
      { qids: ['2026-Q4a', '2025-Q7b', '2024-Q5a', '2024-Q5b', '2024-Q5b_OR'], subtitle: '2026, 2025 & 2024 Suspension Bridge Cables & Three-Hinged Stiffening Girder Problems (4M - 10M)' },
      { qids: ['2023-Q5a', '2023-Q5c_OR', '2022-Q6b'], subtitle: '2023 & 2022 Suspension Bridge & Three-Hinged Girder Problems (4M - 10M)' }
    ]
  },
  {
    clusterId: 'sa1_cable_supports_different_levels',
    title: 'Cables Supported at Different Elevations',
    unit: 5,
    multiplier: '2x',
    frequency: '40% Frequency (2/5 Papers)',
    pages: [
      { qids: ['2025-Q8a', '2023-Q5b'], subtitle: '2025 & 2023 Unsymmetrical Suspension Cables with Supports at Different Levels (8M - 10M)' }
    ]
  },
  {
    clusterId: 'sa1_pulley_saddle_anchor_cables',
    title: 'Pulley and Saddle Supports for Suspension Bridge Towers',
    unit: 5,
    multiplier: '2x',
    frequency: '40% Frequency (2/5 Papers)',
    pages: [
      { qids: ['2025-Q8b', '2022-Q6a'], subtitle: '2025 & 2022 Tower Anchor Supports: Pulley and Saddle Analysis Notes (4M - 6M)' }
    ]
  }
];

// Verify all 69 questions are included
const includedSet = new Set();
clusterPageLayouts.forEach(c => c.pages.forEach(p => p.qids.forEach(id => includedSet.add(id))));
const missingQids = allQuestions.map(q => q.id).filter(id => !includedSet.has(id));
if (missingQids.length > 0) {
  throw new Error(`Missing questions in layout: ${missingQids.join(', ')}`);
}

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
    case '2022':
      return { bg: '#fef3c7', border: '#fde68a', text: '#b45309' };
    default:
      return { bg: '#f1f5f9', border: '#cbd5e1', text: '#475569' };
  }
}

function getRepClass(mult) {
  if (mult === '5x') return 'toc-rep-5x';
  if (mult === '4x') return 'toc-rep-4x';
  if (mult === '3x') return 'toc-rep-3x';
  if (mult === '2x') return 'toc-rep-2x';
  return 'toc-rep-1x';
}

let totalGeneratedPages = 1; // Cover page
clusterPageLayouts.forEach(c => { totalGeneratedPages += c.pages.length; });

let html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Structural Analysis-I • Topic-Grouped PYQ Comparison (2026–2022)</title>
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
    height: 281mm;
    min-height: 281mm;
    max-height: 281mm;
    page-break-after: always;
    page-break-inside: avoid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
  }
  .pdf-page:last-child {
    page-break-after: auto;
  }

  /* COVER PAGE */
  .cover-container {
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 3mm 3mm 2mm 3mm;
  }
  .cover-header {
    border-bottom: 2px solid #0f172a;
    padding-bottom: 9px;
    margin-bottom: 10px;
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
    font-size: 23px;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.2;
    margin: 0 0 4px 0;
  }
  .cover-subtitle {
    font-size: 12px;
    color: #475569;
    font-weight: 500;
    margin: 0;
  }
  .cover-meta-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 8px 0 12px 0;
  }
  .cover-meta-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 7px 10px;
  }
  .cover-meta-label {
    font-size: 8.5px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    font-weight: 600;
    color: #64748b;
  }
  .cover-meta-val {
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
    margin-top: 2px;
  }

  .toc-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 10px;
  }
  .toc-table th {
    background: #f1f5f9;
    color: #334155;
    text-align: left;
    padding: 4px 7px;
    font-weight: 700;
    font-size: 9px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    border-bottom: 1px solid #cbd5e1;
  }
  .toc-table td {
    padding: 3.5px 7px;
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
    font-size: 8.5px;
    font-weight: 700;
  }
  .toc-rep-5x { background: #dcfce7; color: #15803d; border: 1px solid #86efac; }
  .toc-rep-4x { background: #d1fae5; color: #047857; border: 1px solid #a7f3d0; }
  .toc-rep-3x { background: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }
  .toc-rep-2x { background: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
  .toc-rep-1x { background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }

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
  .group-title {
    font-size: 13px;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.2;
    margin: 1px 0 0 0;
  }
  .group-subtitle {
    font-size: 9.5px;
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

  /* CARDS CONTAINER */
  .cards-container {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    gap: 6px;
    min-height: 0;
    overflow: hidden;
  }
  .q-card {
    flex: 0 1 auto;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 5px 7px;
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
    padding-bottom: 3px;
    border-bottom: 1px solid #f1f5f9;
    margin-bottom: 3px;
    flex-shrink: 0;
  }
  .q-card-meta-left {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .q-year-pill {
    font-size: 9.5px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 10px;
    letter-spacing: 0.02em;
  }
  .q-no-badge {
    font-size: 11.5px;
    font-weight: 800;
    color: #0f172a;
  }
  .q-topic-hint {
    font-size: 9.5px;
    color: #64748b;
    font-weight: 500;
    max-width: 420px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .q-marks-pill {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    color: #1e293b;
    font-size: 9.5px;
    font-weight: 700;
    padding: 1px 7px;
    border-radius: 10px;
  }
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
    margin-top: 4px;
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

// COVER & TOC PAGE
html += `
<div class="pdf-page">
  <div class="cover-container">
    <div>
      <div class="cover-header">
        <div class="cover-overline">Department of Civil Engineering • Semester Examination Intelligence</div>
        <h1 class="cover-title">Structural Analysis - I (CE31007 / CE31005)</h1>
        <p class="cover-subtitle">Topic-Grouped PYQ Image Compendium • 5 Active Examination Papers (2026, 2025, 2024, 2023, 2022)</p>
      </div>

      <div class="cover-meta-grid">
        <div class="cover-meta-card">
          <div class="cover-meta-label">Total Verified Papers</div>
          <div class="cover-meta-val">5 Papers ('26, '25, '24, '23, '22)</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">Canonical Topic Clusters</div>
          <div class="cover-meta-val">${clusterPageLayouts.length} Core Subject Topics</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">Total PYQ Questions</div>
          <div class="cover-meta-val">${allQuestions.length} Verified PYQ Images</div>
        </div>
        <div class="cover-meta-card">
          <div class="cover-meta-label">High-Probability Multiplier</div>
          <div class="cover-meta-val">5x (100% Repetition Guarantee)</div>
        </div>
      </div>

      <h3 style="font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: #334155; margin: 8px 0 4px 0;">
        Index of Topic Clusters &amp; Combined Question Images
      </h3>

      <table class="toc-table">
        <thead>
          <tr>
            <th style="width: 24px;">#</th>
            <th style="width: 56px; white-space: nowrap;">Unit</th>
            <th>Topic Cluster Name</th>
            <th style="width: 62px; text-align: center; white-space: nowrap;">Frequency</th>
            <th style="width: 58px; text-align: center; white-space: nowrap;">Questions</th>
          </tr>
        </thead>
        <tbody>
`;

clusterPageLayouts.forEach((c, idx) => {
  const repClass = getRepClass(c.multiplier);
  const qCount = c.pages.reduce((acc, p) => acc + p.qids.length, 0);
  html += `
          <tr>
            <td style="font-weight: 700; color: #64748b;">${idx + 1}</td>
            <td style="white-space: nowrap;"><span style="font-weight: 700; color: #0f172a;">Unit ${c.unit}</span></td>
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
      <span class="pdf-footer-brand">Structural Analysis - I • Topic-Grouped PYQ Image Compendium</span>
      <span>Page 1 of ${totalGeneratedPages}</span>
    </div>
  </div>
</div>
`;

// CONTENT PAGES
let currentPageNumber = 1;

clusterPageLayouts.forEach((cluster, clusterIdx) => {
  const totalPagesInCluster = cluster.pages.length;
  const repClass = getRepClass(cluster.multiplier);

  cluster.pages.forEach((pageInfo, pageIdx) => {
    currentPageNumber++;

    html += `
<div class="pdf-page">
  <div class="group-header">
    <div class="group-header-left">
      <div class="group-header-badges">
        <span class="group-unit-badge">Unit ${cluster.unit}</span>
        <span class="group-num-badge">Group ${clusterIdx + 1} of ${clusterPageLayouts.length}</span>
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

  <div class="cards-container">
`;

    pageInfo.qids.forEach(qid => {
      const q = qMap[qid] || {};
      const yearBadge = getYearBadge(q.year || '2026');
      const snippetPath = `public/images/sa-1/snippets/${qid}.png`;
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
          <span class="q-marks-pill">${q.marks || 7} Marks</span>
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

  <div class="pdf-footer">
    <span class="pdf-footer-brand">Structural Analysis - I • Group ${clusterIdx + 1}: ${cluster.title}</span>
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

const htmlPath = '/tmp/sa1_grouped_pyq.html';
fs.writeFileSync(htmlPath, html, 'utf8');
console.log(`Generated HTML at ${htmlPath} (${Math.round(html.length / 1024)} KB), ${totalGeneratedPages} pages, ${includedSet.size} questions`);

const outPdfDesktop = '/Users/shrid/Desktop/Structural_Analysis_1_Grouped_PYQ_Comparison.pdf';
const outPdfDesktopSa = '/Users/shrid/Desktop/sa/Structural_Analysis_1_Grouped_PYQ_Comparison.pdf';
const outPdfPublic = 'public/downloads/Structural_Analysis_1_Grouped_PYQ_Comparison.pdf';

fs.mkdirSync('public/downloads', { recursive: true });

console.log('Rendering PDF via Headless Chrome...');
const chromeCmd = `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="${outPdfDesktop}" "${htmlPath}"`;
execSync(chromeCmd, { stdio: 'inherit' });

fs.copyFileSync(outPdfDesktop, outPdfPublic);
if (fs.existsSync(path.dirname(outPdfDesktopSa))) {
  fs.copyFileSync(outPdfDesktop, outPdfDesktopSa);
}

console.log(`Successfully compiled PDF (${totalGeneratedPages} pages) to:`);
console.log(`- ${outPdfDesktop}`);
console.log(`- ${outPdfDesktopSa}`);
console.log(`- ${outPdfPublic}`);
