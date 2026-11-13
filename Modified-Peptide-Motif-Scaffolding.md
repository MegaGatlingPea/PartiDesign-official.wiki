# Modified Peptide Motif Scaffolding

Build a new peptide around the geometry of two stapled MK8 residues at the MDM2 p53-binding surface. The biological interface is described in [1YCR](https://www.rcsb.org/structure/1YCR).

This recipe starts from an actual generated and relaxed [MK8-stapled peptide](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Hydrocarbon-Stapled-Peptide-Design). Both modified residue identities and their available atomic coordinates become the motif; the surrounding peptide is generated again.

## Task

The [source CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/modified-peptide-motif/inputs/sample2_score_rank1.cif) contains receptor `A` and peptide `P`. The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/modified-peptide-motif/task.yaml) generates a 15-residue chain around P4 and P8:

```yaml
condition:
  contig:
    P:
      token: 3/P4/3/P8/7
      polymer_atom: null
  bond:
    - atom1: {chain: P, resid: 4, atom: CE}
      atom2: {chain: P, resid: 8, atom: CE}
      order: double
```

The generated gaps have lengths 3, 3 and 7. The two copied residues contribute one position each, placing MK8 at output positions 4 and 8. `polymer_atom: null` selects all available source atoms. The explicit CE=CE bond keeps the staple topology in the new product. MDM2 remains context.

For another complete modified residue, use its source chain/residue selector and complete CCD chemistry. An atom list can retain a smaller functional group. Check every selected atom in the actual source file. Bracket notation such as `[MK8]` supplies an identity for de novo generation; the contig here supplies a coordinate motif.

## Run

From `assets/cases/modified-peptide-motif` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task modified-peptide-motif \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task modified-peptide-motif \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/modified-peptide-motif/workflow.yaml) uses one sequence/refolding round and one final prediction per selected candidate. The task enables OpenMM and PartiScore for direct generation. Pipeline stage processing follows its own settings; see [OpenMM Relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/OpenMM-Relaxation).

Inspect `runs/design/modified-peptide-motif/` and `runs/pipeline/modified-peptide-motif/`. Align the source and output motif atoms, show the retained staple as sticks, and compare the generated flanks and receptor contacts. Preserve the original source alongside the results so that motif agreement can be recalculated.

![Recorded PartiDesign structure for modified-peptide-motif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/modified-peptide-motif.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/modified-peptide-motif.provenance.json).

## Measure the retained motif

The representative CIF maps **MK8 P4/P8 → output P4/P8**. A least-squares rigid fit of the 18 declared heavy-atom pairs gives **0.205 Å RMSD**. Both modified residues contribute all nine available heavy atoms. The retained CE=CE link measures 1.359 Å in the generated product.

[Atom-by-atom mapping and measurements](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/motifs.json) include both input/output hashes and the fitted and original-frame RMSDs. From the cloned Wiki root, reproduce all three examples with:

```bash
python assets/tools/measure_motifs.py --wiki-root .
```

The helper uses NumPy, PyYAML and Biotite from the scientific environment.

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `modified-peptide-motif` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/modified-peptide-motif/results/recorded/modified-peptide-motif/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/modified-peptide-motif/results/recorded/modified-peptide-motif/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT modified-peptide-motif -->
## Pipeline result: `modified-peptide-motif`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/modified-peptide-motif/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/modified-peptide-motif/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/modified-peptide-motif/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_motif` (4 slots), with `motif_rmsd_reference` failing in 4 slots (example `motif_rmsd_reference=1.5321`; required `<= 1.5`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT modified-peptide-motif -->
