# partidesign score

Run PartiScore on existing molecular interfaces. Use this command for structure directories, including complexes prepared outside generation. For scoring integrated with generation, set task `score: true`; for refolding plus scoring, use `validate --score`.

```bash
partidesign download partiscore
partidesign check --model partiscore
partidesign score inference/first_run/protein_fixture --show-config
partidesign score inference/first_run/protein_fixture
```

The standalone scorer needs the PartiScore checkpoint. It prepares structures, evaluates available interfaces and writes a `score.csv` beside the input structures.

## Inputs and options

Supply one or more directories. Each directory contains CIF files or PDB files directly beneath it; use one format per directory. Select the directory containing the structures you intend to score because discovery is nonrecursive.

| Option | Use and default |
| --- | --- |
| `INPUT_DIR ...` | One or more structure directories. |
| `--model-dir PATH` | Model root. |
| `--ckpt FILE` | PartiScore checkpoint; default `ckpts/partiscore.ckpt` under the model root. |
| `--device DEVICE` | Device selection; default `auto`, with CPU supported. |
| `--batch-size N` | Scorer inference batch; default 32. |
| `--num-workers N` | Structure-preparation workers; default 16. |
| `--config FILE` | Closed score configuration overlay. |
| Repeatable `--override KEY=VALUE` | Individual score settings. |
| `--overwrite true\|false` | Replace an existing score table; default false. |
| `--show-config` | Resolve and print configuration without scoring. |

For a CPU-only scoring job:

```bash
partidesign score inference/first_run/protein_fixture --device cpu
```

Choose worker count for available CPU capacity and host RAM. Structure preparation and model inference have separate controls: `--num-workers` changes preparation parallelism, while `--batch-size` changes concurrent scorer inputs. Start with a representative directory, then adjust the stage that limits completion time. Select visible GPUs with `CUDA_VISIBLE_DEVICES` when sharing a workstation.

## Results and repeated runs

`score.csv` records structure/interface entries, scores, status, errors and metadata. Read the status/error columns alongside numerical values, especially when the directory contains heterogeneous molecular assemblies. Keep a consistent scoring configuration when comparing candidates.

Standalone scoring retains the input structure filenames and leaves generation's `result.csv` in place. Generation-integrated scoring owns its own result updates, so follow that task's current result table when locating ranked structures.

An existing `score.csv` requires an explicit replacement request:

```bash
partidesign score inference/first_run/protein_fixture --overwrite true
```

Use this when intentionally recomputing scores after changing structures or scorer settings. Select a separate directory when preserving two scored versions is useful. Scoring provides an interface metric; acceptance criteria remain part of your validation or selection workflow.

[PartiScore command reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/score.md) · [Validation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Validate)
