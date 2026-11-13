# Scaffold Hopping

Explore alternative chemistry around a compact fragment pose in the human KRAS G12C switch-II pocket. The supplied reference is a nine-heavy-atom fluorocresol pose generated against the prepared [6OIM](https://www.rcsb.org/structure/6OIM) receptor. Its starting graph is `Cc1ccc(O)cc1F`.

## Keep the atom centers, sample chemistry

```yaml
kras-hopping:
  input: inputs/hopping_reference.cif
  sample_num: 2
  design_chains: [{L: ligand}]
  condition:
    backbone: [L]
  postprocess: true
  score: true
```

For ligand L, `backbone` supplies the nine source atom centers and resolves the atom count. Elements and connections are generated. The recorded product, `C=C1CC(=O)N=CC1C`, introduces a ring nitrogen and a carbonyl within this spatial footprint.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/task.yaml) · [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/workflow.yaml) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/run.sh) · [Reference CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/inputs/hopping_reference.cif) · [Reference-generation YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/reference-task.yaml).

## Run

From the cloned Wiki root, activate PartiDesign and set `MODEL_DIR`:

```bash
cd assets/cases/kras-hopping
partidesign design task.yaml --task kras-hopping --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task kras-hopping --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

Direct generation runs OpenMM and PartiScore. The ligand workflow uses one round, MPNN count 0 and one final Boltz-2 sample. Its `criteria: []` keeps valid prediction outputs available for inspection. Check the generated chemistry, source-center arrangement, pocket contacts and reported ligand geometry metrics.

Start with `runs/pipeline/summary.csv`. Follow the prediction paths reported by completed stages. The two direct candidates share one generated chemical graph; the pipeline can reuse their matching prediction request.

To fix selected atom identities while generating the remaining graph, use [Ligand Motif Scaffolding](Ligand-Motif-Scaffolding). [Input-Structure Docking](Ligand-Structure-Docking) retains a complete source chemical graph for pose sampling.

![Recorded structure for kras-hopping](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-hopping.png)

[Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-hopping.provenance.json).

## Recorded generation

Two candidates were generated with 400 sampling steps and seed `20261113`; both completed OpenMM. [Execution settings and original command groups](Case-Sources#recorded-execution).

[Representative CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/results/recorded/kras-hopping/sample2_score_rank1.cif) · [Native result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-hopping/results/recorded/kras-hopping/result.csv).

To continue the downloaded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case), then use `results/reusable` as `--from-run`. The commands above continue a freshly generated `runs/design`.

<!-- BEGIN NATIVE PIPELINE RESULT kras-hopping -->
## Pipeline result: `kras-hopping`

`pipeline-curated-five-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/round_1/.work/state.json) | `boltz2` | 1 | 1 | 2 (retained) | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/final/.work/state.json) | `boltz2` | 0 | 1 | 1 (retained) | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/final/predictions/proposal000001__complex_sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/kras-hopping/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

For `round_1`, `final`, `criteria: []` makes the native passing count a retained-slot count.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT kras-hopping -->
