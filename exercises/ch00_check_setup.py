# ch00_check_setup.py  -  exercise for the setup section of Measured
# Run from the measured-data-kit folder.

from pathlib import Path
import json
DATA = Path("measured-data")
cases = [json.loads(line) for line in open(DATA / "cases.jsonl")]
print(len(cases))   # 445 cases: 120 sections, 300 claims, 25 blind relabels
