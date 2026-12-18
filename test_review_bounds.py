from fractions import Fraction as F
from itertools import combinations
from math import comb
from unittest import TestCase
from review_bounds import scenarios
from sensibilidade import fisher


class ReviewBounds(TestCase):
    def test_allocations(self):
        labels = [8]*4+[9]*4+[15]
        possibilities = {tuple(triple.count(k) for k in (8,9,15))
                         for triple in combinations(labels,3)}
        rows = list(scenarios())
        self.assertEqual(len(rows),63)
        for controls in range(9):
            self.assertEqual({r[2:5] for r in rows if r[1]==controls}, possibilities)

    def test_bounds(self):
        for model,d,a,b,c,n,m,p,q,s in scenarios():
            self.assertEqual(p,F(1,comb(n+m,n)))
            self.assertEqual(s,F(1,comb(6+m,6)))
            if model=='conditional':
                self.assertEqual(q<=F(1,20),a<=2)
                self.assertLessEqual(s,F(1,8008))
            self.assertLessEqual(s,F(1,1716))

    def test_boundary(self):
        self.assertEqual(fisher(2,2,10,0)[0]*3,F(1,22))
        self.assertGreater(fisher(2,2,9,0)[0]*3,F(1,20))
        self.assertEqual(fisher(1,1,15,0)[0],F(1,16))

    def test_specificity(self):
        self.assertEqual(fisher(4,4,5,5),(1,1))
