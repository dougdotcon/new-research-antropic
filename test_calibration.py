from unittest import TestCase
from calibration import calibration
from sensibilidade import fisher
from closure import conditional


class TestCalibration(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=list(calibration())

    def test_external_example(self):
        # SciPy fisher_exact documentation, [[6,2],[1,4]]
        one,two=fisher(8,6,5,1)
        self.assertAlmostEqual(float(one),0.08624708624708627)
        self.assertAlmostEqual(float(two),0.10256410256410257)
        self.assertEqual(conditional((0,1),{0:(6,8),1:(1,5)}),two)

    def test_weights(self):
        self.assertEqual(len(self.rows),25)
        self.assertEqual(sum(r[1] for r in self.rows),2**24)

    def test_complement(self):
        for left,right in zip(self.rows,reversed(self.rows)):
            self.assertEqual(left[1:],right[1:])

    def test_global_null(self):
        for k,total,raw,adjusted,*_ in self.rows:
            self.assertLessEqual(20*adjusted,total)
            self.assertLessEqual(adjusted,raw)
        self.assertGreater(self.rows[12][4],.05)
