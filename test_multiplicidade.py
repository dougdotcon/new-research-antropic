import unittest
from fractions import Fraction as F
from itertools import combinations
from math import comb
from multiplicidade import ALFA, bonf, familia, fronteira, grade, holm


class TestMultiplicidade(unittest.TestCase):
    def test_familia(self):
        ps = familia()
        self.assertEqual(ps,{8:F(1,3876),9:F(1,3876),15:F(1,16)})
        self.assertEqual(holm(ps),{8:F(1,1292),9:F(1,1292),15:F(1,16)})

    def test_fechamento(self):
        # Referência independente por todas as interseções de hipóteses.
        for ps in (familia(),dict(a=F(1,8),b=F(1,9),c=F(1,3),d=F(3,4))):
            ref = {key:max(min(1,k*min(ps[i] for i in grupo))
                           for k in range(1,len(ps)+1)
                           for grupo in combinations(ps,k) if key in grupo)
                   for key in ps}
            self.assertEqual(holm(ps),ref)
            self.assertEqual(holm(dict(reversed(list(ps.items())))),ref)

    def test_limites(self):
        linhas = list(grade())
        self.assertEqual(len(linhas),60)
        for n,m,p,k,*_ in linhas:
            self.assertEqual(F(p),F(1,comb(n+m,n)))
            self.assertLessEqual(k*F(p),ALFA)
            self.assertGreater((k+1)*F(p),ALFA)
        self.assertEqual(fronteira(F(1,3876)),193)
        self.assertEqual(fronteira(F(1,816)),40)
        self.assertEqual(fronteira(F(1,20)),1)

    def test_invalidos(self):
        with self.assertRaises(ValueError):
            bonf(F(1,5),0)
        with self.assertRaises(ValueError):
            fronteira(F(0))
