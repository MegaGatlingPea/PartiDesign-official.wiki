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

> [!NOTE]
> **Supply the complete ligand graph**
>
> Chemical identity stays fixed while pose is sampled. The graph determines size, so `design_length` is omitted.

Receptor context supplies the spatial environment. The source complex's experimental ligand was AMG 510. The demonstration molecule here is benzoic acid.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/task.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/inputs/lig_bind_prot.cif).

## Run

> [!IMPORTANT]
> **Use `design` for docking**
>
> Keep `score: true` and `postprocess: true` in the task to run PartiScore and OpenMM on the generated poses.

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-smiles-dock
partidesign design task.yaml --task kras-smiles-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
```

## Change the ligand or target

Replace the connected SMILES to test another defined molecule. Supply a new receptor input and compatible hotspot or crop selectors when changing the binding site. Use one task per molecule when separate names and output directories help comparison.

Read `runs/design/kras-smiles-dock/result.csv` for pose files, scoring and refinement status. Inspect pocket placement, ligand conformation and clashes. For a full source ligand with stable atom names, use [Input-Structure Docking](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Ligand-Structure-Docking).

![Recorded PartiDesign structure for kras-smiles-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-smiles-dock.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-smiles-dock.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-smiles-dock` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/results/recorded/kras-smiles-dock/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-smiles-dock/results/recorded/kras-smiles-dock/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.
