import unittest
from fractions import Fraction as F
from portfolio_audit import read, portfolio, sensitivity, summary, score


class PortfolioTests(unittest.TestCase):
    def test_coverage(self):
        rows=read('catalog_screen.csv')
        self.assertEqual(len({r['title_sha256'] for r in rows}),270)
        self.assertEqual(len({r['cc'] for r in rows if r['cc']}),256)
        self.assertEqual(sum(r['review_level']=='title' for r in rows),14)
        self.assertTrue({r['cc'] for r in portfolio()} <= {r['cc'] for r in rows})

    def test_leader(self):
        rows=list(portfolio())
        self.assertEqual(len(rows),13)
        self.assertEqual((rows[0]['cc'],rows[0]['sole_first']),('152',21))
        self.assertLess(score((3,3,2,4,4)),rows[1]['score'])

    def test_two_sided(self):
        s=summary()
        self.assertAlmostEqual(float(s['fisher_two_sided'])/1e-15,2.04251803169733)
        self.assertEqual(s['odds_ratio_min'],F(41*244,4*107))

    def test_exhaustive_missing(self):
        rows=list(sensitivity())
        self.assertEqual(len(rows),142)
        for row in rows:
            x=row['inside_unknown_as_maternal']
            feasible=[z for z in range(390) if (107+z)*78 >= (41+x)*740]
            self.assertEqual(bool(feasible),bool(row['possible']))
            if feasible:
                self.assertEqual(min(feasible),row['outside_needed'])

    def test_limits(self):
        r=summary()
        self.assertEqual(r['outside_needed'],282)
        self.assertEqual(r['inside_needed_to_guarantee'],12)
        self.assertEqual(r['reassignments_to_tie'],2)
        self.assertLess(r['min_gap'],0)
        self.assertGreater(r['inside_min'],F(1,2))
