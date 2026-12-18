"""Exhaustive deterministic summaries of the published four-category table."""
import csv
from fractions import Fraction
from itertools import product
from identification import source
from information import scenarios, entropy, models, ROOT, GROUPS


def score(table,partition):
    counts=[(sum(table[g][0] for g in b),sum(table[g][1] for g in b))
            for b in partition]
    total=sum(n for x,n in counts)
    positive=sum(x for x,n in counts)
    hy=entropy((positive,total-positive))
    conditional=sum(n*entropy((x,n-x)) for x,n in counts)/total
    baseline=sum(n*entropy((x,n-x)) for x,n in table.values())/total
    errors=sum(min(x,n-x) for x,n in counts)
    best=sum(min(x,n-x) for x,n in table.values())
    sufficient=all(len({Fraction(*table[g]) for g in b})==1 for b in partition)
    return entropy([n for x,n in counts]),hy-conditional,conditional-baseline,errors-best,sufficient


def rows():
    for name,data in scenarios():
        if name.startswith('drop'):
            continue
        for partition in models(GROUPS):
            label=' | '.join('+'.join(map(str,b)) for b in partition)
            yield name,label,len(partition),*score(data,partition)


def frontier():
    data=list(rows())
    for label in sorted({r[1] for r in data}):
        subset=[r for r in data if r[1]==label]
        worst=max(subset,key=lambda r:r[5])
        first=subset[0]
        yield label,first[2],first[3],first[5],worst[5],worst[0],max(r[6] for r in subset)


def stress():
    x,n=source()
    states=[]
    for changes in product(*(range(min(3,t)+1) for t in n)):
        if sum(changes)<=3:
            counts=[a-b if a else b for a,b in zip(x,changes)]
            states.append((sum(changes),dict(zip(GROUPS,zip(counts,n)))))
    for part in models(GROUPS):
        label=' | '.join('+'.join(map(str,b)) for b in part)
        scored=[(cost,*score(table,part)[2:4]) for cost,table in states]
        for k in range(4):
            subset=[r for r in scored if r[0]<=k]
            yield k,label,len(part),len(subset),max(r[1] for r in subset),max(r[2] for r in subset)


if __name__=='__main__':
    for filename,headers,records in [
        ('stress.csv','max_flips summary groups states worst_loss max_excess_errors',stress()),
        ('compression.csv','scenario summary groups entropy_bits retained_bits loss_bits excess_errors sufficient',rows()),
        ('worst_case.csv','summary groups entropy_bits baseline_loss worst_loss witness max_excess_errors',frontier())]:
        with (ROOT/filename).open('w',newline='',encoding='utf8') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(headers.split())
            w.writerows(records)
