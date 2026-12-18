from unittest import TestCase
from itertools import product
from math import comb
from information import summary, comparisons, null_mean, mle, normalizer, F


class InformationTests(TestCase):
    def test_chain_rule(self):
        hx,hy,residual,accuracy=summary()
        self.assertAlmostEqual(hx-residual,hy)
        self.assertEqual(accuracy,19/24)
        self.assertGreater(residual,0)

    def test_normalization(self):
        for n in range(1,10):
            self.assertEqual(sum(mle(sum(v),n) for v in product((0,1),repeat=n)),normalizer(n))
        for n in range(1,25):
            self.assertEqual(sum(comb(n,k)*mle(k,n)/normalizer(n) for k in range(n+1)),F(1))

    def test_null(self):
        self.assertAlmostEqual(null_mean((24,),9),0)
        self.assertAlmostEqual(null_mean((1,1),1),1)
        self.assertGreater(null_mean((15,4,4,1),9),null_mean((15,9),9))

    def test_ranking(self):
        results=list(comparisons())
        self.assertEqual(len(results),125)
        winners={name:label for name,label,_,gap,_ in results if gap==0}
        self.assertEqual(len(winners),9)
        self.assertEqual(winners['observed'],'5 | 8+9+15')
        self.assertEqual(winners['drop_one_15'],'5 | 8+9')
        self.assertEqual(winners['flip_15'],'5+15 | 8+9')
