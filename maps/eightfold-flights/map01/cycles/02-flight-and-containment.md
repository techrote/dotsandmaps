# Spillway Relay · first basin flight and containment checkpoint

The exact named draft from the [basin construction checkpoint](02-native-basin.md)
was loaded again from its saved CYSSTRAT in two fresh Linux Workbench
processes. Terrain readback matched before each flight. The stock
Arcadelander received normal Workbench inputs through its real controller;
no teleport, physics override, synthetic collision or separate simulation.

| Route | Gates reached | Rapier ticks of flight | Water cells before → after | Water outside basin bounds | Sand cells |
|---|---:|---:|---:|---:|---:|
| Lower spillway | 21/21 | 5,256 | 12,295 → 12,295 | 0 | 400 → 400 |
| Upper gantry | 16/16 | 3,809 | 12,295 → 12,295 | 0 | 400 → 400 |

23 native assertions passed per route. The basin was not deliberately
breached or subjected to external forcing; this demonstrates normal
flight with settled materials, not resistance to player-made damage.
Static screen also found no connecting void below y=1518 outside the
containment envelope, using four-connected empty/water/sand cells and no
horizontal limit. The route endpoint is a flown gate, not a dock or a
landed berth. Actual Windows launch is not qualified here.

Next: ground the underside ribs in existing tower geometry, distinguish
the dry inspection shelf, make the opening less repetitive, and add useful
opt-in STRATA planes without sacrificing the Comfort default. Add a
physical destination/berth, and rerun both routes against the next exact
save. Preserve this draft as the control rather than overwriting it.


## spillway receipt

```json
{
	"checks": 23,
	"completed": true,
	"display": "headless",
	"end_world": [
		1862.47741699219,
		922.163024902344
	],
	"failures": [],
	"generator_hash": "0e56ca62aaf58d6cfc778e7be84de50279f37049ad88b82f2804d15b5aecb46c",
	"godot": "4.7.2-stable (official)",
	"liquids_after": {
		"outside_cistern": 0,
		"sand": 400,
		"surface": 1578,
		"water": 12295
	},
	"liquids_before": {
		"outside_cistern": 0,
		"sand": 400,
		"surface": 1578,
		"water": 12295
	},
	"material_clearance": {
		"gantry": 36.77,
		"spillway": 46.53
	},
	"phase": "spillway",
	"revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"route": {
		"expected": 21,
		"reached": [
			{
				"i": 1,
				"observed": [
					267.204956054688,
					296.714813232422
				],
				"target": [
					285.0,
					297.0
				],
				"tick": 229
			},
			{
				"i": 2,
				"observed": [
					434.545349121094,
					333.341125488281
				],
				"target": [
					452.0,
					331.0
				],
				"tick": 474
			},
			{
				"i": 3,
				"observed": [
					563.870910644531,
					389.058654785156
				],
				"target": [
					581.0,
					394.0
				],
				"tick": 667
			},
			{
				"i": 4,
				"observed": [
					678.955261230469,
					478.8037109375
				],
				"target": [
					674.0,
					496.0
				],
				"tick": 896
			},
			{
				"i": 5,
				"observed": [
					782.795776367188,
					564.561218261719
				],
				"target": [
					799.0,
					572.0
				],
				"tick": 1107
			},
			{
				"i": 6,
				"observed": [
					876.070739746094,
					696.590576171875
				],
				"target": [
					873.0,
					714.0
				],
				"tick": 1422
			},
			{
				"i": 7,
				"observed": [
					801.818664550781,
					827.608154296875
				],
				"target": [
					806.0,
					845.0
				],
				"tick": 1722
			},
			{
				"i": 8,
				"observed": [
					645.193237304688,
					960.595947265625
				],
				"target": [
					641.0,
					978.0
				],
				"tick": 2026
			},
			{
				"i": 9,
				"observed": [
					528.622863769531,
					1086.3740234375
				],
				"target": [
					535.0,
					1103.0
				],
				"tick": 2315
			},
			{
				"i": 10,
				"observed": [
					543.422241210938,
					1236.04296875
				],
				"target": [
					543.0,
					1254.0
				],
				"tick": 2656
			},
			{
				"i": 11,
				"observed": [
					663.067749023438,
					1351.22497558594
				],
				"target": [
					661.0,
					1369.0
				],
				"tick": 2921
			},
			{
				"i": 12,
				"observed": [
					813.543029785156,
					1453.51525878906
				],
				"target": [
					831.0,
					1455.0
				],
				"tick": 3183
			},
			{
				"i": 13,
				"observed": [
					1049.07763671875,
					1491.53845214844
				],
				"target": [
					1067.0,
					1490.0
				],
				"tick": 3518
			},
			{
				"i": 14,
				"observed": [
					1233.32006835938,
					1463.12951660156
				],
				"target": [
					1251.0,
					1465.0
				],
				"tick": 3802
			},
			{
				"i": 15,
				"observed": [
					1374.87854003906,
					1371.63684082031
				],
				"target": [
					1373.0,
					1354.0
				],
				"tick": 4054
			},
			{
				"i": 16,
				"observed": [
					1466.84191894531,
					1295.64331054688
				],
				"target": [
					1481.0,
					1285.0
				],
				"tick": 4238
			},
			{
				"i": 17,
				"observed": [
					1518.2734375,
					1217.80969238281
				],
				"target": [
					1516.0,
					1200.0
				],
				"tick": 4426
			},
			{
				"i": 18,
				"observed": [
					1572.3212890625,
					1122.44995117188
				],
				"target": [
					1568.0,
					1105.0
				],
				"tick": 4645
			},
			{
				"i": 19,
				"observed": [
					1645.15222167969,
					1028.96875
				],
				"target": [
					1640.0,
					1012.0
				],
				"tick": 4860
			},
			{
				"i": 20,
				"observed": [
					1746.11828613281,
					947.104797363281
				],
				"target": [
					1761.0,
					938.0
				],
				"tick": 5059
			},
			{
				"i": 21,
				"observed": [
					1862.47741699219,
					922.163024902344
				],
				"target": [
					1880.0,
					925.0
				],
				"tick": 5256
			}
		],
		"ticks": 5256
	},
	"spawn_world": [
		145.0,
		299.0
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 88765,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "0a23e30b33a3303a670fef64948ba7d9"
	}
}
```

