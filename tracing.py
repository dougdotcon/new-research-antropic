"""Sharp selection bounds from CC152 aggregate counts. Standard library only."""
from csv import DictReader, writer
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def counts():
    with (ROOT/'origin_counts.csv').open() as stream:
        return {row.pop('region'): tuple(map(int, row.values())) for row in DictReader(stream)}


def tracing_ratio(n, m, p, total_m):
    return F(m * (n - total_m), p * total_m)


def frontier(p, errors=0):
    data = counts()
    n, m, lo, hi = data['inside']
    k, a, b, _ = data['outside']
    if not lo <= p <= hi or not 0 <= errors < m:
        raise ValueError('Invalid call counts')
    m, p = m-errors, p+errors
    rows = []
    for i in range(m, n-p+1):
        ri = tracing_ratio(n,m,p,i)
        for j in range(max(a, (k*i+n-1)//n), k-b+1):
            ro = tracing_ratio(k,a,b,j)
            rows.append((max(ri,1/ri,ro,1/ro),ri/ro,i,j,ri,ro))
    return min(rows),min(row[1] for row in rows),len(rows)


def children(sites, maternal, distinct):
    if not 0 < distinct <= sites or not 0 < maternal <= sites:
        raise ValueError('Invalid child counts')
    return max(1, distinct-(sites-maternal)), min(distinct,maternal)


if __name__ == '__main__':
    with (ROOT/'tracing.csv').open('w',newline='') as stream:
        out = writer(stream,lineterminator='\n')
        out.writerow('paternal_reported maternal_reclassified min_max_fold inside_m outside_m inside_ratio outside_ratio min_interaction reversal_or_tie_tables'.split())
        for e in (0,1,2,5):
            for p in range(1,5):
                (cap,_,i,j,ri,ro),interaction,size = frontier(p,e)
                out.writerow([p,e,cap,i,j,ri,ro,interaction,size])
