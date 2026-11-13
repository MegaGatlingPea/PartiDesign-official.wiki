<p align="center"><img src="https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/milkfrog.png" width="180" alt="PartiDesign MilkyFrog"></p>

# PartiDesign

Design proteins, peptides, antibodies, nucleic acids and small molecules with explicit molecular conditions.

Start with a **Task YAML**: choose the molecules to generate, retain the context you need, then specify sequence, geometry and chemical connectivity. Run `partidesign design` for direct generation or `partidesign pipeline` for sequence/structure refinement and evaluation.

| Start here | What you will find |
| --- | --- |
| [Agent Skill](Agent-Skill) | Recommended guided setup, task authoring and execution |
| [Getting Started](Getting-Started) | Installation, model setup and a first design |
| [Task YAML Guide](Task-YAML-Basics) | Every supported task field, with complete examples |
| [Choose a Task](Choosing-a-Task) | Applications organized around your design goal |
| [Runtime](Runtime-Overview) | CLI commands, compute allocation and efficient execution |
| [Read Results](Reading-Results) | CIFs, score tables, validation and candidate selection |

> [!TIP]
> **Start with the official agent skill**
>
> We strongly recommend **PartiDesign MilkyFrog** for preparing Task YAML, choosing commands and allocating compute. Open your PartiDesign checkout in Codex and ask for `$partidesign-milkyfrog`. Give the agent your target, molecular constraints and available hardware. [Agent skill setup and example requests](Agent-Skill).

## Applications

| Design goal | Selected examples |
| --- | --- |
| Protein | [INSR binder](Protein-Binder-Design), [motif scaffolding](Protein-Motif-Scaffolding), [ligand-binding protein](Ligand-Binding-Protein-Design) |
| Peptide | [MDM2 linear binder](Linear-Peptide-Design), [lactam](Lactam-and-Isopeptide-Design), [multiple bridges](Multibridged-Peptide-Design) |
| Antibody | [GLP1R VHH](VHH-Design), [paired VH/VL](Paired-Antibody-Design), [CDR redesign](Selective-CDR-Redesign) |
| Nucleic acid | [RNA aptamer](RNA-Aptamer-Design), [RNA motif](Nucleic-Acid-Motif-Scaffolding), [known sequence](Nucleic-Acid-Known-Sequence-Structure) |
| Ligand | [KRAS pocket](Pocket-Conditioned-Ligand-Design), [single-site growth](Single-Site-Fragment-Growth), [multiple growth sites](Multi-Site-Fragment-Growth) |
| Docking | [Peptide](Peptide-Docking), [LARP1–RNA](RNA-Docking), [ligand pose](Ligand-Structure-Docking) |
| Existing candidates | [Optimize a complex](Existing-Complex-Optimization), [screen sequences](Sequence-Screening), [screen ligands](Ligand-Screening) |

> [!IMPORTANT]
> **Refine geometry and score interfaces**
>
> Use `postprocess: true` for docking, elaborate covalent topology and ligand generation. Docking uses `partidesign design` with `score: true` for PartiScore. [OpenMM](OpenMM-Relaxation) and [PartiScore](PartiScore) explain the settings and output fields.

[Source repository](https://github.com/MegaGatlingPea/PartiDesign-official) · [CLI reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/commands.md) · [Help](Troubleshooting)

![A 25-residue MDM2 peptide with five covalent connections, generated and relaxed with PartiDesign](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-multibridge.png)

[Build this multibridged peptide](Multibridged-Peptide-Design) · [See the lactam atomization comparison](Lactam-and-Isopeptide-Design) · [Download inputs and recorded results](Choosing-a-Task#download-the-cases)
