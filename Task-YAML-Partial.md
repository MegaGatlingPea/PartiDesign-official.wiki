# Partial Reference Tasks

Use a complete candidate CIF as the starting geometry for additional sampling under the task's existing design permissions.

## Restart from one candidate

This complete task refines the geometry of a fixed peptide sequence against its current complex:

```yaml
peptide_partial:
  sample_num: 4
  design_chains: [{P: peptide}]
  condition:
    sequence: {P: YKKTEV}
  partial:
    reference: ./candidates/peptide_0.cif
    fraction: 0.625
  score: true
  postprocess: true
```

The reference must contain the complete current complex, including design chain P and its context, with matching labels and fixed identities. Select a flex-context checkpoint. `sample_num: 4` requests four children of this one reference. Chain lengths come from the reference; generation continues from that actual layout.

The task supplies design permissions, known identities, motifs, context and bonds. The reference supplies current geometry, including coordinates at the task's existing condition sites. Free positions remain free. The original source structure continues to provide the independent motif-evaluation reference.

## All partial fields

| Field | Requirement and effect |
| --- | --- |
| `reference` | Required path to one actual complete candidate CIF. |
| `fraction` | Required finite value in `(0, 1]`, with `round(fraction * 400) >= 1`. |
| `result_csv` | Optional explicit native result CSV restoring saved locators and motif mappings. |
| `cdr_lengths` | Antibody-only actual counts, used when the reference layout is ambiguous. |

Paths resolve from the invocation directory. `fraction` specifies the retained fraction of the native sampling intervals. At `0.625`, sampling uses the last 250 intervals of the 400-interval grid, starting at index 150. Use structural comparisons to measure the resulting movement.

When `result_csv` is omitted, the loader uses the task and CIF directly. To recover native saved mappings, supply it explicitly:

```yaml
# Inside partial, alongside reference and fraction.
result_csv: ./candidates/result.csv
```

The supplied CSV must contain exactly one successful row resolving to the reference filename. Missing or invalid explicit metadata fails validation. For a CIF-only contig reference, specify exact source spans and resolve any ambiguous generated gaps in the task; saved native metadata can restore their original placement. Neither lengths nor gaps are drawn again.

## Antibody references

Keep the concrete scaffold, roles and fixed identities compatible with the reference. Actual CDR lengths are preserved. If layout recovery needs explicit lengths, include every CDR for each supplied role:

```yaml
# Inside partial in an antibody task.
cdr_lengths:
  VHH: {CDR1: 7, CDR2: 6, CDR3: 15}
```

Counts must be positive. Identity permissions and framework-template behavior still come from `antibody`.

Pipeline iteration settings such as `replicas` and `include_parent` belong in the workflow's partial operation. The task-level `partial` mapping accepts only the four fields above. See [Existing Complex Optimization](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Existing-Complex-Optimization), [Antibody Complex Optimization](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Antibody-Complex-Optimization), and the [partial reference contract](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/partial.md).
