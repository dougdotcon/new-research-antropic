"""Modelo beta-binomial condicional à amostra selecionada. Python 3.12."""
import csv
from fractions import Fraction as F
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def beta(a, b):
    return F(1, (a+b-1)*comb(a+b-2, a-1))


def analisar(n, x, m, y, r):
    """Tamanhos, positivos e parâmetro comum da priori Beta(r,r)."""
    if min(n,m,r)<1 or not (0<=x<=n and 0<=y<=m):
        raise ValueError("Contagens inválidas")
    a,b,c,d = r+x,r+n-x,r+y,r+m-y
    bf = beta(a,b)*beta(c,d)/(beta(r,r)*beta(r+x+y,r+n+m-x-y))
    # Integral da densidade Beta(a,b) contra a CDF Beta(c,d).
    N = c+d-1
    prob = sum(comb(N,j)*beta(a+j,b+N-j) for j in range(c,N+1))/beta(a,b)
    return bf, prob, F(a,a+b)-F(c,c+d)


def cenarios():
    with (ROOT/'fonte.csv').open(encoding='utf8') as f:
        dados = {row['contraste']:(int(row['linhagens']),int(row['duas_alcas']))
                 for row in csv.DictReader(f) if row['contraste']!='contexto'}
    n,x = dados['foco']
    m,y = dados['controle']
    yield 'fig3a',n,x,m,y
    for i in range(1,n+1):
        for j in range(1,m+1):
            if (i,j)!=(n,m):
                yield 'agrupamento',i,i,j,0
    yield 'adicoes_6',n+2,x,m+4,y+4
    yield 'adicoes_16',n+6,x,m+10,y+10
    yield 'rotulos_3',n,x-2,m,y+1


if __name__ == '__main__':
    with (ROOT/'bayes.csv').open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('cenario n8 pos8 n5 pos5 r BF10 P_maior_M1 diferenca_media_M1'.split())
        for nome,*t in cenarios():
            for r in (1,2,5,10):
                w.writerow([nome,*t,r,*map(float,analisar(*t,r))])
