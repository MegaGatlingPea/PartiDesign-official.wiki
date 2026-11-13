# Physical postfiltering

Apply PyRosetta relaxation and physical/geometry filters to protein complexes already accepted by validation or a pipeline. This stage measures the selected concrete refolds and publishes a separate set of relaxed passing structures.

```bash
partidesign postfilter inference/binder_run --task binder --plan
partidesign postfilter inference/binder_run --task binder \
  --out postfilter/binder
```

For a pipeline, pass its run, task, `final/` or `final/success/` directory. Keep final acceptance records and predictions together. For standalone validation, retain success records and the associated complete refold files. A saved named criterion identifies which individual predictions qualify.

## Choose eligible chemistry

Supported complexes use the twenty standard amino acids in protein–protein or peptide–protein assemblies. Linear peptides and physical head-to-tail cyclic peptides are supported. Antibody heavy/light chains remain one binder assembly against the antigen. The plan reports exclusions for other chemistry or unresolved partner roles.

A physical cyclic peptide needs the explicit terminal C–N bond in its supplied structure. Saved design conditions and the actual refold graph have distinct roles: this stage relaxes the existing refold chemistry. Check those connections before selecting inputs.

Standalone validation contributes the union of concrete passing predictions, with duplicate nominations counted once. Pipeline postfiltering uses passing published final representatives and their saved policy. PPI inputs retain both required AF2 model winners and their matched acceptance evidence. Multi-method finals select CIFs marked `method_passed=true`.

## Understand the measurements

Protein binders require `bc1_protein_structural` and `bc2_protein_geometry`; peptides use `bc1_peptide_structural`. Every selected preset must pass. The protocol uses `beta_nov16`, one FastRelax repeat and up to 200 minimizer iterations. Existing amino-acid identities are repacked; backbone and sidechains can move while rigid-body jumps stay fixed.

| Measurement | Coordinate source |
| --- | --- |
| Binder energy, hydrophobicity, interface complementarity, binding energy, buried surface, contacts and hydrogen bonds | Relaxed complex |
| DSSP loop percentage | Input successful refold |
| Interchain Cα clashes within 2.5 Å | Input successful refold |
| Binder residues contacting target atoms within 4 Å | Input successful refold |

The default protein geometry preset requires zero backbone clashes and at least seven interface residues. Floating Rosetta metrics are rounded to two decimals before threshold comparison; geometry checks use finite measured values. Missing required measurements receive `unavailable`. Threshold failures retain their relaxed structure and metrics for inspection. Exact thresholds live in [postfilter presets](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/postfilter_presets.yaml).

## Read and recover the outputs

`metrics.csv` contains each selected refold's identities, measurements and preset outcomes. `success.csv` points to relaxed CIFs passing every required preset. `summary.json` separates selection errors, execution/measurement failures and threshold outcomes. Upstream confidence metrics, rankings and structures remain available in their original reports.

Repeating the command reuses matching completed sample records with their CIFs and retries incomplete work. To recalculate selected completed samples:

```bash
partidesign postfilter inference/binder_run --task binder \
  --out postfilter/binder --rerun
```

Use a fresh output directory for incompatible older output formats. CPU workers, threads, timeout and tool paths belong to the postfilter runtime YAML; see [Runtime Postfilter](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Postfilter).
