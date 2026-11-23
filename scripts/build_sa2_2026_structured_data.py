import json
import re
from pathlib import Path
import sys

repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root / 'scripts'))
import sa2_diagrams_2026_minimal as min_diags

minimal_diagrams = min_diags.get_all_diagrams()

with open(repo_root / 'src' / 'data' / 'sa_2_questions.json', 'r', encoding='utf-8') as f:
    raw_questions = json.load(f)

q2026_map = {q['id']: q for q in raw_questions if str(q.get('year')) == '2026'}

unit_titles = {
    1: 'Unit 1: Arches (Two-Hinged Semicircular & Parabolic)',
    2: 'Unit 2: Slope Deflection & Moment Distribution Methods',
    3: 'Unit 3: Matrix Methods of Structural Analysis (Flexibility & Stiffness)',
    4: 'Unit 4: Influence Line Diagrams & Müller-Breslau Principle',
    5: 'Unit 5: Plastic Analysis of Structures & Shape Factors'
}

order = [
    '2026-Q1a', '2026-Q1b', '2026-Q1c', '2026-Q1d', '2026-Q1d_OR',
    '2026-Q2a', '2026-Q2b', '2026-Q2b_OR',
    '2026-Q3a', '2026-Q3b', '2026-Q3b_OR',
    '2026-Q4a', '2026-Q4a_OR',
    '2026-Q5a_i', '2026-Q5a_ii', '2026-Q5_OR_i', '2026-Q5_OR_ii'
]

# Load titles and final answers
import build_sa2_2026_structured_json as meta
final_answers = meta.final_answers_db
subtitles = meta.subtitles_db

def clean_content(html):
    # Remove old diagram wrappers
    h = re.sub(r'<div class="sol-diagram-box">[\s\S]*?</div>', '', html)
    h = re.sub(r'<div class="sol-diagram-wrap">[\s\S]*?</div>', '', h)
    # Remove redundant wrapper divs
    h = re.sub(r'</?div[^>]*>', '', h)
    h = re.sub(r'</?span class="sol-[^"]*"[^>]*>', '', h)
    h = re.sub(r'</?span class="example-tag"[^>]*>', '', h)
    h = re.sub(r'</?span>', '', h)
    return h.strip()

print("Script template ready.")
