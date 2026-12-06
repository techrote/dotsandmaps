# Slot 01 replacement · native GEN recipe A/B

Spillway Relay is archived unchanged and is not the active slot. No
Interlaced Viaduct or Rosework Gatehouse were used. These are two source
candidates for the same single map, not two maps being built in parallel.

## Question
At the same deterministic seed and scale, does a block-and-suspension mix
preserve more usable open space than the more ornate frame-and-typology mix?
Wanted: two interior flight choices with authentic architecture from GEN,
and discrete seams that in-game Acid can open without hand-drawing buildings.

## Exact inputs and independent readback
Stock Architectural Generator on pinned CyberSand Strata 004
`3af38ea9635445c4e415fef8acd688859fd26649`. 2048×2048, seed 681107, origin
(0,0), zone 128, corridor 12, doors/windows on,
tunnels off. Both source outputs have 256 native source receipts.

- A: Interlock Brutalism 48%, Suspended Arcology 32%, Metabolist Spine 20%.
- B: Cathedral Megaframe 48%, Seeded Typology Megablock 32%, Megatruss Station 20%.
- A has 973,803 native occupied cells. B has 1,695,604.
- Screening for 32 cells of nearest-occupied distance, A has 885,318
  available cells in 87 separate components; the largest is 240,954. B
  has 138,251 in 60 components; the largest is only 5,093. Huge play-space
  components in A still do not prove two usable routes or borders.
- Exact non-overlapping row/column-span compression required 7,010
  rectangles for A, 38,192 for B. B exceeds the demonstrated 32,768
  material-rectangle path, not the capacity of stock GEN or the cell plane.
  Native image QA uses the stock generated-source path, so no rectangle
  approximation is substituted for B. B remains a good source of compact
  architectural crop candidates.

## Next map gate
Preserve the accepted GEN seed/plane under a distinct backup before any
change. Use stock GEN donor cells and native Paste. Test contained native
Acid on actual load-bearing seams before committing any cut, then trim
only leftover Acid and genuine detached specks. Bake, round-trip, and fly
the results if the route actually opens. Do not treat a flat palette,
distance-transform threshold, or an ImageGen visual as proof of clearance.

## Decision and art direction
**Advance A as “Hanging Gate” (working name), retain B only as a donor.**
The matched native views confirm why A suits flying: suspended rooms
open over genuinely broad western air while the right elevator spines
give a distinct ascent landmark. B's array of pointed arches fills
too much of the long route, but one complete gate bay at an actual
deck attachment can create a singular station landmark.

Both GEN outputs were accepted headlessly via the stock form. A was also
installed and independently read back via the stock graphical GEN path.
B timed out when requesting a second preview immediately in that same
graphical session. The separate full-plane path recovered B for visual
comparison without reauthoring any cell; both this native A control run
and B donor run read back the exact generator bytes (13 and 12 checks).
The named CYSSTRAT A control is saved as
`slot01-renewal-gen-control-a` (SHA-256
`83baa223dc2be7fb7a4235c614481e54fcdc896070d6341a55e696a1f6454e6b`).
No Arcadelander route or playable deliverable is claimed at this stage.

ImageGen inputs were the native A overview and detail crops plus the
user's textured material atlas (SHA-256
`f5b3b2952dc1d8779fed91eb063bd4380bde56beb3f32162c04dc2d7234a4aea`).
The reference study (`58d4c7f7979b21e2f61472f649519fce553a5c364cd10c8082de1fab82f5398b`)
suggests one inset arch at a real load-bearing join, sparing attached
amber fixtures, and a lower broken slope whose asymmetry warms the
otherwise rigid elevation. It is not a repaint, proposed collision
geometry, or replacement for the donor. Keep atlas authority: 058
Reinforced Concrete for structural patchwork, 117 Bare Iron on long
runs, 065 Rusted Steel restricted to true seam accents, 062 Steel
Plate as ledges and 121 Frosted Glass only where its occupied footprint
does not cut a route. Render B's 098 Marble and 119 Brass Panel under
the real shader rather than assuming marble or brass colors behave like
lights. Reduce the painting's repeated rails and exaggerated glow.


## A/gen-settings.json

