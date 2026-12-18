"""Optional independent checks with scikit-learn, SciPy and NumPy."""
from math import isclose, log
import numpy as np
from scipy.stats import binom
from sklearn.metrics import mutual_info_score
from sklearn.metrics.cluster import expected_mutual_information
from information import summary, null_mean, comparisons, scenarios


def check():
    for table in (np.array([[15,0],[0,9]]), np.array([[15,0],[0,4],[0,4],[0,1]])):
        observed=mutual_info_score(None,None,contingency=table)/log(2)
        expected=expected_mutual_information(table,24)/log(2)
        assert isclose(observed,summary()[1],abs_tol=1e-12)
        assert isclose(expected,null_mean(tuple(map(int,table.sum(axis=1))),9),abs_tol=1e-12)
    tables=dict(scenarios())
    count=0
    for name,label,bits,_,_ in comparisons():
        total=0
        for part in label.split(' | '):
            x,n=np.sum([tables[name][int(g)] for g in part.split('+')],axis=0)
            k=np.arange(n+1)
            z=binom.pmf(k,n,k/n).sum()
            total+=np.log2(z)-binom.logpmf([x,n-x],[x,n-x],[x/n,1-x/n]).sum()/log(2)
        assert isclose(total,bits,abs_tol=1e-10), (name,label)
        count+=1
    print(f'Checked four information values and {count} code lengths.')


if __name__=='__main__':
    check()
