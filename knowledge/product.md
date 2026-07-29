---
type: Product
title: regents-llm-eval
description: 'An open eval set of original Regents-style science and algebra questions, each tagged with the failure mode it probes, plus a harness that scores a model by subject and by failure mode rather than reporting one accuracy number.'
domain: AI & LLM Tooling
users: 'People evaluating LLMs who want to know what a model gets wrong, not only how much.'
lifecycle: 'shipped. Published on GitHub as a CLI and a dataset; there is no hosted version.'
pricing: 'Free. Code MIT licensed, data CC BY 4.0. No API key needed to run the harness.'
generated:
  by: claude-opus-5
  at: '2026-07-29T04:24:12+00:00'
status: stable
resource: https://github.com/bengodgart/regents-llm-eval.git
---

# regents-llm-eval

An open eval set of original Regents-style science and algebra questions, each tagged with
the failure mode it probes, plus a harness that scores a model by subject and by failure mode
rather than reporting one accuracy number.

## Who it is for

People evaluating LLMs who want to know what a model gets wrong, not only how much.

## What problem it solves

Most writeups that evaluate an LLM give a single accuracy figure, which tells you how much a
model misses and not what it misses. This set is built the other way around: every question
is tagged with the kind of mistake it is designed to catch, a sign slip, a missed negation, a
distractor trap, so the report names where a model is actually weak.

On the sample answers the model looks fine at 75 percent until the breakdown shows it gets
every which-is-NOT question wrong. One number hides that.

## The dataset

24 original items across Earth Science, Living Environment and Algebra I, with a documented
failure-mode taxonomy. **Every item is original**, written to match the format and difficulty
of Regents-style questions. No text is copied from any real exam. Full provenance, taxonomy
and limitations are in `data/DATASHEET.md`.

It is a starter set designed to grow, and contributions of additional original items with
correct answers and failure-mode tags are welcome.

## Current state

Shipped and public on GitHub. Version 0.1.0. `--min-accuracy` makes it exit non-zero below a
threshold, so it can gate a model or prompt change in CI.
