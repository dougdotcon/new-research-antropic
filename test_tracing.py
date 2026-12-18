import unittest
from fractions import Fraction as F
from tracing import children, frontier, tracing_ratio


class TestTracing(unittest.TestCase):
    def test_independent_full_grid(self):
        for p in range(1,5):
            grid = [(i,j) for i in range(41,79-p) for j in range(107,497)
                    if F(i,78) <= F(j,740)]
            winner, interaction, size = frontier(p)
            self.assertEqual(size,len(grid))
            self.assertEqual(max(i for i,j in grid),52)
            self.assertEqual(winner[0],F(41,2*p))
            self.assertIn(winner[2:4],grid)
            self.assertGreaterEqual(interaction,F(41*244,p*107))

    def test_witness(self):
        self.assertEqual(tracing_ratio(78,41,4,52),F(41,8))
        self.assertLess(F(52,78),F(494,740))
        self.assertLess(F(244,246)/F(107,494),F(41,8))

    def test_reclassification(self):
        self.assertEqual(frontier(4,2)[0][0],F(22692,5885))
        self.assertEqual(frontier(4,5)[0][0],F(34,11))

    def test_subgroups(self):
        options = [(F(17,17+p),F(24,24+q)) for p in range(5)
                   for q in range(5) if 1 <= p+q <= 4]
        self.assertEqual(len(options),14)
        self.assertEqual(min(map(max,options)),F(24,26))
        self.assertEqual(min(r for _,r in options),F(24,28))

    def test_site_vs_child(self):
        self.assertEqual(children(78,41,74),(37,41))
        self.assertEqual(min(F(children(78,41,d)[0],d) for d in range(74,79)),F(1,2))
        self.assertEqual(children(78,41,78),(41,41))

    def test_impossible_counts(self):
        with self.assertRaises(ValueError):
            frontier(0)
        with self.assertRaises(ValueError):
            children(78,41,79)
