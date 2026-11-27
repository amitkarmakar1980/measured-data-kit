# ch15_stages.py  -  exercise for chapter 15 of Measured
# Run from the measured-data-kit folder.

import json
from collections import Counter, defaultdict
rows = [json.loads(l) for l in open("measured-data/stage_results.jsonl")]
briefs = defaultdict(list)
for r in rows:
    briefs[r["brief_id"]].append(r)
print("briefs with every section passing:", sum(all(s["passed"] for s in b) for b in briefs.values()), "of", len(briefs))
by_tier = defaultdict(lambda: [0, 0])
for r in rows:
    by_tier[r["tier"]][0] += r["passed"]; by_tier[r["tier"]][1] += 1
print({t: f"{p}/{n}" for t, (p, n) in sorted(by_tier.items())})
print(Counter((r["caused_by"], r["section"]) for r in rows if r["caused_by"]).most_common(5))

runs = [json.loads(l)["runs"] for l in open("measured-data/reruns.jsonl")]
print("pass@5", sum(any(r) for r in runs), "/", len(runs), " pass^5", sum(all(r) for r in runs), "/", len(runs))
