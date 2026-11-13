# Lactam- and Isopeptide-Linked Peptide Design

Explore amide-linked constraints in peptides designed for the MDM2 p53-binding cleft, described in [1YCR](https://www.rcsb.org/structure/1YCR).

Two 15-residue recipes share the same [locally numbered MDM2 crop](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-lactam/inputs/pep_bind_prot.pdb). The lactam joins the N terminus to a glutamate side chain. The isopeptide joins lysine and aspartate side chains.

The supplied target is the repository MDM2 E69A/K70A construct with local numbering 1–83. See the [source and numbering map](Case-Sources#mdm2-numbering-map).

## Choose the amide endpoints

| Bundle | Fixed identities | New single bond | Leaving atom |
| --- | --- | --- | --- |
| [Lactam](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-lactam/task.yaml) | P9 `[GLU]` | P1:N–P9:CD | P9:OE2 |
| [Isopeptide](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-isopeptide/task.yaml) | P4 `[LYS]`, P8 `[ASP]` | P4:NZ–P8:CG | P8:OD2 |

The lactam's bond entry is:

```yaml
condition:
  sequence:
    P: [{resid: 9, residue: '[GLU]'}]
  bond:
    - atom1: {chain: P, resid: 1, atom: N}
      atom2: {chain: P, resid: 9, atom: CD}
      order: single
      omit_atoms: [{chain: P, resid: 9, atom: OE2}]
```

> [!IMPORTANT]
> **Declare the amide product**
>
> `omit_atoms` supplies the product's leaving-atom rule. The remaining carbonyl oxygen is retained. Both complete tasks enable `postprocess: true` and `score: true`.

## Atomize a difficult standard-residue endpoint

> [!TIP]
> **Use bracketed CCD identities**
>
> When polymer-level generation gives awkward bond geometry, try bracketed standard identities such as `[GLU]`, `[LYS]` or `[ASP]`. With a complete CCD component, a de novo bracketed residue is represented by atom tokens. Its chemical identity and physical residue count stay the same, while the model receives an explicit atomic representation of the endpoint.

Use this spelling in `condition.sequence`. A copied source motif supplies its existing representation and coordinates. Coarse SS labels skip carrier tokens; explicit token or pair labels must exclude them. The isopeptide recipe includes a compatible coarse alpha condition.

## Run

From `assets/cases/mdm2-lactam` in the cloned Wiki, with `MODEL_DIR` set:

```bash
partidesign design task.yaml --task mdm2-lactam \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-lactam \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

For the isopeptide, enter `assets/cases/mdm2-isopeptide` and run:

```bash
partidesign design task.yaml --task mdm2-isopeptide \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline task.yaml --task mdm2-isopeptide \
  --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

Each [workflow](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-lactam/workflow.yaml) runs one refolding round and one final prediction per selected candidate. Direct generation applies OpenMM; pipeline generation sets task postprocessing/scoring to false and configures later stages separately.

Inspect `runs/design/TASK/` and `runs/pipeline/TASK/`. Display both bond endpoints, verify the omitted atom and measure the new amide distance after relaxation. Compare raw and refined structures to see where the geometric change occurs.

![Lys4–Asp8 side-chain amide in the MDM2 peptide](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-isopeptide.png)

The isopeptide view highlights P4:NZ–P8:CG after OpenMM. [Recorded CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-isopeptide/results/recorded/mdm2-isopeptide/sample2_score_rank1.cif) · [Native table](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/mdm2-isopeptide/results/recorded/mdm2-isopeptide/result.csv) · [Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/mdm2-isopeptide.provenance.json).

## Recorded atomization comparison

One invocation generated five samples with ordinary `E` at P9 and five with `[GLU]`, using seed 20261113, batch size 5 and shared bond/atom-omission declarations. Coordinates were saved before OpenMM, then all ten were relaxed and scored.

| P9 representation | Median N1–CD9 before OpenMM | Median after OpenMM | Refined structures |
| --- | --- | --- | --- |
| `E` | 7.130 Å | 1.544 Å | 5/5 |
| `[GLU]` | 2.602 Å | 1.487 Å | 5/5 |

> [!NOTE]
> **Read the geometry with its topology audit**
>
> The audit checks all 20 raw/refined CIFs for 15 peptide residues, 14 sequential peptide bonds, the N1–CD9 single bond and GLU9 OE2 removal. Both representations retain the physical peptide length. Their token layouts and model/RNG operations differ.

In the cloned Wiki, enter `assets/cases/lactam-atomization` and run `bash run.sh`. This bundle contains the two task YAMLs, full commands, raw/refined CIFs, native logs, exit codes, per-file distances and SHA-256 hashes.

[Commands](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/run.sh) · [Raw YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/raw-tasks.yaml) · [Relax YAML](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/relax-tasks.yaml) · [Audit script](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/audit.py) · [Audit table](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/results/audit.csv) · [Hashes](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/lactam-atomization/SHA256SUMS).

![Lactam endpoint geometry before and after OpenMM for ordinary E and atomized GLU](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/lactam-atomization.png)

Sample 3 from each task: the declared N1–CD9 link changes from 7.130 to 1.520 Å for E, and from 1.996 to 1.479 Å for [GLU] after OpenMM. All four panels share the same molecular scale. The five-sample summary is reported above. [Figure provenance](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/figures/lactam-atomization.provenance.json).

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-isopeptide -->
## Pipeline result: `mdm2-isopeptide`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 4 | 4 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/final/.work/state.json) | `esmfold2-standard` | 4 | 0 | 2 | 2 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-isopeptide/final/success/final_c0000001.cif).

`final`: Metric filtering rejected 2 logical slots; most frequent criterion `af3_peptide` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.7961`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-isopeptide -->

<!-- BEGIN NATIVE PIPELINE RESULT mdm2-lactam -->
## Pipeline result: `mdm2-lactam`

`pipeline-ordinary-tail-release` completed. [Native run summary](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/summary.csv).

| Stage | Predictor | Actual model requests | Cache hits | Passing slots | Selected |
| --- | --- | ---: | ---: | ---: | ---: |
| [round_1](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/round_1/.work/state.json) | `esmfold2-fast` | 4 | 0 | 2 | 2 |
| [final](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/final/.work/state.json) | `esmfold2-standard` | 2 | 0 | 1 | 1 |

[round_1 CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/round_1/result.csv) · [round_1 selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/round_1/selection.csv) · [final CSV](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/final/result.csv) · [final selection](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/final/selection.csv) · [Final prediction CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/final/predictions/proposal000001__sample0.cif) · [Selected final CIF](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/execution/pipelines/pipeline-ordinary-tail-release/mdm2-lactam/final/success/final_c0000001.cif).

`round_1`: Metric filtering rejected 2 logical slots; most frequent criterion `pipeline_peptide_binder` (2 slots), with `binder_iptm` failing in 2 slots (example `binder_iptm=0.4088`; required `> 0.6`).

`final`: Metric filtering rejected 1 logical slot; most frequent criterion `af3_peptide` (1 slot), with `binder_iptm` failing in 1 slot (example `binder_iptm=0.4527`; required `> 0.8`).

[Count definitions](Reading-Results#follow-filtering-and-selection). Rejection counts include cached slots.
<!-- END NATIVE PIPELINE RESULT mdm2-lactam -->
