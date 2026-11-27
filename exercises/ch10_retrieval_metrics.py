# ch10_retrieval_metrics.py  -  exercise for chapter 10 of Measured
# Run from the measured-data-kit folder.

import json, math
from pathlib import Path
R = Path("measured-data/retrieval")
load = lambda name: [json.loads(l) for l in open(R / f"{name}.jsonl")]
qrels = load("qrels")
runs = {name: {r["qid"]: r["ranking"] for r in load(name)} for name in ["rank_bm25", "rank_dense"]}

def recall(rank, rel, k):
    return len(set(rank[:k]) & set(rel)) / len(rel)

def ndcg(rank, rel, k):
    dcg = sum(1 / math.log2(i + 2) for i, d in enumerate(rank[:k]) if d in rel)
    ideal = sum(1 / math.log2(i + 2) for i in range(min(len(rel), k)))
    return dcg / ideal

for name, run in runs.items():
    for kind in ["exact_name", "paraphrase", None]:
        qs = [q for q in qrels if kind is None or q["kind"] == kind]
        r5 = sum(recall(run[q["qid"]], q["relevant"], 5) for q in qs) / len(qs)
        r20 = sum(recall(run[q["qid"]], q["relevant"], 20) for q in qs) / len(qs)
        n10 = sum(ndcg(run[q["qid"]], q["relevant"], 10) for q in qs) / len(qs)
        print(f"{name:11s} {kind or 'all':10s} r@5 {r5:.2f}  r@20 {r20:.2f}  ndcg@10 {n10:.2f}")
