# Nucleic Acid Motif Scaffolding

Embed a known RNA segment in newly generated flanking sequence. This example starts from the 15-nucleotide dyskeratosis congenita P2b hairpin variant of human telomerase RNA in [1Q75](https://www.rcsb.org/structure/1Q75), a structure associated with altered hairpin/pseudoknot balance.

## Retain a seven-residue motif

The task copies source residues A5–11 and adds six generated residues on each side:

```yaml
rna-motif:
  input: inputs/rna_backbone_motif.pdb
  sample_num: 2
  design_chains: [{A: rna}]
  condition:
    contig:
      A:
        token: "6/A5-11/6"
        motif_min_length: 19
        motif_max_length: 19
        polymer_atom: null
  postprocess: false
  score: false
```

The seven copied residues keep their known identities and all available valid source atoms as coordinate conditions. The complete product has 19 nucleotides. Generated flanks explore how this local RNA geometry can sit within a larger scaffold.

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/task.yaml), [workflow.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/workflow.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/run.sh), [source](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/inputs/rna_backbone_motif.pdb).

## Run

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/rna-motif
partidesign design task.yaml --task rna-motif --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --task rna-motif --config workflow.yaml --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
```

The workflow uses one round, MPNN count 1 and one final sample per selected candidate. `--msa off` is the demo setting. Pipeline generation disables task score/postprocess; this one-round workflow has zero between-round relaxation stages.

## Adapt and compare

Change the generated flank lengths and update the total bounds together. Use a `polymer_atom` mapping to condition selected atoms of a copied residue when a smaller motif is desired. Keep source selectors tied to this PDB's A-chain numbering.

Read `runs/design/rna-motif/result.csv` and compare the selected motif atoms with their source coordinates in the common frame. Examine backbone continuity where generated residues meet the motif. Pipeline summaries are in `runs/pipeline/summary.csv`, with shortlisted candidates evaluated under `runs/pipeline/rna-motif/final/`. For identity redesign around the full source backbone, use [Backbone Redesign](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Nucleic-Acid-Backbone-Redesign).

![Recorded PartiDesign structure for rna-motif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-motif.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/rna-motif.provenance.json).

## Measure the retained motif

The representative CIF maps **RNA A5–11 → output A7–13**. A least-squares rigid fit of the 148 declared heavy-atom pairs gives **0.266 Å RMSD**. All available valid source heavy atoms from the seven copied residues enter the fit.

[Atom-by-atom mapping and measurements](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/measurements/motifs.json) include both input/output hashes and the fitted and original-frame RMSDs. From the cloned Wiki root, reproduce all three examples with:

```bash
python assets/tools/measure_motifs.py --wiki-root .
```

The helper uses NumPy, PyYAML and Biotite from the scientific environment.

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `rna-motif` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/results/recorded/rna-motif/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/rna-motif/results/recorded/rna-motif/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT rna-motif -->
## Pipeline result: `rna-motif`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/round_1/.work/state.json) | `esmfold2-fast` | 3 | 1 | 4 | 3 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/final/.work/state.json) | `esmfold2-standard` | 3 | 0 | 3 | 3 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/rna-motif/final/success/final_c0000001.cif).

`round_1`: Selection excluded 1 logical slot; most frequent reason `sequence_duplicate` (1 slot).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT rna-motif -->
