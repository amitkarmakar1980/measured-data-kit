# test_ch18_gates.py  -  exercise for chapter 18 of Measured
# Run from the measured-data-kit folder.

# test_gates.py  -  run with:  pytest -q test_gates.py
import json, re
from pathlib import Path
import pytest

D = Path("measured-data")
SECTIONS = [json.loads(l) for l in open(D / "cases.jsonl") if '"unit": "section"' in l]
TRACES = {c["id"]: json.load(open(D / c["trace_ref"])) for c in SECTIONS}
norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()

@pytest.mark.parametrize("case_id", sorted(TRACES))
def test_quotes_are_verbatim(case_id):
    t = TRACES[case_id]
    for c in t["section"]["claims"]:
        for e in c["evidence"]:
            assert norm(e["quote"]) in norm(t["chunks"][e["chunkId"]]), c["id"]

@pytest.mark.parametrize("case_id", sorted(TRACES))
def test_no_confident_claim_on_thin_section(case_id):
    s = TRACES[case_id]["section"]
    if s["coverage"]["sufficiency"] == "thin":
        assert all(c["confidence"] != "high" for c in s["claims"])

def test_judge_within_band():
    flags = sum(json.loads(l)["verdict"] == "fail"
                for l in open(D / "judge_outputs/overstatement_v3.jsonl"))
    baseline, band = flags, 3          # replace baseline with the main branch's last run
    assert flags <= baseline + band
