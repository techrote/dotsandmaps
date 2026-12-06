# Slot 01: Arcadelander baseline under the suspended rigs

08:30 UTC workshop, 2026-12-06. Hanging Gate remains the sole active slot. Pinned actual CyberSand source `3af38ea9635445c4e415fef8acd688859fd26649`; Godot 4.7.2 Linux headless native Workbench with Rapier. Input is untouched 2048 native GEN A seed 681107 (Interlock Brutalism 48%, Suspended Arcology 32%, Metabolist Spine 20%; see first selection checkpoint). The two acid cuts were rejected and were not part of this fixture.

Using ordinary stock Arcadelander and host-owned virtual inputs, starting at (60,1810), descended beside the west support, turned east through the lower concourse, and reached the assessment endpoint near (990,1910). A separately reset fresh native World took the same route, climbed the optional pocket at x460 to the (460,1710) gate, then descended and rejoined. 14-pixel gate tolerance. No teleports; inputs change thrust/steering only; no edits written during flight.

| Route | Gates via actual mover | Rapier ticks | Procedural checks | Result |
|---|---:|---:|---:|---|
| Main | 9/9 | 1833 | 16/16 | endpoint (976.09,1911.40) |
| Optional pocket and rejoin | 15/15 | 2893 | 16/16 | endpoint (976.58,1911.53) |

Before and after exact LE16 native material plane SHA-256 in both runs: `b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727`. The check includes exact stored cell readback, ordinary seat selection, flight gates, physics and native time advance, unchanged static terrain, and native teardown. This is evidence that the base route flies, not a release or even an authored playable milestone: no authored material/landmark changes, final berth/exit or landing, save/reopen, live graphical flight, Comfort art review or Windows BAT were tested here. 

Next: use the proven pocket as a distinctive optional destination. Compare a compact untouched GEN donor attached to a real ceiling/shoulder just outside the route envelope, preserve the flying space, and shelter a reward/berth so the excursion reads as intentional. Use stock geometry/control in a matched native crop. Verify mapped approach and rejoin again after every geometry change. Do not resume acid experiments unless the new feature makes a legible geometry case for a bounded cut. Keep all prototype #963 materials out of this pack.

### `stock-flight.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
var spec:Dictionary
var extent:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase=OS.get_environment("FLIGHT_ROUTE")
	scene_id="hanging-gate-stock-control"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	var p:=OS.get_environment("PROBE_DATA")
	spec=JSON.parse_string(FileAccess.get_file_as_string(p.path_join("stock-flight-routes.json")))
	record={"source":"3af38ea9635445c4e415fef8acd688859fd26649","test_only":true}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench starts",90000):finish();return
	strata=wb.ensure_strata()
	var source:=FileAccess.get_file_as_bytes(p.path_join("A/native.mat8"))
	var exp:=PackedByteArray()
	exp.resize(source.size()*2)
	for i:int in source.size():exp.encode_u16(i*2,source[i])
	if not check(digest(exp)=="b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727","identical source GEN A material custody"):finish();return
	var baseline:Dictionary={"schema":1,"extent":extent,"cells":exp,"sha256":digest(exp)}
	var begin:Array=spec.routes[phase][0]
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
	setup.actors=[Setup.instance("arcadelander",1,Vector2(begin[0],begin[1]))]
	setup.selected=1
	setup.next_id=2
	var doc:=Document.default_document(extent);doc.presentation.enabled=false
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"actual native stock terrain loaded"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document() and host.physical_actor_session!=null,"native chosen actor and terrain present",100000):finish();return
	var data:=await play_bytes()
	if not check(data==exp,"exact native stock cells before flight"):finish();return
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"stock Arcadelander seat"):finish();return
	await fly(data)
	finish()

func control(p: Dictionary,target: Vector2,drift_toggle: bool=false, slow: bool=false)->Dictionary:
	var pos: Vector2=p.position
	var v: Vector2=p.linear_velocity
	var drift: bool=p.controller.get("drift",false)
	var max_v:=45.0 if slow else 90.0
	var max_y:=28.0 if slow else 47.0
	var demand:=Vector2(clampf((target.x-pos.x)*.64,-max_v,max_v),clampf((target.y-pos.y)*.72,-max_y,max_y))
	var ax:=(demand.x-v.x)*1.13+v.x*(.14 if drift else 1.4)
	var ay:=(demand.y-v.y)*1.14+v.y*(.12 if drift else 1.4)
	var angle:=wrapf(float(p.rotation),-PI,PI)
	var up:=maxf(4,float(p.gravity)-ay)
	var turn:=clampf(atan2(ax,up),-.87,.87)
	var err:=wrapf(turn-angle,-PI,PI)
	var yaw:=clampf(err*.86-float(p.angular_velocity)*.115,-.56,.56)
	var throttle:=clampf(up/maxf(30,440*maxf(.36,cos(angle))),0,1)
	return {"move":Vector2(yaw,-throttle),"effort":1.0,"primary":false,"auxiliary":drift_toggle}


