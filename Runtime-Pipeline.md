# partidesign pipeline

Run generation, sequence redesign, refolding, selection and partial diffusion as one workflow. The task YAML specifies the molecules and conditions; the pipeline workflow controls how candidates are explored and evaluated.

Pipeline generation disables task `score`, `postprocess`, search and reward. It uses the workflow's sequence, prediction and selection stages. `--relax true` enables OpenMM between iteration rounds; `--recycle 1` has no inter-round OpenMM. Direct [design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Design) applies task-level generation scoring and postprocessing.

```bash
partidesign pipeline configs/examples/pipeline_tasks.yaml \
  --task protdbench_insulin_receptor --preset protein \
  --run-name insr_pipeline --plan
CUDA_VISIBLE_DEVICES=0 partidesign pipeline configs/examples/pipeline_tasks.yaml \
  --task protdbench_insulin_receptor --preset protein \
  --run-name insr_pipeline
```

`--plan` previews tasks, capabilities and effective budgets. `--show-config` prints the full internal configuration. An optimization directory containing `annotation.csv` starts from existing complete complexes; use the [directory authoring guide](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/pipeline.md#optimize-existing-structures) to preserve each seed's conditions.

## Choose a workflow and budget

`--preset auto` resolves antibody, ligand, protein or nucleic-acid workflows from the task. Select `ppi` explicitly for eligible standard protein/peptide binders with protein context.

Polymer defaults are three rounds: first-round current sequence plus one MPNN proposal; later rounds current sequence plus four MPNN proposals per parent. ESMFold2-fast refolds iteration proposals. Selected parents produce four partial children at fraction 0.625 and are retained. The final round proceeds directly to final evaluation.

| Preset | Default final evaluation |
| --- | --- |
| `protein`, `nuc` | Five ESMFold2-standard samples per candidate |
| `antibody` | Five Mol-1-constraint samples per candidate |
| `ppi` | AF2 models 1 and 2, each with a matched complex/monomer pair; both pairs pass |
| `ligand` | One Boltz-2 sample and native affinity; one round, original sequence only |

The historical final pool removes duplicate design sequences and keeps up to 200 candidates. Each final method selects its native representative before applying criteria. Explicit multi-method final validation accepts the union of method passes.

| Options | Scope |
| --- | --- |
| `--task`, `--preset`, `--config` | Task selection and workflow YAML. |
| `--recycle` | Total rounds, including the first validation round. |
| `--first-mpnn-count`, `--num-clusters` | First-round proposal count and sequence clusters; defaults 1 and 200 for polymers. |
| `--mpnn-count`, `--max-pass`, `--max-pass-ratio` | Later-round proposals and survivor caps; default count 4, cap 200. |
| `--method`, repeatable `--criteria` | Iteration predictor and criteria. |
| Repeatable `--final-criteria`, `--presets` | Final criteria and custom preset definitions. |
| `--relax true\|false` | Inter-round OpenMM; default false. |
| `--partial-fraction`, `--partial-replicas` | Transition and directory-initialization partial settings; defaults 0.625 and 4. |
| `--model-dir`, `--ckpt`, `--route`, `--route-ckpt` | Generation assets/routing. |
| `--batch-size`, `--num-workers`, `--execution-backend`, `--compile`, `--compile-strategy` | Generation execution controls. |
| `--out`, `--run-name`, `--seed`, repeatable `--override` | Output, workflow seed and native-generation overrides. |
| `--worker-gpus`, `--worker-cpus` | Global refolding reservations. |
| Shared `--msa*` options | Context searches; see [MSA](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-MSA). |
| `--from-run`, `--resume`, `--keep-cache` | Existing generation, matching-run recovery and prediction-cache retention. |
| `--plan`, `--show-config` | Preview work or inspect full configuration. |

Selection caps reduce downstream survivors after their prediction work. Inspect proposal counts as well as retained counts when estimating cost.

## Allocate each pool separately

The pipeline uses independent MPNN, partial-diffusion and refolding pools in one Ray runtime. MPNN workers reserve **one CPU and 0.0625 GPU** each, bounded by parent count and CPU capacity. Partial workers reserve **one GPU and `generation.num_workers + 1` CPUs** each. Partial generation retains `generation.batch_size`: one parent with 20 replicas and batch 16 executes batches of 16 and 4.

Ray's CPU count is `min(os.cpu_count(), ceil(largest stage CPU demand))`. Verify it against the job's CPU allocation when process affinity is narrower than the host count. Each active pool is bounded by registered CPU/GPU capacity and pending work.

Refolding reservations follow the method defaults. Stage-specific settings belong under `iteration.refold.validation.worker_gpus/worker_cpus` and `final.validation.worker_gpus/worker_cpus`; round/task overrides can refine them. Global CLI worker flags override these settings across refolding stages. MPNN and partial allocations retain their independent rules.

Inter-round OpenMM uses `openmm.worker_cpus` and `openmm.worker_gpus`, defaulting to one CPU and 0.125 GPU. These workflow settings are separate from prediction-worker flags and standalone relaxation's fixed per-sample reservations.

Method groups execute sequentially, with parallel resident workers inside the active group. Each phase closes its pool and model cache before the next phase, so later phases pay model-loading costs again. Ensure concurrent copies fit VRAM together.

## Recover and reuse

Repeat the exact task/workflow command with `--resume` to finish an interrupted run. Effective settings, including the selected task set, must match. For a new workflow starting from generation results, add `--from-run inference/GENERATION_RUN` and choose a new output name.

Completed pipelines remove raw prediction/request caches by default while retaining published structures, metrics and snapshots. Add `--keep-cache` for later confidence-based recomputation or prediction reuse. Shared MSA caches are retained separately. `final/` contains evaluation records and published `success/` representatives; keep the directory together for downstream postfiltering.

Score published final CIFs separately:

```bash
partidesign score inference/insr_pipeline/protdbench_insulin_receptor/final/success \
  --device cpu
```

The directory must contain published CIFs. Standalone [OpenMM recovery](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation) uses ordinary generation result directories with matching task/chemistry metadata. For accepted standard protein/peptide final complexes, [postfilter](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Postfilter) supplies the supported physical-filter stage.

[Pipeline reference and workflow fields](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/pipeline.md)

## Fixed-identity docking

When every designed identity is fixed, retain GT and set MPNN count to zero in both iteration and round 1:

```yaml
iteration:
  sequence: {include_gt: true, mpnn: {count: 0}}
rounds:
  1:
    sequence: {mpnn: {count: 0}}
```

This evaluates the fixed molecule directly and saves the sequence-proposal work. The downloadable peptide, RNA and protein docking workflows use this setting.


## Partition task submissions

Submit ordinary and antibody task files separately. Within direct generation, keep partial-reference requests in their own invocation. A task batch can still contain several compatible tasks, lengths and sample budgets. Use separate output roots for those submissions, then reuse each run with `--from-run`.