## gantry receipt

```json
{
	"checks": 23,
	"completed": true,
	"display": "headless",
	"end_world": [
		1862.5458984375,
		922.360412597656
	],
	"failures": [],
	"generator_hash": "0e56ca62aaf58d6cfc778e7be84de50279f37049ad88b82f2804d15b5aecb46c",
	"godot": "4.7.2-stable (official)",
	"liquids_after": {
		"outside_cistern": 0,
		"sand": 400,
		"surface": 1578,
		"water": 12295
	},
	"liquids_before": {
		"outside_cistern": 0,
		"sand": 400,
		"surface": 1578,
		"water": 12295
	},
	"material_clearance": {
		"gantry": 36.77,
		"spillway": 46.53
	},
	"phase": "gantry",
	"revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"route": {
		"expected": 16,
		"reached": [
			{
				"i": 1,
				"observed": [
					267.204956054688,
					296.714813232422
				],
				"target": [
					285.0,
					297.0
				],
				"tick": 229
			},
			{
				"i": 2,
				"observed": [
					434.545349121094,
					333.341125488281
				],
				"target": [
					452.0,
					331.0
				],
				"tick": 474
			},
			{
				"i": 3,
				"observed": [
					563.870910644531,
					389.058654785156
				],
				"target": [
					581.0,
					394.0
				],
				"tick": 667
			},
			{
				"i": 4,
				"observed": [
					678.955261230469,
					478.8037109375
				],
				"target": [
					674.0,
					496.0
				],
				"tick": 896
			},
			{
				"i": 5,
				"observed": [
					782.795776367188,
					564.561218261719
				],
				"target": [
					799.0,
					572.0
				],
				"tick": 1107
			},
			{
				"i": 6,
				"observed": [
					942.039855957031,
					653.847412109375
				],
				"target": [
					959.0,
					658.0
				],
				"tick": 1345
			},
			{
				"i": 7,
				"observed": [
					1099.18054199219,
					750.426574707031
				],
				"target": [
					1106.0,
					767.0
				],
				"tick": 1588
			},
			{
				"i": 8,
				"observed": [
					1238.69738769531,
					886.424438476562
				],
				"target": [
					1232.0,
					903.0
				],
				"tick": 1901
			},
			{
				"i": 9,
				"observed": [
					1321.16552734375,
					1002.77703857422
				],
				"target": [
					1316.0,
					1020.0
				],
				"tick": 2170
			},
			{
				"i": 10,
				"observed": [
					1419.72937011719,
					1099.20666503906
				],
				"target": [
					1425.0,
					1116.0
				],
				"tick": 2395
			},
			{
				"i": 11,
				"observed": [
					1481.51745605469,
					1267.02587890625
				],
				"target": [
					1481.0,
					1285.0
				],
				"tick": 2776
			},
			{
				"i": 12,
				"observed": [
					1517.13745117188,
					1217.90881347656
				],
				"target": [
					1516.0,
					1200.0
				],
				"tick": 2977
			},
			{
				"i": 13,
				"observed": [
					1572.89721679688,
					1121.99035644531
				],
				"target": [
					1568.0,
					1105.0
				],
				"tick": 3199
			},
			{
				"i": 14,
				"observed": [
					1644.78186035156,
					1029.25537109375
				],
				"target": [
					1640.0,
					1012.0
				],
				"tick": 3413
			},
			{
				"i": 15,
				"observed": [
					1745.44055175781,
					946.243530273438
				],
				"target": [
					1761.0,
					938.0
				],
				"tick": 3615
			},
			{
				"i": 16,
				"observed": [
					1862.5458984375,
					922.360412597656
				],
				"target": [
					1880.0,
					925.0
				],
				"tick": 3809
			}
		],
		"ticks": 3809
	},
	"spawn_world": [
		145.0,
		299.0
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 99262,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "30ad07a77168d2413f3ea50cf2613db4"
	}
}
```

