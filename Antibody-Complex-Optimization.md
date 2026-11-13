# Antibody Complex Optimization

Explore sequence and geometry changes around an existing GLP1R–VHH complex. The supplied seed contains a human GLP1R extracellular-domain model and a designed VHH. Antigen chain A corresponds to [GLP1R P43220](https://www.uniprot.org/uniprotkb/P43220/entry) residues 21–139; chain B supplies the starting VHH pose.

## Keep the reference layout

The `glp1r-opt` bundle has two entry points. `task.yaml` defines standalone antibody partial sampling. `seeds/annotation.csv` defines the existing-complex input for pipeline. Both retain the concrete `bindcraft2_vhh` scaffold, design permissions and full seed complex. The seed's actual CDR lengths are 7, 5 and 25.

```yaml
partial:
  reference: seeds/glp1r_vhh_01.cif
  fraction: 0.625
  cdr_lengths:
    VHH: {CDR1: 7, CDR2: 5, CDR3: 25}
```

Partial sampling retains the current chain layout. Mutable CDR and framework identities follow the task's antibody settings. Fraction 0.625 uses the last 250 intervals of the native 400-interval grid.

## Run either entry point

Enter `assets/cases/glp1r-opt` in the [downloaded cases](Choosing-a-Task#download-the-cases).

```bash
partidesign design task.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --out runs/design
partidesign pipeline seeds --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 4 --worker-gpus 1 --msa off --out runs/pipeline
```

The directory workflow creates one partial child and retains the seed, then runs one GT/MPNN round and Mol-1-constraint final evaluation. The Task YAML generates two partial children directly. To optimize several complexes, add one annotation row per seed and keep their shared task/target grouping explicit.

Files: [Task YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/task.yaml) · [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/workflow.yaml) · [annotation](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/seeds/annotation.csv) · [seed CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/seeds/glp1r_vhh_01.cif).

Compare parent/child CDR conformations, framework identities and interface contacts, then read final prediction and filtering fields. Preserve seed IDs alongside selected descendants. [Directory authoring reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/pipeline.md#optimize-existing-structures).

![Recorded PartiDesign structure for glp1r-opt](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/glp1r-opt.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/glp1r-opt.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `glp1r-opt` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/results/recorded/glp1r-opt/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/glp1r-opt/results/recorded/glp1r-opt/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT glp1r-opt -->
## Pipeline result: `glp1r-opt`

`pipeline-glp1r-opt` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 1 | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/final/.work/state.json) | `mol1-constraint` | 1 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-glp1r-opt/antibody_opt/final/predictions/proposal000001__complex_sample0.cif).

`round_1`: Metric filtering rejected 3 logical slots; most frequent criterion `pipeline_af3_antibody` (3 slots), with `antibody_off_paratope_contact_fraction` failing in 2 slots (example `antibody_off_paratope_contact_fraction=0.2609`; required `<= 0.2`).

`final`: Metric filtering rejected 1 logical slot; most frequent criterion `af3_antibody` (1 slot), with `rfd4_min_ipae_angstrom` failing in 1 slot (example `rfd4_min_ipae_angstrom=11.3543`; required `<= 2`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT glp1r-opt -->
