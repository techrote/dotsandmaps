# Slot 01: Native hanging chancel transplant

09:00 UTC workshop, 2026-12-06. Source is the exact pinned CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`. Active map is 2048×2048 Hanging Gate, not the older Spillway Relay. Control: untouched GEN A seed 681107 (interlock / suspended / metabolist). Donor B: actual native Cathedral Megaframe / Seeded Typology Megablock / Megatruss Station results from the existing same-workpiece donor run, no redrawing. Neither disallowed style used.

**Hypothesis:** one small pale shape hung off the rusty truss makes the optional climb worth exploring without obstructing it. Transplant stock source rectangle (1200,1342) size 64×98 to (346,1621). Full candidate paste rectangle was empty including original trim. The native clipboard contained 1,585 Marble (98), 1,659 Brass Panel (119) and 3,028 Empty, exactly as generated; 61 top cells contact the true existing roof. The stock clipboard correctly expired on Load. A detached verified stamp was rebound to the verified backed-up target and applied through actual Workbench Paste. Across the full world the only 3,244 changes are the donor nonempty cells. No Acid or Erase used for this addition.

**Native closeup:** matched stock and authored camera (274,1568), 310×240 view in Godot 4.7.2 OpenGL Compatibility llvmpipe. Original bays are very dark and regular; single warm framed pale twin lancet silhouette attached to the existing overhead steel is legible at player scale. Left side is a tight pier; right doorway remains open. This is a visual destination, not a claimed safe tunnel through the stamp. Existing main and opt route still independent of stamp collision. Keep as draft but add a true berth and authored environmental reward before delivery.

**On the exact candidate:** 38 graphical, native custody and Flatten/readback checks passed. Saved CYSSTRAT `setup-slot01-renewal-chancel-draft.json` SHA-256 `e9c5814cda5192a7112e99f38cca81210b64183c2422c0fbd044a67728a41893`. Exact full native plane `366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62` survives the native Flatten and ordinary save/reopen. Known-good backup retained. The save at this step is a material draft; flight fixture adds stock Arcadelander in its own test world on that same exact plane.

| Route | Reached gates | Actual Rapier ticks | Native procedural checks |
| --- | ---: | ---: | ---: |
| Main | 9/9 | 1833 | 16 |
| Climb + return + rejoin | 15/15 | 2893 | 16 |

Native statics remained byte-identical across both flights. No teleport. Actual main/optional endpoints remain provisional and are not claimed as a landing. The optional approach's offline minimum near the stamp is 51 cells to occupied terrain; exact actor flight supplies the stronger witness here. No production release, Windows BAT test or package launcher test.

**Next live question:** can the visibly recognizable east stock ledge become an actual berth? After the existing terminal gate, screen indicates (980,1960) → (1025,1961) → (1064,1962) maintains about 30 cells nominal centerline clearance. Stock support at (1064,1998) has a continuous shelf x1024–1135. Test a slow vertical drop with observed native landing/contact and unpowered rest, then restart/recovery. Pair that with a localized optional environmental reward and an actual graphical flight/camera review; don't claim data from offline geometry as play. Keep prototype #963 out of the pack.

### `chancel.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
const SIDE:=Vector2i(2048,2048)
const SRC:=Rect2i(1200,1342,64,98)
const DEST:=Vector2i(346,1621)
const CTRL:="slot01-renewal-gen-control-a"
const SAVE:="slot01-renewal-chancel-draft"
const CONTROL_SHA:="83baa223dc2be7fb7a4235c614481e54fcdc896070d6341a55e696a1f6454e6b"
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func cell(data:PackedByteArray,x:int,y:int)->int:
	return data.decode_u16((y*2048+x)*2)
func plot(name:String,origin:Vector2,size:Vector2i)->void:
	if diagnostic_headless:return
	wb._camera.select(0);wb._set_view(origin,size)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]
func load_named(n:String)->bool:
	wb._name.text=n
	return wb.load_setup()
