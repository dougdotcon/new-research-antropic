# CC152 · Does the maternal signal depend on the best-traced families?

**18 December 2026 · Aggregate evidence audit**

[CC152, Figure 4 and accompanying text](https://conjectures.claude.com/genome-gazing/152) reports 41 maternal and at most four paternal hotspot duplication sites in Iceland. Among 2,037 of 9,651 children with more than 80% of mutations traced, the corresponding counts are 17 and at most four. The 80% threshold describes all mutations in each child. It gives no guarantee about tracing rates for this particular class.

## A complementary subgroup check

If the subgroup counts are nested within the same site-level assignments, subtracting the subgroup leaves 24 maternal sites. Even assigning all four possible paternal sites to this remainder gives a maternal share of at least **24/28 = 85.71%** among traced sites. The best-traced subgroup separately has at least **17/21 = 80.95%**. The two lower bounds cannot occur together because they draw on the same four paternal sites.

A stronger joint check follows. If both shares were below 90%, the best-traced subgroup would require at least two paternal sites and the remainder at least three. That would require five in total. Thus **at least one group must reach 90%** among traced sites. The sharp bound on the larger share is 24/26 = 92.31%, attained with two paternal sites per group.

This rules out concentration of all traced maternal calls in the best-traced group under the nesting assumption. Regional tracing bias could still affect both groups. Site deduplication across children, parental labels and subgroup membership require verification. Neither group is a new cohort. See [the missing-data audit](ORIGIN.md).

## Independent cohorts provide context

| Source | Variant class | Maternal | Paternal | Maternal share among assigned calls |
|---|---|---:|---:|---:|
| [Jiangsu Birth Cohort, Nature Medicine 2026, p. 2](https://www.nature.com/articles/s41591-026-04585-2.pdf#page=2) | Autosomal de novo indels after excluding putative early postzygotic mutations | 2,295 | 7,083 | 24.47% |
| [Kloosterman et al., Genome Research 2015, Fig. 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4448676/) | Dutch de novo indels, 1–20 bp | 20 | 39 | 33.90% |
| CC152, Iceland outside hotspots | 3–4 bp duplications | 107 | 244 | 30.48% |
| CC152, Iceland inside hotspots | 3–4 bp duplications | 41 | 1–4 | ≥91.11% |

The Jiangsu study included 7,851 families. Of 28,032 indels, 3,481 were classified as early postzygotic. Among the remaining 24,551, only 9,378 (38.20%) had a parental assignment. The paper's 39.18% combines indels and single-nucleotide variants. Allocating the 15,173 unassigned indels entirely to either parent gives maternal bounds of 9.35% to 71.15%. These overlap the Icelandic hotspot lower bound of 52.56%.

Both external summaries show a paternal majority among assigned indels. Neither reports the matching regional contrast for the exact duplication class. Pooling them would obscure differences in variant definitions, family sampling and tracing. Direct replication remains open.
