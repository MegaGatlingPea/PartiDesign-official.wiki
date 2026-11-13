# Small-Molecule-Binding Aptamer Design

Build an RNA recognition element around ethyl maltol. This task explores a compact RNA–small-molecule interface for a synthetic sensing component, with the ligand identity and pose supplied as context.

## Retain the ligand, generate the RNA

The native example uses 30 RNA nucleotides, an unpaired coarse preference and a trusted SMILES declaration for context chain L:

```yaml
# Core fields inside the bundled task.
sample_num: 2
design_chains: [{R: rna}]
design_length: {R: [30]}
condition:
  ligand:
    L: {mode: smiles, smiles: "CCC1=C(C(=O)C=CO1)O"}
  secondary_structure:
    coarse: {R: unpaired}
postprocess: true
```

The input contains the actual ethyl maltol coordinates. Keeping L outside `design_chains` makes it retained context. Its SMILES provides chemistry for refinement and must match the source graph. R remains free to generate its sequence and conformation.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/run.sh), [ligand](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/inputs/ethyl_maltol.cif).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/rna-ethyl-maltol
partidesign design task.yaml --task rna-ethyl-maltol --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task rna-ethyl-maltol --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The `nuc` workflow uses one round, MPNN count 1 and one final sample per selected candidate, with MSA disabled for the public demo. Direct `design` requests OpenMM through `postprocess: true`. Pipeline generation disables task postprocessing and scoring; this one-round workflow has zero between-round relaxation stages.

## Adapt the recognition element

Vary RNA length or replace the coarse preference with a selected stem/loop layout. To change the small molecule, supply its coordinates and matching complete context SMILES together. The native collection also contains a DNA–vanillin example in [nucleic_acids.yaml](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/nucleic_acids.yaml).

Inspect base–ligand geometry, access to polar groups, ligand burial and the RNA fold. Read `runs/design/rna-ethyl-maltol/result.csv` for the direct run and `runs/pipeline/summary.csv` for completed stages and shortlisted candidates.

![Recorded PartiDesign structure for rna-ethyl-maltol](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-ethyl-maltol.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-ethyl-maltol.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-ethyl-maltol` | 2 | 2 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/results/recorded/rna-ethyl-maltol/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-ethyl-maltol/results/recorded/rna-ethyl-maltol/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT rna-ethyl-maltol -->
## Pipeline result: `rna-ethyl-maltol`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ethyl-maltol/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ethyl-maltol/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-ethyl-maltol/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_na_bind_ligand` (4 slots), with `na_aligned_ligand_rmsd` failing in 4 slots (example `na_aligned_ligand_rmsd=9.4617`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-ethyl-maltol -->
