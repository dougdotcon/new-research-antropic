# TAMESIS I — What can a four-group table tell us about Claude Conjecture 29?

**Statistical resolution, robustness and limits of inference**

Tamesis Research · Douvras Labs · 18 December 2026 · Working paper 0.15

## Abstract

A public conjecture proposes that a predicted two-loop transfer RNA may recognize extended codons. We asked a narrower question. Which differences in the frequency of the predicted structure could the published group sizes detect under a specified multiple-testing procedure?

We reconstructed the four counts in Figure 3a and evaluated all 800 possible count tables with the same denominators. We compared six pairs using conditional closed testing and assessed family error under 14 patterns of equal rates. Only two pairs could ever reach the 5% threshold. For the groups of four lineages each, even complete separation gives a minimum adjusted p-value of 2/35, or 0.05714. Across 2,909 conditional strata, the highest probability of rejecting at least one true equality was 2.109% under the assumed sampling model.

Only the 5 versus 8 nt and 5 versus 9 nt contrasts pass the adjusted threshold. The procedure has no ability to reject the other four equalities at 5%. These results explain why failure to detect differences among the longer groups provides no basis for claiming that they share a mechanism.

## Data and scope

We transcribed the aggregate predictions reported in Figure 3a of the public catalog [1]. Each unit is a reported lineage. We analyzed neither individual sequences nor raw measurements. The outcome is the predicted presence of two loops. The proposed act of decoding an extended codon was not observed in this table.

| Insert length | Two loops | One loop | Total |
|---|---:|---:|---:|
| 5 nt | 0 | 15 | 15 |
| 8 nt | 4 | 0 | 4 |
| 9 nt | 4 | 0 | 4 |
| 15 nt | 1 | 0 | 1 |

We chose the contrasts after reading the source. The group labels refer to insert lengths in nucleotides. The group with 15 nt contains only one lineage. Its length must not be confused with the number of observations in the control group.

---

## 1. Methods

### Conditional comparisons

We treated the denominators as fixed and modeled the counts as independent binomials. Under a common probability within a block of groups, conditioning on its total number of positives makes assignments exchangeable. The weight of a count vector is the product of the binomial coefficients for its groups. We divided by the sum of the weights within that block.

For a two-sided local test, we added the probabilities of all tables with probability no greater than the observed table, including ties. We used exact fractions for decisions. For comparison with earlier analyses, we also applied Holm adjustment to three one-sided comparisons with the 5 nt control [2]. These are different test families.

### Intersection hypotheses

Equality is transitive. Every nonempty intersection of the six pairwise equalities corresponds to a partition of four groups with at least one nonsingleton block. There are 14 such partitions. For two disjoint nonsingleton blocks we doubled the smaller local p-value and capped it at one. For each pair we took the largest local p-value among intersections implying its equality.

This is our conditional variant of a closed-testing approach. Boos and Schmidt [3] use unconditional pairwise tests in their procedure. The distinction matters in small samples. Tarone [4] discusses the role of attainable significance levels for discrete data. We did not apply a modified Tarone correction.

### Exhaustive calibration

With group sizes 15, 4, 4 and 1, there are 16 × 5 × 5 × 2 = 800 count vectors. We recorded the smallest adjusted p-value attainable by each pair across these vectors. We then specified each possible pattern of true equalities. For each pattern, we conditioned separately on the total positives in each block, including singletons.

A family error occurs if any true equality is rejected. For every stratum we summed the weights of tables producing such an error and divided by the total weight. Each pattern accounts for 2²⁴ labeled assignments. The same assignments recur across patterns. They are not new observations.

Under the model, the unconditional family error for any fixed set of rates averages the corresponding stratum rates. Their maximum is therefore an upper bound. This calculation does not account for how investigators selected the groups or chose the outcome.

---

## 2. Results

### Four comparisons cannot cross the threshold

The minimum is taken over every possible assignment with these denominators. The last column counts distinct tables without probability weights. It is not a power estimate.

| Pair (nt) | Observed adjusted p | Minimum adjusted p | Tables at p ≤ 0.05 |
|---|---:|---:|---:|
| 5 vs. 8 | 0.000516 | 1/1,938 | 140 of 800 |
| 5 vs. 9 | 0.000516 | 1/1,938 | 140 of 800 |
| 5 vs. 15 | 0.125 | 1/16 | 0 of 800 |
| 8 vs. 9 | 1 | 2/35 | 0 of 800 |
| 8 vs. 15 | 1 | 1/5 | 0 of 800 |
| 9 vs. 15 | 1 | 1/5 | 0 of 800 |

