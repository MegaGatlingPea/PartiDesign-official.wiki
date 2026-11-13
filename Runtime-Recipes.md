# Performance and resource recipes

Choose resources for the workload and the time you care about. **First-result latency** includes loading, compilation/capture and one completed batch. **Throughput** measures sustained completed candidates per unit time. Keep task lengths, sample counts, replicas, rounds, sequence proposals, prediction samples and MSA/template policy fixed while comparing execution settings.

## Start with current defaults

| Stage | Starting point |
| --- | --- |
| Native generation | Batch 16, four loaders per rank; `pin_memory: false` |
| AF2 prediction | 0.25 GPU, one CPU per worker |
| AF3/AF3-LA prediction | 0.5 GPU, one CPU per worker |
| ESMFold2/Mol-1/Boltz-2 prediction | One GPU, one CPU per worker |
| Pipeline MPNN | 0.0625 GPU, one CPU per worker |
| Pipeline partial | One GPU, loaders + one CPU per worker |
| Standalone CUDA OpenMM | 0.125 GPU, one CPU per sample |
| Standalone PartiScore | Batch 32, sixteen preparation workers |

Resident copies and their inputs must fit memory together. Inspect free VRAM and host RAM before increasing concurrency. Pipeline generation disables task scoring, postprocessing and search/reward; workflow stages control that work.

## Calculate resident workers

For pipeline/screen prediction, let `C` be registered Ray CPUs, `G` visible whole GPUs, `c/g` per-worker CPU/GPU reservations, and `J` pending jobs. Capacity is `min(J, floor(C/c), G × floor(1/g))`.

| Example | Capacity |
| --- | --- |
| Pipeline/screen: C=8, G=1, J=12, c=3, g=0.25 | `min(12,2,4) = 2` workers |
| Pipeline MPNN: C=4, G=1, J=12 | `min(12,4,16) = 4` workers |
| Standalone validate: G=1, J=12, c=3, g=0.25 | Four workers; 12 requested CPUs before MSA |
| Standalone validate: G=1, J=12, c=3, g=0.5 | Two workers; six requested CPUs before MSA |
| Standalone CUDA relax: C=6, G=1, J=10 | `min(10,6,8) = 6` in flight |

Screen registers affinity-visible CPUs. Pipeline registers `min(os.cpu_count(), ceil(largest stage CPU demand))`; check this against scheduler allocation. Standalone GPU validation selects workers from GPUs/jobs, then requests CPUs and applicable MSA resources. Choose a reservation whose calculated demand fits the allocation.

These calculations give scheduling capacity. Measure memory and completion time on representative inputs before reducing GPU reservations.

## Read a real plan against its outcome

The [insulin-receptor case](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Protein-Binder-Design) uses two 80-residue starting designs, one iteration round, one MPNN proposal per parent and one final prediction. From its downloaded case directory:

```bash
partidesign pipeline task.yaml --task insr-binder --config workflow.yaml \
  --model-dir "$MODEL_DIR" --seed 20261113 --batch-size 8 --num-workers 4 \
  --worker-gpus 1 --msa off --out runs/pipeline --plan
```

The showcase machine reported **RTX 4080 SUPER, 32 GiB VRAM**. The saved plan gives `2 × (GT1 + MPNN1) × 1 conformer = 4` iteration predictions. Its actual summary records:

| Stage | Parents | Proposals | Predictions | Passing | Selected |
| --- | --- | --- | --- | --- | --- |
| Round 1, ESMFold2-fast | 2 | 4 | 4 | 1 | 1 |
| Final, ESMFold2-standard | 1 | 1 | 1 | 0 | 0 |

The run completed with zero final passes. One-round execution performed zero inter-round OpenMM or partial-diffusion jobs. Survivor caps apply after proposal evaluation; count proposed predictions when budgeting time.

## Measured example costs

The recorded machine used one RTX 4080 SUPER and BF16 generation. GNU `time -v` measured each complete command, including model startup, generation, requested OpenMM and PartiScore work.

