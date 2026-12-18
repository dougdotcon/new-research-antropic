# How many clusters should 302 detections cover?

**18 December 2026 · v0.19 · Exploratory sensitivity analysis of CC1**

[v0.20 review](METHOD.md) · Cluster occupancy tests a shared assumption. It cannot distinguish our three exchangeable models at fixed hit count.

The [Wuhan comparison in Claude Conjecture 1](https://conjectures.claude.com/genome-gazing/1) reports 302 detections among 822 *Epistylis* targets. They represent 117 of 283 similarity clusters. We asked whether unequal cluster sizes alone could make such concentrated coverage common under a uniform draw.

**The four counts do not resolve the question.** Two additional summary statistics could rule out large lower-tail probabilities under this reference model. Either one would suffice if it met the corresponding bound.

| Information about the full panel | Largest possible probability of hitting 117 or fewer clusters |
|---|---:|
| Largest cluster has at most 15 targets | 3.8862% |
| Largest cluster has at most 16 targets | 7.2117% |
| At most 182 clusters have one target each | 4.8934% |
| At most 183 clusters have one target each | 5.2909% |
| No further constraint | 97.5004% |

These are exact worst cases rounded for display. Neither the largest cluster nor the singleton count was available in the CC1 summary we checked. The two constraints are evaluated separately. A larger cap allows a higher probability but does not imply one. The 5% boundary is descriptive and was chosen after seeing the data. We report no confirmatory significance claim.

## What the calculation assumes

The 283 clusters must partition all 822 distinct targets into nonempty, disjoint groups. This mapping needs confirmation because the source refers to related arrays as well as joined sequences. We condition on 302 distinct hits and give every subset of that size equal probability. The outcome is the number of groups hit at least once. It does not count targets shared with the first library. The 117 occupied groups therefore cannot verify the [earlier overlap predictions](EXTERNAL_OVERLAP.md).

**New hypothesis for this project.** Detection probabilities may be correlated within similarity clusters. If the full size histogram puts 117 in the lower tail, unequal target abundance, shared measurement artifacts and biological co-occurrence remain competing explanations. A uniform draw is a deliberately simple reference.

## Why the bounds are sharp

Take two groups of sizes a ≥ b. Hold all choices outside the pair fixed. For k ≥ 1 draws from the pair, the number of subsets hitting just one of them is C(a,k) + C(b,k). Moving one item from b to a increases that count by C(a,k−1) − C(b−1,k−1) ≥ 0. The total number of possible draws from the pair stays fixed. Thus making groups more uneven can only increase the probability of covering at most a given number of groups.

- With a size cap, put one item in each group and concentrate the surplus into as many full groups as possible, leaving at most one intermediate group.
- With a fixed singleton count, leave every other group at size two except for one group containing all surplus. Allowing another singleton permits a further transfer to the largest group.

Both constructions are feasible at the tabulated boundaries. For example, the cap of 15 gives 38 groups of 15, one group of 8 and 244 singletons. With no cap, one group of 540 and 282 singletons produce the largest probability. These are mathematical extremes, not estimated biological distributions.

For group sizes s, the generating polynomial is the product of terms

    1 + y ((1+x)^s − 1).

Sum coefficients of x^302 y^j for j ≤ 117 and divide by C(822,302). The [main implementation](cluster_bounds.py) uses inclusion–exclusion for repeated group sizes. A [separate recurrence](test_cluster_bounds.py) multiplies the nonnegative coefficients directly and checks equality as exact fractions at all four boundary cases. The expected number of represented groups is the sum over groups of 1 − C(822−s,302)/C(822,302).

## What independent research adds

- [Anthropic's report, Methods](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf) describes 1,338 retained reads from 94 arrays selected for full junction coverage. This is a selected analysis from the same research program. It supplies neither an unbiased population rate nor an independent replication.
- [Paramecium bursaria study, Figure 4](https://doi.org/10.1093/nar/gkag063) found adequate coverage for 26,123 of 39,715 introns in at least one sample and reported an association between gene expression and intron retention. This independent ciliate study motivates caution about unequal detectability. Its introns and outcome differ from CC1.
- [Original peritrich genome study](https://pubmed.ncbi.nlm.nih.gov/42789308/) and [NCBI project](https://www.ncbi.nlm.nih.gov/bioproject/1288714) provide provenance for the species and primary data. Reusing the underlying samples does not create another independent cohort.

## Next evidence and reproduction

The most useful public summary would be a table of cluster size versus number of clusters for the original 822 targets, including zero-hit groups. Its counts must sum to 283 and its size-weighted counts to 822. If the groups overlap or refer to different units, discard this partition model. A separate paired detection table is still needed for the cross-library question.

Run `python3 cluster_bounds.py` for the [cap scan](cluster_results.csv) and [singleton boundaries](singleton_results.csv) using the [published counts](cluster_data.csv). Run `python3 audit.py reproduce` to include the cross-checks. No raw sequence data were analyzed.
