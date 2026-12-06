# Spillway Relay · cycle 02 · first working basin

## Design and control
Use cycle 01's Bare Iron 117 workpiece, actual GEN seed 428171 and the
unchanged two Arcadelander routes. Keep the GEN Y strut. Remove inherited
debris inside the spillway pocket; add one continuous 058 Reinforced
Concrete shell and attached buttresses, a service lip of 062 Steel Plate,
a tiny 079 fixture, a separate 002 Sand shelf and native 003 Water. Use
localized 065 rust rather than all-over orange. The topography holds the
water; no painted liquid, invisible wall or route changes. Calculated
airspace distance is unchanged at 46.53 cells on the main centerline and
36.77 on the gantry, conservatively counting Sand and Water as occupied.
Initial arena contains 12,295 Water and 400 Sand cells.

## Native creation and reload
Pinned CyberSand 3af38ea9635445c4e415fef8acd688859fd26649, Godot 4.7.2 Linux.
Ordinary Workbench wrote a named, editable 2048² CYSSTRAT draft (16 checks).
A separate native GL Compatibility process reloaded it and recaptured
four cameras (22 checks). Decoded Play readback matched the exact authored
terrain digest in both. Play-only Comfort is the default. The three
optional visual planes are editable but still empty in this draft.
The save hash is 739ddca1241f847033b2f6c43778556820237fc02788af14243b87faecf9a03c.

## Art review
The basin is finally visible as a real feature with a distinct dry shelf
and wet low point. Retain the route shape and the Y-post. The new concrete
still reads as a uniform suspended trough from the player camera: the
next art pass should seat the ribs against actual tower foundations and
add a broken maintenance shoulder, rather than applying arbitrary rust
or more spaced-out geometry. Most of the upper stock arch repetition is
still present. Break it selectively where it clarifies the opening.
The screenshot's actor/status text is stock Workbench UI, not map content.

## Pending at this checkpoint
In-game flight and material settlement checks on the exact named save are
in progress, not passed by the geometry or capture witnesses. A separate
flight checkpoint will report actual route results. No claim of Win BAT
execution or release readiness.


## author.py

