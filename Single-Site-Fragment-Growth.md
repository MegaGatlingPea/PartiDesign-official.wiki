# Single-Site Fragment Growth

Grow new chemistry from one selected exit atom of a retained ligand fragment. The example explores pocket-facing extensions in human KRAS G12C, using the prepared [6OIM](https://www.rcsb.org/structure/6OIM) complex and its source [MOV fragment](https://www.rcsb.org/ligand/MOV).

## Preserve a ring and one connection

The six source atoms form the retained scaffold. An eight-heavy-atom sampling budget leaves two new atoms:

```yaml
# Inside condition.ligand in the kras-growth task.
L:
  mode: atom_motif
  atoms: [C9, C13, C12, C11, N5, C10]
  attachments:
    - {atom: C9, new_atom: 1, order: single}
```

`design_length: {L: [8]}` sets the total budget. The attachment connects retained C9 to generated endpoint 1. `new_atom` indexes the new atoms, while the generated graph determines the branch's chemistry. Internal scaffold bonds and non-bonds are preserved; the declared attachment selects the scaffold exit.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/inputs/lig_redesign_prot.cif).

The six retained atoms form the source pyridine ring. C9 selects one outgoing substituent direction while the ring remains the scaffold. Change the exit atom to explore another direction around that core.

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-growth
partidesign design task.yaml --task kras-growth --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-growth --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The task enables OpenMM and PartiScore for direct generation. Its ligand workflow uses one round, MPNN count 0 and one final sample per selected candidate. `--msa off` is the demo setting. Pipeline generation disables task scoring/postprocessing; this single-round recipe has zero between-round relaxation stages.

## Explore an exit vector

Change `atom` to another retained atom to explore a different exit. Change the total size to explore substituent budgets. Match the selected bond order to the retained atom's chemistry, and keep the scaffold atom inventory consistent with the input. The checkpoint must support bond-order and non-bond conditioning.

The recorded extensions produce hydroxymethyl (`OCc1cccnc1`) and aminomethyl (`NCc1cccnc1`) pyridines, allowing a direct comparison of two small polar exit groups.

Read `runs/design/kras-growth/result.csv`, then inspect the actual scaffold–new bond and surrounding pocket geometry. Reconstruction can remove unattached fragments while retaining protected atoms. Pipeline summaries are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/kras-growth/final/`. Continue with [Multi-Site Growth](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Multi-Site-Fragment-Growth) to specify two exits.

![Recorded structure for kras-growth](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-growth.png)

[Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-growth.provenance.json).

## Recorded generation

Two candidates were generated with 400 sampling steps and seed `20261113`; both completed OpenMM. [Execution settings and original command groups](Case-Sources#recorded-execution).

[Representative CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/results/recorded/kras-growth/sample1_score_rank1.cif) · [Native result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-growth/results/recorded/kras-growth/result.csv).

To continue the downloaded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case), then use `results/reusable` as `--from-run`. The commands above continue a freshly generated `runs/design`.

<!-- BEGIN NATIVE PIPELINE RESULT kras-growth -->
## Pipeline result: `kras-growth`

`pipeline-curated-five-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/round_1/.work/state.json) | `boltz2` | 2 | 0 | 2 (retained) | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/final/.work/state.json) | `boltz2` | 2 | 0 | 2 (retained) | 2 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-growth/final/success/final_c0000001.cif).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-growth -->
