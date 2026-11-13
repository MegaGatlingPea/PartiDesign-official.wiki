# Backbone-Conditioned Nucleic Acid Redesign

Explore alternative RNA identities around an existing fold. This example uses the human telomerase RNA P2b hairpin variant in [1Q75](https://www.rcsb.org/structure/1Q75), whose local structure provides a starting geometry for sequence–structure exploration.

## Retain the source backbone centers

The source contains 15 nucleotides in chain A:

```yaml
rna-backbone:
  input: inputs/rna_backbone_motif.pdb
  sample_num: 2
  design_chains: [{A: rna}]
  condition:
    backbone: [A]
  postprocess: false
  score: false
```

The backbone condition supplies C1′ representative centers and determines the chain length. Standard base identities remain designable. This lets the model propose sequences compatible with the source arrangement while generating their remaining atom geometry.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/run.sh), [source](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/inputs/rna_backbone_motif.pdb).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/rna-backbone
partidesign design task.yaml --task rna-backbone --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task rna-backbone --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The small workflow sets one round, MPNN count 1 and one final sample per selected candidate. MSA is disabled for the public demo. Pipeline generation disables task scoring and postprocessing; the single round has zero between-round relaxation stages.

## Reserve identities or change the source

Add sparse `condition.sequence` entries to preserve individual bases while redesigning the rest. Their positions address the final design chain. To use another RNA or DNA backbone, supply the correct source chain, change its modality and update selectors. Use a contig when the goal is to preserve a complete local atomic motif; a chain chooses one of backbone or contig conditioning.

Compare sequence changes, source-center agreement, base orientations and backbone geometry in `runs/design/rna-backbone/`. Its `result.csv` identifies candidate CIFs. For the pipeline, begin with `runs/pipeline/summary.csv`, follow any shortlisted candidates to `runs/pipeline/rna-backbone/final/result.csv`. See [Motif Scaffolding](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Nucleic-Acid-Motif-Scaffolding) for the seven-residue coordinate-motif variant using the same source.

![Recorded PartiDesign structure for rna-backbone](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-backbone.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-backbone.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-backbone` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/results/recorded/rna-backbone/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-backbone/results/recorded/rna-backbone/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT rna-backbone -->
## Pipeline result: `rna-backbone`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 3 | 3 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-backbone/final/success/final_c0000001.cif).

`final`: Metric filtering rejected 1 logical slot; most frequent criterion `af3_na_monomer` (1 slot), with `na_token_center_rmsd` failing in 1 slot (example `na_token_center_rmsd=5.3041`; required `< 5`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-backbone -->
