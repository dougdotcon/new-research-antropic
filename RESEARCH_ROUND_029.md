# CC233 · How much could participant selection change the estimate?

18 December 2026 · Retrospective sensitivity analysis · [Starting revision](https://github.com/dougdotcon/new-research-antropic/commit/e35c53cf3e79f20583ec7fe1ef8a40295f949270)

## Evidence checked

- [Anthropic, CC233](https://conjectures.claude.com/genome-gazing/233), Figure 3, accessed December 18. The expanded analysis with a revised current model reports 0.59 (95% interval 0.43–0.76) in 15 sleepers. The original three-person estimate of 0.48 answers a different comparison.
- [Zahorodnii, December 18](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58). Query `site:sciscape.io CC233 sleep "0.011" slope`. The pooled estimate was 0.011 (95% person-bootstrap interval −0.048 to 0.090) in 12 two-night sleepers, 24 nights and 42 usable hours of N2/N3. The report targeted 0.48. We compare it with 0.59 here because the larger group has a known minimum overlap.
- [Zahorodnii, December 17](https://sciscape.io/p/d41ff369d839311432587c6d8e37424befad20da7eb88162dd30017bcdd0a58b). Query `site:sciscape.io "opposite field signs" sleep EEG CC233`. Ventricular and deep white matter phase reduced frontal prediction squared error by a median 70% in held-out scan segments from 12 people and 69% across 12 scans on another night. This measures predictability across tissues. It cannot identify a physical source or quantify the fraction of the CC233 slope due to artifacts. One scanner, uncertain overlap with the other report, no added independent sample. Both SciScape items are public reports. Peer review was not verified.

## A sharp bound under explicit assumptions

Assume both analyses use the [same 16-person roster](RESEARCH_ROUND_028.md), assign each person a fixed common value and take unweighted participant means. These are hypothetical assumptions. A pooled regression can weight participants unequally, and changing the model can change individual estimates.

For groups A (15) and B (12) sharing k participants, the total common weight is k/15. The remaining weight on either side is 1 − k/15. If individual values span R, the absolute mean gap cannot exceed R × (1 − k/15). For the displayed point estimates the gap is 0.579.

| Shared | Only in A | Minimum span | Required A-only mean if all B values equal 0.011 |
|---:|---:|---:|---:|
| 11 | 4 | 2.17125 | 2.18225 |
| 12 | 3 | 2.895 | 2.906 |

The last column constructs equality by giving every A-only participant that value. With 12 shared people, the A-only mean follows directly from (15 × 0.59 − 12 × 0.011) / 3, even if B values vary. These are hypothetical values calculated from rounded estimates. Regression slopes need not lie between zero and one.

**Why weights matter.** With all B values fixed at 0.011 and A-only values set to 1, assigning the A-only group 0.579 / 0.989 ≈ 58.54% of A's total weight reproduces the gap. The actual weights are unknown. The CSV also shows how far an illustrative unit span falls short under equal weights.

No causal attribution or significance test follows from this calculation. The reports do not supply a paired covariance here. The most useful next evidence would be published aggregate estimates for identical participants under both models, with weights and paired uncertainty, plus a separate scanner cohort to assess generalization.

Run `python3 sleep_composition.py` and `python3 -m unittest test_sleep_composition`. [Results](sleep_composition.csv) · [Code](sleep_composition.py) · [Tests](test_sleep_composition.py)
