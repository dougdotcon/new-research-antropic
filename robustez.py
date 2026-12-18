"""Sensibilidade conjunta à seleção diferencial e ao agrupamento."""
import csv
from math import comb
from sensibilidade import fisher


def cauda(n, m, g):
    """Margens fixas, n positivos totais, todos observados no primeiro grupo."""
    if n < 1 or m < 1 or g < 1:
        raise ValueError("Exige dois grupos e fator >= 1")
    return 1 / sum(comb(n,j)*comb(m,j)/g**j for j in range(min(n,m)+1))


def limite(n, m):
    """Menor fator >= 1 que leva a cauda a pelo menos 5%."""
    lo = hi = 1.0
    while cauda(n,m,hi) < .05:
        hi *= 2
    for _ in range(60):
        mid = (lo+hi)/2
        if cauda(n,m,mid) < .05:
            lo = mid
        else:
            hi = mid
    return hi


def omissoes(n, m):
    """Menor número de adições adversas até p >= 5% ou diferença <= 0."""
    first = None
    for k in range(n+m+1):
        for x in range(k+1):
            y = k-x
            p = fisher(n+x,n,m+y,y)[0]
            if first is None and 20*p >= 1:
                first = (k,x,y,float(p))
            if n*m <= x*y:
                return (*first,k,x,y)
    raise AssertionError("Sem fronteira")


if __name__ == "__main__":
    with open("robustez.csv","w",newline="",encoding="utf8") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow("n8 n5 p1 p2 p5 p10 fator_limite k_p x_p y_p p_final k_sinal x_sinal y_sinal".split())
        for n in range(1,5):
            for m in range(1,16):
                out.writerow([n,m,*(cauda(n,m,g) for g in (1,2,5,10)),
                              limite(n,m),*omissoes(n,m)])
