# ch07_error_analysis.py  -  exercise for chapter 7 of Measured
# Run from the measured-data-kit folder.

import json
from collections import Counter
rows = [json.loads(l) for l in open("measured-data/cases.jsonl")]
lab = [r for r in rows if r.get("unit") == "section" and r["label"]]   # in review order
raw = Counter(m for r in lab for m in r["label"]["modes"])
total_w = sum(r["sampling_weight"] for r in lab)
for mode, n in raw.most_common():
    w = sum(r["sampling_weight"] for r in lab if mode in r["label"]["modes"])
    print(f"{mode:26s} {n:3d}  raw {n / len(lab):4.0%}  weighted {w / total_w:4.0%}")

seen, curve = set(), []
for b in range(0, 90, 10):
    new = {c for r in lab[b:b + 10] for c in r["label"]["codes"]} - seen
    curve.append(len(new)); seen |= new
print("new codes per batch:", curve)
