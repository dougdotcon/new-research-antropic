"""Conditional sensitivity using only CC152 aggregate counts and context weights."""
from fractions import Fraction as F
from math import comb
import csv
from pathlib import Path

HOT, FLANK = 1787, 83536


def enrichment(h, f):
    if type(h) is not int or type(f) is not int or h < 0 or f <= 0:
        raise ValueError('Need nonnegative hotspot and positive flank counts')
    return F(h*FLANK, f*HOT)


def tail(h, f, ratio):
    enrichment(h, f)
    if type(ratio) is not int or ratio <= 0:
        raise ValueError('Expected a positive integer reference ratio')
    p = F(ratio*HOT, ratio*HOT+FLANK)
    n = h+f
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(h,n+1))


def rows():
    for h in range(6,-1,-1):
        yield (h,8,*(format(float(x),'.10g') for x in
                     (enrichment(h,8),tail(h,8,1),tail(h,8,17))))


if __name__ == '__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(['hotspot_retained','flank_retained','ratio','upper_tail_rr1','upper_tail_rr17'])
        writer.writerows(rows())
