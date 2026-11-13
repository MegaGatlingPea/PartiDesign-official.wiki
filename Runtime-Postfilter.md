# partidesign postfilter

Relax passing protein complexes with PyRosetta and apply structural/geometry presets. This CPU stage follows validation or the published final representatives of a pipeline.

```bash
partidesign postfilter inference/RUN --task binder --plan
partidesign postfilter inference/RUN --task binder \
  --config postfilter-local.yaml --out postfilter/binder
```

Accepted inputs include run/task directories, validation method directories, pipeline `final/`, and their `success/` directories. Several inputs can be selected together. Retain success records with the complete refold files and saved acceptance metadata. For pipeline input, keep the complete `final/` directory.

## Select eligible complexes

Supported chemistry is the twenty standard amino acids in protein–protein or peptide–protein complexes. Linear peptides and physical head-to-tail cyclic peptides are supported. Antibody heavy and light chains form one binder assembly against the antigen. Other molecular modalities, nonstandard components, mixed protein/peptide binder assemblies and ambiguous partners are excluded with recorded reasons.

A head-to-tail ring needs an explicit terminal C–N bond in the actual refold. Preserve that topology when preparing accepted structures. Saved design disulfide constraints are read as conditions upstream; this stage evaluates each supplied refold's existing chemistry.

Standalone validation input selects the union of concrete predictions passing saved named criteria, deduplicating repeated nominations. Pipeline input selects its passing published representatives. `--plan` reports selections, exclusions, presets and dependencies before workers parse structures or initialize PyRosetta.

## Configure CPU execution

```yaml
# postfilter-local.yaml
seed: 2026
workers: 8
threads: 1
timeout: 1800
dalphaball: null
dssp: null
```

These are the six supported runtime fields. The default `workers: null` uses the allocated CPU budget. Explicit workers are capped by CPU allocation and selected sample count; `threads` sets each actor's thread budget. `timeout` is per-sample seconds. Set tool paths only when automatic resolution needs assistance.

Persistent Ray CPU actors initialize PyRosetta once and process candidates across tasks. Each sample is parsed once, relaxed and measured, then published. A timed-out/lost actor is replaced for later samples. The supplied Linux environments include the pinned native dependencies; see [dependency setup](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/postfilter.md#dependencies-and-execution-settings).

| CLI option | Use |
| --- | --- |
| `INPUT ...`, repeatable `--task NAME` | Select accepted results. |
| `--config FILE` | CPU execution settings. |
| `--out PATH` | Independent output; multiple tasks use task-name subdirectories. |
| `--plan` | Preview selection and resources. |
| `--rerun` | Reprocess completed selected samples. |

## Read and reuse outputs

Protein binders use `bc1_protein_structural` and `bc2_protein_geometry`; peptides use `bc1_peptide_structural`. Every selected preset must pass. The protocol uses `beta_nov16`, one FastRelax repeat and up to 200 minimizer iterations, with existing identities repacked. Energy/interface metrics use relaxed coordinates; DSSP loop percentage and backbone geometry checks use the input refold.

Outputs include `metrics.csv`, passing `success.csv`, `summary.json`, `resolved_config.json`, per-sample records and relaxed CIFs. Upstream validation/ranking files remain available. Repeating the same command reuses matching completed sample records with their CIFs and retries incomplete/failed work. Keep these artifacts together. Changed calculations use `--rerun`; older incompatible output formats require a fresh output directory.

[Postfilter protocols, metrics and output details](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/postfilter.md)
