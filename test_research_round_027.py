import csv
import unittest
from fractions import Fraction as F
from pathlib import Path

from research_round_027 import normalize, result


class TestRound027(unittest.TestCase):
    def test_reference_ratios(self):
        self.assertEqual(normalize(".011", "-.048", ".090", ".48"),
                         (F(11, 480), F(-1, 10), F(3, 16)))

    def test_reference_excluded_by_reported_interval(self):
        _, lower, upper = normalize(".011", "-.048", ".090", ".48")
        self.assertLessEqual(lower, 0)
        self.assertGreaterEqual(upper, 0)
        self.assertLess(upper, 1)

    def test_interval_width(self):
        _, lower, upper = normalize(".011", "-.048", ".090", ".48")
        self.assertEqual((upper - lower) * F(".48"), F(".138"))

    def test_invalid(self):
        for args in [("0", "-1", "1", "0"), ("2", "0", "1", "1")]:
            with self.assertRaises(ValueError):
                normalize(*args)

    def test_saved_ratios(self):
        with Path(__file__).with_name("cc233_reference_ratios.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual({r["quantity"]: F(r["exact_ratio"]) for r in rows}, result())
        for row in rows:
            self.assertAlmostEqual(float(row["percent_of_fixed_reference"]),
                                   float(result()[row["quantity"]] * 100), places=5)
