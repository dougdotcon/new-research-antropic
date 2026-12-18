from itertools import combinations
from unittest import TestCase
from sleep_overlap import bounds, rows


class SleepOverlap(TestCase):
    def test_all_small_rosters(self):
        for n in range(8):
            for a in range(n+1):
                for b in range(n+1):
                    sizes = [len(set(range(a)).intersection(group))
                             for group in combinations(range(n),b)]
                    self.assertEqual((min(sizes),max(sizes)),bounds(n,a,b))

    def test_joint_feasibility(self):
        # The original 10 split 7 + 3. Five additional and one other make 16.
        feasible = []
        for g in combinations(range(16),12):
            counts = [sum(lo <= i < hi for i in g)
                      for lo,hi in [(0,15),(0,10),(0,7),(7,10),(10,15)]]
            feasible.append(counts)
        self.assertEqual(len(feasible),1820)
        for row,col in zip(rows(),zip(*feasible)):
            self.assertEqual(row[4:6],(min(col),max(col)))
            self.assertEqual(row[6:],(12-max(col),12-min(col)))

    def test_boundary(self):
        self.assertEqual(bounds(16,3,12),(0,3))
        self.assertEqual(bounds(16,15,12),(11,12))
        self.assertEqual(bounds(16,10,12),(6,10))

    def test_invalid(self):
        for v in [(16,17,1),(16,-1,0),(16,3,12.5)]:
            with self.assertRaises(ValueError):
                bounds(*v)
