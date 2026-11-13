# Sequence Identity and Modified Residues

Use `condition.sequence` to fix complete sequences or selected residue identities while the remaining positions are generated.

## Fix a complete sequence

This complete RNA task obtains its length from the sequence:

```yaml
rna_structure:
  sample_num: 2
  design_chains: [{R: rna}]
  condition:
    sequence:
      R: GGCUCUCACUGGCC
```

Proteins and peptides use standard one-letter amino-acid codes. RNA uses `A/C/G/U`; DNA uses `A/C/G/T`. With a target context, a fully specified identity supports pose generation. With no target, it specifies a structure-generation request.

## Fix selected positions

This fragment belongs inside a length-15 peptide task. Positions 2 and 14 are reserved as cysteines; other identities remain free:

```yaml
condition:
  sequence:
    P:
      - {resid: 2, residue: C}
      - {resid: -2, residue: C}
```

> [!IMPORTANT]
> **Give sparse identities a length**
>
> Sparse positions use final design numbering. They require an independent length fact, such as `design_length: {P: [15]}`. Add explicit SG–SG connectivity under `condition.bond` when those cysteines form a disulfide.

## Name a modified component

Bracketed CCD names author known polymer chemistry:

```yaml
# Inside condition.sequence for a peptide chain.
P: "A[MK8]G"
```

This sequence contains three residues. The local CCD supplies the component’s atoms and bonds. A copied modified source residue keeps its source atom inventory and chemical identity. Sequence declarations at copied positions must agree with that source.

## Atomize a standard residue for a side-chain link

> [!TIP]
> **Atomize a difficult bond endpoint**
>
> When polymer-token bond geometry is poor, try a bracketed standard identity such as `[GLU]` or `[LYS]` at a newly designed position. With a complete CCD component, each retained heavy atom becomes a model token. The exported structure reports the amino acid as one polymer residue.

This fragment applies the representation to a lactam endpoint.

```yaml
# Inside a length-15 peptide task.
condition:
  sequence:
    P:
      - {resid: 9, residue: "[GLU]"}
```

The corresponding N-terminal-to-GLU connection and leaving atom are shown in [Bonds and Cyclization](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds). A complete CCD is required for the atomized representation. The resolver can use a canonical parent proxy when that component is unavailable. Source-copied standard residues retain their source representation; author new bracketed positions to use this technique.

Bracket spelling supplies identity and chemistry. Add `contig` with source coordinates when the goal is a coordinate motif. Keep secondary-structure selections on compatible standard polymer tokens when using atomized residues.

See [Modified Peptide Motif Scaffolding](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Modified-Peptide-Motif-Scaffolding) for the source-coordinate route.


## Modified residues in a pipeline

> [!NOTE]
> **Preserve the modified identity**
>
> Pipeline sequence preparation requires a canonical parent for each fixed modified polymer residue. The resolver reads that parent from its supported mapping and CCD metadata. Keep the exact bracketed identity in the task. The parent supports sequence preparation while the modified residue and its declared bonds remain in the product. Review the realized residue identities before expanding a campaign.
