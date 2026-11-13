# Complete Syntax and Defaults

Use these tables to find every task field, its default and the guide page explaining valid combinations.

## Normal task root

A normal task uses `format: normal`, or omits `format`. Each top-level task name maps to one task definition.

| Field | Type / default | Use and constraints |
| --- | --- | --- |
| `input` | Local PDB/CIF path; omitted / `null` | Source geometry and context. First model is read. Relative task paths use the invocation directory. |
| `sample_num` | Required positive integer | Basic samples per size plan; children per partial reference. |
| `design_chains` | Required nonempty list | One `{chain: modality}` mapping per item; unique IDs, at most 32 characters; protein, peptide, rna, dna or ligand. |
| `design_length` | Optional mapping; omitted / `null` | Required while any size remains unresolved; list/grid for one chain, explicit `joint` rows for multiple polymer design chains. Ligand sizes count heavy atoms. |
| `condition` | Optional mapping; omitted / `null` | The six condition groups below; omission / `null` supplies none. |
| `partial` | Optional mapping | Restart from one complete current candidate CIF. |
| `crop` | Optional mapping; omitted / `null` | Source `include`, `proximity`, `exclude`. Omitted include starts with the full source. |
| `hotspot` | Optional source selector; omitted / `null` | Intended context-interface residues. |
| `format` | `normal` | Choose the normal schema. |
| `score` | Boolean; `false` | Request final PartiScore. Recommended for docking. |
| `postprocess` | Boolean; `false` | Request OpenMM. Recommended for docking, complex topology and ligand generation. |
| `override` | Boolean; `true` | Enables OpenMM replacement; `false` skips that stage. |
| `cyclic_offset` | Boolean; `false` | Cyclic relative-position encoding for selected protein/peptide chains. |
| `cyclic_offset_chains` | Optional nonempty unique chain list | Requires `cyclic_offset: true`; selects protein/peptide design chains. Required when cyclic encoding is enabled with multiple such chains. |
| `rm_token_type` | Optional canonical-token list | Global policy takes precedence; task omission / `null` defaults to `[CYS]` when global is `null`; `[]` disables omission. |

Learn [Inputs](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Inputs-and-Chains), [Lengths](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Lengths-and-Samples), [Selectors](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Selectors) and [Policies](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Policies).

Pipeline takes ownership of these stages: generation disables task `score` and `postprocess`, as well as search/reward. `--relax true` controls inter-round OpenMM; a one-round workflow has no inter-round relaxation. Final interface scoring can use `partidesign score RUN/TASK/final/success --model-dir "$MODEL_DIR"`. See [OpenMM stage handling](OpenMM-Relaxation) for refinement inputs and recovery.

## Condition groups

Each group is a child of `condition`.

| Group | Accepted structure | Meaning / combinations |
| --- | --- | --- |
| `sequence` | Chain → full string or `[{resid, residue}, …]` | Fixed identity. Full strings resolve length; sparse entries use final positions, including negative positions. `[CCD]` counts one residue. |
| `backbone` | Chain list | Source representative centers; standard polymer identity stays free. Source required; excludes contig on the same chain. |
| `contig` | Chain → `{token, polymer_atom, motif_min_length, motif_max_length}` | Copied source motifs and generated gaps. Length bounds occur together. Atom mapping narrows named residues. |
| `secondary_structure` | `{coarse, token, pair}` | Modality-specific fold labels and compatible region relations. Coarse skips atomized carriers; token/pair selections must avoid them. |
| `ligand` | Chain → one mode mapping | Retained ligand chemistry, atom motifs or fixed context SMILES. See mode table below. |
| `bond` | List of `{atom1, atom2, order, omit_atoms}` | Required connections; stable endpoints and compatible chemistry required. |

`contig.token` combines generated lengths/ranges and source spans with `/`. `polymer_atom` is omitted / `null` for all available valid atoms, or a residue mapping to atom-name lists / supported `tip` presets. Copied known identities remain fixed.

Secondary-structure channels accept protein/peptide `alpha` / `beta` coarse, `helix` / `sheet` / `loop` token, and `adjacent` / `not_adjacent` pair values. RNA/DNA use `paired` / `unpaired`. Protein pair endpoints exactly match declared whole helix/sheet blocks on the same chain; nucleic-acid paired relations may cross chains.

