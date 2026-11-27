# ch04_stop_reasons.py  -  exercise for chapter 4 of Measured
# Run from the measured-data-kit folder.

import json
from collections import Counter
from pathlib import Path
D = Path("measured-data")
stops = Counter()
for line in open(D / "cases.jsonl"):
    case = json.loads(line)
    if case.get("unit") != "section":
        continue
    t = json.load(open(D / case["trace_ref"]))
    research = next(s for s in t["spans"] if s["name"] == "research")
    stops[(research["termination"], t["section"]["coverage"]["sufficiency"])] += 1
for (why, cov), n in sorted(stops.items()):
    print(f"{why:15s} {cov:8s} {n}")
