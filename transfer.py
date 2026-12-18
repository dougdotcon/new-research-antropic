"""Transfer the v0.17 coefficients without fitting to external intersections."""
import csv
from statistics import mean
from conjectures import ROOT

MODELS=('forward','reverse','smaller','dice')


def anchor():
    with (ROOT/'overlap_data.csv').open(encoding='utf8') as f:
        ref,cal,*_=csv.DictReader(f)
    return int(ref['detected']),int(cal['detected']),int(cal['shared_with_reference'])


def predict(a,b):
    a0,b0,k0=anchor()
    raw=dict(forward=b*k0/b0,reverse=a*k0/b0,
             smaller=min(a,b)*k0/min(a0,b0),dice=(a+b)*k0/(a0+b0))
    if any(x>min(a,b) for x in raw.values()):
        raise ValueError('Prediction exceeds smaller set. Inspect before scoring.')
    return raw


def evaluate():
    with (ROOT/'transfer_data.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            a,b,k=(int(row[key]) for key in ('a','b','shared'))
            if not 0<k<=min(a,b):
                raise ValueError(row)
            pred=predict(a,b)
            yield dict(study=row['study'],pair=row['first']+'-'+row['second'],
                       observed=k,union=a+b-k,**pred,
                       **{m+'_ae':abs(pred[m]-k) for m in MODELS})


def summary(rows):
    for study in sorted({r['study'] for r in rows}):
        group=[r for r in rows if r['study']==study]
        yield dict(study=study,pairs=len(group),
                   **{m+'_mae':mean(r[m+'_ae'] for r in group) for m in MODELS})


if __name__=='__main__':
    rows=list(evaluate())
    for name,items in [('results',rows),('errors',list(summary(rows)))]:
        with (ROOT/f'transfer_{name}.csv').open('w',newline='',encoding='utf8') as f:
            writer=csv.DictWriter(f,fieldnames=items[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(items)
