# From a predicted feature to an unobserved outcome

**Decision memo · 17 December 2026 · CC29**

The same published table is compatible with opposite conclusions about a separate binary outcome. Even if that outcome agreed with the structural prediction in at least 23 of the 24 lineages, the 8 nt group could be ahead of or behind the other longer groups. The assumed agreement rate is hypothetical. It is not an accuracy estimate.

## A counterexample you can check by hand

[Figure 3a](https://conjectures.claude.com/genome-gazing/29) reports a predicted feature. Let Y stand for a separate yes/no outcome, defined consistently for all four groups but unobserved in this table. The first row below records the actual predictions. The other rows are hypothetical assignments of Y.

| Assignment | 5 nt | 8 nt | 9 nt | 15 nt | 8 nt minus the other longer groups |
|---|---:|---:|---:|---:|---:|
| Published prediction | 0/15 | 4/4 | 4/4 | 1/1 | 0 pp |
| A · one disagreement in the 8 nt group | 0/15 | 3/4 | 4/4 | 1/1 | −25 pp |
| B · one disagreement in the 9 nt group | 0/15 | 4/4 | 3/4 | 1/1 | +20 pp |

Both A and B agree with 23 predictions. A global agreement score cannot tell us which group contains the disagreement. No observations were changed in the source. This comparison does not assume that a predicted structure is a validated measure of translation.

## Three questions, three different limits

Let k be the maximum number of disagreements across the 24 rows. The table gives the smallest and largest possible differences in **percentage points**. Each endpoint is attainable. The finite set of possible differences can have gaps between the endpoints.

| k | 8 minus 5 | All longer groups minus 5 | 8 minus the other longer groups |
|---:|---:|---:|---:|
| 0 | 100 to 100 | 100 to 100 | 0 to 0 |
| 1 | 75 to 100 | 88.9 to 100 | −25 to 20 |
| 4 | 0 to 100 | 55.6 to 100 | −100 to 80 |
| 5 | −6.7 to 100 | 44.4 to 100 | −100 to 100 |
| 9 | −33.3 to 100 | 0 to 100 | −100 to 100 |
| 24 · unrestricted | −100 to 100 | −100 to 100 | −100 to 100 |

The 8 vs. 5 difference can first reach zero at four disagreements. The pooled difference first reaches zero at nine. No empirical upper bound on k follows from the predicted counts alone. Without a link between prediction and outcome, the last row is the only assumption-free bound here.

These bounds concern the selected finite table. They are neither confidence intervals nor estimates of population effects. They require no independence assumption and say nothing about sampling bias. Unlike the [exclusion analysis](REVIEW.md), this analysis keeps all 24 observations. A disagreement need not be a labeling mistake. Two different outcomes may simply differ.

## Derivation and independent check

Let x5, x8, x9 and x15 be the unobserved positive counts. Each published group is unanimous, so the exact number of disagreements is

    x5 + (4 − x8) + (4 − x9) + (1 − x15).

[The enumerator](identification.py) visits 16 × 5 × 5 × 2 = 800 possible count vectors. It minimizes and maximizes each contrast for k from 0 through 24. [The CSV](identification.csv) records fractions and one attaining vector per endpoint. Different contrasts need not attain their endpoints at the same vector. The vectors have no assigned probabilities.

For 8 vs. other longer groups, the lower endpoint is −min(k/4, 1) and the upper endpoint is min(k/5, 1). For a positive group of size n against 15 negative controls, each disagreement in the smaller group reduces the gap by 1/n, compared with 1/15 for the controls. Allocate disagreements to the smaller group first to obtain the minimum.

Run `python3 audit.py reproduce`. The [tests](test_identification.py) check these formulas, the attaining vectors, nested bounds and the unrestricted case. An optional [SciPy/HiGHS check](check_bounds.py) solves 150 continuous linear programs independently. The box constraints and a single signed sum with integer bounds have integral vertices here. SciPy 1.17.0 matched all endpoints to within 1e-10. Run `python3 check_bounds.py` with SciPy installed.

## Methods and decision

- [Molinari, Partial identification of probability distributions with misclassified data](https://www.sciencedirect.com/science/article/pii/S0304407607002564) provides background on bounds under measurement restrictions.
- [Obradović, Measuring diagnostic test performance using imperfect reference tests](https://www.sciencedirect.com/science/article/abs/pii/S0304407624001878) distinguishes observable agreement from performance against an imperfect reference.
- [Meza, Partial Identification under Imperfect Measurement](https://arxiv.org/abs/2610.04146), October 2026 preprint, discusses optimization over compatible distributions. We use a simpler finite counting argument. We make no claim to a new general theorem.

**Next evidence gate.** Seek independently reported aggregate outcomes linked to the predictions by group, with denominators and missing cases documented. A pooled accuracy figure would leave the direction of the 8 nt contrast unresolved. The present analysis cannot establish a molecular mechanism or priority for a genetic discovery.
