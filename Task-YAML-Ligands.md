# Ligand Chemistry and Fragment Growth

Choose how much ligand chemistry to retain, then specify the remaining heavy-atom budget and any growth connections.

## Select a chemistry mode

Declare a design ligand with `design_chains: [{L: ligand}]`. Each row below describes the condition for that chain:

| Goal | Fields inside `condition` | Atom count |
| --- | --- | --- |
| Generate chemistry and pose | Omit `ligand.L` | Explicit `design_length.L`, or `from_distribution` |
| Dock a known SMILES | `ligand: {L: {mode: smiles, smiles: "O=C(O)C1=CC=CC=C1"}}` | Supplied graph |
| Generate a CCD component's pose | `ligand: {L: {mode: ccd, ccd: WHL}}` | CCD graph |
| Regenerate a source ligand's pose | `ligand: {L: {mode: type_bond}}` | Source graph |
| Retain source centers, generate chemistry | `backbone: [L]` | Source atom centers |
| Retain selected atoms and grow chemistry | `ligand: {L: {mode: atom_motif, atoms: [C24, C21, O3]}}` | Explicit sampling count |

Counts exclude hydrogens. A supplied complete graph resolves the count, so omit an independent length plan or make it agree. SMILES must contain one connected component. CCD mode requires L to be absent from the input; source-based `type_bond`, `atom_motif` and `backbone` require source chain L. Ligand backbone uses `condition.backbone`.

`from_distribution` requires an input pocket and exactly one design chain, a ligand with unresolved size. Use it for free chemistry; fixed graphs, retained centers and multiple design chains require another count plan.

This complete docking task fixes ligand chemistry and samples its pose against the input receptor:

```yaml
benzoic_acid_docking:
  input: ./receptor.cif
  sample_num: 4
  design_chains: [{L: ligand}]
  condition:
    ligand:
      L:
        mode: smiles
        smiles: "O=C(O)C1=CC=CC=C1"
  score: true
  postprocess: true
```

For ligand generation, enable `postprocess: true` to request OpenMM refinement. For docking, also enable `score: true` to request PartiScore. Keep the default `override: true` so the refinement stage runs.

## Grow from a retained fragment

The following fragment belongs in a task whose input contains ligand L and whose `design_chains` includes `{L: ligand}`:

```yaml
design_length: {L: [12, 13, 14]}
condition:
  ligand:
    L:
      mode: atom_motif
      atoms: [C9, C13, C12, C11, N5, C10]
      attachments:
        - {atom: C12, new_atom: 1, order: single}
        - {atom: C10, new_atom: 2, order: single}
postprocess: true
```

The sampling count must cover every retained atom. The six retained atoms count toward each size, so 12, 13 and 14 generate six, seven and eight new atoms. Each `atom` must name a retained scaffold atom. `new_atom` is a 1-based endpoint index among the new atoms; omitting it uses the attachment's list position. It selects an endpoint, while the overall length plan sets the growth budget. `order` defaults to `single` and also accepts `double`, `triple`, `aromatic`.

Attachments preserve internal scaffold bonds and non-bonds and allow only the declared scaffold-to-new connections. New elements, coordinates and new-to-new bonds remain generated. Two growth sites can produce separate substituents or a bridge. Use a checkpoint supporting bond-order and non-bond conditioning; incompatible checkpoints fail validation.

Reconstruction retains a chemically valid fragment containing every protected motif atom and required endpoint. Unattached fragments can be discarded. With no protected atoms, the largest valid fragment is retained. Read the actual molecule's SMILES and heavy-atom count from the output and `result.csv`.

## Declare fixed ligand context

A ligand omitted from `design_chains` remains context. Its actual pose stays in `input`; a `condition.ligand.L` SMILES declaration supplies trusted chemistry for OpenMM, including custom residue names. Its full element and bond graph must match the retained source component. Keep that declaration when relaxing saved CIFs; mismatched chemistry produces an error.

Continue with [Single-Site Growth](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Single-Site-Fragment-Growth), [Multi-Site Growth](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Multi-Site-Fragment-Growth), or [ligand.yaml](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/ligand.yaml).
