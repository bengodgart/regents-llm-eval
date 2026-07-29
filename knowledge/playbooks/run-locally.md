---
type: Playbook
title: Run regents-llm-eval locally
description: 'How to score a model against the Regents eval set on a dev machine.'
generated:
  by: claude-opus-5
  at: '2026-07-29T05:20:00+00:00'
status: stable
---

# Steps

Python 3.9 or newer. Standard library only, so there is nothing to install.

1. `git clone https://github.com/bengodgart/regents-llm-eval`
2. `cd regents-llm-eval`
3. `python -m regents_eval score --dataset data/dataset.jsonl --answers data/model_answers_sample.jsonl`

## Scoring your own model

Produce a JSONL of answers, one per line:

```json
{"id": "es-01", "answer": "B"}
```

Then:

```
python -m regents_eval score --dataset data/dataset.jsonl --answers your_answers.jsonl --html report.html
```

Add `--min-accuracy 0.8` to exit non-zero below a threshold and gate CI.

## Tests

```
python -m unittest discover -s tests -v   # 10 tests, no dependencies
```

## Common failures

* **The harness does not call a model.** You generate the answers file yourself; it only
  scores. That is what keeps it free and deterministic.
* Short answers are scored against rubric keywords, not by a judge model, so an unusual but
  correct phrasing can be marked wrong. Check `data/DATASHEET.md` for the stated limits.
