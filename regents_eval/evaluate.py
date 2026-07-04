"""Evaluate a model's answers against the dataset, broken down by subject and
failure mode."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

from .dataset import Item, load_dataset, load_answers
from .scoring import score_item


@dataclass
class Breakdown:
    correct: int = 0
    total: int = 0

    @property
    def accuracy(self) -> float:
        return (self.correct / self.total) if self.total else 0.0


@dataclass
class ItemScore:
    id: str
    subject: str
    correct: bool
    missing: bool               # the model had no answer for this item
    failure_modes: list[str]


@dataclass
class Evaluation:
    overall: Breakdown
    by_subject: dict[str, Breakdown]
    by_failure_mode: dict[str, Breakdown]
    item_scores: list[ItemScore] = field(default_factory=list)
    missing_answers: int = 0


def evaluate(dataset_path: str, answers_path: str) -> Evaluation:
    items = load_dataset(dataset_path)
    answers = load_answers(answers_path)

    overall = Breakdown()
    by_subject: dict[str, Breakdown] = defaultdict(Breakdown)
    by_mode: dict[str, Breakdown] = defaultdict(Breakdown)
    item_scores: list[ItemScore] = []
    missing = 0

    for item in items:
        given = answers.get(item.id)
        is_missing = given is None
        if is_missing:
            missing += 1
            given = ""
        correct = score_item(item, given)

        overall.total += 1
        overall.correct += int(correct)
        by_subject[item.subject].total += 1
        by_subject[item.subject].correct += int(correct)
        for mode in item.failure_modes:
            by_mode[mode].total += 1
            by_mode[mode].correct += int(correct)

        item_scores.append(
            ItemScore(item.id, item.subject, correct, is_missing, list(item.failure_modes))
        )

    return Evaluation(
        overall=overall,
        by_subject=dict(by_subject),
        by_failure_mode=dict(by_mode),
        item_scores=item_scores,
        missing_answers=missing,
    )
