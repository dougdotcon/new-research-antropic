import unittest
from fractions import Fraction as F
from route_priority import score, variants, priorities, cc273, ratings, WEIGHTS


class RouteTests(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(sum(WEIGHTS),100)
        self.assertEqual(len(list(variants())),21)
        self.assertTrue(all(sum(w)==100 for w in variants()))

    def test_extremes(self):
        self.assertEqual(score((4,)*5),100)
        self.assertEqual(score((0,)*5),0)
        with self.assertRaises(ValueError):
            score((3,)*5,(1,)*5)

    def test_ranking(self):
        p=list(priorities())
        self.assertEqual([r['route'] for r in p],['CC273','CC22','CC1','CC29'])
        self.assertEqual([r['score'] for r in p],[78.75,67.5,66.25,48.75])

    def test_rank_sensitivity(self):
        r=ratings()
        self.assertTrue(all(score(r['CC273'],w)>max(score(v,w) for k,v in r.items()
                            if k!='CC273') for w in variants()))
        self.assertTrue(any(score(r['CC1'],w)>score(r['CC22'],w) for w in variants()))

    def test_thresholds(self):
        r=cc273()
        self.assertEqual(r['reclassifications'],6)
        self.assertEqual(r['additional_positive_losses'],8)
        self.assertEqual(r['markov_upper'],F(7,40))
        self.assertLess(F(21,85),F(1,4))
        self.assertGreaterEqual(F(22,86),F(1,4))

    def test_mean_does_not_determine_tail(self):
        # Both distributions have mean 0.7, but their tails at four differ.
        self.assertEqual(F(7,10)*1,F(7,40)*4)
        self.assertEqual(F(7,40),cc273()['markov_upper'])
