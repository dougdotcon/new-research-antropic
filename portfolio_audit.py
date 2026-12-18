"""Aggregate-count review. Scores are editorial judgments."""
import csv
from fractions import Fraction as F
from math import ceil
from sensibilidade import fisher
from route_priority import ROOT, DIMENSIONS, score, variants


def read(name):
    with (ROOT/name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def portfolio():
    rows=read('portfolio.csv')
    ratings={r['cc']:tuple(int(r[k]) for k in DIMENSIONS) for r in rows}
    for cc,v in sorted(ratings.items(),key=lambda pair:score(pair[1]),reverse=True):
        scores=[score(v,w) for w in variants()]
        wins=sum(all(score(v,w)>score(z,w) for k,z in ratings.items() if k!=cc)
                 for w in variants())
        yield dict(cc=cc,score=float(score(v)),low=float(min(scores)),
                   high=float(max(scores)),sole_first= wins,
                   url='https://conjectures.claude.com/genome-gazing/'+cc)


def sensitivity():
    inside,outside=read('origin_counts.csv')
    n,m=[int(r['sites']) for r in (inside,outside)]
    a,b=[int(r['maternal']) for r in (inside,outside)]
    y=int(outside['paternal_min'])
    for p in range(int(inside['paternal_min']),int(inside['paternal_max'])+1):
        for x in range(n-a-p+1):
            # Minimum outside maternal assignments to match or exceed the inside fraction.
            needed=ceil(F((a+x)*m,n))-b
            yield dict(inside_paternal=p,inside_unknown_as_maternal=x,
                       inside_share=float(F(a+x,n)),outside_needed=needed,
                       outside_unknown=m-b-y,possible=int(needed<=m-b-y))


def summary():
    inside,outside=read('origin_counts.csv')
    n,m=[int(r['sites']) for r in (inside,outside)]
    a,b=[int(r['maternal']) for r in (inside,outside)]
    p,y=[int(r['paternal_max']) for r in (inside,outside)]
    pmin=int(inside['paternal_min'])
    lower=F(a,n)
    upper=F(m-y,m)
    need=ceil(lower*m)-b
    return dict(inside_min=lower,inside_max=F(n-pmin,n),
                outside_min=F(b,m),outside_max=upper,
                min_gap=lower-upper,max_gap=F(n-pmin,n)-F(b,m),
                inside_traced_min=F(a,a+p),outside_traced=F(b,b+y),
                odds_ratio_min=F(a*y,p*b),fisher_two_sided=fisher(a+p,a,b+y,b)[1],
                outside_needed=need,share_needed=F(need,m-b-y),
                inside_needed_to_guarantee=int(upper*n)+1-a,
                reassignments_to_tie=a-n//2)


def save(name,rows):
    rows=list(rows)
    with (ROOT/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__=='__main__':
    save('origin_summary.csv',[dict(measure=k,value=float(v)) for k,v in summary().items()])
    save('portfolio_scores.csv',portfolio())
    save('origin_sensitivity.csv',sensitivity())
