# CC233 · How many sleepers could be new?

**18 December 2026 · Aggregate check of participant overlap**

At most one of the 12 people in the [two-night report](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58) could be new relative to the 15-person [expanded CC233 analysis](https://conjectures.claude.com/genome-gazing/233). The overlap with the specific three-person result cited in [v0.27](RESEARCH_ROUND_027.md) remains unknown.

## What changed

Both sources cite [OpenNeuro ds005127 v2.0.3](https://doi.org/10.18112/openneuro.ds005127.v2.0.3). On 18 December we counted 16 data rows and 16 distinct participant identifiers in the [release roster](https://github.com/OpenNeuroDatasets/ds005127/blob/2.0.3/participants.tsv) (Git blob `a80dd31525e68ec8d3037cd1300ffbdfa156c4a4`). The analysis uses only the count. No participant identities or scans are needed.

The report describes 12 people, 24 nights and 42 hours of usable sleep. Assuming each source counted distinct people from the same complete roster, two groups of sizes a and b share at least max(0, a + b − 16) and at most min(a, b) people. The lower bound follows because the union cannot exceed 16. The ranges reflect what is logically possible, with no assumption of random sampling.

| CC233 group | People | Shared with the 12 | New relative to that group |
|---|---:|---:|---:|
| Expanded | 15 | 11–12 | 0–1 |
| Original | 10 | 6–10 | 2–6 |
| Development | 7 | 3–7 | 5–9 |
| Held out | 3 | 0–3 | 9–12 |
| Additional | 5 | 1–5 | 7–11 |

Each endpoint is attainable. The rows describe nested or related groups and cannot be added. The tests enumerate all 1,820 possible 12-person subsets of an anonymous roster with the reported partition. The enumeration does not assign probabilities to subsets.

## What the slopes can tell us

The report gives 0.011 (95% interval −0.048 to 0.090). The 0.48 reference came from three held-out adults with uncertainty covering only scanner noise. The expanded analysis used a different field model and reported 0.59 in 15 people. The 11-person lower bound applies to the latter comparison. For the former, even zero shared people is possible.

This is a discrepancy between analyses of a shared data resource. Participant overlap alone cannot identify overlap in nights, usable observations, model choices or estimation errors. We cannot infer the covariance of estimates or conclude that either method measures the true neuronal contribution. The author's public summary was reviewed without independently processing scans or establishing peer review. A useful next comparison would report both estimates under matched definitions on the same analysis set, with paired uncertainty. Independent generalization still requires a separate cohort.

## CC152 · Screening result

A search for `maternal duplications hotspots de novo 3–4 Iceland gnomAD` led to [Meiotic DNA breaks drive multifaceted mutagenesis in the human germline](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615360/) (1 December 2023). The 2,976-trio comparison concerns single-base substitutions around recombination hotspots. Its population analyses do not supply the parental counts for the specific duplication class and regions in [CC152](https://conjectures.claude.com/genome-gazing/152). Icelandic family overlap remains unresolved. We found no matching independent replication in this search.

## Reproduce

We located the sleep report using `ds005127 slope frontal 0.48 CC233` and checked the release tag cited by both sources. Run `python3 sleep_overlap.py` to regenerate [the table](sleep_overlap.csv) from the documented counts and `python3 -m unittest test_sleep_overlap` for the combinatorial checks. The full suite runs with `python3 audit.py reproduce`.
