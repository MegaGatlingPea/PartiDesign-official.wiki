# Joint and Multimodal Design

Place several designed molecular roles in one task when the desired product depends on their shared geometry. A peptide plus a chemical linker and a freely generated protein–RNA complex illustrate two useful forms.

## A peptide with a fixed chemical linker

The [MDM2–WHL recipe](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Small-Molecule-Bridged-Peptide-Design) declares peptide `P` and ligand `W` as design roles. P has a generated sequence; W has a fixed WHL identity. Two explicit SG–linker bonds join the chains. Their placements are generated together at the MDM2 interface.

`design_length.joint: [{P: 15}]` supplies the polymer count. WHL's CCD chemistry supplies its atom count. This is a convenient way to build a linked product while retaining distinct chain roles for authoring and inspection. Enable OpenMM for the full product graph and PartiScore for a docking task.

## Joint protein–RNA generation

To explore a new protein–RNA assembly with both identities free, save this complete task as `joint-task.yaml`:

```yaml
joint-protein-rna:
  input: null
  sample_num: 2
  design_chains:
    - P: protein
    - R: rna
  design_length:
    joint:
      - {P: 80, R: 24}
  postprocess: false
  score: false
```

Each joint row defines one compatible combination of chain sizes. Add `{P: 100, R: 30}` as a second row to compare a larger assembly; two samples per row give four requests. Conditions can fix identities, retain structural motifs or guide RNA pairing. Keep the chain IDs consistent across the joint row and every condition.

With `MODEL_DIR` set, run:

```bash
partidesign design joint-task.yaml --task joint-protein-rna \
  --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --out runs/design

partidesign pipeline joint-task.yaml --task joint-protein-rna \
  --preset protein --model-dir "$MODEL_DIR" --seed 20261113 \
  --batch-size 8 --num-workers 4 --worker-gpus 1 \
  --msa off --from-run runs/design --out runs/pipeline
```

The pipeline command uses the native three-round protein workflow and its joint-complex criteria route. Review the resolved plan before allocating a larger search: [Runtime Pipeline](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Pipeline).

Direct outputs are under `runs/design/joint-protein-rna/`; pipeline records are under `runs/pipeline/joint-protein-rna/`. Inspect each chain's fold, the inter-chain interface and any authored RNA pairs or molecular links. Display all modalities in the overview and use a close-up for the feature that defines the task.

## Recorded joint product

The [WHL peptide case](Small-Molecule-Bridged-Peptide-Design#recorded-run) includes two generated and OpenMM-refined P+W products. The [25-residue multibridge case](Multibridged-Peptide-Design) shows five explicit connections across its peptide and linker. Open the supplied CIFs with both design chains visible to inspect the complete covalent product.

