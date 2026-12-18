"""Count-only sensitivity for CC233. No individual scores are reconstructed."""
from fractions import Fraction
from math import comb
from pathlib import Path
import csv

COUNTS = [('shape_report_epoch', 6), ('shape_report_runs', 8),
          ('adjusted_epoch', 7), ('adjusted_residual_runs_post_hoc', 8)]


def upper_tail(k, n):
    if type(n) is not int or type(k) is not int or not (0 <= k <= n and n > 0):
        raise ValueError('Expected integer counts with 0 <= k <= n and n > 0')
    return Fraction(sum(comb(n, x) for x in range(k, n+1)), 2**n)


def rows():
    for label, k in COUNTS:
        yield label, k, 10, float(upper_tail(k, 10)), float(upper_tail(k-1, 10))


if __name__ == '__main__':
    with Path(__file__).with_suffix('.csv').open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['analysis','positive','people','one_sided_tail','one_fewer_positive_tail'])
        writer.writerows(rows())
