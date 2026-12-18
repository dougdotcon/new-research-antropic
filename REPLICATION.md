# Independent statistical replication request

**CC29 · v0.12 · Aggregate data only**

We invite an independent check of the uncertainty calculations below. Please report disagreements, null findings and coding issues alongside any successful reproduction. No new biological materials, raw sequences or experimental procedures are requested.

## What to verify

1. Read the [original Figure 3a and methods](https://conjectures.claude.com/genome-gazing/29) before opening our output. Record the unit of analysis and the four pairs of positive and total counts. The endpoint is a predicted structural feature.
2. Use a separate implementation, preferably R or another statistical environment. For 8 versus 5, calculate the upper-tail Fisher test. Repeat for 9 and 15 against 5 and apply Holm to the three values.
3. Estimate four two-sided Clopper–Pearson intervals with confidence level 0.9875 each. Subtract opposite endpoints for all six pairwise differences. Check whether the 8 minus 5 interval includes zero.
4. Independently check the coverage argument and optimization below, particularly the distinction between unconditional coverage and conditioning on observed separation. Record any objections to the assumed sampling model.
5. Compare with [the output](intervals.csv) and [the local contrasts](contrastes.csv). Return the software version, code or calculation notes, estimates, discrepancies and assumptions. Please distinguish arithmetic agreement from independent data.

## Two ways to bound a difference

Assume fixed groups, independent binomial observations and no selection based on outcomes. Those conditions are unverified here. Both procedures target at least 95% simultaneous coverage for six differences under those assumptions, before any further selection between methods.

**A · Project four rate intervals.** Each group receives a two-sided Clopper–Pearson interval at 98.75%. Bonferroni gives at least 95% joint coverage. For each difference, subtract the upper reference limit from the lower group limit and vice versa. The Python implementation specializes to the unanimous counts observed here. For general tables use [R binom.test](https://stat.ethz.ch/R-manual/R-devel/library/stats/help/binom.test.html).

**B · Bound the event of complete separation.** This deliberately narrow check is a separate derivation for this audit. Let p and q be the two event probabilities, and n and m the corresponding group sizes. For each ordered pair, return the trivial lower bound −1 unless all n are positive and all m are negative. On that event return the value d solving

    max p^n (1−q)^m = 0.05 / 12, subject to p − q ≤ d and 0 ≤ p,q ≤ 1.

Write a = p and b = 1−q. At the maximum a+b = 1+d. Maximizing n log(a) + m log(b) gives a = n(1+d)/(n+m), clipped to [max(0,d), min(1,1+d)]. The maximum increases with d, so bisection suffices. For any true gap below the reported bound, a coverage failure requires that extreme event, whose probability is at most 0.05/12. Apply a union bound over 12 directions. This argument requires unconditional sampling. It does not establish coverage conditional on having selected perfectly separated groups.

| Difference | A · Projected intervals | B · Separation only |
|---|---:|---:|
| 8 minus 5 | −0.59 to 100 pp | 25.38 to 100 pp |
| 9 minus 5 | −0.59 to 100 pp | 25.38 to 100 pp |
| 15 minus 5 | −28.08 to 100 pp | −10.30 to 100 pp |
| 9 minus 8 | −71.88 to 71.88 pp | −100 to 100 pp |

The wide range for 9 minus 8 illustrates why identical observed proportions cannot establish equivalence. Method A covers many possible outcomes conservatively. Method B spends its entire error allowance on extreme tables and gives no information on most others. Neither inverts the earlier Holm procedure. Do not pick whichever bound looks stronger or intersect these intervals while claiming unchanged coverage.

**Decision.** Treat both as retrospective demonstrations. No unconditional population lower bound can be asserted from the selected table without addressing sampling and selection. Run `python3 intervals.py` and `python3 -m unittest test_intervals -v` to inspect our implementation.
