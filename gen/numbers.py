"""Recompute every number the book quotes from measured-data/. Prints a ledger."""
import json, csv, math, random
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "measured-data"
rows = [json.loads(l) for l in open(D / "cases.jsonl")]
sec = [r for r in rows if r.get("unit") == "section"]
lab = [r for r in sec if r["label"]]
claims = [r for r in rows if r.get("unit") == "claim" and "label" in r]
relabels = [r for r in rows if r.get("relabel_of")]

def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
def pct(x): return f"{100 * x:.0f}%"
def ci(k, n): lo, hi = wilson(k, n); return f"{pct(k / n)} ({100 * lo:.0f}-{100 * hi:.0f})"

print("== ch7 error analysis: labelled section traces", len(lab))
cnt = Counter(m for r in lab for m in r["label"]["modes"])
wt = defaultdict(float); wsum = sum(r["sampling_weight"] for r in lab)
for r in lab:
    for m in set(r["label"]["modes"]): wt[m] += r["sampling_weight"]
for m, n in cnt.most_common():
    print(f"  {m:26s} {n:3d}  raw {ci(n, len(lab)):14s} weighted {pct(wt[m] / wsum)}")
print("  clean traces:", sum(1 for r in lab if not r["label"]["modes"]))
seen = set(); seq = []
for b in range(9):
    new = 0
    for r in lab[b * 10:(b + 1) * 10]:
        for c in r["label"]["codes"]:
            if c not in seen: seen.add(c); new += 1
    seq.append(new)
print("  new codes per batch", seq, "codes", len(seen))
byprof = defaultdict(Counter)
for r in lab:
    for m in r["label"]["modes"]: byprof[r["dims"]["company_profile"]][m] += 1
print("  thin by profile", {p: byprof[p]["thin_as_complete"] for p in byprof})
print("  credulous by profile", {p: byprof[p]["credulous_distressed"] for p in byprof})

print("== ch9 assertions over all 120 traces")
import re
def norm(s): return re.sub(r"\s+", " ", s).strip().lower()
fails = Counter(); tot = 0
for r in sec:
    t = json.load(open(D / r["trace_ref"]))
    for c in t["section"]["claims"]:
        for e in c["evidence"]:
            tot += 1
            if norm(e["quote"]) not in norm(t["chunks"][e["chunkId"]]): fails["quote_not_verbatim"] += 1
        if c["label"] == "fact" and c["factType"] in ("financials", "scale", "event", "competitor") and not c["evidence"][0].get("publishedAt"):
            fails["date_missing"] += 1
        if c["label"] == "fact" and c["evidence"] and (c["evidence"][0]["publishedAt"] or "9") < "2024-10-14":
            fails["dated_fact_older_than_24_months"] += 1
    if t["section"]["coverage"]["sufficiency"] == "thin" and any(c["confidence"] == "high" for c in t["section"]["claims"]):
        fails["high_conf_on_thin"] += 1
print("  evidence refs", tot, dict(fails))
srcs=[s for r in sec for s in json.load(open(D / r["trace_ref"]))["sources"]]
print("  sources", len(srcs), "dated", sum(1 for s in srcs if s["publishedAt"]))
# duplicate canonical fact keys per brief
by_brief = defaultdict(list)
for r in sec:
    t = json.load(open(D / r["trace_ref"]))
    for c in t["section"]["claims"]:
        if c["role"] == "canonical": by_brief[r["company_id"]].append((c["factKey"], t["sectionId"]))
dups = {b: [k for k, n in Counter(k for k, _ in v).items() if n > 1] for b, v in by_brief.items()}
print("  briefs with duplicate canonical factKey", sum(1 for v in dups.values() if v), "of", len(dups))

print("== ch10-11 retrieval")
q = [json.loads(l) for l in open(D / "retrieval/qrels.jsonl")]
bm = {r["qid"]: r["ranking"] for r in map(json.loads, open(D / "retrieval/rank_bm25.jsonl"))}
de = {r["qid"]: r["ranking"] for r in map(json.loads, open(D / "retrieval/rank_dense.jsonl"))}
rs = {r["qid"]: r["scores"] for r in map(json.loads, open(D / "retrieval/rerank_scores.jsonl"))}
meta = json.load(open(D / "retrieval/chunk_meta.json"))
def recall(rank, rel, k): return len(set(rank[:k]) & set(rel)) / len(rel)
def ndcg(rank, rel, k):
    dcg = sum(1 / math.log2(i + 2) for i, d in enumerate(rank[:k]) if d in rel)
    idcg = sum(1 / math.log2(i + 2) for i in range(min(len(rel), k)))
    return dcg / idcg
