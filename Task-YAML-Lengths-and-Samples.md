# Lengths and Sample Budgets

Use `design_length` to define size plans and `sample_num` to request samples for each plan.

## One chain, several lengths

This complete task requests six proteins: two samples at each of three lengths.

```yaml
protein_lengths:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length:
    P: [80, 100, 120]
```

An aligned inclusive grid gives the same plans:

```yaml
# Replace design_length in the task above.
design_length:
  P: {min: 80, max: 120, step: 20}
```

All counts and the step are positive integers. A grid requires all three keys. The interval must align with the step: `(max - min)` must divide evenly by `step`. Length lists and joint rows must be unique.

## Several polymer chains

Use explicit `joint` rows for combined sizes. This complete task requests four joint designs:

```yaml
protein_rna_joint:
  sample_num: 2
  design_chains: [{P: protein}, {R: rna}]
  design_length:
    joint:
      - {P: 80, R: 24}
      - {P: 100, R: 30}
```

Each row names every polymer design chain in declaration order. These two rows represent two selected combinations. Ligands with defined chemistry obtain their count from their molecular graph and stay outside the `joint` row. Multiple ligand-only chains also need conditions that determine each count.

## Let molecular information determine size

Omit `design_length` when all chain sizes are already determined by complete sequences, source backbone conditions, contigs, fixed ligand graphs, or a partial reference. Independent size facts must agree. A sparse sequence fixes selected identities and leaves the overall length to another source.

For a free ligand, size counts heavy atoms. Use an explicit count list or grid. `L: from_distribution` samples the size for one free ligand chain from an input pocket. This route requires an input structure and exactly one design chain: a ligand whose size remains unresolved. Fixed chemistry and ligand backbone conditions supply their own count.

## Count work before launch

| Task setting | Basic requests |
|---|---:|
| `sample_num: 5`, one length | 5 |
| `sample_num: 2`, three lengths | 6 |
| `sample_num: 2`, two joint rows | 4 |
| Partial reference with `sample_num: 4` | 4 children of one reference |

Best-of-N multiplies candidate generation after the task and length are resolved. Pipeline sequence proposals, prediction samples, rounds, and partial children add their own work. `--batch-size` controls how many requests execute together; the task budget remains the same.

Use `design --show-config`, task `check`, or pipeline `--plan` to inspect the selected request. See [Runtime](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Overview) for resource planning.
