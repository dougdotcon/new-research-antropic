"""Sensitivity of the CC233 point-estimate gap under equal participant weights."""
import csv
from fractions import Fraction as F
from pathlib import Path
from sleep_overlap import bounds

A, B = F('0.59'), F('0.011')


def variation(a, b, shared):
    if not all(type(x) is int for x in (a, b, shared)) or min(a, b) <= 0 or not 0 <= shared <= min(a, b):
        raise ValueError('Invalid group sizes or overlap')
    return 1 - F(shared, max(a, b))


def rows():
    low, high = bounds(16, 15, 12)
    gap = A - B
    for k in range(low, high + 1):
        tv = variation(15, 12, k)
        yield k, 15-k, tv, gap, gap/tv, B+gap/tv, max(0, gap-tv), gap/(1-B)


if __name__ == '__main__':
    with Path(__file__).with_suffix('.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow('shared a_only tv gap min_span witness_a_only_mean unit_span_shortfall unequal_weight_example_a_only_mass'.split())
        for k, n, *metrics in rows():
            out.writerow([k, n, *(format(float(x), '.9f') for x in metrics)])