```python
"""Author the first native basin over the selected iron control."""
from pathlib import Path
import json, hashlib, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, binary_propagation
p=Path(__file__).resolve().parent
a=np.array(Image.open(p.parent/'01-atlas-hierarchy/iron-mat8.png'))
base=a.copy()
course=json.loads((p.parents[1]/'course-study.json').read_text())
im=Image.fromarray(a)
d=ImageDraw.Draw(im)
def poly(points,material): d.polygon(points,fill=material)
def rect(box,material):d.rectangle(box,fill=material)

# The basin is a continuous sloping cut in the existing industrial frame,
# not a water-colored decoration, and the floor is usable solid terrain.
rim=[(665,1512),(705,1526),(758,1554),(828,1585),(908,1604),
     (1063,1618),(1190,1609),(1275,1573),(1336,1538),(1380,1511)]
# Trim inherited deck debris in the open interior, then restore a single
# watertight shell. Keep the existing Y strut overhead.
poly([(703,1524),(1364,1515),(1325,1572),(1282,1648),(882,1660),(763,1582)],0)
poly(rim+[(1402,1527),(1363,1570),(1289,1621),(1211,1654),(1067,1673),
          (909,1660),(807,1630),(738,1589),(685,1549),(656,1540)],58)
# Reinforcement rhythm follows the slope and attaches to the basin, not the air.
for rib in [[(733,1557),(753,1565),(816,1707),(792,1707)],
            [(811,1612),(849,1624),(905,1733),(868,1733)],
            [(1080,1652),(1119,1652),(1133,1739),(1108,1739)],
            [(1253,1619),(1291,1601),(1246,1728),(1218,1728)],
            [(1329,1560),(1354,1548),(1306,1670),(1278,1670)]]:
    poly(rib,58)
# Separate sand pocket at the west rim (concrete curb + support, dry at start).
poly([(669,1513),(704,1526),(742,1549),(802,1552),(815,1564),(760,1573),(710,1551),(667,1533)],58)
rect((740,1543,789,1550),2)
rect((790,1539,801,1561),58)
# Short metal service lips and attached fixture cores, no lettering.
poly([(657,1508),(711,1524),(707,1530),(655,1515)],62)
poly([(1329,1531),(1384,1507),(1408,1507),(1408,1514),(1383,1515),(1330,1537)],62)
rect((1368,1512,1374,1514),79)
# Keep the inner bank visibly dark at the few actual high-water joints.
for x,y,w in [(846,1590,10),(932,1606,11),(1191,1608,11),(1264,1576,7)]:
    rect((x,y,x+w,y+3),65)
# Use actual water and only cells inside the topographic basin. The
# horizontal seed surface leaves ample room for waves below the route.
a=np.array(im)
water_seed=np.zeros(a.shape,dtype=bool);water_seed[1605,1060]=True
y,x=np.indices(a.shape)
mask=(a==0)&(y>=1578)&(y<1670)&(x>=755)&(x<=1334)
pool=binary_propagation(water_seed,mask=mask)
assert pool.sum()>5500, pool.sum()
a[pool]=3
Image.fromarray(a).save(p/'play-mat8.png')
# Distances also treat powders and water as occupied (conservative).
dist=distance_transform_edt(a==0)
clearance={}
for name,route in course['routes'].items():
    values=[]
    for (x0,y0),(x1,y1) in zip(route,route[1:]):
        for t in np.linspace(0,1,math.ceil(math.hypot(x1-x0,y1-y0))+1):
            values.append(dist[round(y0+t*(y1-y0)),round(x0+t*(x1-x0))])
    clearance[name]=round(float(min(values)),2)
assert min(clearance.values())>=33,clearance
def runs(a):
    out=[]; active={}
    for y,row in enumerate(a):
        edges=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]); new={}
        for x,z in zip(edges[:-1],edges[1:]):
            if row[x]:
                key=(int(x),int(z),int(row[x]));new[key]=active.get(key,y)
        for (x,z,m),v in active.items():
            if (x,z,m) not in new:out.append([x,v,z-x,y-v,m])
        active=new
    for (x,z,m),v in active.items():out.append([x,v,z-x,2048-v,m])
    return sorted(out,key=lambda q:(q[1],q[0],q[4]))
sha=lambda grid: hashlib.sha256(grid.astype('<u2').tobytes()).hexdigest()
rects=runs(a)
assert len(rects)<32768
spec={'name':'spillway-relay-draft-01','planes':{'play':rects,'background':[],'scripted':[],'effects':[]},
      'sha':{'play':sha(a),**{k:sha(np.zeros_like(a)) for k in ('background','scripted','effects')}},
      'routes':course['routes'],'spawn':course['spawn'],'minimum_clearance':clearance,
      'source_gen_sha256':hashlib.sha256((p.parents[1]/'gen/native.mat8').read_bytes()).hexdigest(),
      'base_iron_sha256':sha(base)}
(p/'spillway.json').write_text(json.dumps(spec,separators=(',',':')))
(p/'geometry-receipt.json').write_text(json.dumps({
    'sha':spec['sha']['play'],'rectangles':len(rects),'clearances':clearance,
    'changed_cells':int((base!=a).sum()),'water_cells':int((a==3).sum()),'sand_cells':int((a==2).sum())
},indent=2)+'\n')
```

## witness.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"

var spec:Dictionary
var extent:=Vector2i(2048,2048)
const CASE:="spillway-relay-draft-01"

