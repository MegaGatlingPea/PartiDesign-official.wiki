# Ligand Motif Scaffolding

Retain a small atomic motif while generating a surrounding ligand. This example uses the human KRAS G12C context from [6OIM](https://www.rcsb.org/structure/6OIM) and selected source atoms from its bound MOV component, identified as [AMG 510](https://www.rcsb.org/ligand/MOV).

## Select the retained atoms

The task preserves three source atoms and samples a 41-heavy-atom molecule:

```yaml
# Inside the kras-motif task.
design_chains: [{L: ligand}]
design_length: {L: [41]}
condition:
  ligand:
    L:
      mode: atom_motif
      atoms: [C24, C21, O3]
postprocess: true
score: true
```

The input `inputs/lig_redesign_prot.cif` supplies the three atoms' identities and coordinates. The sampling budget includes them, leaving 38 new atoms to generate. This focuses chemical exploration around a chosen local geometric feature while allowing the surrounding graph to change.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/inputs/lig_redesign_prot.cif).

C24, C21 and O3 provide three separated position anchors from the source ligand. This lets the surrounding scaffold change around reference points in the occupied pocket volume. Select a connected larger motif when a particular chemical substructure should remain.

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-motif
partidesign design task.yaml --task kras-motif --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-motif --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct generation requests OpenMM and PartiScore. The ligand workflow uses one round, MPNN count 0 and one final sample per selected candidate, with MSA disabled for the public demo. Pipeline generation disables task score/postprocess; a one-round workflow has zero between-round relaxation stages.

## Change the retained feature

Edit `atoms` using actual names from the source ligand. Keep the total count large enough to include every selected atom. Add `attachments` when specific retained-to-new connections belong to the design brief; see [Single-Site Growth](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Single-Site-Fragment-Growth).

Inspect motif placement, connections around its boundary and the reconstructed molecule. Fragment selection retains protected motif atoms and required endpoints; the actual product can have a smaller atom count than the sampling budget. Read its SMILES and status in `runs/design/kras-motif/result.csv`. Start with `runs/pipeline/summary.csv`; follow its shortlisted candidates to the final records.

![Recorded PartiDesign structure for kras-motif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-motif.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-motif.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-motif` | 2 | 2 | [sample1_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/results/recorded/kras-motif/sample1_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-motif/results/recorded/kras-motif/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT kras-motif -->
## Pipeline result: `kras-motif`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/round_1/.work/state.json) | `boltz2` | 2 | 0 | 2 (retained) | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/final/.work/state.json) | `boltz2` | 2 | 0 | 2 (retained) | 2 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/kras-motif/final/success/final_c0000001.cif).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-motif -->
