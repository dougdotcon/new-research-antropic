"""Worst-case information loss with different group weights."""
import csv
from itertools import product
from math import log2
from identification import source, GROUPS, ROOT
from partitions import models


def cases():
    hits,sizes=source()
    for changes in product(*(range(min(3,t)+1) for t in sizes)):
        if sum(changes)<=3:
            yield sum(changes),{g:abs(x-d)/n for g,x,n,d in zip(GROUPS,hits,sizes,changes)}


def weights(alpha):
    if not 0<=alpha<=1:
        raise ValueError('Mixing weight must lie in [0,1].')
    sizes=source()[1]
    return {g:(1-alpha)*n/sum(sizes)+alpha/len(sizes) for g,n in zip(GROUPS,sizes)}


def loss(p,blocks,w):
    value=0
    for b in blocks:
        if len({p[g] for g in b})==1:
            continue
        q=sum(w[g]*p[g] for g in b)/sum(w[g] for g in b)
        for g in b:
            for a,c in ((p[g],q),(1-p[g],1-q)):
                if a:
                    value+=w[g]*a*log2(a/c)
    return value


def profile(alpha):
    w=weights(alpha)
    states=list(cases())
    for blocks in models(GROUPS):
        label=' | '.join('+'.join(map(str,b)) for b in blocks)
        scores=[(k,loss(p,blocks,w)) for k,p in states]
        for budget in range(4):
            yield alpha,budget,len(blocks),label,max(v for k,v in scores if k<=budget)


def winners(alpha):
    rows=list(profile(alpha))
    for k in (1,2,3):
        for groups in (2,3):
            subset=[r for r in rows if r[1:3]==(k,groups)]
            best=min(r[-1] for r in subset)
            labels=sorted(r[3] for r in subset if r[-1]-best<1e-12)
            yield alpha,k,groups,' or '.join(labels),best


if __name__=='__main__':
    with (ROOT/'weighting.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('equal_group_share max_flips blocks minimizers worst_loss_bits'.split())
        for i in range(101):
            w.writerows(winners(i/100))


def chart():
    series=['5 | 8+9+15','5+15 | 8+9','5 | 8+9 | 15']
    colors=['#2955bd','#ae4719','#047564']
    samples=[{r[3]:r[4] for r in profile(i/100) if r[1]==1} for i in range(101)]
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="420" viewBox="0 0 900 420">',
         '<title>Worst information loss with at most one label change</title>',
         '<rect width="900" height="420" fill="#f4f7fc" rx="16"/>']
    def text(x,y,s,size=16,color='#183049'):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,sans-serif" font-size="{size}">{s}</text>')
    text(32,39,'Worst-case information loss with at most one label change',23)
    text(32,69,'Bits per observation · lower is better',16)
    for i in range(5):
        y=345-62*i
        out.append(f'<path d="M82 {y}H630" stroke="#cbd5df"/>')
        text(35,y+5,f'{i/5:.1f}')
    for label,color in zip(series,colors):
        points=' '.join(f'{82+5.48*i:.2f},{345-310*s[label]:.3f}' for i,s in enumerate(samples))
        out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3.5"/>')
        text(650,351-310*samples[-1][label],label,17,color)
    text(82,383,'Equal weight per lineage')
    text(443,383,'Equal weight per group')
    return '\n'.join(out+['</svg>',''])


if __name__=='__main__':
    (ROOT/'weighting.svg').write_text(chart(),encoding='utf8')
