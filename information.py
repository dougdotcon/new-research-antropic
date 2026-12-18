"""Empirical information and normalized maximum likelihood for fixed group labels."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, log2, prod
from itertools import product
import csv
from identification import source, GROUPS
from partitions import models, ROOT


def entropy(counts):
    n = sum(counts)
    return sum(-x/n*log2(x/n) for x in counts if x)


def mle(x,n):
    return F(x,n)**x * F(n-x,n)**(n-x)


@lru_cache(None)
def normalizer(n):
    return sum(comb(n,x)*mle(x,n) for x in range(n+1))


def nml(table,model):
    def block(b):
        x = sum(table[i][0] for i in b)
        n = sum(table[i][1] for i in b)
        return mle(x,n)/normalizer(n)
    return prod(block(b) for b in model)


def summary():
    hits,sizes=source()
    misses=tuple(n-x for n,x in zip(sizes,hits))
    N=sum(sizes)
    hy=entropy([sum(hits),sum(misses)])
    hx=entropy(sizes)
    residual=sum(sum(v)*entropy(v) for v in (hits,misses))/N
    return hx,hy,residual,(max(hits)+max(misses))/N


def null_mean(sizes,k):
    # Random assignment of k positive labels with fixed group totals.
    N=sum(sizes)
    expected=0
    for counts in product(*(range(n+1) for n in sizes)):
        if sum(counts)!=k:
            continue
        w=prod(comb(n,x) for x,n in zip(counts,sizes))/comb(N,k)
        expected+=w*sum(n*entropy((x,n-x))/N for x,n in zip(counts,sizes))
    return entropy((k,N-k))-expected


def scenarios():
    hits,sizes=source()
    original=dict(zip(GROUPS,zip(hits,sizes)))
    yield 'observed',original
    for label,(x,n) in original.items():
        flipped=original.copy()
        flipped[label]=(x+1 if x==0 else x-1,n)
        yield f'flip_{label}',flipped
        dropped=original.copy()
        if n==1:
            del dropped[label]
        else:
            dropped[label]=(max(0,x-1),n-1)
        yield f'drop_one_{label}',dropped


def comparisons():
    for name,data in scenarios():
        scores={m:nml(data,m) for m in models(tuple(data))}
        best=max(scores.values())
        for m,v in sorted(scores.items(),key=lambda item:-item[1]):
            label=' | '.join('+'.join(map(str,b)) for b in m)
            yield (name,
                   label,-log2(v),log2(best/v),str(v))


if __name__=='__main__':
    with (ROOT/'description.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('scenario model data_bits extra_bits exact_nml'.split())
        w.writerows(comparisons())
    hx,hy,hxy,accuracy=summary()
    with (ROOT/'information.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['metric','value'])
        w.writerows([('length_entropy_bits',hx),('feature_entropy_bits',hy),
                     ('length_given_feature_bits',hxy),('length_accuracy',accuracy),
                     ('MI_four_groups_bits',hx-hxy),('MI_two_groups_bits',hy),
                     ('permutation_mean_four_bits',null_mean(source()[1],9)),
                     ('permutation_mean_two_bits',null_mean((15,9),9))])
