# Help and Troubleshooting

Use the task name, full command, saved configuration and first concrete error to locate a problem.

| Symptom | Check and next action |
| --- | --- |
| Input file missing | Run from the documented case/repository directory; inspect `input`, `antigen.input` and partial paths. |
| Missing checkpoint or chemistry assets | Run a task-aware `partidesign check`; use the same `--model-dir` for download and execution. |
| Unknown YAML field | Check the task key and [complete syntax](Task-YAML-Complete-Syntax). Pipeline workflow settings have their own YAML. |
| Selector matches nothing | For PDB use file author IDs; for CIF use label chain/residue IDs. Inspect insertion codes and crop membership. |
| Output directory exists | Choose a fresh generation directory; use matching `--resume` for an interrupted pipeline. |
| Generation GPU memory exhausted | Reduce batch size while retaining `sample_num`; account for context and atomized residues. |
| Refolding GPU memory exhausted | Increase `--worker-gpus` to reduce concurrent model copies; ensure one copy and its input fit. |
| Explicit SS hits carriers | Restrict token/pair conditions to eligible polymer positions. Coarse SS skips atomized carriers. |
| Covalent link is stretched | Inspect endpoints and leaving atoms, try bracket identities for de novo endpoints, and enable OpenMM. |
| Relax retry has no work | Check `postprocess`, `override`, native `result.csv` and selected run root. |
| Recovery filenames differ | Read native filename, source and status columns. Offline recovery retains its naming behavior. |
| Pipeline selects no candidate | Inspect criteria failures, prediction errors, candidate budget and configured thresholds. |
| Predictions need recomputing | Review method/configuration identity and the command's rerun options. |

## Report a reproducible issue

Include the repository commit, interpreter/environment, GPU and driver, full command, Task YAML, workflow overlay, resolved configuration, relevant native result rows and first traceback. Supply a minimal input preserving the relevant chain/residue identifiers and chemistry.

Use [GitHub Issues](https://github.com/MegaGatlingPea/PartiDesign-official/issues) for project reports. [Runtime](Runtime-Overview) explains command-specific recovery and resource controls.


## Protected ligand atom correspondence

`SMILES source-row atom mapping is ambiguous` occurs when a protected ligand graph admits several atom assignments. A backbone or atomic-motif pipeline needs a unique complete correspondence. Select a candidate with a unique assignment, or retain an authored named CCD when the complete chemistry supports that representation. The [scaffold-hopping example](Ligand-Scaffold-Hopping) uses a compact asymmetric reference for this workflow.
