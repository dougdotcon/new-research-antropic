"""Ajustes retrospectivos da figura 3a. Apenas contagens agregadas."""
import csv
from fractions import Fraction as F
from pathlib import Path
from sensibilidade import fisher

ROOT = Path(__file__).resolve().parent
ALFA = F(1,20)


def bonf(p, m):
    if not 0 <= p <= 1 or not isinstance(m, int) or m < 1:
        raise ValueError("Verifique p e o número de testes")
    return min(F(1), p*m)


def holm(ps):
    resultado = {}
    anterior = F(0)
    for i, chave in enumerate(sorted(ps,key=ps.get)):
        anterior = max(anterior,bonf(ps[chave],len(ps)-i))
        resultado[chave] = anterior
    return resultado


def familia():
    with (ROOT/'fonte.csv').open(encoding='utf8') as f:
        grupos = {int(row['nt']):(int(row['linhagens']),int(row['duas_alcas']))
                  for row in csv.DictReader(f)}
    controle = grupos.pop(5)
    return {nt:fisher(*grupo,*controle)[0] for nt,grupo in grupos.items()}


def fronteira(p):
    if not 0 < p <= 1:
        raise ValueError("p deve estar em (0,1]")
    return ALFA // p


def grade():
    for n in range(1,5):
        for m in range(1,16):
            p = fisher(n,n,m,0)[0]
            k = fronteira(p)
            yield [n,m,str(p),k,float(bonf(p,k+1)),
                   *(float(bonf(p,t)) for t in (3,10,50,100,200,500,1000))]


if __name__ == '__main__':
    ps = familia()
    ajuste = holm(ps)
    with (ROOT/'contrastes.csv').open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['nt_vs_5','p_exato','p_bruto','bonferroni','holm'])
        for nt,p in ps.items():
            w.writerow([nt,str(p),float(p),float(bonf(p,len(ps))),float(ajuste[nt])])
    with (ROOT/'multiplicidade.csv').open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('n8 n5 p_exato max_testes p_seguinte B3 B10 B50 B100 B200 B500 B1000'.split())
        w.writerows(grade())
