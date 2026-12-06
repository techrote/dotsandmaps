# Ultrawide Landscapes

Three independent landscapes built after the portrait workshop. Arcadelander (Vector Rush) is the starting craft. All use native 4:1 STRATA with **camera-relative parallax disabled**, not flattened illustrations.

Each lane credited several actual [Sandmapreference catalogue](https://techrote.github.io/sandmapsreference/) images, made a photocollage from those source pixels, and used that collage as an ImageGen reference. The resulting paintovers are mood, material, silhouette and landmark studies. The playable routes were designed independently, and the images are not rasterized into Play collision. Every package keeps those evidence classes separate.

[Comparison board: collage → ImageGen → actual Workbench](../../media/ultrawide-process-board.jpg) · [Exact launcher and static layer checks](launcher-native-checks.txt)

## Open a map

Use the matching [Strata Worldgen 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at CyberSand revision `3af38ea9635445c4e415fef8acd688859fd26649`. Extract the [double-click ZIP](../../packs/ultrawide-landscapes-launchers.zip) into its own folder inside the evaluator. Open the map's BAT and press **P** when ready. Nothing overwrites a different save with the same name.

Stock Vector Rush controls in this evaluator: **W/Space** thrust, **A/D or Q/E** rotate, **S** reverse thrust, **Shift** airbrake and **C** damped/drift mode. Keep the damped mode for a first look and brake early at docks. See each lane's guide; the input witnesses use stock actuator paths, not an autopilot that ships in the map.

The source-matched runtime tests and screenshots are from Linux Workbench. Windows BAT execution and human piloting feel are not qualified. The layer-registration probe compares the active presentation transforms during several camera positions, not an assertion about subjective comfort or all possible motion settings.

## Editable map packages

| Map | Canvas | Native route evidence | Files |
| --- | --- | --- | --- |
| Salt Antler Delta | 2048×512 | Dry ridge and sheltered tidal channel, low pullout/relaunch, both settled east docks; Water and Sand stayed in their catches | [Editable archive](../../packs/landscape-delta.zip) · [Workbench frame](../../media/landscape-delta.jpg) |
| Frostbraid Outwash | 2048×512 | Calm Ridge 11/11 and Scree & Meltwater 14/14, both near-rest at east dock, native Water/Brine confluence | [Editable archive](../../packs/landscape-glacial.zip) · [Workbench frame](../../media/landscape-glacial.jpg) |
| Nacre Breakwater | 2048×512 | Outward shelf / low arch return, both docks and mounted capsule; 22/22 on identical Play + pilot configuration before static rear optical polish | [Editable archive](../../packs/landscape-reef.zip) · [Workbench frame](../../media/landscape-reef.jpg) |
