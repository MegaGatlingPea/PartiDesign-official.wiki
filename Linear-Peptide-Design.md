# Linear Peptide Binder Design

Generate a 15-residue peptide for the p53-binding cleft of human MDM2. [1YCR](https://www.rcsb.org/structure/1YCR) provides the biological reference for this interface.

This case leaves all peptide identities and coordinates open, allowing the model to choose a binding pose and sequence. It provides a starting point for comparing the cyclic, disulfide and chemically bridged variants in this cookbook.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Task

```yaml
mdm2-linear:
  input: inputs/mdm2.pdb
  sample_num: 2
  design_chains: [{P: peptide}]
  design_length: {P: [15]}
  hotspot: A29/A33/A36-37/A42/A47/A68/A71
  score: false
  postprocess: false
```

The [input](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-linear/inputs/mdm2.pdb) contains an 83-residue MDM2 crop, chain `A`, locally numbered 1–83. The hotspot selector follows those local numbers. Peptide chain `P` is generated around this surface. The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-linear/task.yaml) uses ordinary linear polymer connectivity and supplies no secondary-structure condition.

Change `design_length` to compare peptide sizes. Sparse `condition.sequence` entries can retain selected interaction anchors while allowing the remaining positions to vary. For a complete known peptide sequence, use the [peptide docking example](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Peptide-Docking), with OpenMM and PartiScore enabled.

## Run

From the cloned Wiki's `assets/cases/mdm2-linear`, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-linear \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-linear \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-linear/workflow.yaml) performs one sequence/refolding round, adds one MPNN proposal per initial peptide and uses one final prediction per shortlisted sequence. For standard protein–peptide evaluation, the PPI preset supplies paired AF2 final validation.

Inspect `runs/design/mdm2-linear/` for direct CIFs and sequences. Review refolding and criteria under `runs/pipeline/mdm2-linear/`. Compare peptide placement against the same MDM2 surface, examine buried hydrophobic groups and inspect the exposed termini before choosing positions for a chemical constraint.

![Recorded PartiDesign structure for mdm2-linear](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-linear.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-linear.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-linear` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-linear/results/recorded/mdm2-linear/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-linear/results/recorded/mdm2-linear/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-linear -->
## Pipeline result: `mdm2-linear`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 2 | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/final/.work/state.json) | `esmfold2-standard` | 2 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-linear/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_peptide_binder` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.283`; required `> 0.6`).

`final`: Metric filtering rejected 2 logical slots; most frequent criterion `af3_peptide` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.3097`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-linear -->
