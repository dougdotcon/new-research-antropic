import unittest
from fractions import Fraction
from itertools import combinations
from math import comb
from discrimination import odds, distribution, controls, scenarios


class DiscriminationTests(unittest.TestCase):
    def test_uniform(self):
        law=distribution(822,613,302,1)
        for x,v in law.items():
            self.assertAlmostEqual(v,comb(613,x)*comb(209,302-x)/comb(822,302),12)

    def test_noncentral(self):
        for w in (0.2,2,50):
            law=distribution(12,7,6,w)
            weights={x:comb(7,x)*comb(5,6-x)*w**x for x in law}
            for x,v in law.items():
                self.assertAlmostEqual(v,weights[x]/sum(weights.values()),13)

    def test_exchangeability(self):
        # Integrate out exactly one uniformly placed invisible pair.
        panel=set(range(6))
        hits=list(combinations(panel,3))
        weights=[sum(not set(z).intersection(hit) for z in combinations(panel,2))
                 for hit in hits]
        self.assertEqual(set(weights),{3})
        self.assertEqual(Fraction(weights[0],sum(weights)),Fraction(1,20))

    def test_cluster_dependence_counterexample(self):
        # Equal individual hit rates can coexist with a nonuniform hit set.
        groups=[{0,1},{2,3},{4,5}]
        self.assertTrue(all(sum(x in g for g in groups)==1 for x in range(6)))
        self.assertEqual(sum(set(pair) in groups for pair in combinations(range(6),2)),3)
        self.assertEqual(Fraction(3,comb(6,2)),Fraction(1,5))

    def test_margins(self):
        rows=list(scenarios())
        self.assertEqual(len(rows),48)
        self.assertEqual({r['primary'] for r in rows},set(range(613,621)))
        self.assertTrue(all(r['lower']<=r['mean']<=r['upper'] for r in rows))
        self.assertEqual(max(r['upper'] for r in rows if r['model']=='independent'),239)
        self.assertEqual(min(r['lower'] for r in rows if r['model']!='independent'),248)

    def test_controls(self):
        self.assertAlmostEqual(controls()['ratio'],168.53752305)
        self.assertEqual(controls()['additional_control_hits_for_parity'],5864)

    def test_bad_joint(self):
        with self.assertRaises(ValueError):
            odds(.75,.36,.02)
