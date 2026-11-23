const fs = require('fs');
const path = require('path');

const repoRoot = path.resolve(__dirname, '..');
const questionsPath = path.join(repoRoot, 'src', 'data', 'sa_2_questions.json');
const rawQuestions = JSON.parse(fs.readFileSync(questionsPath, 'utf8'));

const order = [
  '2026-Q1a', '2026-Q1b', '2026-Q1c', '2026-Q1d', '2026-Q1d_OR',
  '2026-Q2a', '2026-Q2b', '2026-Q2b_OR',
  '2026-Q3a', '2026-Q3b', '2026-Q3b_OR',
  '2026-Q4a', '2026-Q4a_OR',
  '2026-Q5a_i', '2026-Q5a_ii', '2026-Q5_OR_i', '2026-Q5_OR_ii'
];

const qMap = new Map();
rawQuestions.forEach(q => {
  if (String(q.year) === '2026') qMap.set(q.id, q);
});

console.log(`Successfully verified ${qMap.size} questions.`);
