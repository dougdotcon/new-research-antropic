# Research decisions · 18 December 2026

[Starting revision](https://github.com/dougdotcon/new-research-antropic/commit/dc8d00c4f101cd6cb54bc4f668d588678d26b5b0) · First prospective review under the stopping rule

## When to stop

Count one completed review per active route per round. Reset its counter only for independent evidence, a new falsifiable prediction, a substantive refutation, a measurable reduction in uncertainty or a mathematical result worth reporting on its own. Document what changed. A new article using the same participants may clarify a method without providing replication. Code coverage, editorial work and additional parameter choices alone do not qualify.

After three consecutive completed reviews without progress, pause analysis. A failed search or an inaccessible essential source leaves the counter unchanged. A monitoring check does not count. Record the counters in each run summary and publish changes of status. Never infer missing reviews. Resume when the relevant evidence below appears. This rule allocates effort and has no statistical significance.

| Route | Decision | Evidence that would change the decision |
|---|---|---|
| CC152 | Active, 1/3 | Independent counts by parent inside and outside comparable hotspots, with unassigned sites and database overlap reported separately |
| CC25 | Active, 1/3 | Human study-level counts by frame and tissue or an independent measurement that distinguishes the candidate peptide from the overlapping frame |
| CC29 | Consolidate | A substantive review, revised lineage counts, evidence about dependence or independent functional outcomes |
| CC233 | Monitor | Same endpoint on a separate scanner cohort or paired estimates under competing models |
| CC281 | Monitor | Carrier and comparison counts by donor with isoform-specific denominators |
| CC273 | Paused | Independent evidence distinguishing repeated loss from common ancestry |
| CC22 | Paused | Species-specific receptor denominators and comparable expression data |
| CC229 | Paused | Independent lineage-level evidence with ascertainment documented |
| CC289 | Paused | Coverage-adjusted findings that distinguish gene loss from missed detection |
| CC161 | Paused | Independent evidence linking the signals to one source and resolving tree placement |
| CC290 | Paused | Documented sample provenance or independent classification |
| CC1 | Paused | Counts separated by library and center |
| CC4 | Paused | Independent chemical identification resolving competing assignments |

## Evidence review

- [CC152](https://conjectures.claude.com/genome-gazing/152). The [Korean reanalysis](RESEARCH_ROUND_031.md) has six hotspot and eight flank sites after exclusion, with no parental assignments. No new matched parental comparison was located. The Icelandic parent counts include sites used to define the regions.
- [CC25](https://conjectures.claude.com/genome-gazing/25). The [existing audit](PEPTIDE_EXTERNAL.md) covers 124 pooled footprints across 71 human studies. The counts cannot show how often each frame leads across studies. [NCBI Gene 101928092](https://www.ncbi.nlm.nih.gov/gene/101928092), updated November 26, 2026, lists two Ensembl identifiers for one human gene. This is an annotation with no participant denominator or direct peptide measurement. Searching both identifiers yielded no new comparable evidence. Rodent findings do not resolve human translation.
- CC233. The [12-person analysis](https://sciscape.io/p/e125ad8bc8cfafd0b02735ff341752452c04827e5fdb8ca6bdc5205414563c58) uses the same dataset. No additional independent scanner cohort was identified. The remaining screens yielded no verified reason to reopen a line.
- CC29. [Boos and Schmidt](https://pubmed.ncbi.nlm.nih.gov/41857795/) use unconditional pairwise tests. Our conditional procedure differs. We checked [six comparison rows](attainable.csv) and [14 equality patterns](partial_nulls.csv) against the [paper](MANUSCRIPT.md). The rows give two attainable comparisons, 2,909 strata and a maximum conditional error of 17,235/817,190. These are computational denominators. This was a consistency check of archived outputs. No new test run, external review or biological replication is claimed.

## Search terms

Targeted public searches, not a systematic review. Sources above were checked on December 18, 2026.

- `"LINC03112" micropeptide translation brain ribosome profiling OR proteomics site:pubmed.ncbi.nlm.nih.gov OR site:ncbi.nlm.nih.gov`
- `"LINC03112" translation peptide site:sciscape.io OR site:biorxiv.org`
- `"3–4-bp duplications" maternal hotspots parent origin replication cohort 2026`
- `"sleep" "MRI phase" conjecture 233 independent replication scanner slow waves`
- `"CC29" Claude conjecture 29 statistical audit lineage criticism`
- `"LINC03112" NCBI Gene human aliases`
- `"Pairwise comparisons of k binomial responses" Boos Schmidt exact 2026 closed testing`
- `"ENSG00000289007" OR "ENSG00000292360" translation Ribo-seq peptide DHRSX`
- `sarcalumenin frameshift muscle isoform carrier SRL RNA cohort`
- `hair cell genes repeated losses mammalian evolution five genes`
- `sharks olfactory receptors GPR139 expression family`
- `spadefoot BRCA1 gene loss toads`
- `lanternfish loss luteinizing hormone comparative genomics`
- `eukaryote lineage X11 Shenzhen phylogeny 2026`
- `MC38 line unrelated tumors provenance sequencing 2026`
- `stalked ciliates microexons 1 2 nucleotide exons 2026`
- `23rd amino acid soil bacteria independent evidence 2026`
