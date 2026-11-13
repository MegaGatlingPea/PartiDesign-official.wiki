# Secondary-Structure-Guided Nucleic Acid Design

Generate a small RNA scaffold with a five-base-pair stem and an exposed five-nucleotide loop. This gives a defined structural starting point for placing a recognition loop or assembling a larger RNA element.

## Describe the stem and loop

The `rna-ss` bundle generates 15 nucleotides. Its token and pair channels specify which final positions form the stem:

```yaml
# Inside condition in the bundled length-15 RNA task.
secondary_structure:
  coarse: {R: paired}
  token:
    R:
      paired: "1-5,11-15"
      unpaired: "6-10"
  pair:
    paired: [[R1, R15], [R2, R14], [R3, R13], [R4, R12], [R5, R11]]
    unpaired: [[R6, R10]]
```

The coarse channel supplies a whole-chain preference. Token labels distinguish stem from loop, and the five paired relations specify the opposing stem positions. The unpaired relation marks the selected loop endpoints. Sequence identities remain generated.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ss/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ss/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ss/run.sh).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/rna-ss
partidesign design task.yaml --task rna-ss --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task rna-ss --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The workflow uses one round, MPNN count 1 and one final sample per selected candidate. MSA is disabled in the demo command. Pipeline generation disables task scoring/postprocessing, and this one-round recipe has zero between-round relaxation stages.

## Change the topology

Adjust length, token ranges and pair endpoints together when changing stem or loop size. Fix selected bases with sparse sequence conditions if the loop must carry a sequence feature. For a duplex, declare both chains and use cross-chain `paired` relations; nucleic-acid `unpaired` relations stay within one chain.

Inspect the actual base-pair arrangement and loop exposure in candidate CIFs. Read `runs/design/rna-ss/result.csv`; start with `runs/pipeline/summary.csv` and follow any shortlisted candidates to final evaluation. The [SS syntax guide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure) explains compatible ranges and conflict checks.

![Recorded PartiDesign structure for rna-ss](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-ss.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-ss.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-ss` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ss/results/recorded/rna-ss/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ss/results/recorded/rna-ss/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT rna-ss -->
## Pipeline result: `rna-ss`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/round_1/.work/state.json) | `esmfold2-fast` | 3 | 1 | 4 | 3 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/final/.work/state.json) | `esmfold2-standard` | 3 | 0 | 3 | 3 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ss/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-ss -->
