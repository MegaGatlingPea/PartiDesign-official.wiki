# OpenMM relaxation

OpenMM relaxes coordinates using the declared molecular graph and supported force-field parameters. Include it for docking, ligand generation and designs with extensive explicit topology. Docking tasks should also enable PartiScore.

## Direct generation and offline recovery

> [!IMPORTANT]
> **Enable refinement in the task YAML**
>
> Set `postprocess: true` in the direct-design task. Keep `override: true` to publish successful refined coordinates at the selected output. Add `score: true` for final interface scoring.

> [!CAUTION]
> **Save a copy for before-and-after comparisons**
>
> Successful recovery replaces the selected structure and updates its row. Preserve a separate copy before relaxation when comparing coordinates. A failed sample retains the usable base structure and records its error.

To relax an existing generation run, use its matching task specification:

```bash
partidesign relax tasks.yaml --task lactam_bracket \
  --out inference/lactam_run --platform CPU --plan
partidesign relax tasks.yaml --task lactam_bracket \
  --out inference/lactam_run --platform CPU
```

The required layout is `<run>/<task>/result.csv` with regular task-local CIF files named by its `filename` column. The row must retain `postprocess_status` and design/chemistry metadata. The selected task needs `postprocess: true` and `override: true`; its original fixed-SMILES declarations recover custom molecular chemistry.

Completed samples are reused. Recalculate deliberately with:

```bash
partidesign relax tasks.yaml --task lactam_bracket \
  --out inference/lactam_run --platform CPU --rerun
```

Task scoring can repair missing refined scores and update managed rankings. Follow the current result table for filenames. Standalone `partidesign score STRUCTURE_DIR` provides a separate score report for any compatible direct-child structure directory.

## Pipeline scope

Pipeline generation explicitly disables task `score` and `postprocess`. Its `--relax true` option enables OpenMM **between iteration rounds**. A one-round run has no inter-round relaxation, and final predictions are published through their final-validation stage.

Use standalone scoring on `final/success/` for final PartiScore. OpenMM recovery expects the ordinary generation layout described above. For accepted standard protein/peptide complexes, [physical postfiltering](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Physical-Postfiltering) provides a separate supported PyRosetta relaxation and filtering stage.

## Inspect the actual connection

The [lactam example](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Lactam-and-Isopeptide-Design) generated five samples with `E` and five with atomized `[GLU]`, linking P1:N to P9:CD and omitting OE2. All ten completed OpenMM and refined PartiScore successfully. Median endpoint distances were:

| Residue representation | Before OpenMM | After OpenMM |
| --- | --- | --- |
| `E` | 7.130 Å | 1.544 Å |
| `[GLU]` | 2.602 Å | 1.487 Å |

[Full comparison artifacts](Lactam-and-Isopeptide-Design#recorded-atomization-comparison) include tasks, commands, CIFs, audit tables, logs and hashes.

Inspect bond presence, endpoint distance, local angles and the retained interface together. Bracketed standard residues give the model atom-level geometry freedom when polymer-token geometry is difficult.

The default ligand charge method is Gasteiger; `--charge-method am1bcc` selects the slower quantum charge route. CPU relaxation is sequential; CUDA uses visible GPUs through Ray. See [Runtime Relax](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Relax) for allocation and limits.
