# ch16_calibration.py  -  exercise for chapter 16 of Measured
# Run from the measured-data-kit folder.

import json, math
cal = [json.loads(l) for l in open("measured-data/calibration.jsonl")]
def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{k}/{n} = {k / n:.0%} ({100 * (c - h):.0f}-{100 * (c + h):.0f})"
for name, keep in [("fact", lambda x: x["label"] == "fact"),
                   ("inference", lambda x: x["label"] == "inference"),
                   ("fact, high", lambda x: x["label"] == "fact" and x["confidence"] == "high"),
                   ("fact, medium", lambda x: x["label"] == "fact" and x["confidence"] == "medium")]:
    xs = [x for x in cal if keep(x)]
    print(f"{name:13s}", wilson(sum(x["correct"] for x in xs), len(xs)))
