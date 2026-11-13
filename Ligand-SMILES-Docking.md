# Ligand Docking from SMILES

Generate poses for a known chemical graph against a protein context. This demonstration places benzoic acid in the prepared human KRAS G12C context derived from [6OIM](https://www.rcsb.org/structure/6OIM), providing a compact exercise in SMILES-driven pose generation.

## Supply the full graph

The connected benzoic-acid SMILES determines its nine-heavy-atom graph:

```yaml
kras-smiles-dock:
  input: inputs/lig_bind_prot.cif
  sample_num: 2
  design_chains: [{L: ligand}]
  condition:
    ligand:
      L:
        mode: smiles
        smiles: "O=C(O)C1=CC=CC=C1"
  score: true
  postprocess: true
```

Chemical identity stays fixed while pose is sampled. The graph determines size, so `design_length` is omitted. Receptor context supplies the spatial environment. The source complex's experimental ligand was AMG 510; the demonstration molecule here is benzoic acid.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/inputs/lig_bind_prot.cif).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-smiles-dock
partidesign design task.yaml --task kras-smiles-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-smiles-dock --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct generation requests PartiScore and OpenMM. The ligand workflow uses one round, MPNN count 0 and one final sample per selected candidate, with MSA disabled for the public demo. Pipeline generation disables task score/postprocess; this one-round workflow has zero between-round relaxation stages.

## Change the ligand or target

Replace the connected SMILES to test another defined molecule. Supply a new receptor input and compatible hotspot or crop selectors when changing the binding site. Use one task per molecule when separate names and output directories help comparison.

Read `runs/design/kras-smiles-dock/result.csv` for pose files, scoring and refinement status. Inspect pocket placement, ligand conformation and clashes. Pipeline counts are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/kras-smiles-dock/final/`. For a full source ligand with stable atom names, use [Input-Structure Docking](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Ligand-Structure-Docking).

![Recorded PartiDesign structure for kras-smiles-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-smiles-dock.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-smiles-dock.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-smiles-dock` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/results/recorded/kras-smiles-dock/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/results/recorded/kras-smiles-dock/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT kras-smiles-dock -->
## Pipeline result: `kras-smiles-dock`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/round_1/.work/state.json) | `boltz2` | 1 | 1 | 2 (retained) | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/final/.work/state.json) | `boltz2` | 0 | 1 | 1 (retained) | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-smiles-dock/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-smiles-dock -->
