# Hanging Gate · targeted rewetting does not qualify the thick seam

Repeated the first cut against unchanged GEN A and reproduced the initial
three snapshots (41/46/91 native ticks). In the same disposable native
session, tested three additional 48-tick pulses. The authoring tool
placed fresh Acid **only in empty cells next to or within three cells
above residual solids**, never directly replacing any structural pixel.

| Refeed | Acid added | Total original solids removed | Residual solids | Straight clear columns (ignore Acid) |
|---:|---:|---:|---:|---:|
| 1 | 828 | 2,293 | 190 | 4 |
| 2 | 766 | 2,349 | 134 | 4 |
| 3 | 777 | 2,362 | 121 | 4 |

All 48 procedural assertions passed; no Acid outside the test catch was
measured. This still **fails as a flight cut**. A provisional core-only
distance-transform (treating the leftover Acid as if cleaned) finds a
connected radius of only 5 cells, vs 4 after the first pulse, nowhere
near the conservative 32-cell screen. The apparently small number of
uncorroded cells is clustered in the worst places. More of the same feed
won't earn this pass; preserve the unmodified control and no residue
was saved to the actual map.

## Next
Select a thinner generator seam or connect two genuinely open GEN bays
through one shallow throat rather than drilling this full truss. Use
real material-cell scans: budget occupancy by horizontal/vertical depth
and evaluate widest-path clearance after a contained pulse, not just the
number dissolved. If the solid member is deep, move the cut instead of
using Erase. Retain the rejected test states as comparisons.
The preliminary donor crop in B at (1194,1194) 214×246 captures a real
pointed arch and its deck; the first no-overwrite fits were near the
lower canvas edge (x340–356, y1784, 61 supporting cells directly beneath).
This is a measured packaging option, not yet a chosen destination. A
smaller intact door/sidelight group may be better on an actual interior
deck. Do not paste either until descent and return envelopes are defined.

## Native receipt

```json
{
	"checks": 48,
	"completed": true,
	"core": [
		327,
		1044,
		90,
		73
	],
	"failures": [],
	"material_basis": "actual stock GEN A",
	"pulses": [
		{
			"acid_core": 1183,
			"acid_outside": 0,
			"acid_total": 1440,
			"actual_ticks": 41,
			"outside_core_changed": 1183,
			"removed_core": 568,
			"solid_core": 1915,
			"unbroken_open_columns": 0
		},
		{
			"acid_core": 1433,
			"acid_outside": 0,
			"acid_total": 1433,
			"actual_ticks": 46,
			"outside_core_changed": 1440,
			"removed_core": 1008,
			"solid_core": 1475,
			"unbroken_open_columns": 0
		},
		{
			"acid_core": 17,
			"acid_outside": 0,
			"acid_total": 1401,
			"actual_ticks": 91,
			"outside_core_changed": 2824,
			"removed_core": 2163,
			"solid_core": 320,
			"unbroken_open_columns": 4
		}
	],
	"refeeds": [
		{
			"acid_core": 371,
			"acid_outside": 0,
			"acid_total": 2228,
			"actual_ticks": 48,
			"added_acid_cells": 828,
			"outside_core_changed": 3297,
			"removed_core": 2293,
			"solid_core": 190,
			"unbroken_open_columns": 4
		},
		{
			"acid_core": 323,
			"acid_outside": 0,
			"acid_total": 2993,
			"actual_ticks": 48,
			"added_acid_cells": 766,
			"outside_core_changed": 4110,
			"removed_core": 2349,
			"solid_core": 134,
			"unbroken_open_columns": 4
		},
		{
			"acid_core": 306,
			"acid_outside": 0,
			"acid_total": 3770,
			"actual_ticks": 48,
			"added_acid_cells": 777,
			"outside_core_changed": 4904,
			"removed_core": 2362,
			"solid_core": 121,
			"unbroken_open_columns": 4
		}
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 433705,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "4c22565b1812ec8cb18cf9e756ae78eb"
	},
	"test_only": true
}
```

## Harness

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"
const BOX:=Rect2i(323,1018,98,162)
const CORE:=Rect2i(327,1044,90,73)
const SHA:="83baa223dc2be7fb7a4235c614481e54fcdc896070d6341a55e696a1f6454e6b"
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func at(data:PackedByteArray,x:int,y:int)->int:
	return data.decode_u16((y*2048+x)*2)
func store_bytes(n:String,data:PackedByteArray)->void:
	var f:=FileAccess.open(output.path_join(n),FileAccess.WRITE);f.store_buffer(data);f.close()
