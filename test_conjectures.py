import unittest
from conjectures import detection, invert, mixture, results


class AggregateTests(unittest.TestCase):
    def setUp(self):
        self.r = {k:v for _,k,v in results()}

    def test_inverse(self):
        for p in (.001, .75, .999):
            self.assertAlmostEqual(detection(invert(p)), p)

    def test_bounds(self):
        self.assertEqual([self.r[k] for k in ('primary_count_min','primary_count_max',
                                             'overlap_min','overlap_max')],[613,620,93,302])
        self.assertLess(self.r['equivalent_depth_min'], self.r['equivalent_depth_max'])

    def test_marginals(self):
        for ratio in (13/40,16/40):
            f,mu = mixture(.75,302/822,ratio)
            self.assertTrue(.75 < f < 1)
            self.assertAlmostEqual(f*detection(mu),.75)
            self.assertAlmostEqual(f*detection(mu*ratio),302/822)

    def test_overlap(self):
        for side in ('min','max'):
            x = self.r['expected_overlap_at_'+side+'_depth']
            self.assertTrue(226.5 < x < 302)
        with self.assertRaises(ValueError):
            mixture(.75,.01,.4)

    def test_comparators(self):
        self.assertEqual(self.r['frilled_extra_TPM_for_tie'],1019)
        self.assertAlmostEqual(self.r['external_gap_pp_delta_0'],400/13-5)
        self.assertAlmostEqual(self.r['ratio_without_epistylis'],3/88)

    def test_reference_draw(self):
        self.assertAlmostEqual(self.r['expected_subclass'],226*211/3700)
        self.assertAlmostEqual(self.r['upper_tail_uniform_draw'],.413612663)
