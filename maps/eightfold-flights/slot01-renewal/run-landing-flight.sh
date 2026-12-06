#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../..";pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -w 500 9
export PROBE_DATA="$P" STRATA_EVIDENCE="$P/native/chancel"
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
for route in "${@:-landing}"; do
  export FLIGHT_ROUTE="$route" STRATA_REPORT="$STRATA_EVIDENCE/flight-$route.json"
  timeout 440 godot --headless --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/landing-flight.gd" >"$P/logs/chancel-flight-$route.log" 2>&1
done