func run()->void:
	phase=OS.get_environment("SPILLWAY_PHASE")
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	scene_id=CASE
	spec=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SPILLWAY_SOURCE")))
	record={"phase":phase,"display":DisplayServer.get_name(),
		"revision":"3af38ea9635445c4e415fef8acd688859fd26649","godot":Engine.get_version_info().string,
		"material_clearance":spec.minimum_clearance,"generator_hash":spec.source_gen_sha256}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(idle,"ordinary Workbench bootstrap",75000):finish();return
	strata=wb.ensure_strata()
	if phase=="create":
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits=spec.planes.play
		setup.actors=[Setup.instance("arcadelander",1,Vector2(spec.spawn[0],spec.spawn[1]))]
		setup.selected=1
		setup.next_id=2
		var doc:=Document.default_document(extent)
		doc.presentation.enabled=false
		doc.presentation.parallax_strength=0.0
		var optics:=preload("res://scripts/depth/strata_optics_configuration.gd").defaults()
		optics.enabled=false
		for id:String in ["play","background","scripted","effects"]:optics.planes[id].parallax=0.0
		doc=Document.with_optics(doc,optics)
		for layer:Dictionary in doc.planes:
			if layer.id!="play":layer.rectangles=spec.planes[layer.id]
		Document.plane(doc,"background").opacity=.56
		Document.plane(doc,"effects").opacity=.31
		Document.plane(doc,"scripted").opacity=.56
		var val:=Document.validate(doc)+Setup.validate(setup)
		if not check(val.is_empty(),"native validates four editable planes: "+val):finish();return
		if not check(strata.load_document({"setup":setup,"document":doc}),"ordinary Workbench admits authored scene"):finish();return
	else:
		wb._name.text=CASE
		if not check(wb.load_setup(),"ordinary layered save reload"):finish();return
	if not await until(func()->bool:return idle() and strata.has_document() and host.physical_actor_session!=null,"native actor and terrain ready",75000):finish();return
	check(not strata.document().presentation.enabled and strata.presenter.effective_visible("play"),"Play-only Comfort")
	for k:String in ["background","scripted","effects"]:
		check(not strata.presenter.effective_visible(k),"rear sampling in Comfort off "+k)
		check(digest(reference_bytes(Document.plane(strata.document(),k).rectangles,extent))==spec.sha[k],"storable editable layer "+k)
	var data:=await play_bytes()
	if data.is_empty():finish();return
	check(digest(data)==spec.sha.play,"exact native authority at load")
	check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary Arcadelander pilot")
	if phase=="create":
		wb._name.text=CASE
		check(wb.save_setup(),"ordinary Workbench writes named CYSSTRAT save")
	elif phase in ["spillway","gantry"]:
		await fly(data)
	elif not diagnostic_headless:
		await pictures()
	finish()

func tally(data:PackedByteArray)->Dictionary:
	var water:=0;var sand:=0;var outside:=0;var top:=2048
	if data.is_empty():return {}
	# Scan the complete 2048² native plane, not merely the reservoir bounds.
	for y in 2048:
		for x in 2048:
			var m:=data.decode_u16((y*2048+x)*2)
			if m==2:sand+=1
			if m!=3:continue
			water+=1;top=mini(top,y)
			if x<665 or x>1380 or y<1512 or y>1673:outside+=1
	return {"water":water,"sand":sand,"outside_cistern":outside,"surface":top}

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
		if pos.distance_to(target)<=18:
			reached.append({"i":i,"tick":t,"target":[target.x,target.y],"observed":[pos.x,pos.y]})
			print("GATE ",phase," ",i," ",t," ",pos)
			i+=1;mark=t
			if i==flight.size():break
			target=Vector2(flight[i][0],flight[i][1])
		if t-mark>800:break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Workbench pauses at route end")
	var end:Vector2=session.workbench_actor_state(1).position
	record.end_world=[end.x,end.y]
	record.route={"expected":flight.size()-1,"reached":reached,"ticks":seen}
	var after:=await play_bytes()
	record.liquids_before=tally(data)
	record.liquids_after=tally(after)
	check(i==flight.size(),"all native route gates reached through actual actor")
	check(int(record.liquids_after.get("water",0))>10500 and record.liquids_after.get("outside_cistern",-1)==0,"native cistern stays contained with flight active")
	check(int(record.liquids_after.get("sand",0))>=200,"native powder stays present")
	check(seen>60 and play_identity().native_tick>0,"Rapier and material solver advanced together")

