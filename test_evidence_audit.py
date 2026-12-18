import unittest
from fractions import Fraction
from evidence_audit import bounds, minimum_strict_count, required_missing, results


class EvidenceAuditTests(unittest.TestCase):
    def test_strict_rounding(self):
        self.assertEqual(minimum_strict_count(100,Fraction(87,100)),88)
        self.assertEqual(minimum_strict_count(26123,Fraction(87,100)),22728)

    def test_bounds(self):
        self.assertEqual(bounds(10,6,4),(Fraction(2,5),Fraction(4,5)))
        self.assertEqual(bounds(10,10,4),(Fraction(2,5),)*2)

    def test_target(self):
        self.assertEqual(required_missing(10,6,4,Fraction(9,10)),5)
        self.assertEqual(required_missing(10,6,4,Fraction(1,2)),1)

    def test_source(self):
        r=dict(results())
        self.assertAlmostEqual(r['all_low_fraction_lower_bound'],22728/39715)
        self.assertAlmostEqual(r['non_triplet_fraction_of_significant_alternative_sites'],479/512)
        self.assertEqual(r['triplet_distance_events'],33)

    def test_invalid(self):
        for args in ((0,0,0),(5,6,2),(5,3,4), (5,3,-1)):
            with self.assertRaises(ValueError):
                bounds(*args)
        with self.assertRaises(ValueError):
            minimum_strict_count(10,Fraction(1))

    def test_fraction_is_not_full_population_rate(self):
        r=dict(results())
        self.assertLess(r['all_low_fraction_lower_bound'],.87)
        self.assertGreater(r['missing_low_fraction_for_90pct_if_eligible_at_minimum'],.95)
