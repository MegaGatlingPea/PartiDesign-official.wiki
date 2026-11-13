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

> [!NOTE]
> **Use the local RNA numbering**
>
> The full sequence fixes identity and length. R's coordinates remain generated against retained protein context. Use the supplied local numbering when adding sequence positions, atom selectors or geometric conditions.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/task.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/inputs/ssrna_dock_7sos_b0_1_4.cif).

The crop selects protein A and the RNA design source R for this task.

## Run

> [!IMPORTANT]
> **Use `design` for docking**
>
> Keep `score: true` and `postprocess: true` in the task to run PartiScore and OpenMM on the generated poses.

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/larp1-rna-dock
partidesign design task.yaml --task larp1-rna-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
```

## Compare poses or sequences

Inspect RNA direction, 3′-end placement, base contacts and backbone geometry. Compare source and generated poses using the local residue mapping. Read `runs/design/larp1-rna-dock/result.csv` for generated poses, scores and refinement status.

Replace the sequence to compare another defined oligomer, keeping task length and source mapping consistent. Remove selected identity conditions and provide a length plan when the task should also design sequence. For that route, see [RNA Aptamer Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/RNA-Aptamer-Design).

![Recorded structure for larp1-rna-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/larp1-rna-dock.png)

[Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/larp1-rna-dock.provenance.json).

## Recorded generation

Two candidates were generated with 400 sampling steps and seed `20261113`; both completed OpenMM. [Execution settings and original command groups](Case-Sources#recorded-execution).

[Representative CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/results/recorded/larp1-rna-dock/sample1_score_rank1.cif) · [Native result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/larp1-rna-dock/results/recorded/larp1-rna-dock/result.csv).

To reuse the downloaded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.
