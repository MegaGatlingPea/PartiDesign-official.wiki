# De Novo Protein Design

Build a protein without a target or structural reference. This is a useful starting point for generating compact scaffolds before adding a binding site, catalytic motif or fusion partner.

The `protein-denovo` recipe asks for two independent 100-residue proteins. Sequence and coordinates are generated together. A single fixed length makes the first run easy to inspect and gives later redesign steps a common size.

## Task

```yaml
protein-denovo:
  input: null
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [100]}
  hotspot: null
  postprocess: false
  score: false
```

There is no source geometry or retained molecular context. Chain `P` is the entire product. To explore several sizes, use `P: [80, 100, 120]`; with `sample_num: 2`, this requests six structures. Secondary-structure conditions can guide the fold when the application calls for a particular architecture. See [Secondary-Structure Conditions](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure).

## Run

Clone the [Wiki repository](https://github.com/MegaGatlingPea/PartiDesign-official/wiki), enter `assets/cases/protein-denovo`, and set `MODEL_DIR` to the downloaded model root. The bundle contains the [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-denovo/task.yaml) and [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-denovo/workflow.yaml).

```bash
partidesign design task.yaml --task protein-denovo \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task protein-denovo \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The supplied workflow performs one refolding round, proposes one MPNN sequence alongside each generated sequence, and uses one ESMFold2-standard final prediction per shortlisted candidate. Use the [native pipeline defaults](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline) for a three-round search with larger final sampling.

Inspect `runs/design/protein-denovo/result.csv` and its CIFs for sequence variety and fold geometry. Pipeline records live under `runs/pipeline/protein-denovo/`; compare refolding consistency and confidence before choosing scaffolds for the next task.

![Recorded PartiDesign structure for protein-denovo](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-denovo.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-denovo.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `protein-denovo` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-denovo/results/recorded/protein-denovo/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-denovo/results/recorded/protein-denovo/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT protein-denovo -->
## Pipeline result: `protein-denovo`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 4 | 4 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-denovo/final/success/final_c0000001.cif).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT protein-denovo -->
