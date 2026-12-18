"""Cross-check all stress envelopes using labeled rows and scikit-learn."""
from itertools import combinations
from math import log, isclose
from sklearn.metrics import mutual_info_score
from compression import stress, GROUPS, models


def check():
    lengths=[5]*15+[8]*4+[9]*4+[15]
    initial=[int(x!=5) for x in lengths]
    states={}
    for k in range(4):
        for indices in combinations(range(24),k):
            y=initial.copy()
            for i in indices:
                y[i]=1-y[i]
            key=tuple(sum(v for a,v in zip(lengths,y) if a==g) for g in GROUPS)
            states[key]=(k,y)
    assert len(states)==30
    results={(k,label):(loss,errors) for k,label,_,_,loss,errors in stress()}
    for partition in models(GROUPS):
        label=' | '.join('+'.join(map(str,b)) for b in partition)
        z=[next(i for i,b in enumerate(partition) if x in b) for x in lengths]
        estimates=[]
        for k,y in states.values():
            def mistakes(labels):
                return sum(min(sum(t==g and v==c for t,v in zip(labels,y)) for c in (0,1))
                           for g in set(labels))
            loss=(mutual_info_score(lengths,y)-mutual_info_score(z,y))/log(2)
            estimates.append((k,loss,mistakes(z)-mistakes(lengths)))
        for budget in range(4):
            ref,err=results[budget,label]
            assert isclose(max(v for k,v,_ in estimates if k<=budget),ref,abs_tol=1e-12)
            assert max(e for k,_,e in estimates if k<=budget)==err
    print('Checked 60 pairs of worst-case values across 450 table/partition combinations.')


if __name__=='__main__':
    check()
