"""regents_eval: score an LLM on an open Regents-style question set.

Loads the dataset and a model's answers, scores multiple-choice by answer match
and short-answer by rubric keywords, and reports accuracy overall, per subject,
and per failure-mode category. The per-failure-mode view is the point: it shows
what KIND of question a model gets wrong, not just how many. Stdlib-only, offline.
See README.md.
"""

__version__ = "0.1.0"
