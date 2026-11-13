# Finding and reading results

> [!IMPORTANT]
> **Open the CIF named in the latest result table**
>
> Start with the result table for the stage you ran. It records current structure paths, sample identities, processing status and measured values. Scoring and refinement can change filenames, so follow the latest table when opening a structure.

## Find the right report

| Workflow | First files to open |
| --- | --- |
| Direct generation | `<run>/<task>/result.csv`, `resolved_config.yaml`, `logs/design.log` |
| Generation-integrated PartiScore | Task `result.csv` and interface-level `partiscore.csv` |
| Standalone scoring | `score.csv` inside each supplied structure directory |
| Pipeline | Run `summary.csv`, then task `round_N/result.csv`, `selection.csv` and `final/` |
| Standalone validation | `<task>/validate/<method>/metrics.csv`, `success.csv`, `summary.json` |
| Sequence/ligand screening | `<out>/<task>/scores.csv`, `samples.csv`, `rankings/` |
| Physical postfilter | `postfilter/metrics.csv`, `success.csv`, `summary.json` |

Keep saved configurations and the original inputs with a run. Validation `.state/` and `refolds/` support recovery and metric recomputation. Pipeline `tasks.yaml`, `config.yaml` and `.work/` preserve task/workflow identity; `msa.csv` identifies shared search evidence.

## Read a generation row

`filename` points to the retained structure. `base_sample_id` follows its original request. `design_chains` stores final chain labels, modalities, sequences and residue counts as JSON. `design_sequence` is a convenient single-chain view; joint designs use the complete chain metadata.

`bond_constraints`, `fixed_restypes`, motif fields and the resolved task explain the authored conditions. Inspect the CIF bond graph and coordinates when checking a connection.

> [!TIP]
> **Check processing status before ranking**
>
> Read `postprocess_status`, sample `error` and the scoring status/source fields before sorting numerical columns. These fields identify which structures completed the requested processing.

In the [lactam case](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Lactam-and-Isopeptide-Design), bracketed sample 1 has these actual fields after offline relaxation:

| Field | Value |
| --- | --- |
| `filename` | `sample1.cif` |
| `postprocess_status` | `succeeded` |
| `refined_partiscore_status` | `ok` |
| `refined_partiscore_source` | `refined` |
| `refined_partiscore_score` | 1.791393 |
| `refined_partiscore_pair_count` | 40 |

Here `weights: raw` selects checkpoint parameters; the coordinate source is `refined`. Fresh score-enabled generation also publishes `final_partiscore`, `score_rank` and ranked filenames. This recovered run retains its original sample filenames and `refined_partiscore_*` columns.

## Follow filtering and selection

Validation `metrics.csv` has one row per sequence slot. Several passing slots can belong to one generated backbone. Compare planned, completed, evaluated and passing counts using `summary.json`, with separate sequence/backbone denominators.

Pipeline `result.csv` describes evaluation outcomes; `selection.csv` records which eligible candidates advance. For final model winners and rejection reasons, inspect `final/predictions/proposal*.json`. Multi-method finals add `filter_results.csv` and publish per-method representatives with `method_passed` metadata. The pipeline's own stages control refinement and scoring; see [OpenMM](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation).

In the recorded case tables, **model requests** counts uncached prediction requests. **Cache hits** counts reused requests; **passing slots** includes eligible cached duplicates. **Selected** counts the candidates retained after deduplication and selection. A round with zero selected candidates makes no final prediction. Backend structure samples, complex/monomer calculations and affinity samples follow their own saved settings. Inspect the configured criteria beside these counts; the ligand preset's empty criteria list retains chemically valid predictions directly.

[Refolding and validation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Refolding-and-Validation) · [Search and ranking](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Search-and-Ranking)

## Reuse a downloaded case

The Wiki stores the recorded task leaf at `assets/cases/ID/results/recorded/ID/`. Prepare a native run with source paths bound to your current checkout:

```bash
cd assets/cases/mdm2-lactam
python ../../tools/prepare_results.py --case .
partidesign validate results/reusable --task mdm2-lactam \
  --method esmfold2-fast --model-dir "$MODEL_DIR" --plan
```

`results/reusable/mdm2-lactam/` contains regular copies of the original CIFs and CSV, a one-task configuration, and a hash receipt. The recorded files stay together under `results/recorded/`. Use a fresh `--out` when rebinding after moving the case.
