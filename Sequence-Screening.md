# Screening Existing Sequences

Compare two generated 80-residue proteins against the human insulin-receptor fragment used in [Protein Binder Design](Protein-Binder-Design). Both candidates come from the recorded INSR generation run. Their shared context is the 150-residue chain E sequence from [4ZXB](https://www.rcsb.org/structure/4ZXB).

## Prepare the library

The candidate table has exactly `id,modality,seq`. Each row names one fixed candidate. Polymers use standard sequence letters; ligands use one connected SMILES. Screening predicts these supplied identities against sequence-defined contexts.

```csv
id,modality,seq
candidate_1,protein,LPAAYNQLTEAQIAELKEAFSMYDKDGDGTISAKELGTVMFSSMHKHLTPEEIEALREADADGDGQIDFAEFLFMMTAKM
candidate_2,protein,AEEYHDLGNLFFGKGKYDEALEDFDKAIELDPNNAELYNNRGNVYFYMGKYDEAIEDYKKALELNPDNEDAATNLKYLEE
```

The complete screen YAML selects ESMFold2-fast, one sample per candidate and query-only context input:

```yaml
insr-sequence-screen:
  methods:
  - esmfold2-fast
  samples: 1
  msa:
    mode: 'off'
  contexts:
    A:
      type: protein
      sequence: EVCPGMDIRNNLTRLHELENCSVIEGHLQILLMFKTRPEDFRDLSFPKLIMITDYLLLFRVYGLESLKDLFPNLTVIRGSRLFFNYALVIFEMVHLKELGLYNLMNITRGSVRIEKNNELCYLATIDWSRILDSVEDNHIVLNKDDNEEC
  candidates: candidates.csv
```

## Run the case

Enter `assets/cases/insr-sequence-screen` in the [downloaded Wiki](Choosing-a-Task#download-the-cases), activate PartiDesign and set `MODEL_DIR`.

```bash
partidesign screen screen.yaml --model-dir "$MODEL_DIR" \
  --worker-gpus 1 --out runs/screen --plan
partidesign screen screen.yaml --model-dir "$MODEL_DIR" \
  --worker-gpus 1 --out runs/screen
```

Files: [screen.yaml](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/screen.yaml) · [candidates.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/candidates.csv) · [run.sh](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/run.sh).

## Read the ranking

For polymer screens, native prediction confidence selects the representative within each candidate; candidate ordering defaults to `design_ipsae`. Keep the full receptor sequence and sample budget consistent across all rows.

Read `scores.csv`, `samples.csv`, per-method rankings, prediction CIFs and `summary.json` beneath `runs/screen/insr-sequence-screen/`. Inspect poses in the same target frame and compare contacts, clashes and candidate diversity. Reuse completed matching requests with `--resume`.

Use [design or pipeline](Choosing-a-Task) to explore new candidate identities. [Validate](Runtime-Validate) evaluates structure-conditioned generation outputs. Screening uses its dedicated YAML and candidate CSV.

## Recorded run

ESMFold2-fast completed and ranked both candidates with one prediction each. Download the native [scores.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/results/recorded-screen/insr-sequence-screen/scores.csv), [samples.csv](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/results/recorded-screen/insr-sequence-screen/samples.csv) and [summary.json](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/cases/insr-sequence-screen/results/recorded-screen/insr-sequence-screen/summary.json). The Wiki clone includes both predicted CIFs under `results/recorded-screen/insr-sequence-screen/predictions/`.


[Screen resources and options](Runtime-Screen) · [Representative selection](Refolding-and-Validation)
