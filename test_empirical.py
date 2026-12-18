from math import comb
from unittest import TestCase
from empirical import F, lower_tail, read_counts, results


class Empirical(TestCase):
    def test_accounting(self):
        d=read_counts()
        self.assertEqual(d['classified'],226)
        self.assertEqual(d['covered_sites'],7)
        self.assertEqual(d['spanning'],6)
        r=results(d)
        self.assertEqual(r['spanning_or_both_sides_share']+r['one_side_only_share'],1)

    def test_reference(self):
        r=results(read_counts())
        self.assertEqual(r['detected_share'],F(226,2842))
        self.assertEqual(r['catalogue_share'],F(3700,32353))
        self.assertAlmostEqual(float(r['lower_tail_under_uniform_recovery'])*1e10,1.0453539426798183)

    def test_small_populations(self):
        for N in range(1,11):
            for K in range(N+1):
                for n in range(N+1):
                    total=0
                    for x in range(max(0,n+K-N),min(n,K)+1):
                        total+=comb(K,x)*comb(N-K,n-x)
                        self.assertEqual(lower_tail(N,K,n,x),F(total,comb(N,n)))

    def test_mismatched_denominators(self):
        d=read_counts()
        d['search_database']-=1
        with self.assertRaises(ValueError):
            results(d)
