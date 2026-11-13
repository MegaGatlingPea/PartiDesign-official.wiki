# Installation and Model Setup

Use a Linux machine with an NVIDIA GPU. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.11.17 or later and Conda or Mamba, then install:

```bash
git clone https://github.com/MegaGatlingPea/PartiDesign-official.git
cd PartiDesign-official
git checkout 38d3adc21e6e3d6ba63af58d2d0e253705d2dd3d
curl --fail --location \
  https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/source/named-ccd-refold.patch \
  --output named-ccd-refold.patch
git apply named-ccd-refold.patch
bash install.sh
source .venv/bin/activate
```

> [!IMPORTANT]
> **Use the recorded source and patch together**
>
> The commands above select the Wiki's recorded source revision and apply its named-CCD chemistry and predictor atom-mapping patch before installation. [Runtime provenance](Case-Sources#recorded-execution) records the source and patch hashes.

The default uv installation selects CUDA 12 and creates a Python `.venv` paired with a native Conda prefix. Keep these directories together. For CUDA 13 use `bash install.sh --cuda 13`. For the explicit Conda route use `bash install.sh --installer conda`, then follow its printed activation command.

> [!TIP]
> **Let the official skill guide setup**
>
> Open this checkout in your coding agent and load **PartiDesign MilkyFrog**. It can read the local installer and model catalog, then prepare the commands for your machine. [Load the agent skill](Agent-Skill#load-the-skill).

## Prepare your model root

Choose one directory and pass it consistently:

```bash
export MODEL_DIR=/absolute/path/to/partidesign-models
partidesign download partidesign partiscore --model-dir "$MODEL_DIR"
partidesign check --model partidesign --model partiscore --model-dir "$MODEL_DIR"
```

| Workflow | Additional resources |
| --- | --- |
| Direct generation | `partidesign`; add `partiscore` for interface scoring |
| Protein/peptide pipeline | Selected MPNN, ESMFold2-fast and ESMFold2-standard |
| Nucleic-acid pipeline | NA-MPNN, ESMFold2-fast and ESMFold2-standard |
| Antibody pipeline | ProteinMPNN, ESMFold2-fast and Mol-1-constraint |
| Ligand pipeline | Boltz-2 |
| PPI final evaluation | AF2 plus iteration and MPNN assets |

Use the exact catalog names from `partidesign download --help` and [Download](Runtime-Download). A task-aware check resolves generation, chemistry and optional scoring resources:

```bash
partidesign check configs/examples/protein.yaml --task protein_fixture \
  --model-dir "$MODEL_DIR"
```

OpenMM and its chemistry tools come from the native environment layer. The task's `postprocess` setting enables direct-generation relaxation. [OpenMM setup and results](OpenMM-Relaxation).

## Resume installation

Retain the original installer, CUDA profile and directory choices. `--pip-only` resumes the Python layer; `--update` updates native dependencies before Python. `bash install.sh --plan` previews environment commands. Keep the environment associated with the interpreter used by `partidesign`.

[Full environment reference](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/environments.md) · [First design](Getting-Started)
