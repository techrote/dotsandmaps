#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
phase="$1"
export STORM_PHASE="$phase" STORM_SOURCE="$PWD/sectors/stormwell-crossing.json"
export STRATA_EVIDENCE="$PWD/evidence" STRATA_REPORT="$PWD/evidence/$phase.json"
root="$PWD/runtime"
export XDG_DATA_HOME="$root/data" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/config"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$STRATA_EVIDENCE"
arg=(--headless)
if [[ "$phase" == capture ]];then arg=(--rendering-method gl_compatibility --max-fps 65);fi
exec godot "${arg[@]}" --audio-driver Dummy --path "${ENGINE_PROJECT:-$PWD/../strata-techn0006/engine/godot}" --script "$PWD/witness.gd"
