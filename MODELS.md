# CC29 · Which differences survive a change of method?

**17 December 2026 · Exploratory methods comparison**

All three analyses use the same [published counts](fonte.csv). They address different questions. None resolves ancestry, sampling bias or the mechanism of translation.

## 1 · Which pairs differ?

[Boos and Schmidt (2026)](https://doi.org/10.1002/sim.70479) combine closed testing with exact tests for binomial groups. We adapted the closure principle. Our implementation uses conditional tests throughout this section, so the values below belong to our variant. The paper also uses unconditional tests.

For each of six pairs, test equality in both directions. An intersection of equalities partitions the four groups into blocks with common rates. We evaluate the 14 nontrivial partitions. For each block, condition on the number of positives and sum the probabilities of all tables no more likely than the observed table. If there are two nontrivial blocks, combine their p-values by Bonferroni. Take the largest local p-value over all intersections that imply the pair's equality.

| Pair (nt) | Raw two-sided p | Closed p |
|---|---:|---:|
| 5 vs. 8 | 0.000258 | 0.000516 |
| 5 vs. 9 | 0.000258 | 0.000516 |
| 5 vs. 15 | 0.0625 | 0.125 |
| 8 vs. 9, 8 vs. 15, 9 vs. 15 | 1 | 1 |

For the last three comparisons every observation is positive. Conditioning leaves just one possible allocation. A p-value of 1 here gives no evidence of equivalence. The 0.000774 value elsewhere in the README is the earlier one-sided Holm result for three comparisons against a control. Closure uses the logical relationships between six equality claims. Neither adjustment covers the original discovery search.

[Implementation](closure.py) · [Six results](closure.csv)

## 2 · Which groups could share a rate?

We evaluated all 15 ways to assign the four groups to shared rates. This includes nonadjacent groupings. Inspired by the equality constraints discussed in [Multibridge](https://doi.org/10.3758/s13428-022-02020-1), we integrated each model exactly in Python. We did not run the R package.

For each block with x positives among n observations, the integrated likelihood is B(r+x,r+n−x)/B(r,r). Multiply across blocks. Common group-level binomial coefficients cancel. We used r = 1, 2, 5 and 10. The first model prior gives every partition equal mass. The second gives each possible number of rates equal mass, then divides it evenly among models of that size.

| Published counts | Equal mass per partition | Equal mass per number of rates |
|---|---:|---:|
| Highest-weight model across all four r values | 5 alone, 8/9/15 together | Four separate rates |
| Weight of 5 alone, 8/9/15 together | 22.8–39.8% | 13.2–25.5% |
| Combined weight of all models keeping 5 separate | 75.9–96.4% | 84.3–97.6% |

The ranking changes with the model prior. Under r = 1, the likelihood ratio favoring one shared longer-group rate over a separate 8 nt rate and a shared 9/15 rate is only 3. At r = 10 it falls to 1.85. The dataset distinguishes the control group more readily than it identifies the grouping of the other three. These weights are conditional on the model list and priors. They do not measure the probability of a molecular hypothesis.

[All model weights](partitions.csv) include a stress test with one independent unit per group. The 240 rows represent two scenarios, four rate priors, two model priors and 15 partitions. The one-unit scenario relies on the observed within-group unanimity. [Code](partitions.py)

## 3 · Does the choice of exact test matter?

For complete separation, with n positives out of n versus zero out of m, one-sided Fisher conditions on the total positives. Its tail probability is 1 / C(n+m,n). With fixed sample sizes and independent binomial sampling, the most extreme one-sided outcome has probability pⁿ(1−p)ᵐ under a shared rate p. Maximizing at p = n/(n+m) yields the unconditional tail. In this special case the pooled Barnard and Boschloo tests agree numerically. The formula does not extend to arbitrary tables.

| Scenario | Fisher | Barnard and Boschloo | After multiplying each by three |
|---|---:|---:|---|
| 4/4 vs. 0/15 | 0.000258 | 0.0000567 | Both below 0.05 |
| 2/2 vs. 0/10 | 0.01515 | 0.00449 | Both below 0.05 |
| 1/1 vs. 0/15 | 0.06250 | 0.02374 | Both above 0.05 |

The unadjusted decision differs in 13 of 60 hypothetical groupings. With a three-test Bonferroni multiplier it differs in nine. These counts are not error probabilities. Choose a sampling model before examining outcomes. The public table alone does not tell us whether independent binomial sampling is appropriate.

[60 scenarios](exact_tests.csv) · [Closed forms](exact_tests.py) · [SciPy Barnard](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.barnard_exact.html) · [SciPy Boschloo](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.boschloo_exact.html)

## Verification and next decision

Run `python3 audit.py reproduce` with Python 3.12. The tests independently reconstruct intersection membership from all 63 nonempty subsets of pairwise hypotheses. For optional numerical replication with SciPy 1.17.0 installed, run `python3 crosscheck.py`. It checks 180 one-sided test values and 60 integrated likelihoods against SciPy. These checks verify arithmetic on the original counts.

Prioritize a genuinely independent aggregate comparison and documented inclusion criteria. Keep the control contrast and the question of 8 nt specificity separate. Reusing this table with more tests cannot establish equivalence or validate the biological mechanism.
