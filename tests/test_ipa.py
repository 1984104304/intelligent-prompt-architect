import unittest
from scripts.validate import validate
from scripts.score import summarize, DIMENSIONS


def rating(arm, score=1, fail=False, trial=1):
    return {"case_id": "q01", "trial": trial, "arm": arm,
            "ratings": {key: score for key in DIMENSIONS}, "hard_failure": fail}


class TestIPA(unittest.TestCase):
    def test_repository(self):
        self.assertEqual(validate(), [])

    def test_win(self):
        s = summarize([rating("baseline"), rating("optimized", 2)], {"q01"})
        self.assertEqual(s["optimized_wins"], 1)

    def test_tie(self):
        self.assertEqual(summarize([rating("baseline"), rating("optimized")], {"q01"})["ties"], 1)

    def test_hard_failure_overrides_high_score(self):
        s = summarize([rating("baseline", 0), rating("optimized", 2, True)], {"q01"})
        self.assertEqual(s["baseline_wins"], 1)
        self.assertEqual(s["hard_failures"]["optimized"], 1)

    def test_both_fail(self):
        self.assertEqual(summarize([rating("baseline", 2, True), rating("optimized", 0, True)], {"q01"})["ties"], 1)

    def test_missing_pair(self):
        with self.assertRaises(ValueError):
            summarize([rating("baseline")], {"q01"})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize([rating("baseline"), rating("baseline")], {"q01"})

    def test_invalid_rating(self):
        row = rating("baseline", 3)
        with self.assertRaises(ValueError):
            summarize([row, rating("optimized")], {"q01"})

    def test_boolean_is_not_rating(self):
        with self.assertRaises(ValueError):
            summarize([rating("baseline", True), rating("optimized")], {"q01"})

    def test_unknown_case(self):
        with self.assertRaises(ValueError):
            summarize([rating("baseline"), rating("optimized")], {"q02"})

    def test_multiple_trials(self):
        rows = [rating("baseline"), rating("optimized", 2), rating("baseline", 2, trial=2), rating("optimized", trial=2)]
        s = summarize(rows, {"q01"})
        self.assertEqual((s["pairs"], s["optimized_wins"], s["baseline_wins"]), (2, 1, 1))

    def test_cost_pairs(self):
        a, b = rating("baseline"), rating("optimized")
        a["tokens"], b["tokens"] = 10, 20
        a["latency_ms"] = 100
        s = summarize([a, b], {"q01"})
        self.assertEqual(s["paired_optional_costs"]["tokens"]["optimized"], 20)
        self.assertNotIn("latency_ms", s["paired_optional_costs"])

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([], {"q01"})


if __name__ == "__main__":
    unittest.main()
