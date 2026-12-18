"""Conditional exclusion bounds from aggregate counts, CC29 Figure 3a."""
import csv
from pathlib import Path
from sensibilidade import fisher
from multiplicidade import bonf

ROOT = Path(__file__).resolve().parent


def scenarios():
    with (ROOT/'fonte.csv').open(encoding='utf8') as f:
        groups = {int(row['nt']): (int(row['linhagens']),int(row['duas_alcas']))
                  for row in csv.DictReader(f)}
    if groups != {5:(15,0),8:(4,4),9:(4,4),15:(1,1)}:
        raise ValueError("Expected the published CC29 group sizes and counts.")
    # Three distinct long-group lineages, plus up to five controls under
    # the explicit one-lineage-per-contig assumption. Also stress-test 6–8.
    for controls in range(9):
        for a in range(4):
            for b in range(4):
                c = 3-a-b
                if c not in (0,1):
                    continue
                n,m = 4-a,15-controls
                p = fisher(n,n,m,0)[0]
                pooled = fisher(6,6,m,0)[0]
                yield ('conditional' if controls<=5 else 'extended',controls,a,b,c,
                       n,m,p,bonf(p,3),pooled)


if __name__ == '__main__':
    with (ROOT/'review_bounds.csv').open('w',newline='',encoding='utf8') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('model drop5 drop8 drop9 drop15 kept8 kept5 p8_exact p8_bonf3_exact pooled_exact'.split())
        writer.writerows(scenarios())
