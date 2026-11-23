import json
import re

with open('src/data/sa_2_questions.json') as f:
    qs = json.load(f)
q2026 = {q['id']: q for q in qs if str(q.get('year')) == '2026'}

def clean_html(h):
    h = re.sub(r'<div class="sol-diagram-box">[\s\S]*?</div>', '', h)
    h = re.sub(r'<div class="sol-diagram-wrap">[\s\S]*?</div>', '', h)
    h = re.sub(r'<div class="sol-step">', '', h)
    h = re.sub(r'</div>\s*</div>\s*$', '', h)
    return h.strip()

# Check Pattern B extraction
for qid in ['2026-Q2a', '2026-Q2b_OR', '2026-Q3a', '2026-Q3b', '2026-Q3b_OR', '2026-Q4a', '2026-Q4a_OR', '2026-Q5a_i', '2026-Q5_OR_i', '2026-Q5_OR_ii']:
    clean = clean_html(q2026[qid]['solution'])
    # Find all <div class="sol-item-row">\s*<span class="sol-item-num">(\d+)\.</span>...<span class="sol-item-title">([^<:]+?):?</span>
    matches = list(re.finditer(r'<span class="sol-item-num">(\d+)\.</span>\s*<div class="sol-item-content">\s*<span class="sol-item-title">([^<:]+?):?</span>', clean))
    print(f"{qid}: found {len(matches)} steps:")
    for m in matches:
        print(f"   Step {m.group(1)}: {m.group(2).strip()}")

