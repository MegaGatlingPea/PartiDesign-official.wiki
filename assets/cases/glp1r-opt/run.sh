#!/usr/bin/env bash
set -euo pipefail
: "${MODEL_DIR:?Set MODEL_DIR to your downloaded model root}"
partidesign design task.yaml --model-dir "$MODEL_DIR" --seed 20261113 --batch-size 4 --out runs/design
partidesign pipeline seeds --config workflow.yaml --model-dir "$MODEL_DIR" --seed 20261113 --batch-size 4 --worker-gpus 1 --msa off --out runs/pipeline
