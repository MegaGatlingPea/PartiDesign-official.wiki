# partidesign msa

Prepare fixed-context MSA and templates before a pipeline job. Identical queries with matching search profiles share one cache entry across tasks, rounds and prediction methods.

```bash
partidesign msa configs/examples/pipeline_tasks.yaml \
  --task protdbench_insulin_receptor --source colabfold --plan
partidesign msa configs/examples/pipeline_tasks.yaml \
  --task protdbench_insulin_receptor --source colabfold
```

`--plan` previews exact queries and cache reuse. Actual preparation loads search tools and uses network/CPU resources; prediction models and local GPU reservations are unnecessary. Pipeline also prepares required shared evidence automatically before GPU work.

## Search only the intended context

Designed chains remain query-only. Ligands are excluded from searches. Standard protein/nucleic-acid pipelines use ColabFold protein-context MSA for ESMFold2-standard final evaluation, with templates off. Antibody final evaluation uses Mol-1-constraint with antigen MSA and templates off. Fast iteration stays query-only.

| Source | Search scope |
| --- | --- |
| `colabfold` | Fixed protein contexts; template preparation for template-enabled consumers |
| `af3` | Local protein searches; fixed RNA searches for AF3/AF3-LA/Mol-1 consumers |

ESMFold2-standard and Boltz-2 consume protein-context searches. DNA remains query-only. Templates have a default maximum release date of `2021-09-30` for supported consumers. Generation coordinates, motifs and partial references remain generation conditions; prediction templates come from the selected search policy.

## Options and search resources

| Options | Purpose |
| --- | --- |
| `TASK.yaml` or annotated directory; repeatable `--task` | Select tasks/context crops. |
| `--config FILE`, `--model-dir PATH` | Match pipeline workflow and shared model root. |
| `--msa auto\|cache-only\|off` | Reuse/search missing entries, require cached entries, or use query-only input. |
| `--source` / `--msa-source colabfold\|af3` | Select the search source. |
| `--msa-cache-dir`, `--msa-profile` | Select cache location or a recorded profile. |
| `--msa-server-url` | Select a compatible ColabFold endpoint. |
| `--msa-database-dir`, `--msa-binaries-dir` | Select local databases and search tools. |
| `--msa-workers`, `--msa-cpus` | Bound local search concurrency and CPU budget. |
| `--jackhmmer-cpus`, `--nhmmer-cpus`, `--msa-timeout` | Bound individual search threads and timeout. |
| `--msa-templates true\|false`, `--msa-template-date DATE` | Control protein-template preparation. |
| `--plan`, `--refresh` | Preview or publish a fresh generation. |

The shared `--msa-refresh` spelling is also accepted. ColabFold public-service requests run serially; `--msa-workers` controls local AF3 searches.

## Preserve the shared cache

The default location is `<model_dir>/.cache/af3_msa/`. Entries match the exact query, source, endpoint, search parameters and template-date policy. A template-enabled entry can supply an MSA-only request. Template-enabled requests require template-capable evidence.

Concurrent duplicate requests share a producer. Refresh publishes a new generation while keeping existing generations. Pipeline pins its selected generations, and `--resume` restores those references. Retain the cache when moving or resuming a run. The run's `msa.csv` records chain, profile, generation, depth and template count.

An MSA cache-only miss requires preparation of the matching profile. A completed search with no usable hits becomes reusable query-only evidence. Search failures remain explicit errors, so repair the reported service, tool or database before retrying.

[MSA and template reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/msa.md)
