"""Sharp overlap bounds from published group sizes only."""
import csv
from pathlib import Path

GROUPS = (('expanded',15),('original',10),('development',7),
          ('held_out',3),('additional',5))


def bounds(n,a,b):
    if not all(type(x) is int and 0 <= x <= n for x in (n,a,b)):
        raise ValueError("Invalid counts")
    return max(0,a+b-n),min(a,b)


def rows():
    for group,a in GROUPS:
        low,high = bounds(16,a,12)
        yield group,16,a,12,low,high,12-high,12-low


if __name__ == '__main__':
    with Path(__file__).with_name('sleep_overlap.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('cc233_group roster cc233_n report_n shared_min shared_max report_only_min report_only_max'.split())
        out.writerows(rows())