**Why 8 versus 9 fails even under perfect separation.** With four observations per group, the two equally extreme allocations give a minimum two-sided Fisher p-value of 2/70 = 1/35. The closure includes the intersection of this equality with equality between 5 and 15 nt. The latter pair cannot attain a p-value below 1/16. The two-block adjustment therefore gives at least 2/35. Enumeration shows that this bound is attained. This is specific to the chosen rule.

### Calibration beyond a common rate

| Reference distribution | Errors | Assignments | Conditional rate |
|---|---:|---:|---:|
| All rates equal, 9 positives | 24,986 | 1,307,504 | 1.911% |
| Maximum over all patterns | 17,235 | 817,190 | 2.109% |

The maximum occurs, for example, when the 5, 8 and 9 nt groups share a rate, their combined total is nine positives, and the singleton has zero positives. This is a hypothetical stratum. Checking the global null alone would have missed the higher conditional error rate.

In the separate one-sided family, both 8 and 9 nt versus 5 nt yield a raw p-value of 1/3,876 and a Holm-adjusted value of 0.000774. Both analyses reuse the same controls. Agreement between them does not constitute independent replication.

---

## 3. Interpretation and limits

### What the data can distinguish

All 15 predictions in the 5 nt group are negative. All nine predictions across the longer groups are positive. Despite that separation, the 5 versus 15 nt contrast cannot reach the adjusted threshold because the 15 nt group contains just one lineage. The same limit applies to all three comparisons within the longer groups. These are limits of this procedure with these denominators. They do not establish biological equivalence.

An analysis of a different binary outcome gives a useful counterexample. Suppose that outcome agreed with 23 of the 24 structural predictions. Compare the 8 nt group with the pooled 9 and 15 nt groups. If the sole disagreement occurred in the 8 nt group, the contrast would be 3/4 − 5/5 = −25 percentage points. If it occurred in the 9 nt group, the contrast would be 4/4 − 4/5 = +20 percentage points. The agreement assumption is hypothetical. The source provides no such validation rate.

### Sources of uncertainty

Shared ancestry can invalidate exchangeability. The source describes manual identification in eight of 47 assembled segments [1]. Segments and lineages are different units. No lineage error rate follows from that fraction. The catalog does not provide a complete search history for this analysis. Related work documents ribosomal bypassing in another setting [5]. It cannot establish what occurred here.

The most useful independent review would check the intersection rule, the treatment of ties, and the 17,235 numerator. A separate sample would need documented inclusion criteria and a clear account of independence. Reanalysis of these counts alone cannot establish a genetic discovery.

### What would change the interpretation?

A verified change in lineage counts would require recalculating the attainable thresholds. A dependence structure supported by ancestry data would change the sampling model. Independent observations of decoding across the four groups would address the biological question directly. Additional tests on the same predictions cannot supply that evidence.

### Reproducibility and disclosures

Run `python3 audit.py reproduce` with Python 3.12. Inspect `attainable.csv`, `partial_nulls.csv` and `test_partial_nulls.py`. The project used AI assistance for drafting, software development and verification. External review is pending. No new experimental data or participant records were collected. This working paper makes no claim of peer review or endorsement by Anthropic.

### References

[1] Anthropic. [Claude Conjectures, Genome Gazing 29](https://conjectures.claude.com/genome-gazing/29). Figure 3a and methods. Accessed 17 December 2026.

[2] Holm S. [A simple sequentially rejective multiple test procedure](https://www.jstor.org/stable/4615733). Scandinavian Journal of Statistics. 1979, 6, 65–70.

[3] Boos DD, Schmidt J. [Pairwise comparisons of k binomial responses](https://doi.org/10.1002/sim.70479). Statistics in Medicine. 2026, 45, e70479.

[4] Tarone RE. [A modified Bonferroni method for discrete data](https://pubmed.ncbi.nlm.nih.gov/2364136/). Biometrics. 1990, 46, 515–522.

[5] [High-efficiency translational bypassing of non-coding nucleotides specified by mRNA structure and nascent peptide](https://doi.org/10.1038/ncomms5459). Nature Communications. 2014, 5, 4459.