```json
{
	"automatic_doors": true,
	"automatic_tunnels": false,
	"automatic_windows": true,
	"corridor_width": 12,
	"extent": [
		2048,
		2048
	],
	"format": "cybersand.architectural-project",
	"origin": [
		0,
		0
	],
	"planner": "connected-hilbert-v1",
	"seed": 681107,
	"styles": [
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 10,
					"floor_height": 72,
					"room_size": 80,
					"shaft_width": 0,
					"wall_thickness": 3
				},
				"id": "interlock-brutalism",
				"materials": {
					"floor": 114,
					"wall": 62,
					"window": 121
				},
				"module": "interlock_brutalism",
				"module_version": 1,
				"name": "Interlock Brutalism",
				"theme": "industrial",
				"version": 1
			},
			"share": 48.0
		},
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 10,
					"floor_height": 72,
					"room_size": 80,
					"shaft_width": 0,
					"wall_thickness": 3
				},
				"id": "suspended-arcology",
				"materials": {
					"floor": 65,
					"wall": 58,
					"window": 121
				},
				"module": "suspended_arcology",
				"module_version": 1,
				"name": "Suspended Arcology",
				"theme": "industrial",
				"version": 1
			},
			"share": 32.0
		},
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 10,
					"floor_height": 88,
					"room_size": 96,
					"shaft_width": 0,
					"wall_thickness": 3
				},
				"id": "metabolist-spine",
				"materials": {
					"floor": 65,
					"wall": 58,
					"window": 121
				},
				"module": "metabolist_spine",
				"module_version": 1,
				"name": "Metabolist Spine",
				"theme": "industrial",
				"version": 1
			},
			"share": 20.0
		}
	],
	"version": 1,
	"zone_scale": 128
}
```

## B/gen-settings.json

```json
{
	"automatic_doors": true,
	"automatic_tunnels": false,
	"automatic_windows": true,
	"corridor_width": 12,
	"extent": [
		2048,
		2048
	],
	"format": "cybersand.architectural-project",
	"origin": [
		0,
		0
	],
	"planner": "connected-hilbert-v1",
	"seed": 681107,
	"styles": [
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 12,
					"floor_height": 96,
					"room_size": 72,
					"shaft_width": 0,
					"wall_thickness": 5
				},
				"id": "cathedral-megaframe",
				"materials": {
					"floor": 119,
					"wall": 98,
					"window": 121
				},
				"module": "cathedral_megaframe",
				"module_version": 1,
				"name": "Cathedral Megaframe",
				"theme": "ruins",
				"version": 1
			},
			"share": 48.0
		},
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 12,
					"floor_height": 64,
					"room_size": 96,
					"shaft_width": 0,
					"wall_thickness": 4
				},
				"id": "seeded-typology-megablock",
				"materials": {
					"floor": 62,
					"wall": 58,
					"window": 121
				},
				"module": "seeded_typology_megablock",
				"module_version": 1,
				"name": "Seeded Typology Megablock",
				"theme": "industrial",
				"version": 1
			},
			"share": 32.0
		},
		{
			"enabled": true,
			"preset": {
				"apertures": {},
				"deterioration": 0.0,
				"format": "cybersand.architectural-style",
				"geometry": {
					"door_width": 10,
					"floor_height": 96,
					"room_size": 64,
					"shaft_width": 0,
					"wall_thickness": 3
				},
				"id": "megatruss-station",
				"materials": {
					"floor": 65,
					"wall": 58,
					"window": 121
				},
				"module": "megatruss_station",
				"module_version": 1,
				"name": "Megatruss Station",
				"theme": "industrial",
				"version": 1
			},
			"share": 20.0
		}
	],
	"version": 1,
	"zone_scale": 128
}
```

## comparison.json

