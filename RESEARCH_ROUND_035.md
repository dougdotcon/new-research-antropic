# Evidence review · 22 December 2026

[Starting commit](https://github.com/dougdotcon/new-research-antropic/commit/9ac15fafb9290288cf37745b7ab046e6c87881ba) · [Stopping rule](RESEARCH_ROUND_032.md) · [Previous review](RESEARCH_ROUND_034.md)

## CC25 · What could the 13 missing coordinates conceal?

[CC25](https://conjectures.claude.com/genome-gazing/25) proposes a 42-codon reading frame. A standalone product under ordinary translation has at most 42 residues. This upper bound also permits a shorter product if a stop is included. The authors' [field definitions](<https://github.com/brendan-miller-salk/brain-microprotein-atlas/blob/c4bb9089eff4f85c3e03e73b24a316ba34b49d4e/Results/generate_supplemental_tables.py>) specify that Microprotein Length measures the encoded product in amino acids. A measured fragment and its parent product can have different lengths.

Among 4,814 [S1 input rows](https://github.com/brendan-miller-salk/brain-microprotein-atlas/blob/c4bb9089eff4f85c3e03e73b24a316ba34b49d4e/Results/Annotations/Brain_Microproteins_Discovery_summary.csv), 13 lacked coordinates. All 13 had usable lengths. They ranged from 60 to 136 residues. **Zero of 13** satisfied the necessary length condition. Assuming accurate annotations, none of those entries represents the proposed standalone product. The [previous review](RESEARCH_ROUND_034.md) found no coordinate overlap among the 4,801 mapped rows.

The 13 loci remain unresolved. This screen cannot rule out a longer precursor, a shared fragment, missing annotations, or a product outside the atlas search space. The result says nothing about translation frequency or function. These are the same rows from [Miller et al., September 14, 2026](https://pubmed.ncbi.nlm.nih.gov/42736449/). No new cohort was added. Do not equate candidate rows with people or combine them with the 124 footprints across 71 studies in CC25.

**Active review, 0/3 → 1/3.** This closes a question about table interpretation. Under round 34, another check of the same rows does not reset the counter. No independent human evidence distinguishing the two frames was found. Seek study-level results by frame and tissue or independent product-specific evidence. Retire this S1 search.

### Verification

Run `python3 atlas_lengths.py Brain_Microproteins_Discovery_summary.csv` on the pinned S1 input, then `python3 -m unittest -v test_atlas_lengths`. The run used all rows projected onto the two named fields. Three targeted tests passed. The full suite was not rerun. [Code](atlas_lengths.py) · [Output](atlas_lengths.json) · [Tests](test_atlas_lengths.py)

## Other routes

CC152 stays paused at 3/3. No matched independent regional parental-origin counts were located. CC233 and CC281 remain under monitoring. A [December 17 public report](https://sciscape.io/p/01bd367cfa4383ae66ab8b5423f5ee0c36f10323d9528b60419580b994292046) found no verified matching sleep MRI phase series across three external releases. The Penn State subset had 189 runs in 31 people, with 25 reaching scored N2 or N3. These data cannot estimate the target slope. This release audit provides no replication and was not pooled with the NIH cohort. Peer review was not verified.

CC29 remains in consolidation. No substantive technical criticism requiring a manuscript change was identified. CC273, CC22, CC229, CC289, CC161, CC290, CC1 and CC4 remain paused. No screen met the [reopening criteria](RESEARCH_ROUND_032.md). No counters changed for screened routes.

## Targeted public search log

- CC1 · `stalked ciliates single nucleotide microexons 1 2 splicing evidence`
- CC4 · `soil bacteria 23rd amino acid 2026 conjecture independent evidence`
- CC22 · `shark GPR139 olfactory receptor expression counts 2026`
- CC25 · `"LINC03112" OR "ENSG00000289007" OR "ENSG00000292360" translation human brain peptide proteomics independent ribosome profiling DHRSX`
- CC29 · `Claude conjecture 29 tRNA double loop extended codon lineage statistical criticism 2026`
- CC152 · `de novo 3–4 bp duplication maternal hotspots Iceland independent parental origin trios regional 2026`
- CC161 · `X11 pre LECA eukaryote lineage Shenzhen phylogenetic independent validation`
- CC229 · `toad mustache spadefoot BRCA1 loss lineage genomic evidence`
- CC233 · `MRI phase sleep EEG slow waves replication independent scanner ds005127 site:sciscape.io`
- CC273 · `five hair cell genes loss mammals repeated phylogeny inner ear`
- CC281 · `sarcalumenin SRL frameshift muscle carrier isoform counts heterozygotes`
- CC289 · `lanternfish loss luteinizing hormone genomic fish absence`
- CC290 · `MC38 lines provenance distinct tumors genomic classification 2026`
- CC25 · `site:pubmed.ncbi.nlm.nih.gov Miller microprotein atlas frontal cortex 2026`
- CC25 · `"LINC03112" OR "DHRSX" conserved 42 codon peptide mass spectrometry brain site:sciscape.io OR site:pubmed.ncbi.nlm.nih.gov OR site:biorxiv.org`
