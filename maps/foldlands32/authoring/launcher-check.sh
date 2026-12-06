#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
exe="${GODOT:-godot}"
project="${ENGINE_PROJECT:-$PWD/../strata-techn0006/engine/godot}"
zip="$PWD/release/foldlands32-strata004-windows.zip"
out="$PWD/release/evidence/launcher"
mkdir -p "$out"
for label in "$@"; do
 root="$PWD/launcher-check/$label"
 export XDG_DATA_HOME="$root/data" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/config"
 dest="$XDG_DATA_HOME/godot/app_userdata/Cyber Sand Reference Sandbox/workbench"
 mkdir -p "$dest" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME"
 unzip -jo "$zip" "setup-$label.json" -d "$dest" >/dev/null
 unzip -jo "$zip" launch-portrait.gd -d "$root" >/dev/null
 timeout 185 "$exe" --headless --audio-driver Dummy --path "$project" --script "$root/launch-portrait.gd" -- --portrait "$label" --check-only --verify-static-pan > "$out/$label.log" 2>&1
 grep -E '^PORTRAIT READY:|^STATIC LAYER PAN:' "$out/$label.log"
done
