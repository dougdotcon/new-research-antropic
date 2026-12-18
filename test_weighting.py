from unittest import TestCase
from weighting import profile, weights, cases, winners
from compression import stress


class TestWeighting(TestCase):
    def test_match_previous(self):
        reference={(k,label):v for k,label,_,_,v,_ in stress()}
        for _,k,_,label,v in profile(0):
            self.assertAlmostEqual(v,reference[k,label])

    def test_grid(self):
        self.assertEqual(len(list(cases())),30)
        for i in range(101):
            self.assertAlmostEqual(sum(weights(i/100).values()),1)
            for _,k,n,label,_ in winners(i/100):
                if k<=2 and n==3:
                    self.assertEqual(label,'5 | 8+9 | 15')

    def test_original(self):
        for a in (0,.5,1):
            zero=[t[3] for t in profile(a) if t[1]==0 and t[2]==2 and t[4]<1e-12]
            self.assertEqual(zero,['5 | 8+9+15'])

    def test_crossover(self):
        self.assertEqual(next(winners(.74))[3],'5 | 8+9+15')
        self.assertEqual(next(winners(.75))[3],'5+15 | 8+9')
        with self.assertRaises(ValueError):
            weights(-1)
