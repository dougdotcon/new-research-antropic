import csv
import unittest
from pathlib import Path
from fractions import Fraction as F
from research_round_026 import min_label_flips, rows, ci_contains, scaled_gain


class TestResearchRound026(unittest.TestCase):
    def test_minimum_flips(self):
        self.assertEqual(min_label_flips(41, 4, 107, 244), (28, 28, 0))
        self.assertGreater(F(14,45), F(107,351))
        self.assertLessEqual(F(13,45), F(107,351))

    def test_paternal_uncertainty(self):
        self.assertEqual([r[1] for r in rows()], [29, 29, 28, 28, 28])

    def test_small_case_all_directions(self):
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    for d in range(4):
                        if not (a+b and c+d):
                            continue
                        brute = min(x+y+z+w
                            for x in range(a+1) for y in range(b+1)
                            for z in range(c+1) for w in range(d+1)
                            if F(a-x+y,a+b) <= F(c-z+w,c+d))
                        self.assertEqual(min_label_flips(a,b,c,d)[0],brute)

    def test_invalid_counts(self):
        for counts in [(0,0,1,1), (1,1,-1,2), (1,1,0,0)]:
            with self.assertRaises(ValueError):
                min_label_flips(*counts)

    def test_interval_interpretation(self):
        self.assertTrue(ci_contains(-.32,.67,0))
        self.assertTrue(ci_contains(-.32,.67,.6))
        self.assertFalse(ci_contains(.43,.76,0))
        self.assertTrue(ci_contains(.43,.76,.6))

    def test_synthetic_recovery_scaling(self):
        self.assertEqual(scaled_gain("0.60", "-1.83"), F("-0.01098"))
        self.assertEqual(scaled_gain("0.60", "-4.34"), F("-0.02604"))
        self.assertEqual(scaled_gain("0.60", "0.67"), F("0.00402"))
        self.assertEqual(scaled_gain("0.60", "100"), F("0.60"))

    def test_saved_table(self):
        path = Path(__file__).with_name("label_flips_026.csv")
        with path.open(newline="") as stream:
            actual = [tuple(map(int, row)) for row in list(csv.reader(stream))[1:]]
        self.assertEqual(actual, list(rows()))

    def test_reported_interval_widths(self):
        self.assertAlmostEqual((.67+.32)/(.76-.43),3)
