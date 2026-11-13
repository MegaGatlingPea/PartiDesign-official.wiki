# partidesign validate

Refold saved designs and apply criteria. Supply run/task directories with `result.csv`, structures and task metadata.

```bash
partidesign validate inference/first_run --task protein_fixture \
  --method esmfold2-fast --source gt:1 --criteria af3_basic --plan
CUDA_VISIBLE_DEVICES=0 partidesign validate inference/first_run \
  --task protein_fixture --method esmfold2-fast \
  --source gt:1 --criteria af3_basic
```

Plans show inputs and sequence slots. `--limit N` selects up to N rows per task, including failures. Retain source inputs and task snapshots for chemistry recovery.

To require successfully relaxed inputs, save `postprocessed.yaml`:

```yaml
structure_stage: postprocessed
```

```bash
partidesign validate inference/binder_run --task binder \
  --method esmfold2-fast --source gt:1 --criteria af3_basic \
  --config postprocessed.yaml --plan
```

Remove `--plan` to evaluate the current result-row CIF. Require `postprocess_status: succeeded`, no postprocess-stage error, and a saved task enabling `postprocess`/`override`. Complete pending [OpenMM recovery](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Relax) first. Pipeline validation uses `base`.

## Choose methods and sequences

Methods: `esmfold2-fast`, `esmfold2-standard`, `af2_ig`, `af3`, `af3-la`, `mol1`, `mol1-constraint`, `boltz2`, `partiscore`, `vina_dock`. Default: ESMFold2-fast. Explicit method flags replace profile lists; repeat for independent evaluations. Vina runs alone.

`gt:1` uses generated identities. MPNN sources are `proteinmpnn:N`, `solublempnn:N`, `ligandmpnn:N`, `cyclicmpnn:N`, `nampnn:N`; `-fi` preserves interface identities. The original slot stays included. Defaults add one SolubleMPNN/NA-MPNN draw by polymer modality. Explicit `--source` lists replace profile lists.

Named criteria publish passes; metrics-only runs leave the success table empty. Multiple criteria form a union. `--presets FILE` supplies the complete catalog. AF2 handles eligible standard-residue binders; crosslinks need adapters preserving their bond types. See [chemistry support](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/validate.md#antibodies-cyclic-peptides-and-modified-chemistry).

## Options and resources

| Options | Purpose |
| --- | --- |
| Input paths; repeatable `--task`, `--method`, `--source`, `--criteria` | Select work and acceptance policies. |
| `--config`, `--presets`, `--model-dir` | Validation profile, criterion catalog and model assets. |
| `--worker-gpus`, `--worker-cpus` | Global per-worker reservations. |
| Shared `--msa*` flags | Fixed-context search and template policy. |
| `--limit`, `--plan` | Bound new selected rows or preview work. |
| `--score` | Add PartiScore to originals and successful refolds. |
| `--refilter`, `--recompute-metrics`, `--rerun-refold`, `--rerun` | Select an explicit recovery/recalculation operation. |

Methods run sequentially with parallel workers inside each. Defaults: one CPU; 0.25 GPU for AF2, 0.5 for AF3/AF3-LA, one for other GPU methods. Copies must fit VRAM. Standalone GPU validation selects `min(pending jobs, visible GPUs × floor(1 / worker_gpus))` workers, then requests their CPUs and applicable MSA resources. Check CPU demand against the allocation; larger CPU reservations increase the request.

## Reuse the right evidence

| Operation | Work performed |
| --- | --- |
| Repeat the command | Reuse complete matching predictions; finish missing work. |
| `--refilter` | Apply criteria to saved metrics. |
| `--recompute-metrics` | Recalculate metrics from retained structures/confidence evidence. |
| `--rerun-refold` | Predict again from saved sequence slots for ESMFold2-standard, AF3/AF3-LA, Mol-1 variants or Boltz-2. |
| `--rerun` | Regenerate selected sequence and prediction slots. |

Preserve `.state/` and `refolds/`; reports alone lack the saved plan. Refilter/recompute use that plan, so select the saved tasks explicitly. Plan/refilter/recompute are mutually exclusive; rerun/refold-rerun are mutually exclusive. Refilter/recompute exclude `--rerun` and `--score`. Refold-rerun and `--msa-refresh` exclude plan/refilter/recompute. Refreshing prediction evidence uses `--rerun-refold` to retain sequences or `--rerun` to regenerate them. Vina supports refilter and rerun; its eligible ligands require successful OpenMM results.

[Complete validation guide and maintenance rules](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/validate.md)