func run()->void:
	phase="hanging-gate-native-chancel"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","donor_xywh":[1200,1342,64,98],"destination_xy":[346,1621],"test_only":true}
	set_meta("cybersand_feature","shared_workbench")
	var b:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(b.call(&"default_liquid_policy"),Vector2i(512,512))})
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate();root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench boot",75000):finish();return
	strata=wb.ensure_strata()
	var path:=ProjectSettings.globalize_path("user://workbench/setup-"+CTRL+".json")
	if not check(FileAccess.get_sha256(path)==CONTROL_SHA and load_named(CTRL),"open immutable source A backup"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"stock control ready",90000):finish();return
	var stock:=await play_bytes()
	if not check(digest(stock)=="b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727","stock A native identification"):finish();return
	await plot("stock-pocket",Vector2(274,1568),Vector2i(310,240))
	var exact:=FileAccess.get_file_as_bytes(OS.get_environment("PROBE_DATA").path_join("B/native.mat8"))
	var donor:=PackedByteArray();donor.resize(exact.size()*2)
	for i:int in exact.size():donor.encode_u16(2*i,exact[i])
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),SIDE)
	var doc:=Document.default_document(SIDE);doc.presentation.enabled=false
	var baseline:Dictionary={"schema":1,"extent":SIDE,"cells":donor,"sha256":digest(donor)}
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"current native donor B installed"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"native donor B ready",90000):finish();return
	if not check(await play_bytes()==donor,"exact original whole GEN B cells"):finish();return
	var e=wb.paint_editor
	e.selection=SRC
	if not check(e.copy_selection(),"normal Workbench Copy"):finish();return
	if not await until(func()->bool:return settled() and not e.clipboard.is_empty(),"copy native exact stamp payload",90000):finish();return
	var stamp:Dictionary=e.clipboard.duplicate(true)
	var m:PackedInt32Array=stamp.materials
	if not check(m.size()==SRC.get_area(),"stamp extent"):finish();return
	var expected:=stock.duplicate()
	var changed:=0;var touches:=0
	var stamp_bytes:=PackedByteArray();stamp_bytes.resize(m.size()*2)
	for i:int in m.size():
		var x:int=i%SRC.size.x;var y:int=i/SRC.size.x
		if m[i]!=cell(donor,SRC.position.x+x,SRC.position.y+y) or cell(stock,DEST.x+x,DEST.y+y)!=0:
			check(false,"source or blank destination material mismatch");finish();return
		expected.encode_u16(2*((DEST.y+y)*2048+DEST.x+x),m[i]);stamp_bytes.encode_u16(i*2,m[i])
		if m[i]!=0:
			changed+=1
			if y==0 and cell(stock,DEST.x+x,DEST.y-1)!=0:touches+=1
	record.stamp_sha=digest(stamp_bytes)
	record.changed_cells=changed;record.attached_roof_cells=touches
	if not check(changed>300 and touches>=15,"stamp independently fits empty work area and is roof-connected"):finish();return
	if not check(load_named(CTRL),"normal Load back to exact backed-up target"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"target restored",90000):finish();return
	if not check(await play_bytes()==stock and e.clipboard.is_empty(),"target exact and old clipboard retired"):finish();return
	stamp.generation=int(host.simulation_worker.paint_state().generation)
	e.clipboard=stamp
	if not check(e.paste_at(DEST),"native Paste through bounded same-target rebind"):finish();return
	if not await until(settled,"native paste settled",90000):finish();return
	var result:=await play_bytes()
	if not check(result==expected and FileAccess.get_sha256(path)==CONTROL_SHA,"whole world exact after paste; stock untouched"):finish();return
	record.result_sha=digest(result)
	var f:=FileAccess.open(output.path_join("chancel.le16"),FileAccess.WRITE);f.store_buffer(result);f.close()
	await plot("chancel-pocket",Vector2(274,1568),Vector2i(310,240))
	await plot("chancel-overview",Vector2(0,1490),Vector2i(1250,558))
	if not check(wb.request_flatten().get("ok",false),"native Flatten on quiet authored candidate"):finish();return
	if not await until(func()->bool:return settled() and not wb.is_flatten_pending(),"native Flatten completes",90000):finish();return
	if not check(wb.get_flatten_status().get("sha256")==digest(result) and wb.applied.edits.is_empty(),"material-only exact flatten and edits cleared"):finish();return
	wb._name.text=SAVE
	if not check(wb.save_setup(),"separate candidate save"):finish();return
	var saved:=ProjectSettings.globalize_path("user://workbench/setup-"+SAVE+".json")
	if not check(load_named(SAVE),"ordinary candidate reload"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"candidate material ready after reload",90000):finish();return
	check(await play_bytes()==result and FileAccess.get_sha256(path)==CONTROL_SHA,"exact whole native plane on reload and baseline retained")
	record.saved_sha=FileAccess.get_sha256(saved)
	finish()

