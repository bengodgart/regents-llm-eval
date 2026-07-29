---
type: Tech Stack
title: regents-llm-eval stack
description: 'Frameworks, storage and services regents-llm-eval runs on.'
runtime: 'Python 3.9 or newer'
framework: 'None. Standard library only.'
dependencies: 'None at runtime.'
build: 'setuptools. Installable, but it also runs straight from a clone.'
entry_point: 'regents-eval, or python -m regents_eval'
network: 'None. It scores answers you supply; it does not call a model.'
tests: 'python -m unittest discover -s tests -v, 10 tests'
generated:
  by: claude-opus-5
  at: '2026-07-29T04:31:42+00:00'
status: stable
---

# Stack

* **Runtime**: Python 3.9 or newer.
* **Dependencies**: none. Standard library only.
* **Build backend**: setuptools, declared in `pyproject.toml`. The package is
  `regents_eval`.
* **Entry point**: the `regents-eval` console script, or `python -m regents_eval`.
* **Network**: none. The harness scores an answers file you produce; it never calls a model
  itself, which is what keeps it free and deterministic.
* **Tests**: `python -m unittest discover -s tests -v`, 10 tests, no dependencies.

## Data

* `data/dataset.jsonl` the 24 items.
* `data/model_answers_sample.jsonl` a sample answers file.
* `data/DATASHEET.md` provenance, the failure-mode taxonomy and stated limitations.

## Licensing

Code is MIT. The dataset is CC BY 4.0. They are deliberately separate.

## Answer formats

For multiple choice, an answer can be the letter, the full option, or the option text. Short
answers are free text scored against the item's rubric keywords.