func plot(name:String,origin:Vector2,size:Vector2i)->void:
	wb._camera.select(0)
	wb._set_view(origin,size)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]

func pictures()->void:
	await plot("district",Vector2.ZERO,extent)
	await plot("transition",Vector2(432,716),Vector2i(995,815))
	await plot("spillway",Vector2(646,1190),Vector2i(907,585))
	await plot("basin-detail",Vector2(649,1470),Vector2i(774,335))
```

## run.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../../../.." && pwd)"
cd "$root"
phase="$1"
if [[ "${SPILLWAY_LOCK_HELD:-}" != 1 ]]; then
  exec 9>gen-last8-pack/.active-map.lock
  flock -n 9
fi
export SPILLWAY_PHASE="$phase" SPILLWAY_SOURCE="$P/spillway.json" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY="${PORTRAIT_X_DISPLAY:-98}"
export STRATA_EVIDENCE="$P/evidence" STRATA_REPORT="$P/evidence/$phase.json"
export XDG_DATA_HOME="$P/workbench-profile/data" XDG_CACHE_HOME="$P/workbench-profile/cache" XDG_CONFIG_HOME="$P/workbench-profile/config"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$STRATA_EVIDENCE"
cmd=(godot --audio-driver Dummy --path "${ENGINE_PROJECT:-$root/strata-techn0006/engine/godot}" --script "$P/witness.gd")
if [[ "$phase" == capture ]]; then
 timeout 230 bash pilot-work/common/with-display.sh "${cmd[@]}" --rendering-method gl_compatibility --max-fps 60
else
 timeout 460 "${cmd[@]}" --headless
fi
```

## geometry-receipt.json

```json
{
  "sha": "a740a639d0e76c970cf31f0d35a810a6517abdcd3d5b71a9b1e04b3e37c0515b",
  "rectangles": 23036,
  "clearances": {
    "spillway": 46.53,
    "gantry": 36.77
  },
  "changed_cells": 62443,
  "water_cells": 12295,
  "sand_cells": 400
}
```

## evidence/create.json

```json
{
	"checks": 16,
	"completed": true,
	"display": "headless",
	"failures": [],
	"generator_hash": "0e56ca62aaf58d6cfc778e7be84de50279f37049ad88b82f2804d15b5aecb46c",
	"godot": "4.7.2-stable (official)",
	"material_clearance": {
		"gantry": 36.77,
		"spillway": 46.53
	},
	"phase": "create",
	"revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 122821,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "25418b344e1e6f0ab207bee7161e3353"
	}
}
```

## evidence/capture.json

```json
{
	"checks": 22,
	"completed": true,
	"display": "X11",
	"failures": [],
	"framebuffers": {
		"basin-detail": {
			"content_scale_factor": 1.0,
			"crop": [
				15,
				170,
				1449,
				627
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
		"district": {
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
			]
		},
		"spillway": {
			"content_scale_factor": 1.0,
			"crop": [
				218,
				146,
				1045,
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
		"transition": {
			"content_scale_factor": 1.0,
			"crop": [
				329,
				146,
				823,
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
	"generator_hash": "0e56ca62aaf58d6cfc778e7be84de50279f37049ad88b82f2804d15b5aecb46c",
	"godot": "4.7.2-stable (official)",
	"material_clearance": {
		"gantry": 36.77,
		"spillway": 46.53
	},
	"phase": "capture",
	"revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 52602,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "5d399868efbda2f1546033dcc3f7c249"
	}
}
```
