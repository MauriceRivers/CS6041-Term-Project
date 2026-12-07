"""Correctness and archived-data checks for the Track B project."""
import csv
import re
import unittest
from pathlib import Path

from regex_experiment import CASES, REPEATS, measure


class ExperimentTests(unittest.TestCase):
    def test_expected_matches(self):
        for name, expression, make_text, lengths in CASES:
            for n in lengths:
                with self.subTest(case=name, n=n):
                    self.assertEqual(len(make_text(n)), n + 1)
                    self.assertEqual(
                        re.fullmatch(expression, make_text(n)) is not None,
                        name == "literal_match",
                    )

    def test_equivalent_patterns(self):
        for s in ["", "a", "aa", "aaa", "a!", "b", "ab"]:
            expected = re.fullmatch("a+", s) is not None
            for pattern in ["(a+)+$", "(a|aa)+$"]:
                self.assertEqual(re.fullmatch(pattern, s) is not None, expected)

    def test_measure(self):
        elapsed, matched = measure(re.compile("a+b"), "aaab")
        self.assertGreaterEqual(elapsed, 0)
        self.assertTrue(matched)

    def test_archived_results(self):
        with (Path(__file__).parent / "results" / "timings.csv").open(newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), 24)
        self.assertEqual(sum(int(r["repeats"]) for r in rows), 168)
        for row in rows:
            self.assertEqual(int(row["input_length"]), int(row["n"]) + 1)
            self.assertEqual(int(row["repeats"]), REPEATS)
            self.assertEqual(row["matched"], str(row["case"] == "literal_match"))
            self.assertAlmostEqual(
                float(row["median_ms"]), float(row["median_ns"]) / 1e6, places=6
            )


if __name__ == "__main__":
    unittest.main()
