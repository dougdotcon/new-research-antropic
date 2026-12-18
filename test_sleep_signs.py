from fractions import Fraction
from itertools import product
from unittest import TestCase
from sleep_signs import upper_tail, rows


class SleepSigns(TestCase):
    def test_invalid(self):
        for args in [(0,0),(-1,10),(11,10),(True,10),(3,4.5)]:
            with self.assertRaises(ValueError):
                upper_tail(*args)

    def test_enumeration(self):
        totals = [sum(x) for x in product((0,1), repeat=10)]
        for k in range(11):
            self.assertEqual(upper_tail(k,10), Fraction(sum(v >= k for v in totals),1024))

    def test_boundary(self):
        self.assertEqual(min(k for k in range(11) if upper_tail(k,10) < Fraction(1,20)),9)

    def test_rows(self):
        self.assertEqual([r[3] for r in rows()], [386/1024,56/1024,176/1024,56/1024])
        self.assertEqual(list(rows())[-1][-1],176/1024)
