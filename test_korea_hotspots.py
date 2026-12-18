from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from korea_hotspots import enrichment, tail, rows


class KoreaTests(TestCase):
    def test_published_rounding(self):
        self.assertEqual(round(float(enrichment(6,8)),1),35.1)
        self.assertEqual(round(float(enrichment(9,10)),1),42.1)

    def test_independent_patterns(self):
        for r in (1,17):
            a,b = r*1787,83536
            total = sum(a**sum(x)*b**(5-sum(x)) for x in product([0,1],repeat=5) if sum(x)>=2)
            self.assertEqual(tail(2,3,r), F(total,(a+b)**5))

    def test_threshold(self):
        self.assertLess(tail(2,8,1),F(1,20))
        self.assertGreater(tail(1,8,1),F(1,20))
        self.assertEqual(tail(0,8,1),1)
        self.assertEqual(len(list(rows())),7)

    def test_inputs(self):
        for args in [(-1,1,1),(2,0,1),(2,3,0),(True,2,1)]:
            with self.assertRaises(ValueError):
                tail(*args)
