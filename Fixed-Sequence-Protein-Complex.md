# Protein Complex Modeling from Fixed Sequences

Generate complex poses for a fully specified protein against retained target context. This example places a defined 80-residue chain beside the human insulin receptor fragment prepared from [4ZXB](https://www.rcsb.org/structure/4ZXB).

## Fix molecular identities

The bundle declares Z as a protein design chain and supplies its complete amino-acid string. The receptor's sequence comes from the input context. Together these define the complex identities while allowing Z's pose and conformation to be generated.

```yaml
insr-fixed-complex:
  input: inputs/Insulin_4zxb_crop.pdb
  sample_num: 2
  design_chains: [{Z: protein}]
  condition:
    sequence:
      Z: LPAAYNQLTEAQIAELKEAFSMYDKDGDGTISAKELGTVMFSSMHKHLTPEEIEALREADADGDGQIDFAEFLFMMTAKM
  score: true
  postprocess: true
```

This is useful when comparing poses for one selected sequence before changing the sequence-design brief. INSR's signalling role is described in [UniProt P06213](https://rest.uniprot.org/uniprotkb/P06213.txt).

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/inputs/Insulin_4zxb_crop.pdb).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/insr-fixed-complex
partidesign design task.yaml --task insr-fixed-complex --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task insr-fixed-complex --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The protein workflow uses one round, MPNN count 0 and one final sample per selected candidate. Complete sequence conditions protect the binder identities. `--msa off` is the public demo setting. Pipeline generation disables task score/postprocess; this one-round workflow has zero between-round relaxation stages.

## Compare poses and revise the question

Inspect the interface, binder fold, clashes and source-sequence agreement. Read `runs/design/insr-fixed-complex/result.csv`; pipeline phase counts are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/insr-fixed-complex/final/`.

Replace the full sequence to test another defined binder. Use sparse identity conditions and an explicit length plan when selected positions should be redesigned. See [Protein Binder Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Protein-Binder-Design) for that sequence-generation route.

![Recorded PartiDesign structure for insr-fixed-complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-fixed-complex.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-fixed-complex.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `insr-fixed-complex` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/results/recorded/insr-fixed-complex/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/results/recorded/insr-fixed-complex/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


The supplied fixed-identity workflow sets MPNN count to zero and retains GT for prediction.

<!-- BEGIN NATIVE PIPELINE RESULT insr-fixed-complex -->
## Pipeline result: `insr-fixed-complex`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-fixed-complex/round_1/.work/state.json) | `esmfold2-fast` | 1 | 1 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-fixed-complex/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-fixed-complex/round_1/selection.csv).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_protein_binder` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.3113`; required `> 0.6`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT insr-fixed-complex -->
