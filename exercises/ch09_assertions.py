# ch09_assertions.py  -  exercise for chapter 9 of Measured
# Run from the measured-data-kit folder.

import json, re
from pathlib import Path
D = Path("measured-data")

def norm(s):            # whitespace and case are not meaning; everything else is
    return re.sub(r"\s+", " ", s).strip().lower()

def quote_is_verbatim(quote, chunk):
    return norm(quote) in norm(chunk)

# pass and fail examples for every condition
assert quote_is_verbatim("grew 6%", "Revenue  grew 6% last year.")
assert not quote_is_verbatim("grew six percent", "Revenue grew 6% last year.")

bad_quotes, thin_conf = [], []
for line in open(D / "cases.jsonl"):
    case = json.loads(line)
    if case.get("unit") != "section":
        continue
    t = json.load(open(D / case["trace_ref"]))
    for c in t["section"]["claims"]:
        for e in c["evidence"]:
            if not quote_is_verbatim(e["quote"], t["chunks"][e["chunkId"]]):
                bad_quotes.append((case["id"], c["id"]))
    if t["section"]["coverage"]["sufficiency"] == "thin" and any(
            c["confidence"] == "high" for c in t["section"]["claims"]):
        thin_conf.append(case["id"])
print(len(bad_quotes), "quotes not verbatim;", len(thin_conf), "thin sections with high-confidence claims")
