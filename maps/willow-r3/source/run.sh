#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
label="$1"; phase="$2"
data="${TERRA_DATA:-$PWD}"
dir="$data/runtime/$label"
export REEF_SOURCE="$data/sectors/$label.json" REEF_PHASE="$phase" REEF_OPTICS=1
export XDG_DATA_HOME="$dir/data" XDG_CACHE_HOME="$dir/cache" XDG_CONFIG_HOME="$dir/config"
export STRATA_EVIDENCE="$data/evidence/$label" STRATA_REPORT="$data/evidence/$label/$phase.json"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$STRATA_EVIDENCE"
extra=(--headless --audio-driver Dummy)
if [[ "$phase" == capture* ]]; then extra=(--rendering-method gl_compatibility --audio-driver Dummy); fi
exec timeout 410 "${GODOT:-godot}" "${extra[@]}" --path "${ENGINE_PROJECT:-$PWD/../strata-techn0006/engine/godot}" --script "$PWD/witness.gd"
