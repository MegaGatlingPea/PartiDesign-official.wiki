# Multi-Site Fragment Growth

Generate chemistry from two exit atoms of one retained scaffold. This explores how a fragment can occupy neighbouring regions of the human KRAS G12C pocket, using the prepared [6OIM](https://www.rcsb.org/structure/6OIM) context.

## Declare both exits

The `kras-two-sites` task retains six source atoms and samples 8 heavy atoms in total:

```yaml
# Inside condition.ligand in the bundled task.
L:
  mode: atom_motif
  atoms: [C9, C13, C12, C11, N5, C10]
  attachments:
    - {atom: C12, new_atom: 1, order: single}
    - {atom: C10, new_atom: 2, order: single}
```

Two atoms remain to generate. The six retained atoms form the source pyridine ring. C12 and C10 select distinct exit directions in the source frame and connect to different new endpoints. The model generates the new atoms' identities, geometry and mutual connections. Inspect whether a product forms the intended bridge or separate substituents when comparing candidates.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/inputs/lig_redesign_prot.cif).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-two-sites
partidesign design task.yaml --task kras-two-sites --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-two-sites --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct generation enables OpenMM and PartiScore. The ligand workflow has one round, MPNN count 0 and one final sample per selected candidate. MSA is disabled for the demo. Pipeline generation disables task score/postprocess; this one-round workflow has zero between-round relaxation stages.

## Control endpoints and inspect topology

`new_atom` is a 1-based index among generated atoms. Each attachment uses that shared new-atom inventory. Set the total budget through `design_length`; branch sizes follow the generated graph. A compatible checkpoint preserves the scaffold's internal bonds/non-bonds and the declared scaffold-to-new connections.

Compare both attachment distances, scaffold retention, ring closure and pocket occupancy. Valid-fragment reconstruction retains protected atoms and required endpoints; consult the actual output SMILES and count in `runs/design/kras-two-sites/result.csv`. Pipeline phase counts are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/kras-two-sites/final/`. The [ligand syntax guide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Ligands) details attachment semantics.

![Recorded PartiDesign structure for kras-two-sites](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-two-sites.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-two-sites.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-two-sites` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/results/recorded/kras-two-sites/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-two-sites/results/recorded/kras-two-sites/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT kras-two-sites -->
## Pipeline result: `kras-two-sites`

`pipeline-curated-five-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/round_1/.work/state.json) | `boltz2` | 1 | 1 | 2 (retained) | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/final/.work/state.json) | `boltz2` | 1 | 0 | 1 (retained) | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-two-sites/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/round_1/.work/state.json) | `boltz2` | 1 | 1 | 2 (retained) | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/final/.work/state.json) | `boltz2` | 1 | 0 | 1 (retained) | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-two-sites/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-two-sites -->
