# Case Inputs and Numbering

Use the identifiers in each supplied input. CIF selectors use label chain/residue IDs; PDB selectors use the file's chain, residue number and insertion code. Literature numbering is recorded separately below.

| Cases | Supplied source and biological focus |
| --- | --- |
| INSR binders | Human insulin-receptor extracellular fragment from [4ZXB](https://www.rcsb.org/structure/4ZXB); chain E, author 6–155. |
| MDM2 peptides | Standard recipes use the repository’s locally renumbered MDM2-domain construct. Multibridge uses the downloaded [1YCR](https://www.rcsb.org/structure/1YCR) chain and retains author numbering. |
| Protein motif | p53 B19–27, FSDLWKLLP, from 1YCR; includes Phe19/Trp23/Leu26 recognition anchors. |
| CoA pocket | Repository-prepared six-residue atomic motif around [BCA](https://www.rcsb.org/ligand/BCA), 4-hydroxybenzoyl coenzyme A. The prepared ligand contains the 53-heavy-atom, two-phosphorus 3′-dephospho graph; P3D/O7A/O8A/O9A are omitted. A64/A86/A90/A114/A137/A145 provide pocket geometry. |
| GLP1R VHH | Repository sequence-based ECD model: chain A has 119 residues matching [GLP1R P43220](https://www.uniprot.org/uniprotkb/P43220/entry) 21–139. Optimization supplies a designed VHH seed in B. |
| PD-L1 antibodies | Human PD-L1 A from [7UXQ](https://www.rcsb.org/structure/7UXQ); variable domains come from the selected scaffold. |
| TNFR1 scaffold sampling | Repository-prepared [TNFR1 P19438](https://www.uniprot.org/uniprotkb/P19438/entry) extracellular structure, A author 30–211, 182 residues. |
| RNA motif/backbone | Human telomerase-RNA P2b variant from [1Q75](https://www.rcsb.org/structure/1Q75), GGCUCUCAGUGAGCC; motif copies A5–11. The RNA-binding protein case uses this hairpin context. |
| DNA backbone/context | Synthetic B-DNA dodecamer CGCGAATTCGCG from [1BNA](https://www.rcsb.org/structure/1BNA), supplied as a duplex. |
| KRAS ligands | Human KRAS G12C [6OIM](https://www.rcsb.org/structure/6OIM). MOV is bound AMG 510; input-structure docking retains Cys12–C25 covalency. Scaffold hopping uses the separately generated nine-atom fluorocresol reference supplied with that case. |
| Peptide docking | Receptor A is rat PSD-95 PDZ1 from [1RGR](https://www.rcsb.org/structure/1RGR). The task crops to A and creates a new linear P chain, `YKKTEV`; the source cyclic peptide B and its β-alanine linker C are excluded. |
| RNA docking | Human LARP1 LaM with AAAA RNA from [7SOS](https://www.rcsb.org/structure/7SOS). Local R1–4 map to author B−4 through B−1. |

## MDM2 numbering map

The common 83-residue PDB crop maps to 1YCR author positions 26–108. It carries Ala at local44/45, corresponding to Glu69/Lys70 in 1YCR (E69A/K70A). Its coordinates belong to the repository-prepared construct.

| Local crop | 1YCR author position |
| --- | --- |
| A1 | A26 |
| A29 | A54 |
| A33 | A58 |
| A36–37 | A61–62 |
| A42 | A67 |
| A47 | A72 |
| A68 | A93 |
| A71 | A96 |
| A83 | A108 |

The multibridge input contains author A25–109 and selects A54/A58/A61–62/A67/A72/A93/A96 directly. Both hotspot selectors identify the same target residues.

## KRAS numbering map

The CIF retains both label and author numbering. Label A26 is author Cys12; A82/A86/A109/A110/A113 are author Arg68/Met72/His95/Tyr96/Gln99. [Pocket design](Pocket-Conditioned-Ligand-Design#locate-the-pocket) lists measured source-ligand distances.

[Download exact case inputs](Choosing-a-Task#download-the-cases). Retain each input with its result tables and use the same source frame for motif and pose comparisons.


## Recorded execution

The direct-generation gallery contains **41 tasks, 99 CIFs and 42 completed OpenMM refinements**. The lactam comparison adds ten raw and ten refined structures. Sequence and ligand screens each evaluated two candidates.

All 41 design cases have recorded pipeline results, with 69 native stage records across eight submitted runs. Six zero-survivor task stages belong to an interrupted batch; their individual completed states and scope are linked explicitly. [Native run index](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/index.json). The [pipeline artifact audit](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/pipeline-artifacts.json) read 540 exported CIF copies with finite coordinates and unique heavy-atom names; native prediction/metric error records were empty.

The [topology audit](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/topology-audit.md) checked all 99 CIFs: 1,746 chemistry/topology assertions and 85 inventory checks passed. Its [JSON](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/topology-audit.json) and [CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/topology-audit.csv) contain per-file endpoints, bond orders, identities and measured distances.

| Setting | Recorded value |
| --- | --- |
| Date | 13–14 November 2026 |
| GPU | One NVIDIA RTX 4080 SUPER, 32 GiB reported device memory |
| Python / PyTorch / CUDA | 3.12 / 2.9.1 / 12.8 |
| OpenMM | 8.4 |
| Direct generation | Seed 20261113, 400 sampling intervals; ordinary batch 8, antibody batch 4 |
| Public source base | [`38d3adc`](https://github.com/MegaGatlingPea/PartiDesign-official/commit/38d3adc21e6e3d6ba63af58d2d0e253705d2dd3d) |
| Refold atom-mapping patch | [Seven-file patch](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/source/named-ccd-refold.patch), SHA-256 `d0d7a0483b02e954f3253939dd7a6aecf0ffdf305e2eb85dda228c33413c0a6b` |
| Patched runtime tree | Git tree `3b729df702c0ddeb9847851e10ba4bfa51408e15` |
| Rendering | Mol* 5.12.0, official HeadlessPluginContext; white background and consistent chain colors |

[Recorded model-file SHA-256 values](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/model-files.sha256) identify the generation and PartiScore checkpoints.

The source base has the same Git tree as the inference checkout used for generation (`1783c25518853615542dba7bee19715da9f15c3d`). The patch preserves named WHL/MOV chemistry through refolding, verifies authoritative row SMILES, and carries exact atom correspondence through inherited-condition checks. Verified native UID aliases take priority when predictor atom names coincide with different source atoms. The [fresh five-case GPU replay](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/source/curated-five-acceptance.json) records the final source revision, native artifacts and stage summaries.

[Reproduce the figures](Rendering-Figures) with the 71-view Mol* source, scene and replay bundle.

Each application links the unchanged native CIF and result table. Figure provenance records the exact CIF SHA-256, scene, camera and Mol* bond checks. Topology panels use bonds retained from the CIF's declared graph; their displayed lengths are measured from its coordinates.

[Install this runtime](Installation-and-Models) · [Read the result tables](Reading-Results) · [Download all cases](Choosing-a-Task#download-the-cases)


## Recorded groups and individual recipes

The recorded generator submitted compatible tasks in groups. Each native `resolved_config.yaml` retains the complete group and selected task names. Application commands run the chosen task alone; antibody examples use batch 4. The [original grouped invocations](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/generation-groups.json) preserve the measured commands, task counts and timing. Use the bundled CIF hashes to identify the recorded structures.

[Complete Wiki file checksums](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/SHA256SUMS) identify this document and asset bundle.