| Workload | Generated structures | FM batch | Wall time | Max process RSS |
| --- | ---: | ---: | ---: | ---: |
| 19 ordinary tasks; 28 OpenMM refinements | 38 | 8 | 2 min 34.08 s | 4.55 GiB |
| GLP1R VHH and PD-L1 Fv | 4 | 4 | 44.82 s | 3.63 GiB |
| Five additional tasks; eight OpenMM refinements | 10 | 8 | 1 min 34.13 s | 4.43 GiB |
| Eleven ordinary tasks and length plans | 38 | 8 | 2 min 25.39 s | 4.39 GiB |
| Three antibody tasks | 7 | 4 | 1 min 4.90 s | 3.63 GiB |

RSS is GNU time's recorded maximum resident host-memory size. The token-dependent GPU-memory measurements below use their stated compiled-generation scope. [Original commands and timing fields](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/generation-groups.json) link these readings to the recorded generation groups.

### Measured pipeline costs

The fixed-identity batch below reused ten generated parents with `--from-run`, MPNN count 0, one iteration and one final sample per selected candidate. It ran PDZ peptide docking, LARP1 RNA docking and three KRAS ligand tasks. Final Boltz-2 evaluation enabled native affinity prediction with five samples and 200 steps.

| Workload | Evaluation slots | Uncached requests | Cache hits | Wall time | Sampled peak GPU memory | Final retained |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| Five fixed-identity tasks | 15 | 10 | 5 | 12 min 1.89 s | 13.97 GiB | 5 |
| 21 tasks with sequence redesign | 144 | 137 | 7 | 53 min 42.34 s | 15.64 GiB | 38 |

The 21-task batch reused 50 parents. Polymer rounds added one MPNN proposal per parent; ligand rounds retained GT only. It evaluated 92 iteration slots and 52 final slots. The final retained count combines each task's configured criteria. [Tail command and timing](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/driver.log) · [GPU samples](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/driver.gpu-memory.json) · [Stage summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

Wall time is the complete GNU `time -v` command, including model startup and all stages. GPU memory is whole-device usage sampled once per second; the batch ran alone with one GPU per refolding worker. Counts follow the [native request/slot definitions](Reading-Results#follow-filtering-and-selection). The native summaries retain each task's criteria.

Candidates sharing molecular conditions can use one task with `sample_num` and length options, sharing that stage's resident prediction workers. Separate task stages reload their model pools. For independent task sets on several GPUs, assign disjoint `CUDA_VISIBLE_DEVICES` groups and output roots as shown in [Task allocation](Runtime-Overview#select-work-before-assigning-hardware).

[Command and timing log](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/driver.log) · [GPU samples](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/driver.gpu-memory.json) · [Stage summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-curated-five-release/summary.csv).

## Choose a generation path and memory budget

Below 100 expanded candidates, automatic execution selects usable BioIR or native eager. From 100 it selects native dynamic compilation. Compare first-result latency and full-run time separately, keeping the same candidate budget. BioIR needs its compatible CUDA 13 environment; inspect actual graph/compile logs.

The [historical memory reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/.agents/skills/partidesign-milkyfrog/references/partidesign-memory.md) measured B16 protein/flex generation, 1:1 context/design, 400 steps, BF16 and compiled Inductor, excluding startup:

| Total tokens | Allocated GiB | Reserved GiB |
| --- | --- | --- |
| 100 | 2.58 | 3.44 |
| 200 | 3.76 | 7.12 |
| 300 | 6.08 | 12.44 |
| 400 | 9.51 | 22.20 |
| 500 | 13.91 | 33.90 |

Other batch sizes there are estimates. Trial changed modalities, atomization, partial diffusion, shapes and backends with memory headroom. Record cold startup, first result, total time, peak memory and completed/failed counts. Reduce batches for memory pressure; add loaders when preparation limits GPU use.

Reuse shared MSA caches, matching resumes and completed validation requests. Use refilter/recompute for analysis changes, and pipeline `--keep-cache` when later metrics need raw confidence evidence.

[Allocation overview](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Overview) · [Runtime resources](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/.agents/skills/partidesign-milkyfrog/references/resources.md)
