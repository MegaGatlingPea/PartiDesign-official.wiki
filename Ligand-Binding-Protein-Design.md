# Ligand-Binding Protein Design

Construct a 180-residue protein around a CoA-derived metabolite and a sparse set of pocket atoms. This case asks how a new scaffold can support a specified chemical environment. The supplied ligand uses a 53-heavy-atom, two-phosphorus graph derived from [BCA, 4-hydroxybenzoyl coenzyme A](https://www.rcsb.org/ligand/BCA). Its 3′-phosphate group (P3D with O7A/O8A/O9A) is absent from the prepared input; the remaining 56 bonds match the parent CCD graph.

## Task

The [input CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/coa-pocket/inputs/prot_bind_ligand.cif) contains ligand chain `L` and six source residues in protein chain `A`. The [task](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/coa-pocket/task.yaml) assembles a complete protein through this contig:

```yaml
condition:
  contig:
    A:
      token: 63-63/A64/21-21/A86/3-3/A90/23-23/A114/22-22/A137/7-7/A145/35-35
      motif_min_length: 180
      motif_max_length: 180
      polymer_atom:
        A64: [O, C]
        A86: [CB, CA, N, C]
        A90: [CE1, ND1, NE2, CG, CD2]
        A114: [N, CA]
        A137: [NE1, CD1, CE2, CG, CD2, CZ2]
        A145: [OD2, CG, CB, OD1]
```

The six known residue identities and selected atom coordinates define the local environment. Generated gaps connect them into a 180-residue chain. The prepared CoA analogue remains fixed context. Keep complete source coordinates and exact atom names when replacing a pocket motif; recompute the contig length after changing any gap or copied segment.

## Run

From `assets/cases/coa-pocket` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task coa-pocket \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task coa-pocket \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/coa-pocket/workflow.yaml) uses one MPNN/refolding round and a single final prediction per shortlisted sequence. Results are grouped under `coa-pocket/` in each output root.

Inspect motif agreement, ligand accessibility, protein packing and steric contacts around the six retained residues. Display the full scaffold with a separate pocket close-up so that each retained group and BCA remain visible. For a design with only a fixed small-molecule target, use a protein design chain plus a trusted `condition.ligand` SMILES; see [Ligand Chemistry](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Ligands).

![Recorded PartiDesign structure for coa-pocket](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/coa-pocket.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/coa-pocket.provenance.json).

The effective motif checks apply together: `pipeline_af3_ame` requires `motif_rmsd_reference <= 2.25` Å, and `pipeline_motif` requires `<= 1.5` Å. A candidate must satisfy both. Inspect the [resolved rules](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/.work/resolved_config.yaml) alongside the per-candidate decisions below.

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `coa-pocket` | 2 | 0 | [sample1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/coa-pocket/results/recorded/coa-pocket/sample1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/coa-pocket/results/recorded/coa-pocket/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs with validation or a pipeline, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.

<!-- BEGIN NATIVE PIPELINE RESULT coa-pocket -->
## Pipeline result: `coa-pocket`

`pipeline-ordinary-release` was interrupted; the linked task stages below completed in that interrupted batch.

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/coa-pocket/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 0 | 0 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/coa-pocket/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-release/coa-pocket/round_1/selection.csv).

`round_1`: Metric filtering rejected 4 logical slots; most frequent criterion `pipeline_af3_ame` (4 slots), with `motif_rmsd_reference` failing in 4 slots (example `motif_rmsd_reference=6.4822`; required `<= 2.25`).

The completed iteration selected 0 candidates; no final prediction was requested.

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT coa-pocket -->
