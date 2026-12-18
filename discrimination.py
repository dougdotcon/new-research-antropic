"""Conditional predictions for paired binary calls. No sequence inputs."""
import csv
from math import fsum
from conjectures import ROOT, read, mixture
from overlap import continuous


def odds(p,q,j):
    if not max(0,p+q-1)<j<min(p,q):
        raise ValueError('All four cell probabilities must be positive')
    return j*(1-p-q+j)/((p-j)*(q-j))


def distribution(n,a,b,w):
    """Fisher noncentral hypergeometric law, evaluated by adjacent ratios."""
    lo,hi=max(0,a+b-n),min(a,b)
    if w<=0 or not (0<=a<=n and 0<=b<=n):
        raise ValueError('Invalid margins or odds')
    from math import log, exp
    logs=[0.]
    for x in range(lo,hi):
        logs.append(logs[-1]+log(w)+log((a-x)*(b-x)/((x+1)*(n-a-b+x+1))))
    peak=max(logs)
    weights=[exp(v-peak) for v in logs]
    total=fsum(weights)
    return {x:v/total for x,v in enumerate(weights,lo)}


def quantile(d,p):
    total=0
    for x,v in d.items():
        total+=v
        if total>=p:
            return x
    return max(d)


def scenarios():
    d=read()
    n,b=d['CC1.targets'],d['CC1.external_hits']
    q=b/n
    for a in range(n+1):
        if not (2*d['CC1.primary_pct']-1)*n<=200*a<(2*d['CC1.primary_pct']+1)*n:
            continue
        p=a/n
        for label in ('min','max'):
            depth=d['CC1.external_'+label+'_million']
            r=depth/d['CC1.primary_million']
            f,_=mixture(p,q,r)
            _,_,j=continuous(p,q,r)
            laws={}
            for name,w in [('independent',1.),('two_class',odds(p,q,p*q/f)),
                           ('continuous',odds(p,q,j))]:
                laws[name]=distribution(n,a,b,w)
            shared=fsum(min(v,laws['continuous'][x]) for x,v in laws['two_class'].items())
            for name,law in laws.items():
                yield dict(primary=a,external=b,depth_millions=depth,model=name,
                           mean=fsum(x*v for x,v in law.items()),
                           lower=quantile(law,.025),upper=quantile(law,.975),
                           equal_prior_error=shared/2 if name!='independent' else '')


def controls():
    with (ROOT/'wider_counts.csv').open(encoding='utf8') as f:
        a,b=csv.DictReader(f)
    x,n=int(a['hits']),int(a['total'])
    y,m=int(b['hits']),int(b['total'])
    return dict(target_rate=x/n,control_rate=y/m,ratio=(x*m)/(y*n),
                gap_pp=100*(x/n-y/m),additional_control_hits_for_parity=(x*m+n-1)//n-y)


if __name__=='__main__':
    for name,rows in [('paired_predictions',list(scenarios())),('wider_results',[controls()])]:
        with (ROOT/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
