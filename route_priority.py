"""Transparent prioritization of literature audits using published summaries."""
import csv
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DIMENSIONS=('quality','discrimination','external','completeness','feasibility')
WEIGHTS=(25,25,20,15,15)


def ratings():
    with (ROOT/'route_ratings.csv').open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    result={row['route']:tuple(int(row[d]) for d in DIMENSIONS) for row in rows}
    if any(not 0<=v<=4 for values in result.values() for v in values):
        raise ValueError('Ratings must be between 0 and 4')
    return result


def score(values, weights=WEIGHTS):
    if len(values)!=len(weights) or sum(weights)!=100 or min(weights)<0:
        raise ValueError('Weights must sum to 100')
    if any(not 0<=v<=4 for v in values):
        raise ValueError('Ratings must be between 0 and 4')
    return sum(F(v*w,4) for v,w in zip(values,weights))


def variants():
    yield WEIGHTS
    for i in range(len(WEIGHTS)):
        for j in range(len(WEIGHTS)):
            if i!=j:
                w=list(WEIGHTS)
                w[i]-=5
                w[j]+=5
                yield tuple(w)


def priorities():
    data=ratings()
    for route,values in sorted(data.items(),key=lambda pair:score(pair[1]),reverse=True):
        scores=[score(values,w) for w in variants()]
        yield dict(route=route,score=float(score(values)),
                   min_score=float(min(scores)),max_score=float(max(scores)))


def cc273():
    # Counts transcribed from the source. The two denominators measure different units.
    threshold=F(1,4)
    n,x=78,14
    required=(threshold*n).__ceil__()
    add=0
    while F(x+add,n+add)<threshold:
        add+=1
    mu=F(7,10)
    return dict(outside_fraction=F(x,n),outside_shortfall=threshold-F(x,n),
                reclassifications=required-x,additional_positive_losses=add,
                external_lineage_fraction=F(4,13),
                markov_upper=mu/4,markov_lower=F(0))


if __name__=='__main__':
    rows=list(priorities())
    with (ROOT/'route_scores.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    with (ROOT/'cc273_audit.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(('measure','exact','decimal'))
        writer.writerows((k,str(v),float(v)) for k,v in cc273().items())
