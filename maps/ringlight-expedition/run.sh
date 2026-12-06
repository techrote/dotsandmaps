#!/bin/bash
set -eu
cd "$(dirname "$0")"
n="${1:-reopen}"; profile="${2:-runtime}"
export REEF_PHASE="$n" REEF_SOURCE="$PWD/source.json" STRATA_EVIDENCE="$PWD/evidence-$profile" STRATA_REPORT="$PWD/evidence-$profile/$n.json"
export XDG_DATA_HOME="$PWD/$profile/data" XDG_CACHE_HOME="$PWD/$profile/cache" XDG_CONFIG_HOME="$PWD/$profile/config"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$STRATA_EVIDENCE"
extra=(--headless)
if [ "$n" = blockout ]; then export REEF_SOURCE="$PWD/blockout.json"; fi
if [ "$n" = capture ]; then extra=(--rendering-method gl_compatibility --audio-driver Dummy); fi
engine="${ENGINE_PROJECT:-$PWD/../strata-techn0006/engine/godot}"
exec timeout 280 "${GODOT:-godot}" "${extra[@]}" --path "$engine" --script "$PWD/witness.gd"
