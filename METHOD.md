# Which observation could change our conclusion?

**18 December 2026 · v0.20 · CC1 adversarial review**

[v0.21 evidence review](EVIDENCE_LIMITS.md) adds independent studies of coverage and tool disagreement.

The number of occupied clusters cannot distinguish three models when all three treat target labels as exchangeable relative to cluster membership. This remains true even with a complete cluster histogram. The paired intersection would be more informative. We still lack that measurement.

[Current review practice](PORTFOLIO.md#standing-review-practice) applies these principles to catalog-wide triage.

## What we took from Gerard ’t Hooft

His [study guide](https://webspace.science.uu.nl/~hooft101/theorist.html) covers theoretical physics. His [satirical companion](https://webspace.science.uu.nl/~hooft101/theoristbad.html) describes mistakes in research practice. The following genetics curriculum and decisions are our adaptation. They carry no endorsement from ’t Hooft.

| Research habit | Application to this case | Evidence or decision |
|---|---|---|
| Build foundations before interpreting anomalies | Separate genomic arrays, RNA processing, protein production and function | A detection in RNA informs only part of this chain. |
| Study the original work and its conventions | Trace populations, denominators, selection and assay units | The 822-target panel and the 2,014-target search have different definitions. |
| Work through a problem independently | Derive what one library can identify | Proof and counterexample below |
| Learn existing mathematical tools | Use conditional sampling and decision theory | Fisher's noncentral hypergeometric distribution and classification error |
| Challenge your own preferred explanation | Construct a process with equal marginal rates and dependence | The six-target example invalidates a tempting shortcut. |
| Correct or retire weak claims | Retire cluster coverage as a discriminator among the three exchangeable models | Keep it as a diagnostic for departures from exchangeability. |
| Invite criticism and distinguish credit from evidence | Expose assumptions, failed transfers and reproducible tables | [Plant results](TRANSFER.md), [review questions](#questions-for-independent-review), [tests](test_discrimination.py) |

The working sequence for new genetic questions is molecular genetics and RNA processing, measurement and sampling, probability and statistical inference, comparative evidence, and functional interpretation. At each step record a prediction that could fail. The [Tamesis Discovery Lab archive](https://github.com/dougdotcon/tamesis-research-archive) motivates separating the claim from the review decision. All analyses here are retrospective. No claim of priority or preregistration is made.

## 1. A limit on the previous analysis

[CC1](https://conjectures.claude.com/genome-gazing/1) reports 302 detected targets out of 822, distributed across 117 of 283 similarity clusters. Assume those clusters partition the panel. Let S be the detected set. If its distribution is unchanged by every permutation of target labels with the partition fixed, any two subsets of size h have equal probability. Consequently

    P(S = s | |S| = h) = 1 / C(822,h)   for every s of size h.

This holds for independent equal rates, a uniformly placed detectable class, and independently drawn gamma rates unrelated to cluster identity, after averaging over latent assignments. Thus at fixed h and fixed partition the entire distribution of occupied groups is identical under these models. For any feasible observed occupancy the conditional likelihood ratio is one. The [v0.19 bounds](CLUSTERS.md) remain valid for the common reference distribution. The result need not hold for fixed target-specific rates tied to groups.

**Counterexample.** Divide six targets into three pairs. Select one entire pair uniformly. Each target has probability 1/3 of appearing, and one group is always occupied. Uniformly selecting two of six also gives probability 1/3 per target, yet only 3 of 15 possible selections occupy a single group. Equal individual probabilities do not guarantee exchangeability.

## 2. A measurement that can distinguish the models

Let K count the same target appearing in both libraries. Assume independent and identically distributed pairs of binary observations across targets, allowing dependence within each pair. Write p and q for detection probabilities and j for the joint probability. The corresponding odds ratio is

    w = j (1 − p − q + j) / ((p − j)(q − j)).

For margins A and B, the four joint counts are K, A−K, B−K and N−A−B+K. After conditioning the multinomial probability on the margins, the remaining weights are

    P(K = k | A,B) ∝ C(A,k) C(N−A,B−k) w^k.

This is [Fisher's noncentral hypergeometric law](https://docs.scipy.org/doc/scipy/tutorial/stats/discrete_nchypergeom_fisher.html). We use w = 1 for independence. For the [two-class model](CONJECTURES.md) we draw class memberships independently with probability f and use j = pq/f. For the [continuous model](EXTERNAL_OVERLAP.md) we integrate over the shared rate. A fixed number of class members would require a different conditional model.

We refit both alternatives for each integer primary count consistent with nearest-percent rounding (613–620), keeping B = 302. The two external depths are endpoints reported across libraries. We do not know the exact Wuhan depth. Each cell below spans the smallest 2.5th and largest 97.5th percentile across eight fits at that endpoint.

| External depth | Independent | Two classes | Continuous |
|---|---:|---:|---:|
| 13 million | 213–239 | 281–295 | 269–286 |
| 16 million | 213–239 | 255–276 | 248–269 |

These are plug-in conditional scenarios. They omit parameter uncertainty, possible dependence between related targets and technical differences. They are neither observed counts nor calibrated rejection thresholds. The two fitted alternatives are harder to separate from each other than from independence.

If one of the two fitted alternatives is true and both have equal prior probability, the minimum classification error using K alone is half the sum of pointwise minima of their mass functions. This ranges from 9.18% to 9.97% at 13 million and from 22.82% to 24.85% at 16 million. These are idealized comparisons at known margins and depth. The probabilities are not empirical error rates. The overlap can indicate recurrence without establishing its biological cause.

## 3. What the wider public search actually measured

The [CC1 cross-center section](https://conjectures.claude.com/genome-gazing/1) describes 32 libraries selected for matches to highly expressed arrays across two genera. The wider search used shorter targets and reported pooled detections.

| Group | Found | Total | Fraction |
|---|---:|---:|---:|
| Joined targets | 1,070 | 2,014 | 53.13% |
| Controls | 35 | 11,103 | 0.315% |

The descriptive ratio is 168.54 and the difference is 52.81 percentage points. These figures compare distinct target sets with different denominators. Selection, shared sequences and pooling prevent treating these as 32 independent replications or an estimate of the population effect. The contrast supports specificity within the selected material. It cannot supply K, demonstrate translation or establish a new genetic code.

## Questions for independent review

1. Does each of the 822 targets map to exactly one of the 283 clusters? If not, withdraw the partition interpretation.
2. What are the exact primary and external counts, intersection, and external depth on that same panel? A summary table suffices.
3. Are detections correlated within clusters? If so, revisit the paired sampling law before interpreting its intervals.
4. Does the comparison survive in a separately ascertained panel? Without that evidence, keep the biological claim open.

## Reproduce

Run `python3 discrimination.py` to generate [48 conditional scenarios](paired_predictions.csv) and the [descriptive comparison](wider_results.csv) from [CC1 inputs](conjecture_data.csv) and [wider counts](wider_counts.csv). Run `python3 audit.py reproduce` for all checks. The [implementation](discrimination.py) uses log probability ratios. A separate SciPy check reproduced every endpoint and all probability-weighted means within 0.000000001 target. The standard-library tests also compare with direct combinatorial weights.
