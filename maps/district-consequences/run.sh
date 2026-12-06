#!/bin/bash
set -eu
cd "$(dirname "$0")"
name="$1"; phase="$2"
arg=(--headless)
if [[ "$phase" == render ]]; then arg=(--rendering-method gl_compatibility --max-fps 60); fi
export ARC_SOURCE="$PWD/sectors/$name.json"
export ARC_PHASE="$phase"
export STRATA_EVIDENCE="$PWD/evidence/$name"
export STRATA_REPORT="$STRATA_EVIDENCE/$phase.json"
R="$PWD/runtime/$name"
export XDG_DATA_HOME="$R/data" XDG_CACHE_HOME="$R/cache" XDG_CONFIG_HOME="$R/config"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$STRATA_EVIDENCE"
exec godot "${arg[@]}" --audio-driver Dummy --path "${ENGINE_PROJECT:-$PWD/../strata-techn0006/engine/godot}" --script "$PWD/witness.gd"
