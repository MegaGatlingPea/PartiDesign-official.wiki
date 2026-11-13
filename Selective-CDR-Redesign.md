# Selective CDR Redesign

Explore heavy-chain CDR3 sequence and length changes against human PD-L1 while retaining the other variable-domain identities. The receptor context comes from [7UXQ](https://www.rcsb.org/structure/7UXQ). The paired `adalimumab.6cr1` scaffold derives from the [6CR1 EFab structure](https://www.rcsb.org/structure/6CR1).

## Define the design

Select only `antibody.design.VH.cdrs: [CDR3]`, with `lengths.CDR3: official`. Set `VL: {}` to retain the full VL sequence. Framework identities stay fixed. CDR geometry is generated, including CDRs with fixed identities. For a fixed-length experiment, replace `official` with `native` or an explicit count.

```yaml
pdl1-cdr3:
  format: antibody
  sample_num: 2
  antibody:
    scaffold: adalimumab.6cr1
    chains:
      VH: VH
      VL: VL
    design:
      VH:
        cdrs:
        - CDR3
        lengths:
          CDR3: official
      VL: {}
    template: true
  antigen:
    input: inputs/7uxq.cif
    crop:
      include:
      - A
  score: false
  postprocess: false
```

## Run the case

Enter `assets/cases/pdl1-cdr3` in the [downloaded Wiki cases](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign design task.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 \
  --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-cdr3/task.yaml) · [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-cdr3/workflow.yaml) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-cdr3/run.sh). The antigen input path is recorded in the task.

The supplied workflow uses one round, one MPNN proposal alongside the current sequence, and one final Mol-1-constraint sample per candidate. ESMFold2-fast handles iteration. `--msa off` keeps the example query-only. The native antibody campaign uses three rounds and five final samples; see [Runtime Pipeline](Runtime-Pipeline).

## Inspect the candidates

Read `runs/design/pdl1-cdr3/result.csv` for the realized scaffold, CDR lengths, sequences and CIF filename. View the antigen and variable domains together, then inspect CDR placement around the interface. Compare proposed sequences only at their permitted CDR and framework positions.

![Recorded PartiDesign structure for pdl1-cdr3](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdl1-cdr3.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdl1-cdr3.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `pdl1-cdr3` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-cdr3/results/recorded/pdl1-cdr3/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-cdr3/results/recorded/pdl1-cdr3/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


[Antibody syntax](Task-YAML-Antibodies) · [Partial references](Task-YAML-Partial)

<!-- BEGIN NATIVE PIPELINE RESULT pdl1-cdr3 -->
## Pipeline result: `pdl1-cdr3`

`pipeline-antibody-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/pdl1-cdr3/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/pdl1-cdr3/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/pdl1-cdr3/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_antibody` (4 slots), with `rfd4_target_aligned_binder_rmsd` failing in 4 slots (example `rfd4_target_aligned_binder_rmsd=51.8252`; required `<= 3`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT pdl1-cdr3 -->
