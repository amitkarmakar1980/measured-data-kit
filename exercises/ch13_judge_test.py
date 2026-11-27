# ch13_judge_test.py  -  exercise for chapter 13 of Measured
# Run from the measured-data-kit folder.

import json, math, random
from pathlib import Path
D = Path("measured-data")
rows = [json.loads(l) for l in open(D / "cases.jsonl")]
claims = {r["id"]: r for r in rows if r.get("unit") == "claim" and "label" in r}
judge = {r["case_id"]: r["verdict"] for r in map(json.loads, open(D / "judge_outputs/overstatement_v3.jsonl"))}

def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * (c - h)), round(100 * (c + h))

def matrix(ids):
    gold = [claims[i]["label"]["verdict"] for i in ids]
    pred = [judge[i] for i in ids]
    tp = sum(g == p == "fail" for g, p in zip(gold, pred)); fn = gold.count("fail") - tp
    tn = sum(g == p == "pass" for g, p in zip(gold, pred)); fp = gold.count("pass") - tn
    return tp, fn, tn, fp

for splits in [("test",), ("test", "test2")]:
    ids = [i for i, c in claims.items() if c["split"] in splits]
    tp, fn, tn, fp = matrix(ids)
    print(splits, "TPR", tp, "/", tp + fn, wilson(tp, tp + fn), "TNR", tn, "/", tn + fp, wilson(tn, tn + fp))

tpr, tnr, flagged = 56 / 62, 77 / 82, 0.11
print("corrected rate", round((flagged - (1 - tnr)) / (tpr - (1 - tnr)), 3), "floor", round(1 - tnr, 3))
base = 0.06
print("precision at 6% base rate", round(base * tpr / (base * tpr + (1 - base) * (1 - tnr)), 2))
