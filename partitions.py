"""Enumerate rate-sharing models for the four aggregate groups in Figure 3a."""
from collections import Counter
import csv
from fractions import Fraction as F
from math import prod
from bayes import ROOT, beta


def models(labels):
    if not labels:
        yield ()
        return
    for p in models(labels[:-1]):
        for i in range(len(p)):
            yield p[:i]+(p[i]+labels[-1:],)+p[i+1:]
        yield p+(labels[-1:],)


def inputs():
    with (ROOT/'fonte.csv').open(encoding='utf8') as f:
        data = {int(t['nt']):(int(t['duas_alcas']),int(t['linhagens']))
                for t in csv.DictReader(f)}
    return data


def likelihood(data, model, r):
    def block(ids):
        positives = sum(data[i][0] for i in ids)
        total = sum(data[i][1] for i in ids)
        return beta(r+positives,r+total-positives)/beta(r,r)
    return prod(block(ids) for ids in model)


def weights(data,r,prior):
    scores = {p:likelihood(data,p,r) for p in models(tuple(sorted(data)))}
    sizes = Counter(map(len,scores))
    if prior == 'equal_count':
        scores = {p:v/sizes[len(p)] for p,v in scores.items()}
    elif prior != 'equal_model':
        raise ValueError(prior)
    total = sum(scores.values())
    return {p:v/total for p,v in scores.items()}


def rows():
    data = inputs()
    for scenario,table in [('published',data),('one_per_group',{i:(int(x>0),1) for i,(x,n) in data.items()})]:
        for r in (1,2,5,10):
            for prior in ('equal_model','equal_count'):
                w = weights(table,r,prior)
                for p,v in sorted(w.items(),key=lambda pair:-pair[1]):
                    label = ' | '.join('+'.join(map(str,b)) for b in p)
                    yield scenario,r,prior,label,len(p),str(likelihood(table,p,r)),float(v)


if __name__=='__main__':
    with (ROOT/'partitions.csv').open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('scenario r prior blocks rates relative_likelihood_exact posterior_weight'.split())
        w.writerows(rows())
