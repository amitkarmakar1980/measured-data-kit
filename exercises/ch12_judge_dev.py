# ch12_judge_dev.py  -  exercise for chapter 12 of Measured
# Run from the measured-data-kit folder.

import json
from pathlib import Path
D = Path("measured-data")
claims = [json.loads(l) for l in open(D / "cases.jsonl")]
dev = [c for c in claims if c.get("unit") == "claim" and c.get("split") == "dev"]

def call_model(prompt):            # replace with your provider's API call
    raise NotImplementedError

stored = {v: {r["case_id"]: r["verdict"] for r in map(json.loads,
          open(D / f"judge_outputs/overstatement_{v}.jsonl"))} for v in ["v1", "v3"]}
for v, pred in stored.items():
    fails = [c for c in dev if c["label"]["verdict"] == "fail"]
    passes = [c for c in dev if c["label"]["verdict"] == "pass"]
    print(v, "caught", sum(pred[c["id"]] == "fail" for c in fails), "of", len(fails),
          "| correct passes", sum(pred[c["id"]] == "pass" for c in passes), "of", len(passes))
missed = [c for c in dev if c["label"]["verdict"] == "fail" and stored["v1"][c["id"]] == "pass"]
for c in missed[:5]:
    print("-", c["claim"]["statement"], "||", c["claim"]["quote"])
