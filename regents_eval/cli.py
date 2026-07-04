"""Command-line interface for regents_eval.

Usage:
    python -m regents_eval score --dataset data/dataset.jsonl --answers model_answers.jsonl [options]

The answers file is JSONL: {"id": "<item id>", "answer": "<the model's answer>"}.
For multiple choice, the answer may be the letter, the full option, or the option
text. For short answer, it is free text scored against the item's rubric keywords.

Options:
    --html PATH    also write an HTML report
    --md PATH      also write a Markdown report
    --min-accuracy F   exit non-zero if overall accuracy is below F (0..1); off by default
    --quiet        suppress the text report on stdout

Exit code 0 normally (or if accuracy meets --min-accuracy), 1 if below the gate,
2 on a usage/IO error.
"""

from __future__ import annotations

import argparse
import os
import sys

from .evaluate import evaluate
from . import report as report_mod


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="regents_eval",
        description="Score an LLM on an open Regents-style question set, by subject and failure mode.",
    )
    sub = parser.add_subparsers(dest="command")
    s = sub.add_parser("score", help="score a model's answers against the dataset")
    s.add_argument("--dataset", required=True)
    s.add_argument("--answers", required=True)
    s.add_argument("--html", default=None)
    s.add_argument("--md", default=None)
    s.add_argument("--min-accuracy", type=float, default=None, dest="min_accuracy")
    s.add_argument("--quiet", action="store_true")
    return parser


def _ensure_parent(path: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def run(args) -> int:
    try:
        ev = evaluate(args.dataset, args.answers)
    except FileNotFoundError as exc:
        print(f"error: file not found: {exc.filename}", file=sys.stderr)
        return 2
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if not args.quiet:
        print(report_mod.render_text(ev))
    if args.html:
        _ensure_parent(args.html)
        with open(args.html, "w", encoding="utf-8") as handle:
            handle.write(report_mod.render_html(ev))
        if not args.quiet:
            print(f"\nwrote HTML report: {args.html}")
    if args.md:
        _ensure_parent(args.md)
        with open(args.md, "w", encoding="utf-8") as handle:
            handle.write(report_mod.render_markdown(ev))
        if not args.quiet:
            print(f"wrote Markdown report: {args.md}")

    if args.min_accuracy is not None and ev.overall.accuracy < args.min_accuracy:
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "score":
        return run(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
