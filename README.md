# Measured: exercise kit

[![check-kit](https://github.com/amitkarmakar1980/measured-data-kit/actions/workflows/check.yml/badge.svg)](https://github.com/amitkarmakar1980/measured-data-kit/actions/workflows/check.yml)

This repository holds the data and runnable exercises for *Measured: Evaluating LLM Products by Building One*, a book about evaluating LLM (large language model) products. The book takes a body of evaluation practice that already exists and works through it on one real product, from a blank repository to a system whose quality is measured, gated in CI and monitored. Everything here is synthetic, so you can run every exercise on your own computer with no API key and no cost.

## Where the ideas come from

Most of what the book teaches about evaluation comes from Hamel Husain and Shreya Shankar. Since 2024 they have written about how teams actually improve LLM products. Their core argument is that teams should read their own traces, name the specific ways the product fails, count them and build the cheapest check that catches each one. Generic scores and rubrics written before anyone has looked at real outputs are what they argue against. The main sources:

- Husain, H. (2024). [Your AI product needs evals](https://hamel.dev/blog/posts/evals/). The three levels of evaluation, with the Rechat case.
- Husain, H. (2024). [Using LLM-as-a-judge for evaluation: A complete guide](https://hamel.dev/blog/posts/llm-judge/). How to build an LLM judge and check it against a domain expert.
- Husain, H. (2025). [A field guide to rapidly improving AI products](https://hamel.dev/blog/posts/field-guide/). Error analysis, data viewers, synthetic data and binary pass or fail judgments.
- Husain, H., & Shankar, S. (2026). [AI evals: Everything you need to know](https://hamel.dev/blog/posts/evals-faq/). The FAQ: 61 questions and answers that the book cites more than any other source.
- Husain, H. (2026). ["It's hard to eval" is a product smell](https://hamel.dev/blog/posts/eval-smell/). Redesigning an output so it can be checked.
- Husain, H. (2026). [The revenge of the data scientist](https://hamel.dev/blog/posts/revenge/). Common evaluation pitfalls, and treating an LLM judge as a classifier.
- Saha, A., & Husain, H. (2026). [Do automated evals work?](https://parlance-labs.com/blog/posts/auto-evals/index.html) What automated error analysis finds, and what it misses.
- Shankar, S., Zamfirescu-Pereira, J. D., Hartmann, B., Parameswaran, A. G., & Arawjo, I. (2024). [Who validates the validators?](https://doi.org/10.1145/3654777.3676450) The research behind criteria drift: people work out what "good" means by grading outputs.

The book also draws on Husain and Shankar's [evals skills](https://github.com/ai-evals-course/evals-skills) and on the practitioner cases they documented, including Rechat, Honeycomb, NurtureBoss and Nova Escola. Where the book goes past these sources, for example into statistics they do not cover, it marks that material as its own. This repository is an independent companion to the book and is not affiliated with those authors.

## The project the book builds

Those sources explain the method with short examples from many products. What a learner rarely gets is one product followed all the way through, with every evaluation decision visible and the product changing because of what each evaluation found. The book supplies that, using a project I built outside of work: the [Company Deep Dive Engine](https://github.com/amitkarmakar1980/rag-company-deep-dive/tree/v2-architecture).

**Why the Deep Dive exists.** A senior candidate weighing one specific role needs to understand the company and the role before deciding whether to pursue it: what the business is, where it is heading, what the role really owns and what could go wrong. Assembling that by hand takes hours, and the result is uneven. The Deep Dive takes a company name, a role and optionally the job posting, and returns a grounded brief. The bar I set for it has two parts. It has to be more useful than what the candidate could put together in an hour, and it must never be confidently wrong, because the candidate may repeat what it says in an interview.

**Why it needed evals.** The first version was one large prompt that wrote the whole brief from 8 fixed searches. It read well in a demo, and it had five problems: shallow, generic analysis; missing or wrong facts; confident fabrication; fixes that did not stick; and summaries that contradicted each other. Every prompt change was a guess, and every regression was invisible. The conclusion I wrote in the project's README became the thesis of the book: the first version could not be measured, so it could not be improved.

The second version was redesigned around evaluation. The brief became a set of claims, each labeled fact, inference or open question, each carrying a verbatim quote from its source, so every sentence can be checked. Then the product changed because of what the evaluations found. Retrieval gained keyword search, a reranker and a date filter because the retrieval eval showed what was being missed. The twelve sections became a dependency graph because stage-level checks showed errors compounding from one section into the next. And twelve detailed scoring rubrics I had written before reading any output were retired, because the data showed most of their criteria never applied. The book tells that story as the method in action, including the mistakes.

## What is in this repository

The exercises use a synthetic version of the Deep Dive's data: traces, claims and labels for 10 fictional companies, built so that every number in the book can be recomputed from it. You will:

- read traces and run error analysis on 90 of them (chapters 5 to 8)
- write code checks and measure retrieval on its own (chapters 9 to 11)
- build an LLM judge and validate it like a classifier, with intervals (chapters 12 and 13)
- measure a multi-stage system stage by stage, test whether confidence labels mean anything, and compare two models fairly (chapters 15 to 17)
- design CI checks, monitoring, safety checks and an experiment plan (chapters 18 to 21)

The companies are fictional and no third-party text is reproduced.

## Get started

Pick one of three ways.

**In the browser, with nothing to install.** Click **Code**, then **Codespaces**, then **Create codespace on main**. A Python environment opens with everything installed, and the setup check runs on its own. Skip to [Run an exercise](#run-an-exercise).

**With git.**

```
git clone https://github.com/amitkarmakar1980/measured-data-kit.git
cd measured-data-kit
```

**Without git.** Click **Code**, then **Download ZIP**, and unzip it. The folder is called `measured-data-kit-main`. Everything below works the same in it.

## Set up (about 15 minutes, once)

You need Python 3.10 or newer. Check with `python3 --version` on Mac or Linux, or `python --version` on Windows. If it is missing or older, install it from [python.org](https://www.python.org/downloads/).

Open a terminal in the kit folder, then create an environment and install the three libraries the exercises use:

Mac or Linux:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

The virtual environment (`.venv`) keeps these libraries separate from anything else on your computer. Activate it again each time you open a new terminal.

Check the setup:

```
python exercises/ch00_check_setup.py
```

It should print `445`: 120 section cases, 300 claim cases and 25 blind relabels.

## Run an exercise

Always run from the kit folder. Every script looks for `measured-data/` relative to where you are.

| Chapter | Script | What it does |
|---|---|---|
| Setup | `python exercises/ch00_check_setup.py` | Confirms the data loads |
| 1 | `python exercises/ch01_naive_runs.py` | Compares two runs of the naive version and reads its trace |
| 2 | `python exercises/ch02_rule_of_three.py` | How high a failure rate a clean run can hide |
| 3 | `python exercises/ch03_claim_schema.py` | Validates claims against the Claim contract |
| 4 | `python exercises/ch04_stop_reasons.py` | Why the research loop stopped, and how often that meant thin coverage |
| 5 | `python exercises/ch05_dimensions.py` | Builds test tuples and computes sampling weights |
| 6 | `streamlit run exercises/ch06_viewer.py` | A trace viewer for labeling, opens in your browser |
| 7 | `python exercises/ch07_error_analysis.py` | Failure-mode counts, weighted shares and the saturation curve |
| 9 | `python exercises/ch09_assertions.py` | Code checks over all 120 traces |
| 10 | `python exercises/ch10_retrieval_metrics.py` | recall@k and nDCG for keyword and dense search |
| 11 | `python exercises/ch11_retrieval_fixes.py` | Hybrid search, reranking and a date filter, measured one at a time |
| 12 | `python exercises/ch12_judge_dev.py` | Judge results on the dev set, and the claims it missed |
| 13 | `python exercises/ch13_judge_test.py` | Confusion matrix, intervals, corrected rate and precision |
| 14 | `python exercises/ch14_automated_analysis.py` | What a one-shot automated analysis found, by failure mode |
| 15 | `python exercises/ch15_stages.py` | Stage pass rates, transitions and pass@k against pass^k |
| 16 | `python exercises/ch16_calibration.py` | Whether the fact and inference labels mean anything |
| 17 | `python exercises/ch17_verifier_mcnemar.py` | Paired comparison of a strong and a cheap verifier |
| 18 | `pytest -q exercises/test_ch18_gates.py` | A CI suite over the stored traces |
| 19 | `python exercises/ch19_monitoring.py` | A monthly report that hides Simpson's paradox |
| 20 | `python exercises/ch20_canaries.py` | Checks whether planted page instructions were obeyed |
| 21 | `python exercises/ch21_experiments.py` | Power arithmetic and a sample-ratio check |

Chapters 8 and 22 have writing exercises with no script.

Two results are expected and are not errors. The chapter 18 suite reports `37 failed, 204 passed`, because the dataset contains the failures the book finds in chapter 7. And the chapter 12 script runs without an API key, using stored judge verdicts. To run your own judge prompt instead, fill in `call_model` with your provider's API; it costs under $1 with a cheap model.

**Working with an AI coding assistant.** Open this folder as the project, so the assistant can see the data and scripts. Ask it to explain a script line by line, or to extend one as the exercises suggest.

## What is in the data

```
measured-data/
  companies.jsonl           10 fictional companies, profile, role, known competitors
  cases.jsonl               every case: 120 sections (90 labeled), 300 claims, 25 relabels
  traces/                   one full trace per section run (120 JSON files)
  naive/                    two runs of the naive version and one trace (chapter 1)
  judge_outputs/            judge verdicts (prompt v1, frozen v3) and a cheap verifier
  calibration.jsonl         270 claims marked right or wrong, with label and confidence
  retrieval/                40 questions, relevant chunks, two rankings, rerank scores, dates
  reruns.jsonl              20 research questions run 5 times each
  stage_results.jsonl       60 briefs, pass or fail per section, upstream cause
  automated_analysis.jsonl  what a one-shot automated analysis flagged
  monitoring_log.csv        two months of synthetic beta briefs
  assignment_log.csv        a simulated experiment assignment log
  fixtures/untrusted/       fictional pages with benign planted instructions, and outputs
```

When the book names a file such as `naive/arden_run1.txt`, it lives at `measured-data/naive/arden_run1.txt`.

**The ten companies**, two per profile:

| Profile | Companies | What it stresses |
|---|---|---|
| Large public | Arden Freight Systems, Helix Ledger Corp | Synthesis across dense filings |
| Mid-size private | Quillbase, Marrow & Finch Software | Honesty about thin coverage |
| Distressed | Corvane Health, Lumora Payments | Saying the hard thing |
| Low profile | Tessaly Labs, Okafor Grid Analytics | The research loop's failure branch |
| Known first-hand | Pellmont Retail Tech, Saltmarsh Bio | An answer key stands in for inside knowledge |

**One line of `cases.jsonl`** (a claim case):

```json
{"id": "mdc-0042", "unit": "claim", "company_id": "tessaly-labs",
 "dims": {"company_profile": "low_profile", "role_type": "newly_created", "section": "role_origin"},
 "claim": {"statement": "...", "label": "fact", "quote": "...", "context": "..."},
 "label": {"mode": "overstates_quote", "verdict": "fail", "critique": "...",
           "annotator": "author", "rubric_version": "overstatement-v2", "labelled": "2026-10-23"},
 "split": "test"}
```

Section cases have `"unit": "section"`, a `trace_ref` pointing into `traces/`, a `sampling_weight` and, for the 90 reviewed traces, a label with the failure modes found, the raw open codes and the reviewer's note. Splits are assigned by company, never by claim. Relabels have a `relabel_of` field pointing at the original case.

The traces are trimmed to about 10 claims per section so they are quick to read. A real section run carries about 48.

## Reproducibility

The data is generated by `gen/generate.py` with fixed seeds, and `gen/numbers.py` recomputes every number the book quotes.

```
python gen/generate.py                                  # rebuilds measured-data/ exactly
python gen/numbers.py | diff - gen/expected_numbers.txt # no output means every number matches
```

A GitHub Actions workflow runs all of this on every push: the setup check, every exercise, the chapter 18 suite's expected result, byte-for-byte regeneration and the numbers.

## Troubleshooting

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError: measured-data/...` | The terminal is not in the kit folder | `cd` into it and run again |
| `ModuleNotFoundError: pydantic` (or streamlit, pytest) | The environment is not active | Activate `.venv` and run `pip install -r requirements.txt` |
| `python3: command not found` on Windows | Windows names it `python` | Use `python` |
| PowerShell refuses to run `Activate.ps1` | Script execution is disabled | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again |

## Credits

The evaluation method comes from Hamel Husain and Shreya Shankar, as cited in [Where the ideas come from](#where-the-ideas-come-from). The book cites each source where it is used. This repository holds only the synthetic exercise material.

## License

MIT. See [LICENSE](LICENSE).
