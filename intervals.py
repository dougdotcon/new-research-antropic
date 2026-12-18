"""Simultaneous intervals for four prespecified, unanimous binomial groups."""
import csv
from itertools import combinations
from partitions import ROOT, inputs


def endpoints(x,n,tail):
    if n<=0 or x not in (0,n) or not 0<tail<0.5:
        raise ValueError('Use a unanimous group and a valid tail probability.')
    edge=tail**(1/n)
    return (edge,1.) if x==n else (0.,1-edge)


def contrasts(alpha=0.05):
    data=inputs()
    bounds={group:endpoints(x,n,alpha/(2*len(data))) for group,(x,n) in data.items()}
    for a,b in combinations(sorted(data),2):
        lo,hi=bounds[b]
        low,high=bounds[a]
        yield b,a,lo-high,hi-low


def separation_lower(n,m,tail):
    """Invert the maximal probability of complete separation for a signed gap."""
    if min(n,m)<1 or not 0<tail<1:
        raise ValueError('Invalid sample sizes or tail probability.')
    low,high=-1.,1.
    for _ in range(80):
        d=(low+high)/2
        # a = success probability in first group, b = failure in second.
        # Under the null a+b <= 1+d.
        a=min(1.,max(d,n*(1+d)/(n+m)))
        prob=a**n*(1+d-a)**m
        if prob<tail:
            low=d
        else:
            high=d
    return low


def simultaneous():
    data=inputs()
    tail=.05/(len(data)*(len(data)-1))
    for b,a,lo,hi in contrasts():
        x,n=data[b]
        y,m=data[a]
        lower=separation_lower(n,m,tail) if x==n and y==0 else -1.
        upper=-separation_lower(m,n,tail) if y==m and x==0 else 1.
        yield b,a,lo,hi,lower,upper


if __name__=='__main__':
    with (ROOT/'intervals.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['group','reference','CP_lower','CP_upper','separation_lower','separation_upper'])
        w.writerows(simultaneous())
