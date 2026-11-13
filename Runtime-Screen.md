# partidesign screen

Predict supplied sequence or ligand candidates against shared sequence-defined contexts. Each method selects a native representative for each candidate, then ranks candidates by the chosen metric.

```bash
partidesign screen configs/examples/screen.yaml \
  --task ligand_screen --out screen_results/ligand --plan
CUDA_VISIBLE_DEVICES=0 partidesign screen configs/examples/screen.yaml \
  --task ligand_screen --out screen_results/ligand
```

`--plan` validates candidate tables and reports prediction counts, reservations, MSA policy and pocket support. Use an existing generation run with [validate](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Validate) when source structures and generation conditions are part of the evaluation.

## Input and prediction budget

A screen YAML names tasks, shared `contexts`, `methods`, `samples` and a `candidates` CSV. The CSV has exactly these columns:

```csv
id,modality,seq
ethanol,ligand,CCO
propanol,ligand,CCCO
```

IDs must be unique and nonempty. Modalities are `protein`, `peptide`, `rna`, `dna` and `ligand`. Polymers use standard sequence letters; ligands use one connected SMILES. Candidate paths resolve from the invocation directory.

Supported methods are ESMFold2 fast/standard, AF3/AF3-LA, Mol-1/Mol-1-constraint and Boltz-2. Choose methods for their supported chemistry. AF2-IG belongs to structure-based validation because it requires an initial guess.

`samples` sets predictions per candidate and method. Native confidence chooses the representative: ESMFold2 uses `0.8 * ipTM + 0.2 * pTM`, AF3/Mol-1 use `ranking_score`, and Boltz-2 uses `confidence_score`. Candidate ordering defaults to `design_ipsae` for polymers, native affinity probability for Boltz-2 ligands, and `ligand_iptm` for other ligand methods. Set task `ranking: {metric: design_plddt, order: desc}` to choose another supported metric.

## Options and resources

| Options | Purpose |
| --- | --- |
| `SCREEN.yaml`, repeatable `--task NAME` | Select screen tasks. |
| `--out PATH` | Output root; default `screen_results`. |
| `--model-dir PATH` | Model assets and default shared cache root. |
| `--worker-gpus`, `--worker-cpus` | Per-resident-worker reservations across selected tasks/methods. |
| Shared `--msa*` options | Context MSA/templates, source, cache and search resources. |
| `--plan`, `--resume` | Preview or finish a matching existing run. |

Defaults are one CPU per worker, 0.5 GPU for AF3/AF3-LA and one GPU for other screen methods. CPU capacity and pending work also bound concurrency. Set reservations so all resident copies and inputs fit memory. Screen configuration has no per-method/task resource fields; use separate invocations for distinct allocation policies. Method/configuration groups run sequentially, with parallel workers inside each group. Keep `samples` fixed while tuning reservations.

Task MSA settings apply to contexts, context settings override them, and CLI flags take precedence. Candidates remain query-only. `pocket` positions are 1-based positions in the supplied context sequence. Supported Boltz-2 pockets and Mol-1-constraint protein SITE guidance appear in the plan; other methods report the pocket as unapplied.

Outputs beneath `<out>/<task>/` include `scores.csv`, `samples.csv`, per-method/modality rankings, predictions, `summary.json` and `msa.csv`. Repeat the command with `--resume` to reuse completed matching samples. Changed inputs or `--msa-refresh` require a new output directory.

[Screen schema, metrics and method details](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/screen.md)
