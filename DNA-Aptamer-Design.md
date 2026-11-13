# DNA Aptamer Design

Generate single-stranded DNA recognition candidates for an extracellular surface of human insulin receptor. This supplies a DNA route for a receptor-binding probe. The source is the INSR ectodomain structure [4ZXB](https://www.rcsb.org/structure/4ZXB); the receptor's role in insulin signalling is documented by [UniProt P06213](https://rest.uniprot.org/uniprotkb/P06213.txt).

## Define the task

The prepared target contains chain E residues 6–155. The task directs a new 20-nucleotide DNA chain toward E64/E88/E96:

```yaml
insr-dna:
  input: inputs/nuc_bind_prot.pdb
  sample_num: 2
  design_chains: [{D: dna}]
  design_length: {D: [20]}
  hotspot: E64/E88/E96
  postprocess: false
  score: false
```

DNA uses the `A/C/G/T` alphabet. The modality declaration selects DNA chemistry and model routing. The target remains context, while D's identities and coordinates are generated.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/inputs/nuc_bind_prot.pdb).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/insr-dna
partidesign design task.yaml --task insr-dna --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task insr-dna --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The demonstration workflow sets `recycle: 1`, MPNN count 1 and one final sample per selected candidate. `--msa off` is the public demo setting. Pipeline generation disables task scoring and postprocessing; a one-round run has zero between-round relaxation stages.

## Adapt and inspect

Change D's length to explore compact versus extended recognition surfaces. Use sparse sequence entries to reserve selected bases. Use token `paired`/`unpaired` labels when a stem and accessible loop are part of the design brief. Keep source hotspot numbering consistent with the supplied target file.

Read `runs/design/insr-dna/result.csv` and inspect candidate contacts around the selected surface, phosphate placement and strand geometry. Pipeline phase counts are in `runs/pipeline/summary.csv`; shortlisted candidates are evaluated under `runs/pipeline/insr-dna/final/`. For a matched RNA comparison, use [RNA Aptamer Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/RNA-Aptamer-Design) with the same target and interface.

![Recorded PartiDesign structure for insr-dna](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-dna.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-dna.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `insr-dna` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/results/recorded/insr-dna/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-dna/results/recorded/insr-dna/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT insr-dna -->
## Pipeline result: `insr-dna`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-dna/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-dna/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-dna/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_na_bind_protein` (4 slots), with `protein_aligned_na_p_rmsd` failing in 4 slots (example `protein_aligned_na_p_rmsd=37.4216`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT insr-dna -->
