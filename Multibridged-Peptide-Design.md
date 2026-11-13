# Multibridged Peptide Design

Design a 25-residue peptide for the human MDM2 p53-binding cleft, combining terminal closure, a disulfide, a saturated hydrocarbon bridge and a small-molecule tether. The receptor comes from [1YCR](https://www.rcsb.org/structure/1YCR).

This case shows how several explicit connections coexist in one covalent product. Each endpoint identity, atom name and bond order is authored in the [task YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-multibridge/task.yaml).

## Product topology

| Connection | Endpoints | Order |
| --- | --- | --- |
| Head-to-tail | P1:N–P25:C | Single |
| Disulfide | P2:SG–P6:SG | Single |
| Saturated hydrocarbon bridge | P10(NLE):CE–P14(NLE):CE | Single |
| WHL attachment 1 | P19(CYS):SG–W:CK | Single |
| WHL attachment 2 | P23(CYS):SG–W:CH | Single |

Chain `P` contains exactly 25 amino-acid residues. Auxiliary chain `W` supplies the WHL linker. P10/P14 are fixed as `[NLE]`; P2/P6/P19/P23 are cysteines. P8/P12/P15 retain F/W/L identity anchors, and the remaining permitted positions are generated. The NLE bridge uses saturated C–C chemistry. The [MK8 example](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Hydrocarbon-Stapled-Peptide-Design) uses a CE=CE double bond.

The [input receptor](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-multibridge/inputs/mdm2.pdb) retains author-numbered A25–109. Its hotspot selector is A54/A58/A61–62/A67/A72/A93/A96. This bundle preserves those original source numbers. No secondary-structure condition is supplied.

## Run

From `assets/cases/mdm2-multibridge` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-multibridge \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-multibridge \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

Direct generation enables OpenMM for the complete linked product and PartiScore for its interface. The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-multibridge/workflow.yaml) handles sequence/refolding stages separately; pipeline generation disables the task's scoring/postprocessing flags.

Inspect `runs/design/mdm2-multibridge/` and `runs/pipeline/mdm2-multibridge/`. Verify all five explicit links and their orders in the CIF, count the 25 peptide residues, and inspect each endpoint distance after relaxation. Use an overview plus focused panels so that every bridge can be traced to its two endpoints.

## Joint-product evaluation

The peptide and WHL linker are separate design roles in one covalent product. This workflow uses explicit joint-product criteria: `binder_iptm > 0.6`, receptor-backbone-aligned peptide RMSD ≤2.5 Å, peptide backbone RMSD ≤2.0 Å, and zero RFD4 ligand clashes. Final evaluation raises the confidence threshold to 0.8. `binder_iptm` conservatively aggregates the P–MDM2 and W–MDM2 pairs. Each criterion is listed in `workflow.yaml`.

The named-CCD runtime in [Installation](Installation-and-Models) retains WHL CK/CH atom names through refolding and checks both SG attachments during condition transfer.

![MDM2 peptide with terminal closure, disulfide, NLE hydrocarbon bridge and two WHL attachments](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-multibridge.png)

The overview and four detail panels use `sample2_score_rank1.cif` after OpenMM. The five highlighted links are present in the CIF and in Mol*'s covalent graph. [Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-multibridge.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `mdm2-multibridge` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-multibridge/results/recorded/mdm2-multibridge/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-multibridge/results/recorded/mdm2-multibridge/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-multibridge -->
## Pipeline result: `mdm2-multibridge`

`pipeline-covalent-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-multibridge/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-multibridge/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-covalent-release/mdm2-multibridge/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `joint_peptide_screen` (4 slots), with `binder_iptm` failing in 4 slots (example `binder_iptm=0.2955`; required `> 0.6`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-multibridge -->
