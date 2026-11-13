#!/usr/bin/env bash
set -euo pipefail
: "${MODEL_DIR:?Set MODEL_DIR to your downloaded model root}"
partidesign check task.yaml --model-dir "$MODEL_DIR"
partidesign design task.yaml --model-dir "$MODEL_DIR" --seed 20261113 --batch-size 8 --num-workers 4 --out runs/design
partidesign pipeline task.yaml --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 --batch-size 8 --num-workers 4 --worker-gpus 1 --msa off --from-run runs/design --out runs/pipeline
