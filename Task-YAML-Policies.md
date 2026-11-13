# Scoring, Relaxation and Omission Policies

Set final scoring, OpenMM refinement and free-identity omission explicitly when they matter to the task.

## Request scoring and refinement

These fields belong at the task root in either schema:

```yaml
# Inside a docking task.
score: true
postprocess: true
override: true
```

| Field | Default | Effect |
| --- | --- | --- |
| `score` | `false` | Request final PartiScore evaluation. |
| `postprocess` | `false` | Request the OpenMM postprocessing stage. |
| `override` | `true` | Permit that stage to refine and replace the candidate structure. |

For docking, enable both `score` and `postprocess`. Enable `postprocess` for complex topology and ligand generation as well. Keep `override: true`: setting it to `false` skips the corresponding OpenMM replacement stage. To preserve an original structure before a separate refinement run, save a copy and use the [relax command](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Relax).

Scoring requests final interface evaluation. Search rewards, Best-of-N selection, MPNN redesign and refolding have their own workflow settings. See [PartiScore](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/PartiScore), [OpenMM Relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation) and [Pipeline Runtime](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline) for model and resource settings.

Task `override` is a boolean refinement policy. The CLI option `--override KEY=VALUE` edits configuration values and uses a separate interface.

Pipeline takes ownership of these stages: generation disables task `score` and `postprocess`, as well as search/reward. `--relax true` controls inter-round OpenMM; a one-round workflow has no inter-round relaxation. Final interface scoring can use `partidesign score RUN/TASK/final/success --model-dir "$MODEL_DIR"`. See [OpenMM stage handling](OpenMM-Relaxation) for refinement inputs and recovery.

## Omit identities at free positions

`rm_token_type` uses canonical model token names, such as `CYS`, `MET`, RNA `C` and DNA `DC`; names are case-insensitive. The shipped global policy is `[CYS]`. It takes precedence over task lists, so a task-level override requires a compatible global setting.

| Global value | Task value | Effective omission |
| --- | --- | --- |
| `[CYS]` or another list | Any | Global list |
| `null` | Omitted or `null` | `[CYS]` |
| `null` | `[CYS, MET]` | Task list |
| `null` | `[]` | None |
| `[]` | Any | None for every selected task |

For example, put this inside a task to omit cysteine and methionine when the global value is `null`:

```yaml
rm_token_type: [CYS, MET]
```

Use `rm_token_type: []` with global `null` to allow all native identities at free positions. Use global `[]` when that policy should apply to every selected task. Consult [Runtime Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Design) for configuration overrides.

Use these complete previews to enable task-level omission or allow all native identities globally:

```bash
partidesign design configs/examples/protein.yaml --task protein_fixture \
  --override rm_token_type=null --show-config
partidesign design configs/examples/protein.yaml --task protein_fixture \
  --override 'rm_token_type=[]' --show-config
```

## Protected identities

The policy applies to free identity generation. Explicit sequence identities, retained context, modified components and coordinate-conditioned positions are protected. A fixed cysteine used as a disulfide endpoint therefore remains available under the default CYS omission policy. A source `UNK` motif keeps its coordinate exemption while its identity remains predicted.

MPNN uses its own one-letter `rm_aa` policy. Configure it separately when the pipeline includes sequence redesign. Check both policies when tracing why a residue can appear in native generation or after MPNN.

For final inspection, read exported chemistry, relaxation status and score columns together in [Reading Results](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Reading-Results).
