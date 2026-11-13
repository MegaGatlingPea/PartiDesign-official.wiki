# Existing Complex Optimization

Explore structures near an existing candidate while retaining its target, chain layout and authored molecular conditions. This is useful after selecting an interface pose or a particular peptide topology.

## Sample around one reference

The standalone `design` entry uses a Task YAML with a `partial` reference. This complete example samples around the bundled 100-residue protein refold:

```yaml
partial_protein:
  input: null
  sample_num: 4
  design_chains: [{P: protein}]
  condition:
    secondary_structure:
      coarse: {P: alpha}
  rm_token_type: [CYS]
  score: false
  postprocess: false
  partial:
    reference: configs/examples/structures/partial_diffusion/protein_refold.cif
    fraction: 0.625
```

Run from the PartiDesign repository root:

```bash
partidesign design configs/examples/partial_diffusion.yaml --task partial_protein \
  --model-dir "$MODEL_DIR" --run-name protein_partial
```

The reference supplies current geometry and lengths. Fraction 0.625 uses the last 250 intervals of the 400-interval grid. Keep fixed identities, motif mappings and bond endpoints compatible with that reference. [Partial task syntax](Task-YAML-Partial).

## Optimize a set of complexes

For pipeline, place the complete seed complexes in a directory with `annotation.csv`. Each row identifies a file, a shared task pool and the native task settings. The bundled peptide directory contains linear and head-to-tail cyclic starting complexes:

```bash
partidesign pipeline configs/examples/optimization --preset protein \
  --model-dir "$MODEL_DIR" --run-name peptide_optimization --plan
partidesign pipeline configs/examples/optimization --preset protein \
  --model-dir "$MODEL_DIR" --run-name peptide_optimization
```

The directory entry creates partial children, retains their parents and starts the configured refinement rounds. Actual lengths and topology come from each seed. Add native condition fields to annotation rows for fixed identities, motifs, hotspots and explicit links. Keep different targets in different task pools.

Inspect movement relative to the seed, retained motifs, interface geometry and final filtering. Existing source labels such as `passed` or `rejected` remain provenance in the annotation; the new workflow evaluates its candidates using its configured criteria.

For a target-specific example with both entry points and downloadable inputs, use [GLP1R antibody complex optimization](Antibody-Complex-Optimization).

[Annotation format and workflow controls](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/pipeline.md#optimize-existing-structures)
