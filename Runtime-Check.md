# partidesign check

Check task inputs, model routing, requested chemistry resources and the active installation before allocating a full run.

```bash
partidesign check
partidesign check configs/examples/protein.yaml --task protein_fixture
partidesign check --model esmfold2-fast
```

The overview reports CPU/GPU usage, memory, model-disk space and installed assets. A task check follows the selected tasks and their scoring/refinement requirements. A model check inspects explicit resource targets. Task checks and `--model`/`--all` are separate modes.

## Choose the depth of the check

| Mode | Work performed |
| --- | --- |
| Ordinary check | Configuration, source files, routing, environment and assets |
| `--load` | The above plus strict CPU model loading; allow sufficient host RAM |
| `--smoke` | CPU loading followed by bounded real jobs and output readback |

GPU-backend smoke jobs require CUDA. PartiScore supports a CPU smoke check:

```bash
partidesign download partiscore
partidesign check --model partiscore --smoke --out checks/partiscore
```

Smoke outputs normally use a temporary directory. `--out` retains them and is accepted with `--smoke`. With `--load` or `--smoke` and no model selector, the selected model is `partidesign`.

## Options

| Option | Use |
| --- | --- |
| `TASK_FILE.yaml`, `--task NAME` | Check all tasks or repeat the selector for a subset. |
| `--model NAME`, `--all` | Select model-resource checks; `--model` is repeatable. |
| `--model-dir PATH` | Select the model root. |
| `--ckpt FILE`, `--route true\|false`, `--route-ckpt MEMBER` | Match generation checkpoint routing. |
| `--config FILE`, `--override KEY=VALUE` | Match the intended runtime configuration. |
| `--execution-backend auto\|native\|bioir` | Check the requested generation execution path. |
| `--load`, `--smoke`, `--out PATH` | Select execution depth and retained smoke output. |
| Shared `--msa*` controls | Check the intended AF3/Mol-1/Boltz-2 search resources. |

`--compile` and `--compile-strategy` belong to generation. To match a task check to native eager execution, use `--override model.compile.enabled=false`. Automatic backend choice remains pending during CPU checks and resolves when generation starts on the assigned GPU.

For prediction installations using query-only input:

```bash
partidesign check --model mol1-constraint --msa off
partidesign check --model boltz2 --msa off
```

Context-MSA flags require an explicit supported model selector. ColabFold protein templates use HHsearch; `--msa-source af3` checks the local database/search route. Ordinary checks read installations without submitting online searches.

Read `FAIL` entries, repair the specific input or dependency, then repeat the check. For a missing CIF after generation, inspect `result.csv` error/status fields and `logs/design.log`. Select a fresh generation output directory for a retry.

[Check reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/check.md) · [MSA settings](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-MSA)