```json
{
  "A": {
    "receipts": {
      "attempt": "A",
      "hash": "ea996c338478a22ddfb7ae44ec639b2f0d90736e705d87d46e52b80dfd6ef940",
      "receipts": 256,
      "recipe": "b79566ed192d932dd1691b9d2747f32dbdeb16912fcae407e21405867b109e45",
      "source_revision": "3af38ea9635445c4e415fef8acd688859fd26649",
      "status": "Verified native proposal \u00b7 2048x2048 \u00b7 973803 nonempty cells \u00b7 256 source receipts \u00b7 15.59s to preview. Install replaces unsaved work."
    },
    "native_mat8_sha256": "ea996c338478a22ddfb7ae44ec639b2f0d90736e705d87d46e52b80dfd6ef940",
    "rectangles": 7010,
    "materials": {
      "0": 3220501,
      "58": 101294,
      "62": 349673,
      "65": 186296,
      "114": 173781,
      "121": 162759
    },
    "air_clearance_components": {
      "16": {
        "components": 220,
        "largest": 326587,
        "total": 1642123
      },
      "24": {
        "components": 106,
        "largest": 287667,
        "total": 1213572
      },
      "32": {
        "components": 87,
        "largest": 240954,
        "total": 885318
      },
      "40": {
        "components": 59,
        "largest": 203135,
        "total": 641475
      }
    }
  },
  "B": {
    "receipts": {
      "attempt": "B",
      "hash": "62a2b3500f82f07b793450880651fdb5f969a4b303c3dc86fe4ca0f116ef8578",
      "receipts": 256,
      "recipe": "3a29d04e857789ebecbe9a06668f7b1c469b4f364e93557107830d629d67203c",
      "source_revision": "3af38ea9635445c4e415fef8acd688859fd26649",
      "status": "Verified native proposal \u00b7 2048x2048 \u00b7 1695604 nonempty cells \u00b7 256 source receipts \u00b7 15.32s to preview. Install replaces unsaved work."
    },
    "native_mat8_sha256": "62a2b3500f82f07b793450880651fdb5f969a4b303c3dc86fe4ca0f116ef8578",
    "rectangles": 38192,
    "materials": {
      "0": 2498700,
      "58": 195326,
      "62": 378976,
      "65": 166622,
      "98": 502936,
      "119": 327921,
      "121": 123823
    },
    "air_clearance_components": {
      "16": {
        "components": 306,
        "largest": 14188,
        "total": 586980
      },
      "24": {
        "components": 134,
        "largest": 8909,
        "total": 305874
      },
      "32": {
        "components": 60,
        "largest": 5093,
        "total": 138251
      },
      "40": {
        "components": 51,
        "largest": 1862,
        "total": 38267
      }
    }
  }
}
```

## native/receipt-with-hashes.json

```json
{
  "framebuffers": {
    "A-full": {
      "content_scale_factor": 1.0,
      "crop": [
        411,
        163,
        658,
        657
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "5c75b3be0ad031b48793ea49dd9529ead4b6d1a17c90fa5260169fb1b4461351"
    },
    "A-spillway": {
      "content_scale_factor": 1.0,
      "crop": [
        293,
        163,
        895,
        657
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "666565bfbe99fb226dd79d4b340dc4110e4d8e38b00014e86e5e79ceca190277"
    },
    "A-transition": {
      "content_scale_factor": 1.0,
      "crop": [
        334,
        163,
        811,
        657
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "249748036e5372cd4f18b63ee1ce1904d444c76f7755d1271d94308a60a80dab"
    },
    "B-full": {
      "content_scale_factor": 1.0,
      "crop": [
        403,
        146,
        674,
        673
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "cd561c97401e2a61c5443acf6e5b853695c9e60b631bfc3902b0b7f2f2db53e7"
    },
    "B-spillway": {
      "content_scale_factor": 1.0,
      "crop": [
        282,
        146,
        917,
        673
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "658759597b54e3beac3fa1d3165d5eca07b5228f1135a76e7bd0da27361465c7"
    },
    "B-transition": {
      "content_scale_factor": 1.0,
      "crop": [
        324,
        146,
        831,
        673
      ],
      "pixels": [
        1480,
        832
      ],
      "window_size": [
        1480,
        850
      ],
      "raw_sha256": "5cd19c841f969bdae91f56f57406d238e8a35f74ad7f4284d68595f37dbef0aa"
    }
  },
  "cases": {
    "A": {
      "native_owner": {
        "actor_body_ids": [],
        "actor_session_id": "0",
        "native_tick": 0,
        "physical_epoch": 0,
        "rapier_tick": 0,
        "worker_id": "-9223371940201232674",
        "world_generation": 3
      },
      "saved_bytes": 8390439,
      "saved_sha": "83baa223dc2be7fb7a4235c614481e54fcdc896070d6341a55e696a1f6454e6b",
      "sha_le16": "b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727",
      "sha_mat8": "ea996c338478a22ddfb7ae44ec639b2f0d90736e705d87d46e52b80dfd6ef940"
    },
    "B": {
      "native_owner": {
        "actor_body_ids": [],
        "actor_session_id": "0",
        "native_tick": 0,
        "physical_epoch": 0,
        "rapier_tick": 0,
        "worker_id": "-9223371940201232674",
        "world_generation": 3
      },
      "sha_le16": "57dde92b47c747b3d56b247b7bd8bddf112722cb0af971659331af1737acfd28",
      "sha_mat8": "62a2b3500f82f07b793450880651fdb5f969a4b303c3dc86fe4ca0f116ef8578"
    }
  },
  "checks": 25,
  "failures": []
}
```

