# ch11_retrieval_fixes.py  -  exercise for chapter 11 of Measured
# Run from the measured-data-kit folder.

import json
from collections import defaultdict
from pathlib import Path
R = Path("measured-data/retrieval")
load = lambda n: [json.loads(l) for l in open(R / f"{n}.jsonl")]
qrels = load("qrels")
bm = {r["qid"]: r["ranking"] for r in load("rank_bm25")}
de = {r["qid"]: r["ranking"] for r in load("rank_dense")}
scores = {r["qid"]: r["scores"] for r in load("rerank_scores")}
meta = json.load(open(R / "chunk_meta.json"))

def rrf(*lists, k=60):
    total = defaultdict(float)
    for ranking in lists:
        for rank, chunk in enumerate(ranking, start=1):
            total[chunk] += 1 / (k + rank)
    return sorted(total, key=total.get, reverse=True)

def recall(rank, rel, k): return len(set(rank[:k]) & set(rel)) / len(rel)
def stale5(rank): return sum(meta[c]["superseded"] for c in rank[:5]) / 5

setups = {}
setups["hybrid"] = {q: rrf(bm[q], de[q]) for q in bm}
setups["+rerank"] = {q: sorted(r[:50], key=lambda c: -scores[q][c]) for q, r in setups["hybrid"].items()}
setups["+filter"] = {q: [c for c in r if not meta[c]["superseded"]] for q, r in setups["+rerank"].items()}
for name, run in setups.items():
    r5 = sum(recall(run[q["qid"]], q["relevant"], 5) for q in qrels) / len(qrels)
    st = sum(stale5(run[q["qid"]]) for q in qrels) / len(qrels)
    print(f"{name:8s} recall@5 {r5:.2f}  replaced pages in top 5 {st:.0%}")
