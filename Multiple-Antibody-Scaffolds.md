# Design from Multiple Scaffolds

Explore VHH scaffold choice against the extracellular domain of human TNFR1. TNFR1 transmits signals from TNF; its extracellular domain provides a target for receptor-binding reagents. The prepared extracellular structure retains chain A, author residues 30–211 (182 residues). [Human TNFR1](https://www.uniprot.org/uniprotkb/P19438/entry).

## Define the design

Supply three compatible VHH sources: `7eow`, `7xl0` and `8coh`. All CDRs are mutable within each source’s official length ranges; framework identities stay fixed. Each request draws one source uniformly. `sample_num: 3` gives three requests in total, and a source can be drawn repeatedly. Descendants retain their selected source and realized CDR layout.

```yaml
tnfr1-scaffolds:
  format: antibody
  sample_num: 3
  antibody:
    scaffold:
    - 7eow
    - 7xl0
    - 8coh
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
        framework: false
  antigen:
    input: inputs/tnfr1.pdb
    crop:
      include:
      - A
  score: false
  postprocess: false
```

## Run the case

Enter `assets/cases/tnfr1-scaffolds` in the [downloaded Wiki cases](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign design task.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --num-workers 4 \
  --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/tnfr1-scaffolds/task.yaml) · [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/tnfr1-scaffolds/workflow.yaml) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/tnfr1-scaffolds/run.sh). The antigen input path is recorded in the task.

The supplied workflow uses one round, one MPNN proposal alongside the current sequence, and one final Mol-1-constraint sample per candidate. ESMFold2-fast handles iteration. `--msa off` keeps the example query-only. The native antibody campaign uses three rounds and five final samples; see [Runtime Pipeline](Runtime-Pipeline).

## Inspect the candidates

Read `runs/design/tnfr1-scaffolds/result.csv` for the realized scaffold, CDR lengths, sequences and CIF filename. View the antigen and variable domains together, then inspect CDR placement around the interface. Compare proposed sequences only at their permitted CDR and framework positions.

![Recorded PartiDesign structure for tnfr1-scaffolds](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/tnfr1-scaffolds.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/tnfr1-scaffolds.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `tnfr1-scaffolds` | 3 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/tnfr1-scaffolds/results/recorded/tnfr1-scaffolds/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/tnfr1-scaffolds/results/recorded/tnfr1-scaffolds/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.


[Antibody syntax](Task-YAML-Antibodies) · [Partial references](Task-YAML-Partial)

<!-- BEGIN NATIVE PIPELINE RESULT tnfr1-scaffolds -->
## Pipeline result: `tnfr1-scaffolds`

`pipeline-antibody-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/tnfr1-scaffolds/round_1/.work/state.json) | `esmfold2-fast` | 6 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/tnfr1-scaffolds/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-antibody-release/tnfr1-scaffolds/round_1/selection.csv).

`round_1`: Metric filtering rejected 6 logical slots; most frequent criterion `pipeline_af3_antibody` (6 slots), with `rfd4_min_ipae_angstrom` failing in 6 slots (example `rfd4_min_ipae_angstrom=15.5807`; required `<= 3`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT tnfr1-scaffolds -->
