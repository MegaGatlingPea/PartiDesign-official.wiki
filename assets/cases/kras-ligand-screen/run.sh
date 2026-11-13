#!/usr/bin/env bash
set -euo pipefail
partidesign screen screen.yaml --model-dir "$MODEL_DIR" --worker-gpus 1 --out runs/screen
