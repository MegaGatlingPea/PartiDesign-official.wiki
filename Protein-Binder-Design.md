# Protein Binder Design

Design an 80-residue protein against the extracellular insulin receptor. The receptor mediates insulin signaling; this case explores a compact binding partner at a selected receptor surface. The input is the human receptor fragment from [4ZXB](https://www.rcsb.org/structure/4ZXB).

## Task

The [task YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-binder/task.yaml) retains receptor chain `E`, author residues 6–155, and generates chain `Z`. The [input crop](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-binder/inputs/Insulin_4zxb_crop.pdb) contains 150 receptor residues.

```yaml
insr-binder:
  input: inputs/Insulin_4zxb_crop.pdb
  sample_num: 2
  postprocess: false
  score: false
  design_chains: [{Z: protein}]
  design_length: {Z: [80]}
  hotspot: E64/E88/E96
```

Hotspots identify the desired receptor surface using the crop's retained author numbering. Chain `E` stays as context; chain `Z` has a newly generated sequence and structure. Change the hotspot selector to move the intended interface, or add lengths to compare binder sizes. Keep each selected residue in the input when making a smaller crop.

## Run

From the cloned Wiki's `assets/cases/insr-binder` directory, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task insr-binder \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task insr-binder \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [compact workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-binder/workflow.yaml) uses the protein preset, one round, one MPNN proposal per parent and one final ESMFold2-standard prediction. The command uses query-only prediction inputs. For a larger campaign, enable shared receptor MSA with `--msa auto`; the [PPI preset](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline) adds its paired AF2 final protocol.

Read direct generations in `runs/design/insr-binder/`. In `runs/pipeline/insr-binder/`, inspect interface confidence, design-to-refold agreement and final criteria alongside the receptor contacts. Overlay shortlisted binders on the same receptor to compare epitope coverage and binding orientation.

![Recorded PartiDesign structure for insr-binder](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-binder.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-binder.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `insr-binder` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-binder/results/recorded/insr-binder/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-binder/results/recorded/insr-binder/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT insr-binder -->
## Pipeline result: `insr-binder`

`pipeline-insr` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 1 | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/final/.work/state.json) | `esmfold2-standard` | 1 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-insr/insr-binder/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 3 logical slots; most frequent criterion `pipeline_protein_binder` (3 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.3113`; required `> 0.6`).

`final`: Metric filtering rejected 1 logical slot; most frequent criterion `af3_basic` (1 slot), with `binder_iptm` failing in 1 slot (example `binder_iptm=0.5222`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT insr-binder -->
