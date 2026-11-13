# Ligand Pose Generation from an Input Structure

Generate new poses while retaining a source ligand's complete chemical identity. The example uses human KRAS G12C from [6OIM](https://www.rcsb.org/structure/6OIM) and the source MOV component, the bound form of [AMG 510](https://www.rcsb.org/ligand/MOV).

## Preserve elements and internal connectivity

```yaml
kras-pose-dock:
  input: inputs/lig_redesign_prot.cif
  sample_num: 2
  design_chains: [{L: ligand}]
  condition:
    ligand:
      L: {mode: type_bond}
  postprocess: true
  score: true
```

`type_bond` reads L's elements and internal graph from the input. Its atom count follows that graph, and its coordinates are generated. The protein remains context, with its source Cys12–MOV covalent connection retained. In this input, protein CIF position A26 is author Cys12; its SG connects to ligand L:C25 by a single bond. This separates the pose question from the [scaffold-hopping task](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Ligand-Scaffold-Hopping), which also generates chemistry.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/inputs/lig_redesign_prot.cif).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-pose-dock
partidesign design task.yaml --task kras-pose-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-pose-dock --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct generation requests PartiScore and OpenMM. The covalent-pose workflow uses ESMFold2-fast for one iteration round, MPNN count 0, and one final ESMFold2-standard sample. `--msa off` is the public demo setting. Pipeline generation disables task score/postprocess; the one-round recipe has zero between-round relaxation stages.

## Retain and extend the topology

This source already supplies the Cys12 SG–MOV C25 bond. Additional protein–ligand bond constraints belong under `condition.bond`. When covalent attachment is part of a new design brief, declare the source protein endpoint and stable ligand atom name, together with the intended order and eligible leaving atoms. Use the [bond guide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds) to keep identity, atom names and product chemistry consistent.

Inspect ligand graph retention, pose agreement with the source, protein contacts and local geometry. Read `runs/design/kras-pose-dock/result.csv`; pipeline summaries are at `runs/pipeline/summary.csv`, with final predictions and decisions under `runs/pipeline/kras-pose-dock/final/`. Keep the source's atom names when authoring additional constraints.

![Recorded PartiDesign structure for kras-pose-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pose-dock.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pose-dock.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-pose-dock` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/results/recorded/kras-pose-dock/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/results/recorded/kras-pose-dock/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT kras-pose-dock -->
## Pipeline result: `kras-pose-dock`

`pipeline-covalent-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/round_1/.work/state.json) | `esmfold2-fast` | 1 | 1 | 2 (retained) | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/final/.work/state.json) | `esmfold2-standard` | 1 | 0 | 1 (retained) | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/kras-pose-dock/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-pose-dock -->
