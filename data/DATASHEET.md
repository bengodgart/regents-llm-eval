# Datasheet — Regents-style LLM eval set (v0.1.0)

A datasheet in the spirit of Gebru et al., "Datasheets for Datasets."

## Motivation

Domain-specific eval sets for LLMs go stale and are expensive to build because they need expert annotation. This is a small, open, documented starter set for evaluating LLMs on US high-school science and algebra questions in the style of the New York State Regents exams. It exists to make failure-mode-aware evaluation in this domain cheap to start, and to be grown over time.

## Composition

- **24 items** across three subjects: Earth Science (8), Living Environment / biology (8), Algebra I (8).
- **Types:** 22 multiple-choice, 2 short-answer (scored by rubric keywords).
- Each item carries: `id`, `subject`, `type`, `question`, `answer` (a choice letter for MC), `choices` (for MC), `rubric_keywords` (for short answer), one or more `failure_modes`, and a short `explanation`.

### Failure-mode taxonomy

Items are tagged with the kind of mistake they are designed to catch, so an evaluation shows *what kind* of question a model misses, not just how many:

| Failure mode | What it probes |
|---|---|
| `arithmetic-slip` | multi-step arithmetic where a sign or step is easily dropped |
| `unit-error` | answers that require correct units or a conversion |
| `misread-stimulus` | questions that hinge on reading a described condition carefully |
| `distractor-trap` | a plausible wrong option models are drawn to |
| `multi-step-reasoning` | answers requiring a chain of steps |
| `definition-precision` | needing the exact term, not an approximate one |
| `negation` | "which is NOT / EXCEPT" phrasing that models often miss |

## Collection process

**All items are original.** They were written for this dataset to match the *format and difficulty* of Regents-style questions. **No text was copied from any real Regents exam or other copyrighted source.** Every item was checked for factual correctness by the author. This provenance is deliberate: it keeps the set freely redistributable.

## Uses

- Benchmark an LLM's accuracy on high-school science and algebra, broken down by subject and by failure mode.
- Regression-test a model or prompt change against a fixed, documented set.
- A template for building larger, domain-specific eval sets with a failure-mode taxonomy.

**Not** a substitute for the official Regents exams, a measure of exam readiness for a student, or a large-scale benchmark. It is a small starter set meant to grow.

## Limitations

- 24 items is small; per-failure-mode cells can be as few as one item, so treat category accuracy as indicative, not definitive.
- Short-answer scoring is deterministic (rubric keywords), which can mark a correct paraphrase wrong if it avoids the keyword. A model-graded option is noted as future work.
- Coverage is three subjects; many Regents subjects are not represented yet.

## Distribution & license

- Data: CC BY 4.0.
- Code (the evaluation harness): MIT.

## Maintenance

Versioned in the repository. Contributions of additional original items (with correct answers and failure-mode tags) are welcome via pull request.
