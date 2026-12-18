# CC152 · How much evidence rests on six Korean hotspot calls?

18 December 2026 · [Starting revision](https://github.com/dougdotcon/new-research-antropic/commit/1ff4900d8afaf2ff760e8af583f20a98df40c23d) · Retrospective aggregate analysis

## Two questions, different evidence

[Anthropic's CC152](https://conjectures.claude.com/genome-gazing/152), Figures 3–4 and the Korean analysis, reports 78 hotspot duplication sites among 818 qualifying sites in 9,651 Icelandic children. Removing the 40 hotspot sites already listed in gnomAD leaves 38 and an estimated 17-fold enrichment relative to flanks (95% interval 11–25). The parental analysis included the listed sites. Of the 78, 41 were traced to mothers and at most four to fathers. The Korean table lacks parental assignments, so it cannot replicate that comparison.

[Kim et al., Genome Medicine, September 27, 2024](https://doi.org/10.1186/s13073-024-01385-6) report 2,255 sequenced individuals in 673 Korean families. CC152 reports 919 children contributing 62,303 calls, including 5,379 indels, from supplementary table 2A. We verified the family and individual counts in the article. We took the child and site counts from CC152 without accessing individual records. The two papers use the same Korean resource. Iceland and Korea represent distinct recruitment settings but share a hotspot map, context model and analytical team in CC152. We cannot verify person-level disjointness.

All 56,837 high-confidence Korean calls were single-nucleotide variants. That subset cannot assess duplication enrichment. The exploratory inclusion of medium-confidence calls yielded 81 qualifying sites. Nine were in hotspots and ten in flanks. The remaining 62 do not enter this two-region comparison. Excluding gnomAD-listed sites left six and eight, respectively. These are nested analyses.

## Reproduction and stress test

Using the expected context counts in CC152 (1,787 hotspot and 83,536 flank), the ratio is (h/f) × 83,536/1,787. This reproduces both published estimates to one decimal place, 42.1 before exclusion and 35.1 afterward (reported 95% interval 10–115 after exclusion). The weights are model predictions, not numbers of children.

For a fixed reference rate ratio R, condition on h + f independent sites and use hotspot probability R × 1,787 / (R × 1,787 + 83,536). The table gives the exact probability of at least h hotspot sites. We vary only the number of retained hotspot calls and leave all eight flank calls unchanged.

| Hotspot sites retained | Ratio | Upper tail under R = 1 |
|---:|---:|---:|
| 6 | 35.06 | 0.000000219 |
| 3 | 17.53 | 0.00134 |
| 2 | 11.69 | 0.01765 |
| 1 | 5.84 | 0.17345 |

Under these assumptions, excluding four of six still leaves a one-sided tail below 0.05. Excluding five crosses that threshold. No exclusions were observed or inferred. Under a fixed Icelandic reference of 17, the probability of at least six among fourteen is 0.1433. This comparison ignores uncertainty in the reference and cannot establish equivalence or a difference between countries.

These exploratory tails omit selection, family dependence, errors in context weights, differential detection and missing flank calls. They cannot validate medium-confidence labels. The next useful evidence is an independently reported high-confidence regional table with parental counts, unknown origins and gnomAD status separated.

[Code](korea_hotspots.py) · [Full results](korea_hotspots.csv) · [Tests](test_korea_hotspots.py). Run `python3 audit.py reproduce`.

## Search record

- CC152 · `"Korean" 919 autism families de novo mutations 5379 indels PMC11429951 2024` and `"maternal" "duplications" 3 bp indels maternal hotspots de novo mutations tandem 2026 UK biobank trio parent origin`. No additional comparable parental table located.
- CC233 · `"sleep" EEG "MRI phase" neuronal current direct replication sleep other dataset "233" 2026 magnetic field`. The [12-person report](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58) still uses ds005127. No independent scanner replication identified.
- Repeated the eleven secondary queries listed in [round 30](RESEARCH_ROUND_030.md#additional-search-log). No new directly comparable aggregate was verified. This was a targeted screen.
