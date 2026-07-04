"""Smoke + unit tests for regents_eval. Stdlib unittest, no deps."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from regents_eval.dataset import load_dataset, load_answers, Item
from regents_eval.scoring import score_mc, score_short, score_item
from regents_eval.evaluate import evaluate

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET = os.path.join(ROOT, "data", "dataset.jsonl")
ANSWERS = os.path.join(ROOT, "data", "model_answers_sample.jsonl")


class TestDataset(unittest.TestCase):
    def test_loads_all_items(self):
        items = load_dataset(DATASET)
        self.assertEqual(len(items), 24)
        subjects = {i.subject for i in items}
        self.assertEqual(subjects, {"earth_science", "living_environment", "algebra_1"})

    def test_every_item_has_failure_modes(self):
        for item in load_dataset(DATASET):
            self.assertTrue(item.failure_modes, msg=f"{item.id} has no failure_modes")

    def test_answers_load(self):
        self.assertEqual(len(load_answers(ANSWERS)), 24)


class TestScoring(unittest.TestCase):
    def setUp(self):
        self.mc = Item(id="x", subject="s", type="mc", question="q",
                       answer="B", choices=["A) foo", "B) 3 g/cm^3", "C) bar", "D) baz"])
        self.short = Item(id="y", subject="s", type="short", question="q",
                          answer="a stable internal environment", rubric_keywords=["internal"])

    def test_mc_letter_match(self):
        self.assertTrue(score_mc(self.mc, "B"))
        self.assertFalse(score_mc(self.mc, "A"))

    def test_mc_full_and_body_match(self):
        self.assertTrue(score_mc(self.mc, "B) 3 g/cm^3"))
        self.assertTrue(score_mc(self.mc, "3 g/cm^3"))

    def test_short_keyword_match(self):
        self.assertTrue(score_short(self.short, "it keeps the internal state steady"))
        self.assertFalse(score_short(self.short, "it keeps things steady"))


class TestEvaluate(unittest.TestCase):
    def setUp(self):
        self.ev = evaluate(DATASET, ANSWERS)

    def test_overall_matches_hand_count(self):
        # sample answers are wrong on 6 of 24 -> 18 correct
        self.assertEqual(self.ev.overall.correct, 18)
        self.assertEqual(self.ev.overall.total, 24)

    def test_negation_is_the_weak_spot(self):
        neg = self.ev.by_failure_mode["negation"]
        self.assertEqual(neg.total, 4)
        self.assertEqual(neg.correct, 0)          # all four negation items missed
        self.assertEqual(neg.accuracy, 0.0)

    def test_short_answers_scored_correct(self):
        # es-08 and le-05 sample answers contain the rubric keywords
        by_id = {s.id: s for s in self.ev.item_scores}
        self.assertTrue(by_id["es-08"].correct)
        self.assertTrue(by_id["le-05"].correct)

    def test_missing_answer_counts_as_wrong(self):
        # drop one answer and confirm it is scored missing + wrong
        import tempfile, json
        rows = [json.loads(l) for l in open(ANSWERS, encoding="utf-8") if l.strip()]
        rows = [r for r in rows if r["id"] != "es-01"]
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
            tmp = f.name
        try:
            ev = evaluate(DATASET, tmp)
            self.assertEqual(ev.missing_answers, 1)
            self.assertEqual(ev.overall.correct, 17)   # es-01 was correct before, now missing
        finally:
            os.unlink(tmp)


if __name__ == "__main__":
    unittest.main(verbosity=2)
