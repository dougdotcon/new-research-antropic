# Research update · 18 December 2026

## Scope and evidence

The review screened the 13 routes in [the portfolio](PORTFOLIO.md). Searches focused on the leading CC152 and CC233 and used conjecture identifiers with topic terms for the other routes. This was a targeted search. It cannot establish priority or rule out other studies. No individual human records were processed.

## CC233 · Timing changes recovery of an added signal

[Zahorodnii's public report on volume-start timing](https://sciscape.io/p/ab19e01ae7ed29101db16ed83d712dd79b6d72969147b8dfbee4b8ea38716995) describes adding a slope of 0.60 to data from 14 people on one scanner. The report gives mean recovery of −1.83% with volume-start timing, with a 95% interval of −4.34% to 0.67%. It reports 100% recovery with the measured pulse and slice clock.

Under linear rescaling, the reported volume-start recovery corresponds to a slope of **−0.01098**, with transformed interval **−0.02604 to 0.00402**. Full recovery corresponds to 0.60. These are calculations from the report's percentages. They describe the added signal and cannot determine the slope of the natural signal.

A [separate report by the same author](https://sciscape.io/p/0a46066114f17812ea5ac139b22c830d245a556856b85bb8e3111a1e51e39407) gives a natural-signal slope of 0.17 with a 95% interval of −0.32 to 0.67 in 12 held-out sleepers on ds005127. The interval includes both zero and 0.60. Its width is 0.99, three times the width 0.33 reported by [CC233](https://conjectures.claude.com/genome-gazing/233). The estimands and exclusions may differ, so this width comparison gives no test of a difference between studies.

A [third report](https://sciscape.io/p/d41ff369d839311432587c6d8e37424befad20da7eb88162dd30017bcdd0a58b) describes shared frontal and control-region phase changes on the same scanner. A [follow-up](https://sciscape.io/p/8280db1613d6b9da1191419f1631f319538c03493e83e0288538d8173a2b5fd9) includes four additional scanners in waking data. Those observations leave independent sleep-site validation open.

These are public author reports on SciScape. We could inspect their summaries and references. We have not verified peer review or reproduced their underlying image analyses. The reports share an author and reuse ds005127, so they provide no independent replication of the sleep result. The timing report motivates checking alignment before interpreting the source of the signal. We have not established which timing choices CC233 used in every analysis.

## CC152 · How many traced labels would have to change?

[CC152](https://conjectures.claude.com/genome-gazing/152) reports 41 maternal and at most four paternal traced sites inside the regions, against 107 maternal and 244 paternal outside. Hold the traced totals fixed and allow labels to switch in either direction.

With four paternal calls inside, **28 label changes** are the minimum needed to make the inside maternal share no higher than the outside share. Switching 28 inside maternal calls gives 13/45 = 28.89%, compared with 107/351 = 30.48%. Switching 27 gives 14/45 = 31.11%. Adding outside switches cannot produce a smaller total. With zero or one reported paternal call inside, the minimum is 29. With two to four, it is 28.

This is a sensitivity calculation for traced labels. It gives no estimate of actual error rates, excludes untraced sites and assumes each site contributes one label. The majority among all sites and the contrast among traced sites are distinct questions.

[Seiden et al. (2020)](https://doi.org/10.1002/humu.23971) report median phasing rates of 84% and 23% for two sequencing approaches. Their age-association analysis included 540 trios across three cohorts and 3,391 trios in three cohorts without phasing. The reported subtype and age association do not give the regional parent-of-origin table required to replicate CC152. Cohort overlap with the Icelandic analysis remains unverified.

## Search record and decisions

We searched terms including `de novo indels maternal paternal parent origin`, `MRI phase EEG sleep slow waves`, and conjecture identifiers with topic names. Identifier-only searches returned unrelated results for several routes. We found no comparable new primary result in this targeted pass for the other 11 routes. Their existing assessments remain in [EVIDENCE_ROUND.md](EVIDENCE_ROUND.md).

Retain CC152 and CC233 as priorities. For CC152 the missing evidence is an independent, region-matched table including unassigned calls. For CC233 the open questions are signal attribution and independent sleep-site validation. No biological discovery has been confirmed.

## Reproduce

Run `python3 research_round_026.py` to regenerate [label_flips_026.csv](label_flips_026.csv). Run `python3 -m unittest test_research_round_026` for the checks or `python3 audit.py reproduce` for the full suite. The code checks aggregate arithmetic and hypothetical label changes.
