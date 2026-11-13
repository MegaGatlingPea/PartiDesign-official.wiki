#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 3 ]]; then
    echo 'Usage: run-render.sh INPUT.cif SCENE.json OUT.png' >&2
    exit 2
fi
resolve_path() { python3 -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve(strict=True))' "$1"; }
input_path=$(resolve_path "$1")
scene_path=$(resolve_path "$2")
output_name=$(basename "$3")
mkdir -p "$(dirname "$3")"
output_dir=$(resolve_path "$(dirname "$3")")
image_name=${MOLSTAR_RENDER_IMAGE:-wiki-molstar-renderer:5.12.0}
image_id=$(docker image inspect "$image_name" --format '{{.Id}}')
image_repo_digests=$(docker image inspect "$image_name" --format '{{json .RepoDigests}}')
docker run --rm --init \
    --network=none --cpus=4 --memory=8g --memory-swap=8g --pids-limit=256 \
    --read-only --cap-drop=ALL --security-opt=no-new-privileges \
    --tmpfs /tmp:rw,nosuid,nodev,size=512m --shm-size=256m \
    --user "$(id -u):$(id -g)" \
    --env XDG_CACHE_HOME=/tmp --env MESA_SHADER_CACHE_DISABLE=true \
    --env "RENDER_IMAGE_ID=$image_id" \
    --env "RENDER_IMAGE_REPO_DIGESTS=$image_repo_digests" \
    --env 'RENDER_LIMITS={"network":"none","cpus":4,"memoryBytes":8589934592,"memorySwapBytes":8589934592,"pids":256,"rootFilesystem":"read-only","tmpfsMiB":512,"sharedMemoryMiB":256,"capabilities":"none","noNewPrivileges":true,"init":true}' \
    --mount "type=bind,src=$input_path,dst=/input/structure.cif,readonly" \
    --mount "type=bind,src=$scene_path,dst=/input/scene.json,readonly" \
    --mount "type=bind,src=$output_dir,dst=/output" \
    "$image_id" /input/structure.cif /input/scene.json "/output/$output_name"
