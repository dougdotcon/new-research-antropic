"""Sensitivity of a published fraction to unobserved cases. No sequence inputs."""
import csv
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read():
    with (ROOT/'evidence_data.csv').open(encoding='utf8') as f:
        return {r['measure']: Fraction(r['value']) for r in csv.DictReader(f)}


def minimum_strict_count(n, fraction):
    if n<0 or not 0<=fraction<1:
        raise ValueError('Invalid total or fraction')
    return (n*fraction).__floor__()+1


def bounds(n, observed, low):
    if not 0<=low<=observed<=n or n==0:
        raise ValueError('Invalid counts')
    return Fraction(low,n),Fraction(low+n-observed,n)


def required_missing(n, observed, low, target):
    bounds(n,observed,low)
    if not 0<=target<=1:
        raise ValueError('Invalid target')
    return max(0,(n*target).__ceil__()-low)


def results():
    d=read()
    n,e=(int(d[k]) for k in ('all_introns','eligible_introns'))
    threshold=d['low_retention_reported_gt']/100
    low=minimum_strict_count(e,threshold)
    lo,hi=bounds(n,e,low)
    needed=required_missing(n,e,low,Fraction(9,10))
    values=[
        ('eligible_fraction',Fraction(e,n)),
        ('ineligible_count',n-e),
        ('minimum_eligible_low_count',low),
        ('all_low_fraction_lower_bound',lo),
        ('all_low_fraction_upper_if_eligible_at_minimum',hi),
        ('missing_low_count_for_90pct_if_eligible_at_minimum',needed),
        ('missing_low_fraction_for_90pct_if_eligible_at_minimum',Fraction(needed,n-e)),
        ('non_triplet_fraction_of_significant_alternative_sites',d['non_triplet_distances']/d['alternative_site_events']),
        ('triplet_distance_events',d['alternative_site_events']-d['non_triplet_distances']),
        ('differential_retention_events_per_gene',d['differential_retention_events']/d['genes_with_differential_retention']),
        ('multiple_tool_fraction_of_called_union',1-d['single_tool_calls_pct']/100),
    ]
    return [(k,float(v)) for k,v in values]


if __name__=='__main__':
    with (ROOT/'evidence_results.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['measure','value'])
        w.writerows(results())