## gen.gd

```gdscript
extends "res://tests/test_architectural_generator.gd"

func run() -> void:
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench;dialog=wb._generated_dialog
	for c:SpinBox in wb._extent:c.value=512
	if not await until(installed,"Workbench ready"):quit(1);return
	var p:Dictionary=Project.default_project()
	p.automatic_tunnels=false
	p.extent=[2048,2048];p.zone_scale=128;p.seed=681107
	p.styles=[]
	var recipes:Dictionary={
		"A":[["interlock-brutalism",48.0,true],["suspended-arcology",32.0,true],["metabolist-spine",20.0,true]],
		"B":[["cathedral-megaframe",48.0,true],["seeded-typology-megablock",32.0,true],["megatruss-station",20.0,true]]}
	for row:Array in recipes[OS.get_environment("GEN_CASE")]:
		var preset:Array=Project.builtin_presets().filter(func(x:Dictionary)->bool:return x.id==row[0])
		if not check(preset.size()==1,"preset "+str(row[0])):quit(1);return
		p.styles.append({"enabled":row[2],"share":row[1],"preset":preset[0]})
	dialog.open_new()
	dialog._architecture_button.pressed.emit()
	var panel:ConfirmationDialog=dialog._architecture
	if not check(panel.set_project(p),"new 2048 mix loaded into the real form"):quit(1);return
	panel._apply()
	if not await until(func()->bool:return dialog._phase in ["ready","failed"],"generated"):quit(1);return
	if not check(dialog._phase=="ready",dialog._status.text):quit(1);return
	var packet:Dictionary=dialog._ready_packet
	Image.create_from_data(2048,2048,false,Image.FORMAT_RGBA8,dialog._pixels).save_png(output_dir().path_join("preview.png"))
	var f:=FileAccess.open(output_dir().path_join("native.mat8"),FileAccess.WRITE)
	f.store_buffer(packet.cells);f.close()
	write_json("gen-settings.json",p)
	write_json("receipt.json",{"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","attempt":OS.get_environment("GEN_CASE"),"hash":packet.sha256,"recipe":packet.recipe_sha256,"receipts":packet.receipt_hashes.size(),"status":dialog._status.text})
	print("GEN: ",dialog._status.text)
	quit()
```

## generate.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../.." && pwd)"
cd "$root"
if [[ "${RENEWAL_LOCK_HELD:-}" != 1 ]]; then
 exec 9>gen-last8-pack/.active-map.lock
 flock -n 9
fi
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
export CYBERSAND_SOURCE_REVISION=3af38ea9635445c4e415fef8acd688859fd26649
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME"
for case in A B;do
 export GEN_CASE="$case" CYBERSAND_ARCHITECTURE_OUTPUT="$P/$case"
 mkdir -p "$CYBERSAND_ARCHITECTURE_OUTPUT"
 timeout 210 godot --headless --path "$root/strata-techn0006/engine/godot" --script "$P/gen.gd" >"$P/logs/gen-$case.log" 2>&1
