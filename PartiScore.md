# Interface scoring with PartiScore

PartiScore evaluates molecular interfaces with a mixture-density network. Higher finite scores rank first. Read the scored coordinate source, contact-pair count and status alongside the value.

## Choose where scoring runs

> [!IMPORTANT]
> **Score the refined docking poses**
>
> Enable `score: true` and `postprocess: true` in the docking Task YAML. Direct generation can then score the retained refined complexes. Complex topology and ligand generation also benefit from postprocessing.

For existing structure directories:

```bash
partidesign download partiscore
partidesign score inference/binder_run/binder --show-config
partidesign score inference/binder_run/binder --device cpu
```

Inputs contain direct-child CIF or PDB files, with one format per directory. Standalone scoring writes `score.csv`, retaining structure names and generation tables. To replace an existing scoring report deliberately:

```bash
partidesign score inference/binder_run/binder --device cpu --overwrite true
```

Pipeline generation disables task-level scoring. Score published final CIFs separately:

```bash
partidesign score inference/pipeline_run/binder/final/success --device cpu
```

For an explicit multi-method final, use `method_passed` in its result table when choosing the comparison cohort. The success directory can also retain other methods' representatives for an accepted candidate.

## Interpret the columns

The implemented aggregate is `score = mean_log_density + ln(pair_count)` over eligible contacting token pairs. Contact selection uses a 5 Å minimum heavy-atom distance cutoff. The score combines learned distance likelihood with contact count; compare similarly defined interfaces and preserve the scoring configuration.

| Column | Meaning |
| --- | --- |
| `score` | Aggregate used for descending ordering |
| `mean_log_density` | Mean predicted log density of eligible contact distances |
| `density_sum` | Sum of contact-pair densities |
| `pair_count` | Number of contributing pairs |
| `partner_a`, `partner_b` | Interface partner identities |
| `status`, `error` | Successful, contact-free, inapplicable or failed calculation |
| `checkpoint`, `weights` | Model and selected parameter branch |

> [!TIP]
> **Check contacts and status alongside the score**
>
> `ok` has a finite score. `no_contact` has zero contributing pairs and an empty score. `no_interface` identifies an assembly without an eligible interface. `error` carries the reported failure.

`weights: raw` selects stored model parameters; `ema` selects an available EMA payload. Coordinate provenance is separate: generation records `design`, `fold` or `refined` in its source fields. In the [lactam example](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Lactam-and-Isopeptide-Design), all ten refined structures have scoring status `ok`; bracketed sample 1 has source `refined`, 40 pairs and score 1.791393 with raw weights.

Fresh score-enabled generation publishes task-wide `final_partiscore` and `score_rank`, using the actual retained structure. Equal scores follow sample identity, reward rank and filename. Unscored rows retain blank ranks. Antibody ordering uses its antigen-interface component, with internal antibody interfaces recorded separately.

Use `validate --score` to add scoring to original structures and successful refolds while retaining explicit validation criteria. See [Runtime Score](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Score) for batch, preparation-worker and checkpoint options.

[Scoring reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/score.md)
