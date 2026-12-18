"""Descriptive reanalysis of three published aggregate datasets. No sequence inputs."""
import csv
from pathlib import Path
from math import comb
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parent


def read_counts():
    with (ROOT/'empirical_counts.csv').open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    d={row['measure']:int(row['count']) for row in rows}
    if len(d)!=len(rows) or any(x<0 for x in d.values()):
        raise ValueError('Invalid counts or duplicate measures')
    if sum(d[k] for k in ('spanning','both_sides','downstream_only','upstream_only'))!=d['classified']:
        raise ValueError('Coverage classes must partition the classified proteins')
    return d


def lower_tail(N,K,n,x):
    """Exact probability for uniform sampling without replacement."""
    low=max(0,n-(N-K))
    high=min(n,K)
    if not (0<=K<=N and 0<=n<=N and low<=x<=high):
        raise ValueError('Invalid hypergeometric counts')
    term=comb(K,low)*comb(N-K,n-low)
    total=term
    for j in range(low,x):
        term=term*(K-j)*(n-j)//((j+1)*(N-K-n+j+1))
        total+=term
    return F(total,comb(N,n))


def results(d):
    N,K,n,x=[d[k] for k in ('catalog','predicted','detected','classified')]
    if N!=d['search_database']:
        raise ValueError('Catalogue sizes differ. Revisit the reference model.')
    baseline=F(K,N)
    observed=F(x,n)
    both=d['spanning']+d['both_sides']
    return dict(catalogue_share=baseline,detected_share=observed,
                difference_pp=100*(observed-baseline),
                expected_under_uniform_recovery=n*baseline,
                observed_over_expected=observed/baseline,
                lower_tail_under_uniform_recovery=lower_tail(N,K,n,x),
                spanning_share_of_classified=F(d['spanning'],x),
                spanning_or_both_sides_share=F(both,x),
                one_side_only_share=F(x-both,x),
                spanning_share_of_detected=F(d['spanning'],n),
                second_study_flagged_transcript_share=F(d['flagged'],d['screened']))


if __name__=='__main__':
    with (ROOT/'empirical_results.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['measure','value'])
        for key,value in results(read_counts()).items():
            w.writerow([key,float(value)])


def chart(d):
    items=[('Spanning the site',d['spanning'],'#087b6c'),
           ('Both sides only',d['both_sides'],'#3154a6'),
           ('One side only',d['upstream_only']+d['downstream_only'],'#63748a')]
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="320" viewBox="0 0 920 320">',
           '<title>Peptide coverage in 226 proteins classified as frameshift products</title>',
           '<rect width="920" height="320" fill="#f2f6fb" rx="16"/>']
    def text(x,y,t,size=18):
        lines.append(f'<text x="{x}" y="{y}" fill="#152e49" font-size="{size}" font-family="DejaVu Sans,sans-serif">{t}</text>')
    text(28,42,'How often did a peptide span the reported site?',25)
    text(28,74,'E. octocarinatus  /  226 classified proteins  /  one category per protein',17)
    for i,(label,n,color) in enumerate(items):
        y=111+i*53
        text(28,y+18,label)
        lines.append(f'<rect x="228" y="{y}" width="494" height="22" fill="#dce5ef"/>')
        lines.append(f'<rect x="228" y="{y}" width="{494*n/d["classified"]:.4f}" height="22" fill="{color}"/>')
        text(746,y+18,f'{n}  ({100*n/d["classified"]:.2f}%)')
    text(28,288,'Source  ·  Scientific Reports 6, 33020 (2016), Figure 1 and Results. Coverage is not accuracy.',16)
    return '\n'.join(lines+['</svg>',''])


if __name__=='__main__':
    (ROOT/'coverage.svg').write_text(chart(read_counts()),encoding='utf8')
