"""Secondary analysis of Sakai et al., Table 1, and a CC1 model sensitivity check."""
import csv
from math import exp, log1p
from statistics import mean
from conjectures import ROOT, read, mixture


def pilot():
    with (ROOT/'overlap_data.csv').open(encoding='utf8') as f:
        ref,anchor,*others=csv.DictReader(f)
    a=int(ref['detected'])
    n=int(ref['annotated'])
    b0=int(anchor['detected'])
    k0=int(anchor['shared_with_reference'])
    for row in [anchor,*others]:
        b=int(row['detected'])
        k=int(row['shared_with_reference'])
        if int(row['annotated']) != n or not max(0,a+b-n)<=k<=min(a,b):
            raise ValueError(row)
        yield dict(sample=row['sample'],shared=k,reference_pct=100*k/a,
                   smaller_pct=100*k/min(a,b),random=a*b/n,
                   stable=b*k0/b0,smaller_baseline=min(a,b)*k0/min(a,b0),
                   effective_pool=a*b/k,union=a+b-k)


def miss(shape,scale,t):
    """P(count below two) for gamma-mixed Poisson rates at relative depth t."""
    x=t*scale
    return exp(-shape*log1p(x))*(1+shape*x/(1+x))


def continuous(p,h,r):
    """Fit two marginals by nested bisection. Return expected joint probability."""
    def scale_for(shape):
        lo,hi=0.,1.
        while miss(shape,hi,1)>1-p:
            hi*=2
        for _ in range(80):
            mid=(lo+hi)/2
            if miss(shape,mid,1)>1-p:
                lo=mid
            else:
                hi=mid
        return hi
    lo,hi=.1,1000.
    if not (1-miss(hi,scale_for(hi),r)<h<1-miss(lo,scale_for(lo),r)):
        raise ValueError('Marginals outside shape bracket')
    for _ in range(70):
        k=(lo+hi)/2
        s=scale_for(k)
        if 1-miss(k,s,r)>h:
            lo=k
        else:
            hi=k
    # Both counts below two given the same latent rate L have probability
    # exp(-(1+r)L)*(1+L)*(1+rL). Integrate over the gamma density.
    u=1+(1+r)*s
    both_miss=miss(k,s,1+r)+r*k*(k+1)*(s/u)**2*u**(-k)
    return k,s,p+h-1+both_miss


def cc1():
    d=read()
    n=d['CC1.targets']
    h=d['CC1.external_hits']/n
    p=d['CC1.primary_pct']/100
    for side in ('min','max'):
        m=d['CC1.external_'+side+'_million']
        r=m/d['CC1.primary_million']
        k,s,j=continuous(p,h,r)
        f,_=mixture(p,h,r)
        yield dict(depth_million=m,shape=k,scale=s,continuous=n*j,
                   two_class=n*p*h/f,exchangeable=n*p*h)


def errors(rows):
    return {key:mean(abs(row[key]-row['shared']) for row in rows[1:])
            for key in ('random','stable','smaller_baseline')}


def rotate(rows):
    for anchor in rows:
        others=[row for row in rows if row is not anchor]
        out=dict(calibration=anchor['sample'])
        for key in ('stable','smaller_baseline'):
            out[key]=mean(abs(row[key]*anchor['shared']/anchor[key]-row['shared'])
                          for row in others)
        yield out


if __name__=='__main__':
    for name,rows in [('overlap',list(pilot())),('cc1_rates',list(cc1())),
                      ('anchor',list(rotate(list(pilot()))))]:
        with (ROOT/(name+'_results.csv')).open('w',newline='',encoding='utf8') as f:
            w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
        if name=='overlap':
            print(errors(rows))
