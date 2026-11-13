# RNA Aptamer Design

Generate 20-nucleotide RNA candidates around a selected surface of human insulin receptor (INSR). A receptor-recognition RNA could serve as a probe for studying an extracellular binding site. INSR mediates insulin signalling; this example uses an ectodomain fragment prepared from [4ZXB](https://www.rcsb.org/structure/4ZXB). Its signalling function is described in [UniProt P06213](https://rest.uniprot.org/uniprotkb/P06213.txt).

## Define the recognition site

The bundle retains source chain E, residues 6–155, and marks E64/E88/E96 as the intended interface. RNA chain R is generated with free sequence and coordinates:

```yaml
insr-rna:
  input: inputs/nuc_bind_prot.pdb
  sample_num: 2
  design_chains: [{R: rna}]
  design_length: {R: [20]}
  hotspot: E64/E88/E96
  postprocess: false
  score: false
```

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/inputs/nuc_bind_prot.pdb).

## Run generation or the pipeline

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/insr-rna
partidesign design task.yaml --task insr-rna --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task insr-rna --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

`design` samples the molecular task directly. The `nuc` workflow uses one round, MPNN count 1 and one final sample per selected candidate. `--msa off` keeps the public demonstration independent of an MSA service. Pipeline generation disables task scoring and postprocessing; this single-round workflow has zero between-round relaxation stages.

## Change the experiment

Use a length list such as `[20, 24, 30]` to compare RNA sizes; `sample_num` applies to each size. Move `hotspot` to test a different retained surface. Add sparse `condition.sequence` entries for required bases, or [secondary-structure conditions](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure) for a desired stem/loop layout.

Start with `runs/design/insr-rna/result.csv` and inspect RNA placement, clashes and base exposure. For the pipeline, read `runs/pipeline/summary.csv`, follow any shortlisted candidates to `runs/pipeline/insr-rna/final/result.csv` and its reported paths. Compare sequence diversity as well as the interface when selecting candidates for follow-up.

![Recorded PartiDesign structure for insr-rna](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-rna.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-rna.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `insr-rna` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/results/recorded/insr-rna/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-rna/results/recorded/insr-rna/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT insr-rna -->
## Pipeline result: `insr-rna`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-rna/round_1/.work/state.json) | `esmfold2-fast` | 3 | 1 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-rna/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/insr-rna/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_na_bind_protein` (4 slots), with `protein_aligned_na_p_rmsd` failing in 4 slots (example `protein_aligned_na_p_rmsd=34.2667`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT insr-rna -->
