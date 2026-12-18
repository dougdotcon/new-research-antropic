import unittest
from itertools import combinations
from fractions import Fraction
from sensibilidade import fisher, scenarios


class TestAudit(unittest.TestCase):
    def test_count(self):
        tables = {tuple(row[1:]) for row in scenarios()}
        self.assertEqual(len(tables), 139)

    def test_reference(self):
        self.assertEqual(fisher(4,4,15,0), (Fraction(1,3876),)*2)
        self.assertEqual(fisher(1,1,15,0)[0], Fraction(1,16))
        self.assertEqual(fisher(2,2,2,0)[1], Fraction(1,3))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            fisher(4,5,15,0)

    def test_enumeration(self):
        for _, n, a, m, b in scenarios():
            counts = [0]*(n+1)
            for group in combinations(range(n+m), n):
                counts[sum(i < a+b for i in group)] += 1
            upper = sum(counts[a:])
            bilateral = sum(x for x in counts if x <= counts[a])
            self.assertEqual(fisher(n,a,m,b),
                             (Fraction(upper,sum(counts)), Fraction(bilateral,sum(counts))))
