# Evidence review · 1 January 2027

[Starting revision](https://github.com/dougdotcon/new-research-antropic/commit/5791ae773398c8f3606e807acaa5d6dc7d05db64) · [Previous review](RESEARCH_ROUND_040.md) · [Stopping rule](RESEARCH_ROUND_032.md)

## Decision

No route was reopened. CC152 and CC25 remain paused at 3/3. Today's work was a targeted evidence screen, not an active review of either paused line; no counters changed. CC29 remains in consolidation. CC233 and CC281 remain under monitoring. No new independent aggregate dataset was identified that warrants recalculation or revision of the CC29 working paper.

## New source assessed: Anthropic's bioRxiv preprint

Yoon et al., “Scaling agentic discovery reveals anomalous biological phenomena,” bioRxiv, posted 18 December 2026, DOI [10.64898/2026.12.17.774882](https://doi.org/10.64898/2026.12.17.774882). The accessible manuscript is hosted by Anthropic: [full PDF](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf). It is a preprint, not a peer-reviewed journal article.

### CC22 — the source-level denominator needs to be stated precisely

The preprint's main text reports five olfactory-tissue RNA-seq samples from three shark species, with GPR139-like transcripts 24–42 times more abundant than transcripts from the four established vertebrate olfactory-receptor families. It reports at least 27-fold nose enrichment over four non-gonadal organs in one species. The methods state that two additional Greenland shark noses were used as a blind test. The supplementary figure depicts an epaulette-shark gene count of 3,704 GPR139-like genes.

The public CC22 catalogue page (version 5, released 15 December and updated 17 December 2026) describes a related but differently summarized set: eight nose-containing samples from four species, plus two Greenland shark noses, with a 92–98% transcript share in the first set and about 97% in the Greenland noses. These descriptions are not treated as independent cohorts. The preprint and catalogue concern the same Anthropic conjecture and reuse public RNA-seq resources; the exact reconciliation of the five-sample/three-species main-text summary with the eight-sample/four-species catalogue summary was not established in this review.

Important limitations:
- Bulk RNA abundance does not establish receptor protein expression, cell-surface localization, or odor-evoked function.
- The preprint itself says that if these receptors are expressed in olfactory neurons and respond to odorants, they would constitute a major receptor family; this conditional wording preserves the functional gap.
- The catalogue notes that including two nose-enriched MS4A-like genes lowers the GPR139-like share below half in three of six species.
- The two Greenland noses are described as a blind test within the same research programme and public-data framework, not an independent laboratory replication.
- No new direct functional response denominator or independent cell-type-resolved cohort was identified.

Sources: [bioRxiv record](https://doi.org/10.64898/2026.12.17.774882); [Anthropic manuscript PDF](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf); [CC22 catalogue evidence and accessions](https://github.com/xubocheng/claude-conjectures/blob/main/conjectures/08-animals-and-humans/c022/README.md).

Decision: CC22 remains paused. The preprint adds a clearer account of the evidence assembled by the originating team, but it does not meet the reopening condition of independent species-specific denominators, cell-type localization and functional response data.

## Other routes

- **CC152:** no new independent parental-origin cohort with comparable hotspot and flank definitions, unassigned sites, and database overlap.
- **CC25:** no new human study-level frame counts or independent peptide measurement distinguishing the proposed frame from the overlapping product.
- **CC233:** no independent scanner cohort with the same endpoint; prior public analyses remain tied to the previously reviewed sleep dataset.
- **CC281:** no donor-level carrier and comparison counts with isoform-specific denominators.
- **CC29:** no substantive independent statistical review, revised lineage counts, supported dependence model, or independent functional outcome. The correspondence with Dennis Boos remains an expression of willingness to look, not a completed review.
- **CC273, CC229, CC289, CC161, CC290, CC1 and CC4:** targeted searches found no qualifying new primary aggregate evidence that meets their reopening criteria.

## Search log · 1 January 2027

- ("GPR139-like" shark olfactory receptor RNA-seq primary study 2026 2027)
- ("Claude Conjecture 29" statistical critique OR replication OR binomial 2027)
- ("CC152" parental origin duplications genetics 2027 OR maternal indel hotspot)
- ("LINC03112" peptide human proteomics 2027 OR 2026)
- ("CC233" EEG MRI sleep signal replication 2027)
- ("CC281" isoform RNA 2027 Claude conjecture)
- "Scaling agentic discovery reveals anomalous biological phenomena" publication date
- GPR139 shark olfactory receptor independent study gene family expression 2026

A separate CRV Science Labs web preprint dated 21 December 2026 was also surfaced: [Zenodo DOI 10.5281/zenodo.25509942](https://doi.org/10.5281/zenodo.25509942). It reports computational analyses of 544 records across 64 taxa and 88 GPR139-like paralogs. It is not an independent nasal-expression or functional study; the page labels it an empirical preprint and its claims are computational. It was not used to change CC22's status or any calculation.

No comparable new primary aggregate evidence was identified for the remaining routes. Search indexing and access to publisher material are incomplete; a negative search result is not proof that no evidence exists.

## Route ledger

| Route | Previous state | This round | Reopening condition |
|---|---|---|---|
| CC152 | Paused, 3/3 | Unchanged; screening only | Independent parental counts inside and outside comparable hotspots, with unassigned sites and database overlap reported |
| CC25 | Paused, 3/3 | Unchanged; screening only | Human study-level frame counts by tissue or independent evidence distinguishing the candidate peptide from the overlapping frame |
| CC29 | Consolidation | Unchanged | Substantive independent statistical review, revised lineage counts, supported dependence model or independent functional outcome |
| CC233 | Monitoring | Unchanged | Same endpoint in a separate scanner cohort or paired estimates under competing models |
| CC281 | Monitoring | Unchanged | Carrier and comparison counts by donor with isoform-specific denominators |
| CC273 | Paused | Unchanged | Independent evidence distinguishing repeated loss from shared ancestry |
| CC22 | Paused | Unchanged; originating-team preprint clarified existing evidence, no independent functional result | Independent species-specific denominators, cell-type localization and comparable functional response data |
| CC229 | Paused | Unchanged | Independent lineage-level evidence with ascertainment documented |
| CC289 | Paused | Unchanged | Coverage-adjusted findings distinguishing gene loss from missed detection |
| CC161 | Paused | Unchanged | Independent source linkage and resolved phylogenetic placement |
| CC290 | Paused | Unchanged | Documented sample provenance or independent classification |
| CC1 | Paused | Unchanged | Counts separated by library and center |
| CC4 | Paused | Unchanged | Independent chemical identification resolving competing assignments |

Numeric histories for inactive and monitoring routes are not reconstructed where the repository does not record them. No missing counter is inferred. Round 32 is not counted again.

## External responses and public discussion

Read-only Gmail checks:
- LEA-UFPR: the thread contains only the original outgoing message.
- CEA-USP: the thread contains only the original outgoing message.
- Anthropic: the thread contains only the original outgoing message.
- Dennis Boos: his 22 December 2026 reply remains the latest message: “I'll certainly look into it.” This is willingness to examine the question, not a completed review, endorsement or publication acceptance.

A broader Gmail search for CC29, Tamesis and the repository name found no additional relevant forwarded response. GitHub Issue #1 has zero comments: https://github.com/dougdotcon/new-research-antropic/issues/1

No messages were sent and no expenses were authorized.

## Reproducibility and limitations

No new independent aggregate input changed a calculation. The newly assessed preprint clarifies the source team's summary of existing public RNA-seq evidence but does not provide an independent functional dataset. No archived calculations or tests were rerun, and no manuscript revision was warranted. This report does not claim a new biological discovery or independent replication.
