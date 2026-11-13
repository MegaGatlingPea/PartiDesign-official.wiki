# Small-Molecule-Bridged Peptide Design

Design a chemically tethered peptide for the MDM2 p53-binding cleft. The receptor reference is [1YCR](https://www.rcsb.org/structure/1YCR).

The case generates a 15-residue peptide and places a fixed small-molecule linker between two cysteines. Explicit cross-chain bonds let the peptide and linker form a single covalent product.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Task

The [complete task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-whl/task.yaml) declares `P: peptide` and `W: ligand`. A joint length row supplies the 15 peptide residues; the CCD definition supplies WHL's atom count and chemistry.

```yaml
condition:
  sequence:
    P:
      - {resid: 4, residue: C}
      - {resid: 11, residue: C}
  ligand:
    W: {mode: ccd, ccd: WHL}
  bond:
    - atom1: {chain: P, resid: 4, atom: SG}
      atom2: {chain: W, atom: CK}
      order: single
    - atom1: {chain: P, resid: 11, atom: SG}
      atom2: {chain: W, atom: CH}
      order: single
postprocess: true
score: true
```

WHL contributes an auxiliary 14-heavy-atom linker. P4 and P11 contribute the cysteine sulfur endpoints. The complete product graph is passed to OpenMM, and PartiScore evaluates the receptor interface. The [MDM2 input](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-whl/inputs/pep_bind_prot.pdb) uses local chain-A numbering 1–83.

## Run

From `assets/cases/mdm2-whl` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-whl \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-whl \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-whl/workflow.yaml) uses one refolding round and one final prediction per shortlisted sequence. Direct generation runs OpenMM through `postprocess: true`. Pipeline generation sets task scoring/postprocessing to false; configure [pipeline relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation) separately for additional rounds.

Inspect `runs/design/mdm2-whl/` and `runs/pipeline/mdm2-whl/`. Show both SG–linker bonds in the molecular detail view and measure their endpoints. When changing linker chemistry, use its actual CCD atom names and update both attachment bonds. For a three-cysteine bicyclic layout, the native peptide examples also provide an SEZ linker with three explicit attachments.

## Joint-product evaluation

The peptide and WHL linker are separate design roles in one covalent product. This workflow uses explicit joint-product criteria: `binder_iptm > 0.6`, receptor-backbone-aligned peptide RMSD ≤2.5 Å, peptide backbone RMSD ≤2.0 Å, and zero RFD4 ligand clashes. Final evaluation raises the confidence threshold to 0.8. `binder_iptm` conservatively aggregates the P–MDM2 and W–MDM2 pairs. Each criterion is listed in `workflow.yaml`.

The named-CCD runtime in [Installation](Installation-and-Models) retains WHL CK/CH atom names through refolding and checks both SG attachments during condition transfer.

![Recorded PartiDesign structure for mdm2-whl](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-whl.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-whl.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-whl` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-whl/results/recorded/mdm2-whl/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-whl/results/recorded/mdm2-whl/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-whl -->
## Pipeline result: `mdm2-whl`

`pipeline-covalent-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 1 | 1 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/final/.work/state.json) | `esmfold2-standard` | 1 | 0 | 1 | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-whl/final/success/final_c0000001.cif).

`round_1`: Metric filtering rejected 3 logical slots; most frequent criterion `joint_peptide_screen` (3 slots), with `rfd4_target_backbone_aligned_binder_rmsd` failing in 3 slots (example `rfd4_target_backbone_aligned_binder_rmsd=3.559`; required `<= 2.5`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-whl -->
