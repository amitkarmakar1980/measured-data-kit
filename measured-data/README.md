# measured-data

Exercise dataset for *Measured: Evaluating LLM Products by Building One*.

Everything here is synthetic. The companies are fictional. No third-party text is reproduced.
The traces are trimmed to about 10 claims per section so they are quick to read; a real
section run in the Deep Dive repository carries about 48.

| Path | What it holds | Chapters |
|---|---|---|
| companies.jsonl | 10 fictional companies, profile, role, known competitors | 1, 5 |
| cases.jsonl | 120 section cases (90 labelled), 300 claim cases, 25 blind relabels | 5-13 |
| traces/ | one full section trace per section case | 4, 6, 7, 9 |
| judge_outputs/ | judge verdicts (prompt v1, frozen v3) and a cheap verifier | 12, 13, 17 |
| calibration.jsonl | 270 claims checked right or wrong, with label and confidence | 16 |
| retrieval/ | 40 questions, relevant chunks, two rankings, rerank scores, chunk dates | 10, 11 |
| reruns.jsonl | 20 cases run 5 times | 15 |
| stage_results.jsonl | 60 briefs, pass or fail per section, upstream cause | 15 |
| monitoring_log.csv | 2 months of synthetic beta briefs | 19 |
| assignment_log.csv | a simulated experiment assignment log | 21 |
| fixtures/untrusted/ | fictional pages with benign planted instructions, and outputs | 20 |
| automated_analysis.jsonl | what a one-shot automated analysis flagged | 14 |
| naive/ | two runs of the naive version and one trace | 1 |

Regenerate with `python gen/generate.py`. Seeds are fixed.
