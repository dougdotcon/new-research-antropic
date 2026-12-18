from unittest import TestCase
from partial_nulls import strata,attainable,F
from calibration import calibration


class ConditionalChecks(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records=list(strata())

    def test_mass(self):
        patterns={r[0] for r in self.records}
        self.assertEqual(len(patterns),14)
        self.assertEqual(len(self.records),2909)
        for pattern in patterns:
            self.assertEqual(sum(r[2] for r in self.records if r[0]==pattern),2**24)

    def test_global(self):
        self.assertEqual(sorted((k[0],n,u,v) for p,k,n,u,v in self.records if len(p)==1),
                         [r[:4] for r in calibration()])

    def test_bound(self):
        self.assertEqual(max(F(v,n) for p,k,n,u,v in self.records),F(17235,817190))
        for p,k,n,u,v in self.records:
            self.assertLessEqual(v,u)
            self.assertLessEqual(20*v,n)

    def test_resolution(self):
        rows=list(attainable())
        self.assertEqual([(a,b) for a,b,_,_,r in rows if r],[(5,8),(5,9)])
        self.assertEqual(rows[3],(8,9,F(1,35),F(2,35),0))
