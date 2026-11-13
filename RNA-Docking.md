# RNA Docking from a Fixed Sequence

Generate poses for a four-adenosine RNA segment against the human LARP1 LaM domain. [7SOS](https://www.rcsb.org/structure/7SOS) captures this RNA-recognition system. LARP1 LaM recognizes poly(A) 3′ ends, linking this compact docking task to poly(A)-tail protection and RNA regulation.

## Fix the RNA sequence

The bundle maps the source RNA segment B−4 through B−1 onto local chain R positions 1–4:

```yaml
larp1-rna-dock:
  input: inputs/ssrna_dock_7sos_b0_1_4.cif
  sample_num: 2
  design_chains: [{R: rna}]
  crop: {include: [A, R]}
  condition:
    sequence: {R: AAAA}
  score: true
  postprocess: true
```

The full sequence fixes identity and length. R's coordinates remain generated against retained protein context. Use the supplied local numbering when adding sequence positions, atom selectors or geometric conditions.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/inputs/ssrna_dock_7sos_b0_1_4.cif).

The crop selects protein A and the RNA design source R for this task.

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/larp1-rna-dock
partidesign design task.yaml --task larp1-rna-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task larp1-rna-dock --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Direct `design` requests PartiScore and OpenMM. The `nuc` workflow sets one round, MPNN count 0 and one final sample per selected candidate. Its fixed sequence stays protected. `--msa off` is the public demo choice. Pipeline generation disables task score/postprocess; one round has zero between-round relaxation stages.

## Compare poses or sequences

Inspect RNA direction, 3′-end placement, base contacts and backbone geometry. Compare source and generated poses using the local residue mapping. Read `runs/design/larp1-rna-dock/result.csv`; start with `runs/pipeline/summary.csv` and follow any shortlisted candidates to final evaluation.

Replace the sequence to compare another defined oligomer, keeping task length and source mapping consistent. Remove selected identity conditions and provide a length plan when the task should also design sequence. For that route, see [RNA Aptamer Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/RNA-Aptamer-Design).

![Recorded structure for larp1-rna-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/larp1-rna-dock.png)

[Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/larp1-rna-dock.provenance.json).

## Recorded generation

Two candidates were generated with 400 sampling steps and seed `20261113`; both completed OpenMM. [Execution settings and original command groups](Case-Sources#recorded-execution).

[Representative CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/results/recorded/larp1-rna-dock/sample1_score_rank1.cif) · [Native result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/results/recorded/larp1-rna-dock/result.csv).

To continue the downloaded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case), then use `results/reusable` as `--from-run`. The commands above continue a freshly generated `runs/design`.

<!-- BEGIN NATIVE PIPELINE RESULT larp1-rna-dock -->
## Pipeline result: `larp1-rna-dock`

`pipeline-curated-five-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/larp1-rna-dock/round_1/.work/state.json) | `esmfold2-fast` | 1 | 1 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/larp1-rna-dock/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/larp1-rna-dock/round_1/selection.csv).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_af3_na_bind_protein` (2 slots), with `protein_aligned_na_p_rmsd` failing in 2 slots (example `protein_aligned_na_p_rmsd=11.7251`; required `< 7.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT larp1-rna-dock -->