func measure(initial:PackedByteArray,data:PackedByteArray)->Dictionary:
	var report={"removed_core":0,"acid_core":0,"acid_total":0,"acid_outside":0,"solid_core":0,"unbroken_open_columns":0,"outside_core_changed":0}
	for y:int in 2048:
		for x:int in 2048:
			var m:=at(data,x,y)
			if m==12:
				report.acid_total+=1
				if not BOX.grow(2).has_point(Vector2i(x,y)):report.acid_outside+=1
			if not CORE.has_point(Vector2i(x,y)):
				if m!=at(initial,x,y):report.outside_core_changed+=1
				continue
			if m==12:report.acid_core+=1
			if m!=0 and m!=12:report.solid_core+=1
			if at(initial,x,y)!=0 and m in [0,12]:report.removed_core+=1
	var best:=0;var width:=0
	for x:int in range(CORE.position.x,CORE.end.x):
		var clear:=true
		for y:int in range(CORE.position.y,CORE.end.y):
			if at(data,x,y) not in [0,12]:clear=false
		width=width+1 if clear else 0;best=maxi(best,width)
	report.unbroken_open_columns=best
	return report
func run()->void:
	phase="slot01-real-gen-seam-refeed"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	record={"material_basis":"actual stock GEN A","test_only":true,"core":[327,1044,90,73],"pulses":[]}
	set_meta("cybersand_feature","shared_workbench")
	var b:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(b.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate();root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench booted",70000):finish();return
	strata=wb.ensure_strata()
	wb._name.text="slot01-renewal-gen-control-a"
	var path:=ProjectSettings.globalize_path("user://workbench/setup-slot01-renewal-gen-control-a.json")
	if not check(FileAccess.get_sha256(path)==SHA and wb.load_setup(),"open verified immutable GEN A baseline, no save to it"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"2048 starting material plane loaded",80000):finish();return
	var stock:=await play_bytes()
	if not check(digest(stock)=="b4fa58e5f9b57af51f4376be63101a2ae92b82cb54a836358d7a31b697f45727","readback matches frozen GEN A"):finish();return
	var jig:=PackedInt32Array()
	for y:int in range(BOX.position.y,BOX.end.y):
		for x:int in range(BOX.position.x,BOX.end.x):
			var m:=0
			if x<327 or x>=417 or y>=1176:m=1
			elif y in range(1028,1044) and at(stock,x,y)==0:m=12
			if m!=0:jig.append_array(PackedInt32Array([x,y,m]))
	if not check(wb.paint_editor.commit_cells(jig,"temporary game-Wall catch and game Acid pulse"),"bounded native test jig admitted"):finish();return
	if not await until(settled,"native edit receipt completed",110000):finish();return
	var before:=await play_bytes()
	check(int(measure(before,before).acid_total)>1000,"native Acid present before experiment")
	for ticks:int in [40,45,90]:
		var zero:int=host.latest_snapshot.tick_index
		if not check(wb.toggle_pause(),"native play starts"):finish();return
		if not await until(func()->bool:return host.latest_snapshot.tick_index>=zero+ticks,"native reaction runs requested ticks",40000):finish();return
		if not check(wb.toggle_pause(),"pause for measurement"):finish();return
		if not await until(func()->bool:return settled() and host.simulation_worker.paint_state().paused,"native paused before capture",40000):finish();return
		var q:=await play_bytes()
		var m:=measure(before,q)
		m.actual_ticks=int(host.latest_snapshot.tick_index)-zero
		record.pulses.append(m)
		print("SEAM ",m)
		store_bytes("refeed-first.le16",q)
	var current:=await play_bytes()
	record.refeeds=[]
	for attempt:int in range(3):
		var added:=PackedInt32Array()
		for y:int in range(CORE.position.y-1,CORE.end.y):
			for x:int in range(CORE.position.x,CORE.end.x):
				if at(current,x,y)!=0:continue
				# Apply a fresh wetting dose touching or immediately above
				# surviving solid. Never replace its stored material directly.
				var solid:=false
				for dy:int in [1,2,3]:
					if y+dy>=CORE.end.y:continue
					for dx:int in [-1,0,1]:
						if x+dx>=CORE.position.x and x+dx<CORE.end.x and at(current,x+dx,y+dy) not in [0,12]:
							solid=true
				if solid:added.append_array(PackedInt32Array([x,y,12]))
		if added.is_empty():break
		if not check(wb.paint_editor.commit_cells(added,"native Acid rewetting pass on surviving GEN seam"),"bounded fresh Acid refeed"):finish();return
		if not await until(settled,"rewetting edit committed",70000):finish();return
		var zero:int=host.latest_snapshot.tick_index
		if not check(wb.toggle_pause(),"real reactions after refeed"):finish();return
		if not await until(func()->bool:return host.latest_snapshot.tick_index>=zero+48,"native refeed advances 48 ticks",40000):finish();return
		if not check(wb.toggle_pause(),"native refeed pauses"):finish();return
		if not await until(func()->bool:return settled() and host.simulation_worker.paint_state().paused,"paused to measure rewetting",40000):finish();return
		current=await play_bytes()
		var row:=measure(before,current)
		row.actual_ticks=int(host.latest_snapshot.tick_index)-zero
		row.added_acid_cells=added.size()/3
		record.refeeds.append(row)
		print("REFEED ",row)
		store_bytes("refeed-last.le16",current)
		if row.unbroken_open_columns>=65:break
	check(FileAccess.get_sha256(path)==SHA,"GEN A backup remains byte-identical")
	finish()
```
