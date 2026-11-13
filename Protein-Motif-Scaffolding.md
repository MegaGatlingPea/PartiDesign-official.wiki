# Protein Motif Scaffolding

Build a protein around p53 residues 19–27, `FSDLWKLLP`. This segment contains the Phe19, Trp23 and Leu26 anchors observed in the [MDM2–p53 complex](https://www.rcsb.org/structure/1YCR). The case preserves the source motif while generating flanking protein sequence and structure.

## Task

The [source](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-motif/inputs/prot_monomer_motif_aa.pdb) contains only the nine-residue motif in chain `B`. The [complete task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-motif/task.yaml) uses:

```yaml
condition:
  contig:
    B:
      token: 10-40/B19-27/10-40
      polymer_atom:
        B19: [CA, C, O]
```

This fragment belongs inside `protein-motif`, whose design role is `{B: protein}`. Each flank contributes 10–40 generated residues. The nine source residues give a total length of 29–89. Their identities stay fixed. B19 contributes its selected CA/C/O geometry; B20–27 contribute all available source atoms because they are absent from the narrowing map.

For a controlled size comparison, set exact flank lengths. To preserve only side-chain functional groups, list their source atom names per residue. To retain all available motif geometry, omit `polymer_atom`. Source residue numbers identify the input motif; output positions follow the assembled contig.

## Run

Enter `assets/cases/protein-motif` in the cloned Wiki and set `MODEL_DIR`:

```bash
partidesign design task.yaml --task protein-motif \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task protein-motif \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-motif/workflow.yaml) performs one sequence/refolding round and one final prediction per selected sequence. It retains the authored motif conditions through redesign.

Inspect `runs/design/protein-motif/` and `runs/pipeline/protein-motif/`. Align the source motif and generated scaffold using the selected atoms, inspect motif agreement after refolding, and check whether the functional side chains remain exposed. Add MDM2 as retained context in a separate binder task when the design objective includes receptor placement.

![Recorded PartiDesign structure for protein-motif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-motif.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/protein-motif.provenance.json).

## Measure the retained motif

The representative CIF maps **p53 B19–27 → output B41–49**. A least-squares rigid fit of the 71 declared heavy-atom pairs gives **0.069 Å RMSD**. B19 uses CA/C/O; B20–27 use all available source heavy atoms.

[Atom-by-atom mapping and measurements](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/motifs.json) include both input/output hashes and the fitted and original-frame RMSDs. From the cloned Wiki root, reproduce all three examples with:

```bash
python assets/tools/measure_motifs.py --wiki-root .
```

The helper uses NumPy, PyYAML and Biotite from the scientific environment.

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `protein-motif` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-motif/results/recorded/protein-motif/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/protein-motif/results/recorded/protein-motif/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT protein-motif -->
## Pipeline result: `protein-motif`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 4 | 4 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/protein-motif/final/success/final_c0000001.cif).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT protein-motif -->