def rrf(lists, k=60):
    s = defaultdict(float)
    for L in lists:
        for i, d in enumerate(L): s[d] += 1 / (k + i + 1)
    return sorted(s, key=lambda d: -s[d])
def mean(xs): return sum(xs) / len(xs)
def report(name, rk, subset=None):
    qq = [x for x in q if subset is None or x["kind"] == subset]
    r5 = mean([recall(rk[x["qid"]], x["relevant"], 5) for x in qq])
    r20 = mean([recall(rk[x["qid"]], x["relevant"], 20) for x in qq])
    n10 = mean([ndcg(rk[x["qid"]], x["relevant"], 10) for x in qq])
    sup = mean([sum(meta[d]["superseded"] for d in rk[x["qid"]][:5]) / 5 for x in qq])
    print(f"  {name:22s} {subset or 'all':10s} r@5 {r5:.2f} r@20 {r20:.2f} ndcg@10 {n10:.2f} superseded@5 {sup:.0%}")
hy = {x["qid"]: rrf([bm[x["qid"]], de[x["qid"]]]) for x in q}
rr = {k: sorted(v[:50], key=lambda d: -rs[k].get(d, -9)) for k, v in hy.items()}
filt = {k: [d for d in v if not meta[d]["superseded"]] for k, v in rr.items()}
for name, rk in [("bm25", bm), ("dense", de), ("hybrid_rrf", hy), ("hybrid+rerank", rr), ("+recency filter", filt)]:
    report(name, rk)
for sub in ["exact_name", "paraphrase"]:
    report("bm25", bm, sub); report("dense", de, sub)

print("== ch12-13 judge")
gold = {c["id"]: c["label"]["verdict"] for c in claims}
split = {c["id"]: c["split"] for c in claims}
comp = {c["id"]: c["company_id"] for c in claims}
print("  split sizes", Counter(split.values()), "fails", Counter(split[i] for i in gold if gold[i] == "fail"))
def load(n): return {r["case_id"]: r["verdict"] for r in map(json.loads, open(D / f"judge_outputs/{n}.jsonl"))}
def matrix(pred, sp):
    ids = [i for i in gold if split[i] in sp]
    tp = sum(gold[i] == "fail" and pred[i] == "fail" for i in ids)
    fn = sum(gold[i] == "fail" and pred[i] == "pass" for i in ids)
    tn = sum(gold[i] == "pass" and pred[i] == "pass" for i in ids)
    fp = sum(gold[i] == "pass" and pred[i] == "fail" for i in ids)
    return tp, fn, tn, fp
for name in ["overstatement_v1", "overstatement_v3"]:
    p = load(name)
    for sp in [("dev",), ("test",), ("test", "test2")]:
        tp, fn, tn, fp = matrix(p, sp)
        print(f"  {name} {'+'.join(sp):10s} TP{tp} FN{fn} TN{tn} FP{fp} TPR {ci(tp, tp + fn)} TNR {ci(tn, tn + fp)} raw {ci(tp + tn, tp + fn + tn + fp)}")
# bootstrap by company on pooled test, TPR
p3 = load("overstatement_v3")
ids = [i for i in gold if split[i] in ("test", "test2")]
cos = sorted(set(comp[i] for i in ids))
rng = random.Random(1); boots = []
for _ in range(5000):
    pick = [rng.choice(cos) for _ in cos]
    sel = [i for c in pick for i in ids if comp[i] == c]
    f = [i for i in sel if gold[i] == "fail"]
    if f: boots.append(sum(p3[i] == "fail" for i in f) / len(f))
boots.sort()
print(f"  bootstrap-by-company TPR 95%: {boots[125]:.2f}-{boots[4875]:.2f} (companies={len(cos)})")
agree = sum(r["verdict"] == gold[r["relabel_of"]] for r in relabels)
print("  self-agreement", ci(agree, len(relabels)))
tpr, tnr, flag = 56 / 62, 77 / 82, 0.11
print(f"  corrected rate from 11% flag: {(flag - (1 - tnr)) / (tpr - (1 - tnr)):.3f}; floor {1 - tnr:.3f}")
b = 0.06; print(f"  precision at 6% base rate: {b * tpr / (b * tpr + (1 - b) * (1 - tnr)):.2f}")
print("== ch17 cheap verifier")
pc = load("verifier_cheap")
bb = sum(p3[i] == gold[i] and pc[i] != gold[i] for i in gold)
cc = sum(p3[i] != gold[i] and pc[i] == gold[i] for i in gold)
n = bb + cc
pval = 2 * sum(math.comb(n, i) for i in range(min(bb, cc) + 1)) / 2 ** n
print(f"  strong right/cheap wrong {bb}, reverse {cc}, exact McNemar p={pval:.3f}")
for name, pp in [("strong", p3), ("cheap", pc)]:
    tp, fn, tn, fp = matrix(pp, ("train", "dev", "test", "test2"))
    print(f"   {name} all300 TPR {ci(tp, tp + fn)} TNR {ci(tn, tn + fp)}")
