"""Auditoria exata da tabela publicada. Python 3.12, biblioteca padrão."""
from fractions import Fraction
from math import comb
import csv


def fisher(n, a, m, b):
    """Tamanhos n,m e contagens positivas a,b. Cauda superior e bilateral."""
    if not (0 <= a <= n and 0 <= b <= m and min(n, m) > 0):
        raise ValueError("Tabela inválida")
    k = a + b
    weights = {i: comb(n, i) * comb(m, k-i)
               for i in range(max(0, k-m), min(n, k)+1)}
    total = comb(n+m, k)
    upper = sum(w for i, w in weights.items() if i >= a)
    bilateral = sum(w for w in weights.values() if w <= weights[a])
    return Fraction(upper, total), Fraction(bilateral, total)


def scenarios():
    yield "publicado", 4, 4, 15, 0
    for n in range(1, 5):
        for m in range(1, 16):
            if (n, m) != (4, 15):
                yield "agrupamento", n, n, m, 0
    for a in range(5):
        for b in range(16):
            if (a, b) != (4, 0):
                yield "reclassificacao", 4, a, 15, b


if __name__ == "__main__":
    with open("cenarios.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["tipo","n8","positivos8","n5","positivos5",
                         "p_unilateral_exato","p_unilateral","p_bilateral"])
        for label, *table in scenarios():
            p, q = fisher(*table)
            writer.writerow([label, *table, str(p), float(p), float(q)])
