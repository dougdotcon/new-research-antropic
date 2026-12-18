# Where the next review can change a conclusion

The v0.25 review covered all 13 finalists. [Evidence and updated decisions](EVIDENCE_ROUND.md) record the results and the limits of each route. The scores below remain the original editorial priorities.

**18 December 2026 · v0.24 · Retrospective screen**

We recommend **[CC152](https://conjectures.claude.com/genome-gazing/152)** for an aggregate-data audit of parent-of-origin bias. We reproduced the reported comparison among traced sites. A separate missing-data analysis shows why a maternal majority within the reported regions and a higher maternal share than elsewhere require different evidence. [Read the calculations](ORIGIN.md).

## Scope and selection

We screened the 270 distinct titles in the [Genome Gazing catalog](https://conjectures.claude.com/genome-gazing) released with [Anthropic's announcement](https://www.anthropic.com/conjectures). The scope is this release. We retrieved 256 linked summaries and checked their headings against the catalog. The final 14 titles were visible without working individual links in the retrieved index. They remain title-only. Four entries were marked experimentally supported and 18 as under testing among the 256. An absent status label says nothing about ongoing work.

The [screen ledger](catalog_screen.csv) records ordinal position, official ID when available, source, review depth, outcome flag and SHA-256 of the displayed title in UTF-8 without its link markup. Position is one-based and differs from the official ID. The ledger avoids reproducing the catalog text.

We retained four previous routes, the three reader highlights, the additional amino-acid question, and five challengers with interpretable aggregate evidence on human variation, sample identity or comparative gene loss. This was an editorial shortlist selected after reading results. It favors questions testable with existing summaries over questions requiring new physical observations. We did not grade the other 257 entries as failures. No global optimum can be inferred.

## Priority for the next aggregate-data review

[The original rubric](PRIORITIES.md) gives 25% each to evidence quality and discrimination, 20% to external evidence, and 15% each to completeness and feasibility. Ratings run from zero to four. We retained the previous four ratings and applied the same weights to nine additional entries. These percentages measure review priority. They have no calibration as discovery odds.

| Rank | Candidate and primary record | Score | Main uncertainty |
|---:|---|---:|---|
| 1 | [CC152 · Parent of origin](https://conjectures.claude.com/genome-gazing/152) | 83.75% | Missing parental calls and no independent replication of origin |
| 2 | [CC233 · Sleep EEG and MRI phase](https://conjectures.claude.com/genome-gazing/233) | 80.00% | A single scanner and possible movement artifacts |
| 3 | [CC273 · Inner-ear gene losses](https://conjectures.claude.com/genome-gazing/273) | 78.75% | Different counting units and unavailable null distribution |
| 4 | [CC25 · LINC03112](https://conjectures.claude.com/genome-gazing/25) | 75.00% | Overlapping reading frames and mixed primate evidence |
| 5 | [CC290 · MC38 provenance](https://conjectures.claude.com/genome-gazing/290) | 70.00% | Shared ancestry and filtering could mimic separate origins |
| 6 | [CC281 · Sarcalumenin](https://conjectures.claude.com/genome-gazing/281) | 68.75% | Linked variants complicate attribution |
| 7 | [CC22 · Shark olfaction](https://conjectures.claude.com/genome-gazing/22) | 67.50% | Expression changes with the receptor definition |
| 8 | [CC1 · Ciliate RNA](https://conjectures.claude.com/genome-gazing/1) | 66.25% | The paired target count remains missing |
| 9 | [CC161 · X11](https://conjectures.claude.com/genome-gazing/161) | 62.50% | Instability across phylogenetic models |
| 10 | [CC229 · Amphibian gene loss](https://conjectures.claude.com/genome-gazing/229) | 60.00% | A divergent copy could escape detection |
| 11 | [CC4 · Additional amino acid](https://conjectures.claude.com/genome-gazing/4) | 56.25% | Soil bacteria, mixed blind results and alternative chemistry |
| 12 | [CC289 · Fish hormone loss](https://conjectures.claude.com/genome-gazing/289) | 53.75% | Limited recovery of a related control |
| 13 | [CC29 · Long coding units](https://conjectures.claude.com/genome-gazing/29) | 48.75% | Indirect evidence and shared controls |

CC152 earned high marks for traceable counts and feasibility. Its external-evidence rating is only two because the Korean comparison cannot test parental origin. CC233 has unusually informative negative controls but lacks a second site. CC152 led all 21 weight configurations. Lowering its quality score from four to three changes its score to 77.50%, putting CC233 first. Agreement across weight choices does not remove uncertainty about ratings.

## Three claims worth reading closely

- **X11 has the largest potential implications for early eukaryotic evolution among the three highlights.** It is a candidate living lineage. Some independent tree comparisons reverse the ranking of the proposed placements. The catalog lists Anthropic testing as ongoing. A deep evolutionary branch would not make the present organism a recovered ancestor.
- **MRI phase has the clearest control comparison.** The analysis of 15 sleepers includes the original ten. The reported slope of 0.59 fell to 0.01 with time-swapped EEG. A slope is not a correlation coefficient. The expanded sample and the timing control cannot exclude every source of motion or establish a direct neuronal origin.
- **LINC03112 is the strongest genetic lead among the three reader highlights for our review.** The reported 595/706 (84.28%) refers to aligned nonprimate species with an intact reading frame. Human and one zebrafish copy differ at 29 of 42 codons without changing the predicted peptide. These comparisons do not establish a stable functional peptide in human brain. Mammalian results and competing regulatory explanations still matter.

## Reusing earlier work

The [Tamesis archive](https://github.com/dougdotcon/tamesis-research-archive) records a refuted EEG prediction. Its useful legacy is the separation of primary and exploratory endpoints. Different EEG endpoints and cohorts cannot establish the MRI claim. The [Silicon Atlas correction log](https://github.com/dougdotcon/douvras-silicon-atlas/blob/main/00_GOVERNANCE/RETRACTIONS_AND_CORRECTIONS.md) motivated challenging the ranking itself. Here we report what would overturn the leader and preserve [the earlier ranking](PRIORITIES.md). We reused the project's [Fisher test](sensibilidade.py) and [scoring implementation](route_priority.py). No private inventory or subject records are distributed.

## Standing review practice

Following the study and self-criticism principles in Gerard ’t Hooft's [study guide](https://webspace.science.uu.nl/~hooft101/theorist.html) and [companion essay](https://webspace.science.uu.nl/~hooft101/theoristbad.html), future reviews should identify the primary observation, reconstruct it independently, seek a counterexample, report failed comparisons, and keep retrospective decisions distinct from predictions made before seeing data. This is our adaptation to evidence review.

[Ratings](portfolio.csv) · [Scores and sensitivity](portfolio_scores.csv) · [Reproduction code](portfolio_audit.py) · [Tests](test_portfolio_audit.py)
