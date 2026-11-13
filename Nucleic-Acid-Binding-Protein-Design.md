# RNA- and DNA-Binding Protein Design

Generate a protein around an existing nucleic-acid structure. An RNA recognition scaffold can explore shape and base-specific contacts; a DNA-binding scaffold can explore groove recognition and backbone contacts.

## Choose the context

| Bundle | Retained context | Generated chain P |
| --- | --- | --- |
| [RNA-binding protein](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-binding-protein/task.yaml) | A: 15-nt `GGCUCUCAGUGAGCC` hairpin | 135, 137, 140, 142 or 145 aa |
| [DNA-binding protein](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-binding-protein/task.yaml) | A/B: `CGCGAATTCGCG` duplex | 140, 143, 145, 147 or 150 aa |

The RNA input follows the human telomerase RNA mutant P2b hairpin described in [1Q75](https://www.rcsb.org/structure/1Q75). The DNA input follows the synthetic B-DNA dodecamer described in [1BNA](https://www.rcsb.org/structure/1BNA). Both bundles include their local input file under `inputs/`.

Only `P` appears in `design_chains`; the nucleic-acid chains supply fixed context. `sample_num: 2` applies to each listed protein length, giving ten requests per bundle. Select one length for a small run. Neither task specifies a hotspot, so the model chooses the interface region around the retained nucleic acid. Add an explicit crop or hotspot selector when the application requires a particular exposed region.

## Run

From the cloned Wiki's `assets/cases/rna-binding-protein`, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task rna-binding-protein \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task rna-binding-protein \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

For DNA, enter `assets/cases/dna-binding-protein` and run:

```bash
partidesign design task.yaml --task dna-binding-protein \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task dna-binding-protein \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

Each [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-binding-protein/workflow.yaml) uses the protein preset, one MPNN proposal per parent, one round and one final prediction per selected candidate.

Inspect `runs/design/TASK/` and `runs/pipeline/TASK/`. Show bases and phosphate groups as sticks within the protein interface. Compare contacts across refolds, check solvent exposure of the recognition surface and review the native protein–nucleic-acid criteria. Keep the full RNA hairpin or both DNA strands visible in the overview.

![Recorded PartiDesign structure for rna-binding-protein](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-binding-protein.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-binding-protein.provenance.json).

![Recorded PartiDesign structure for dna-binding-protein](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/dna-binding-protein.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/dna-binding-protein.provenance.json).

The figures use RNA-binding protein `sample3.cif` (137 aa) and DNA-binding protein `sample4.cif` (143 aa). Their closest interchain heavy-atom separations are 2.64 Å and 1.81 Å. The unrelaxed DNA structure contains two atom pairs below 2 Å; check these short contacts when reviewing refolds. [Per-candidate interface distances](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/na-interface-distances.json) accompany the full candidate tables.

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-binding-protein` | 10 | 0 | [sample3.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-binding-protein/results/recorded/rna-binding-protein/sample3.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-binding-protein/results/recorded/rna-binding-protein/result.csv) |
| `dna-binding-protein` | 10 | 0 | [sample4.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-binding-protein/results/recorded/dna-binding-protein/sample4.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/dna-binding-protein/results/recorded/dna-binding-protein/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT dna-binding-protein -->
## Pipeline result: `dna-binding-protein`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-binding-protein/round_1/.work/state.json) | `esmfold2-fast` | 20 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-binding-protein/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/dna-binding-protein/round_1/selection.csv).

`round_1`: Metric filtering rejected 20 logical slots; most frequent criterion `pipeline_af3_protein_bind_na` (20 slots), with `na_aligned_protein_ca_rmsd` failing in 20 slots (example `na_aligned_protein_ca_rmsd=8.3578`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT dna-binding-protein -->

<!-- BEGIN NATIVE PIPELINE RESULT rna-binding-protein -->
## Pipeline result: `rna-binding-protein`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/round_1/.work/state.json) | `esmfold2-fast` | 20 | 0 | 2 | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/final/.work/state.json) | `esmfold2-standard` | 2 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-binding-protein/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 18 logical slots; most frequent criterion `pipeline_af3_protein_bind_na` (18 slots), with `na_aligned_protein_ca_rmsd` failing in 18 slots (example `na_aligned_protein_ca_rmsd=37.8354`; required `< 7.5`).

`final`: Metric filtering rejected 2 logical slots; most frequent criterion `af3_protein_bind_na` (2 slots), with `na_aligned_protein_ca_rmsd` failing in 2 slots (example `na_aligned_protein_ca_rmsd=7.5932`; required `< 5`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-binding-protein -->
