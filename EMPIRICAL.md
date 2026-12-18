# From predicted shifts to measured protein evidence

**External evidence note · 17 December 2026 · Tamesis 0.15**

What fraction of a published set of protein identifications includes a peptide that crosses the proposed change in reading frame? This can be checked in published mass spectrometry data from ciliates. It cannot be answered from CC29 Figure 3a, which reports predicted structures.

We extracted 14 aggregate counts from three primary articles. We did not collect samples, reprocess spectra or match individual records. These studies predate CC29. The first two share a research program and a reference catalogue. The third studies another species. No counts were pooled with CC29.

## 1. The evidence depends on what counts as confirmation

![Six proteins had direct peptide coverage of the reported site, 81 had evidence on both sides without a crossing peptide, and 139 had coverage on only one side.](coverage.svg)

The [2016 proteomics study](https://doi.org/10.1038/srep33020) detected 2,842 proteins in E. octocarinatus. The authors classified 226 as products of +1 programmed ribosomal frameshifting. Their Figure 1 and Results distinguish four mutually exclusive classes.

| Observed evidence | Proteins | Share of 226 |
|---|---:|---:|
| A peptide crosses the site | 6 | 2.65% |
| Peptides on both sides, none crossing | 81 | 35.84% |
| Downstream only | 74 | 32.74% |
| Upstream only | 65 | 28.76% |

Six proteins account for seven covered sites because one protein has two. Counting proteins with either a crossing peptide or observations on both sides yields 87/226 (38.50%). Requiring a crossing peptide yields 6/226 (2.65%). This change in coverage reflects the evidence rule. It is not a false-positive rate. Failure to observe a crossing peptide leaves the local event unresolved by that criterion.

The authors also report that measured fragment masses at the covered sites supported +1 over a competing −2 interpretation. This is a published experimental conclusion, not a new measurement by Tamesis.

## 2. Does the earlier catalogue fraction carry over to measured proteins?

The [earlier genome and transcriptome study](https://doi.org/10.1038/srep21139) identified 3,700 candidates among 32,353 transcripts (11.44%). The later study searched a database with 32,353 protein entries and reported 226 classified products among 2,842 detected proteins (7.95%). The difference is −3.48 percentage points. The two percentages use different units.

**Retrospective benchmark.** If the entries mapped one-to-one, classifications were unchanged and every subset of 2,842 entries was equally likely to be detected, the expected count would be 325.02. Under that artificial reference, the hypergeometric probability of observing 226 or fewer is approximately 1.05 × 10⁻¹⁰. The observed count is 69.53% of the reference expectation.

This is a diagnostic of the uniform-recovery assumption. Detection depends on factors such as abundance and peptide coverage. The matching database sizes do not verify an entry-level crosswalk. A departure from the reference does not identify its cause. Neither 226/3,700 nor 6/226 estimates prediction accuracy. We selected the comparison after reading the articles.

## 3. Independent evidence in a second species

[Lobanov et al. (2017)](https://doi.org/10.1038/nsmb.3330) reported 1,765 putative sites across 1,326 of 6,087 screened E. crassus transcripts. Separately, they reported 13 peptides spanning reading frames with validated mass spectra. The publication identifies the [PXD004333 archive](https://doi.org/10.6019/PXD004333). We used the paper's reported totals. Peptides, sites and transcripts have different denominators. Dividing 13 by 1,765 would not give a validation rate.

**Conclusion.** Two separate reports document peptide evidence for changes of reading frame in ciliates. Neither demonstrates that a single eight-nucleotide codon specifies one amino acid in the system proposed by [Claude Conjecture 29](https://conjectures.claude.com/genome-gazing/29). The result that transfers is methodological. Report predictions, identified products and direct evidence at the relevant site separately.

## Reproducibility

- [Source counts, units, DOI and locations](empirical_counts.csv) · [Computed results](empirical_results.csv)
- Run `python3 empirical.py` and `python3 -m unittest test_empirical -v`. The [code](empirical.py) uses exact integer arithmetic for the hypergeometric tail. The [tests](test_empirical.py) check the count partition, reference fractions, invalid inputs and small populations by direct summation.
- Optional check with SciPy 1.17.0: `scipy.stats.hypergeom.cdf(226, 32353, 3700, 2842)` returns 1.0453539426798183e-10.
- A stronger audit would require a published crosswalk of candidate and measured records with missing measurements distinguished from negative findings. This note makes no priority claim.
