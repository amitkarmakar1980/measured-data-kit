# ch19_monitoring.py  -  exercise for chapter 19 of Measured
# Run from the measured-data-kit folder.

import csv
from collections import defaultdict
rows = list(csv.DictReader(open("measured-data/monitoring_log.csv")))
agg = defaultdict(lambda: [0, 0, 0])      # flagged, judged, briefs
for r in rows:
    for key in [(r["month"], "ALL"), (r["month"], r["company_profile"])]:
        agg[key][0] += int(r["claims_flagged"]); agg[key][1] += int(r["claims_judged"]); agg[key][2] += 1
for (month, profile), (f, j, b) in sorted(agg.items()):
    print(f"{month} {profile:13s} briefs {b:3d}  flagged {f / j:.1%}")

# reweight October to September's mix of briefs
sep = {p: agg[("2026-09", p)][2] for p in ["large_public", "mid_private", "low_profile", "distressed"]}
rate = lambda m, p: agg[(m, p)][0] / agg[(m, p)][1]
w = sum(sep.values())
print("Oct at Sep mix:", f"{sum(sep[p] * rate('2026-10', p) for p in sep) / w:.1%}")
