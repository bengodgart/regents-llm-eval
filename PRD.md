# PRD — regents-llm-eval

**One-liner (from brief 05):** A small, well-documented open eval dataset plus a scoring script for LLM answering against a specific education standard (Regents-style questions with a failure-mode taxonomy), released open, for anyone evaluating LLMs on K-12 / standardized-education tasks who has no domain-specific benchmark to point at.

**Usefulness (from brief 05):** Domain eval datasets go stale and need costly expert annotation. A published, documented dataset with a failure-mode taxonomy is directly useful to anyone evaluating education LLMs, and proves eval-set design, not just running someone else's benchmark.

## v1 scope (capped)

1. A curated set of original Regents-style items with reference answers, bucketed into a documented failure-mode taxonomy.
2. A scoring harness: multiple-choice by answer match, short-answer by rubric keywords; report accuracy overall, per subject, and per failure mode.
3. A datasheet: provenance (original, no copyrighted exam text), the taxonomy, limitations, licenses.
4. A README with a one-command run and a real result table.

## Non-goals (NOT v1 - expansion paths, parked)

- A leaderboard site, a submission service, accounts.
- Any copyrighted exam content (all items original).
- More than a starter set of subjects in v1.
- A model-graded (LLM-judge) scorer (documented future option; v1 scoring is deterministic and offline).

## Demo path (stranger sees value in under 2 minutes)

Clone -> `python -m regents_eval score --dataset data/dataset.jsonl --answers data/model_answers_sample.jsonl` -> see overall 75% but 0% on negation, the per-failure-mode breakdown that is the point. Then score their own model's answers.

## Done when

- A stranger runs the sample and gets the subject + failure-mode tables in under 2 minutes.
- One scored item is hand-verified against its answer (paste the check).
- The datasheet states original provenance, taxonomy, limitations, and licenses; no em-dashes in user-facing copy.
- Dataset + harness public, data CC BY 4.0 and code MIT; smoke tests pass.
