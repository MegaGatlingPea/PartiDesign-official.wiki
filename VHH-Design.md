# VHH Design

Design a single-domain binder to the extracellular domain of human GLP1R. GLP1R recognizes the incretin peptide GLP-1; an extracellular-domain binder provides a starting point for a receptor-binding reagent. Chain A of the supplied sequence-based model corresponds to [GLP1R P43220](https://www.uniprot.org/uniprotkb/P43220/entry) residues 21–139.

## Define the design

The output VHH is chain B, using `bindcraft2_vhh`. All three CDRs use the scaffold’s official length ranges. Framework identities at `35/37/45/47/50/59/97-99/115-116` are also mutable. The separate paratope selection includes all CDRs plus its listed framework positions for interface evaluation. `template: true` supplies framework geometry.

```yaml
glp1r-vhh:
  format: antibody
  sample_num: 2
  antibody:
    scaffold: bindcraft2_vhh
    chains:
      VHH: B
    template: true
    design:
      VHH:
        cdrs:
        - CDR1
        - CDR2
        - CDR3
        lengths:
          CDR1: official
          CDR2: official
          CDR3: official
        framework: 35/37/45/47/50/59/97-99/115-116
    paratope:
      VHH:
        cdrs:
        - CDR1
        - CDR2
        - CDR3
        framework: 26/34/51/58-59/95-96/115-116
  antigen:
    input: inputs/glp1r_vhh_01.cif
    crop:
      include:
      - A
  score: false
  postprocess: false
```

## Run the case

Enter `assets/cases/glp1r-vhh` in the [downloaded Wiki cases](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign design task.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 \
  --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-vhh/task.yaml) · [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-vhh/workflow.yaml) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-vhh/run.sh). The antigen input path is recorded in the task.

The supplied workflow uses one round, one MPNN proposal alongside the current sequence, and one final Mol-1-constraint sample per candidate. ESMFold2-fast handles iteration. `--msa off` keeps the example query-only. The native antibody campaign uses three rounds and five final samples; see [Runtime Pipeline](Runtime-Pipeline).

## Inspect the candidates

Read `runs/design/glp1r-vhh/result.csv` for the realized scaffold, CDR lengths, sequences and CIF filename. View the antigen and variable domains together, then inspect CDR placement around the interface. Compare proposed sequences only at their permitted CDR and framework positions.

![Recorded PartiDesign structure for glp1r-vhh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/glp1r-vhh.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/glp1r-vhh.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `glp1r-vhh` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-vhh/results/recorded/glp1r-vhh/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-vhh/results/recorded/glp1r-vhh/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


[Antibody syntax](Task-YAML-Antibodies) · [Partial references](Task-YAML-Partial)

<!-- BEGIN NATIVE PIPELINE RESULT glp1r-vhh -->
## Pipeline result: `glp1r-vhh`

`pipeline-antibody` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/glp1r-vhh/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/glp1r-vhh/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody/glp1r-vhh/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_antibody` (4 slots), with `rfd4_target_aligned_binder_rmsd` failing in 4 slots (example `rfd4_target_aligned_binder_rmsd=53.1692`; required `<= 3`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT glp1r-vhh -->
