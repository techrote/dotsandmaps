# District Arcology: Department of Consequences

Four independently generated, editable **2048×2048** CyberSand Workbench maps. Native `district_grammar` / District Arcology generates every baseline cell using the real engine example. The seeds are 161803, 162521, 165600, and 170910. Hand-authored shafts, viewing routes, exhibits, warning plates, and staged material inserts change the baseline. About 84% of the initially occupied generated Play cells remain exact on all four. The unmodified GEN silhouette is also retained separately; Play-only Comfort is the default.

| Map | Single trigger | Native reaction |
|---|---|---|
| False Alarm | Erase a small glass gate | Water strikes Lava, vents Steam, and leaves Stone. |
| Executive Laundry | Paint one small Acid spot into the dye hopper | Acid chews a one-cell Wood floor; it begins intact after the brush. Sand then rains into the drum. |
| Performance Review | One Fire brush at the end of the inbox conveyor | Fire crosses the entire prepared game-material train. This produces Fire and Smoke, not a structural blast or impulse. |
| Board Meeting | One shove to the first Rapier barrel | Barrel-to-barrel contact punts a director off its shelf. Nobody is teleported and no follow-up forces are programmed. |

Extract the delivered ZIP directly inside the [matching Strata 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278). Double-click one numbered BAT, then click the trigger at the bottom of the view. **Follow Arcadelander** switches back to the ordinary pilot camera. Reopen the BAT to reset; a pre-existing different save is never overwritten. The package opens on the armed exhibit rather than anywhere in the surrounding grid.

## Reproduce

Pinned CyberSand source `3af38ea9635445c4e415fef8acd688859fd26649`. Native verification was on Godot 4.7.2 / Rapier2D 0.35.2, Linux. Windows BAT execution itself was not tested. Engine source is unmodified; the launcher has an external helper for one edit or one initial impulse.

Run in this folder with the pinned, imported Godot app in `ENGINE_PROJECT`. Python needs NumPy and Pillow.

```sh
mkdir -p raw sectors evidence release
ARC_DATA="$PWD" godot --headless --path "$ENGINE_PROJECT" --script "$PWD/gen.gd"
python build.py
for slug in false-alarm executive-laundry performance-review board-meeting; do
  ./run.sh "district-$slug" create
  ./run.sh "district-$slug" control
  ./run.sh "district-$slug" releasecheck
done
python package.py
```

The headless witness reads authoritative material bytes through the Workbench publication contract. The no-trigger control is a separate reload, not a hand-edited after-image. Passing fixtures do not imply every off-route room was flown.
