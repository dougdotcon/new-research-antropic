# Evidence review · 18 December 2026

## Scope

Six reviewers examined the 13 finalists from [the original portfolio](PORTFOLIO.md). We compared public primary studies with the conjectures and checked reported aggregates. The review includes overlapping data and conditional examples. It does not constitute independent experimental replication. No raw human records were processed.

## Results and decisions

| Route | Evidence from this round | Decision |
|---|---|---|
| CC152 | [Tracing bounds](TRACING.md) and [external cohorts](ORIGIN_EXTERNAL.md) | Retain first priority for a comparable independent regional analysis. |
| CC233 | [Covariance and spatial controls](SLEEP_EXTERNAL.md) | Retain the timing question. Anatomical attribution remains open. |
| CC281 | [Read allocation bounds](PEPTIDE_EXTERNAL.md) | Seek donor-level counts and explicit denominators. |
| CC25 | [Study-level bounds](PEPTIDE_EXTERNAL.md) | Pooled counts cannot establish reproducibility across studies. |
| CC273 | [Co-detection and comparative counts](LINEAGE_EXTERNAL.md) | Retain the shared-ancestry uncertainty. |
| CC22 | [Conditional receptor denominator](LINEAGE_EXTERNAL.md) | Verify species-specific definitions before revising comparisons. |
| CC229 | [Taxonomic units](LINEAGE_EXTERNAL.md) | Treat run-level significance as sensitive to dependence and selection. |
| CC289 | [Detection ratios](LINEAGE_EXTERNAL.md) | Review coverage and gene-detection uncertainty. |
| CC161 | [Source linkage and tree placement](PROVENANCE_EXTERNAL.md) | Keep both questions open. |
| CC290 | [Classification bounds](PROVENANCE_EXTERNAL.md) | Prioritize provenance records and assess filtering. |
| CC1 | [External center criterion](ALPHABET_EXTERNAL.md) | Resolve library and center counts. |
| CC4 | [Chemical identity and assignment](ALPHABET_EXTERNAL.md) | Separate competing explanations. |
| CC29 | [Decoding alternatives](ALPHABET_EXTERNAL.md) | Preserve the earlier statistical audit and seek independent evidence. |

## Next review

Review new primary literature and public aggregate results. Record the source, cohort overlap, definitions and missingness before adding a claim. Recalculate only when a new source changes an input or an assumption. Keep negative findings and unresolved comparisons visible. Reassess the ranking when comparable independent data appear.

[Arithmetic checks](test_cross_route.py) and [tracing tests](test_tracing.py) reproduce the numerical examples. Full reproduction uses `python3 audit.py reproduce`. Tests cover calculations and code, including hypothetical allocations. They do not establish the biological claims.
