# Inputs, Design Chains and Context

Use `input` and `design_chains` to identify the source structure and the molecules whose identities or coordinates will be generated.

## A protein binder task

This complete task uses the bundled protein receptor structure and generates a new chain `P`:

```yaml
protein_binder:
  input: ./configs/examples/structures/protein_design/prot_bind_prot.pdb
  sample_num: 5
  design_chains: [{P: protein}]
  design_length: {P: [40]}
  hotspot: E64/E88/E96
```

Run bundled examples from the repository root. Every relative path in a task resolves from the invocation directory. Absolute paths are useful when the task file lives elsewhere.

The reader takes the first model of a local `.pdb` or `.cif` file. Inspect its chain identifiers before writing selectors.

## Assign each chain a role

| Source chain | Declared in `design_chains` | Role |
|---|---|---|
| Absent | Yes | New molecule generated from the task conditions |
| Present | Yes | Design molecule; conditions specify retained information |
| Present | No | Context retained for the design |

For a source design chain, choose the information to retain explicitly: `sequence` for identity, `backbone` for representative centers, or `contig` for copied residue motifs. A source chain can otherwise be redesigned.

Each `design_chains` item contains one chain-to-modality mapping. Chain IDs must be unique, nonempty strings of at most 32 characters.

| Modality | Authoring intent |
|---|---|
| `protein` | Protein sequence and structure design |
| `peptide` | Explicit peptide design with protein chemistry |
| `rna` | RNA design |
| `dna` | DNA design |
| `ligand` | Small-molecule chemistry or pose generation |

Declare peptide intent with `peptide`; this participates in model routing. A short `protein` task keeps protein intent.

## Add an auxiliary bridge

For a peptide joined through a defined small molecule, declare both design chains. This task fragment pairs peptide `P` with a WHL linker `W`:

```yaml
design_chains: [{P: peptide}, {W: ligand}]
design_length:
  joint:
    - {P: 15}
condition:
  ligand:
    W: {mode: ccd, ccd: WHL}
```

The CCD graph determines the linker’s heavy-atom count. Its connections to the peptide are authored under `condition.bond`.

## Check source identity

Use CIF label-chain and label-sequence identifiers for source selectors. PDB selectors use its chain, residue number, and optional insertion code. If a PDB author chain spans several `TER` segments, assign clear source chain IDs before selecting a design segment. Context coordinates follow the selected checkpoint’s context mode.

Continue with [Lengths and Sample Budgets](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Lengths-and-Samples) and [Numbering and Selectors](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Selectors).
