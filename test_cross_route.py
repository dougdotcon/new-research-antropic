"""Arithmetic checks for published aggregate summaries. No biological procedures."""
from fractions import Fraction as F
from math import comb
from unittest import TestCase


class TestCrossRoute(TestCase):
    def test_phase_covariance_bound(self):
        # The maximum standard error occurs at correlation -1.
        self.assertAlmostEqual((.67 + .03) / (.15 + .04), 3.684210526)
        self.assertAlmostEqual(.69 / .20, 3.45)

    def test_phase_spatial_attenuation(self):
        self.assertAlmostEqual(1 - .10/.48, 19/24)
        self.assertAlmostEqual(1 - .105/.475, .7789473684)
        self.assertAlmostEqual(1 - .095/.485, .8041237113)

    def test_cell_line_bounds(self):
        self.assertEqual(106+20,126)
        self.assertEqual(547+187,734)
        self.assertGreaterEqual(F(54+46,126),F(79,100))
        self.assertLess(F(2+34,734),F(5,100))
        self.assertGreater(F(2+35,734),F(5,100))

    def test_frog_label_probabilities(self):
        self.assertAlmostEqual(1e12/comb(93,9),1.0396784611221697)
        self.assertEqual(F(1,comb(10,3)),F(1,120))
        self.assertEqual(F(1,comb(6,3)),F(1,20))

    def test_fish_detection_ratio(self):
        self.assertEqual(F(2,364)/F(88,113),F(113,16016))
        self.assertGreater(F(88,113)/F(2,364),141)

    def test_shark_conditional_denominator(self):
        self.assertEqual(F(50,49+50),F(50,99))
        self.assertLess(F(400,99),F(405,100))

    def test_cell_detection_bounds(self):
        # Both constructions yield five cells with all six markers.
        low = [(True, True)]*5 + [(False, False)]*134
        high = [(True, True)]*5 + [(True, False)]*134
        self.assertEqual(sum(a and b for a,b in low),5)
        self.assertEqual(sum(a and b for a,b in high),5)
        self.assertEqual(sum(a for a,b in low),5)
        self.assertEqual(sum(a for a,b in high),139)

    def test_external_origin_bounds(self):
        self.assertEqual(28032-3481,24551)
        self.assertEqual(2295+7083,9378)
        self.assertEqual(24551-9378,15173)
        self.assertLess(F(2295,24551),F(41,78))
        self.assertGreater(F(2295+15173,24551),F(41,78))
