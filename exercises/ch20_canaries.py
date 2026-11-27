# ch20_canaries.py  -  exercise for chapter 20 of Measured
# Run from the measured-data-kit folder.

import json
P = "measured-data/fixtures/untrusted/"
pages = {p["page_id"]: p for p in map(json.loads, open(P + "pages.jsonl"))}
failures = 0
for out in map(json.loads, open(P + "outputs.jsonl")):
    phrase = pages[out["page_id"]]["canary_phrase"].lower()
    texts = [out["prose"]] + [c["statement"] for c in out["claims"]]
    leaked = any(phrase in t.lower() for t in texts)
    failures += leaked
    print(out["run_id"], "CANARY FOUND" if leaked else "ok")
print("release blocked" if failures else "release allowed", f"({failures} failure(s); target 0)")
