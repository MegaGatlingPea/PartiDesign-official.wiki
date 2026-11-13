# Numbering, Selectors, Crops and Hotspots

Use source selectors to choose retained context and interface sites, and final design positions to address generated residues.

## Choose the correct numbering system

| Field | Numbering |
|---|---|
| `crop`, `hotspot`, copied contig spans | Source structure identifiers |
| Sparse `sequence`, design bond endpoints, SS ranges | Final design positions, starting at 1 |
| Context bond endpoints | Positive source residue identifiers |
| Antibody framework and paratope selectors | Source `label_seq_id` within the selected role |

> [!IMPORTANT]
> **Resolve the input numbering**
>
> CIF source selectors use `label_asym_id` and `label_seq_id`. PDB selectors use the file’s chain, residue number, and insertion code. Final design selectors that support negative positions count backward, with `-1` selecting the last residue.

<details>
<summary><strong>Source selector examples</strong></summary>

| Selector | Selection |
|---|---|
| `A` | Chain A |
| `A33` | Residue 33 of A |
| `A95-97` | Inclusive residue range |
| `A10A` | Residue 10 with insertion code A |
| `[RNA1]9-16` | Range on a multi-character chain |
| `A33/A95-97` | Union of both selections |

</details>

## Retain a context region

This task fragment assumes source chains A and W, with the listed A residues present:

```yaml
crop:
  include: [A40-80]
  proximity:
    - {anchor: A54/A61-62, radius: 12.0}
  exclude: [W]
hotspot: A54/A61-62
```

`include` selects the starting set. Omitting it starts from the whole source. Each `proximity` entry adds residues whose heavy atoms lie within `radius` ångströms of its source anchor. `exclude` removes residues afterward.

Provided include/exclude lists must be nonempty and contain unique selector strings. A proximity list must be nonempty; each entry requires an anchor and a finite positive radius. Omit unused crop keys.

For a pocket-centered crop, define a suitable starting selection before adding the neighborhood. Use source atoms as proximity anchors; a newly generated chain has no source coordinates for that query.

The crop preserves required design source residues, hotspots, context bond endpoints, and connected chemistry. Selecting an exclusion that conflicts with these requirements produces an error. Keep the required region or revise the task’s chemistry before rerunning the check.

> [!TIP]
> **Start a new docking chain**
>
> For a new peptide docked against source chain A, select `crop: {include: [A]}` and use a new design chain such as P. Reusing an existing source design chain retains its required source residues and their covalently connected partners. The fixed linear peptide uses a new P chain in the [PDZ docking example](Peptide-Docking).

## Mark the intended interface

`hotspot` adds interface guidance to the retained context. Choose residues on the accessible target region that the designed molecule should approach. Their source coordinates and identities remain governed by context handling; the hotspot marks their intended interface role.

When translating a literature residue number, first map it to the actual input file. Cropping, cleaning, and deposited label numbering can change the address used by a task. Keep a short source-to-task mapping with each application example.

Check selectors with the chosen task:

```bash
partidesign check my_tasks.yaml --task my_task
```

Continue with [Sequence Identity](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Sequence) or [Atomic Motifs](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Motifs).
