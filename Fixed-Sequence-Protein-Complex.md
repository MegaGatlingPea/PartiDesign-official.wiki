# Protein Complex Modeling from Fixed Sequences

Generate complex poses for a fully specified protein against retained target context. This example places a defined 80-residue chain beside the human insulin receptor fragment prepared from [4ZXB](https://www.rcsb.org/structure/4ZXB).

## Fix molecular identities

> [!NOTE]
> **Fix the complete binder sequence**
>
> The bundle declares Z as a protein design chain and supplies its complete amino-acid string. The receptor's sequence comes from the input context. Together these define the complex identities while allowing Z's pose and conformation to be generated.

```yaml
insr-fixed-complex:
  input: inputs/Insulin_4zxb_crop.pdb
  sample_num: 2
  design_chains: [{Z: protein}]
  condition:
    sequence:
      Z: LPAAYNQLTEAQIAELKEAFSMYDKDGDGTISAKELGTVMFSSMHKHLTPEEIEALREADADGDGQIDFAEFLFMMTAKM
  score: true
  postprocess: true
```

This is useful when comparing poses for one selected sequence before changing the sequence-design brief. INSR's signalling role is described in [UniProt P06213](https://rest.uniprot.org/uniprotkb/P06213.txt).

Files: [task.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/task.yaml), [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/run.sh), [target](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/inputs/Insulin_4zxb_crop.pdb).

## Run

> [!IMPORTANT]
> **Use `design` for docking**
>
> Keep `score: true` and `postprocess: true` in the task to run PartiScore and OpenMM on the generated poses.

From the cloned Wiki root, with `MODEL_DIR` set:

```bash
cd assets/cases/insr-fixed-complex
partidesign design task.yaml --task insr-fixed-complex --model-dir "$MODEL_DIR" \
  --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
```

## Compare poses and revise the question

Inspect the interface, binder fold, clashes and source-sequence agreement. Read `runs/design/insr-fixed-complex/result.csv` for pose files, scores and refinement status.

Replace the full sequence to test another defined binder. Use sparse identity conditions and an explicit length plan when selected positions should be redesigned. See [Protein Binder Design](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Protein-Binder-Design) for that sequence-generation route.

![Recorded PartiDesign structure for insr-fixed-complex](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-fixed-complex.png)

[Figure and bond provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/insr-fixed-complex.provenance.json).

## Recorded run

The bundled direct-generation run used seed `20261113`, 400 sampling steps and the native model configuration. [Execution record](Case-Sources#recorded-execution) lists the runtime and hardware.

| Case | Generated CIFs | OpenMM completed | Representative | Native table |
| --- | ---: | ---: | --- | --- |
| `insr-fixed-complex` | 2 | 2 | [sample2_score_rank1.cif](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/results/recorded/insr-fixed-complex/sample2_score_rank1.cif) | [result.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-fixed-complex/results/recorded/insr-fixed-complex/result.csv) |

Download the Wiki clone to keep the task, inputs and recorded results together. To reuse these recorded CIFs, run the [portable preparation command](Reading-Results#reuse-a-downloaded-case) first.
