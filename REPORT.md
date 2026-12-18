# Two-group audit

Group A had 4/4 events. Group B had 0/15. The observed difference was +100.00 percentage points (A minus B).

## Exact tests

| Quantity | Value |
|---|---:|
| Fisher, upper tail (A > B) | 0.00025799794 |
| Fisher, two-sided by probability ordering | 0.00025799794 |
| Bonferroni, upper tail across 3 test(s) | 0.00077399381 |
| Largest family with adjusted upper-tail p ≤ 0.05 | 193 |

## Prior sensitivity

| Prior per rate | BF₁₀ | P(A > B given separate rates) | Mean gap (pp) |
|---|---:|---:|---:|
| Beta(1, 1) | 969 | 0.9999509 | +77.45 |
| Beta(2, 2) | 209 | 0.9997358 | +64.47 |
| Beta(5, 5) | 28.6364 | 0.9976987 | +44.29 |
| Beta(10, 10) | 8.33597 | 0.9899754 | +29.76 |

BF₁₀ compares separate event rates with a shared rate. Both models use the same symmetric prior for each rate. The last two columns assume separate rates.

These calculations assume independent observations and fixed groups. A retrospective choice of groups or direction can bias the result. The adjustment covers only the stated family size. No causal mechanism is tested.
