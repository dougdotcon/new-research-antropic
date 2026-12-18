"""Enumerate all tables under a common-rate null conditional on total positives."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import csv
from closure import closed
from partitions import ROOT, inputs


def calibration():
    sizes={g:n for g,(x,n) in inputs().items()}
    totals=defaultdict(int)
    rejected=defaultdict(int)
    raw=defaultdict(int)
    for xs in product(*(range(n+1) for n in sizes.values())):
        table=dict(zip(sizes,zip(xs,sizes.values())))
        weight=prod(comb(n,x) for x,n in table.values())
        k=sum(xs)
        totals[k]+=weight
        tests=list(closed(table))
        if min(t[2] for t in tests)<=F(1,20):
            raw[k]+=weight
        if min(t[3] for t in tests)<=F(1,20):
            rejected[k]+=weight
    for k,total in sorted(totals.items()):
        assert total==comb(sum(sizes.values()),k)
        yield k,total,raw[k],rejected[k],raw[k]/total,rejected[k]/total


if __name__=='__main__':
    with (ROOT/'calibration.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('positives assignments raw_rejections closed_rejections raw_rate closed_rate'.split())
        w.writerows(calibration())
