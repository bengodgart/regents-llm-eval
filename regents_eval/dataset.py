"""Load the dataset and a model's answers from JSONL."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Item:
    id: str
    subject: str
    type: str                       # "mc" | "short"
    question: str
    answer: str
    failure_modes: list[str] = field(default_factory=list)
    choices: list[str] = field(default_factory=list)
    rubric_keywords: list[str] = field(default_factory=list)
    explanation: str = ""


def _read_jsonl(path: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def load_dataset(path: str) -> list[Item]:
    items: list[Item] = []
    for row in _read_jsonl(path):
        items.append(
            Item(
                id=str(row["id"]),
                subject=str(row.get("subject", "unknown")),
                type=str(row.get("type", "mc")),
                question=str(row.get("question", "")),
                answer=str(row.get("answer", "")),
                failure_modes=list(row.get("failure_modes", []) or []),
                choices=list(row.get("choices", []) or []),
                rubric_keywords=list(row.get("rubric_keywords", []) or []),
                explanation=str(row.get("explanation", "")),
            )
        )
    if not items:
        raise ValueError(f"no items found in {path}")
    return items


def load_answers(path: str) -> dict[str, str]:
    answers: dict[str, str] = {}
    for row in _read_jsonl(path):
        answers[str(row["id"])] = str(row.get("answer", ""))
    return answers
