# regents-llm-eval

**An open eval set that shows what KIND of question an LLM gets wrong.** A small, documented set of original Regents-style science and algebra questions, each tagged with the failure mode it probes, plus a harness that scores a model by subject and by failure mode.

Most "I evaluated an LLM" writeups give one accuracy number. That tells you how much a model misses, not what it misses. This set is built the other way around: every question is tagged with the kind of mistake it is designed to catch (a sign slip, a missed negation, a distractor trap), so the report tells you where a model is actually weak.

## What the report looks like

```
$ python -m regents_eval score --dataset data/dataset.jsonl --answers model_answers.jsonl

overall accuracy: 75%  (18/24)

By failure mode (weakest first)
    0%  0/4  negation
   75%  6/8  arithmetic-slip
  100%  4/4  distractor-trap
  100%  6/6  definition-precision
  ...
Weakest category: negation (0% correct). This is where the model needs work.
```

That is a real run against the sample answers. The model looks fine at 75%, until you see it gets every "which is NOT" question wrong. One number hides that. The breakdown surfaces it.

## Quickstart (3 commands)

```bash
git clone https://github.com/bengodgart/regents-llm-eval
cd regents-llm-eval
python -m regents_eval score --dataset data/dataset.jsonl --answers data/model_answers_sample.jsonl
```

Python 3.9+, standard library only.

## Scoring your own model

Produce a JSONL file of your model's answers, one per line:

```json
{"id": "es-01", "answer": "B"}
{"id": "es-08", "answer": "The Moon has no atmosphere to wear craters away."}
```

For multiple choice, the answer can be the letter, the full option, or the option text. For short answer, it is free text scored against the item's rubric keywords. Then:

```bash
python -m regents_eval score --dataset data/dataset.jsonl --answers your_answers.jsonl --html report.html
```

Add `--min-accuracy 0.8` to make it exit non-zero below a threshold, so it can gate a model or prompt change in CI.

## The dataset

24 original items across Earth Science, Living Environment (biology), and Algebra I, with a documented failure-mode taxonomy. **Every item is original**, written to match the format and difficulty of Regents-style questions; no text is copied from any real exam. Full provenance, taxonomy, and limitations are in [data/DATASHEET.md](data/DATASHEET.md).

- Data license: CC BY 4.0.
- Code license: MIT.

It is a starter set designed to grow. Contributions of additional original items with correct answers and failure-mode tags are welcome.

## Tests

```bash
python -m unittest discover -s tests -v   # 10 tests, no dependencies
```

## Why I built it

I build a Regents question engine and think about how these questions fail all day. The evals world keeps saying "design datasets that catch real failure modes, not easy ones." I had the raw material to do exactly that in a real domain, and most eval portfolios just run someone else's benchmark. So I published a designed one, with the taxonomy that makes the failure modes visible.

## License

Code MIT, data CC BY 4.0. See [LICENSE](LICENSE) and [data/DATASHEET.md](data/DATASHEET.md).
