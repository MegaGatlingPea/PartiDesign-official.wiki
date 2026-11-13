# Secondary-Structure Conditions

Use secondary-structure conditions to guide the fold of a generated protein, peptide, RNA or DNA chain.

## Three channels

| Channel | Protein / peptide | RNA / DNA |
| --- | --- | --- |
| `coarse` | Whole-chain `alpha` or `beta` | Whole-chain `paired` or `unpaired` |
| `token` | Ranges labelled `helix`, `sheet`, `loop` | Ranges labelled `paired`, `unpaired` |
| `pair` | Relations `adjacent`, `not_adjacent` | Relations `paired`, `unpaired` |

All token ranges address final design positions. A coarse label provides a whole-chain preference; token labels describe selected regions; pair labels relate declared regions.

This complete task asks for a short protein with two neighbouring strand blocks:

```yaml
two_strands:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [15]}
  condition:
    secondary_structure:
      coarse: {P: beta}
      token:
        P:
          sheet: "1-6,10-15"
          loop: "7-9"
      pair:
        adjacent: [["P1-6", "P10-15"]]
```

For a protein pair relation, each endpoint must exactly match a complete helix or sheet block declared under `token`. Endpoints must belong to the same chain. A selector covering half a strand, an undeclared region, or a loop fails validation. Declare the intended block first, then use that complete block in `pair`.

## Nucleic-acid pairing

Inside a task with a 12-residue RNA chain R, a hairpin-style condition can read:

```yaml
condition:
  secondary_structure:
    token:
      R:
        paired: "1-4,9-12"
        unpaired: "5-8"
    pair:
      paired: [["R1-4", "R9-12"]]
```

RNA/DNA `paired` relations may connect compatible declared ranges on different design chains. `unpaired` relations stay within one chain. Declare token labels that agree with each relation. Self-relations on the same unit and contradictory relations fail validation; split or correct the affected ranges.

## Combine with chemistry and geometry

Sequence conditions can fix identities while secondary-structure channels guide conformation. A backbone or motif condition supplies more local geometric information. Use only the channels needed to express the task, then inspect the generated fold and any requested refolding results.

Ligands reject secondary-structure conditions. In a polymer chain containing atomized carriers, `coarse` labels apply to the standard polymer tokens and skip the carriers. Explicit `token` or `pair` selections that touch a carrier fail validation. This applies to de novo bracketed standard residues that resolve to carriers, such as `[GLU]`, and modified residues such as `[MK8]`.

For example, `A[GLU]A` accepts `coarse: {P: alpha}` or a token helix selection `"1,3"`; a token selection `"1-3"` includes the carrier and fails. Keep explicit SS selections on compatible standard positions. Use source coordinates to condition the carrier's geometry through an [atomic motif](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Motifs).

See [Secondary-Structure-Guided Nucleic Acid Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Nucleic-Acid-Secondary-Structure) for applications and [nucleic_acids.yaml](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/nucleic_acids.yaml) for complete task files.
