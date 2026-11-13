# partidesign cluster

Measure diversity among passing generated backbones, or group designed ligands by molecular identity/scaffold. These CPU operations read existing result metadata and write diversity reports.

```bash
partidesign cluster inference/first_run --task protein_fixture --plan
partidesign cluster inference/first_run --task protein_fixture \
  --tm-threshold 0.5 --workers 4
```

Polymer input is one or more run/task directories, validation method directories or `success/` directories. Keep each task's current `result.csv` and referenced generated structures together. The backbone comparison uses these generated coordinates; validated refolds remain separate evaluation evidence.

## Polymer clustering

US-align compares selected design-polymer backbones on CPU. Task, validation method, criterion and design-polymer composition remain separate. Duplicate passing sequence slots belonging to one generated backbone are collapsed before comparisons.

| Option | Use and default |
| --- | --- |
| `RUN_TASK_OR_SUCCESS ...` | One or more existing result directories. |
| Repeatable `--task`, `--method`, `--criteria` | Select cohorts; criteria remain separate. |
| `--tm-threshold VALUE` | Mean of both length-normalized TM-scores; default 0.5, range `(0, 1]`. |
| `--workers N` | Concurrent selected directories; default 16, allowed 1–16. |
| `--usalign FILE` | Explicit executable; otherwise use the active environment, then `PATH`. |
| `--group-by identity\|murcko` | Select grouping by chemical identity or scaffold. |
| `--plan` | Preview inputs and comparison/group counts. |

Each worker uses one CPU thread. CPU availability and the number of selected directories bound concurrency. `--plan` helps estimate pair comparisons before starting larger cohorts. A single selected directory stays within its own worker's processing scope.

## Ligand grouping

```bash
partidesign cluster inference/ligands --method boltz2 \
  --group-by identity --plan
partidesign cluster screen_results --task ligand_screen \
  --method boltz2 --group-by murcko
```

Validation grouping reads authoritative designed-ligand SMILES from `result.csv` design-chain metadata. Screen grouping reads complete ligand rows and their candidate manifest in `.screen.json`. Preserve that metadata; structure coordinates are unnecessary for chemical grouping.

`identity` uses canonical isomeric SMILES, retaining charge, stereo, isotopes and the authored tautomer/protonation state. `murcko` retains scaffold heteroatoms and bond types. Acyclic molecules with empty scaffolds use exact molecular identity, so unrelated acyclic molecules stay in separate groups. Multi-ligand keys preserve chain assignments.

All group members remain in the detail report. The representative is the first candidate in natural ID order. Screen cohorts are labeled `screen_complete`; `--criteria` applies to validation cohorts and is rejected for screen input.

## Reports and repeated runs

Polymer reports are `clusters.csv` and `cluster_summary.csv` under the selected validation method directory. Chemical modes write `chemical_identity_clusters.csv`/`chemical_identity_summary.csv` or the corresponding `chemical_murcko_*` pair. Screen reports go under `<screen-task>/cluster/<method>/`.

An empty legitimate success set yields zero-count reports. Repeating the command recalculates and replaces the selected reports. Chemical modes keep polymer reports and the other chemical mode's files intact. Use separate result snapshots when preserving alternative threshold analyses.

[Clustering and chemical-grouping reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/cluster.md)
