const fs = require('fs');
const questions = JSON.parse(fs.readFileSync('src/data/sa_2_questions.json', 'utf8'));
const q2026 = questions.filter(q => String(q.year) === '2026');

function parseQuestionToSteps(q) {
  let clean = q.solution.replace(/<div class="sol-diagram-box">[\s\S]*?<\/div>/g, "")
                        .replace(/<div class="sol-diagram-wrap">[\s\S]*?<\/div>/g, "")
                        .trim();

  // If question has comparison table (Q2a or Q3a)
  if (q.id === '2026-Q2a' || q.id === '2026-Q3a') {
    return [
      {
        num: 1,
        title: "Theoretical Principles & Analytical Duality",
        body: q.id === '2026-Q2a' 
          ? "The Force Method (Flexibility) treats redundant internal forces or reaction components as the primary unknowns, enforcing geometric compatibility at releases. The Displacement Method (Stiffness) treats unknown joint translations and rotations as primary unknowns, enforcing nodal equilibrium at clamped degrees of freedom."
          : "Flexibility and Stiffness methods form an exact mathematical dual pair governed by the inverse relation $[K] = [F]^{-1}$. While flexibility equations represent deformation compatibility under applied actions, stiffness equations represent joint equilibrium under applied nodal displacements."
      },
      {
        num: 2,
        title: "Comprehensive 6-Point Comparison Matrix",
        body: clean
      },
      {
        num: 3,
        title: "Engineering Selection & Modern FEA Implementation",
        body: q.id === '2026-Q2a'
          ? "The Displacement Method is the universal standard for all modern structural analysis software (STAAD.Pro, SAP2000, ANSYS) because joint degrees of freedom are kinematically uncoupled and can be assembled directly element-by-element without requiring human selection of determinate primary release systems."
          : "Due to localized nodal connectivity, the global stiffness matrix $[K]$ is banded, symmetric, and positive-definite, enabling efficient sparse Cholesky factorization. Flexibility matrices, by contrast, are fully populated and computationally cumbersome for multi-story or large-scale structures."
      }
    ];
  }

  // General questions with numbered list items:
  // Regex to extract <li><span class="sol-item-num">(\d+)\.</span>\s*<strong>(.*?)</strong>([\s\S]*?)(?=<li><span class="sol-item-num">|</ul>|$)
  const steps = [];
  const regex = /<li><span class="sol-item-num">(\d+)\.<\/span>\s*<strong>(.*?)<\/strong>([\s\S]*?)(?=<li><span class="sol-item-num">|<\/ul>|$)/g;
  let match;
  while ((match = regex.exec(clean)) !== null) {
    const num = parseInt(match[1]);
    let title = match[2].replace(/:$/, '').trim();
    let body = match[3].trim();
    // Clean trailing </li>, </ul>, </div>
    body = body.replace(/<\/li>\s*$/, '').replace(/<\/ul>\s*$/, '').trim();
    steps.push({ num, title, body });
  }

  return steps;
}

q2026.forEach(q => {
  const steps = parseQuestionToSteps(q);
  console.log(`${q.id} (${q.marks}M): generated ${steps.length} steps`);
  steps.slice(0, 3).forEach(s => console.log(`   Step ${s.num}: ${s.title}`));
});
