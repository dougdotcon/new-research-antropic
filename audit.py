"""Reproduce CC29 or audit a small, independent two-group count table."""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

from bayes import analisar
from multiplicidade import bonf, fronteira
from sensibilidade import fisher

ROOT = Path(__file__).resolve().parent


def report(x, n, y, m, tests=1):
    if not (0 <= x <= n and 0 <= y <= m and min(n, m, tests) >= 1):
        raise ValueError("Use positive totals and test counts, with events between zero and total.")
    p, two = fisher(n, x, m, y)
    rows = [
        "# Two-group audit", "",
        f"Group A had {x}/{n} events. Group B had {y}/{m}. "
        f"The observed difference was {100*(x/n-y/m):+.2f} percentage points (A minus B).", "",
        "## Exact tests", "",
        "| Quantity | Value |", "|---|---:|",
        f"| Fisher, upper tail (A > B) | {float(p):.8g} |",
        f"| Fisher, two-sided by probability ordering | {float(two):.8g} |",
        f"| Bonferroni, upper tail across {tests} test(s) | {float(bonf(p,tests)):.8g} |",
        f"| Largest family with adjusted upper-tail p ≤ 0.05 | {fronteira(p)} |", "",
        "## Prior sensitivity", "",
        "| Prior per rate | BF₁₀ | P(A > B given separate rates) | Mean gap (pp) |",
        "|---|---:|---:|---:|"]
    for r in (1,2,5,10):
        bf, prob, gap = analisar(n,x,m,y,r)
        rows.append(f"| Beta({r}, {r}) | {float(bf):.6g} | {float(prob):.7f} | {float(100*gap):+.2f} |")
    rows += ["", "BF₁₀ compares separate event rates with a shared rate. Both models use the "
             "same symmetric prior for each rate. The last two columns assume separate rates.",
             "", "These calculations assume independent observations and fixed groups. "
             "A retrospective choice of groups or direction can bias the result. "
             "The adjustment covers only the stated family size. No causal mechanism is tested."]
    return "\n".join(rows)+"\n"


def reproduce():
    def run(*args, **kwargs):
        return subprocess.run([sys.executable, *args], cwd=ROOT, check=True, **kwargs)
    with (ROOT/'fonte.csv').open(encoding='utf8') as f:
        data = {int(t['nt']):(int(t['duas_alcas']),int(t['linhagens'])) for t in csv.DictReader(f)}
    if data != {5:(0,15),8:(4,4),9:(4,4),15:(1,1)}:
        raise ValueError("The historical sensitivity scenarios require the original CC29 counts.")
    baseline = run('auditoria.py', capture_output=True, text=True).stdout
    if baseline.strip() != (ROOT/'resultados.txt').read_text().strip():
        raise RuntimeError("Tamesis output differs from the archived baseline.")
    for script in ('sensibilidade','robustez','bayes','multiplicidade','review_bounds','partitions','exact_tests','closure','identification','information','compression','weighting','intervals','calibration','partial_nulls','empirical','conjectures','overlap','transfer','cluster_bounds','discrimination','evidence_audit','route_priority','lineage_sensitivity','portfolio_audit','tracing','research_round_026','research_round_027','sleep_overlap','sleep_composition','sleep_signs','korea_hotspots','figures'):
        run(script+'.py')
    (ROOT/'REPORT.md').write_text(report(*data[8],*data[5],tests=3),encoding='utf8')
    run('-m','unittest','discover','-v')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action',required=True)
    sub.add_parser('reproduce',help='Regenerate CC29 outputs and run the tests')
    table = sub.add_parser('table',help='Print a Markdown report for two groups')
    table.add_argument('counts',type=int,nargs=4,metavar='COUNT',
                       help='A events, A total, B events, B total')
    table.add_argument('--tests',type=int,default=1,help='Family size including this test')
    args = parser.parse_args()
    if args.action == 'reproduce':
        reproduce()
    else:
        try:
            print(report(*args.counts,tests=args.tests),end='')
        except ValueError as exc:
            parser.error(str(exc))
