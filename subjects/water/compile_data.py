"""
Complete Verified Question Bank Dataset for Water & Wastewater Treatment Technologies
(CE 31703 / CE 31501 / Environmental Engineering - II)
Department of Civil Engineering & Applied Mechanics, SGSITS Indore.
Semester VI / III Year B.Tech (4YDC).

Archive contains all 147 verified questions across 6 examination papers:
  - April 2026 (25 questions - CE31703)
  - April 2025 (25 questions - CE31703)
  - April 2024 (25 questions - CE31703)
  - April 2023 (25 questions - CE-31703)
  - April 2022 (25 questions - CE-31703)
  - April 2019 (22 questions - CE-31501)
"""

import json
from pathlib import Path

_DIR = Path(__file__).resolve().parent

def _load_questions():
    year_files = [
        "questions_2026.json",
        "questions_2025.json",
        "questions_2024.json",
        "questions_2023.json",
        "questions_2022.json",
        "questions_2019.json",
    ]
    all_qs = []
    for fname in year_files:
        fpath = _DIR / fname
        if fpath.exists():
            with open(fpath, "r", encoding="utf-8") as f:
                all_qs.extend(json.load(f))

    canon_path = _DIR / "canonical_data.json"
    cluster_by_qid = {}
    if canon_path.exists():
        with open(canon_path, "r", encoding="utf-8") as f:
            clusters = json.load(f)
        for c in clusters:
            cid = c["id"]
            years = [str(y) for y in c.get("years", [])]
            mult = c.get("repeat_multiplier") or (f"{len(years)}x" if len(years) > 1 else "1x")
            freq = c.get("rep_frequency") or (f"{len(years)} of 6 Papers" if len(years) > 1 else "1 of 6 Papers")
            for qid in c.get("questions", []):
                cluster_by_qid[qid] = (cid, years, mult, freq)

    for q in all_qs:
        qid = q["id"]
        if qid in cluster_by_qid:
            cid, years, mult, freq = cluster_by_qid[qid]
            q["cluster_id"] = cid
            q["repeat_years"] = years
            q["repeat_multiplier"] = mult
            q["rep_frequency"] = freq
            q["repeated"] = len(years) > 1
        else:
            q["cluster_id"] = None
            q["repeat_years"] = [str(q["year"])]
            q["repeat_multiplier"] = "1x"
            q["rep_frequency"] = "1 of 6 Papers"
            q["repeated"] = False

    return all_qs

questions = _load_questions()
