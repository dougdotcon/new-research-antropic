"""Check the aggregate K/L overlap in Nexyra v1.3. See RESEARCH_ROUND_036.md."""
from fractions import Fraction
import unittest


def overlap(a, b, shared):
    if any(type(x) is not int or x < 0 for x in (a, b, shared)):
        raise ValueError("Invalid counts")
    union = a + b - shared
    if shared > min(a, b) or union == 0:
        raise ValueError("Inconsistent or empty sets")
    return union, Fraction(shared, union)


class TestOverlap(unittest.TestCase):
    def test_published_summary(self):
        union, ratio = overlap(9080, 13944, 5370)
        self.assertEqual(union, 17654)
        self.assertEqual(format(float(ratio), '.1%'), '30.4%')

    def test_sets(self):
        for a, b in [({1}, {2}), ({1, 2}, {2, 3}), ({1}, {1})]:
            self.assertEqual(overlap(len(a), len(b), len(a & b)),
                             (len(a | b), Fraction(len(a & b), len(a | b))))

    def test_invalid(self):
        for args in [(0, 0, 0), (1, 2, 2), (-1, 3, 0)]:
            with self.assertRaises(ValueError):
                overlap(*args)


if __name__ == '__main__':
    n, j = overlap(9080, 13944, 5370)
    print(f'K/L union = {n}, shared fraction = {float(j):.4%}')
    unittest.main()
