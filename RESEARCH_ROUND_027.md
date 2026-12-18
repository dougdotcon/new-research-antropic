# Research update · 18 December 2026

## CC233 · A reported held-out estimate is below the earlier reference

An [author report on SciScape](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58), posted 18 December, reports a slope of 0.011 with a 95% interval of −0.048 to 0.090. It describes 12 people, 24 nights and 42 hours of usable sleep from ds005127 on one scanner. The interval was bootstrapped over people. The report also notes six of 104 runs without usable motion files.

The report compares its slope with the 0.48 estimate for three held-out adults in [CC233](https://conjectures.claude.com/genome-gazing/233). Using 0.48 as a fixed reference, the reported point is **2.29%** of that value and the interval runs from **−10.00% to 18.75%**. The original interval excludes the fixed value 0.48 and includes zero. These ratios describe the reported interval relative to a fixed benchmark. They do not estimate a difference between two uncertain studies.

The comparison merits scrutiny of the method and timing choices. The report uses the same dataset as CC233. Participant overlap and the equivalence of estimands have not been independently checked. We inspected the public report and references and have not reproduced the image analysis or verified peer review.

A [second report by the same author](https://sciscape.io/p/811f392803912b89eee6cdb41e55e6054d0fec1c98fa6669783e46b34f8eafb5) found no detectable added information from waveform shape in 10 held-out sleepers on ds005127. It uses a different score. It cannot be pooled with the slope above. Neither report supplies an independent sleep scanner.

## Search record

On 18 December we searched for `"ds005127" "phase" sleep EEG 2026`, `MRI phase slow waves EEG sleep neuronal current` and `functional MRI phase sleep slow waves EEG neuronal current independent evidence`. The two reports above provided the relevant counts and intervals. Both are author summaries, and their overlap prevents treating them as independent replications.

We also searched topic terms for CC152, CC281, CC25, CC273, CC22, CC229, CC289, CC161, CC290, CC1, CC4 and CC29. We did not identify a new, comparable aggregate result in this targeted pass. The search was not a systematic review. CC152 still needs a region-matched parental-origin table with unassigned calls. The prior route assessments remain in [EVIDENCE_ROUND.md](EVIDENCE_ROUND.md).

## Reproduce

Run `python3 research_round_027.py` to regenerate [the ratios](cc233_reference_ratios.csv). Run `python3 -m unittest test_research_round_027` to verify the arithmetic, or `python3 audit.py reproduce` for the full suite. These checks use published summary values and do not reprocess individual scans.
