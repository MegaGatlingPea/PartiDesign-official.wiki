# Backbone, Contigs and Atomic Motifs

Use backbone conditions for structural redesign, or contigs to place selected source residues inside a generated chain.

## Redesign an existing backbone

This complete task requires chain `B` in the input:

```yaml
backbone_redesign:
  input: ./my_target.cif
  sample_num: 2
  design_chains: [{B: protein}]
  condition:
    backbone: [B]
```

For a standard polymer, `backbone` conditions the representative centers: `CA` for proteins and peptides, `C1'` for RNA and DNA. Standard residue identities remain designable; modified source residues retain their known chemistry. Source length supplies the chain length. For a ligand, the same field conditions source atom centers while allowing chemistry to be generated; see [Ligands](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Ligands).

## Assemble a contig

Inside a normal task with source design chain `B`, write:

```yaml
condition:
  contig:
    B:
      token: "10-40/B19-27/10-40"
      motif_min_length: 50
      motif_max_length: 70
      polymer_atom:
        B19: [CA, C, O]
        B20: tip
```

The `/` separators concatenate generated gaps and copied source residues. `10` creates ten residues; `10-40` samples an inclusive gap length. `B19-27` copies nine source residues from chain B. Before the optional total-length bounds, this contig spans 29–89 residues. Give `motif_min_length` and `motif_max_length` together; every independent length declaration must agree with the resulting chain size. Separate source segments can preserve multiple motifs with generated linkers between them.

Source selectors follow the input file's numbering. All copied segments belong to the declared design chain. A chain can use either `backbone` or `contig`.

## Select motif atoms

With `polymer_atom` omitted or `null`, each copied residue supplies all available atoms with valid source coordinates. A mapping narrows only the residues named in that mapping. In the example, B19 supplies CA/C/O, B20 supplies its supported side-chain tip preset, and B21–27 supply all available atoms.

`tip` is a per-residue value for supported protein presets. The whole-field spelling `polymer_atom: tip` fails validation. An explicitly selected atom must exist and have valid coordinates; fix incomplete source data or select the atoms actually present.

A complete modified residue such as MK8 can be a coordinate motif. Preserve its CCD identity and provide the required heavy-atom coordinates in the source. Copying that residue with the default atom selection supplies its available full geometry. Bracket syntax in `sequence` supplies identity; contig selection supplies coordinates.

Copied known identities remain fixed even when the atom selection is small. For a source `UNK`, identity is generated while its selected coordinates guide sampling. Selected motif atoms are exported at model-predicted positions in the source frame. Evaluate their agreement with the source and inspect geometry after relaxation. A source residue carrying terminal `OXT` must land at a compatible terminal position. For an internal motif position, use a source structure with chemistry compatible with that position; the compiler checks source OXT before applying the atom selection.

Continue with [Protein Motif Scaffolding](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Protein-Motif-Scaffolding), [Modified Peptide Motifs](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Modified-Peptide-Motif-Scaffolding), or the complete [motif task examples](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/motif.yaml).