## static-containment receipt

```json
{
  "method": "Four-connected open/water/sand component from the basin seed, no horizontal or downstream clamp; static geometry only, not fluid solver.",
  "results": [
    {
      "hypothetical_surface_y": 1578,
      "connected_cells": 12295,
      "outside_native_witness_bounds": 0,
      "bounds": [
        813,
        1578,
        1262,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1568,
      "connected_cells": 17033,
      "outside_native_witness_bounds": 0,
      "bounds": [
        792,
        1568,
        1283,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1558,
      "connected_cells": 21863,
      "outside_native_witness_bounds": 0,
      "bounds": [
        792,
        1558,
        1300,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1548,
      "connected_cells": 26930,
      "outside_native_witness_bounds": 0,
      "bounds": [
        792,
        1548,
        1318,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1538,
      "connected_cells": 32901,
      "outside_native_witness_bounds": 0,
      "bounds": [
        729,
        1538,
        1335,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1528,
      "connected_cells": 39057,
      "outside_native_witness_bounds": 0,
      "bounds": [
        710,
        1528,
        1346,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1518,
      "connected_cells": 45497,
      "outside_native_witness_bounds": 0,
      "bounds": [
        692,
        1518,
        1358,
        1617
      ]
    },
    {
      "hypothetical_surface_y": 1508,
      "connected_cells": 52342,
      "outside_native_witness_bounds": 2769,
      "bounds": [
        686,
        1508,
        1381,
        1617
      ]
    }
  ]
}
```

## Packaged launcher

The exact save extracted from the ZIP was accepted in a clean Linux Workbench profile by the bundled entry script. The script reported `SPILLWAY READY`, the correct CYSSTRAT SHA-256, and an initially paused stock Arcadelander. The Windows BAT itself was not run.
