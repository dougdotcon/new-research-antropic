# Coverage, selection and disagreement in published RNA studies

**v0.21 · 18 December 2026 · Retrospective evidence review**

Two independent publications illustrate limits on interpreting RNA measurements. Neither tested the specific *Epistylis* targets in [CC1](https://conjectures.claude.com/genome-gazing/1). We used only reported aggregate counts and did not process sequences.

## 1. What population does the percentage describe?

[Nguyen et al., *Nucleic Acids Research*](https://doi.org/10.1093/nar/gkag063) studied *Paramecium bursaria*. The authors report sufficient counts to estimate intron retention for 26,123 of 39,715 introns in at least one sample. They report that more than 87% of these introns had retention below 0.1 for all samples. The exact count in that category is not given in the text we used.

| Quantity | Count or fraction |
|---|---:|
| Eligible introns | 26,123 / 39,715 = 65.78% |
| Outside the eligible set | 13,592 = 34.22% |
| Smallest integer count above 87% of eligible introns | 22,728 |
| That count as a fraction of all introns | 57.23% |

Assume the reported percentage refers to the same eligible set and to a single classification across samples. If the classifications are correct, the all-intron fraction is at least 57.23%, even if every ineligible intron is outside the low-retention category. The upper bound from this statement alone is 100%. These are identification bounds with unrestricted missing outcomes, without sampling confidence limits.

For illustration, if exactly 22,728 eligible introns were in the low category, 13,016 of the 13,592 ineligible introns (95.76%) would also have to be low for the whole-set fraction to reach 90%. If the eligible low count is higher, fewer are needed. This example does not estimate the missing outcomes. If the reported 87% is a separate proportion in each sample rather than a common set of introns across samples, the lower bound for the joint category does not follow.

The same study reports 479 of 512 significant alternative 3′ splice-site events with a distance not divisible by three. That is 93.55% of the selected events. The other 33 had distances divisible by three. These are predictions about reading-frame consequences, not observations of protein production. The 992 differentially retained introns in 883 genes are a separate count and should not be added to the 512 events.

## 2. Agreement between methods

[David et al., *Genome Biology* (2022)](https://doi.org/10.1186/s13059-022-02789-6) compared eight short-read tools with long-read observations from two matched human specimens. The paper reports that 47.7% of the intron-retention calls in the union were made by only one tool. The remaining 52.3% were called by at least two tools. The authors report Fleiss' kappa of 0.113 and no F1 score above 0.26 in their benchmark.

The long-read comparison is a reference for that study, with its own limitations. The union of calls is not the set of all true retained introns. Agreement alone cannot measure accuracy, and the F1 score cannot be transferred to *Epistylis* or used as an error correction for CC1.

## 3. Consequences for Tamesis

Keep the reported unit, eligibility rule and denominator beside every percentage. Treat repeated calls across tools as dependent unless evidence supports independence. Separate observed RNA signals, predicted reading-frame effects and measured protein production. The independent papers show why these distinctions matter. Neither resolves the missing paired detections in CC1.

## Reproduce

Run `python3 evidence_audit.py` for the [derived values](evidence_results.csv) from the [reported inputs](evidence_data.csv). Run `python3 audit.py reproduce` for the full test suite. The calculations use exact fractions until output. The [tests](test_evidence_audit.py) check rounding, bounds and invalid counts.
