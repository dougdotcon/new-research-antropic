"""Exact conditional family error over all nonempty equality patterns."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod
from partitions import models, inputs, ROOT
from closure import closed


def strata():
    sizes={k:n for k,(x,n) in sorted(inputs().items())}
    patterns={p:{pair for block in p for pair in combinations(block,2)}
              for p in models(tuple(sizes)) if len(p)<len(sizes)}
    cells=defaultdict(lambda:[0,0,0])
    for row in product(*(range(n+1) for n in sizes.values())):
        t=dict(zip(sizes,zip(row,sizes.values())))
        w=prod(comb(n,x) for x,n in t.values())
        tests=list(closed(t))
        raw={(a,b) for a,b,u,v in tests if 20*u<=1}
        adj={(a,b) for a,b,u,v in tests if 20*v<=1}
        for p,true in patterns.items():
            totals=tuple(sum(t[i][0] for i in b) for b in p)
            counts=cells[p,totals]
            counts[0]+=w
            counts[1]+=w*bool(raw & true)
            counts[2]+=w*bool(adj & true)
    for (p,totals),(n,u,v) in cells.items():
        expected=prod(comb(sum(sizes[i] for i in b),x) for b,x in zip(p,totals))
        if expected!=n:
            raise ArithmeticError('Incorrect stratum weight')
        yield p,totals,n,u,v


def summary(records):
    for p in sorted({r[0] for r in records}):
        group=[r for r in records if r[0]==p]
        _,k,n,u,v=max(group,key=lambda r:F(r[4],r[2]))
        yield (' | '.join('+'.join(map(str,b)) for b in p),len(group),
               float(max(F(r[3],r[2]) for r in group)),float(F(v,n)),
               ' | '.join(map(str,k)),v,n)


def attainable():
    sizes={k:n for k,(x,n) in sorted(inputs().items())}
    results=defaultdict(list)
    for xs in product(*(range(n+1) for n in sizes.values())):
        table=dict(zip(sizes,zip(xs,sizes.values())))
        for a,b,u,v in closed(table):
            results[a,b].append((u,v))
    for pair,entries in sorted(results.items()):
        yield *pair,min(u for u,v in entries),min(v for u,v in entries),sum(20*v<=1 for u,v in entries)


if __name__=='__main__':
    with (ROOT/'attainable.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('group_a group_b raw_min closed_min tables_rejecting'.split())
        writer.writerows(attainable())
    with (ROOT/'partial_nulls.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('equal_rate_blocks strata raw_max closed_max witness_totals false_rejections assignments'.split())
        writer.writerows(summary(list(strata())))
