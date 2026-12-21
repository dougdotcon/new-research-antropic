# Evidence review · 21 December 2026

[Starting commit](https://github.com/dougdotcon/new-research-antropic/commit/493400887c9dce5337b9e68484c4efbc37d05a69) · [Stopping rule](RESEARCH_ROUND_032.md)

The last confirmed review was round 33 on December 19, with both active routes at 2/3. The funding discussion did not count as an evidence review. We used published aggregates and candidate annotations only.

| Route | Previous → current | Decision |
|---|---|---|
| CC152 | 2/3 → 3/3 | Pause. No independent table met the parental-origin criteria. |
| CC25 | 2/3 → 0/3 | Keep active. We resolved the scope of the previously unchecked atlas table. Only 13 rows remain unassessable by coordinate. The biological question remains open. |

## CC25 · What does the atlas cover?

[Anthropic](https://conjectures.claude.com/genome-gazing/25) reports 124 well-phased footprints from 71 human cell-line studies. [Miller et al.](https://pubmed.ncbi.nlm.nih.gov/42736449/) published their frontal cortex atlas on September 14, 2026. The [ROSMAP methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13577902/) describe 610 tissue samples and 608 passing quality checks. The tissue data provide a different source from the cell-line summary. Full overlap with other brain data in CC25 is unknown. The paper, [Zenodo deposit](https://zenodo.org/records/21245767) and authors' repository represent one project.

The authors' [table generator](https://github.com/brendan-miller-salk/brain-microprotein-atlas/blob/c4bb9089eff4f85c3e03e73b24a316ba34b49d4e/Results/generate_supplemental_tables.py) identifies the [discovery CSV](https://github.com/brendan-miller-salk/brain-microprotein-atlas/blob/c4bb9089eff4f85c3e03e73b24a316ba34b49d4e/Results/Annotations/Brain_Microproteins_Discovery_summary.csv) as the input for S1. We screened that pinned file, not the final workbook or all supplements. The [repository](https://github.com/brendan-miller-salk/brain-microprotein-atlas/blob/c4bb9089eff4f85c3e03e73b24a316ba34b49d4e/README.md) describes a broad candidate set. Its rows are neither subjects nor the 4,321 mass-spectrometry identifications reported in the paper.

We checked the Parent Gene column against the official symbol, the LOC identifier and both Ensembl gene identifiers in [NCBI Gene 101928092](https://www.ncbi.nlm.nih.gov/gene/101928092). We independently compared each available interval against the full GRCh38 gene span on X and Y, ignoring strand to allow a broad match.

| Annotation check | Result |
|---|---:|
| Matching parent labels | 0 / 4,814 |
| Overlapping mapped intervals | 0 / 4,801 |
| Rows without coordinates | 13 / 4,814 |
| Mapped rows on X and Y | 140 and 0 |
| Overlaps among mapped rows labeled MS | 0 / 3,234 |
| MS rows without coordinates | 13 / 3,247 |

Expanding both boundaries by one base left the count unchanged. If the mapped annotations are correct, at most 13 rows could conceal an overlap through missing coordinates alone. This bound applies only to S1. Search-space coverage, sensitivity, annotation errors and tissue differences remain unresolved. No frequency estimate or claim of peptide absence follows. The counter reset reflects a measurable reduction in uncertainty about this specific table. Do not count another search of the same rows as progress. Look for new evidence about the unresolved records, independent human frame-specific measurements or study-level counts by tissue.

### Reproduction

Download the linked S1 input at revision `c4bb9089eff4f85c3e03e73b24a316ba34b49d4e` (Git blob `144ec090a6093f3c50b9dd64a69d8968a457771b`). Run the following from this repository.

```sh
python3 atlas_coverage.py Brain_Microproteins_Discovery_summary.csv
python3 -m unittest -v test_atlas_coverage
```

The run used a projection of all rows onto Parent Gene, smORF Coordinates and Annotation Status. Three focused tests passed. A separate parse checked the row count, mapped count, MS count and overlap count. See [results](atlas_coverage.json). The full audit suite was not rerun.

## CC152 · Avoid counting one pedigree twice

[CC152](https://conjectures.claude.com/genome-gazing/152) used 78 hotspot and 740 outside sites in Iceland. The Korean comparison lacks parental assignments. [The April 23, 2025 Nature paper](https://doi.org/10.1038/s41586-025-08922-2) covers 28 members of CEPH 1463. [A May 12, 2026 preprint](https://pubmed.ncbi.nlm.nih.gov/41959501/) reports 1,270 tandem-repeat changes in 20 children from the same 28-member K1463 pedigree. We counted these as one family resource. Repeat expansions and contractions do not match the CC152 previously unrepeated duplication class. Neither summary supplies the required table. No estimates were pooled.

Reopen with parental counts for comparable duplications inside and outside hotspots in an independent sample, separating unknown origins and sites already in the discovery database.

## Screening and queries

CC29 remains in consolidation. CC233 and CC281 remain under monitoring. CC273, CC22, CC229, CC289, CC161, CC290, CC1 and CC4 remain paused. No new comparable result or substantive critique met their [reopening criteria](RESEARCH_ROUND_032.md). Screening did not advance counters. This was a targeted search.

- `"3–4-bp duplications" hotspots maternal independent cohort replication de novo site:sciscape.io OR site:biorxiv.org OR site:pubmed.ncbi.nlm.nih.gov`
- `de novo indel hotspots "maternal" short duplications phased parent origin trios 2026 rare indels germline`
- `"LINC03112" OR "ENSG00000289007" OR "ENSG00000292360" brain peptide ORF translation protein DHRSX 2026`
- `"LINC03112" peptide translation site:sciscape.io OR site:pubmed.ncbi.nlm.nih.gov OR site:biorxiv.org`
- `"A microprotein atlas" supplementary tables Miller ROSMAP public dataset github zenodo`
- `site:pmc.ncbi.nlm.nih.gov PMC13577902 "ROSMAP" "608" 4321 microprotein unique peptides cutoff`
- `site:pmc.ncbi.nlm.nih.gov "A microprotein atlas" microproteins length excluded criteria minimum highly confident ORFs 2026`
- `site:pubmed.ncbi.nlm.nih.gov "indels" "parental origin" de novo mutations parent of origin 2026 genome germline duplication 3 bp large cohort trios China`
- `site:pubmed.ncbi.nlm.nih.gov 2026 germline de novo short tandem duplications phased de novo hotspots 3 4 bp indel trio parental multigenerational families`
- `site:ncbi.nlm.nih.gov/gene/101928092 LINC03112 GRCh38`
- `Human de novo mutation rates from a four-generation pedigree reference K1463 2025`
- `A family portrait K1463 tandem repeat 2026 publication genome bioRxiv 1270`
- `CC1 · stalked ciliate microexons 1-2 nucleotides splicing evidence 2026`
- `CC4 · 23rd amino acid soil bacteria independent confirmation 2026 genetic code`
- `CC22 · GPR139 shark olfactory receptors expression counts new family 2026`
- `CC29 · Claude conjecture 29 extended codon double loop tRNA lineage statistics criticism 2026`
- `CC161 · X11 lineage eukaryote Shenzhen pre-LECA phylogeny critique 2026`
- `CC229 · BRCA1 absence spadefoot and mustache toads lineage evolution 2026`
- `CC233 · "sleep" "MRI phase" replication other scanner EEG slow waves ds005127 site:sciscape.io`
- `CC273 · repeated loss five hair cell genes mammals independent phylogeny cochlea evolution 2026`
- `CC281 · SRL sarcalumenin frameshift allele expression muscle isoform heterozygous carriers validation`
- `CC289 · lanternfish luteinizing hormone gene loss fish ovulation comparative genome 2026`
- `CC290 · MC38 tumor cell lines unrelated origins classification 2026 independent sources`
