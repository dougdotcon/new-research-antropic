"""Cross-check occupancy tails with a positive-coefficient recurrence."""
import unittest
from math import comb
from fractions import Fraction
from cluster_bounds import extreme, singleton_extreme, tail, inputs, expected


def independent(sizes,h,t):
    # Map (number of groups hit, targets drawn) to number of choices.
    states={(0,0):1}
    for size in sorted(sizes,reverse=True):
        if size==1:
            break
        nxt={}
        weights=[comb(size,j) for j in range(min(h,size)+1)]
        for (g,x),v in states.items():
            for j in range(min(h-x,size)+1 if g<t else 1):
                key=(g+int(j>0),x+j)
                nxt[key]=nxt.get(key,0)+v*weights[j]
        states=nxt
    singles=sizes.count(1)
    return Fraction(sum(v*comb(singles,h-x) for (g,x),v in states.items()
                        if g+h-x<=t),comb(sum(sizes),h))


class OccupancyTests(unittest.TestCase):
    def test_panel(self):
        self.assertEqual(inputs(),(822,302,283,117))

    def test_small(self):
        for n in range(5,11):
            for c in range(2,n):
                for cap in range((n+c-1)//c,n-c+2):
                    sizes=extreme(n,c,cap)
                    for t in range(c+1):
                        self.assertEqual(tail(sizes,n//2,t),independent(sizes,n//2,t))

    def test_cap(self):
        for m in (15,16):
            sizes=extreme(822,283,m)
            p=tail(sizes,302,117)
            self.assertEqual(p,independent(sizes,302,117))
            self.assertEqual(p<Fraction(1,20),m==15)

    def test_singletons(self):
        for s in (182,183):
            sizes=singleton_extreme(822,283,s)
            p=tail(sizes,302,117)
            self.assertEqual(p,independent(sizes,302,117))
            self.assertEqual(p<Fraction(1,20),s==182)

    def test_mean(self):
        self.assertEqual(expected([3,2,1],1),1)
        self.assertEqual(expected([3,2,1],6),3)

    def test_feasibility(self):
        with self.assertRaises(ValueError):
            extreme(822,283,2)
