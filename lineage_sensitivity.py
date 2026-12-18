"""Illustrative count-distribution sensitivity. No lineage-level data are inferred."""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def binomial_tail(n, p, cutoff):
    if n < 0 or not 0 <= p <= 1 or not 0 <= cutoff <= n:
        raise ValueError("Invalid binomial parameters")
    return sum(F(comb(n, k)) * p**k * (1-p)**(n-k)
               for k in range(cutoff, n+1))


def beta_binomial_tail(n, p, rho, cutoff):
    if rho == 0:
        return binomial_tail(n, p, cutoff)
    if n < 0 or not 0 < p < 1 or not 0 < rho < 1 or not 0 <= cutoff <= n:
        raise ValueError("Invalid beta-binomial parameters")
    a, b = p*(1-rho)/rho, (1-p)*(1-rho)/rho
    probs = [F(0)]*(n+1)
    probs[0] = F(1)
    for i in range(n):
        updated = [F(0)]*(n+1)
        for k in range(i+1):
            updated[k+1] += probs[k]*(a+k)/(a+b+i)
            updated[k] += probs[k]*(b+i-k)/(a+b+i)
        probs = updated
    return sum(probs[cutoff:])


def moment_extremes(n, mean, pair_rho, cutoff):
    """Sharp bounds from the first two moments of an exchangeable binary count.

    Every extreme point of the finite moment polytope has at most three
    support points. Enumerate all triples using exact rational arithmetic.
    """
    if n < 2 or not 0 < mean < n or not 0 <= cutoff <= n:
        raise ValueError("Invalid count parameters")
    p = mean/n
    second = mean + n*(n-1)*(p*p + pair_rho*p*(1-p))
    bounds = []
    for support in combinations(range(n+1), 3):
        weights = []
        for a in support:
            b, c = (v for v in support if v != a)
            weights.append((second - (b+c)*mean + b*c)/((a-b)*(a-c)))
        if min(weights) < 0:
            continue
        assert sum(weights) == 1
        assert sum(a*w for a,w in zip(support,weights)) == mean
        assert sum(a*a*w for a,w in zip(support,weights)) == second
        tail = sum(w for a,w in zip(support,weights) if a >= cutoff)
        bounds.append((tail,support,tuple(weights)))
    if not bounds:
        raise ValueError("Infeasible moments")
    return min(bounds), max(bounds)


def scenarios():
    n, mean, cutoff = 13, F(7,10), 4
    for rho in map(F, ('0','0.01','0.02','0.05','0.10','0.20','0.40','0.80')):
        lo, hi = moment_extremes(n, mean, rho, cutoff)
        yield dict(rho=float(rho), min_tail=float(lo[0]),
                   beta_binomial_tail=float(beta_binomial_tail(n,mean/n,rho,cutoff)),
                   max_tail=float(hi[0]))


if __name__ == '__main__':
    rows = list(scenarios())
    with (ROOT/'lineage_sensitivity.csv').open('w', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
