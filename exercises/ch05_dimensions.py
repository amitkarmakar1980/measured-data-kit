# ch05_dimensions.py  -  exercise for chapter 5 of Measured
# Run from the measured-data-kit folder.

import itertools, json
from collections import Counter
profiles = ["large_public", "mid_private", "distressed", "low_profile", "firsthand"]
roles = ["newly_created", "backfill", "reorg_created", "vague_posting"]
evidence = ["rich_and_current", "rich_but_stale", "thin", "contradictory"]
grid = [t for t in itertools.product(profiles, roles, evidence)
        if not (t[0] == "large_public" and t[2] == "thin")]   # filter: a validity rule
print(len(grid), "valid tuples")

cases = [json.loads(l) for l in open("measured-data/cases.jsonl")]
sec = [c for c in cases if c.get("unit") == "section"]
for dim in ["company_profile", "role_type", "evidence_condition"]:
    print(dim, Counter(c["dims"][dim] for c in sec))

prod = {"large_public": .45, "mid_private": .20, "distressed": .10, "low_profile": .10, "firsthand": .15}
share = Counter(c["dims"]["company_profile"] for c in sec)
print({p: round(prod[p] / (share[p] / len(sec)), 2) for p in prod})
