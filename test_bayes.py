from unittest import TestCase
from math import comb
from fractions import Fraction as F
import csv
from bayes import ROOT, analisar, cenarios
from sensibilidade import fisher


def preditiva(n,x,r):
    p = F(1)
    for i in range(n):
        p *= F(r+(i if i<x else i-x),2*r+i)
    return p


class TestBayes(TestCase):
    def test_fonte(self):
        with (ROOT/'fonte.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([(int(t['nt']),int(t['linhagens']),int(t['duas_alcas']))
                          for t in rows],[(5,15,0),(8,4,4),(9,4,4),(15,1,1)])
        self.assertEqual(fisher(3,3,15,0)[0],F(1,816))
        self.assertEqual(len(list(cenarios())),63)

    def test_preditiva_e_ordem(self):
        for _,n,x,m,y in cenarios():
            for r in (1,2,5,10):
                bf,p,d = analisar(n,x,m,y,r)
                self.assertEqual(bf,preditiva(n,x,r)*preditiva(m,y,r)/preditiva(n+m,x+y,r))
                # Duas estatísticas de ordem uniformes. Nas primeiras a+c-1
                # posições devem aparecer menos de a itens do primeiro grupo.
                N,M = n+2*r-1,m+2*r-1
                a,c = x+r,y+r
                k = a+c-1
                self.assertEqual(p,F(sum(comb(N,i)*comb(M,k-i) for i in range(a)),comb(N+M,k)))
                self.assertEqual(analisar(m,y,n,x,r),(bf,1-p,-d))

    def test_referencia(self):
        self.assertEqual(analisar(4,4,15,0,1),(969,F(20348,20349),F(79,102)))

    def test_contagens(self):
        with self.assertRaises(ValueError):
            analisar(4,5,15,0,1)
