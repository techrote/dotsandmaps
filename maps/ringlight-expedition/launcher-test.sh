#!/bin/bash
# Reopen the exact distributable saves and measure live presenter layer registration.
set -eu
h="$(cd "$(dirname "$0")" && pwd)"
w="$h"
e="${ENGINE_PROJECT:-$w/../strata-techn0006/engine/godot}"
zip="$w/ringlight-expedition-windows.zip"
qa="$w/launcher-qa"
export XDG_DATA_HOME="$qa/user data" XDG_CONFIG_HOME="$qa/config" XDG_CACHE_HOME="$qa/cache"
dest="$XDG_DATA_HOME/godot/app_userdata/Cyber Sand Reference Sandbox/workbench"
mkdir -p "$dest" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME"
unzip -jo "$zip" 'setup-*.json' -d "$dest" >/dev/null
unzip -jo "$zip" launch-portrait.gd -d "$qa" >/dev/null
for p in "$dest"/setup-*.json; do
  b="$(basename "$p" .json)"; label="${b#setup-}"
  timeout 110 godot --headless --audio-driver Dummy --path "$e" --script "$qa/launch-portrait.gd" -- --portrait "$label" --check-only --verify-static-pan >"$qa/$label.log" 2>&1 || { tail -35 "$qa/$label.log"; exit 1; }
  grep -E '^PORTRAIT READY|^STATIC LAYER PAN' "$qa/$label.log"
done
