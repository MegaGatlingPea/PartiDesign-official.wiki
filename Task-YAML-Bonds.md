# Bonds, Cyclization and Leaving Atoms

Use explicit bonds to connect addressable atoms across a design, and remove eligible leaving atoms when defining covalent products.

## Head-to-tail closure

This complete task creates a 15-residue cyclic peptide:

```yaml
cyclic_peptide:
  sample_num: 2
  design_chains: [{P: peptide}]
  design_length: {P: [15]}
  cyclic_offset: true
  condition:
    bond:
      - atom1: {chain: P, resid: 1, atom: N}
        atom2: {chain: P, resid: -1, atom: C}
        order: single
  postprocess: true
```

> [!IMPORTANT]
> **Declare closure and cyclic encoding**
>
> The bond declares terminal connectivity. `cyclic_offset` supplies cyclic relative-position encoding. Set both for this task. When multiple protein/peptide design chains are present, use `cyclic_offset_chains: [P]` to select the chains receiving cyclic encoding.

Polymer endpoints use `chain`, `resid`, `atom`, plus optional source `ins_code`. Design residues use final 1-based positions; negatives count from the end. Context endpoints use positive source identifiers. A ligand endpoint uses stable `chain` and `atom` names, with no `resid`.

## Disulfide and hydrocarbon connections

Inside a peptide task with at least ten residues, fix the cysteines before using SG endpoints:

```yaml
condition:
  sequence:
    P: [{resid: 2, residue: C}, {resid: 10, residue: C}]
  bond:
    - atom1: {chain: P, resid: 2, atom: SG}
      atom2: {chain: P, resid: 10, atom: SG}
      order: single
```

<details>
<summary><strong>Hydrocarbon staples and small-molecule bridges</strong></summary>

For a hydrocarbon staple, the native MK8 example fixes `[MK8]` at positions 4 and 8 and connects their `CE` atoms with `order: double`. Use the actual CCD identity and atom names available to the model. Keep secondary-structure labels off atomized carrier positions; see [Secondary Structure](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure).

For a WHL bridge, add `{W: ligand}` to `design_chains` and `condition.ligand.W: {mode: ccd, ccd: WHL}`. Fix peptide Cys4/Cys11, then declare P4 SG–W CK and P11 SG–W CH single bonds. A joint length row contains the polymer length, such as `{P: 15}`; CCD chemistry determines W's atom count. See the complete [small-molecule bridge case](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Small-Molecule-Bridged-Peptide-Design).

</details>

## Lactams and leaving atoms

Inside a 15-residue peptide task, this fragment joins the N terminus to the Glu9 side chain:

```yaml
condition:
  sequence:
    P: [{resid: 9, residue: "[GLU]"}]
  bond:
    - atom1: {chain: P, resid: 1, atom: N}
      atom2: {chain: P, resid: 9, atom: CD}
      order: single
      omit_atoms: [{chain: P, resid: 9, atom: OE2}]
postprocess: true
```

For a Lys–Asp isopeptide link, fix `[LYS]` and `[ASP]`, connect Lys `NZ` to Asp `CG`, and omit Asp `OD2`. Bracketing an available standard CCD component can switch de novo positions to an atomized carrier. This gives an alternative representation to try when polymer bond geometry is poor. Check the resulting bond geometry after refinement; [Sequence Identity](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Sequence) explains the conversion rules.

> [!IMPORTANT]
> **Choose an eligible leaving atom**
>
> `omit_atoms` applies to eligible design endpoint components. Context atoms, bond endpoints, hard motif atoms and free/partial ligand chemistry are protected. Correct the endpoint chemistry or motif atom selection when a protected leaving atom blocks the product definition.

## Orders and addressability

Use `single`, `double`, `triple` or `aromatic` for an exact order. Omitted order, `any` and `unknown` request bond existence; unresolved order may be exported as unknown in CIF. Identical declarations collapse; conflicting orders fail.

Side-chain endpoints require known identity. Stable design-ligand endpoints come from `type_bond`, `ccd` or retained `atom_motif` atoms. Use [attachments](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Ligands) for a retained ligand atom connected to a new generated atom.

> [!TIP]
> **Inspect the relaxed topology**
>
> Enable `postprocess: true` for topology-rich tasks, keep `override: true`, and inspect both exported connectivity and relaxed distances.

Full covalent examples: [peptide.yaml](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/peptide.yaml).
