# ch21_experiments.py  -  exercise for chapter 21 of Measured
# Run from the measured-data-kit folder.

import csv, math
from collections import Counter

def mde(p, n):                      # smallest detectable difference, two arms of n
    return 2.8 * math.sqrt(2 * p * (1 - p) / n)
def n_needed(p, diff):
    return math.ceil((2.8 / diff) ** 2 * 2 * p * (1 - p))
print(f"MDE at 70%, 1,000 per arm: {mde(.70, 1000):.1%}")
print("users per arm for a 2-point lift:", n_needed(.70, .02))

arms = Counter(r["arm"] for r in csv.DictReader(open("measured-data/assignment_log.csv")))
n = sum(arms.values()); expected = n / 2
chi2 = sum((v - expected) ** 2 / expected for v in arms.values())
p = math.erfc(math.sqrt(chi2 / 2))  # chi-squared with 1 degree of freedom
print(dict(arms), f"chi2 = {chi2:.1f}, p = {p:.3f}")
