# CC233 · Does the result survive if only direction is retained?

18 December 2026 · [Starting revision](https://github.com/dougdotcon/new-research-antropic/commit/dded03b6d45ac7b67a676929b72983fbf2041ded) · [Prior analysis](RESEARCH_ROUND_029.md)

## What changed

Two public reports by Andrii Zahorodnii examine the same OpenNeuro ds005127 resource on one 3 T scanner. We followed the citing links from the [12-person report](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58) to the shape analysis and then to the nuisance analysis. Peer review was not verified. We used only published aggregates.

- [Wave shape, December 18, 02:12 UTC](https://sciscape.io/p/811f392803912b89eee6cdb41e55e6054d0fec1c98fa6669783e46b34f8eafb5). Five development participants and ten held-out sleepers, 19 nights, 55,775 NREM volumes. Shape added no detectable information at fixed size. Tracking was inconclusive with the planned epoch split (6/10 positive, one influential night). Splitting by runs gave 8/10. These counts concern tracking, not the separate shape contrast.
- [Nuisance models, December 18, 02:31 UTC](https://sciscape.io/p/a409e39ac55f2b8f8c7a84151a81a68cfc170d1d8be4df9de961cd07f3b85520). Ten held-out sleepers, 19 nights, 122 runs. Adjusting for exterior phase and breathing changed the epoch score from z = 3.60 to 3.13. The reported standardized change of −0.44 missed the removal threshold of −1.96. The adjusted analysis had 7/10 positive and a reported sign-flip p of 0.08. The exploratory residual analysis changed both the predictor and the split, with 8/10 positive and a reported sign-flip p of 0.006. Movement and inflow remain possible contributors.

Both samples may overlap completely. Under the [16-person roster assumption](RESEARCH_ROUND_028.md), two groups of ten share at least four people. Each shares at least nine with the expanded 15-person analysis. We do not pool them. These map scores cannot be converted into the [Anthropic calibration slope](https://conjectures.claude.com/genome-gazing/233). The earlier 98.14% figure is simply (0.59 − 0.011) / 0.59 using rounded estimates from different analyses. It estimates neither bias nor biological signal loss.

## Independent calculation from counts

Assume ten independent participants, no ties and a 50% chance of a positive score under the null. For k positives, sum the binomial coefficients from k through 10 and divide by 1,024. We chose the positive direction for this exploratory sensitivity check. The probabilities are unadjusted and the rows are dependent.

| Comparison | Positive | One-sided tail | With one fewer positive |
|---|---:|---:|---:|
| Tracking by epoch | 6/10 | 0.37695 | 0.62305 |
| Tracking by run | 8/10 | 0.05469 | 0.17188 |
| Adjusted by epoch | 7/10 | 0.17188 | 0.37695 |
| Adjusted residual by run, post hoc | 8/10 | 0.05469 | 0.17188 |

Nine positives would be needed to cross 0.05 under this specific test. Discarding magnitudes can reduce power. The sign counts alone cannot reproduce the authors' sign-flip tests or establish the absence of an effect. No direct cross-scanner comparison was identified. A [linked current-model report](https://sciscape.io/p/9b6f5683a3d8380fb0cc7b1d5a7712e80e21b01155e1ca4cbd63a6c250f47760) was inaccessible and excluded. The priority remains a paired model comparison with the same endpoint and a separate scanner cohort.

[Code](sleep_signs.py) · [CSV](sleep_signs.csv) · [Tests](test_sleep_signs.py). Run `python3 audit.py reproduce`. The tests independently enumerate all 1,024 sign patterns.

## Additional search log

The targeted search was not exhaustive. No additional directly comparable independent counts were verified.

- CC152 · `maternal de novo duplication hotspots clustered mutations Iceland indel parental origin hotspot 2026 maternal age tandem duplications cohort`. [Jónsson et al., September 2017](https://www.nature.com/articles/nature24018) studied 1,548 Icelandic trios. The abstract does not supply the required regional duplication table. Overlap with later Icelandic data is unresolved.
- CC233 · `"sleep" "MRI phase" EEG slow waves neuronal currents independent replication conjecture site:biorxiv.org OR site:pubmed.ncbi.nlm.nih.gov`. [Bailes et al., November 2026](https://doi.org/10.1038/s43587-026-01270-4) studied hemodynamics and CSF in two age groups. The abstract gives no comparable phase-slope denominator. No independence assumed.
- CC281 · `sarcalumenin frameshift human long isoform carrier muscle RNA 2026`
- CC25 · `"LINC03112" peptide translation vertebrates evidence 2026`
- CC273 · `five inner ear hair cell genes repeated loss mammals 2026`
- CC22 · `shark olfactory receptors GPR139 expression 2026`
- CC229 · `spadefoot toads BRCA1 loss 2026`
- CC289 · `lanternfish luteinizing hormone gene loss 2026`
- CC161 · `X11 eukaryote Shenzhen lineage phylogeny 2026`
- CC290 · `MC38 four unrelated tumors cell lines provenance 2026`
- CC1 · `stalked ciliates microexons splicing evidence 2026`
- CC4 · `"23rd amino acid" soil bacteria evidence 2026`
- CC29 · `Claude conjecture 29 insert length decoding frameshift 2026`

The original CC161 and CC29 pages could not be reopened in this pass. Their previous assessments remain unchanged.
