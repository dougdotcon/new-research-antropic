"""Finite-table bounds on a hypothetical binary outcome, not functional data."""
from csv import writer
from fractions import Fraction as F
from itertools import product
from partitions import inputs, ROOT

GROUPS = (5,8,9,15)
COMPARISONS = {
    '8_vs_5': ((8,), (5,)),
    'long_vs_5': ((8,9,15), (5,)),
    '8_vs_other_long': ((8,), (9,15))
}


def source():
    counts = inputs()
    if counts != {5:(0,15),8:(4,4),9:(4,4),15:(1,1)}:
        raise ValueError('Expected the four unanimous CC29 groups.')
    return tuple(counts[i][0] for i in GROUPS), tuple(counts[i][1] for i in GROUPS)


def gap(values, totals, comparison):
    def rate(group):
        indices = [GROUPS.index(i) for i in group]
        return F(sum(values[i] for i in indices), sum(totals[i] for i in indices))
    a,b = COMPARISONS[comparison]
    return rate(a)-rate(b)


def rows():
    observed,totals = source()
    states = [(sum(abs(x-y) for x,y in zip(t,observed)),t)
              for t in product(*(range(n+1) for n in totals))]
    for name in COMPARISONS:
        scored = [(gap(t,totals,name),cost,t) for cost,t in states]
        for k in range(sum(totals)+1):
            candidates = [s for s in scored if s[1]<=k]
            lo = min(candidates)
            hi = min(candidates,key=lambda s:(-s[0],s[1],s[2]))
            yield name,k,lo[0],hi[0],*lo[2],*hi[2]


if __name__=='__main__':
    with (ROOT/'identification.csv').open('w', newline='', encoding='utf8') as f:
        w=writer(f,lineterminator='\n')
        w.writerow('contrast max_disagreements lower upper min5 min8 min9 min15 max5 max8 max9 max15'.split())
        w.writerows(rows())