done
```

## capture-baseline.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"
const SIDE:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase="slot01-native-recipes"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE").path_join("baseline")
	var base:=OS.get_environment("PROBE_DATA")
	record={"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","cases":{}}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench bootstraps",70000):finish();return
	strata=wb.ensure_strata()
	for k:String in ["A"]:
		var expected:=FileAccess.get_file_as_bytes(base.path_join(k+"/native.mat8"))
		var exp:=PackedByteArray();exp.resize(expected.size()*2)
		for i:int in expected.size():exp.encode_u16(i*2,expected[i])
		var baseline:Dictionary={"schema":1,"extent":SIDE,"cells":exp,"sha256":digest(exp)}
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),SIDE)
		var doc:=Document.default_document(SIDE);doc.presentation.enabled=false
		if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"native baseline admits "+k):finish();return
		if not await until(func()->bool:return settled() and strata.has_document(),"ordinary full-plane admission "+k,90000):finish();return
		var data:=await play_bytes()
		if not check(data==exp,"live stored material cells equal exact generator plane "+k):finish();return
		record.cases[k]={"sha_mat8":digest(expected),"sha_le16":digest(data),"native_owner":play_identity()}
		if k=="A":
			wb._name.text="slot01-renewal-gen-control-a"
			if not check(wb.save_setup(),"freeze distinct editable GEN A control"):finish();return
			var name:=ProjectSettings.globalize_path("user://workbench/setup-slot01-renewal-gen-control-a.json")
			record.cases[k]["saved_sha"]=FileAccess.get_sha256(name)
			record.cases[k]["saved_bytes"]=FileAccess.get_file_as_bytes(name).size()
		await plot(k+"-full",Vector2.ZERO,SIDE)
		await plot(k+"-transition",Vector2(416,320),Vector2i(1024,830))
		await plot(k+"-spillway",Vector2(780,1072),Vector2i(980,720))
	finish()
func plot(name:String,origin:Vector2,extent:Vector2i)->void:
	wb._camera.select(0);wb._set_view(origin,extent)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]
```

## compare.py

```python
"""Native plane inputs for two GEN recipes on the same production slot."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.ndimage import label, distance_transform_edt
p=Path(__file__).resolve().parent
def rect_runs(grid):
    active={};out=[]
    for y,r in enumerate(grid):
        splits=np.flatnonzero(np.r_[True,r[1:]!=r[:-1],True])
        next_row={}
        for l,h in zip(splits[:-1],splits[1:]):
            if r[l]:
                k=(int(l),int(h),int(r[l]));next_row[k]=active.get(k,y)
        for (l,h,m),a in active.items():
            if (l,h,m) not in next_row:out.append([l,a,h-l,y-a,m])
        active=next_row
    for (l,h,m),a in active.items():out.append([l,a,h-l,2048-a,m])
    return sorted(out,key=lambda x:(x[1],x[0],x[4]))
out={}
for case in "AB":
    folder=p/case
    raw=(folder/'native.mat8').read_bytes()
    a=np.frombuffer(raw,dtype=np.uint8).reshape(2048,2048)
    r=rect_runs(a)
    air=a==0
    d=distance_transform_edt(air)
    h={}
    for rad in (16,24,32,40):
        q,nn=label(d>=rad)
        counts=np.bincount(q.flatten())[1:]
        h[rad]=dict(components=nn,largest=int(counts.max(initial=0)),total=int(counts.sum()))
    materials={int(k):int(v) for k,v in zip(*np.unique(a,return_counts=True))}
    out[case]={'receipts':json.loads((folder/'receipt.json').read_text()),'native_mat8_sha256':sha256(raw).hexdigest(),
               'rectangles':len(r),'materials':materials,'air_clearance_components':h}
    if len(r)>=32768:continue  # GEN uses a separate full-plane admission path.
    (p/(case+'-probe.json')).write_text(json.dumps({'edits':r,'sha':sha256(a.astype('<u2').tobytes()).hexdigest()},separators=(',',':')))
(p/'comparison.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:(v['rectangles'],v['materials'],v['air_clearance_components'][32]) for k,v in out.items()})
```

## render-baseline.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../.." && pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -w 500 9
python "$P/compare.py" >"$P/logs/compare.log"
export PROBE_DATA="$P" STRATA_REPORT="$P/native/baseline-receipt.json" STRATA_EVIDENCE="$P/native" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY=102
export XDG_CONFIG_HOME="$P/profile/config" XDG_CACHE_HOME="$P/profile/cache" XDG_DATA_HOME="$P/profile/data"
timeout 250 bash pilot-work/common/with-display.sh godot --rendering-method gl_compatibility --max-fps 60 --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/capture-baseline.gd" >"$P/logs/render-baseline.log" 2>&1
```
