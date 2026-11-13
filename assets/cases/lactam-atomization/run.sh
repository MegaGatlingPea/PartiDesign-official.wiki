#!/usr/bin/env bash
set -euo pipefail
: "${MODEL_DIR:?Set MODEL_DIR to your downloaded model root}"
partidesign design raw-tasks.yaml --task lactam_plain --task lactam_bracket \
  --batch-size 5 --num-workers 4 --seed 20261113 --model-dir "$MODEL_DIR" --out runs/relaxed
mkdir -p runs/raw
cp -R runs/relaxed/lactam_plain runs/relaxed/lactam_bracket runs/raw/
partidesign relax relax-tasks.yaml --task lactam_plain --task lactam_bracket \
  --out runs/relaxed --platform CUDA --model-dir "$MODEL_DIR"
python audit.py runs
