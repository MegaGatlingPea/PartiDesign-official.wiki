# partidesign download

Prepare the model assets needed by the workflow you intend to run. A shared model directory avoids keeping separate weight copies for each experiment.

```bash
export PARTIDESIGN_MODEL_DIR=/path/to/partidesign-models
partidesign download --list
partidesign download partidesign partiscore
partidesign check --model partidesign --model partiscore
```

The project checkpoints are downloaded as `ckpts/partidesign.ckpt` and `ckpts/partiscore.ckpt`. Generation uses a compatible bundle containing the model, autoencoder and experiment configuration. Preserve its supplied format and filename.

## Choose assets by workflow

| Workflow | Additional targets |
| --- | --- |
| Generation with optional interface scoring | `partidesign partiscore` |
| Ordinary protein pipeline | `esmfold2-fast esmfold2-standard` and the selected MPNN |
| Nucleic-acid pipeline | `esmfold2-fast esmfold2-standard nampnn` |
| PPI pipeline with AF2 final evaluation | `esmfold2-fast af2` and the selected MPNN |
| Antibody pipeline | `esmfold2-fast mol1-constraint proteinmpnn` |
| Ligand pipeline or Boltz-2 screening | `boltz2` |
| Other prediction methods | `af3`, `af3-la`, `mol1`, or the exact selected target |

For protein sequence redesign, choose `proteinmpnn`, `solublempnn` or `ligandmpnn` according to the validation source. CyclicMPNN weights come with the source checkout; the downloader's inventory identifies Git-supplied resources. The native chemical component dictionary is packaged with PartiDesign.

## Options and reuse

| Option | Use |
| --- | --- |
| `TARGET ...` | Download one or more named resources. |
| `--list` | Inspect local status and sources without network access; optionally restrict to named targets. |
| `--model-dir PATH` | Select the model root explicitly. |
| `--all` | Prepare all registered targets; use without explicit target names. |
| `--force` | Refresh downloadable assets after successful preparation; use separately from `--list`. |

With no target, an interactive terminal opens a selector. Batch jobs should supply explicit targets, `--list`, or `--all`.

Repeated downloads reuse complete files and prepare missing assets. Known project checkpoints are verified before reuse; a failed download retains the existing file. Shared resources are stored once: ESMFold2 fast/standard share ESM-C, and Mol-1 variants share common chemistry data. Boltz-2 also prepares an extracted molecule library, so leave room for both the archive and extracted files.

Model downloads prepare weights and registered assets. The [installation guide](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/README.md#installation) covers the environment and bundled backend code. Local AF3 search databases require separate preparation; ColabFold searches can use the shared service. Check the exact selected models before launching GPU work.

[Detailed asset inventory](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/download.md) · [Check installations](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Check)
