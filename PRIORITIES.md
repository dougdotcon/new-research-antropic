# Research priorities

**v0.22 · 18 December 2026**

Four literature-based routes were assessed for the next round of Tamesis research. The percentages are priority scores out of 100. They express a judgment about the value of reviewing existing evidence. We have no calibrated probability of making a genetic discovery.

[Expanded comparison in v0.24](PORTFOLIO.md) · The ranking below covers the original four routes.

## Decision

| Rank | Route | Priority score | Weight sensitivity | Next question |
|---:|---|---:|---:|---|
| 1 | CC273 · Mammalian co-loss | 78.75% | 77.50–80.00% | How sensitive are reported thresholds to changes in classification and denominators? |
| 2 | CC22 · Receptor expression | 67.50% | 65.00–70.00% | How does the conclusion change with the set of receptors included? |
| 3 | CC1 · RNA detection | 66.25% | 65.00–67.50% | What can the reported margins establish about recurrence? |
| 4 | CC29 · Evidence for long coding units | 48.75% | 46.25–51.25% | Which observations support each stage of the claim? |

These are routes for reviewing published evidence. They are not laboratory plans. CC22 and CC1 can exchange places under small changes in weights. The first-ranked route stayed first in the 21 weight configurations tested. Other plausible ratings or a different set of routes could change the ranking.

## How the models were coordinated

Three separate model sessions reviewed the route options without editing the repository. We used their recommendations as critiques of the evidence.

| Model | Assigned review | Main contribution |
|---|---|---|
| GPT-6.3 Astra | Evidence review | Favored CC273 for an immediate audit of reported counts and thresholds. |
| GPT-6.2 Sol | Statistical review | Proposed a weighted rubric and distinguished priority scores from discovery probabilities. |
| GPT-6 Sol | Adversarial review | Favored CC1's missing paired count as a potential discriminator and flagged reused evidence. |

The final ratings are editorial judgments made for this report. The model sessions provide no independent biological evidence. Their disagreement about CC1 is recorded above. The sensitivity test varies weights only, keeping the ratings fixed.

## Scoring

Each dimension is rated from 0 to 4. A higher value means stronger support for prioritizing the review. We use 0 for absent evidence, 1 for weak support, 2 for partial support, 3 for usable support and 4 for strong support on that dimension.

| Dimension | Weight | Interpretation |
|---|---:|---|
| Evidence quality | 25% | Traceability and clarity of the reported observations |
| Ability to distinguish explanations | 25% | Whether the available comparison can challenge a competing explanation |
| External evidence | 20% | Availability of a separate cohort or assessment, with shared authorship and selection considered |
| Public summary completeness | 15% | Availability of the reported counts and denominators needed for an audit |
| Feasibility | 15% | Ability to complete a bounded review using available summaries |

The score is the weighted sum of the ratings divided by four. The [ratings](route_ratings.csv) are explicit judgments, not measured probabilities. We moved five percentage points between each ordered pair of weights and kept the total at 100%. The range in the decision table covers those 20 variants and the original weights. See [scores](route_scores.csv) and [code](route_priority.py).

| Route | Quality | Distinguish | External | Completeness | Feasibility |
|---|---:|---:|---:|---:|---:|
| CC273 | 3 | 3 | 3 | 3 | 4 |
| CC22 | 3 | 2 | 2 | 3 | 4 |
| CC1 | 3 | 3 | 2 | 2 | 3 |
| CC29 | 2 | 2 | 1 | 2 | 3 |

### Reasons for the ratings

- [CC273](https://conjectures.claude.com/genome-gazing/273) reports separate genomes outside the discovery alignment and a prespecified threshold. The summary provides usable counts. The separate genomes remain part of the same research program. The published null expectation alone cannot reconstruct the reported tail probability.
- [CC22](https://conjectures.claude.com/genome-gazing/22) includes a blind fifth-species comparison and a sensitivity analysis to receptor definitions. The expression measurement does not establish receptor function. The unit and source of each sample matter.
- [CC1](https://conjectures.claude.com/genome-gazing/1) reports an external library, but the paired overlap for the same target panel remains unavailable in the summaries reviewed. [Our earlier analysis](METHOD.md) shows why the margins cannot settle the competing models.
- [CC29](https://conjectures.claude.com/genome-gazing/29) relies on multiple kinds of indirect evidence. [Our comparison](CONJECTURES.md) used a different biological process. It cannot validate the proposed decoding mechanism.

[v0.23 follow-up](LINEAGE_SENSITIVITY.md) explores sensitivity to dependence in a hypothetical count model.

## Immediate audit · CC273

The [source](https://conjectures.claude.com/genome-gazing/273) reports four of 13 affected lineages with at least three losses outside the original alignment. It reports a matched-null mean of 0.7 and P = 0.009. The mean alone gives only the bound P(X ≥ 4) ≤ 0.7/4 = 17.5% for a nonnegative count X. The lower bound is zero. Both endpoints are possible given that mean alone, using distributions on {0,1} and {0,4}, respectively. If 0.7 is rounded, the bound changes. The source's P value cannot be verified from the mean alone.

A separate comparison reports 14 of 78 joint losses outside placentals, or 17.95%, below the source's 25% rejection line. At fixed total, six reclassifications would bring the count to 20/78 = 25.64%. If instead each added observation is a joint loss, eight additions are required, giving 22/86 = 25.58%. These scenarios test sensitivity. They do not establish that any observation was misclassified.

The lineage and loss-event denominators answer different questions. Related species can share evolutionary history. [Felsenstein's comparative-method paper](https://doi.org/10.1086/284325) explains why phylogeny matters for comparisons. We make no independence assumption for a binomial significance test here.

## What could change the decision?

A published matched-null distribution and consistent event-level summaries would make the CC273 comparison more auditable. A paired CC1 summary from an independently selected panel could raise CC1's priority. A change in the review criteria can also change the ranking. Evidence for a new biological mechanism remains unconfirmed.

Run `python3 route_priority.py` to regenerate [priority scores](route_scores.csv) and the [CC273 calculations](cc273_audit.csv). Run `python3 audit.py reproduce` for the complete test suite.
