# partidesign relax

Apply whole-system OpenMM relaxation to structures in an existing generation run. Use the matching task YAML so the runtime can recover retained context, declared chemistry and postprocessing policy.

```bash
partidesign relax tasks.yaml --task binder --out inference/binder_run --plan
CUDA_VISIBLE_DEVICES=0 partidesign relax tasks.yaml \
  --task binder --out inference/binder_run --platform CUDA
```

The selected task needs `postprocess: true` and `override: true` (the default override policy). Enable these in the task before invoking relaxation. Tasks with postprocessing disabled are skipped. Each selected output task must retain `result.csv` and its referenced structure files.

## When to include relaxation

Enable generation postprocessing for docking, ligand generation and tasks with extensive explicit topology. For docking, also enable `score: true` to evaluate the molecular interface. OpenMM optimizes coordinates using the declared molecular graph, including supported modified components and links; inspect the resulting bond and interface geometry in the output CIF.

For lactam or isopeptide tasks whose polymer-token geometry is difficult, the [bond guide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Bonds) describes atomizing standard residues with bracketed component IDs such as `[GLU]`. Preserve the intended product topology and leaving-atom declarations in the task used for relaxation.

## Options and scheduling

| Option | Use and default |
| --- | --- |
| `TASK_FILE.yaml` | Original matching task specification. |
| Repeatable `--task NAME` | Select tasks; omitted selects all. |
| `--out PATH` | Required existing run root. |
| `--model-dir PATH`, `--config FILE` | Model/resource root and runtime overlay. |
| Repeatable `--override KEY=VALUE` | Individual runtime settings. |
| `--limit N` | Positive maximum selected samples per task. |
| `--platform CUDA\|CPU` | CUDA is the default; CPU runs sequentially. |
| `--charge-method gasteiger\|am1bcc` | Ligand charge route; default Gasteiger. |
| `--plan` | Count selected existing samples. |
| `--rerun` | Reprocess completed relaxations and replace refined files. |

Standalone CUDA relaxation reserves **one CPU and 0.125 GPU per sample**. Its maximum in-flight work is `min(floor(Ray CPUs), floor(8 × Ray GPUs))`, further bounded by selected samples. Six Ray CPUs, one GPU and ten samples allow six concurrent jobs. Concurrent chemistry preparation and OpenMM systems must fit host/GPU memory. Assign visible devices before launching.

CPU mode runs sequentially:

```bash
partidesign relax tasks.yaml --task binder --out inference/binder_run \
  --platform CPU --limit 1
```

Relaxation loads chemistry and OpenMM resources while leaving generation weights unloaded. Gasteiger avoids the quantum charge calculation required by the slower AM1-BCC route. Choose the charge policy deliberately and keep it consistent across a comparison. The [relax reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/relax.md) documents chemistry support and required tools.

Pipeline generation disables task postprocessing/scoring. Pipeline `--relax true` operates between rounds, so `--recycle 1` has no inter-round relaxation. Its `openmm.worker_cpus/worker_gpus` settings control that pool independently. Final CIFs can be scored with `partidesign score FINAL_SUCCESS_DIR`; [OpenMM relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation) explains the result-layout requirements for offline recovery.

## Follow the updated result table

A successful relaxation publishes the selected refined structure and updates `result.csv`. A sample-level failure preserves its base structure and records the error. If task scoring is enabled, scoring can update ranking and filenames; locate structures using the current result table.

Repeat the same command to finish pending work. Add `--rerun` for a deliberate recalculation of completed samples. Keep the original fixed-SMILES context declarations with the run, since custom chemistry recovery uses that authoring information.

[Postprocessing policies](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Policies) · [Physical postfiltering](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Postfilter)
