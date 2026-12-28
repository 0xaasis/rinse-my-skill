#!/usr/bin/env python3
"""Audit a folder of skill folders and print aggregate numbers.

Usage: python3 tools/audit_library.py path/to/skills
Each immediate subfolder counts as one skill. Only aggregates print,
never skill content.
"""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rinsemyskill as r


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    root = Path(argv[1])
    skills = sorted(p for p in root.iterdir() if p.is_dir())
    grades, categories = Counter(), Counter()
    files = flagged_lines = clean = 0
    scores = []
    for skill in skills:
        found_files, findings = r.scan_path(skill)
        files += len(found_files)
        value = r.effective_score(skill, findings)
        scores.append(value)
        grades[r.grade(value)] += 1
        instruction = [f for f in findings
                       if f.get("severity", "instruction") == "instruction"]
        flagged_lines += len(instruction)
        if not instruction:
            clean += 1
        categories.update(f["category"] for f in instruction)
    print(json.dumps({
        "skills": len(skills), "files": files, "clean": clean,
        "with_flags": len(skills) - clean, "flagged_lines": flagged_lines,
        "mean_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "grades": dict(sorted(grades.items())),
        "categories": dict(categories.most_common()),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
