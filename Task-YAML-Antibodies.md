# Antibody Task Syntax

Use the antibody schema to choose a variable-domain scaffold, control sequence permissions and CDR lengths, and describe the antigen interface.

## A complete selective-CDR task

```yaml
selective_antibody:
  format: antibody
  sample_num: 2
  antibody:
    scaffold: adalimumab.6cr1
    chains: {VH: VH, VL: VL}
    template: true
    design:
      VH:
        cdrs: [CDR3]
        lengths: {CDR3: native}
      VL: {}
  antigen:
    input: ./configs/examples/structures/antibody_design/7uxq.cif
    crop: {include: [A]}
    hotspot: A20/A30-32
  score: true
  postprocess: true
```

`format: antibody`, positive `sample_num` and `antibody.scaffold` are required. The root accepts exactly `format`, `sample_num`, `antibody`, `antigen`, `score`, `postprocess`, `override`, `rm_token_type`, `partial`. Submit antibody and normal tasks in separate commands. Normal chain, contig, bond and cyclic fields belong to the normal schema.

Built-in paired scaffolds supply VH/VL variable domains. Use a VHH scaffold for a single domain.

## Scaffold roles and output chains

`antibody` has five groups: `scaffold`, `chains`, `design`, `paratope`, `template`.

Use a full built-in scaffold name, such as `adalimumab.6cr1`. `chains` maps all exact scaffold roles to distinct output IDs: `{VH: H, VL: L}` or `{VHH: H}` are the defaults. Choose other IDs when they would collide with retained antigen chains. Available definitions live in [scaffolds/](https://github.com/MegaGatlingPea/PartiDesign-official/tree/main/configs/resources/antibody/scaffolds).

## Define mutable identities and lengths

| `design` authoring | Effect |
| --- | --- |
| Omitted | All three CDRs of every role are mutable; framework identities stay fixed. |
| `{}` | Every role sequence stays fixed at native length. |
| `VH: {cdrs: [CDR3]}` | Only VH CDR3 is mutable; unmentioned roles stay fixed. |
| `VL: {}` | Full VL sequence stays fixed. |

Each role accepts `cdrs`, `lengths` and `framework`. A `lengths` entry applies to a selected CDR and accepts:

- `native`: the source count; the default.
- `official`: that scaffold's allowed insertion/deletion range.
- A positive integer: a fixed final count.
- `{min: 10, max: 15}`: an inclusive count interval sampled per candidate.

`framework` defaults to `false`. Use `true` to allow all framework identities to change, or a selector such as `"35/37/45/47"` for selected positions. These positions use source `label_seq_id` within the role. Select framework residues only. CDR positions are controlled through `cdrs`.

`template: true` supplies soft framework geometry; `false` removes it. Framework coordinates can move, and CDR coordinates are generated even when their identities are fixed.

## Separate antigen and paratope choices

`antigen` accepts `input`, `crop`, `hotspot`; crop and hotspot require its local input. Source selection follows [Selectors](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Selectors).

Within `antibody`, declare the intended contact region independently:

```yaml
# Inside antibody for a VHH task.
paratope:
  VHH:
    cdrs: [CDR1, CDR2, CDR3]
    framework: "26/34/51/58-59/95-96/115-116"
```

Each role accepts `cdrs` and `framework`. Omission includes all three CDRs and no framework; `cdrs: []` includes no CDRs. Framework accepts `false`, `true` or source-position selectors. A fixed residue can belong to the paratope, while a mutable residue can lie outside it. Template visibility is a third independent choice.

For `mol1-constraint`, `antigen.hotspot` supplies epitope SITE guidance toward the union of designed antibody chains. Contact evaluation uses the declared paratope. See [Framework-Aware Antibody Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Framework-Aware-Antibody-Design).

## Sample several scaffolds

Inside a VHH task, use:

```yaml
antibody:
  scaffold:
    - 7eow
    - scaffold: bindcraft2_vhh
      design:
        VHH: {framework: "35/37"}
      paratope:
        VHH: {framework: "26/34"}
  chains: {VHH: B}
  design:
    VHH:
      cdrs: [CDR1, CDR2, CDR3]
      lengths: {CDR1: official, CDR2: official, CDR3: official}
```

Each initial request draws one entry uniformly using its seed; `sample_num` is the total across the list. Sources must be distinct, share compatible roles and use compatible output chain IDs. Each selected source provides its own layout and official ranges.

A wrapper item may override `scaffold`, `design`, `paratope`, `template`. Mappings merge; lists replace. Descendants preserve the selected source and actual CDR lengths. Native reference CSV metadata can recover an original scaffold list; a CIF-only partial reference needs a concrete scaffold.

## Supply a custom scaffold

The task points to a native scaffold YAML:

```yaml
# Inside antibody.
scaffold:
  path: ./my_scaffolds/vhh.yaml
  roles: {VHH: B}
  numbering: label_seq_id
chains: {VHH: B}
```

`roles` maps one VHH, or both VH/VL, to exact CIF label chains. The scaffold YAML's own `path` resolves its real CIF relative to that YAML. Task paths resolve from the invocation directory; annotation paths resolve from `annotation.csv`. Preserve real identities, coordinates and polymer-sequence metadata in the CIF.

The separate scaffold file accepts these fields:

| Scaffold field | Structure and effect |
| --- | --- |
| `path` | Local source CIF, relative to this scaffold YAML. |
| `include` | List of `{chain: {id, res_index}}` selecting one VHH or paired VH/VL domains. Omitted `res_index` selects the available source positions. |
| `design` | One `{chain: {id, res_index}}` per included chain, with exactly three comma-separated CDR windows. |
| `structure_groups` | List of `{group: {id, visibility, res_index}}`; positive visibility exposes framework template geometry, zero hides it. CDR geometry stays hidden. |
| `exclude` | List of `{chain: {id, res_index}}` removing source positions inside the CDR windows for official length planning. |
| `design_insertions` | List of `{insertion: {id, res_index, num_residues}}`; the integer anchor lies within a CDR and its positive count or `min..max` range adds to that window's remaining length. |
| `reset_res_index` | List of `{chain: {id}}`, covering every included variable-domain chain. |

Scaffold source selectors use positive integers and comma-separated `..` ranges. The three windows define operational edit regions. Task framework selectors use `/` and `-`. Start from the complete [bindcraft2_vhh scaffold](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/resources/antibody/scaffolds/bindcraft2/bindcraft2_vhh.yaml) and read its [provenance and license](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/resources/antibody/scaffolds/bindcraft2/README.md).

`partial` accepts the [native reference fields](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Partial), including actual `cdr_lengths` when needed. See [antibody.yaml](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/configs/examples/antibody.yaml) for complete tasks.
