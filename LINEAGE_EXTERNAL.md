# Four comparative claims under external scrutiny

18 December 2026 · Secondary analysis of published summaries

## CC22 • A measurable consequence for shark neuroanatomy

[Discepoli et al. (2026)](https://pubmed.ncbi.nlm.nih.gov/42684967/) counted roughly **400 olfactory glomeruli per bulb** in the small-spotted catshark (*Scyliorhinus canicula*). Their comparative analysis used **49 identified receptor genes** for this species and reported approximately 8.5 glomeruli per gene. The rounded numerator gives 400/49 ≈ 8.16. The histology supplies independent anatomical information. The gene denominator depends on the catalogue.

[CC22](https://conjectures.claude.com/genome-gazing/22) suggests an overlooked family dominates shark olfaction. Here is a conditional consequence for that same species. Assume all 49 previously counted genes are functional olfactory receptors, the new family is disjoint, and “most” means a strict majority of distinct functional receptor genes. That requires **at least 50 additional genes**. With the anatomical count held fixed, the revised ratio would be at most about **4.04 glomeruli per gene**. The relative drop is at least **50/99 = 50.5%**, regardless of rounding in the anatomical count. More generally, for an original count of n genes and k additions, the ratio falls by k/(n+k).

This gives a reason to revisit the comparative interpretation even if the glomerular count stands. The size of the change depends on how many candidates qualify. [Syed et al. (2023)](https://doi.org/10.1093/molbev/msad076) studied the established receptor families. CC22 reports 92–98% of combined receptor RNA across eight samples from four species. RNA abundance cannot determine the number of functional genes. We did not assign the multispecies copy-number range to this catshark or assume a fixed mapping between glomeruli and receptor genes. A revised 16-species regression would require the source table and harmonized receptor definitions.

## CC229 • The unit of analysis changes the evidence

[CC229](https://conjectures.claude.com/genome-gazing/229) reports no BRCA1 RNA detections in 84 eligible runs from three frog lineages, with detections in all nine runs from three outgroup genera. The source flags a possible duplicate. Collapsing the reported outcomes to one detection indicator per group leaves complete separation at every level.

| Illustrative unit | Focal negatives | Outgroup positives | Probability of this direction under random labels |
|---|---:|---:|---:|
| Runs | 84 | 9 | 1.04 × 10⁻¹² |
| Runs after removing one putative duplicate | 83 | 9 | 1.15 × 10⁻¹² |
| Genera under the source's updated taxonomy | 7 | 3 | 1/120 |
| Three focal lineages versus three outgroup genera | 3 | 3 | 1/20 |

For a negatives and b positives, the probability of assigning all positives to the b outgroup slots is 1/binom(a+b,b) under exchangeability. The last row mixes taxonomic levels and gives 0.10 if both directions count. These are **sensitivity calculations only**. Related groups share ancestry, sampling differs, and the groups were selected. None of these numbers is a calibrated significance test of gene loss. The major uncertainty concerns shared ancestry and detectability. Removing a single duplicate barely changes this contrast.

[Published work on Xenopus](https://pmc.ncbi.nlm.nih.gov/articles/PMC59770/) supports functional interdependence of BRCA1 and BARD1 in another frog. It leaves open the status of the three focal lineages. The distinct genome evidence in CC229 remains relevant even if RNA runs are correlated.

## CC289 • A large detection contrast with uncertain biological meaning

In the second pooled comparison from [CC289](https://conjectures.claude.com/genome-gazing/289), the ratio of LHB to TSHB matches in deep-sea lizardfishes relative to controls is (2/364)/(88/113) = **0.00706**. The observed ratio is roughly **142 times lower**. Even a hypothetical twofold excess of TSHB copies throughout the focal pool alone would leave a roughly 71-fold contrast under linear scaling. This calculation concerns read matches. Pooling, relatedness, divergence and coverage preclude translating it into a probability of gene loss. The two searches reuse material and cannot be added as separate cohorts.

[Zeng et al. (2026)](https://pubmed.ncbi.nlm.nih.gov/42376857/) found that the remaining FSH–Fshr pathway alone did not sustain female fertility in their zebrafish comparison. This makes simple extrapolation to other fish uncertain. The pooled data do not establish the reproductive mechanism of any focal species.

## CC273 • Expression and joint function remain separate questions

[CC273](https://conjectures.claude.com/genome-gazing/273) reports enrichment of each core gene in mouse vestibular hair cells, yet only **5/139 = 3.60%** of sampled utricle hair cells had detectable RNA for all five plus TMEM274. This six-gene fraction is a lower bound on observed five-gene co-detection. Missing transcripts and the extra gene prevent an upper bound below 100% from this count alone.

[Published Ofcc1 mouse data](https://pmc.ncbi.nlm.nih.gov/articles/PMC3248446/) document survival to adulthood in a single-gene model. CC273 also reports abnormal startle calls in 26/146 lines in one batch (17.8%). This batch proportion cannot be used as a false-positive rate. Neither observation resolves a common function for five genes. The [lineage sensitivity analysis](LINEAGE_SENSITIVITY.md) separately addresses the evidence for repeated loss.

## Decision

Prioritize the species-specific receptor census in CC22 for an external comparison. An independent anatomical count already exists and the consequences of a revised denominator are quantifiable. The other three checks expose limits on inference. None establishes a newly confirmed biological mechanism.
