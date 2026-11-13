# Backbone-Conditioned Protein Redesign

Generate new protein sequence around an existing fold. This is useful when the structural arrangement already fits a downstream task and the next step is to explore compatible residue identities and side-chain packing.

The recipe uses a complete 100-residue chain `P` from the bundled protein refold. Source coordinates provide the protein's representative centers, and generation supplies compatible sequence and all-atom structure.

## Task

```yaml
protein-backbone:
  input: inputs/protein_refold.cif
  sample_num: 2
  design_chains: [{P: protein}]
  condition:
    backbone: [P]
  postprocess: false
  score: false
```

The input supplies the chain length. Standard protein residue identities remain designable. For proteins, `condition.backbone` conditions the CA centers. Use a [contig motif](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Motifs) to retain selected identities or additional atom groups. A complete `condition.sequence` fixes sequence identity while leaving structure generation active.

The bundle contains the [source CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-backbone/inputs/protein_refold.cif), [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-backbone/task.yaml) and [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-backbone/workflow.yaml). Replace the source with a complete chain of your own, update its chain ID in both fields, and preserve any required ligand context.

## Run

From the cloned Wiki's `assets/cases/protein-backbone`, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task protein-backbone \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task protein-backbone \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

Direct results are under `runs/design/protein-backbone/`; pipeline records are under `runs/pipeline/protein-backbone/`. The compact workflow adds one MPNN proposal per parent, refolds the candidate sequences and evaluates one final prediction per shortlist entry.

Align each candidate to the source CA atoms, inspect core packing and review design-to-refold consistency. For local structural exploration around a complete candidate, use [partial diffusion](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Partial), which supplies a reference geometry and an explicit sampling fraction.

![Recorded PartiDesign structure for protein-backbone](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-backbone.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-backbone.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `protein-backbone` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-backbone/results/recorded/protein-backbone/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-backbone/results/recorded/protein-backbone/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT protein-backbone -->
## Pipeline result: `protein-backbone`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 4 | 4 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-backbone/final/success/final_c0000001.cif).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT protein-backbone -->
