"""Render two CC29 charts from the published analysis outputs using only Python."""
import csv
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT/name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def render():
    navy, muted, teal, blue = '#102740', '#46607a', '#087b6c', '#3557bc'
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="388" viewBox="0 0 1000 388">',
         '<title>CC29 sensitivity to grouping and prior choice</title>',
         '<rect width="1000" height="388" rx="16" fill="#f3f7fb"/>',
         '<path d="M500 30V358" stroke="#cedae6"/>']
    def label(x,y,t,size=17,weight=400,color=navy,anchor='start'):
        s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(t))}</text>')
    def bar(x,y,width,color):
        for length,c in [(264,'#dfe8f2'),(width,color)]:
            if length:
                s.append(f'<rect x="{x}" y="{y}" width="{length:.2f}" height="15" rx="4" fill="{c}"/>')
    left = [r for r in rows('multiplicidade.csv') if r['n5']=='15'][::-1]
    right = [r for r in rows('bayes.csv') if r['cenario']=='fig3a']
    for x,c,tag,title,subtitle in [
        (30,teal,'01   /   GROUPING','How many tests fit?','Maximum family size at adjusted p ≤ 0.05'),
        (530,blue,'02   /   PRIOR CHOICE','How large is the gap?','Posterior mean difference in percentage points')]:
        label(x,44,tag,15,700,c)
        label(x,83,title,26,700)
        label(x,113,subtitle,16,400,muted)
    for i,(a,b) in enumerate(zip(left,right,strict=True)):
        y = 155+45*i
        n,k = int(a['n8']),int(a['max_testes'])
        gap = 100*float(b['diferenca_media_M1'])
        label(30,y,f"{n} unit"+('s' if n!=1 else ''))
        bar(128,y-13,264*k/200,teal)
        label(466,y,k,18,700,teal,'end')
        label(530,y,'r = '+b['r'])
        bar(608,y-13,264*gap/100,blue)
        label(968,y,f'{gap:.1f} pp',17,700,blue,'end')
    label(30,344,'8 nt group vs. 15 independent controls',15,400,muted)
    label(30,367,'Bonferroni adjustment · scale 0–200',15,400,muted)
    label(530,344,'Separate rates with Beta(r, r) priors',15,400,muted)
    label(530,367,'4/4 vs. 0/15 · scale 0–100 pp',15,400,muted)
    return '\n'.join(s+['</svg>',''])


if __name__ == '__main__':
    (ROOT/'sensitivity.svg').write_text(render(), encoding='utf8')
