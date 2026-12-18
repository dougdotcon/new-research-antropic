import unittest
from itertools import combinations
from math import comb
from fractions import Fraction
from robustez import cauda, limite, omissoes


class Robustez(unittest.TestCase):
    def test_pesos_por_enumeracao(self):
        for n in range(1,5):
            for m in range(1,16):
                for g in (1,2,5,10):
                    total = sum(g**sum(i<n for i in group)
                                for group in combinations(range(n+m),n))
                    self.assertAlmostEqual(cauda(n,m,g), g**n/total)

    def test_fronteiras(self):
        for n in range(1,5):
            for m in range(1,16):
                g = limite(n,m)
                self.assertGreaterEqual(cauda(n,m,g),.05)
                if g > 1:
                    self.assertLess(cauda(n,m,g-1e-8),.05)
                k,x,y,p,s,u,v = omissoes(n,m)
                self.assertEqual((x+y,u+v),(k,s))
                self.assertGreaterEqual(u*v,n*m)
                self.assertLess(((s-1)**2)//4,n*m)
                # Condicionamento equivalente, escolhendo as posições dos positivos.
                for i in range(k+1):
                    for a in range(i+1):
                        b = i-a
                        q = Fraction(sum(comb(n+a,t)*comb(m+b,n+b-t)
                                         for t in range(n,n+min(a,b)+1)),
                                     comb(n+m+i,n+b))
                        if i < k:
                            self.assertLess(q,Fraction(1,20))
                        if (a,b)==(x,y):
                            self.assertGreaterEqual(q,Fraction(1,20))
                            self.assertEqual(float(q),p)

    def test_referencia(self):
        self.assertAlmostEqual(limite(4,15),8.500889736)
        self.assertEqual(omissoes(4,15)[0],6)
        self.assertEqual(omissoes(4,15)[4],16)

    def test_entrada(self):
        with self.assertRaises(ValueError):
            cauda(0,1,1)
