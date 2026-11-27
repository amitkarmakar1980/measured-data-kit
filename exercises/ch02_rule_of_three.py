# ch02_rule_of_three.py  -  exercise for chapter 2 of Measured
# Run from the measured-data-kit folder.

for n in (20, 60, 200):
    print(n, "clean runs -> true rate could be up to", f"{3 / n:.1%}")
