# CC29 · Evidence review and request for statistical criticism

**17 December 2026.** This is a retrospective computational audit. No external reviewer has signed off. We welcome independent calculations, especially results that disagree with ours.

## What would count as independent evidence?

The claim of interest is that the proposed two-loop structure allows one extended stretch to encode a single amino acid. An independent replication would need to address that specific interpretation and distinguish it from alternatives. A new article summarizing the same catalog entry is not a second dataset.

| Source | What it supports | Why it does not settle CC29 |
|---|---|---|
| [Anthropic, Figure 3a and limitations](https://conjectures.claude.com/genome-gazing/29) | Association between length groups and predicted loop counts | Original source. The authors acknowledge bypassing and sensitivity to prediction criteria. |
| [Tandem quadruplets, 2000](https://pmc.ncbi.nlm.nih.gov/articles/PMC110719/) | Adjacent four-base decoding events in a different system | The eight-base measurement in the title refers to loop size. Two adjacent quadruplets do not establish one eight-base codon. |
| [Five-base codon study](https://pubmed.ncbi.nlm.nih.gov/12903287/) | Experimental precedent for longer-than-triplet decoding in an engineered system | Different length and context. |
| [Nature Communications, 2014](https://doi.org/10.1038/ncomms5459) | Ribosomes can bypass a stretch of RNA in another system | Establishes an alternative phenomenon. It does not show that bypassing occurs in CC29. |

Targeted web searches covered the catalog title, two anticodon-like loops, extended codons, tandem quadruplets, and translational bypassing. We found no independent direct confirmation in the sources checked. This is a scoped search, not a systematic review or a priority claim.

## External numerical benchmark

The [SciPy worked example](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html) uses a separate 2 × 2 table with rows (6, 2) and (1, 4). Our upper-tail and two-sided calculations reproduce 0.08624708625 and 0.10256410256, respectively. This checks the Fisher implementation against an external reference. It does not validate the choice of sample, the closure algorithm or the biological claim.

## New calibration result

We tested the six two-sided pairwise equalities using our [conditional closed-testing variant](MODELS.md). Under a global null of exchangeable binary labels, hold the four group sizes fixed at 15, 4, 4 and 1. For each total K, all assignments of K positives to the 24 positions have equal probability. We enumerated 800 count tables and weighted them by the product of the four binomial coefficients. This covers 16,777,216 assignments across all totals. Each total is a separate conditional reference distribution.

| Total positives K | Label assignments | At least one raw rejection | At least one closed rejection |
|---:|---:|---:|---:|
| 9, as observed | 1,307,504 | 32,672 (2.499%) | 24,986 (1.911%) |
| 12 | 2,704,156 | 171,340 (6.336%) | 25,480 (0.942%) |

At a nominal 5% per comparison, the largest unadjusted family rejection rate was 6.336% at K = 12. With closure the largest was 1.911% at K = 9 and 15. These are conditional global-null rates, not the probability that any reported finding is false. This audit does not test every configuration of partial nulls or account for retrospective selection. Low rejection rates can reflect discreteness and conservative testing.

## Questions for reviewers

1. Reconstruct the four counts from the original figure. Would the sampling history justify conditioning on the margins? What limits would you place on interpretation?
2. Independently enumerate the six equality tests. Our local test uses probability ordering within a block and Bonferroni when two disjoint blocks are nontrivial. Is the treatment of the intersection hypotheses defensible? This differs from [Boos and Schmidt (2026)](https://doi.org/10.1002/sim.70479), who use unconditional pairwise tests.
3. Check the numerator 24,986 at K = 9 without calling our closure code. Report the table ordering, tie rule and software versions. Flag discrepancies even if they do not change the decision.
4. Review the [interval assumptions](REPLICATION.md), particularly the distinction between unconditional coverage and selecting a separated table after seeing outcomes.

Please use only public aggregate counts. Run an independent implementation first, then compare with [our results](calibration.csv), [enumeration](calibration.py) and [tests](test_calibration.py). Reproduce locally with `python3 audit.py reproduce`. Please report null results and conflicts of interest. No laboratory work or private data are requested.
