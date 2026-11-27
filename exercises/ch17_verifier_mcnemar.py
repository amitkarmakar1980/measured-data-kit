# ch17_verifier_mcnemar.py  -  exercise for chapter 17 of Measured
# Run from the measured-data-kit folder.

import json, math
D = "measured-data/"
gold = {r["id"]: r["label"]["verdict"] for r in map(json.loads, open(D + "cases.jsonl"))
        if r.get("unit") == "claim" and "label" in r}
load = lambda f: {r["case_id"]: r["verdict"] for r in map(json.loads, open(D + "judge_outputs/" + f))}
strong, cheap = load("overstatement_v3.jsonl"), load("verifier_cheap.jsonl")
b = sum(strong[i] == gold[i] != cheap[i] for i in gold)   # strong right, cheap wrong
c = sum(cheap[i] == gold[i] != strong[i] for i in gold)   # cheap right, strong wrong
n = b + c
p = min(1, 2 * sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)
print(f"strong-only right {b}, cheap-only right {c}, exact McNemar p = {p:.3f}")
# now repeat on held-out claims only (split test or test2): the fair comparison