func fly(data:PackedByteArray)->void:
	var flight:Array=spec.routes[phase].duplicate(true)
	var session:Node=host.physical_actor_session
	var start:=int(session.tick)
	var begin:Vector2=session.workbench_actor_state(1).position
	record.spawn_world=[begin.x,begin.y]
	var i:=1;var reached:=[]
	var mark:=0;var seen:=-1
	var deadline:=Time.get_ticks_msec()+395000
	var target:=Vector2(flight[i][0],flight[i][1])
	host.qualification_action=control(session.workbench_actor_state(1),target,true)
	if not check(wb.toggle_pause(),"ordinary Workbench starts flight"):return
	while Time.get_ticks_msec()<deadline and is_instance_valid(session) and not host.simulation_worker.has_failed():
		await process_frame
		var t:=int(session.tick)-start
		if t==seen:continue
		seen=t
		var state:Dictionary=session.workbench_actor_state(1)
		if state.is_empty():break
		var pos:Vector2=state.position
		host.qualification_action=control(state,target,t>=0 and t<3,true)
		if t%90==0:print("FLIGHT ",phase," ",t," ",target," ",pos," ",state.linear_velocity)
		if pos.distance_to(target)<=14:
			reached.append({"i":i,"tick":t,"target":[target.x,target.y],"observed":[pos.x,pos.y]})
			print("GATE ",phase," ",i," ",t," ",pos)
			i+=1;mark=t
			if i==flight.size():break
			target=Vector2(flight[i][0],flight[i][1])
		if t-mark>900:break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Workbench pauses at route end")
	var end:Vector2=session.workbench_actor_state(1).position
	record.end_world=[end.x,end.y]
	record.route={"expected":flight.size()-1,"reached":reached,"ticks":seen}
	var after:=await play_bytes()
	record.initial_hash=digest(data)
	record.end_hash=digest(after)
	check(data==after,"stock flight leaves the exact static material plane unchanged")
	check(i==flight.size(),"all native route gates reached through actual actor")
	check(seen>60 and play_identity().native_tick>0,"Rapier and material solver advanced together")


```

### `stock-flight-routes.json`

```
{
  "routes": {
    "main": [
      [
        60,
        1810
      ],
      [
        60,
        1880
      ],
      [
        70,
        1930
      ],
      [
        200,
        1950
      ],
      [
        330,
        1950
      ],
      [
        460,
        1930
      ],
      [
        620,
        1930
      ],
      [
        800,
        1930
      ],
      [
        920,
        1920
      ],
      [
        990,
        1910
      ]
    ],
    "pocket": [
      [
        60,
        1810
      ],
      [
        60,
        1880
      ],
      [
        70,
        1930
      ],
      [
        200,
        1950
      ],
      [
        330,
        1950
      ],
      [
        460,
        1930
      ],
      [
        460,
        1870
      ],
      [
        460,
        1810
      ],
      [
        460,
        1750
      ],
      [
        460,
        1710
      ],
      [
        460,
        1810
      ],
      [
        460,
        1900
      ],
      [
        620,
        1930
      ],
      [
        800,
        1930
      ],
      [
        920,
        1920
      ],
      [
        990,
        1910
      ]
    ]
  }
}

```

### `run-stock-flight.sh`

```
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../..";pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -w 500 9
export PROBE_DATA="$P" STRATA_EVIDENCE="$P/native/stockflight"
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
for route in "${@:-main}"; do
  export FLIGHT_ROUTE="$route" STRATA_REPORT="$STRATA_EVIDENCE/$route.json"
  timeout 440 godot --headless --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/stock-flight.gd" >"$P/logs/stock-$route.log" 2>&1
done

