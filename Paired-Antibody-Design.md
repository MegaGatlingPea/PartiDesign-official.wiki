# Paired VH/VL Design

Design a paired variable fragment against human PD-L1, an immune-checkpoint ligand. The target is chain A from [7UXQ](https://www.rcsb.org/structure/7UXQ), whose deposited complex contains PD-L1 and a Helicon polypeptide. This task introduces antibody variable domains around the retained target.

## Define the design

Map scaffold roles VH and VL to output chains H and L. The task samples `adalimumab.6cr1` and `belimumab.5y9k`, makes all six CDRs mutable, uses each scaffold’s official CDR length ranges, and retains framework identities. `sample_num: 2` is the combined initial count across the scaffold choices.

```yaml
pdl1-fv:
  format: antibody
  sample_num: 2
  antibody:
    scaffold:
    - adalimumab.6cr1
    - belimumab.5y9k
    chains:
      VH: H
      VL: L
    template: true
    design:
      VH:
        cdrs:
        - CDR1
        - CDR2
        - CDR3
        lengths:
          CDR1: official
          CDR2: official
          CDR3: official
        framework: false
      VL:
        cdrs:
        - CDR1
        - CDR2
        - CDR3
        lengths:
          CDR1: official
          CDR2: official
          CDR3: official
        framework: false
  antigen:
    input: inputs/7uxq.cif
    crop:
      include:
      - A
  score: false
  postprocess: false
```

## Run the case

Enter `assets/cases/pdl1-fv` in the [downloaded Wiki cases](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign design task.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 \
  --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-fv/task.yaml) · [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-fv/workflow.yaml) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-fv/run.sh). The antigen input path is recorded in the task.

The supplied workflow uses one round, one MPNN proposal alongside the current sequence, and one final Mol-1-constraint sample per candidate. ESMFold2-fast handles iteration. `--msa off` keeps the example query-only. The native antibody campaign uses three rounds and five final samples; see [Runtime Pipeline](Runtime-Pipeline).

## Inspect the candidates

Read `runs/design/pdl1-fv/result.csv` for the realized scaffold, CDR lengths, sequences and CIF filename. View the antigen and variable domains together, then inspect CDR placement around the interface. Compare proposed sequences only at their permitted CDR and framework positions.

![Recorded PartiDesign structure for pdl1-fv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdl1-fv.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdl1-fv.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `pdl1-fv` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-fv/results/recorded/pdl1-fv/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdl1-fv/results/recorded/pdl1-fv/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


[Antibody syntax](Task-YAML-Antibodies) · [Partial references](Task-YAML-Partial)

<!-- BEGIN NATIVE PIPELINE RESULT pdl1-fv -->
## Pipeline result: `pdl1-fv`

`pipeline-antibody` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/pdl1-fv/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/pdl1-fv/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/pdl1-fv/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_antibody` (4 slots), with `rfd4_target_aligned_binder_rmsd` failing in 4 slots (example `rfd4_target_aligned_binder_rmsd=31.4729`; required `<= 3`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT pdl1-fv -->
