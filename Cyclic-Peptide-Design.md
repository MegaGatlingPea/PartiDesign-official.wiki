# Head-to-Tail Cyclic Peptide Design

Explore a 13-residue head-to-tail macrocycle at the MDM2 p53-binding cleft. The receptor interface is illustrated by [1YCR](https://www.rcsb.org/structure/1YCR).

Closing the peptide creates a topology that must accommodate the binding pose and both terminal atoms. This recipe generates the sequence and ring conformation together.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Task

The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclic/task.yaml) generates peptide `P` beside the [83-residue MDM2 crop](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclic/inputs/pep_bind_prot.pdb), whose chain `A` uses local numbering 1–83. It specifies:

```yaml
cyclic_offset: true
condition:
  bond:
    - atom1: {chain: P, resid: 1, atom: N}
      atom2: {chain: P, resid: -1, atom: C}
      order: single
postprocess: true
score: true
```

These are fields inside `mdm2-cyclic`. `cyclic_offset` chooses cyclic positional encoding. The explicit `bond` creates the terminal C–N chemical connection. Here `-1` resolves to residue 13, so the ring closes between P1:N and P13:C. Keep this endpoint form when comparing lengths.

OpenMM is enabled to refine the complete covalent product. PartiScore records the receptor–peptide interface score. The peptide has no fixed sequence or secondary-structure label.

## Run

From `assets/cases/mdm2-cyclic` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-cyclic \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-cyclic \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The supplied [pipeline workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclic/workflow.yaml) has one refolding round and one final prediction per shortlisted sequence. Pipeline generation sets task postprocessing and scoring to false. For inter-round OpenMM, increase `recycle` and enable `--relax true`; see [OpenMM Relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation).

Direct outputs are under `runs/design/mdm2-cyclic/`; pipeline records are under `runs/pipeline/mdm2-cyclic/`. Inspect the terminal bond in the CIF, its endpoint distance after relaxation, ring packing and receptor contacts. Compare conformations at a common receptor alignment and keep the closure visible in the detail view.

![Recorded PartiDesign structure for mdm2-cyclic](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-cyclic.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-cyclic.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-cyclic` | 2 | 2 | [sample1_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclic/results/recorded/mdm2-cyclic/sample1_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclic/results/recorded/mdm2-cyclic/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-cyclic -->
## Pipeline result: `mdm2-cyclic`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 1 | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/final/.work/state.json) | `esmfold2-standard` | 1 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclic/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 3 logical slots; most frequent criterion `pipeline_peptide_binder` (3 slots), with `binder_iptm` failing in 3 slots (example `binder_iptm=0.2399`; required `> 0.6`).

`final`: Metric filtering rejected 1 logical slot; most frequent criterion `af3_peptide` (1 slot), with `binder_iptm` failing in 1 slot (example `binder_iptm=0.7096`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-cyclic -->
