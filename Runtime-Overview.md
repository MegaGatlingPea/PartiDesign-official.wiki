# Runtime overview and task allocation

Start with the input you have and the result you need. Keep the biological specification in the task YAML; choose execution resources separately.

| Your next step | Command | Input |
| --- | --- | --- |
| Prepare model assets | `download` | Model names |
| Inspect tasks and installations | `check` | Optional task YAML or model selectors |
| Prepare shared context searches | `msa` | Task YAML or annotated optimization directory |
| Generate structures | `design` | Task YAML |
| Generate, redesign and evaluate iteratively | `pipeline` | Task YAML or annotated optimization directory |
| Evaluate supplied sequences or SMILES | `screen` | Screen YAML and candidate CSV |
| Refold existing designs and apply criteria | `validate` | Saved run/task directories |
| Score existing molecular interfaces | `score` | Structure directories |
| Relax generated structures with OpenMM | `relax` | Matching task YAML and existing run |
| Apply physical filters to passing protein complexes | `postfilter` | Validation/pipeline success records |
| Assess backbone or chemical diversity | `cluster` | Validation success records or ligand screen outputs |

> [!TIP]
> **Give the agent a resource budget**
>
> Tell the official agent skill your GPU count, VRAM, CPU allocation and whether you want a quick first result or sustained throughput. Ask it to explain the task count, batch size and prediction-worker reservations in the proposed command. [Agent-assisted resource planning](Agent-Skill#plan-compute-and-review-results).

## Select work before assigning hardware

`design`, `pipeline`, `check`, `msa` and `screen` select named tasks with repeatable `--task NAME`. Omit it to select every task in the input. Keep antibody and ordinary generation tasks in separate submissions. Existing-result commands discover tasks from their input directories and support their own selectors.

<details>
<summary><strong>Run two independent experiments on separate GPUs</strong></summary>

Assign disjoint GPU sets and output roots.

```bash
CUDA_VISIBLE_DEVICES=0 partidesign design tasks.yaml \
  --task binder_a --run-name binder_a
CUDA_VISIBLE_DEVICES=1 partidesign design tasks.yaml \
  --task binder_b --run-name binder_b
```

Run these in separate terminals or scheduler jobs when concurrent execution is intended. A single native generation job uses its visible GPUs as distributed ranks. Memory must fit on each assigned device. Inspect free VRAM, CPU allocation and host RAM before sharing a machine.

</details>

## Match the control to the stage

Generation defaults to **batch 16 and four loader workers per rank**, with `pin_memory: false`. Four ranks therefore allow four independent batches and sixteen loader processes. Larger contexts, longer designs, atomized residues and ligand atoms increase memory demand.

> [!IMPORTANT]
> **Fit resident models in VRAM**
>
> Prediction commands use resident workers. `--worker-gpus` reserves scheduling capacity, and concurrent model copies must fit VRAM together. Defaults are 0.25 GPU for AF2, 0.5 for AF3/AF3-LA, and one for ESMFold2, Mol-1 and Boltz-2, with one CPU each.

CPU accounting depends on the command:

| Command | CPU budget used by the runtime |
| --- | --- |
| `screen` | Process CPU affinity, with `os.cpu_count()` as a fallback |
| `pipeline` | Ray CPUs capped by `os.cpu_count()` and the largest configured stage demand |
| Standalone GPU `validate` | Worker count from GPU reservations/pending jobs, then the requested worker CPUs plus applicable MSA resources |

Pipeline and screen bound workers by their registered Ray CPU/GPU capacities. Check those capacities against the scheduler allocation, especially for an affinity-limited pipeline process. Standalone validation needs enough CPUs for its computed worker count. Pipeline MPNN, partial and OpenMM pools have separate reservations; see [Pipeline](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline).

Keep sample counts, sequence proposals, prediction samples and iteration rounds fixed while tuning execution. These settings determine the amount of scientific exploration. Batch size and resident-worker reservations determine how that work is scheduled.

Model-root priority is `--model-dir`, then `PARTIDESIGN_MODEL_DIR`, then the detected checkout. Relative task inputs and outputs resolve from the invocation directory. Use stable working directories and preserve saved configurations when resuming workflows.

Continue with [resource recipes](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Recipes) or the [complete CLI reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/commands.md).
