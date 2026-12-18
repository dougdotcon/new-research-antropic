# What can manual identification change?

**Decision memo · CC29 · 17 December 2026**

The [source](https://conjectures.claude.com/genome-gazing/29) reports manual identification of a gene or its link in eight of 47 assembled segments (contigs). The methods mention three lineages with inserts of at least 8 nt in that set. The breakdown by length is missing. Manual identification does not imply error. Excluding a whole lineage is a sensitivity exercise, even when other evidence for it might remain.

## Two different questions

| Contrast | Observed proportions with two predicted loops | Interpretation |
|---|---|---|
| 8 nt versus 5 nt | 4/4 vs. 0/15 | The selected groups differ. |
| 8 nt versus 9 and 15 nt combined | 4/4 vs. 5/5 | Every observation has the same outcome. The table cannot distinguish 8 nt from the other longer groups. |
| 8, 9 and 15 nt combined versus 5 nt | 9/9 vs. 0/15 | The pooled association is a separate exploratory question. |

A Fisher test comparing 4/4 with 5/5 gives p = 1 because the margins allow only one table. It provides no evidence of equivalence. The same observations appear in multiple rows. No row establishes how translation works.

## Conditional exclusion analysis

We treat the three reported long-group lineages as distinct members of Figure 3a. We allocate exactly three exclusions across groups of size 4, 4 and 1. Seven distinct count allocations are possible. Under the additional assumption that each of the eight manually identified contigs represents at most one lineage, at most five distinct control lineages could also be affected. We vary control exclusions from zero to five. The resulting 42 rows describe possible counts, with no probability assigned to any allocation.

We retain the original three-test Bonferroni multiplier for the 8 nt contrast, including when another group becomes empty. These are one-sided Fisher calculations conditional on each scenario, with exchangeable labels and independent retained units. The adjustment does not cover the search over scenarios or the additional pooled comparison.

| 8 nt lineages excluded | Remaining | Adjusted p with 15 controls | Adjusted p with 10 controls |
|---:|---:|---:|---:|
| 0 | 4 | 0.000774 | 0.002997 |
| 1 | 3 | 0.003676 | 0.010490 |
| 2 | 2 | 0.022059 | 0.045455 |
| 3 | 1 | 0.187500 | 0.272727 |

**Decision boundary.** With at least ten independent controls, retaining two of the four independent 8 nt lineages is enough to stay at or below 0.05 in this model. One is insufficient even with all 15 controls. The number of manual identifications alone cannot tell us which row applies.

**Stress test.** We also remove six to eight controls in 21 extra scenarios, relaxing the assumed cap. These are hypothetical losses beyond the conditional model. With two retained 8 nt lineages and nine controls, the adjusted value rises to 3/55 ≈ 0.05455. If several lineages share ancestry, simply dropping manual cases cannot correct for that dependence.

**Pooled comparison.** After excluding three of the nine longer-group lineages, all six remaining observations are positive. With ten controls, the unadjusted one-sided value is 1/8,008. Even with seven controls it is 1/1,716. This arithmetic is insensitive to which three long-group lineages were excluded, because their outcomes are identical. Pooling was chosen after seeing the data. These values cannot establish a universal length threshold.

## Decision record

| Missing information | What would change |
|---|---|
| Counts of lineages that depended on manual identification, by group | Locate the relevant row or revise the exclusion assumptions. Keep the original table visible. |
| Number of independent units within each group | Reassess whether the reported Fisher calculations apply. |
| A separate aggregate dataset with documented inclusion criteria | Before seeing outcomes, distinguish the long-versus-short contrast from the 8-versus-other-long contrast. Report both with their uncertainty. |
| Independent functional evidence | Revisit the proposed mechanism separately from the predicted shape. |

## Reproduction

Run `python3 review_bounds.py` to write [the exact fractions](review_bounds.csv). Columns beginning with `drop` count hypothetical exclusions. The `kept` columns count remaining units. The last three columns give the raw 8 nt value, its three-test adjustment and the raw pooled value. The [tests](test_review_bounds.py) verify coverage by enumerating all 84 ways to choose three of nine labeled units, collapse them to seven count allocations and check the boundaries with binomial coefficients.
