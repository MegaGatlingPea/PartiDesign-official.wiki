# De Novo RNA/DNA Design

Generate a short nucleic-acid scaffold before choosing a receptor or binding motif. This is a useful starting point for constructing RNA devices or comparing sequence–structure alternatives at a fixed size.

## Start with a free RNA chain

The bundle requests two 24-nucleotide RNA candidates:

```yaml
rna-denovo:
  input: null
  sample_num: 2
  design_chains: [{R: rna}]
  design_length: {R: [24]}
  postprocess: false
  score: false
```

With no input, sequence condition or coordinate motif, the model generates both identity and conformation. `sample_num` controls requests per length. A grid or explicit length list can compare several scaffold sizes in the same task.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-denovo/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-denovo/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-denovo/run.sh).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/rna-denovo
partidesign design task.yaml --task rna-denovo --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task rna-denovo --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The `nuc` workflow keeps the demonstration small: one round, MPNN count 1 and one final sample per selected candidate. `--msa off` removes the service requirement for the demo. Pipeline generation disables task scoring and postprocessing, and the single round has zero between-round relaxation stages.

## Specify a more focused scaffold

Change `{R: rna}` to `{D: dna}` and update the length mapping's chain key to generate DNA. RNA uses A/C/G/U; DNA uses A/C/G/T. Add sparse `condition.sequence` entries to reserve bases while keeping other positions free. Add [secondary structure](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Nucleic-Acid-Secondary-Structure) when the desired scaffold includes a defined stem and loop.

Read `runs/design/rna-denovo/result.csv` and inspect base stacking, backbone continuity and diversity across the candidates. Pipeline phase counts appear in `runs/pipeline/summary.csv`; shortlisted candidates receive final records under `runs/pipeline/rna-denovo/final/`. Carry a selected scaffold into [motif scaffolding](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Nucleic-Acid-Motif-Scaffolding) when local geometry becomes part of the next task.

![Recorded PartiDesign structure for rna-denovo](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-denovo.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-denovo.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-denovo` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-denovo/results/recorded/rna-denovo/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-denovo/results/recorded/rna-denovo/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT rna-denovo -->
## Pipeline result: `rna-denovo`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 4 | 4 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-denovo/final/success/final_c0000001.cif).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-denovo -->
