# Minimal Tasks and File Structure

A task YAML describes the molecules to generate, the information to retain, and the number of requested samples.

## Start with one complete task

Save this file as `my_tasks.yaml`:

```yaml
protein_monomer:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [80]}
```

This requests two length-80 proteins in design chain `P`. With no source structure, the model generates the sequence and coordinates from scratch. The task name, `protein_monomer`, also becomes the output task directory name.

Select and inspect it from the directory containing `my_tasks.yaml`:

```bash
partidesign design my_tasks.yaml --task protein_monomer --show-config
partidesign check my_tasks.yaml --task protein_monomer
```

The first command prints resolved settings. The second checks the task, sources, environment, model routing, and requested assets. Remove `--show-config` from the design command when ready to generate.

## Put several tasks in one file

Each top-level key defines an independent named task:

```yaml
short_protein:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [80]}

long_protein:
  sample_num: 2
  design_chains: [{P: protein}]
  design_length: {P: [120]}
```

Use `--task short_protein`, or repeat `--task` to select several tasks. Omitting `--task` selects every task in the file. Submit ordinary and antibody tasks separately.

## Keep the file precise

- Task names use ASCII letters, digits, `_`, and `-`.
- Use spaces for indentation and one consistent indentation width.
- Use YAML numbers and booleans: `sample_num: 2`, `score: true`.
- Give each mapping key once. Unknown keys, duplicate keys, and invalid types produce configuration errors.

> [!IMPORTANT]
> **Empty values have field-specific meanings**
>
> Preserve the meanings of omission, `null`, `[]`, and `{}`. Antibody `design: {}` fixes all role sequences. An omitted antibody `design` makes all CDRs mutable.

For normal tasks, an omitted or `null` `condition` supplies no conditions. An empty `design_length: {}` is invalid; omit the field while another complete molecular fact supplies the size. Boolean fields require `true` or `false`.

Task YAML contains molecular fields. The CLI supplies model locations, output roots, seeds, and execution resources. Pipeline rounds, sequence proposals, and predictor settings belong in a separate workflow configuration.

> [!TIP]
> **Draft a task with the agent skill**
>
> Describe the target, design chains, fixed identities and topology in your design brief. Use the [PartiDesign agent skill](Agent-Skill) to help draft the task YAML.

Continue with [Inputs, Design Chains and Context](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Inputs-and-Chains), or open the [complete field index](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Task-YAML-Complete-Syntax).
