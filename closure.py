"""Closed testing across all six equality hypotheses in CC29."""
from itertools import combinations, product
from math import comb, prod
from fractions import Fraction as F
from partitions import inputs, models, ROOT
import csv


def conditional(block, data):
    counts = [data[i] for i in block]
    k = sum(x for x,n in counts)
    denom = comb(sum(n for x,n in counts),k)
    obs = prod(comb(n,x) for x,n in counts)
    weights = [prod(comb(n,t) for t,(x,n) in zip(row,counts))
               for row in product(*(range(n+1) for x,n in counts)) if sum(row)==k]
    return F(sum(w for w in weights if w<=obs),denom)


def local(model,data):
    blocks = [b for b in model if len(b)>1]
    if len(blocks)==1 and len(blocks[0])==2:
        # Probability ordering for the two-sided conditional test.
        return conditional(blocks[0],data)
    # Bonferroni combines disjoint equality blocks within one intersection.
    return min(F(1),len(blocks)*min(conditional(b,data) for b in blocks))


def closed(data):
    intersections = {p:local(p,data) for p in models(tuple(sorted(data))) if len(p)<len(data)}
    for a,b in combinations(sorted(data),2):
        valid = {p:v for p,v in intersections.items() if any(a in group and b in group for group in p)}
        yield a,b,conditional((a,b),data),max(valid.values())


if __name__=='__main__':
    with (ROOT/'closure.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('group_a group_b raw_two_sided closed_exact closed_decimal'.split())
        for a,b,p,q in closed(inputs()):
            w.writerow([a,b,str(p),str(q),float(q)])
