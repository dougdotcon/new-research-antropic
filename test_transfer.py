import unittest
from transfer import anchor, predict, evaluate, summary


class TransferTests(unittest.TestCase):
    def test_fixed_anchor(self):
        self.assertEqual(anchor(),(17446,19266,15704))
        self.assertEqual(set(predict(*anchor()[:2])[k] for k in ('forward','smaller','dice')),{15704})

    def test_reconstruction(self):
        first=next(evaluate())
        self.assertEqual(first['union'],17419)
        self.assertEqual(first['observed']+1028,14454)
        self.assertEqual(first['observed']+2965,16391)

    def test_orientation(self):
        p,q=predict(14454,16391),predict(16391,14454)
        self.assertEqual(p['forward'],q['reverse'])
        for key in ('smaller','dice'):
            self.assertEqual(p[key],q[key])

    def test_errors(self):
        arab,rice=summary(list(evaluate()))
        self.assertAlmostEqual(arab['forward_mae'],65.45479082)
        self.assertAlmostEqual(rice['forward_mae'],2489.04633378)
        self.assertAlmostEqual(rice['smaller_mae'],621.27272727)

    def test_infeasible(self):
        with self.assertRaises(ValueError):
            predict(5,100)
