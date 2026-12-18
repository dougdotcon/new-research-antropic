from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from sleep_composition import A, B, variation, rows


class CompositionTests(TestCase):
    def test_endpoints(self):
        self.assertEqual(variation(4, 4, 4), 0)
        self.assertEqual(variation(3, 5, 0), 1)

    def test_invalid(self):
        for args in [(0, 1, 0), (3, 2, 3), (2, 3, -1), (2, 3, 1.5)]:
            with self.assertRaises(ValueError):
                variation(*args)

    def test_exhaustive_binary_outcomes(self):
        for a, b in [(3, 4), (4, 3), (3, 3)]:
            for k in range(min(a, b)+1):
                gaps = (F(sum(x[:a]), a) - F(sum(x[a-k:]), b)
                        for x in product([0, 1], repeat=a+b-k))
                self.assertEqual(max(gaps), variation(a, b, k))

    def test_sharp_witness(self):
        self.assertEqual([r[4] for r in rows()], [F('2.17125'), F('2.895')])
        for k, n, tv, gap, span, value, shortfall, _ in rows():
            self.assertEqual((k*B+n*value)/15, A)
            self.assertEqual(value-B, span)
            self.assertEqual(shortfall+tv, gap)

    def test_weighted_counterexample(self):
        for *_, mass in rows():
            self.assertTrue(0 < mass < 1)
            self.assertEqual(mass + (1-mass)*B, A)
