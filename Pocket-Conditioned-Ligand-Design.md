# Pocket-Conditioned Ligand Design

Generate new small-molecule chemistry within a protein pocket. This example targets human KRAS G12C using a prepared context from [6OIM](https://www.rcsb.org/structure/6OIM). KRAS participates in growth signalling, making pocket recognition a useful molecular-design problem. Its function is summarized in [UniProt P01116](https://rest.uniprot.org/uniprotkb/P01116.txt).

## Set the pocket and atom budget

The bundle generates ligand L with a sampling size of 24 heavy atoms:

```yaml
kras-pocket:
  input: inputs/lig_bind_prot.cif
  sample_num: 2
  design_chains: [{L: ligand}]
  design_length: {L: [24]}
  hotspot: A26/A82/A86/A109/A110/A113
  score: true
  postprocess: true
```

With no fixed ligand condition, elements, internal graph and pose are generated. Hotspots address the prepared CIF's residue labels. The source pocket comes from a structure containing AMG 510; this task requests new molecules from that context.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/inputs/lig_bind_prot.cif).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-pocket
partidesign design task.yaml --task kras-pocket --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-pocket --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct generation requests PartiScore and OpenMM. The ligand workflow uses one round, MPNN count 0 and one final sample per selected candidate. `--msa off` is the public demo setting. Pipeline generation disables task score/postprocess; this one-round workflow has zero between-round relaxation stages.

## Explore size and chemistry

Replace `[24]` with a list or aligned grid to compare atom budgets. For one free design ligand and an input pocket, `from_distribution` can sample the budget. Preserve the prepared numbering when editing hotspots.

Read `runs/design/kras-pocket/result.csv` for actual retained molecules, scores and refinement status. Inspect valid graph reconstruction, pocket occupancy and local geometry. Pipeline summaries live at `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/kras-pocket/final/`. Continue with [Scaffold Hopping](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Ligand-Scaffold-Hopping) to retain a source spatial arrangement.

## Locate the pocket

The selected positions surround the source MOV ligand in 6OIM. CIF labels and author numbering are:

| CIF position | Source residue | Closest source-MOV heavy-atom distance |
| --- | --- | --- |
| A26 | Cys12 | 1.81 Å |
| A82 | Arg68 | 3.16 Å |
| A86 | Met72 | 3.28 Å |
| A109 | His95 | 3.55 Å |
| A110 | Tyr96 | 3.27 Å |
| A113 | Gln99 | 3.51 Å |

Cys12 marks the covalent inhibitor attachment region; the other positions describe surrounding pocket walls. These measurements use the supplied source coordinates. The generation input contains the protein, and its hotspot selector uses the CIF positions above.

![Recorded PartiDesign structure for kras-pocket](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pocket.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pocket.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-pocket` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/results/recorded/kras-pocket/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pocket/results/recorded/kras-pocket/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT kras-pocket -->
## Pipeline result: `kras-pocket`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/round_1/.work/state.json) | `boltz2` | 2 | 0 | 2 (retained) | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/final/.work/state.json) | `boltz2` | 0 | 2 | 2 (retained) | 2 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-pocket/final/success/final_c0000001.cif).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-pocket -->
