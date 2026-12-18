# Can we identify the source of the signal?

Aggregate evidence review · 18 December 2026

Both questions turn on attribution. The calculations below use published summaries. They do not establish a new lineage or tumor origin.

## CC290 · Which MC38 results survive incomplete classification?

[Anthropic, CC290, Figures 1–2](https://conjectures.claude.com/genome-gazing/290) reports two study sets. Keep them separate because the samples can overlap and multiple laboratories can use the same stock.

| Study set | Assigned | Fourth group among assigned | Fourth group among all, allowing any allocation of unassigned studies |
|---|---:|---:|---:|
| Genotyping | 106/126 | 2/106 = 1.89% | 2/126 to 22/126 = 1.59–17.46% |
| Wider census | 547/734 | 2/547 = 0.37% | 2/734 to 189/734 = 0.27–25.75% |

These bounds assume assigned labels are correct. They describe the studies in hand. They are neither confidence intervals nor estimates of the frequency of independent tumors.

**A robust conclusion and a fragile one.** The two largest groups together account for at least (54 + 46)/126 = 79.37% of the genotyping set under any allocation. The ordering of the smallest groups is fragile. Assigning three of the 20 unresolved studies to group four and none to C makes the counts 5 versus 4. In the wider census, reaching an illustrative 5% share requires at least 35 of 187 unresolved studies in group four, since 37/734 exceeds 5% and 36/734 falls short. That would require 18.72% of unresolved studies in this group, far above the assigned fraction. This threshold quantifies the sensitivity to selective classification. It gives no reason to assume that allocation occurred.

[Schrörs et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10030996/) found that two stocks shared 35.3% of nonsynonymous variants. CC290 places those stocks together in A and uses the publication in its analysis. The between-group count of 1/666 shared selected markers (0.15%) uses a different denominator and selection rule. Treating the two percentages as a replication or a fold change would be misleading. Genetic heterogeneity predates CC290. The claim of four separate tumors still depends on whether filtering obscured common ancestry, and the fourth group's historical identity requires independent provenance records.

## CC161 · Does geographic recurrence establish the X11 branch?

[Anthropic, CC161, Figures 1–3](https://conjectures.claude.com/genome-gazing/161) reports a rank correlation of 0.75 in 34 held-out Texas runs. The gap over the stronger reported control is 0.75 − 0.44 = **0.31**. In Hong Kong the corresponding descriptive gap is 0.85 − 0.76 = **0.09**. Different control sets and dependencies among runs prevent a direct significance comparison. The Texas holdout tests co-occurrence. An organism living alongside X11 could generate the same pattern.

The stem placement has a separate problem. In the reported reanalysis the log-likelihood advantage spans −3 to +24 across specifications, so even the direction changes. This range reflects model choices. It is not a sampling interval. The report also says that mixtures of unrelated sources could reproduce the protein signal. A stable association and a disputed branch can coexist.

Two external findings help interpret this uncertainty.

- [Zhang et al. (2025)](https://pubmed.ncbi.nlm.nih.gov/40335687/) added 223 Asgard genomes and inferred a different placement of eukaryotes relative to Heimdallarchaeia from earlier work. This illustrates how reference composition can affect deep branches.
- [Struillou et al. (2026)](https://doi.org/10.1093/ismeco/ycag253) found broad agreement for most GTDB-derived Asgard entries and substantial annotation problems in SILVA. CC161 reports GTDB references. Transferring the SILVA warning wholesale to X11 would overstate the evidence against it.

Neither study independently places X11. A decisive update would require evidence linking the signals to the same source and independent support for the branch across plausible reference trees.

**Decision.** Prioritize MC38 provenance records for a near-term audit. Keep X11 under review until evidence addresses source linkage or branch placement directly.
