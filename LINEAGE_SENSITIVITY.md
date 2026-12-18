# CC273: sensitivity to dependence among lineages

**v0.23 · 18 December 2026 · Illustrative statistical analysis**

The [CC273 summary](https://conjectures.claude.com/genome-gazing/273) reports four of 13 affected lineages with at least three core-gene losses outside the discovery alignment. It reports an expectation of about 0.7 such lineages under matched random genes and P = 0.009. The original null distribution and its effective units are needed to reproduce that P value.

We examine a separate, hypothetical question. Suppose there are exactly 13 exchangeable binary outcomes, with expected total 0.7. How much can the probability of four or more outcomes change with dependence?

## Sensitivity results

| Assumed pairwise correlation | Sharp minimum | Beta-binomial | Sharp maximum |
|---:|---:|---:|---:|
| 0 | 0.00% | 0.41% | 3.77% |
| 0.02 | 0.00% | 1.15% | 5.09% |
| 0.10 | 0.00% | 4.10% | 10.39% |
| 0.20 | 0.49% | 6.17% | 17.02% |

These probabilities describe hypothetical distributions. The beta-binomial is one particular model. The bounds cover all distributions on the count from 0 to 13 with the specified first two moments. Pairwise zero correlation permits higher-order dependence. Full independence gives the binomial value in the first row.

The 13 observed affected lineages were selected for having a loss. Matched random gene sets may have different numbers of affected lineages. The source rounds its expectation, and lineages may have unequal probabilities or a phylogenetic structure. This analysis does not estimate the correlation or reproduce the reported P value.

## Calculation

Let X be the sum of 13 exchangeable binary indicators, with mean m = 0.7 and marginal probability p = m/13. For assumed pairwise correlation ρ,

    E[X²] = m + 13 × 12 × [p² + ρp(1−p)].

We minimize and maximize P(X ≥ 4) subject to total probability one and the two specified moments. The finite linear program has three equality constraints. An extreme solution has at most three support points. The code enumerates triples with exact rational weights. For example, at ρ = 0.10 the maximum is 1351/13000, attained on {0, 1, 4}. A separate distribution supported on {0, 1, 3} attains zero.

The full set of eight scenarios was cross-checked against SciPy linear programming and beta-binomial or binomial survival probabilities. SciPy is optional for this cross-check. The main calculation uses the standard library.

## Independent literature on inferred absences

[Deutekom et al., 2019](https://doi.org/10.1371/journal.pcbi.1007301) compared predicted proteomes and genomes in diverse eukaryotes. For the Pfam analysis, the median fraction of absences with genomic hits per genome was 16.88% for species-specific absences and 1.30% for clade-specific absences. The pooled fractions were 18.95% and 2.05%, respectively. These measures concern domain-based absence calls and depend on the study's categories.

[A separate mammalian study, 2020](https://doi.org/10.1093/nar/gkaa550) noted that only 34 of its 59 genomes had Ensembl gene predictions and that annotation counts correlated with assembly quality. We use these papers to establish a measurement concern. Their rates cannot be applied as error corrections to CC273, whose authors used additional evidence and a different method.

## Interpretation

The distinction between a specified joint distribution and pairwise information matters even when the mean is fixed. In the illustrative scenarios, allowing modest dependence can raise the largest compatible tail probability. The actual CC273 significance remains unresolved without its matched-null distribution and clear lineage-level ascertainment. The separate 14/78 result in [PRIORITIES.md](PRIORITIES.md) counts loss events, and it should remain separate from the 4/13 lineage count.

Run `python3 lineage_sensitivity.py` to regenerate [the table](lineage_sensitivity.csv). Run `python3 audit.py reproduce` for all tests. The [tests](test_lineage_sensitivity.py) check moment constraints, boundaries and limiting cases.
