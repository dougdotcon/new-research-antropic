<div align="center">

# Tamesis · Statistical Audit

**Which biological claims survive a change in assumptions?**

[![Case study](https://img.shields.io/badge/Case_study-CC152-087b6c?style=flat-square)](https://conjectures.claude.com/genome-gazing/152)
[![Python](https://img.shields.io/badge/Python-3.12-3557bc?style=flat-square&logo=python&logoColor=white)](#reproduce-the-audit)
[![Dependencies](https://img.shields.io/badge/Dependencies-standard_library-102740?style=flat-square)](audit.py)
[![Test suite](https://img.shields.io/badge/Test_suite-161_checks-087b6c?style=flat-square)](audit.py)
[![Version](https://img.shields.io/badge/Version-0.37-3557bc?style=flat-square)](PORTFOLIO.md)

[Empirical evidence](EMPIRICAL.md) · [Working paper](MANUSCRIPT.md) · [Findings](#what-the-data-show) · [Request for criticism](CRITIQUE.md) · [Roadmap](#where-the-research-goes-next) · [Methods](#how-we-ran-the-audit) · [Quick start](#reproduce-the-audit) · [Use your own counts](#audit-another-table) · [Results](REPORT.md)

</div>

Tamesis is a small Python toolkit for checking statistical claims based on two groups. Our first case study revisits [Figure 3a of Claude Conjecture 29](https://conjectures.claude.com/genome-gazing/29). We ask how strongly the published counts support an association and which assumptions drive that result.

## Research update · v0.37

**CC25 and CC152 are both paused.** We found no independent human evidence distinguishing the proposed LINC03112 peptide from the overlapping product. CC25 reached the three-review stopping threshold. We will screen for new evidence while consolidating the CC29 paper. [Review and reopening criteria](RESEARCH_ROUND_037.md)

## Research update · v0.36

A new MC38 report measures overlap between two reference stocks. Its denominator differs from the one used to compare tumor groups in CC290. We verified the reported overlap and kept the ancestry question open. [Evidence and limits](RESEARCH_ROUND_036.md)

## Research update · v0.35

The 13 entries without coordinates in the frontal cortex atlas encode products of 60–136 amino acids. None fits the proposed 42-codon product as a standalone entry. Their locations remain unknown. [Interpretation and limits](RESEARCH_ROUND_035.md) · [Results](atlas_lengths.json)

## Research update · v0.34

**CC152 is paused** after three reviews without a comparable parental-origin table. **CC25 remained active at this stage** after a new check of the frontal cortex atlas. None of the 4,801 mapped candidate rows overlapped LINC03112. Thirteen rows lacked coordinates. This limits what the atlas can tell us about the peptide. [Current decisions and sources](RESEARCH_ROUND_034.md) · [Aggregate results](atlas_coverage.json)

## Research update · v0.32

We are consolidating the [CC29 working paper](MANUSCRIPT.md) and screening CC152 and CC25 for independent evidence. After three completed reviews without progress, we pause a line until relevant evidence appears. [Decisions for all 13 routes and reopening criteria](RESEARCH_ROUND_032.md) take precedence over earlier rankings.

## Research update · v0.31

CC152 asks two distinct questions. Korean data suggest that duplications cluster in the same regions seen in Iceland, but the Korean calls lack parental assignments. We reproduced the 35.1-fold enrichment from six hotspot and eight flanking sites and tested how sensitive it is to excluding hotspot calls. All six are medium-confidence calls. [Evidence and assumptions](RESEARCH_ROUND_031.md) · [Sensitivity table](korea_hotspots.csv)

## Research update · v0.30

In a public CC233 reanalysis, 7 of 10 sleepers had positive scores after adjustment. An exploratory analysis found 8 of 10. Counting signs alone gives one-sided probabilities of 0.172 and 0.055 under independent fair signs. The reports use additional information about score magnitudes. The source of the MRI signal remains unresolved. [Evidence and assumptions](RESEARCH_ROUND_030.md) · [Results](sleep_signs.csv)

## Research update · v0.29

Could participant selection explain the CC233 slope gap? With fixed individual values and equal weights, the gap requires a span of at least 2.17 or 2.90, depending on overlap. Unequal weights can change that conclusion. A separate control analysis also found shared MRI phase variation across tissues on one scanner. [Evidence and assumptions](RESEARCH_ROUND_029.md) · [Results](sleep_composition.csv)

## Research update · v0.28

The public sleep dataset lists 16 participants. At least 11 of the 12 sleepers in the two-night report must overlap with the 15-person CC233 analysis. Overlap with the three-person group behind the 0.48 estimate could range from zero to three. [Evidence and assumptions](RESEARCH_ROUND_028.md) · [Overlap bounds](sleep_overlap.csv)

## Research update · v0.27

A public report on CC233 gives a held-out slope of 0.011, with a 95% interval of −0.048 to 0.090, on the same sleep dataset. Relative to the fixed 0.48 reference, the interval spans −10.00% to 18.75%. The report does not establish independent cross-scanner replication. [Evidence and limits](RESEARCH_ROUND_027.md) · [Calculation](research_round_027.py)

## Research update · v0.26

A public report on CC233 found that the time used to align EEG and MRI strongly affected recovery of an added signal. The same report leaves the natural signal uncertain. For CC152, we calculated how many traced labels would have to change to erase the observed contrast. [Research notes and sources](RESEARCH_ROUND_026.md) · [Reproducible calculations](research_round_026.py) · [Monitoring](MONITORING.md)

## Evidence review · v0.25

Six reviewers covered the 13 shortlisted routes. This round used published aggregate counts and primary literature. It produced conditional statistical results and identified unresolved questions. No new biological mechanism has been confirmed.

| Routes | Outcome | Review |
|---|---|---|
| CC152 | A reversal requires at least a 23.37-fold interaction in realized tracing ratios under the stated assumptions. External indel cohorts lack the matching regional contrast. | [Tracing](TRACING.md) · [External cohorts](ORIGIN_EXTERNAL.md) |
| CC233 | The phase contrast survives a worst-case covariance check. The held-out frontal coefficient fell 79.2% with an alternative spatial model. | [Sleep signals](SLEEP_EXTERNAL.md) |
| CC281, CC25 | The pooled CC281 difference has a lower bound of approximately 2.66 percentage points under explicit rounding and denominator assumptions. CC25 pooled footprints allow zero to 47 study-level wins. | [RNA and peptide evidence](PEPTIDE_EXTERNAL.md) |
| CC273, CC22, CC229, CC289 | Comparative counts remain sensitive to taxonomic units, definitions and detection. | [Comparative review](LINEAGE_EXTERNAL.md) |
| CC161, CC290 | Geographic co-occurrence and sample groupings leave source attribution unresolved. | [Provenance review](PROVENANCE_EXTERNAL.md) |
| CC1, CC4, CC29 | External observations and precedents leave the proposed decoding mechanisms unconfirmed. | [Genetic information review](ALPHABET_EXTERNAL.md) |

The leading near-term question is whether an independent cohort reports comparable CC152 regional counts and parental assignments. We also retained CC233 for independent scanner evidence and CC281 for donor-level summaries. [Portfolio and previous ranking](PORTFOLIO.md) · [Tracing scenarios](tracing.csv) · [Cross-route arithmetic tests](test_cross_route.py)

Run `python3 audit.py reproduce` to regenerate the numerical outputs and execute the test suite. These checks verify arithmetic and implementation under stated assumptions. They do not validate the underlying biological measurements.

## Genome Gazing · v0.24

We screened **270 titles**, retrieved **256 summaries** and scored **13 finalists** for an audit using published counts. CC152 leads under the current rubric. CC233 takes first place if we lower the evidence-quality rating for CC152 by one point.

**CC152 finding.** The 41 maternal calls already exceed half of the 78 sites in the reported regions. The comparison with other regions depends on unassigned sites. [See the exact bounds](ORIGIN.md).

| Audit | Priority | Main question |
|---|---:|---|
| CC152 | 83.75% | Does missing parental origin change the result? |
| CC233 | 80.00% | Do controls isolate a direct neuronal signal? |
| CC273 | 78.75% | How does shared ancestry affect inference? |
| CC25 | 75.00% | Does conservation imply a functional peptide? |

[Full ranking and scope](PORTFOLIO.md) · [Catalog coverage](catalog_screen.csv) · [Sensitivity results](origin_sensitivity.csv) · [Standing review practice](PORTFOLIO.md#standing-review-practice)

## CC273 dependence sensitivity · v0.23

An illustrative count model shows how the probability of four or more events can vary with assumptions about dependence. With 13 hypothetical exchangeable outcomes and mean 0.7, the sharp upper bound is 3.77% at zero pairwise correlation and 10.39% at correlation 0.10. These scenarios do not reproduce the original test.

[Methods and independent literature](LINEAGE_SENSITIVITY.md) · [Scenario results](lineage_sensitivity.csv) · [Code](lineage_sensitivity.py)

## Research priorities · v0.22

Three model reviews informed a weighted ranking of four literature audits. **CC273 ranks first at 78.75%**. CC22 and CC1 can exchange places when weights change. Scores express research priority, without estimating the probability of a discovery.

[Decision and model reviews](PRIORITIES.md) · [Scores](route_scores.csv) · [CC273 calculations](cc273_audit.csv) · [Code](route_priority.py)

## How far do the published measurements extend? · v0.21

An independent *Paramecium* study reported low intron retention for more than 87% of an eligible subset. Only 26,123 of 39,715 introns met its coverage criterion. Under the stated interpretation, the minimum whole-set fraction is 57.23%. A separate human study found substantial disagreement among eight tools. Neither study directly validates CC1.

[Read the evidence review](EVIDENCE_LIMITS.md) · [Reported counts](evidence_data.csv) · [Calculated bounds](evidence_results.csv) · [Code](evidence_audit.py)

## Which CC1 measurement matters? · v0.20

Once we fix 302 detections, all three models give the same distribution for cluster coverage if target labels are exchangeable relative to the clusters. **The missing measurement is the number of targets detected in both libraries.** We derived its conditional distribution under each model and reviewed the separate 32-library comparison.

[Research method and proof](METHOD.md) · [Paired predictions](paired_predictions.csv) · [Wider comparison](wider_results.csv) · [Tests](test_discrimination.py)

## Returning to Epistylis · v0.19

The Wuhan library detected **302 of 822 targets across 117 of 283 clusters**. How surprising is that coverage under uniform sampling? The answer depends on the sizes of the clusters. We derived and independently checked two conditional bounds. The actual size distribution remains unknown.

[Read the proof and limitations](CLUSTERS.md) · [Published counts](cluster_data.csv) · [Size caps](cluster_results.csv) · [Singleton counts](singleton_results.csv) · [Exact checks](test_cluster_bounds.py)

## Testing a fixed prediction in two more studies · v0.18

The earlier advantage did not generalize. With the calibration held fixed, reversing one Arabidopsis pair changed the absolute error from **65 to 1,644 genes**. Across three comparisons of adjacent rice stages, a rule based on the smaller set had a mean absolute error of **621 genes**, compared with **2,489** for the original directional rule. The pairs share samples.

[External transfer test](TRANSFER.md) · [Source counts](transfer_data.csv) · [Predictions](transfer_results.csv) · [Study errors](transfer_errors.csv)

## Testing recurrence against published measurements · v0.17

In a six-library *Arabidopsis* experiment, a stable recurrence rate predicted the number of shared genes with a mean absolute error of **412 genes**, compared with **499** for a simpler rule and **5,626** for uniform selection. The simpler rule won when we calibrated on the lowest-input library. These comparisons share one biological sample.

For *Epistylis*, a continuous model fits the same published totals as our two-class model and predicts **259–278** shared targets at the two depth endpoints. The actual intersection remains unknown. The totals alone cannot establish a permanently undetectable class.

[External benchmark and limitations](EXTERNAL_OVERLAP.md) · [Original counts](overlap_data.csv) · [Predictions](overlap_results.csv) · [Sensitivity analysis](anchor_results.csv) · [Code](overlap.py)

## Four conjectures · v0.16

**How many RNA targets recur across two libraries?** Among 822 targets, the external study detected 302. Random selection predicts about 227 shared hits. A model in which some targets are consistently easier to detect predicts 266–288. The published totals leave the overlap unresolved.

[Compare CC1, CC22, CC273 and CC29](CONJECTURES.md) · [Published inputs](conjecture_data.csv) · [Calculated results](conjecture_results.csv) · [Python analysis](conjectures.py)

## External evidence · v0.15

In a published ciliate proteomics study, 226 proteins were classified as frameshift products. Six had a peptide spanning a reported site. A further 81 had coverage on both sides. This distinction separates evidence for a protein from evidence at a specific location. These data concern a different mechanism and cannot validate CC29 directly.

![Peptide coverage in 226 classified proteins](coverage.svg)

[Read the empirical comparison](EMPIRICAL.md) · [Trace the 14 published counts](empirical_counts.csv) · [Recompute the results](empirical.py)

## Research brief

**The predicted feature appears in every longer group.** All four 8 nt lineages have two predicted loops. So do all five lineages with 9 or 15 nt inserts. None of the 15 controls do. The table separates the longer groups from the 5 nt controls, but it cannot tell us what is unique to 8 nt.

| Evidence | What we learned | What remains open |
|---|---|---|
| Published counts | We reproduced the arithmetic by two methods. | How many observations are independent? |
| New exclusion analysis | With ten independent controls, retaining two independent 8 nt lineages gives an adjusted p of 0.0455. Retaining one gives 0.2727. | How many lineages in each group relied on manual identification? |
| Biological interpretation | The data describe a predicted structure. | Whether a ribosome reads an extended sequence as one codon remains unresolved. |

### What changed in v0.14

**Four of six comparisons can never reach 5% under our two-sided closure rule with these group sizes.** Even complete separation between the two groups of four yields an adjusted p-value of at least 2/35. The largest conditional family error across 14 patterns of true equalities was 2.109%, higher than the global-null maximum of 1.911%. These are model-based limits. They do not imply equivalence or validate the proposed mechanism.

[Read the working paper](MANUSCRIPT.md) · [Attainable values](attainable.csv) · [Partial-null calibration](partial_nulls.csv) · [Comment on the analysis](https://github.com/dougdotcon/new-research-antropic/issues/1)

### What changed in v0.13

**We invite independent statistical review.** The literature provides related observations in other systems. We found no direct independent confirmation of CC29. In a separate calibration exercise, we enumerated all 800 count tables for the published group sizes. The largest conditional family rejection rate under the global null was 6.34% without adjustment and 1.91% with our closed procedure. The maxima occur at different totals.

[Evidence review and questions](CRITIQUE.md) · [Calibration results](calibration.csv) · [Review the code](calibration.py)

### What changed in v0.12

**How precisely can we estimate the difference?** Two simultaneous interval procedures give different lower limits for 8 versus 5. One projects four rate intervals. The other concentrates its error allowance on complete separation. Neither resolves selection bias. We invite independent replication of both calculations.

[Replication checklist and derivation](REPLICATION.md) · [Six intervals](intervals.csv) · [Implementation](intervals.py)

### What changed in v0.11

**The weighting rule matters.** We gradually shifted from equal weight per lineage to equal weight per length category. With up to one or two hypothetical reversals, the best three-block summary stayed the same at all 101 settings. The binary choice depended on whether we prioritized preserving the published table or minimizing the worst loss.

[View the chart and findings](WEIGHTING.md) · [Inspect the grid](weighting.csv) · [Verify the entropy identity](check_weighting.py)

### What changed in v0.10

**Two groups suffice for the observed counts. Three groups are more robust to a single label change.** Keeping 15 nt separate while merging 8 and 9 nt reduces the worst information loss from 0.189 to 0.046 bits per observation. The best grouping changes if we allow three reversals. These are sensitivity scenarios, not additional observations.

[Read the trade-off](COMPRESSION.md) · [Compare the 15 summaries](worst_case.csv) · [Inspect the stress tests](stress.csv)

### What changed in v0.9

**Exact length adds zero bits about the predicted feature once the two groups are known.** Going in the other direction, the feature identifies the exact length in at most 19 of 24 cases on the published table. The shortest description separates 5 nt from the longer groups. Changing the lone 15 nt label would move that category to the control side. This sensitivity check gives no reason to presume an error.

[Read the analysis](INFORMATION.md) · [Information measures](information.csv) · [Description lengths](description.csv)

### What changed in v0.8

**One disagreement can reverse the comparison.** Suppose a separate binary outcome agreed with 23 of the 24 structural predictions. Depending on where the disagreement occurred, the 8 nt group could be 25 percentage points below or 20 points above the other longer groups. We do not know the actual agreement rate.

We enumerated 800 possible count vectors and checked all 150 endpoints with a second method. The next useful evidence is a group-level breakdown of independently observed outcomes alongside the predictions.

[Two counterexamples](IDENTIFICATION.md) · [Exact bounds](identification.csv) · [Optional HiGHS check](check_bounds.py)

### What changed in v0.7

We tested all six pairs and all 15 ways the four groups might share event rates. **The 5 vs. 8 and 5 vs. 9 contrasts survive closed testing.** Whether the three longer groups should share one rate depends on the assumptions we make before seeing the data.

The earlier one-unit result also depends on the test. With one positive observation and 15 negative controls, the one-sided p-value is 0.0625 under Fisher and 0.0237 under Barnard and Boschloo. After a three-test Bonferroni adjustment, both exceed 0.05.

[Read the methods comparison](MODELS.md) · [Six pairs](closure.csv) · [Model weights](partitions.csv) · [Exact tests](exact_tests.csv)

### What changed in v0.6

We examined [42 conditional allocations and 21 additional stress tests](REVIEW.md). The source reports manual identification on eight assembled segments, including three longer-group lineages. We tested what happens if we exclude those three lineages. The broader comparison retains six positive observations regardless of which three we remove. The 8 nt result depends on **which group loses observations**. Manual identification is not evidence of a mistake.

[Read the decision memo](REVIEW.md) · [Inspect exact fractions](review_bounds.csv) · [Review the tests](test_review_bounds.py)

## What the data show

The outcome is a **predicted structural feature**. The underlying biological question is whether a ribosome reads an extended stretch of RNA as one codon. These counts alone cannot answer that question.

| Insert length | Two predicted loops | One-sided Fisher p | Holm-adjusted p |
|---|---:|---:|---:|
| 5 nt · shared control | 0 of 15 | — | — |
| **8 nt · primary comparison** | **4 of 4** | **0.000258** | **0.000774** |
| 9 nt | 4 of 4 | 0.000258 | 0.000774 |
| 15 nt | 1 of 1 | 0.062500 | 0.062500 |

The analysis covers 24 lineages across four groups. The primary comparison uses 19. We chose the comparison after reading the published results, so all findings are exploratory.

![Left chart shows the maximum family size falling from 193 to 40, 6 and 0 as independent units fall from four to one. Right chart shows the posterior mean gap falling from 77.5 to 29.8 percentage points as priors concentrate around one half.](sensitivity.svg)

**Left panel.** With 15 independent controls, reducing the 8 nt group from four independent units to two cuts the largest family size for which the 8 nt contrast passes a Bonferroni adjustment from 193 to six. These are hypothetical groupings. We do not estimate ancestry or the size of the original search.

**Right panel.** The estimated gap between groups depends on how strongly the model favors rates near 50% before seeing the data. The observed gap is 100 percentage points. The chart shows posterior means under four different priors.

## How we ran the audit

1. **Trace the counts.** We transcribed the [four rows](fonte.csv) from Figure 3a and checked them against the methods. The source describes manual identification in 8 of 47 assembled segments. Segments and lineages are different units, so that fraction cannot serve as a lineage error rate.
2. **Check the arithmetic twice.** With fixed margins and exchangeable labels, only one of 3,876 allocations puts all four positive observations in the 8 nt group. The [Tamesis runner](auditoria.py) checks the formula against direct enumeration. Its internal registration step happened after we saw the data.
3. **Change the assumptions.** We varied the number of independent observations, reclassified outcomes and added hypothetical missing cases. Adding two negatives to the 8 nt group and four positives to the controls yields 4/6 versus 4/19. The p-value rises to 0.0593 even though the observed gap remains 45.6 percentage points. We have no evidence that those cases were omitted.
4. **Compare rate models.** We integrated binomial likelihoods under a shared rate and separate rates, using the same Beta(r, r) prior for each rate. The Bayes factor for separate rates ranges from 8.34 to 969 across the four priors. It measures relative support for the two rate models. Neither model tests a translation mechanism.
5. **Account for multiple comparisons.** We compared each longer group with the same 5 nt control. Holm and Bonferroni both give 0.000774 for the 8 nt contrast. The public catalog does not identify every comparison considered during discovery, so we cannot estimate a search-wide adjustment.

<details>
<summary><strong>Why does the source report p = 0.001?</strong></summary>

The source describes a narrower comparison of three long-insert lineages with 15 controls that share a similar first loop. Using 3/3 versus 0/15 gives 1/816, or 0.001225, consistent with the reported rounding. The 8 nt comparison uses 4/4 versus 0/15. The two analyses share controls and cannot count as independent replications.

</details>

## Reproduce the audit

Use Python 3.12. The main workflow and chart generation run offline after cloning. The main workflow uses only the standard library. Optional checks use SciPy 1.17.0. The information check also uses NumPy and scikit-learn 1.8.0.

```sh
git clone https://github.com/dougdotcon/new-research-antropic.git
cd new-research-antropic
python3 audit.py reproduce
git diff --exit-code
```

The command checks the archived Tamesis result, rebuilds the analysis tables, writes [REPORT.md](REPORT.md), redraws both charts and runs the test suite. On a clean checkout, the final command should show no changes. Run `python3 -m unittest discover -v` to test the checked-in files without rebuilding them.

## Audit another table

Supply event counts and totals in this order — **A events, A total, B events, B total**. Include the current comparison in the family size. Choose the direction and family before examining results whenever possible.

```sh
python3 audit.py table 4 4 0 15 --tests 3
python3 audit.py table 7 20 3 18 --tests 2 > my-report.md
```

The table command prints a Markdown report with exact tests, a Bonferroni adjustment and prior sensitivity. Use it for small, independent groups with a binary outcome. Paired observations, repeated measurements and clustered samples require a different model. The full reproduction command is specific to CC29.

## Explore the evidence

| Question | Output | Implementation |
|---|---|---|
| Can we reproduce the original six calculations? | [Baseline](resultados.txt) | [Tamesis run](auditoria.py) |
| How sensitive is the result to grouping and label changes? | [139 tables](cenarios.csv) | [Exact tests](sensibilidade.py) |
| What would selective inclusion change? | [60 scenarios](robustez.csv) | [Selection model](robustez.py) |
| How much do the priors matter? | [252 estimates](bayes.csv) | [Bayesian analysis](bayes.py) |
| Which comparisons survive adjustment? | [Three contrasts](contrastes.csv) · [60 sensitivity checks](multiplicidade.csv) | [Multiplicity](multiplicidade.py) |
| What changes if manually identified cases are excluded? | [63 scenarios](review_bounds.csv) | [Exclusion bounds](review_bounds.py) |
| Which pairs differ after closed testing? | [Six pairs](closure.csv) | [Closure](closure.py) |
| Which groups might share a rate? | [Model weights](partitions.csv) | [Partitions](partitions.py) |
| Does the sampling model change the result? | [Exact tests](exact_tests.csv) | [Optional SciPy cross-check](crosscheck.py) |
| Can a predicted feature identify a different outcome? | [75 pairs of bounds](identification.csv) | [Partial identification](identification.py) |
| Does exact length add information? | [Information measures](information.csv) · [125 scores](description.csv) | [Information and NML](information.py) |
| How stable is the two-group summary? | [Worst-case losses](stress.csv) | [Grouping analysis](compression.py) |
| Does weighting change the result? | [Sensitivity chart](weighting.svg) | [Weighted analysis](weighting.py) |
| How were the charts made? | [SVG](sensitivity.svg) | [Renderer](figures.py) |

These files reuse the same published counts. Rows across files overlap. The original scripts and CSV headers retain Portuguese names for compatibility. In the input, `linhagens` means lineages and `duas_alcas` counts predicted two-loop structures.

## Where the research goes next

| Priority | Question | Next decision |
|---|---|---|
| 0 · Establish the link | How closely do predictions track independent outcomes in each group? | Revisit the [bounds](IDENTIFICATION.md) only when the evidence supports a restriction. |
| 1 · Resolve the counts | Which lineages relied on manual identification? | Compare the documented counts with the [exclusion bounds](REVIEW.md). Leave the branch unresolved if the breakdown is unavailable. |
| 2 · Check independence | Do related lineages share a single origin for the feature? | Reassess the effective number of observations in both groups. |
| 3 · Test generalization | Does the contrast recur in a separate sample? | Specify the two contrasts and inclusion rules before viewing new aggregate outcomes. |
| 4 · Assess mechanism | Is there independent evidence of translation? | Evaluate that evidence separately. Additional tests of the same table cannot settle the mechanism. |

### What would change our conclusion?

The most useful next evidence would be a breakdown of manual review and exclusions by group, a documented count of independent lineages and an independent aggregate table evaluated against a prespecified contrast. If you can point to a published source or spot a discrepancy, [open an issue](https://github.com/dougdotcon/new-research-antropic/issues) with the table, assumption and expected result.

### Sources and scope

- [Claude Conjectures, Genome Gazing 29](https://conjectures.claude.com/genome-gazing/29) — Figure 3a and accompanying methods.
- [Anthropic’s program announcement](https://www.anthropic.com/conjectures) — discovery and selection context.
- [Tamesis Discovery Engine](https://github.com/dougdotcon/tamesis-research-archive/tree/1ea3b377963e62648e7751f8bba76f1b3fd8cd9c/06_DISCOVERY_ENGINE/src/tamesis_discovery_engine) — source revision for the four bundled modules.
- [R statistical documentation](https://stat.ethz.ch/R-manual/R-devel/library/stats/help/p.adjust.html) — adjustment methods and references.

Independent computational reanalysis by **Tamesis Research · Douvras Labs**. We used published aggregate counts only. We did not analyze raw sequences or perform laboratory experiments. This project has no affiliation with or funding from Anthropic.
