from itertools import combinations, product
from fractions import Fraction as F
from unittest import TestCase
from closure import closed, local, conditional
from partitions import inputs, weights, models, likelihood
from exact_tests import grid, tails


class TestModels(TestCase):
    def test_model_coverage(self):
        d = inputs()
        self.assertEqual(len(set(models(tuple(d)))),15)
        for r in (1,2,5,10):
            for prior in ('equal_model','equal_count'):
                w = weights(d,r,prior)
                self.assertEqual(sum(w.values()),1)
                self.assertTrue(all(v>0 for v in w.values()))

    def test_likelihood(self):
        d = inputs()
        self.assertEqual(likelihood(d,((5,),(8,9,15)),1),F(1,160))
        self.assertEqual(likelihood(d,((5,),(8,),(9,15)),1),F(1,480))

    def test_tails(self):
        self.assertEqual(tails(1,15),(F(1,16),F(15,16)**15/16))
        self.assertEqual(sum(row[-2] for row in grid()),13)
        self.assertEqual(sum(row[-1] for row in grid()),9)

    def test_closure(self):
        d=inputs()
        pairs=list(combinations(sorted(d),2))
        # Generate the transitive closure of every nonempty subset of pairs.
        ref={pair:F(0) for pair in pairs}
        for bits in product((0,1),repeat=len(pairs)):
            if not any(bits):
                continue
            blocks=[{k} for k in d]
            for pair,bit in zip(pairs,bits):
                if bit:
                    merged=set(pair)
                    for block in blocks[:]:
                        if block.intersection(pair):
                            merged.update(block)
                            blocks.remove(block)
                    blocks.append(merged)
            p=local(tuple(tuple(b) for b in blocks),d)
            for pair,bit in zip(pairs,bits):
                if bit:
                    ref[pair]=max(ref[pair],p)
        self.assertEqual(ref,{(a,b):q for a,b,p,q in closed(d)})
        self.assertEqual(ref[5,8],F(1,1938))
        self.assertEqual(ref[5,15],F(1,8))
        self.assertEqual(conditional((8,9,15),d),1)
