"""Only for complete separation and a one-sided comparison."""
from fractions import Fraction as F
from math import comb
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tails(n,m):
    if min(n,m)<1:
        raise ValueError("Both groups must be nonempty.")
    return F(1,comb(n+m,n)), F(n,n+m)**n * F(m,n+m)**m


def grid():
    for n in range(1,5):
        for m in range(1,16):
            f,u = tails(n,m)
            yield n,m,float(f),float(u),int(u<=F(1,20)<f),int(3*u<=F(1,20)<3*f)


if __name__ == '__main__':
    with (ROOT/'exact_tests.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('n m fisher unconditional disagree_raw disagree_bonf3'.split())
        w.writerows(grid())
