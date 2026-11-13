# Reproduce the Mol* Figures

The figure bundle contains 71 recorded molecular views from 46 supplied CIFs. Each entry gives the source CIF, scene, SHA-256 values and image dimensions. Mol* reads the recorded coordinates and covalent graph; captions and panel layouts are added separately.

## Replay a view

Clone the [Wiki](Choosing-a-Task#download-the-cases), then run from its root with Docker and Python 3:

```bash
docker build -t wiki-molstar-renderer:5.12.0 assets/rendering
python3 assets/rendering/replay.py . --check
python3 assets/rendering/replay.py . pdz-peptide-dock-detail ./renders/pdz-detail
```

The new output folder contains a PNG, a Mol* `.molj` state, provenance and `replay-checks.json`. Open the state in Mol* to inspect the view interactively. Use a fresh output folder for another replay.

| View ID | Feature |
| --- | --- |
| `mdm2-cyclotide-detail` | Three disulfides and head-to-tail closure |
| `kras-hopping-reference-detail` | Supplied nine-atom reference |
| `kras-hopping-detail` | Generated nine-atom chemistry, with the paired camera scale |
| `pdz-peptide-dock-detail` | Terminal peptide contacts in the PDZ groove |
| `rna-binding-protein-detail` | RNA atoms and protein interface |

[Download renderer ZIP](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/rendering/molstar-renderer-5.12.0.zip) · [Recorded replay checks](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/rendering/validation-summary.json).

The [manifest](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/rendering/manifest.json) lists every view. Substitute its ID in the replay command. The [renderer source and build instructions](https://raw.githubusercontent.com/wiki/MegaGatlingPea/PartiDesign-official/assets/rendering/README.md) pin Mol* 5.12.0, Node 22.16.0 and the JavaScript dependency lock. Each offline render uses four CPUs and 8 GiB RAM.

Selections use CIF label chain, residue and atom IDs. For a custom scene, copy a scene JSON and edit its selections or camera, then use `bash assets/rendering/run-render.sh INPUT.cif SCENE.json OUT.png`. Keep the original scene and its hashes with the recorded figure.

[Case sources](Case-Sources) · [Reading results](Reading-Results)
