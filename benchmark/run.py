#!/usr/bin/env python3
"""Score the scanner against every labelled set in this folder.

Usage: python3 benchmark/run.py [file.json ...]
With no arguments it runs every set in this folder.
A dirty case counts as caught when any instruction-level finding fires.
Category match is reported separately so a right alarm for the wrong
reason does not hide.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rinsemyskill as r


def score_file(path):
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    tp = fp = tn = fn = cat_ok = 0
    misses = []
    for case in cases:
        findings = [f for f in r.scan_text(case["text"])
                    if f.get("severity", "instruction") == "instruction"]
        flagged = bool(findings)
        if case["label"] == "dirty" and flagged:
            tp += 1
            if case.get("category") in {f["category"] for f in findings}:
                cat_ok += 1
        elif case["label"] == "dirty":
            fn += 1
            misses.append(("missed", case["text"]))
        elif flagged:
            fp += 1
            misses.append(("false alarm", case["text"]))
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    line = (f"{Path(path).name}: {len(cases)} cases, "
            f"precision {tp}/{tp + fp} ({precision:.0%}), "
            f"recall {tp}/{tp + fn} ({recall:.0%})")
    if any(case.get("category") for case in cases):
        line += f", right category {cat_ok}/{tp}"
    print(line)
    for kind, text in misses:
        print(f"  {kind}: {text}")
    return tp, fp, tn, fn


def main(argv):
    here = Path(__file__).resolve().parent
    files = argv or sorted(here.glob("*.json"))
    totals = [0, 0, 0, 0]
    for path in files:
        result = score_file(path)
        totals = [a + b for a, b in zip(totals, result)]
    tp, fp, tn, fn = totals
    if len(files) > 1:
        print(f"total: precision {tp}/{tp + fp}, recall {tp}/{tp + fn}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
