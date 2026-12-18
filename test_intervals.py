from unittest import TestCase
from intervals import contrasts, endpoints


class TestIntervals(TestCase):
    def test_extremes(self):
        for n in range(1,25):
            self.assertAlmostEqual(endpoints(n,n,.00625)[0]**n,.00625)
            self.assertAlmostEqual((1-endpoints(0,n,.00625)[1])**n,.00625)

    def test_guard(self):
        with self.assertRaises(ValueError):
            endpoints(1,2,.00625)

    def test_contrasts(self):
        results=list(contrasts())
        self.assertEqual(len(results),6)
        self.assertTrue(all(-1<=lo<=hi<=1 for _,_,lo,hi in results))
        self.assertAlmostEqual(results[3][2],-results[3][3])

    def test_nesting(self):
        for a,b in zip(contrasts(.01),contrasts(.05)):
            self.assertLessEqual(a[2],b[2])
            self.assertGreaterEqual(a[3],b[3])

    def test_separation(self):
        from intervals import separation_lower
        for n,m in [(4,15),(1,15),(15,4),(4,4)]:
            d=separation_lower(n,m,.05/12)
            self.assertAlmostEqual(d,separation_lower(m,n,.05/12))
            self.assertAlmostEqual(min(1,n*(1+d)/(n+m) if m*(1+d)/(n+m)<=1 else d)**n *
                min(1,m*(1+d)/(n+m) if n*(1+d)/(n+m)<=1 else d)**m,.05/12)
