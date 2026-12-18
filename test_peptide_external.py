"""Independent integer checks of the CC281 and CC25 summary bounds."""
from fractions import Fraction
from unittest import TestCase


def totals(assigned, percent):
    """Enumerate all denominators compatible with whole-percent rounding."""
    return [n for n in range(assigned, 200 * assigned // (2 * percent - 1) + 1)
            if (2 * percent - 1) * n <= 200 * assigned < (2 * percent + 1) * n]


class TestPeptideExternal(TestCase):
    def test_site_denominators(self):
        self.assertEqual(totals(665 + 143, 31), list(range(2566, 2650)))
        self.assertEqual(totals(45 + 3649, 79), list(range(4647, 4706)))

    def test_worst_case_and_label_tipping_point(self):
        # For each denominator the two endpoints assign all unknowns to one allele.
        low = min(Fraction(665, n) for n in totals(808, 31))
        high = max(1 - Fraction(3649, n) for n in totals(3694, 79))
        self.assertEqual(round(float(100 * (low - high)), 2), 2.66)
        self.assertEqual(round(float(low / (1-low) * (1-high) / high), 4), 1.1582)
        self.assertGreater(low - Fraction(70, 2649), high)
        self.assertLess(low - Fraction(71, 2649), high)

    def test_study_extremes(self):
        zero = [(1, 1, 0)]*47 + [(0, 1, 0)]*5 + [(0, 0, 1)]*18 + [(0, 0, 7)]
        top = [(1, 0, 0)]*47 + [(0, 2, 1)]*23 + [(0, 6, 2)]
        for studies, wins in [(zero, 0), (top, 47)]:
            self.assertEqual(len(studies), 71)
            self.assertTrue(all(sum(s) > 0 for s in studies))
            self.assertEqual(list(map(sum, zip(*studies))), [47, 52, 25])
            self.assertEqual(sum(a > b for a, b, _ in studies), wins)
