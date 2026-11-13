# Your First Design

Generate five 40-residue protein candidates against an insulin-receptor fragment. The input contains human INSR chain E from [4ZXB](https://www.rcsb.org/structure/4ZXB); hotspots E64, E88 and E96 select the target region. The generated protein is chain P.

## Prepare the environment

Follow [Installation and Models](Installation-and-Models), activate that environment, and work from the PartiDesign repository root. Set `MODEL_DIR` to your model directory.

```bash
partidesign download partidesign --model-dir "$MODEL_DIR"
partidesign design configs/examples/protein.yaml --task protein_fixture \
  --model-dir "$MODEL_DIR" --run-name first_run --show-config
partidesign check configs/examples/protein.yaml --task protein_fixture \
  --model-dir "$MODEL_DIR"
```

The preview resolves settings. The check reports the selected input, route and resources. The first task uses `score: false` and `postprocess: false`.

## Read the task

```yaml
protein_fixture:
  input: ./configs/examples/structures/protein_design/prot_bind_prot.pdb
  sample_num: 5
  design_chains: [{P: protein}]
  design_length: {P: [40]}
  hotspot: E64/E88/E96
  score: false
  postprocess: false
```

The task name identifies the output directory. `sample_num` gives the number of samples per length plan. `design_chains` selects generated molecules; remaining input chains provide context. [Task YAML Basics](Task-YAML-Basics) develops each field.

## Run generation

```bash
partidesign design configs/examples/protein.yaml --task protein_fixture \
  --model-dir "$MODEL_DIR" --run-name first_run
```

Read `inference/first_run/protein_fixture/result.csv` for CIF filenames, sequences and sample errors. The directory also contains `resolved_config.yaml` and `logs/design.log`. Open a CIF in Mol* and inspect chain P against receptor chain E. Choose a fresh run name for another experiment. Task paths resolve from the current shell directory.

## Continue with a pipeline

Download the default soluble ProteinMPNN and both refolding models, then reuse the five existing designs:

```bash
partidesign download solublempnn esmfold2-fast esmfold2-standard --model-dir "$MODEL_DIR"
partidesign pipeline configs/examples/protein.yaml --task protein_fixture \
  --preset protein --model-dir "$MODEL_DIR" --from-run inference/first_run --run-name first_pipeline --plan
partidesign pipeline configs/examples/protein.yaml --task protein_fixture \
  --preset protein --model-dir "$MODEL_DIR" --from-run inference/first_run --run-name first_pipeline
```

The native protein preset uses three rounds and five final ESMFold2-standard samples per candidate. Review the plan and [resource allocation](Runtime-Pipeline) before execution. For a small downloadable worked case, continue with [Protein Binder Design](Protein-Binder-Design).

[Choose another task](Choosing-a-Task) · [Read outputs](Reading-Results)
