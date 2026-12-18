# Does a recurrence rate travel across studies?

**v0.18 · 18 December 2026 · Retrospective test on two independent publications**

The directional rule from [v0.17](EXTERNAL_OVERLAP.md) came close in one Arabidopsis comparison. Reversing the samples increased its absolute error from 65 to 1,644 genes. A simple rule based on the smaller set performed better in all three rice comparisons. We withdraw any suggestion of a general predictive advantage.

## What we transferred

The [Sakai et al. calibration](overlap_data.csv) stays fixed at 17,446 reference genes, 19,266 comparison genes and 15,704 shared genes. No external overlap enters the predictions. The new articles and their results were visible during study selection. This was a targeted search for reported intersections and both margins, with no preregistration or claim of comprehensive coverage.

For ordered detection counts A and B, predict the size of their intersection K.

| Rule | Prediction | Interpretation |
|---|---|---|
| Forward | B × 15,704 / 19,266 | Fraction of the second set recovered in the first |
| Reverse | A × 15,704 / 19,266 | Same coefficient after swapping the sets |
| Smaller set | min(A,B) × 15,704 / 17,446 | Fixed overlap coefficient |
| Dice | (A+B) × 15,704 / 36,712 | Fixed Sørensen–Dice similarity, added as an exploratory comparator |

The first rule originally had a fixed reference. Transferring it to a new reference assumes the conditional recovery rate stays constant. This is a stronger claim than the original within-study comparison. We use published replicate order and chronological stage order. The reverse column tests how much that convention matters. The coefficient in the reverse column stays fixed, so it does not estimate a separate reverse conditional probability.

## Independent measurements and predictions

| Sample pair | Observed | Forward | Reverse | Smaller set | Dice |
|---|---:|---:|---:|---:|---:|
| Arabidopsis CC1–CC2 | 13,426 | 13,361 | 11,782 | 13,011 | 13,194 |
| Rice OVR1–OVR2 | 21,808 | 19,027 | 20,705 | 21,012 | 20,851 |
| Rice OVR2–OVR3 | 21,699 | 19,275 | 19,027 | 21,012 | 20,101 |
| Rice OVR3–OVR4 | 21,667 | 19,405 | 19,275 | 21,286 | 20,299 |

Values are rounded after calculation. Across the rice pairs, mean absolute errors were **2,489**, **2,056**, **621** and **1,308** genes, respectively. Adjacent pairs share stages. We report each study separately and make no inference from a count of wins.

### Why the apparent success changes

The two original rules reproduce the same calibration count. They agree when B/A equals 19,266/17,446 (about 1.104) for B ≥ A. When B ≤ A the forward rule always predicts 81.51% of the smaller set, versus 90.01% for the smaller-set rule. In all four new pairs more than 90.01% of the smaller set recurred. The Arabidopsis second set was sufficiently large to bring the forward prediction close to the observed intersection. Thus the ratio of set sizes can change the ranking even without a change in biological mechanism.

For unordered pairs we will report symmetric metrics alongside both margins. A directional prediction needs an independently justified reference. The rice results challenge transfer of the original coefficient. Differences in tissue, developmental stage, assay and detection criteria prevent attributing the change to species alone.

## Source audit

- [Arabidopsis central-cell RNA study, Results and Figure 3](https://doi.org/10.1371/journal.pone.0029685). The study reports 13,426 shared loci and 1,028 and 2,965 unique to the first and second replicates. Adding the unique counts gives 14,454 and 16,391 detections and a union of 17,419. The authors flag possible contamination in the first replicate. CC1 and CC2 are their sample labels, unrelated to Anthropic conjecture numbers.
- [Wu et al., rice ovule development, Results and Figure 3](https://doi.org/10.1371/journal.pone.0141613). We used the four stage totals and all three adjacent intersections stated in the text. We excluded the pooled ovule–leaf comparison. The reported leaf total of 24,920 differs from 22,838 shared plus 2,130 leaf-only genes by 48. This discrepancy does not enter the stage calculations.
- [Anthropic Conjecture 1](https://conjectures.claude.com/genome-gazing/1). Neither plant study contains the paired Epistylis target list. These benchmark results cannot establish a ciliate mechanism, validate the Gamma–Poisson predictions or distinguish the two fitted distributions.

## Reproduce

Run `python3 transfer.py` for the two output tables or `python3 audit.py reproduce` for the full suite. The script flags predictions larger than either set instead of silently truncating them.

[Source counts](transfer_data.csv) · [Pairwise results](transfer_results.csv) · [Study errors](transfer_errors.csv) · [Code](transfer.py) · [Tests](test_transfer.py)
