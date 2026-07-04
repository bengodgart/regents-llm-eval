"""Score one model answer against an item.

Multiple choice: correct if the model's answer matches the reference option,
whether the model returned the letter ("B"), the full choice text ("B) 3 g/cm^3"),
or just the option body ("3 g/cm^3").

Short answer: correct if every rubric keyword appears (case-insensitive) in the
model's answer. This is a deterministic stand-in for a rubric; a model-graded
version is a documented future option, kept out so v1 runs offline.
"""

from __future__ import annotations

import re

from .dataset import Item

_LETTER_RE = re.compile(r"^\s*([A-Da-d])\b")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def _choice_letter(choice: str) -> str:
    m = _LETTER_RE.match(choice)
    return m.group(1).upper() if m else ""


def _choice_body(choice: str) -> str:
    # strip a leading "B)" or "B." label
    return _norm(re.sub(r"^\s*[A-Da-d][).]\s*", "", choice))


def score_mc(item: Item, model_answer: str) -> bool:
    ref = item.answer.strip().upper()   # a letter like "B"
    given = _norm(model_answer)
    if not given:
        return False
    # model gave a bare letter
    letter = _choice_letter(model_answer)
    if letter and letter == ref:
        return True
    # model gave the full choice text or the option body
    for choice in item.choices:
        if _choice_letter(choice) == ref:
            if given == _norm(choice) or given == _choice_body(choice):
                return True
    return False


def score_short(item: Item, model_answer: str) -> bool:
    text = _norm(model_answer)
    if not item.rubric_keywords:
        # fall back to exact-ish match on the reference answer
        return text == _norm(item.answer)
    return all(_norm(k) in text for k in item.rubric_keywords)


def score_item(item: Item, model_answer: str) -> bool:
    if item.type == "short":
        return score_short(item, model_answer)
    return score_mc(item, model_answer)
