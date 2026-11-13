# partidesign design

Generate candidates from a task YAML containing the design chains, retained context, lengths and molecular conditions. Use `design` for direct generation; use [pipeline](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline) for iterative sequence/structure refinement.

```bash
partidesign design configs/examples/protein.yaml \
  --task protein_fixture --run-name first_run --show-config
partidesign check configs/examples/protein.yaml --task protein_fixture
CUDA_VISIBLE_DEVICES=0 partidesign design configs/examples/protein.yaml \
  --task protein_fixture --run-name first_run
```

The bundled task requests five length-40 samples. `--show-config` resolves settings without loading weights or probing GPU execution. Task input paths resolve from the invocation directory.

## Options

| Options | Use and defaults |
| --- | --- |
| Repeatable `--task NAME` | Select tasks; omitted selects all. Separate antibody and ordinary tasks. |
| `--model-dir PATH`, `--ckpt FILE` | Model root and compatible combined checkpoint/bundle. |
| `--route true\|false`, `--route-ckpt MEMBER` | Routing defaults to true; `null` selects automatically. Members: `omni`, `prot`, `pep`, `nuc`, `ligand`, `antibody`. |
| `--out PATH`, `--run-name NAME` | Default root `inference/<run-name>`; run-name defaults to `design`. `--out` directly selects the run root. |
| `--seed N` | Nonnegative global seed; default 2026. |
| `--batch-size N`, `--num-workers N` | Per-rank FM batch/loaders; defaults 16/4. |
| `--execution-backend auto\|native\|bioir` | Backend policy; default `auto`. |
| `--compile auto\|true\|false` | Native compilation policy; default `auto`. |
| `--compile-strategy auto\|dynamic\|bucket` | Native shape strategy. |
| `--config FILE`, repeatable `--override KEY=VALUE` | Runtime overlay and individual settings. |
| `--show-config` | Print resolved configuration. |

The task name is appended to the run root: `--out runs/demo --task protein_fixture` writes `runs/demo/protein_fixture/`. The `pep` member requires a version-2 six-member bundle. `--route false` selects a compatible single checkpoint. Dedicated flags take precedence over configuration; avoid setting the same field through a conflicting override.

Submit de novo tasks and partial-reference tasks in separate generation commands so each batch uses one sampling path.

## Automatic execution

Runtime counts all selected task/length requests, including Best-of-N replicas, once for the submission. Five requests with four replicas count as 20. Batch size leaves this count unchanged.

| Request | Resolved policy |
| --- | --- |
| Backend/compile `auto`, fewer than 100 candidates | Usable BioIR; otherwise native eager |
| Backend/compile `auto`, at least 100 | Native dynamic compilation |
| Backend `native`, compile `auto` | Eager below 100; dynamic compilation from 100 |
| Backend `auto`, explicit compile true/false | Native compiled/eager respectively |
| Backend `bioir` | BioIR with native compilation disabled |

Explicit `dynamic` or `bucket` enables native compilation unless `--compile false` is supplied. `--compile-strategy auto` resets the automatic policy and requires compile `auto`. Explicit BioIR accepts compile `auto`/`false` and strategy `auto`.

Native compilation uses Inductor for the FM denoiser; the VAE stays eager. Dynamic shapes are the default. Bucket compilation pads to the smallest fitting configured token bucket. Choose buckets covering the largest actual input; extra padding consumes memory. See the [execution reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/design.md#execution-and-compilation) for defaults and custom buckets.

BioIR uses the repository's CUDA 13 environment and one compatible kernel provider. CUDA Graph defaults are `cuda_graph: true`, `max_graphs: 4`, `max_tokens: 512`; longer or graph-ineligible inputs use eager BioIR kernels. Distinct shapes can require separate captures. Inspect actual backend, graph and fallback logs when comparing startup time. `resolved_config.yaml` records `model.execution_policy`, including the resolved backend, reason and candidate count.

## Resources and results

Choose batches for total context/design tokens and atoms. Modified residues can expand into atom tokens. Increase loader workers only when preparation limits GPU use and CPU/RAM capacity remains available. Partial generation uses a task's `partial` reference with this same command and retains these resource controls.

Outputs include task CIFs, `result.csv`, a resolved configuration and logs. Failed samples retain error information. Each selected task output directory must be new or empty; choose a fresh run name for another generation. For docking, ligand generation and elaborate topology, enable task postprocessing; docking also benefits from `score: true`.

[Generation reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/design.md) · [Resource recipes](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Recipes)
