# ch14_automated_analysis.py  -  exercise for chapter 14 of Measured
# Run from the measured-data-kit folder.

import json
from collections import Counter
D = "measured-data/"
auto = {r["case_id"]: r["flagged_modes"] for r in map(json.loads, open(D + "automated_analysis.jsonl"))}
lab = [r for r in map(json.loads, open(D + "cases.jsonl")) if r.get("unit") == "section" and r["label"]]
found, total = Counter(), Counter()
for r in lab:
    for m in r["label"]["modes"]:
        total[m] += 1; found[m] += m in auto[r["id"]]
for m in sorted(total, key=lambda m: found[m] / total[m]):
    print(f"{m:26s} {found[m]:2d} / {total[m]}")
extra = Counter(m for r in lab for m in auto[r["id"]] if m not in r["label"]["modes"])
print("flagged but not in my labels:", extra)
