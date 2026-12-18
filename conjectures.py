"""Exploratory checks on published aggregate counts only."""
import csv
from math import exp
from empirical import lower_tail, ROOT


def read():
    with (ROOT/'conjecture_data.csv').open(encoding='utf8') as f:
        return {r['case']+'.'+r['measure']:int(r['value']) for r in csv.DictReader(f)}


def detection(mu):
    return 1-(1+mu)*exp(-mu)


def invert(p):
    if not 0<p<1:
        raise ValueError(p)
    lo,hi=0.,80.
    for _ in range(90):
        mid=(lo+hi)/2
        if detection(mid)<p:
            lo=mid
        else:
            hi=mid
    return hi


def mixture(primary, external, ratio):
    """Fit a shared detectable fraction and a zero-rate remainder."""
    lo,hi=invert(primary),80.
    if not detection(ratio*lo) <= external < primary:
        raise ValueError("Incompatible marginal rates")
    for _ in range(90):
        mid=(lo+hi)/2
        if primary*detection(ratio*mid)/detection(mid)<external:
            lo=mid
        else:
            hi=mid
    return primary/detection(hi),hi


def results():
    d=read()
    n=d['CC1.targets']
    h=d['CC1.external_hits']
    pct=d['CC1.primary_pct']
    possible=[i for i in range(n+1) if (2*pct-1)*n<=200*i<(2*pct+1)*n]
    yield 'CC1','primary_count_min',min(possible)
    yield 'CC1','primary_count_max',max(possible)
    yield 'CC1','overlap_min',max(0,min(possible)+h-n)
    yield 'CC1','overlap_max',min(h,max(possible))
    yield 'CC1','external_observed_fraction',h/n
    for side,hit in [('min',min(possible)),('max',max(possible))]:
        mu=invert(hit/n)
        ratio=d['CC1.external_'+side+'_million']/d['CC1.primary_million']
        yield 'CC1','homogeneous_expected_'+side,n*detection(mu*ratio)
        yield 'CC1','equivalent_depth_'+('max' if side=='min' else 'min'),d['CC1.primary_million']*invert(h/n)/mu
        f,rate=mixture(pct/100,h/n,ratio)
        yield 'CC1','detectable_fraction_at_'+side+'_depth',f
        yield 'CC1','expected_overlap_at_'+side+'_depth',h*detection(rate)
    yield 'CC1','expected_overlap_exchangeable',h*pct/100
    species=['epistylis','vorticella','campanella']
    for omit in species:
        obs,expected=[sum(d['CC1.'+s+'_'+label] for s in species if s!=omit)
                      for label in ('obs','exp')]
        yield 'CC1','ratio_without_'+omit,obs/expected
    for name in ['zebra','cat','frilled']:
        a,b=d['CC22.'+name+'_family'],d['CC22.'+name+'_classical']
        yield 'CC22',name+'_share',a/(a+b)
        yield 'CC22',name+'_extra_TPM_for_tie',a-b
    x,n=d['CC273.external_num'],d['CC273.external_den']
    yield 'CC273','discovery_gap_pp',d['CC273.discovery']-d['CC273.control_discovery']
    for delta in (-1,0,1):
        yield 'CC273',f'external_gap_pp_delta_{delta}',100*(x+delta)/n-d['CC273.control_external']
    N,K,n,x=[d['Euplotes.'+k] for k in ['catalog','subclass_catalog','detected','subclass_detected']]
    yield 'Euplotes','expected_subclass',n*K/N
    yield 'Euplotes','subclass_difference_pp',100*(x/n-K/N)
    yield 'Euplotes','upper_tail_uniform_draw',float(1-lower_tail(N,K,n,x-1))


if __name__=='__main__':
    with (ROOT/'conjecture_results.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['case','measure','value'])
        w.writerows(results())