```

### `run-chancel.sh`

```
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../..";pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -w 500 9
export PROBE_DATA="$P" STRATA_EVIDENCE="$P/native/chancel" STRATA_REPORT="$P/native/chancel/receipt.json" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY=118
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
timeout 390 bash pilot-work/common/with-display.sh godot --rendering-method gl_compatibility --max-fps 60 --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/chancel.gd" >"$P/logs/chancel.log" 2>&1

```

### `chancel-flight.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
var spec:Dictionary
var extent:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase=OS.get_environment("FLIGHT_ROUTE")
	scene_id="hanging-gate-native-chancel"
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
	var exp:=FileAccess.get_file_as_bytes(p.path_join("native/chancel/chancel.le16"))
	var stamp_receipt:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(p.path_join("native/chancel/receipt.json")))
	if not check(exp.size()==8388608 and stamp_receipt.failures.is_empty() and digest(exp)==stamp_receipt.result_sha,"exact qualified native chancel stamp plane"):finish();return
	var baseline:Dictionary={"schema":1,"extent":extent,"cells":exp,"sha256":digest(exp)}
	var begin:Array=spec.routes[phase][0]
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
	setup.actors=[Setup.instance("arcadelander",1,Vector2(begin[0],begin[1]))]
	setup.selected=1
	setup.next_id=2
	var doc:=Document.default_document(extent);doc.presentation.enabled=false
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"actual native terrain with one transplanted GEN stamp"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document() and host.physical_actor_session!=null,"native chosen actor and terrain present",100000):finish();return
	var data:=await play_bytes()
	if not check(data==exp,"exact native candidate cells before flight"):finish();return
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
	check(data==after,"flight retains exact stamped plane")
	check(i==flight.size(),"all native route gates reached through actual actor")
	check(seen>60 and play_identity().native_tick>0,"Rapier and material solver advanced together")


```

### `run-chancel-flight.sh`

```
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../..";pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -w 500 9
export PROBE_DATA="$P" STRATA_EVIDENCE="$P/native/chancel"
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
for route in "${@:-main}"; do
  export FLIGHT_ROUTE="$route" STRATA_REPORT="$STRATA_EVIDENCE/flight-$route.json"
  timeout 440 godot --headless --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/chancel-flight.gd" >"$P/logs/chancel-flight-$route.log" 2>&1
done

```

### `native/chancel/receipt.json`

```
{
	"attached_roof_cells": 61,
	"changed_cells": 3244,
	"checks": 38,
	"completed": true,
	"destination_xy": [
		346,
		1621
	],
	"donor_xywh": [
		1200,
		1342,
		64,
		98
	],
	"failures": [],
	"framebuffers": {
		"chancel-overview": {
			"content_scale_factor": 1.0,
			"crop": [
				15,
				160,
				1449,
				647
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"chancel-pocket": {
			"content_scale_factor": 1.0,
			"crop": [
				305,
				146,
				870,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"stock-pocket": {
			"content_scale_factor": 1.0,
			"crop": [
				305,
				146,
				870,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		}
	},
	"result_sha": "366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62",
	"saved_sha": "e9c5814cda5192a7112e99f38cca81210b64183c2422c0fbd044a67728a41893",
	"source_revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"stamp_sha": "4c06363aa7ed6411bbe5f75c502d96c9a5a37f616c570f06eda8466c53ef60b9",
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 50917,
		"generation": 5,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 12,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 12,
		"session_id": "feb80bdb710b005d28e31e03e01e83ce"
	},
	"test_only": true
}

```

### `native/chancel/flight-main.json`

```
{
	"checks": 16,
	"completed": true,
	"end_hash": "366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62",
	"end_world": [
		976.086181640625,
		1911.40454101562
	],
	"failures": [],
	"initial_hash": "366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62",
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
		"construction_usec": 101260,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "7bde8d3c6e5919725c839fb2d1f0028d"
	},
	"test_only": true
}

```

### `native/chancel/flight-pocket.json`

```
{
	"checks": 16,
	"completed": true,
	"end_hash": "366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62",
	"end_world": [
		976.578796386719,
		1911.52868652344
	],
	"failures": [],
	"initial_hash": "366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62",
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
		"construction_usec": 134130,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "a2922ea91f8b8181ba824b3d56abe4bc"
	},
	"test_only": true
}

```
