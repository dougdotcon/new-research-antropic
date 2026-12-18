# When is a two-group summary enough?

**CC29 · 17 December 2026 · Sensitivity of empirical information**

On the published table, the smallest summary that retains all information about the predicted feature separates 5 nt from the three longer categories. If the aim is to limit the worst information loss after a single label change, a third group for the lone 15 nt observation helps. The choice depends on how many labels we allow to change.

## A concrete trade-off

We chose a grouping before considering which labels might change. For each number of groups, we took the grouping with the smallest worst-case loss. We evaluated all 15 partitions, including nonadjacent categories. Group counts stay fixed. Changes are hypothetical reversals of the binary prediction. We have no evidence of actual errors.

| Maximum changes | Distinct count tables | Best two-group loss | Best three-group loss | Best three-group summary |
|---:|---:|---:|---:|---|
| 0 | 1 | 0 | 0 | Three tied options |
| 1 | 5 | 0.18872 | 0.04598 | 5 / (8, 9) / 15 |
| 2 | 14 | 0.18872 | 0.10376 | 5 / (8, 9) / 15 |
| 3 | 30 | 0.20915 | 0.15040 | 5 / 8 / (9, 15) or 5 / (8, 15) / 9 |

Loss is measured in bits per observation relative to retaining all four labels on the **same altered table**. The best two-group summary is 5 / (8, 9, 15) in all four rows. For one change, the three-group summary reduces worst-case loss by 75.64%. The price is a rise in summary entropy from 0.95443 to 1.14316 bits per observation. Four groups always preserve all information by construction.

A reversal in the singleton group makes the two-group summary less informative because it now combines eight positives and one negative. A separate 15 nt group isolates that reversal. The worst case for the three-group summary moves to a reversal in 8 or 9 nt. At three changes a different grouping wins. The tied options reflect the identical counts in the 8 and 9 nt groups.

## Information loss and classification errors differ

A majority rule fitted separately within each summary block can make the same number of errors as a rule using all four lengths, even when their estimated probabilities differ. With up to two reversals, 5 / (8, 9) / 15 adds zero classification errors in the sample but can lose 0.10376 bits. This provides no estimate of performance on new data.

## Methods

Let X be the length category, Y the binary prediction and Z a deterministic grouping of X. The data processing inequality implies I(Z;Y) ≤ I(X;Y). The difference equals H(Y given Z) minus H(Y given X). For a fixed empirical table it vanishes exactly when the positive proportions within every merged block are equal. We check this criterion with rational arithmetic.

This is an exhaustive finite minimax comparison inspired by the [deterministic information bottleneck](https://arxiv.org/abs/1604.00268). We vary the number of blocks and report their entropies. We do not optimize over randomized encoders or claim a general rate-distortion curve.

For the reverse task, estimating one of four lengths from the prediction alone, [Fano's inequality](https://web.stanford.edu/class/stats311/lecture-notes.pdf) gives H(X given Y) ≤ h₂(e) + e log₂(3) for error e. Substituting the [previously calculated](INFORMATION.md) 0.52206 bits yields a lower bound of about 7.86%. The exact minimum error on the empirical table is higher at 5/24 = 20.83%. Counting is sharper here.

## Reproduction

- Run `python3 audit.py reproduce` for the standard-library analysis. [Code](compression.py) · [All single changes](compression.csv) · [Worst case for one change](worst_case.csv) · [Zero through three changes](stress.csv).
- Run `python3 check_compression.py` with scikit-learn 1.8.0 for a [second calculation](check_compression.py). It enumerates 2,325 labeled subsets of size zero through three, collapses them to 30 distinct count tables and checks the 60 pairs of worst-case values across 450 table/partition combinations.
- The input comes from [Figure 3a of Claude Conjecture 29](https://conjectures.claude.com/genome-gazing/29). No additional lineages or measurements enter this analysis.

**Limit of inference.** The singleton matters to the grouping decision. The table cannot tell us how often its label would recur in an independent sample, whether the grouping reflects a shared mechanism, or whether the proposed translation takes place.
