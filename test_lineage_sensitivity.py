import unittest
from fractions import Fraction as F
from lineage_sensitivity import (binomial_tail, beta_binomial_tail, moment_extremes,
                                  scenarios)


class LineageSensitivityTests(unittest.TestCase):
    def test_binomial_limits(self):
        self.assertEqual(binomial_tail(3, F(0), 1), 0)
        self.assertEqual(binomial_tail(3, F(1), 3), 1)
        self.assertEqual(binomial_tail(3, F(1, 2), 2), F(1, 2))
        self.assertEqual(beta_binomial_tail(3, F(1, 2), F(0), 2), F(1, 2))

    def test_moment_endpoints(self):
        lo, hi = moment_extremes(13, F(7, 10), F(1, 10), 4)
        self.assertEqual(lo[0], 0)
        self.assertEqual(hi[0], F(1351, 13000))
        self.assertEqual(sum(hi[2]), 1)
        self.assertEqual(sum(x*w for x,w in zip(hi[1],hi[2])), F(7,10))

    def test_pairwise_independence_is_not_full_independence(self):
        lo, hi = moment_extremes(13, F(7,10), F(0), 4)
        independent = binomial_tail(13, F(7,130), 4)
        self.assertEqual(hi[0], F(49,1300))
        self.assertLess(lo[0], independent)
        self.assertLess(independent, hi[0])

    def test_beta_binomial_inside_bounds(self):
        for row in scenarios():
            self.assertLessEqual(row['min_tail'], row['beta_binomial_tail'])
            self.assertLessEqual(row['beta_binomial_tail'], row['max_tail'])

    def test_infeasible_moments(self):
        with self.assertRaises(ValueError):
            moment_extremes(13, F(7,10), F(-1), 4)

    def test_scenarios(self):
        rows = list(scenarios())
        self.assertEqual(len(rows), 8)
        self.assertGreater(rows[2]['max_tail'], .05)
        self.assertLess(rows[0]['max_tail'], .05)
