# Four conjectures and one missing count

**18 December 2026 · Exploratory analysis of published summaries**

[Update in v0.17](EXTERNAL_OVERLAP.md) · A continuous model also fits both totals. The two-class predictions below are model-specific.

The strongest next test concerns the number of RNA targets detected in both *Epistylis* libraries. We chose this comparison after reading the reported totals. All calculations below use [transcribed inputs](conjecture_data.csv). Run `python3 audit.py reproduce` to regenerate [the results](conjecture_results.csv) and run the tests. No raw reads were processed.

## CC1 · Do the same targets recur?

[Claude Conjecture 1](https://conjectures.claude.com/genome-gazing/1) proposes that stalked ciliates assemble codons from unusually short exons. Figures 1b and 2b and the cross-center analysis report a common panel of 822 targets. Detection required at least two matching reads. The first library yielded 75% at 40 million reads. The Wuhan library yielded 302 hits (36.74%). The source gives a range of 13–16 million reads across four external libraries. We use both endpoints because the exact Wuhan depth is unclear.

**Our hypothesis** is that some targets remain easier to detect across libraries. This would produce more shared hits than independent random selections with the same totals.

| Model | Use of the data | Mean number shared |
|---|---|---:|
| Random selections | Condition on the reported marginal rates | 226.5 |
| Stable detectable subset, 13 million reads | Fit both rates | 288.2 |
| Stable detectable subset, 16 million reads | Fit both rates | 266.1 |

### Why consider a stable subset?

For a Poisson count with mean m, the probability of at least two reads is q(m) = 1 − (1 + m) exp(−m). If every target has the same rate, calibrate m from the primary proportion and scale by the depth ratio r. Assuming nearest-percent rounding gives 613–620 primary hits. Across the depth and rounding endpoints, 822 q(rm) gives **177.3–243.3 expected external hits**. Matching the observed 302 in expectation would require 18.9–19.2 million reads under these assumptions. These ranges describe means, without sampling intervals.

There is a mathematical reason for this discrepancy to point toward variation. As a function of p = q(m), the derivative of q(rm) with respect to p is r² exp((1−r)m). For 0 < r < 1 it increases with m. By convexity, a common rate gives the lowest expected detection at reduced depth for a fixed mean primary probability, provided each target's rate scales by the same factor.

For a concrete alternative, let a fraction f have a common positive rate and the rest have zero rate. Solving f q(m) = 0.75 and f q(rm) = 302/822 gives f from 0.786 to 0.851. With independent sampling conditional on class, expected overlap is 302 q(m). This fit uses both totals. The overlap remains untested. The zero-rate class is a modeling convenience.

**What would change our view?** An overlap near 227 would weaken this particular stable-subset model. A count near 266–288 would favor its prediction over random selection. Neither range is a decision threshold. From marginal counts alone, overlap could be anywhere from 93 to 302. The reported 117 of 283 clusters describe external coverage, a different quantity. Related targets, sample composition, and technical differences can also produce apparent recurrence. The next data request is the paired detection table, exact depth, and cluster-level counts for uncertainty estimates.

As a separate sensitivity check, we pooled the observed and expected stop counts in Figure 3b after omitting each species in turn. Ratios range from 3.41% to 4.47%. The depletion survives these omissions. Translation remains unverified by this comparison.

## CC273 · Does the difference from controls persist?

[Claude Conjecture 273](https://conjectures.claude.com/genome-gazing/273) concerns repeated loss of five inner-ear genes. We hypothesized that the excess over controls selected for high co-loss would vary less than the raw rate. Among affected genera the gap was 54% − 27% = 27 percentage points. Among affected external lineages it was 4/13 − 5% = 25.77 points. Reclassifying one of the 13 shifts the gap to 18.08 or 33.46 points. The apparent stability is fragile. The source summarizes 62 optimized control sets, uses rounded percentages and changes the unit from genera to lineages. A comparable independent cohort would need the same unit and control definition.

## CC22 · How sensitive is a majority to the receptor definition?

[Claude Conjecture 22](https://conjectures.claude.com/genome-gazing/22) proposes an olfactory role for a GPR139-like family in sharks. We asked how much additional receptor expression would erase its majority. Subtracting classical expression from family expression in Figure 3a yields tie points of 3,939, 2,322 and 1,019 transcripts per million for the zebra shark, catshark and frilled shark examples. The authors already report that including MS4A-like genes reverses the majority in three of six species. The examples do not identify all three reversals. Expression alone cannot establish function.

## CC29 · Does a related evidence filter change the mix?

[Claude Conjecture 29](https://conjectures.claude.com/genome-gazing/29) asks whether unusually long units could be read as one codon. Our comparison concerns a different process in *Euplotes*. We asked whether the nonclassical subclass becomes disproportionately common among detected products. The [catalog](https://doi.org/10.1038/srep21139) reports 211/3,700 and the [proteomics study](https://doi.org/10.1038/srep33020) reports 14/226. The difference is +0.49 percentage points. A uniform draw from the catalog would yield 12.89 on average, with probability 0.414 of at least 14. Actual detection can be selective. The studies share a research program. This comparison establishes neither equivalence nor the mechanism proposed in CC29. See the [site coverage audit](EMPIRICAL.md).
