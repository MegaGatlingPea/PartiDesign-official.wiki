# Peptide Docking from a Fixed Sequence

Dock the six-residue peptide `YKKTEV` into rat PSD-95 PDZ1. PDZ domains recognize short C-terminal peptide motifs; this case examines how the terminal `TEV` segment sits in the binding groove.

The receptor comes from [1RGR](https://www.rcsb.org/structure/1RGR), whose bound peptide includes a β-alanine side-chain linker. This task keeps receptor A and creates a new linear peptide P. Using a new chain lets the crop exclude the source peptide and its covalently attached linker together.

## Fix the peptide sequence

```yaml
pdz-peptide-dock:
  input: inputs/pep_dock_prot.cif
  sample_num: 2
  design_chains:
    - P: peptide
  design_length:
    P: [6]
  condition:
    sequence:
      P: YKKTEV
  crop:
    include: [A]
  cyclic_offset: false
  score: true
  postprocess: true
```

> [!NOTE]
> **Dock a new linear chain**
>
> `condition.sequence` fixes all six identities while the model generates their pose. P is absent from the input structure. The prepared task contains receptor A and peptide P, with the original peptide B and β-alanine C excluded. Source-bond handling is described in [Selectors](Task-YAML-Selectors#retain-a-context-region).

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdz-peptide-dock/task.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdz-peptide-dock/run.sh), [source complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdz-peptide-dock/inputs/pep_dock_prot.cif).

## Run

> [!IMPORTANT]
> **Use `design` for docking**
>
> Keep `score: true` and `postprocess: true` in the task to run PartiScore and OpenMM on the generated poses.

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/pdz-peptide-dock
partidesign design task.yaml --task pdz-peptide-dock --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
```

## Inspect the pose

Start with `runs/design/pdz-peptide-dock/result.csv`. Inspect the peptide's C-terminal carboxylate, P4 Thr/P5 Glu/P6 Val, and their placement in the PDZ groove.

To dock another sequence, change `condition.sequence.P` and `design_length.P` together. For a designed covalent cycle, add explicit endpoints and leaving atoms as shown in [Lactam and Isopeptide Design](Lactam-and-Isopeptide-Design).

![YKKTEV docked to PSD-95 PDZ1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdz-peptide-dock.png)

The representative's terminal P6 O–Leu75 N and P6 OXT–Gly76 N distances are 2.72 Å and 2.79 Å. Receptor author Leu75/Gly76 correspond to CIF label A14/A15; the detail panel uses author numbering.

[Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/pdz-peptide-dock.provenance.json).

## Recorded run

The bundled run used seed `20261113`, 400 sampling steps, PartiScore and OpenMM. Both outputs contain chains A and P. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Generated CIFs | OpenMM completed | Representative | Native table |
| ---: | ---: | --- | --- |
| 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdz-peptide-dock/results/recorded/pdz-peptide-dock/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/pdz-peptide-dock/results/recorded/pdz-peptide-dock/result.csv) |

To reuse the downloaded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.
