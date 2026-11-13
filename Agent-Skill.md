# Design with the Official Agent Skill

> [!TIP]
> **Strongly recommended for PartiDesign users**
>
> Load **PartiDesign MilkyFrog** before setting up a design campaign or adapting a Task YAML. The official skill helps your coding agent read the local documentation, choose commands, prepare molecular conditions and plan compute. [Official skill](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/.agents/skills/partidesign-milkyfrog/SKILL.md).

## Load the skill

Clone and open the PartiDesign source checkout in your coding agent. The skill is included at `.agents/skills/partidesign-milkyfrog/SKILL.md`, with task recipes and runtime references alongside it.

### Codex

Open the **PartiDesign source checkout** in Codex and send the repository's suggested request.

```text
Use $partidesign-milkyfrog to set up PartiDesign, download the models needed
for the insulin receptor pipeline demo, and help me adapt a task to my target.
```

The skill's Codex configuration provides the display name **PartiDesign MilkyFrog**. [Repository agent skill instructions](https://github.com/MegaGatlingPea/PartiDesign-official#agent-skill).

### Other coding agents

Give the agent access to your PartiDesign checkout and ask it to read the shipped skill and its task-specific references.

```text
Read .agents/skills/partidesign-milkyfrog/SKILL.md in this PartiDesign checkout.
Use its task recipes and runtime references to help me prepare my design.
```

> [!IMPORTANT]
> **Identify the checkout and compute host**
>
> Tell the agent which PartiDesign checkout, Python environment and compute machine to use. Include the model directory when you have one. The skill resolves commands and resources from that selected installation. [Installation and Models](Installation-and-Models).

## Describe your design task

The most helpful request includes the biological goal and the molecular conditions that define your experiment.

| Give the agent | Example |
| --- | --- |
| Target and input structure | MDM2, source CIF path and retained chain |
| Molecule to generate | A 25-residue peptide in chain P |
| Fixed information | Sequence anchors, backbone motif or ligand fragment |
| Chemical topology | Disulfide endpoints, lactam or bridge attachment atoms |
| Sampling budget | Initial candidates, length choices and seed |
| Available compute | GPU model/count, VRAM, CPU allocation and model directory |
| Deliverables | Task YAML, commands, CIFs and result tables |

Ask the agent to explain the chain labels, residue numbering and topology endpoints in the Task YAML, then run `partidesign check` before generation. [Task YAML guide](Task-YAML-Basics).

The requests below use Codex's `$partidesign-milkyfrog` invocation. In another coding agent, first load the skill with the read-file request above, then provide the same task details.

### Adapt a peptide design

```text
Use $partidesign-milkyfrog.

I want to design a 25-residue peptide against MDM2.
Use my target CIF at /absolute/path/to/mdm2.cif and retain chain A.
Generate peptide chain P. Start with 8 candidates and seed 20261113.
Enable OpenMM postprocessing and PartiScore.

Prepare the complete Task YAML and a partidesign design command.
Explain how the hotspot numbering maps to my input structure.
Check the task with my installed environment before running generation.
My model directory is /absolute/path/to/partidesign-models.
My machine has one GPU with 24 GiB VRAM and 8 allocated CPUs.
```

For covalent designs, include the residue positions, atom names and leaving atoms in your request. The [multibridged MDM2 case](Multibridged-Peptide-Design) provides a complete worked example.

<details>
<summary><strong>Describe a fixed-sequence docking task</strong></summary>

```text
Use $partidesign-milkyfrog to prepare a peptide docking task.

My input is /absolute/path/to/pdz-receptor.cif. Retain receptor chain A
and create a new peptide chain P with the fixed sequence YKKTEV.
Use partidesign design with score: true and postprocess: true.
Prepare 4 poses and return the Task YAML, command, CIFs and result.csv.
Use my selected PartiDesign environment and model directory.
```

The [PDZ docking case](Peptide-Docking) shows receptor cropping, a new peptide chain and the terminal contacts to inspect.

</details>

## Plan compute and review results

The skill covers model setup, direct generation, partial diffusion, iterative design, validation, MSA, OpenMM, PartiScore, screening and clustering. Give it the next decision you need to make. [Skill reference files](https://github.com/MegaGatlingPea/PartiDesign-official/tree/main/.agents/skills/partidesign-milkyfrog/references).

| Stage | Ask the agent to do |
| --- | --- |
| Before a run | Check inputs and assets, print effective settings and explain the sampling budget |
| Resource planning | Separate generation batch size from prediction-worker reservations and estimate concurrency |
| After generation | Read `result.csv`, check OpenMM/scoring status and identify the current CIF paths |
| Topology inspection | Verify endpoint atoms, leaving atoms, declared bonds and relaxed geometry |
| Follow-up design | Adapt mutable positions, conditions or the sampling budget for the next experiment |

> [!NOTE]
> **Keep a reproducible record**
>
> Ask for the final Task YAML, exact command, seed, source revision, result table and output CIFs together. The Wiki's [recorded cases](Case-Sources) show this format, and [Runtime](Runtime-Overview) explains resource allocation.

[Your first design](Getting-Started) · [Choose an application](Choosing-a-Task) · [Complete Task YAML syntax](Task-YAML-Complete-Syntax)