```

### `native/stockflight/main.json`

```
{
	"checks": 16,
	"completed": true,
	"end_hash": "b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727",
	"end_world": [
		976.086181640625,
		1911.40454101562
	],
	"failures": [],
	"initial_hash": "b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727",
	"route": {
		"expected": 9,
		"reached": [
			{
				"i": 1,
				"observed": [
					60.0,
					1866.18359375
				],
				"target": [
					60.0,
					1880.0
				],
				"tick": 180
			},
			{
				"i": 2,
				"observed": [
					67.7641067504883,
					1916.29736328125
				],
				"target": [
					70.0,
					1930.0
				],
				"tick": 312
			},
			{
				"i": 3,
				"observed": [
					186.849197387695,
					1953.1875
				],
				"target": [
					200.0,
					1950.0
				],
				"tick": 533
			},
			{
				"i": 4,
				"observed": [
					316.107849121094,
					1949.84423828125
				],
				"target": [
					330.0,
					1950.0
				],
				"tick": 743
			},
			{
				"i": 5,
				"observed": [
					446.309967041016,
					1929.03063964844
				],
				"target": [
					460.0,
					1930.0
				],
				"tick": 962
			},
			{
				"i": 6,
				"observed": [
					606.051025390625,
					1930.03857421875
				],
				"target": [
					620.0,
					1930.0
				],
				"tick": 1213
			},
			{
				"i": 7,
				"observed": [
					786.511779785156,
					1930.12915039062
				],
				"target": [
					800.0,
					1930.0
				],
				"tick": 1491
			},
			{
				"i": 8,
				"observed": [
					906.162963867188,
					1919.83801269531
				],
				"target": [
					920.0,
					1920.0
				],
				"tick": 1693
			},
			{
				"i": 9,
				"observed": [
					976.086181640625,
					1911.40454101562
				],
				"target": [
					990.0,
					1910.0
				],
				"tick": 1833
			}
		],
		"ticks": 1833
	},
	"source": "3af38ea9635445c4e415fef8acd688859fd26649",
	"spawn_world": [
		60.0,
		1810.0
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 97851,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "e37156404b94da27ef717acaed03e8bb"
	},
	"test_only": true
}

```

### `native/stockflight/pocket.json`

```
{
	"checks": 16,
	"completed": true,
	"end_hash": "b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727",
	"end_world": [
		976.578796386719,
		1911.52868652344
	],
	"failures": [],
	"initial_hash": "b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727",
	"route": {
		"expected": 15,
		"reached": [
			{
				"i": 1,
				"observed": [
					60.0,
					1866.18359375
				],
				"target": [
					60.0,
					1880.0
				],
				"tick": 180
			},
			{
				"i": 2,
				"observed": [
					67.7641067504883,
					1916.29736328125
				],
				"target": [
					70.0,
					1930.0
				],
				"tick": 312
			},
			{
				"i": 3,
				"observed": [
					186.849197387695,
					1953.1875
				],
				"target": [
					200.0,
					1950.0
				],
				"tick": 533
			},
			{
				"i": 4,
				"observed": [
					316.107849121094,
					1949.84423828125
				],
				"target": [
					330.0,
					1950.0
				],
				"tick": 743
			},
			{
				"i": 5,
				"observed": [
					446.309967041016,
					1929.03063964844
				],
				"target": [
					460.0,
					1930.0
				],
				"tick": 962
			},
			{
				"i": 6,
				"observed": [
					463.484252929688,
					1883.44458007812
				],
				"target": [
					460.0,
					1870.0
				],
				"tick": 1114
			},
			{
				"i": 7,
				"observed": [
					459.780426025391,
					1823.85400390625
				],
				"target": [
					460.0,
					1810.0
				],
				"tick": 1266
			},
			{
				"i": 8,
				"observed": [
					459.571441650391,
					1763.86767578125
				],
				"target": [
					460.0,
					1750.0
				],
				"tick": 1416
			},
			{
				"i": 9,
				"observed": [
					459.929534912109,
					1723.99841308594
				],
				"target": [
					460.0,
					1710.0
				],
				"tick": 1522
			},
			{
				"i": 10,
				"observed": [
					459.953948974609,
					1796.22570800781
				],
				"target": [
					460.0,
					1810.0
				],
				"tick": 1790
			},
			{
				"i": 11,
				"observed": [
					460.155609130859,
					1886.28259277344
				],
				"target": [
					460.0,
					1900.0
				],
				"tick": 2008
			},
			{
				"i": 12,
				"observed": [
					606.744689941406,
					1933.41186523438
				],
				"target": [
					620.0,
					1930.0
				],
				"tick": 2273
			},
			{
				"i": 13,
				"observed": [
					786.162536621094,
					1929.78332519531
				],
				"target": [
					800.0,
					1930.0
				],
				"tick": 2550
			},
			{
				"i": 14,
				"observed": [
					906.308715820312,
					1919.79296875
				],
				"target": [
					920.0,
					1920.0
				],
				"tick": 2751
			},
			{
				"i": 15,
				"observed": [
					976.578796386719,
					1911.52868652344
				],
				"target": [
					990.0,
					1910.0
				],
				"tick": 2893
			}
		],
		"ticks": 2893
	},
	"source": "3af38ea9635445c4e415fef8acd688859fd26649",
	"spawn_world": [
		60.0,
		1810.0
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 113864,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "69838960fdf17e1eef1ca5ded91493bb"
	},
	"test_only": true
}

```
