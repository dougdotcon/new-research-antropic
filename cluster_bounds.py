"""Worst-case cluster occupancy under uniform draws without replacement."""
import csv
from math import comb as binomial
from functools import lru_cache

comb=lru_cache(maxsize=120000)(binomial)
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def inputs():
    with (ROOT/'cluster_data.csv').open(encoding='utf8') as f:
        row=next(csv.DictReader(f))
    return tuple(int(row[k]) for k in ('targets','hits','clusters','represented'))


def extreme(n,c,cap):
    if not 1 <= c <= n <= cap*c or cap<2:
        raise ValueError('Infeasible partition')
    full,extra=divmod(n-c,cap-1)
    return [cap]*full+([extra+1] if extra else [])+[1]*(c-full-int(extra>0))


def expected(sizes,h):
    n=sum(sizes)
    return sum(Fraction(sizes.count(s))*(1-Fraction(comb(n-s,h),comb(n,h)))
               for s in set(sizes))


def tail(sizes,h,t):
    """Count subsets by occupied nonsingletons, then sum over singletons."""
    singles=sizes.count(1)
    large=[s for s in sizes if s>1]
    n=sum(sizes)
    if not large:
        return Fraction(h<=t)
    m=large[0]
    copies=large.count(m)
    rest=large[copies:]
    if len(rest)>1:
        raise ValueError('Expected a capped extreme partition')
    r=sum(rest)
    # Choose j occupied full groups. Inclusion-exclusion forces all j
    # to be represented. A residual group may be empty or represented.
    count=0
    for i in range(min(singles,t,h)+1):
        k=h-i
        for j in range(max(0,(k-r+m-1)//m),min(copies,t-i,k)+1):
            optional=r if i+j<t else 0
            ways=sum((-1)**a*comb(j,a)*comb((j-a)*m+optional,k)
                     for a in range(j+1) if (j-a)*m+optional>=k)
            count+=comb(singles,i)*comb(copies,j)*ways
    return Fraction(count,comb(n,h))


def scenario(n,h,c,t,cap):
    sizes=extreme(n,c,cap)
    return dict(cap=cap,singletons=sizes.count(1),minimum_mean=float(expected(sizes,h)),
                maximum_tail=float(tail(sizes,h,t)))


def crossing(n,h,c,t):
    lo,hi=(n+c-1)//c,n-c+1
    if tail(extreme(n,c,hi),h,t)<Fraction(1,20):
        return None
    while lo<hi:
        mid=(lo+hi)//2
        if tail(extreme(n,c,mid),h,t)>=Fraction(1,20):
            hi=mid
        else:
            lo=mid+1
    return lo


def results():
    n,h,c,t=inputs()
    b=crossing(n,h,c,t)
    for cap in sorted({3,4,5,8,10,15,20,25,30,40,50,100,n-c+1,b-1,b}):
        yield scenario(n,h,c,t,cap)


def singleton_extreme(n,c,s):
    if not 0<=s<c or n<2*c-s:
        raise ValueError('Impossible singleton count')
    return [2]*(c-s-1)+[n-s-2*(c-s-1)]+[1]*s


def singleton_results():
    n,h,c,t=inputs()
    lo,hi=max(0,2*c-n),c-1
    while lo<hi:
        mid=(lo+hi)//2
        if tail(singleton_extreme(n,c,mid),h,t)>=Fraction(1,20):
            hi=mid
        else:
            lo=mid+1
    for s in [lo-1,lo]:
        sizes=singleton_extreme(n,c,s)
        yield dict(singletons=s,largest=max(sizes),maximum_tail=float(tail(sizes,h,t)))


if __name__=='__main__':
    sr=list(singleton_results())
    with (ROOT/'singleton_results.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=sr[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(sr)
    rows=list(results())
    with (ROOT/'cluster_results.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
