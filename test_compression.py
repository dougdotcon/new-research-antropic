from unittest import TestCase
from compression import rows,stress,frontier


class TestCompression(TestCase):
    def test_data_processing(self):
        data=list(rows())
        self.assertEqual(len(data),75)
        for _,_,_,h,i,loss,errors,sufficient in data:
            self.assertLessEqual(i,h+1e-12)
            self.assertGreaterEqual(loss,-1e-12)
            self.assertEqual(abs(loss)<1e-12,sufficient)
            self.assertGreaterEqual(errors,0)

    def test_optima(self):
        records=list(frontier())
        self.assertEqual(len(records),15)
        for size,label in [(2,'5 | 8+9+15'),(3,'5 | 8+9 | 15')]:
            best=min((t for t in records if t[1]==size),key=lambda t:t[4])
            self.assertEqual(best[0],label)

    def test_nested(self):
        last={}
        for k,label,groups,count,loss,errors in stress():
            self.assertEqual(count,[1,5,14,30][k])
            self.assertGreaterEqual(loss,last.get(label,0)-1e-12)
            last[label]=loss
            if groups==4:
                self.assertAlmostEqual(loss,0)

    def test_switch(self):
        for k in (1,2,3):
            opts=[t for t in stress() if t[0]==k and t[2]==3]
            winners={t[1] for t in opts if abs(t[4]-min(x[4] for x in opts))<1e-12}
            expected={'5 | 8+9 | 15'} if k<3 else {'5 | 8+15 | 9','5 | 8 | 9+15'}
            self.assertEqual(winners,expected)