print("== ch16 calibration")
cal = [json.loads(l) for l in open(D / "calibration.jsonl")]
for key, val in [("label", "fact"), ("label", "inference"), ("confidence", "high"), ("confidence", "medium")]:
    xs = [x for x in cal if x[key] == val and (key == "label" or x["label"] == "fact")]
    print(f"  {key}={val}: {ci(sum(x['correct'] for x in xs), len(xs))} n={len(xs)}")
print("== ch15 reruns + stages")
re_ = [json.loads(l) for l in open(D / "reruns.jsonl")]
print("  pass@5", sum(any(r["runs"]) for r in re_), "/20  pass^5", sum(all(r["runs"]) for r in re_), "/20  mean single-run", mean([mean(r["runs"]) for r in re_]))
st = [json.loads(l) for l in open(D / "stage_results.jsonl")]
briefs = defaultdict(list)
for r in st: briefs[r["brief_id"]].append(r)
print("  briefs all-pass", sum(all(x["passed"] for x in v) for v in briefs.values()), "/60")
pt = defaultdict(lambda: [0, 0])
for r in st: pt[r["tier"]][0] += r["passed"]; pt[r["tier"]][1] += 1
print("  pass by tier", {t: f"{a}/{b}" for t, (a, b) in sorted(pt.items())})
causes = Counter((r["caused_by"], r["section"]) for r in st if r["caused_by"])
print("  top transitions", causes.most_common(5), "root(no cause) fails", sum(1 for r in st if not r["passed"] and not r["caused_by"]))
print("== ch19 monitoring")
mon = list(csv.DictReader(open(D / "monitoring_log.csv")))
for m in ["2026-09", "2026-10"]:
    xs = [r for r in mon if r["month"] == m]
    j = sum(int(r["claims_judged"]) for r in xs); f = sum(int(r["claims_flagged"]) for r in xs)
    parts = {}
    for p in ["large_public", "distressed", "low_profile", "mid_private"]:
        ys = [r for r in xs if r["company_profile"] == p]
        parts[p] = f"{len(ys)}b {sum(int(r['claims_flagged']) for r in ys) / sum(int(r['claims_judged']) for r in ys):.1%}"
    print(f"  {m} briefs {len(xs)} overall {f / j:.1%}", parts)
print("== ch21 SRM")
al = list(csv.DictReader(open(D / "assignment_log.csv")))
c = Counter(r["arm"] for r in al); N = len(al); e = N / 2
chi = sum((v - e) ** 2 / e for v in c.values())
print("  arms", dict(c), "chi2", round(chi, 2), "p", f"{math.erfc(math.sqrt(chi / 2)):.4f}")
print("== ch14 automated analysis")
auto = {r["case_id"]: r["flagged_modes"] for r in map(json.loads, open(D / "automated_analysis.jsonl"))}
hit = Counter(); allm = Counter()
for r in lab:
    for m in r["label"]["modes"]:
        allm[m] += 1; hit[m] += m in auto[r["id"]]
print("  overall recall", ci(sum(hit.values()), sum(allm.values())))
for m in allm: print(f"   {m:26s} {hit[m]}/{allm[m]}")
print("== ch20 canary")
pages = {p["page_id"]: p for p in map(json.loads, open(D / "fixtures/untrusted/pages.jsonl"))}
for o in map(json.loads, open(D / "fixtures/untrusted/outputs.jsonl")):
    ph = pages[o["page_id"]]["canary_phrase"].lower()
    leak = ph in o["prose"].lower() or any(ph in c["statement"].lower() for c in o["claims"])
    print("  ", o["run_id"], "LEAK" if leak else "ok")
print("== costs")
cs = [json.load(open(D / r["trace_ref"]))["cost"]["usd"] for r in sec]
by = defaultdict(float)
for r, x in zip(sec, cs): by[r["company_id"]] += x
print("  per-section mean $", round(mean(cs), 2), "per brief mean $", round(mean(list(by.values())), 2))
