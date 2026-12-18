# Does the preferred summary depend on who gets equal weight?

**CC29 · 17 December 2026 · Exploratory sensitivity analysis**

The 15 controls account for 62.5% of the original 24 observations, while the 15 nt group contributes just one observation. Giving each length category equal weight makes that single observation count six times as much. We tested whether this choice affects the grouping recommendation.

![Worst-case loss versus the weight given to equal groups. The two binary summaries cross near the right of the plot. The three-block summary stays below both.](weighting.svg)

## What stayed stable

When at most one or two predictions were reversed, the lowest worst-case loss among all three-block summaries came from keeping 5 and 15 separate and combining 8 with 9. This held at all 101 sampled weights. With three reversals the optimum changed between 0.08 and 0.09 on the grid. The original table contains no measured reversal rate.

## What changed

For one hypothetical change, we found the following losses in bits per observation.

| Summary | Equal weight per lineage | Equal weight per category | Loss on unchanged data with equal category weights |
|---|---:|---:|---:|
| 5 / (8, 9, 15) | 0.18872 | 0.68872 | 0 |
| (5, 15) / (8, 9) | 0.27084 | 0.56896 | 0.50000 |
| 5 / (8, 9) / 15 | 0.04598 | 0.06896 | 0 |

The best unrestricted binary grouping switches between 0.74 and 0.75. The winner near equal category weighting gives up half a bit on the original table at the equal-category endpoint. If preserving all observed information is required, 5 / (8, 9, 15) remains the only lossless binary summary at every weight. A change in the objective can change the preferred summary without changing a single observed count.

## Method and reproducibility

For each group g of size n we set w(g) = (1−a)n/24 + a/4 for a = 0, 0.01, …, 1. This interpolation varies the target population of the calculation. Group sizes and observed proportions remain fixed before stress testing. We used the same 30 distinct count configurations and 15 partitions as in the [compression study](COMPRESSION.md).

For each merged block, form the weighted mean of the binary outcome distributions. Sum each group's KL divergence from that mean, weighted by w(g), in bits. This is a sum of block-weighted generalized Jensen–Shannon divergences. Expanding the logarithms gives the difference between the conditional entropies after and before grouping. This identity makes the second calculation a check on implementation, not independent evidence for a biological claim.

For each partition we take the largest loss over configurations with at most k label reversals. We then minimize it within each block count. Ties use tolerance 1e−12. The reported transition brackets describe the sampled grid only.

- Run `python3 audit.py reproduce` to generate [the chart](weighting.svg) and [606 rows of minimizers](weighting.csv) with [standard Python](weighting.py).
- Run `python3 check_weighting.py` with NumPy and SciPy for the [entropy cross-check](check_weighting.py). All 101 × 30 × 15 losses agreed to absolute tolerance 1e−12.
- The [source table](https://conjectures.claude.com/genome-gazing/29) describes a predicted feature. Neither weighting scheme establishes how translation works. See [Lin (1991)](https://www.cise.ufl.edu/~anand/sp06/jensen-shannon.pdf) for the divergence framework.
