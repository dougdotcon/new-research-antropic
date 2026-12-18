"""Optional independent numerical audit. Run with SciPy 1.17.0."""
from math import isclose
from scipy.stats import fisher_exact, barnard_exact, boschloo_exact
from scipy.special import betaln
from partitions import ROOT, inputs, models, likelihood
from math import log
import csv


def check():
    data = inputs()
    for r in (1,2,5,10):
        for p in models(tuple(sorted(data))):
            value = 0
            for b in p:
                hits = sum(data[i][0] for i in b)
                failures = sum(data[i][1]-data[i][0] for i in b)
                value += betaln(r+hits,r+failures)-betaln(r,r)
            assert isclose(value,log(likelihood(data,p,r)),abs_tol=1e-10)
    with (ROOT/'exact_tests.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            n,m = int(row['n']),int(row['m'])
            table = [[n,0],[0,m]]
            for fn,key in [(fisher_exact,'fisher'),(barnard_exact,'unconditional'),(boschloo_exact,'unconditional')]:
                result = fn(table,alternative='greater')
                assert isclose(result.pvalue,float(row[key]),rel_tol=1e-7), (n,m,fn.__name__,result)
    print('Verified 60 model likelihoods and 180 one-sided test values.')


if __name__ == '__main__':
    check()
