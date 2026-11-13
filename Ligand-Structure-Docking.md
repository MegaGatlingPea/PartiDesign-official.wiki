# Ligand Pose Generation from an Input Structure

Generate new poses while retaining a source ligand's complete chemical identity. The example uses human KRAS G12C from [6OIM](https://www.rcsb.org/structure/6OIM) and the source MOV component, the bound form of [AMG 510](https://www.rcsb.org/ligand/MOV).

## Preserve elements and internal connectivity

```yaml
kras-pose-dock:
  input: inputs/lig_redesign_prot.cif
  sample_num: 2
  design_chains: [{L: ligand}]
  condition:
    ligand:
      L: {mode: type_bond}
  postprocess: true
  score: true
```

`type_bond` reads L's elements and internal graph from the input. Its atom count follows that graph, and its coordinates are generated.

> [!NOTE]
> **Keep the source covalent anchor**
>
> The protein remains context, with its source Cys12–MOV covalent connection retained. In this input, protein CIF position A26 is author Cys12. Its SG connects to ligand L:C25 by a single bond.

The [scaffold-hopping task](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Ligand-Scaffold-Hopping) also generates ligand chemistry.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/task.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/run.sh), [complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/inputs/lig_redesign_prot.cif).

## Run

> [!IMPORTANT]
> **Use `design` for docking**
>
> Keep `score: true` and `postprocess: true` in the task to run PartiScore and OpenMM on the generated poses.

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/kras-pose-dock
partidesign design task.yaml --task kras-pose-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
```

## Retain and extend the topology

This source already supplies the Cys12 SG–MOV C25 bond. Additional protein–ligand bond constraints belong under `condition.bond`. When covalent attachment is part of a new design brief, declare the source protein endpoint and stable ligand atom name, together with the intended order and eligible leaving atoms. Use the [bond guide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds) to keep identity, atom names and product chemistry consistent.

Inspect ligand graph retention, pose agreement with the source, protein contacts and local geometry. Read `runs/design/kras-pose-dock/result.csv` for pose files, scores and refinement status. Keep the source's atom names when authoring additional constraints.

![Recorded PartiDesign structure for kras-pose-dock](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pose-dock.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/kras-pose-dock.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `kras-pose-dock` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/results/recorded/kras-pose-dock/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-pose-dock/results/recorded/kras-pose-dock/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.