Polymer bond selectors use `{chain, resid, atom}` with optional source `ins_code`; stable ligand selectors use `{chain, atom}`. Exact orders are `single`, `double`, `triple`, `aromatic`. Omitted / `any` / `unknown` requests existence. `omit_atoms` lists eligible leaving-atom selectors; protected context, endpoints and hard motifs remain retained.

Read [Sequence](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Sequence), [Motifs](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Motifs), [Secondary Structure](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure) and [Bonds](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds) for examples.

## Ligand modes and attachments

| Mode | Fields | Source and size |
| --- | --- | --- |
| Free generation | Omit chain's ligand condition | Explicit count or one eligible `from_distribution` pocket task. |
| `smiles` | `mode`, `smiles` | Connected supplied graph determines size. Context declarations must match the input's full graph. |
| `ccd` | `mode`, `ccd` | CCD graph determines size; design chain absent from source. |
| `type_bond` | `mode` | Source elements and complete graph determine size. |
| `atom_motif` | `mode`, `atoms`, optional `attachments` | Source subset retained; explicit sampling size includes retained atoms. |

An attachment uses `{atom, new_atom, order}`. `atom` names a retained atom. `new_atom` is a positive 1-based endpoint index among generated atoms; default is the attachment's ordinal. `order` defaults to `single`, with the four exact bond orders supported. Per-site branch sizes remain generated. `condition.backbone: [L]` is the source-center route. See [Ligands](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Ligands).

## Partial fields

| Field | Default / requirement |
| --- | --- |
| `reference` | Required single actual complete candidate CIF. |
| `fraction` | Required finite `(0, 1]`; `round(fraction * 400) >= 1`. |
| `result_csv` | Optional explicit native metadata CSV; exactly one successful matching row. |
| `cdr_lengths` | Antibody only; each supplied role has all three positive CDR counts. |

A flex-context checkpoint is required. Actual lengths come from the reference. Workflow `replicas` / `include_parent` belong in pipeline configuration. See [Partial](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Partial).

## Antibody root and subgroups

| Root field | Default / requirement |
| --- | --- |
| `format` | Required `antibody`. |
| `sample_num` | Required positive integer; total across a scaffold list. |
| `antibody` | Required mapping with `scaffold`. |
| `antigen` | Optional `{input, crop, hotspot}`; crop/hotspot require input. |
| `score` | `false`; final PartiScore. |
| `postprocess` | `false`; OpenMM request. |
| `override` | `true`; `false` skips OpenMM replacement. |
| `rm_token_type` | Same policy as normal tasks. |
| `partial` | Same native fields, with antibody layout compatibility. |

| `antibody` subgroup | Accepted syntax and defaults |
| --- | --- |
| `scaffold` | Required built-in name, compatible distinct-source list, or `{path, roles, numbering: label_seq_id}` pointing to a scaffold YAML. List wrapper items accept `scaffold`, `design`, `paratope`, `template`. |
| `chains` | Exact-role output-ID mapping: defaults VH/VHH → H, VL → L. IDs distinct and clear of antigen IDs. |
| `design` | Per role `{cdrs, lengths, framework}`. Omitted: all CDRs mutable. `{}`: all fixed. Unmentioned roles fixed when a mapping is supplied. |
| `paratope` | Per role `{cdrs, framework}`. Default all CDRs, no framework; `cdrs: []` selects none. Independent of mutability. |
| `template` | Boolean; `true`. Soft framework geometry. |

CDR lengths accept `native`, `official`, a positive integer or inclusive `{min, max}`. Framework accepts `false`, `true` or source-position selectors. Custom scaffold files have their own CIF path, `include`, three per-role `design` windows, `structure_groups`, `exclude`, `design_insertions`, `reset_res_index`; their selector ranges use `..`. See [Antibody Syntax](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Antibodies).

## Copy a complete starting task

These two independent normal tasks show a free protein and a fixed-sequence RNA:

```yaml
protein_design:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [80]}

rna_structure:
  sample_num: 2
  design_chains: [{R: rna}]
  condition:
    sequence: {R: GGCUCUCACUGGCC}
```

Keep each task focused on its own compatible conditions. Check the selected task using [Runtime Check](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Check). The authoritative field reference is [docs/task_schema.md](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/task_schema.md).
