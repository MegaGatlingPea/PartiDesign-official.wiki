# Mol* native figure replay

This bundle contains 71 recorded scene JSONs and a manifest mapping each view
to its public Wiki CIF, source SHA-256, scene SHA-256, original PNG SHA-256,
and image dimensions. Each replay writes a PNG, a Mol* `.molj` snapshot,
render provenance, and `replay-checks.json`.

The renderer uses the official Mol* 5.12.0 `HeadlessPluginContext` API with
Node 22.16.0, gl 8.1.6, canvas 2.11.2, pngjs 6.0.0, and jpeg-js 0.4.4.
Its [upstream headless example](https://github.com/molstar/molstar/blob/v5.12.0/src/examples/image-renderer/index.ts)
documents the API.

Run from this directory with Docker, Python 3, and Bash. Build the image when
needed, verify the Wiki sources, then replay the PDZ detail into a new folder:

```bash
docker build -t wiki-molstar-renderer:5.12.0 .
python3 replay.py /path/to/wiki --check
python3 replay.py /path/to/wiki pdz-peptide-dock-detail ./pdz-replay
```

`MOLSTAR_RENDER_IMAGE` selects an existing renderer image. The default image
name is `wiki-molstar-renderer:5.12.0`. Rendering runs offline with four CPUs,
8 GiB RAM, read-only CIF/scene mounts, and a writable output folder.

The direct CLI is `bash run-render.sh INPUT.cif SCENE.json OUT.png`.
Selections use CIF label chain, residue, and atom IDs. The manifest describes
individual native renders; figure captions and panel composition are maintained
by the Wiki.
