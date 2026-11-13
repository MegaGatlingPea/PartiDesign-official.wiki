# Disulfide-Constrained Peptide Design

Design a disulfide-constrained 15-residue peptide at the MDM2 p53-binding surface, using the interface described in [1YCR](https://www.rcsb.org/structure/1YCR).

The two cysteines define a loop while the intervening sequence and binding conformation are generated. This is useful for comparing a side-chain constraint with the [linear](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Linear-Peptide-Design) and [head-to-tail](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Cyclic-Peptide-Design) formats.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Task

The [complete task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-disulfide/task.yaml) uses peptide chain `P`, length 15, with:

```yaml
condition:
  sequence:
    P:
      - {resid: 2, residue: C}
      - {resid: -2, residue: C}
  bond:
    - atom1: {chain: P, resid: 2, atom: SG}
      atom2: {chain: P, resid: -2, atom: SG}
      order: single
postprocess: true
score: true
```

The second cysteine is P14 because `-2` counts from the chain end. Both endpoint identities are fixed, and the SG–SG bond declares the disulfide. Other peptide identities remain designable. OpenMM refines the linked product, and PartiScore evaluates its interface.

The [MDM2 input](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-disulfide/inputs/pep_bind_prot.pdb) is chain `A`, locally numbered 1–83. Hotspots A29/A33/A36–37/A42/A47/A68/A71 use this crop's numbering. Moving a cysteine requires updating both the sequence condition and bond endpoint. If a specific hairpin is desired, add compatible sheet and inter-strand conditions through the [SS syntax](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Secondary-Structure).

## Run

From `assets/cases/mdm2-disulfide` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-disulfide \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-disulfide \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-disulfide/workflow.yaml) supplies one refolding round and one final sample. Pipeline generation disables task scoring and postprocessing; `--relax true` applies between rounds when additional rounds are configured.

Inspect the direct CIFs and `result.csv` under `runs/design/mdm2-disulfide/`, then the pipeline records under `runs/pipeline/mdm2-disulfide/`. Check the declared SG–SG connection, relaxed distance, loop shape and receptor contacts together.

![Recorded PartiDesign structure for mdm2-disulfide](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-disulfide.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-disulfide.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-disulfide` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-disulfide/results/recorded/mdm2-disulfide/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-disulfide/results/recorded/mdm2-disulfide/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

## Add three disulfides and terminal closure

For a more constrained MDM2-binding scaffold, the companion `mdm2-cyclotide` task generates 34 residues with three disulfides and a head-to-tail bond. This provides a larger loop framework for presenting a receptor-binding surface. Its six cysteine identities are fixed; the remaining sequence is generated against the same MDM2 construct.

| Connection | Endpoints |
| --- | --- |
| Head-to-tail amide | P1:N–P34:C |
| Disulfide 1 | P4:SG–P26:SG |
| Disulfide 2 | P13:SG–P30:SG |
| Disulfide 3 | P20:SG–P32:SG |

All four bonds use `order: single`. The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclotide/task.yaml) enables `cyclic_offset`, PartiScore and OpenMM; its [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclotide/workflow.yaml) supplies the refolding stages.

From the cloned Wiki root:

```bash
cd assets/cases/mdm2-cyclotide
partidesign design task.yaml --task mdm2-cyclotide --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task mdm2-cyclotide --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

Both recorded candidates completed OpenMM. Download the [representative CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclotide/results/recorded/mdm2-cyclotide/sample1_score_rank1.cif) and [native table](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-cyclotide/results/recorded/mdm2-cyclotide/result.csv). Inspect each declared pair separately and trace the backbone around the terminal closure.

![MDM2 peptide with three disulfides and terminal closure](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-cyclotide.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-cyclotide.provenance.json).

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-cyclotide -->
## Pipeline result: `mdm2-cyclotide`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 2 | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/final/.work/state.json) | `esmfold2-standard` | 2 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-cyclotide/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_peptide_binder` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.5084`; required `> 0.6`).

`final`: Metric filtering rejected 2 logical slots; most frequent criterion `af3_peptide` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.6806`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-cyclotide -->

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-disulfide -->
## Pipeline result: `mdm2-disulfide`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 3 | 3 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/final/.work/state.json) | `esmfold2-standard` | 3 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-disulfide/final/predictions/proposal000001__sample0.cif).

`round_1`: Metric filtering rejected 1 logical slot; most frequent criterion `pipeline_peptide_binder` (1 slot), with `binder_iptm` failing in 1 slot (example `binder_iptm=0.3956`; required `> 0.6`).

`final`: Metric filtering rejected 3 logical slots; most frequent criterion `af3_peptide` (3 slots), with `binder_iptm` failing in 3 slots (example `binder_iptm=0.6569`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-disulfide -->
