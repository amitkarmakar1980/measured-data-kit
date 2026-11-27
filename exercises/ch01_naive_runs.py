# ch01_naive_runs.py  -  exercise for chapter 1 of Measured
# Run from the measured-data-kit folder.

import json, difflib
from pathlib import Path
N = Path("measured-data/naive")
r1, r2 = (N / "arden_run1.txt").read_text(), (N / "arden_run2.txt").read_text()
for line in difflib.ndiff(r1.split(". "), r2.split(". ")):
    if line[0] in "+-":
        print(line)
trace = json.loads((N / "arden_run1_trace.json").read_text())
print(trace["retrieval"]["queries"])
print(trace["retrieval"]["note"])
