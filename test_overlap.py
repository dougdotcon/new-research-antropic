import unittest
from overlap import pilot, rotate, errors, cc1, miss, continuous


class OverlapTests(unittest.TestCase):
    def test_source(self):
        rows=list(pilot())
        self.assertEqual(len(rows),5)
        self.assertEqual(rows[1]['union'],21105)
        self.assertAlmostEqual(rows[1]['reference_pct'],91.02373037)
        self.assertAlmostEqual(rows[-1]['smaller_pct'],86.27008032)

    def test_anchor_excluded(self):
        rows=list(pilot())
        self.assertEqual(rows[0]['shared'],rows[0]['stable'])
        self.assertAlmostEqual(errors(rows)['stable'],412.22435897)
        self.assertAlmostEqual(errors(rows)['random'],5625.92122493)

    def test_rotation(self):
        rows=list(rotate(list(pilot())))
        self.assertEqual(sum(r['stable']<r['smaller_baseline'] for r in rows),4)
        self.assertGreater(rows[-1]['stable'],rows[-1]['smaller_baseline'])

    def test_gamma_fit(self):
        for row in cc1():
            k,s=row['shape'],row['scale']
            self.assertAlmostEqual(1-miss(k,s,1),.75)
            self.assertAlmostEqual(1-miss(k,s,row['depth_million']/40),302/822)

    def test_joint_against_numerical_integration(self):
        for row,expected in zip(cc1(),[278.0113924153326,258.81787862351933]):
            self.assertAlmostEqual(row['continuous'],expected)

    def test_incompatible(self):
        with self.assertRaises(ValueError):
            continuous(.75,.95,.4)
