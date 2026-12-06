#!/bin/bash
set -eu
if [[ $# -lt 2 ]]; then echo "Usage: audit-one.sh path/to/setup-name.json output-dir [powder-ids] [liquid-ids] [require-usable-0-or-1]"; exit 2; fi
save="$(realpath "$1")"
o="$(realpath -m "$2")"
here="$(cd "$(dirname "$0")" && pwd)"
label="$(basename "$save" .json)"
export LIVING_LABEL="${label#setup-}" LIVING_POWDERS="${3:-2}" LIVING_LIQUIDS="${4:-3}" LIVING_EXPECT_EQUIPMENT="${5:-1}"
export XDG_DATA_HOME="$o/data" XDG_CONFIG_HOME="$o/config" XDG_CACHE_HOME="$o/cache" STRATA_REPORT="$o/receipt.json"
dest="$XDG_DATA_HOME/godot/app_userdata/Cyber Sand Reference Sandbox/workbench"
mkdir -p "$dest" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME"
cp "$save" "$dest/$label.json"
exec timeout 140 godot --headless --audio-driver Dummy --path "${ENGINE_PROJECT:-$here/../../strata-techn0006/engine/godot}" --script "$here/audit-living.gd"
