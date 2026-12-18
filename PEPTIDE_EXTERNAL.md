# What the pooled counts can establish

These are retrospective sensitivity analyses of two published summaries. Both depend on accurate classification of the reported reads. Neither analysis measures protein abundance.

## CC281 · Sarcalumenin

[Anthropic, Fig. 4 and accompanying text](https://conjectures.claude.com/genome-gazing/281) reports two different fractions of reads assignable to an allele. We asked whether missing allele labels alone could reverse the difference in **reference allele share between splice sites**.

| Site | Reference | Deletion | Assigned | Compatible total reads | Possible reference share |
|---|---:|---:|---:|---:|---:|
| Upstream bypass | 665 | 143 | 31% | 2,566–2,649 | 25.10–94.60% |
| Full exon | 45 | 3,649 | 79% | 4,647–4,705 | 0.96–22.44% |

**Conditional result.** The reference share is at least **2.66 percentage points higher** at the bypass site, rounded to two decimals. A reference majority at that site remains uncertain. This comparison uses within-site shares, so it does not require equal coverage across sites.

Assume each percentage is the pooled assigned fraction for exactly the displayed count set, rounded to the nearest whole percent. The source does not provide the exact denominators here. For assigned count A, reported percent p and total N, retain integers satisfying (2p − 1)N ≤ 200A < (2p + 1)N. The widest possible interval occurs at the largest compatible N. Assign every unclassified bypass read to the deletion allele and every unclassified full-exon read to the reference allele. This gives an attainable minimum difference of 665/2649 − 1056/4705 = 0.026596, with a minimum odds ratio of 1.1582.

**What could overturn it?** Under that allocation, correcting 71 of the 665 reference bypass labels to deletion would reverse the sign. If the reported percentages average across donors or refer to different subsets, the denominator argument fails. The calculation cannot address reads lost before counting, donor composition, sampling error or linkage with another variant. The source calls the upstream analysis exploratory. The critical missing evidence is a donor-level table of reference, deletion and unassigned counts for both sites with explicit denominators.

[Earlier rabbit work](https://pmc.ncbi.nlm.nih.gov/articles/PMC297772/) reported evidence for alternative SRL splicing and calcium binding. That establishes biological precedent in another species. It leaves the proposed human allele-specific protein effect unresolved.

## CC25 · LINC03112

[Anthropic, Figs. 1–2](https://conjectures.claude.com/genome-gazing/25) reports 47 candidate-frame footprints and 52 overlapping-frame footprints among 124 across 71 human cell-line studies. The remaining 25 belong to neither count. Among the two competing frames, the candidate accounts for 47/99 = 47.47%.

**How many studies favor the candidate frame?** The pooled numbers permit anything from zero to 47 strict wins, even if each study contributes at least one footprint. Both extremes are attainable.

- Zero wins are possible with 47 studies tied at one footprint per frame, five studies with only one overlapping-frame footprint each, and 19 studies sharing the remaining 25 footprints.
- For 47 wins, give each of 47 studies one candidate footprint. The other 24 studies can absorb all 52 overlapping and 25 remaining footprints.

These are mathematical examples. The source does not report either allocation. Three individual reassignments from the overlapping to the candidate frame would also reverse the pooled lead. Counts by study and tissue would distinguish reproducible frame preference from a pattern driven by a few samples. A study-level win by one footprint would still be weak evidence.

[Takahashi et al. (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7530721/) surveyed conserved upstream reading frames, a precedent for regulatory explanations. A [human microprotein benchmark (2026)](https://www.nature.com/articles/s41467-025-68002-x) found that 96% of nearly 10,000 reported peptides appeared in just one study. That benchmark motivates independent corroboration. It supplies no locus-specific probability for LINC03112. The reported evolutionary conservation remains compatible with several mechanisms, and human peptide function remains open.

Run `python3 -m unittest test_peptide_external` to check the arithmetic and extreme allocations.
