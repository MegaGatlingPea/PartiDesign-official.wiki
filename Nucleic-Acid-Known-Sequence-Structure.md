# Structure Generation from Known Sequences

Generate candidate conformations for a supplied nucleic-acid sequence. This task provides a structural starting point for a synthetic DNA oligomer before adding a receptor, motif or pairing constraint.

## Supply the complete sequence

The demonstration uses the fixed 16-nucleotide DNA strand `ATCCTAGTTATAGGAT`:

```yaml
dna-known:
  input: null
  sample_num: 2
  design_chains: [{D: dna}]
  condition:
    sequence:
      D: ATCCTAGTTATAGGAT
  postprocess: true
  score: false
```

The sequence determines both identities and length, so `design_length` is omitted. Coordinates remain generated. Direct `design` requests OpenMM refinement through `postprocess: true`, with the default `override: true`.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-known/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-known/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-known/run.sh).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/dna-known
partidesign design task.yaml --task dna-known --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task dna-known --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The `nuc` workflow sets one round, MPNN count 0 and one final sample per selected candidate. The task's fixed identities remain protected during the workflow. `--msa off` is the public demo choice. Pipeline generation disables task score/postprocess, and the one-round recipe has zero between-round relaxation stages.

## Adapt and inspect

Replace the full string to model another DNA oligomer. For RNA, change the modality and use the A/C/G/U alphabet. To model an intended duplex or hairpin, declare compatible chains and pairing conditions. To dock a known sequence, add a source receptor as retained context; see [RNA Docking](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/RNA-Docking).

Check sequence identity, base stacking and backbone continuity in the exported CIFs. Read `runs/design/dna-known/result.csv` for candidate and relaxation status. Pipeline counts are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/dna-known/final/`. Use a new output directory for a new sequence or independent run.

![Recorded PartiDesign structure for dna-known](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/dna-known.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/dna-known.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `dna-known` | 2 | 2 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-known/results/recorded/dna-known/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-known/results/recorded/dna-known/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


The supplied fixed-identity workflow sets MPNN count to zero and retains GT for prediction.

<!-- BEGIN NATIVE PIPELINE RESULT dna-known -->
## Pipeline result: `dna-known`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-known/round_1/.work/state.json) | `esmfold2-fast` | 1 | 1 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-known/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-known/round_1/selection.csv).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_af3_na_monomer` (2 slots), with `na_token_center_rmsd` failing in 2 slots (example `na_token_center_rmsd=16.9993`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT dna-known -->
