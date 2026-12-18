# How much information does exact length add?

**CC29 · 17 December 2026 · Exploratory analysis of Figure 3a**

Knowing which of the four groups a lineage belongs to gives exactly the same information about the predicted loop count as knowing whether it belongs to the 5 nt group or one of the three longer groups. This is a property of the [published table](fonte.csv). It says nothing about unobserved lengths or actual translation.

## Direction matters

Let X be the length category, Z the two-group summary, and Y the binary structural prediction. Each of the 24 lineages carries equal weight. All 15 controls have one predicted loop. The other nine lineages have two. On this table Y is determined by Z, which in turn is determined by X. Therefore H(Y|Z) = H(Y|X) = 0.

| Quantity | Bits per observation |
|---|---:|
| Uncertainty about length H(X) | 1.47649 |
| Information about Y from exact length I(X,Y) | 0.95443 |
| Information about Y from the two groups I(Z,Y) | 0.95443 |
| Extra information I(X,Y given Z) | 0 |
| Remaining length uncertainty H(X given Y) | 0.52206 |

The reverse task is different. A one-loop prediction always points to the control group here. A two-loop prediction leaves four 8 nt, four 9 nt and one 15 nt observations. A rule using only Y can classify at most 15 + 4 = 19 of 24 exact lengths correctly on this sample, or 4 of 9 within the longer groups. No held-out accuracy is implied.

## Check against chance

We redistributed nine positive labels over fixed group sizes, weighting each count vector by its number of assignments. Under this reference, mean mutual information is 0.11504 bits with four groups and 0.03268 with two. The extra categories pick up more chance variation even though they add zero information on the observed table. This is a reference calculation for fixed groups. It does not account for the original discovery search.

## A second criterion · Minimum description length

We compared all 15 partitions into blocks with shared Bernoulli rates. For a block with x positive outcomes in n observations, let M(x,n) = (x/n)^x (1−x/n)^(n−x), taking zero to the power zero as one. The normalized maximum likelihood (NML) code length for the ordered binary outcomes is

    log₂[sum over k of choose(n,k) M(k,n)] − log₂ M(x,n).

We add lengths across blocks, conditional on the group labels. A common model index cost cancels within each scenario. The scores in [description.csv](description.csv) are total ideal code lengths for the outcome vector. Shorter descriptions rank higher. The scores are not probabilities of biological mechanisms.

| Shared rate blocks | Bits | Extra bits |
|---|---:|---:|
| 5 / (8, 9, 15) | 4.628 | 0 |
| 5 / (8, 9) / 15 | 5.557 | 0.929 |
| 5 / 8 / 9 / 15 | 6.844 | 2.217 |
| One rate for all groups | 25.678 | 21.050 |

The top two descriptions differ by less than one bit. This ranking uses a different penalty from the [Bayesian model comparison](MODELS.md). Both analyses reuse the same observations.

## Which observation matters most?

We ran one deletion and one hypothetical label reversal in each group. Within each group, every observed label is identical, so these eight cases cover all distinct single-observation changes of these types.

- Removing any one observation preserves the split between the control and the remaining longer groups. Removing the sole 15 nt observation eliminates that category entirely.
- Reversing one label in the 8 or 9 nt group leaves the original split ahead by just 0.057 bits.
- Reversing the sole 15 nt label changes the winner to (5, 15) / (8, 9). The original split then costs 4.559 extra bits. No evidence indicates that this label is wrong.

The 15 nt observation determines where that category falls in this comparison. The first priority for interpreting it is independent evidence about that category. A single unanimous observation cannot establish a general rule.

## Reproduction and sources

Run `python3 audit.py reproduce` to regenerate [information.csv](information.csv) and [description.csv](description.csv). The [standard-library implementation](information.py) computes NML probabilities as fractions before taking logarithms. The [optional check](check_information.py) uses scikit-learn 1.8.0, NumPy and SciPy 1.17.0. Run `python3 check_information.py` to verify four information values and 125 code lengths across nine scenarios. The scenario without the 15 nt category has five partitions instead of fifteen.

- [Anthropic, Claude Conjecture 29](https://conjectures.claude.com/genome-gazing/29), Figure 3a.
- [Vinh, Epps and Bailey (2010)](https://www.jmlr.org/papers/volume11/vinh10a/vinh10a.pdf), information measures and adjustment for chance.
- [Minimum Description Length Codes Are Critical](https://pmc.ncbi.nlm.nih.gov/articles/PMC7512318/), background on normalized maximum likelihood.
