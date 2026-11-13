# Combining Conditions and Resolving Conflicts

Build a task by stating retained identities, source geometry, size and topology separately, then check that they agree.

## A compatible combination

This complete task generates a 15-residue peptide with fixed disulfide endpoints and free identities elsewhere:

```yaml
disulfide_peptide:
  sample_num: 2
  design_chains: [{P: peptide}]
  design_length: {P: [15]}
  condition:
    sequence:
      P: [{resid: 2, residue: C}, {resid: 14, residue: C}]
    bond:
      - atom1: {chain: P, resid: 2, atom: SG}
        atom2: {chain: P, resid: 14, atom: SG}
        order: single
  postprocess: true
```

Sequence establishes SG-bearing identities; length resolves position 14; the bond establishes connectivity. The remaining identities and coordinates are generated. Add `score: true` when using a target for docking or interface evaluation.

## Repair common conflicts

The fragments in this table assume an otherwise complete normal task. Each correction gives the smallest relevant change.

| Conflicting fragment or omission | Cause | Valid correction |
| --- | --- | --- |
| `sequence: {P: AAAAA}` with `design_length: {P: [15]}` | Full sequence fixes length 5. | Use length 5, omit that length plan, or provide a length-15 sequence. |
| Only `sequence: {P: [{resid: 2, residue: C}]}` | Sparse identity leaves total size unresolved. | Add `design_length: {P: [15]}` or another complete size fact. |
| `backbone: [P]` plus `contig: {P: {token: P1-10}}` | Two competing source-geometry modes on P. | Keep either backbone or contig for P. |
| Copied Cys motif plus `sequence: {P: [{resid: 1, residue: A}]}` at its mapped position | Explicit identity conflicts with copied identity. | Preserve C at that position, or change the copied motif definition. |
| `[MK8]` at P4 with `token: {P: {helix: "1-15"}}` | The explicit range targets an unsupported carrier. | Exclude P4 from token/pair selections. Coarse labels automatically skip carriers. |
| `crop: {exclude: [A33]}` and `hotspot: A33` | A required interface residue is excluded. | Retain A33 or revise the hotspot selection. |
| `omit_atoms` names a bond endpoint or hard motif atom | A protected atom is requested for removal. | Keep the endpoint; revise eligible leaving-atom chemistry or the motif selection. |
| Only `cyclic_offset: true` | Relative-position encoding leaves connectivity unspecified. | Add the terminal C–N bond shown in [Bonds](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds). |

## Check chemistry before endpoints

A side-chain bond needs known residue identity. Fix Cys before declaring SG, or copy a motif with that known identity. A designed ligand endpoint needs stable atom names from `ccd`, `type_bond` or the retained part of `atom_motif`. For scaffold-to-new-atom growth, use `attachments` with a new-atom endpoint index.

Source-copied standard residues keep their source representation. Applying bracket spelling to force those copied positions into CCD carriers produces a chemistry conflict. Use a new de novo `[GLU]` or `[LYS]` position for the atomized-carrier route, or retain compatible source chemistry.

Selecting an existing chain in `design_chains` gives it design status. Add a complete `sequence` to preserve identity, a `backbone` to condition its representative centers, or a `contig` to copy selected residue motifs. Fixing every identity changes the request to structure or pose generation; leave selected identities free when sequence design is intended.

## Keep configuration layers separate

Task root fields describe molecular work. Batch size, seed, model paths, output roots, search rewards and pipeline rounds belong in runtime or workflow configuration. A screen YAML describes supplied candidates; a custom scaffold YAML describes source edit windows. Each has its own schema.

Run both inspections after editing:

```bash
partidesign design my_tasks.yaml --task my_task --show-config
partidesign check my_tasks.yaml --task my_task
```

Use the reported field path and source selector to repair the cause, then inspect the resolved task again. The [complete field tables](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Complete-Syntax) list the accepted keys and defaults.
