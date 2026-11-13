# Search and ranking

Ranking orders candidates within a defined pool. Choose the score, coordinate source and acceptance criteria together so the selected structures reflect the task you intend to solve.

## Generate and rank replicas

Search and reward are disabled by default. Enable Best-of-N with a reward:

```bash
partidesign design configs/examples/protein.yaml \
  --task protein_fixture --run-name ranked_run \
  --override search=best_of_n --override reward=clash \
  --override search.best_of_n.replicas=4 --show-config
```

Remove `--show-config` to generate. The example has five base requests and four replicas, giving 20 candidate simulations. Successful replicas are retained with their reward ordering. Batch size changes execution packing; replicas change the exploration budget.

The supported selection scope is `task_length_plan`. Reward ranks (`global_rank`) are assigned within each task/joint-length group, descending by reward with candidate order breaking ties. Preserve sample identity and length-plan context when comparing ranks.

| Reward | Use |
| --- | --- |
| `clash` | Favor smaller continuous van der Waals overlaps within the design and against context; zero is best. |
| `partiscore` | Rank eligible molecular interfaces using learned distance likelihood and contact count. |
| Predictor-backed rewards | Rank compatible refolds using the configured ESMFold2, AF2 or AF3/AF3-LA confidence/scoring policy. |

Predictor rewards add sequence preparation, prediction and possibly learned scoring costs. Inspect `reward_structure_source`, sequence-source fields and reward metadata to identify the actual evaluated structure. Use the [native configuration files](https://github.com/MegaGatlingPea/PartiDesign-official/tree/main/configs/reward) for each reward's supported controls.

## Keep the ranking stages identifiable

| Stage | Ordering and selection |
| --- | --- |
| Direct-design reward | Best-of-N reward within task/length groups |
| Final generation PartiScore | Task-wide descending `final_partiscore`; `score_rank` follows the retained structure |
| Pipeline iteration | Design-chain pLDDT, followed by configured deduplication, sequence clustering and parent/family/task caps |
| Pipeline final | Native representative selection, then final criteria and method acceptance |
| Sequence/ligand screen | Native representative per candidate/method, then the task's candidate-ranking metric |

Task `score: true` requests final PartiScore separately from the search reward. Fresh score-enabled generation can publish `_score_rankN` filenames, retaining the earlier reward/sample identity. Equal final scores follow sample identity, reward rank and filename; missing scores keep blank ranks.

Docking tasks should use `score: true` and `postprocess: true`; extensive topology and ligand generation should use postprocessing. Pipeline generation applies its own stage policy and disables these task-level generation flags. Score published final structures with:

```bash
partidesign score inference/pipeline_run/binder/final/success --device cpu
```

Validation criteria determine passing records. Standalone repeated criteria form a union; pipeline criteria normally apply together to the same prediction. Final multi-method pipelines retain method-specific winners and accept the union of method passes. Inspect `selection.csv`, final prediction records and `filter_results.csv` alongside numerical ranks.

[PartiScore](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/PartiScore) · [Pipeline controls](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline)
