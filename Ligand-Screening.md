# Screening Existing Ligands

Screen two supplied example SMILES against human KRAS G12C. Their different ring and hydroxyl patterns provide a small library for comparing predicted poses and affinity-based ordering. The shared context is the 167-residue KRAS G12C construct sequence extracted from the supplied [6OIM](https://www.rcsb.org/structure/6OIM) crop.

## Prepare the library

The candidate table has exactly `id,modality,seq`. Each row names one fixed candidate. Polymers use standard sequence letters; ligands use one connected SMILES. Screening predicts these supplied identities against sequence-defined contexts.

```csv
id,modality,seq
candidate_1,ligand,OCC1C(O)C(O)C(O)C2OC1C(O)C(O)C(O)C(O)C(O)C2O
candidate_2,ligand,OC(O)(O)CC1CCCCCCC1
```

The complete screen YAML selects Boltz-2, one sample per candidate and query-only context input:

```yaml
kras-ligand-screen:
  methods:
  - boltz2
  samples: 1
  msa:
    mode: 'off'
  contexts:
    A:
      type: protein
      sequence: GMTEYKLVVVGACGVGKSALTIQLIQNHFVDEYDPTIEDSYRKQVVIDGETSLLDILDTAGQEEYSAMRDQYMRTGEGFLLVFAINNTKSFEDIHHYREQIKRVKDVPMVLVGNKSDLPSRTVDTKQAQDLARSYGIPFIETSAKTRQGVDDAFYTLVREIRKHKEK
  candidates: candidates.csv
```

## Run the case

Enter `assets/cases/kras-ligand-screen` in the [downloaded Wiki](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign screen screen.yaml --model-dir "$MODEL_DIR" \
  --worker-gpus 1 --out runs/screen --plan
partidesign screen screen.yaml --model-dir "$MODEL_DIR" \
  --worker-gpus 1 --out runs/screen
```

Files: [screen.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/screen.yaml) · [candidates.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/candidates.csv) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/run.sh).

## Read the ranking

Boltz-2 selects each candidate’s representative using `confidence_score`. Ligand candidate ordering defaults to its eligible native affinity probability. Read the native affinity values, units and applicability fields alongside pose confidence.

Read `scores.csv`, `samples.csv`, per-method rankings, prediction CIFs and `summary.json` beneath `runs/screen/kras-ligand-screen/`. Inspect poses in the same target frame and compare contacts, clashes and candidate diversity. Reuse completed matching requests with `--resume`.

Build another candidate library with [pocket-conditioned design](Pocket-Conditioned-Ligand-Design) or [fragment growth](Single-Site-Fragment-Growth). [Validate](Runtime-Validate) evaluates structure-conditioned generation outputs. Screening uses its dedicated YAML and candidate CSV.

## Recorded run

Boltz-2 completed and ranked `candidate_1` and `candidate_2` from the displayed CSV, with one prediction each. Download the native [scores.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/results/recorded-screen/kras-ligand-screen/scores.csv), [samples.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/results/recorded-screen/kras-ligand-screen/samples.csv) and [summary.json](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/kras-ligand-screen/results/recorded-screen/kras-ligand-screen/summary.json). The Wiki clone includes both predicted CIFs under `results/recorded-screen/kras-ligand-screen/predictions/`.


[Screen resources and options](Runtime-Screen) · [Representative selection](Refolding-and-Validation)
