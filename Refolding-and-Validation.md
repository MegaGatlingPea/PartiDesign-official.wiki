# Refolding and validation

Refold generated sequences to assess structural consistency and interface geometry, then apply suitable criteria. To require successful OpenMM inputs, save `postprocessed.yaml`:

```yaml
structure_stage: postprocessed
```

```bash
partidesign validate inference/binder_run --task binder \
  --method esmfold2-fast --source gt:1 --criteria af3_basic \
  --config postprocessed.yaml --plan
partidesign validate inference/binder_run --task binder \
  --method esmfold2-fast --source gt:1 --criteria af3_basic \
  --config postprocessed.yaml
```

The profile reads the current result-row CIF and checks explicit `postprocess_status: succeeded`, a saved task enabling `postprocess`/`override`, and absence of postprocess-stage errors. Complete [relaxation](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Relax) first. `gt:1` uses generated identities; MPNN adds redesigned sequence slots. `metrics.csv` records slots and `success.csv` their passes.

## Read confidence and geometry together

| Metric family | Interpretation |
| --- | --- |
| pLDDT, pTM | Predicted local/overall confidence; normalized report values use 0–1. |
| ipTM, `binder_iptm` | Interface confidence with the reported chain scope. |
| iPAE | Relative-position uncertainty in Å; inspect the exact directional/pair reduction. |
| `ipsae` | Design–context polymer interface score, 0–1, from eligible PAE pairs. |
| Design RMSD | Predicted/generated structural agreement; inspect the fitted atoms and measured chains. |
| Partner-aligned RMSD | Binder/ligand displacement after fitting the context partner. |
| Reference motif RMSD | Geometry against the authored original motif reference. |

`ipsae_pae_cutoff` defaults to 10 Å; acceptance uses a separate threshold. `ipsae_pairs` retains polymer-pair details. Ligands use applicable ligand metrics, and AF2 retains native complex/monomer metrics.

## Match predictions before filtering

AF2-IG predicts matched bound-complex and isolated-binder pairs. The PPI pipeline final uses models 1 and 2; each selected complex keeps its corresponding monomer, and both pairs must pass. Preserve model/sample keys for bound/unbound RMSDs.

Other final predictors select a native representative before criteria. Multi-method pipeline finals accept any method pass and record each result. Standalone validation retains separate method reports and supports this postprocessed profile; pipeline validation uses its configured `base` stage.

| Decision | Meaning |
| --- | --- |
| `passed` | Required measured rules pass. |
| `failed` | Available measurements violate a selected threshold. |
| `unavailable` | Required prediction, mapping or metric evidence is missing/incomplete. |

Read execution `status`, `failure_stage` and `error` separately from criterion decisions. Multiple standalone `--criteria` produce a union; place jointly required rules in one preset. Pipeline criteria normally apply together to the same prediction.

## Reuse saved evidence

```bash
partidesign validate inference/binder_run --task binder \
  --method esmfold2-fast --criteria af3_strict --config postprocessed.yaml --refilter
partidesign validate inference/binder_run --task binder \
  --method esmfold2-fast --criteria af3_basic --config postprocessed.yaml --recompute-metrics
```

Refiltering reuses metrics; recomputation reads retained structures/confidence data. Preserve `.state/` and `refolds/`. Supported `--rerun-refold` methods predict again from saved sequences; `--rerun` also regenerates requested sequence slots. Choose adapters that retain the task's actual modified residues and links; review [chemistry support](https://github.com/MegaGatlingPea/PartiDesign-official/blob/main/docs/validate.md#antibodies-cyclic-peptides-and-modified-chemistry).

[Runtime Validate](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Runtime-Validate) · [Physical postfiltering](https://github.com/MegaGatlingPea/PartiDesign-official/wiki/Physical-Postfiltering)
