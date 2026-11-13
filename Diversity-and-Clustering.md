# Diversity analysis and clustering

Use diversity analysis to choose a manageable set of structurally or chemically distinct candidates from an accepted pool. Keep quality metrics beside cluster membership when selecting structures for follow-up.

## Cluster passing polymer backbones

```bash
partidesign cluster inference/binder_run --task binder --plan
partidesign cluster inference/binder_run --task binder \
  --tm-threshold 0.5 --workers 4
```

Input is a saved run/task, validation method or success directory with passing records. The command resolves the original generated structures through the current `result.csv`. Multiple passing sequence slots from the same generated backbone contribute one backbone.

US-align compares design chains using protein Cα or nucleic-acid C3′ traces. Each design chain stays separate, and context is excluded. Task, method, criterion and design-polymer composition form separate cohorts. The pair score is the mean of both length-normalized TM-scores; the default threshold is 0.5.

The implemented greedy algorithm selects the unassigned structure with the largest threshold neighborhood as the next center. That center becomes the representative, and its matching neighbors form a cluster. Ties follow natural sample order. Each member matches its center; inspect pairwise relationships when choosing several members from one cluster.

`clusters.csv` records membership, cluster size, representative, `is_representative` and TM-score to the representative. `cluster_summary.csv` reports backbone, cluster and singleton counts. Repeating the command recalculates the selected reports. Representatives capture neighborhood coverage; use validation/PartiScore columns when choosing the strongest candidate within each group.

## Group designed ligands

```bash
partidesign cluster inference/ligands --method boltz2 \
  --group-by identity --plan
partidesign cluster screen_results --task ligand_screen \
  --method boltz2 --group-by murcko
```

Chemical grouping reads authoritative designed-ligand SMILES from validation `result.csv`, or from screen candidate manifests for complete ligand rows. It operates on the declared chemistry without reading structure coordinates.

| Mode | Grouping rule |
| --- | --- |
| `identity` | Canonical isomeric SMILES retaining charge, stereo, isotopes and authored tautomer/protonation state |
| `murcko` | Murcko scaffold retaining heteroatoms and bond types; empty scaffolds fall back to exact molecular identity |

Every member remains in the detail report. Chemical representatives follow natural candidate-ID order. Select follow-up molecules using their own scores and chemistry alongside scaffold coverage. Screen cohorts are `screen_complete`; validation criteria remain available for validation cohorts.

Chemical reports are `chemical_identity_clusters.csv`/`chemical_identity_summary.csv` or the corresponding `chemical_murcko_*` pair. Validation reports live under the method directory; screen reports use `<task>/cluster/<method>/`.

## Recognize pipeline sequence clustering

Pipeline first-round clustering uses normalized token edit distance to diversify sequences, with an exact K cut and score-based selection. Standalone `cluster` uses structural traces. Their representatives answer different selection questions; preserve sequence, backbone and scaffold diversity summaries as separate columns.

[Runtime Cluster](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Cluster) · [Clustering reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/cluster.md)
