# Can a single recurrence rate predict shared detections?

**18 December 2026 · v0.17 · Retrospective external benchmark**

[Follow-up in v0.18](TRANSFER.md) · The advantage did not carry over to the rice study.

A stable recurrence rate predicted gene overlap reasonably well in an independent plant experiment. Its advantage over a simple alternative depended on the calibration sample. In *Epistylis*, two different models reproduce the same totals. The evidence leaves the biological explanation open.

## What evidence was available?

| Source | What it contributes | Limitation |
|---|---|---|
| [Anthropic CC1, Figures 1–2 and other centers](https://conjectures.claude.com/genome-gazing/1) | 822 targets, 75% primary detection, 302 external detections in Wuhan, 117 of 283 clusters represented | We could not locate the intersection of the two detection lists in the summaries. Cluster coverage measures a different quantity. |
| [NCBI PRJNA1288714](https://www.ncbi.nlm.nih.gov/bioproject/1288714) and [Wuhan SRR6486645](https://www.ncbi.nlm.nih.gov/sra/SRR6486645) | Accessions identified by CC1 | The public reads alone do not identify the exact 822-member panel. [Jiang et al.](https://pubmed.ncbi.nlm.nih.gov/36912756/) label the Wuhan RNA sample *Epistylis* sp. We cannot assume identical species or sample composition. |
| [Sakai et al., Plant Methods 14, 10 (2018), Methods and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5797369/#Tab1) · [DOI](https://doi.org/10.1186/s13007-018-0275-x) | Six libraries from the same *Arabidopsis* cotyledon RNA sample with observed pairwise overlaps against one reference | A technical comparison with one biological source. It tests a statistical prediction in another organism. It cannot establish ciliate splicing or translation. |

We selected this paper because it reports both margins, the common count, and the annotated universe. The analyses use [published counts](overlap_data.csv). We did not reprocess raw reads. The plant study counts genes with at least one qualifying read pair. CC1 requires two matching reads. Only the overlap relationship transfers between these settings.

## Test 1 · Predict counts left out of calibration

Let A = 17,446 detections in the 5 ng reference, B the comparison count and K the observed intersection. The study considered N = 33,602 annotated genes. Three conditional predictions use the observed margins.

- **Uniform selection** gives A × B / N. This is a weak baseline because many annotated genes may be silent in this tissue.
- **Stable recurrence** gives B × K₀ / B₀. Under a common detectable pool with independent, uniform selections within that pool, the implied pool size is A × B₀ / K₀. This tests one implication of the [v0.16 model](CONJECTURES.md), allowing detection rates to change freely.
- **Smaller-set baseline** gives min(A,B) × K₀ / min(A,B₀). It assumes a constant fraction of the smaller set recurs.

Use the first nonreference column (100 pg) for calibration. It has B₀ = 19,266 and K₀ = 15,704. All columns were visible before analysis. We excluded the calibration column from mean absolute error (MAE). Predictions are rounded for display.

| Comparison | B | Observed K | Uniform | Stable recurrence | Smaller-set baseline |
|---|---:|---:|---:|---:|---:|
| 75 pg | 19,539 | 15,880 | 10,145 | 15,927 | 15,704 |
| 50 pg | 18,485 | 15,317 | 9,597 | 15,067 | 15,704 |
| 25 pg | 16,829 | 14,312 | 8,738 | 13,718 | 15,149 |
| 10 pg | 15,936 | 13,748 | 8,274 | 12,990 | 14,345 |
| **MAE in genes** | | | **5,625.92** | **412.22** | **499.10** |

**Counterevidence.** The stable model underpredicts overlap by 758 genes at 10 pg. When 10 pg supplies the calibration instead, it loses to the smaller-set rule by 682 versus 489 genes of MAE. It wins in four of [five rotations](anchor_results.csv). All contrasts reuse the reference, so counting wins as independent trials would be misleading.

The implied pool varies from 20,223 to 21,466 genes. The 75 pg comparison alone contains 21,105 distinct genes across the two samples. A literal common pool must cover at least that many. The 10 pg point estimate falls short by 882 genes. This discrepancy cautions against interpreting an effective pool estimate as a physical gene count. Sampling variation and heterogeneous expression can affect the estimate.

### Source arithmetic

Table 1 prints 98.8% at 75 pg. The listed intersection gives 15,880 / 17,446 = 91.02% of the reference and 15,880 / 19,539 = 81.27% of the comparison. The 25 and 10 pg percentages match the smaller denominator, yielding 85.04% and 86.27%. Against the reference they are 82.04% and 78.80%. We retained the printed percentages for traceability and used integer counts throughout. The source of the discrepancy remains unresolved.

## Test 2 · Can a model without a permanently undetectable class fit CC1?

Yes. Let the positive rate L vary continuously across targets according to a gamma distribution with shape k and scale s. Conditional on L, counts are independent Poisson draws at relative depths 1 and r. The probability of missing the two-read threshold at depth t is

    M(t) = (1 + st)^(-k) × [1 + kst/(1 + st)].

Fit 1 − M(1) = 0.75 and 1 − M(r) = 302/822. With u = 1 + (1+r)s, the probability of missing both is M(1+r) + r k(k+1) s² u^(-k-2). Inclusion–exclusion gives the expected shared count.

| External depth scenario | Uniform selection | Two classes, v0.16 | Continuous rates |
|---|---:|---:|---:|
| 13 million | 226.5 | 288.2 | 278.0 |
| 16 million | 226.5 | 266.1 | 258.8 |

Both fitted models use both margins. These are expected counts at two plausible depths, with no confidence limits. The two models' predictions overlap across depth scenarios. The previously quoted 266–288 is specific to the two-class assumption. A positive association could arise even if every target has a positive rate.

**Next discriminating evidence.** Obtain the published panel identifiers, exact depth and paired detection counts by cluster. Compare the shared count with predictions at the actual depth while allowing correlated targets. A third independent library with the same panel would test whether the fitted rates generalize without fitting its marginal count. Until then the number of recurring CC1 targets is unknown.

## Reproduction

Run `python3 audit.py reproduce` or `python3 overlap.py` for this analysis alone. The [implementation](overlap.py) uses the Python standard library. The [tests](test_overlap.py) include expected values independently checked by integrating the product of the two Poisson survival functions against the fitted gamma density with SciPy.

[Plant results](overlap_results.csv) · [Calibration sensitivity](anchor_results.csv) · [CC1 fitted parameters](cc1_rates_results.csv)
