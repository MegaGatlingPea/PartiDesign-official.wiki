# Choose a Task

Choose the generated molecule first, then decide which information is already known.

| Your starting point | Task settings | Application |
| --- | --- | --- |
| Target structure and desired binder size | `input`, `design_chains`, `design_length`, `hotspot` | [Protein](Protein-Binder-Design), [peptide](Linear-Peptide-Design), [RNA](RNA-Aptamer-Design), [DNA](DNA-Aptamer-Design) |
| Antigen and variable-domain scaffold | `format: antibody`, `antibody`, `antigen` | [VHH](VHH-Design), [VH/VL](Paired-Antibody-Design) |
| Functional motif to retain | `condition.contig`, selected motif atoms | [Protein](Protein-Motif-Scaffolding), [modified peptide](Modified-Peptide-Motif-Scaffolding), [RNA](Nucleic-Acid-Motif-Scaffolding) |
| Complete sequence or chemical identity | `condition.sequence` or `condition.ligand` | [Docking](Peptide-Docking), [known-sequence structure](Nucleic-Acid-Known-Sequence-Structure) |
| Pocket and freedom to change chemistry | Ligand heavy-atom count, motif or attachments | [Pocket generation](Pocket-Conditioned-Ligand-Design), [fragment growth](Single-Site-Fragment-Growth) |
| Existing full complex | Task `partial.reference` or pipeline annotation directory | [Complex optimization](Existing-Complex-Optimization) |
| Candidate sequence/SMILES library | Screen YAML and candidate CSV | [Sequence screening](Sequence-Screening), [ligand screening](Ligand-Screening) |

`design` reads a Task YAML and generates candidates directly. `pipeline` uses the same molecular task together with a workflow controlling redesign, refolding, selection and partial sampling. Application pages show both commands. Screening has its own YAML and CSV input format.

## Download the cases

Clone the Wiki to obtain its case files and retained results:

```bash
git clone https://github.com/MegaGatlingPea/PartiDesign-official.wiki.git partidesign-wiki
cd partidesign-wiki
export MODEL_DIR=/absolute/path/to/your/partidesign-models
cd assets/cases/mdm2-lactam
bash run.sh
```

Activate your PartiDesign environment first. Case files follow these three formats:

| Entry | Files |
| --- | --- |
| Design and pipeline | `task.yaml`, `workflow.yaml`, `run.sh`, source `inputs/` or `seeds/` |
| Screening | `screen.yaml`, `candidates.csv`, `run.sh` |
| Lactam comparison | `raw-tasks.yaml`, `relax-tasks.yaml`, `run.sh`, `audit.py`, source `inputs/` |

Paths in a task resolve from the invocation directory, so run from the case directory. Give each new experiment a fresh output directory.

The worked examples use small explicit budgets. Increasing initial samples, MPNN proposals, retained parents, partial replicas or final samples changes a different part of the search. [Runtime allocation](Runtime-Overview) explains these costs.

[Task syntax](Task-YAML-Basics) · [Complete field index](Task-YAML-Complete-Syntax)

## Reuse recorded structures

Native originals are under `results/recorded/CASE_ID/`. From a design case directory, prepare the downloaded records for the current location:

```bash
python ../../tools/prepare_results.py --case .
partidesign validate results/reusable --task mdm2-lactam \
  --method esmfold2-fast --model-dir "$MODEL_DIR" --plan
```

Use that case’s task ID in `--task`. The helper writes `results/reusable/CASE_ID/`, retains the CIF/CSV bytes, and binds inputs to the current case location. After moving a bundle, choose a fresh derived output with `--out`. [Read and reuse results](Reading-Results).
