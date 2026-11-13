# Hydrocarbon-Stapled Peptide Design

Explore a hydrocarbon-constrained peptide at the MDM2 p53-binding cleft, whose structural reference is [1YCR](https://www.rcsb.org/structure/1YCR).

This 15-residue case places two modified residues four positions apart. The model generates the remaining sequence and the receptor-bound conformation around the authored staple.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Task

The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-mk8/task.yaml) fixes `[MK8]` at P4 and P8 and connects their terminal CE atoms:

```yaml
condition:
  sequence:
    P:
      - {resid: 4, residue: '[MK8]'}
      - {resid: 8, residue: '[MK8]'}
  secondary_structure:
    coarse: {P: alpha}
  bond:
    - atom1: {chain: P, resid: 4, atom: CE}
      atom2: {chain: P, resid: 8, atom: CE}
      order: double
postprocess: true
score: true
```

MK8 supplies the modified residue chemistry through the CCD definition. The CE=CE double bond defines this staple. The [multibridge example](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Multibridged-Peptide-Design) joins two `[NLE]` residues with a saturated CE–CE single bond.

The coarse alpha condition guides ordinary polymer tokens and skips modified carrier tokens. Explicit per-token or pair SS selections must exclude those carriers. The [MDM2 crop](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-mk8/inputs/pep_bind_prot.pdb) uses local chain-A numbering 1–83, including the task's hotspot selector.

## Run

From `assets/cases/mdm2-mk8` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-mk8 \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-mk8 \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [one-round workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-mk8/workflow.yaml) evaluates sequence proposals and one final prediction per shortlisted candidate. Direct `design` performs the requested OpenMM and PartiScore steps. Pipeline stage processing is configured separately; see [Relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation).

Inspect `runs/design/mdm2-mk8/` and `runs/pipeline/mdm2-mk8/`. Show both MK8 residues and their CE=CE connection as sticks, then inspect the local geometry alongside peptide packing and receptor contacts. Keep the bond order and modified residue identities in the saved CIF when reusing a candidate as a motif.

![Recorded PartiDesign structure for mdm2-mk8](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-mk8.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-mk8.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-mk8` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-mk8/results/recorded/mdm2-mk8/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-mk8/results/recorded/mdm2-mk8/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-mk8 -->
## Pipeline result: `mdm2-mk8`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 4 | 4 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-mk8/final/success/final_c0000001.cif).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-mk8 -->
