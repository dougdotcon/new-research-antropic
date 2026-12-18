from fractions import Fraction as F
from unittest import TestCase
from identification import gap, rows, source


class TestIdentification(TestCase):
    def test_witnesses(self):
        observed,totals=source()
        for name,k,lo,hi,*counts in rows():
            for v,w in ((lo,counts[:4]),(hi,counts[4:])):
                self.assertTrue(all(0<=x<=n for x,n in zip(w,totals)))
                self.assertLessEqual(sum(abs(x-y) for x,y in zip(w,observed)),k)
                self.assertEqual(gap(w,totals,name),v)

    def test_closed_forms(self):
        for name,k,lo,hi,*_ in rows():
            if name=='8_vs_other_long':
                self.assertEqual((lo,hi),(-min(F(k,4),1),min(F(k,5),1)))
            else:
                n=4 if name=='8_vs_5' else 9
                self.assertEqual(hi,1)
                self.assertEqual(lo,1-min(F(k,n),1)-min(F(max(0,k-n),15),1))

    def test_no_link(self):
        self.assertEqual([(lo,hi) for _,k,lo,hi,*_ in rows() if k==24],[(-1,1)]*3)

    def test_nested(self):
        last={}
        for name,k,lo,hi,*_ in rows():
            if k:
                self.assertLessEqual(lo,last[name][0])
                self.assertGreaterEqual(hi,last[name][1])
            last[name]=lo,hi
