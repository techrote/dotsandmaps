# Native GEN transplant and acid carving method

## Result
On CyberSand Strata 004 `3af38ea9635445c4e415fef8acd688859fd26649` (Linux
Godot 4.7.2, real Workbench and Compatibility rendering), the method passed
76 checks for the transplant, acid, cleanup and Flatten, then 25 checks
for precision tidying and a second named save/reload. The 512-square
fixture isolates the technique; it isn't a finished flight map.

## GEN modules, not hand-drawn buildings
- Save the target first, keep a separate named backup and record its hash.
- In the actual Architectural Generator, generate the donor. This run used
  Cathedral Megaframe 62%, Metabolist Spine 38%, seed 681107, zone scale
  128. No Interlaced Viaduct or Rosework Gatehouse.
- Native Select + Copy took a 112×96 material cell patch from (72,16).
  Its 10,752 cells, 4,542 nonempty, matched the accepted generator output
  exactly. This is a cell stamp, not a preview PNG. The method keeps a
  detached, hashed LE16 stamp payload before swapping worlds.
- Native **Load clears Copy** and normal Paste refuses a stale world.
  The external harness verified the named target and restored its exact
  terrain first; then it explicitly rebound the checked stamp to the
  current native generation and called the ordinary Paste operation at
  (318,44). It did not preserve any stale references to the donor world.
- Every pasted material ID, **including Empty**, matched the donor. The
  entire destination exterior was byte-for-byte unchanged. In a real map
  use a clear intended destination or deliberately account for overwrites;
  do not use an opaque stamp to carve the requested passage.

## Native acid carving, then tiny cleanup
- Two 64×4 Concrete 058 strips had identical inert game-Wall catches. In
  the left test only, place 960 game Acid 012 cells **above** the strip and
  let the normal native simulation run briefly. No Erase formed the cut.
- After 18 observed ticks, 195 of 256 Concrete cells were gone/replaced.
  After 32 more observed ticks, 230 were gone and the cut was 230 Empty
  cells plus 26 Concrete cells. Later exposure plateaued there; do not
  keep adding time by default. The unexposed right strip kept all 256
  Concrete cells. No Acid was observed outside the catch.
- Erase removed only the 960 leftover Acid cells, then a subsequent
  pass removed 25 detached concrete flecks (connected components of one
  or two cells here). Keep the attached edge cell. The final continuous
  opening measures 63 cells. A negative test caught that the ordinary
  cell editor refuses disordered positions; emit unique cells sorted by
  row then column and confirm the native completion/readback.
- Native **Flatten / Bake History** replaced the Play recipe and past
  edits with a complete 2-byte-per-cell material plane; undo was retired.
  It did not reset the paused live world or its tick. Saving each new
  result under a different name and loading it again reproduced the
  exact material bytes. Both pre-carve and intermediate backups were
  byte-identical at the end. No claim of persisted live particle/actor
  state, liquid quantity, temperature, or other layers is made by this
  fixture. This is not an Arcadelander-clearance qualification.

## Follow-through
Keep the delivered Viaduct-based Spillway Relay as an unchanged backup.
For the next single active 2048² workpiece, pick an allowed stock GEN
layout, use intact donor modules, and cut measured channels on disposable
copies of selected structural material. Preview and compare actual
renderer output; keep the test's short first-pulse discipline, then
confirm the flight envelope and live containment at full size. Do not
use erase as a shortcut to scale this fixture into a map.


## witness.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"
const Project=preload("res://scripts/architectural_generator_project.gd")
const SIDE:=512
const BEFORE:="acid-stamp-coupon-before"
const AFTER:="acid-stamp-coupon-flattened"
const STAMP_AT:=Vector2i(318,44)
const SZ:=Vector2i(112,96)
var hashes:Dictionary={}
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func put(name:String,body:PackedByteArray)->void:
	var f:=FileAccess.open(output.path_join(name),FileAccess.WRITE)
	f.store_buffer(body);f.close()
	hashes[name]=digest(body)
func named(label:String)->bool:
	wb._name.text=label
	return wb.save_setup()
func load_named(label:String)->bool:
	wb._name.text=label
	return wb.load_setup()
func val(bytes:PackedByteArray,x:int,y:int)->int:
	return bytes.decode_u16(2*(y*SIDE+x))
func pick(cells:PackedByteArray)->Rect2i:
	var best:=Rect2i(0,0,SZ.x,SZ.y)
	var score:float=-1000.0
	for y:int in range(8,390,8):
		for x:int in range(8,382,8):
			var nonzero:=0
			var mat:Dictionary={}
			for t:int in range(y,y+SZ.y,4):
				for u:int in range(x,x+SZ.x,4):
					var m:int=cells[t*SIDE+u]
					if m!=0:nonzero+=1;mat[m]=true
			var hit:float=float(nonzero)/(float(SZ.x*SZ.y)/16.0)
			var s:float=float(mat.size())-absf(hit-.47)*15.0
			if s>score:score=s;best.position=Vector2i(x,y)
	return best
func stamp_matches(bytes:PackedByteArray,where:Vector2i,stamp:PackedInt32Array)->bool:
	for i:int in stamp.size():
		if val(bytes,where.x+i%SZ.x,where.y+i/SZ.x)!=stamp[i]:return false
	return true
func stats(bytes:PackedByteArray)->Dictionary:
	var d:Dictionary={}
	for sector:Array in [["cut",56,120],["control",150,214]]:
		var materials:Dictionary={}
		for y:int in range(230,234):
			for x:int in range(sector[1],sector[2]):
				var m:=str(val(bytes,x,y))
				materials[m]=int(materials.get(m,0))+1
		d[sector[0]]=materials
	var acid:=0
	var leaked:=0
	for y:int in SIDE:
		for x:int in SIDE:
			if val(bytes,x,y)==12:
				acid+=1
				if not Rect2i(52,175,72,162).has_point(Vector2i(x,y)):leaked+=1
	d["acid"]=acid
	d["acid_outside_catch"]=leaked
	return d
func carve_for(ticks:int)->bool:
	var first:int=host.latest_snapshot.tick_index
	if not check(wb.toggle_pause(),"resume native corrosion"):return false
	if not await until(func()->bool:return host.latest_snapshot.tick_index>=first+ticks,"requested native ticks advance",35000):return false
	if not check(wb.toggle_pause(),"pause before capture"):return false
	if not await until(func()->bool:return settled() and host.simulation_worker.paint_state().paused,"pause and authorship fence",35000):return false
	record["last_slice_ticks"]=int(host.latest_snapshot.tick_index)-first
	return true
func run()->void:
	phase="acid-gen-transplant"
	scene_id="method-coupon"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"revision":"3af38ea9635445c4e415fef8acd688859fd26649","slices":[],"hashes":hashes}
	set_meta("cybersand_feature","shared_workbench")
	var b:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var extent:=Vector2i(SIDE,SIDE)
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(b.call(&"default_liquid_policy"),extent)})
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=SIDE
	if not await until(settled,"ordinary native Workbench available",70000):finish();return
	strata=wb.ensure_strata()
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
	# Identical sacrificial reinforced-concrete coupons; Wall is a reagent
	# catch/test jig, not authored architectural geometry.
	setup.edits=[[52,174,4,164,1],[120,174,4,164,1],[52,334,72,4,1],[56,230,64,4,58],
		[146,174,4,164,1],[214,174,4,164,1],[146,334,72,4,1],[150,230,64,4,58],
		[318,44,112,96,62]]
	var doc:=Document.default_document(extent)
	doc.presentation.enabled=false
	if not check(strata.load_document({"setup":setup,"document":doc}),"independent target coupon installed"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"target document ready",70000):finish();return
	var target:=await play_bytes()
	if not check(not target.is_empty() and named(BEFORE),"ordinary named target backup before generator swap"):finish();return
	var path:=ProjectSettings.globalize_path("user://workbench/setup-"+BEFORE+".json")
	var backup_hash:=FileAccess.get_sha256(path)
	if not check(backup_hash.length()==64,"target backup has stored bytes"):finish();return
	record.backup_sha=backup_hash
	var dlg:ConfirmationDialog=wb._generated_dialog
	dlg.open_new()
	dlg._architecture_button.pressed.emit()
	var proj:Dictionary=Project.default_project()
	proj.automatic_tunnels=false
	proj.extent=[SIDE,SIDE];proj.zone_scale=128;proj.seed=681107
	proj.styles=[]
	for row:Array in [["cathedral-megaframe",62.0],["metabolist-spine",38.0]]:
		var preset:Array=Project.builtin_presets().filter(func(x:Dictionary)->bool:return x.id==row[0])
		if not check(preset.size()==1,"allowed donor style "+row[0]):finish();return
		proj.styles.append({"enabled":true,"share":row[1],"preset":preset[0]})
	if not check(dlg._architecture.set_project(proj),"stock GEN project accepted"):finish();return
	dlg._architecture._apply()
	if not await until(func()->bool:return dlg._phase in ["ready","failed"],"native GEN completes",90000):finish();return
	if not check(dlg._phase=="ready","native generator accepted recipe"):finish();return
	var packet:Dictionary=dlg._ready_packet.duplicate(true)
	var chosen:=pick(packet.cells)
	record.gen={"seed":681107,"styles":[["cathedral-megaframe",62],["metabolist-spine",38]],"sha":packet.sha256,
		"selection":[chosen.position.x,chosen.position.y,SZ.x,SZ.y],"destination":[STAMP_AT.x,STAMP_AT.y]}
	dlg.confirmed.emit();dlg.hide()
	if not await until(func()->bool:return settled() and not wb._generated_active.is_empty(),"native GEN donor installed",85000):finish();return
	var editor=wb.paint_editor
	editor.selection=chosen
	if not check(editor.copy_selection(),"ordinary Copy queues native donor region"):finish();return
	if not await until(func()->bool:return settled() and not editor.clipboard.is_empty(),"clipboard resolves native donor cells",60000):finish();return
	var stamp:Dictionary=editor.clipboard.duplicate(true)
	var materials:PackedInt32Array=stamp.materials
	var stamp_bytes:=PackedByteArray()
	stamp_bytes.resize(materials.size()*2)
	var nonempty:=0
	for i:int in materials.size():
		stamp_bytes.encode_u16(i*2,materials[i])
		if materials[i]!=0:nonempty+=1
		if not check_cell_source(packet.cells,chosen,i,materials[i]):
			check(false,"clipboard cell differs from actual accepted GEN");finish();return
	check(materials.size()==SZ.x*SZ.y and nonempty>100,"verified complete actual GEN stamp")
	record.gen.nonempty=nonempty
	put("gen-stamp.le16",stamp_bytes)
	if not check(load_named(BEFORE),"ordinary Load reopens the backed-up target"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document() and wb._generated_active.is_empty(),"target restored after donor",80000):finish();return
	var restored:=await play_bytes()
	check(restored==target,"loading after GEN restores exact original target cells")
	check(editor.clipboard.is_empty() and not editor.paste_at(STAMP_AT),"stock clipboard deliberately expires on Load")
	# Opt-in rebind for this one declared, checked stamp in this test harness.
	# Nothing from the old World owner is reused; paste then runs native.
	if not check(FileAccess.get_sha256(path)==backup_hash and Rect2i(0,0,SIDE,SIDE).encloses(Rect2i(STAMP_AT,SZ)), "verified target hash and bounds before binding portable stamp"):finish();return
	stamp.generation=int(host.simulation_worker.paint_state().generation)
	editor.clipboard=stamp
	if not check(editor.paste_at(STAMP_AT),"rebound portable stamp admitted through normal Paste"):finish();return
	if not await until(settled,"native Paste finishes",120000):finish();return
	var pasted:=await play_bytes()
	if not check(stamp_matches(pasted,STAMP_AT,materials),"all pasted material IDs incl. Empty match donor exactly"):finish();return
	for y:int in SIDE:
		for x:int in SIDE:
			if not Rect2i(STAMP_AT,SZ).has_point(Vector2i(x,y)) and val(pasted,x,y)!=val(target,x,y):
				check(false,"paste changed a cell outside selected destination");finish();return
	check(true,"no material changed outside the declared stamp footprint")
	put("01-pasted.le16",pasted)

	var reagent:=PackedInt32Array()
	for y:int in range(215,230):
		for x:int in range(56,120):
			reagent.append_array(PackedInt32Array([x,y,12]))
	if not check(editor.commit_cells(reagent,"Author native Acid above coupon"),"Acid authored only above the cut coupon"):finish();return
	if not await until(settled,"acid paint acknowledges native completion",70000):finish();return
	var before:=await play_bytes()
	put("02-pre-carve.le16",before)
	record.pre_carve=stats(before)
	if not diagnostic_headless:await capture("pre-carve")
	var carved:=before
	for goal:int in [12,24,48,85]:
		if not await carve_for(goal):finish();return
		carved=await play_bytes()
		var s:=stats(carved)
		s["native_ticks"]=record.last_slice_ticks
		record.slices.append(s)
		if int(s.cut.get("58",256))<25:break
	put("03-native-carve.le16",carved)
	if not diagnostic_headless:await capture("acid-carved")
	var final_stats:=stats(carved)
	check(int(final_stats.cut.get("58",256))<58,"acid removes most concrete from the cut coupon before any cleanup")
	check(int(final_stats.control.get("58",0))==256,"unexposed twin stays intact")
	check(final_stats.acid_outside_catch==0,"no detected Acid escapes the test catch")
	var cleanup:=PackedInt32Array()
	for y:int in SIDE:
		for x:int in SIDE:
			if val(carved,x,y)==12:cleanup.append_array(PackedInt32Array([x,y,0]))
	record.acid_cells_erased=cleanup.size()/3
	if not cleanup.is_empty():
		if not check(editor.commit_cells(cleanup,"Remove remaining Acid only"),"cleanup erases Acid IDs only, not concrete"):finish();return
		if not await until(settled,"cleanup native edit settles",70000):finish();return
	var clean:=await play_bytes()
	put("04-clean.le16",clean)
	check(stats(clean).acid==0,"zero Acid remains before flatten")
	check(stamp_matches(clean,STAMP_AT,materials),"native paste unchanged by carving")
	var pre_identity:=play_identity()
	var flatten:Dictionary=wb.request_flatten()
	if not check(flatten.get("ok",false),"ordinary Flatten admits quiet native owner"):finish();return
	if not await until(func()->bool:return not wb.is_flatten_pending(),"Flatten completes",75000):finish();return
	var flat:Dictionary=wb.get_flatten_status()
	record.flatten=flat
	check(flat.get("status")=="complete" and flat.sha256==digest(clean),"flatten adopted the exact cleaned material plane")
	check(wb.applied.edits.is_empty() and wb._generated_active.is_empty() and not editor.history_available("undo"),"Flatten retires old edit, GEN and Undo history")
	check(pre_identity==play_identity(),"paused Flatten leaves live world and tick identity intact")
	if not check(named(AFTER),"Flattened candidate written to a distinct named save"):finish();return
	if not check(load_named(AFTER),"ordinary named reload of flattened result"):finish();return
	if not await until(settled,"flattened save loaded",75000):finish();return
	var result:=await play_bytes()
	check(clean==result,"exact cleaned native material plane survives save/reload")
	check(FileAccess.get_sha256(path)==backup_hash,"original backup remains byte-identical")
	record.saved_sha=FileAccess.get_sha256(ProjectSettings.globalize_path("user://workbench/setup-"+AFTER+".json"))
	if not diagnostic_headless:await capture("flat-reloaded")
	finish()
func check_cell_source(cells:PackedByteArray,region:Rect2i,i:int,m:int)->bool:
	return cells[(region.position.y+i/SZ.x)*SIDE+region.position.x+i%SZ.x]==m
```

## tidy.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"
const FIRST:="acid-stamp-coupon-flattened"
const TIDY:="acid-stamp-coupon-tidied"
const FIRST_SHA:="7de5c5a199fde64b6e5353b7c70968ef51d740e3a037e6714c6feed7cb8043e1"
const BACKUP_SHA:="b111926c8d1d46631c5d84c49abf1a8d7a9d18693f5b6696707b919614be05b5"
func path_for(s:String)->String:
	return ProjectSettings.globalize_path("user://workbench/setup-"+s+".json")
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase="carve-speckle-cleanup"
	session_setup()
	if not await until(settled,"ordinary Workbench ready",70000):finish();return
	strata=wb.ensure_strata()
	if not check(FileAccess.get_sha256(path_for(FIRST))==FIRST_SHA and FileAccess.get_sha256(path_for("acid-stamp-coupon-before"))==BACKUP_SHA,"exact named candidates verified before cleanup"):finish();return
	wb._name.text=FIRST
	if not check(wb.load_setup(),"open unmodified first flattened coupon"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"exact named native workpiece loaded",70000):finish();return
	var initial:=await play_bytes()
	if not check(digest(initial)=="a2f2752561121c0099c2ecd9adcdda693b8fbb93202b2aa7b1cd43da25cb6186","native source matches certified acid-only cleanup"):finish();return
	var points:Array=JSON.parse_string(FileAccess.get_file_as_string(output.path_join("specks.json")))
	var edits:=PackedInt32Array()
	var expected:=initial.duplicate()
	if not check(points.size()==25,"only 25 detached speckle cells selected"):finish();return
	for p:Array in points:
		var x:=int(p[0]);var y:=int(p[1])
		if not Rect2i(57,230,62,4).has_point(Vector2i(x,y)) or expected.decode_u16((y*512+x)*2)!=58:
			check(false,"speckle must be inside cut, not attached edge or other geometry");finish();return
		edits.append_array(PackedInt32Array([x,y,0]))
		expected.encode_u16((y*512+x)*2,0)
	if not check(wb.paint_editor.commit_cells(edits,"Tidy detached concrete flecks only"),"native Erase restricted to verified flecks"):finish();return
	if not await until(settled,"speck erase confirmed",70000):finish();return
	var polished:=await play_bytes()
	record.edit_receipt=wb.paint_editor.last_receipt
	record.edit_message=wb.message
	var debug:=FileAccess.open(output.path_join("tidy-attempt.le16"),FileAccess.WRITE)
	debug.store_buffer(polished);debug.close()
	if not check(polished==expected,"only the approved 25 speck cells changed"):finish();return
	var width:=0;var current:=0
	for x:int in range(56,120):
		var open:=true
		for y:int in range(230,234):
			if polished.decode_u16((y*512+x)*2)!=0:open=false
		current=current+1 if open else 0
		width=maxi(width,current)
	check(width==63,"63-cell continuous open width, attached edge untouched")
	record.open_width=width
	record.erased_specks=points.size()
	if not check(wb.request_flatten().get("ok",false),"native Flatten accepts tidied material workpiece"):finish();return
	if not await until(func()->bool:return not wb.is_flatten_pending(),"native Flatten complete",70000):finish();return
	check(wb.get_flatten_status().get("sha256")==digest(expected) and wb.applied.edits.is_empty(),"exact tidy plane baked; edit history retired")
	wb._name.text=TIDY
	if not check(wb.save_setup(),"save a new tidied candidate without replacing either backup"):finish();return
	if not check(wb.load_setup(),"reload exact tidied candidate"):finish();return
	if not await until(settled,"tidied candidate native admission",70000):finish();return
	var final:=await play_bytes()
	check(final==expected,"tidied plane survives ordinary save/reload byte for byte")
	check(FileAccess.get_sha256(path_for(FIRST))==FIRST_SHA and FileAccess.get_sha256(path_for("acid-stamp-coupon-before"))==BACKUP_SHA,"both originals still byte-identical")
	record.material_sha=digest(final)
	record.save_sha=FileAccess.get_sha256(path_for(TIDY))
	var f:=FileAccess.open(output.path_join("05-tidied.le16"),FileAccess.WRITE)
	f.store_buffer(final);f.close()
	if not diagnostic_headless:
		wb._camera.select(0);wb._set_view(Vector2.ZERO,Vector2i(512,512));await capture("tidied-reload")
	finish()
func session_setup()->void:
	scene_id="method-coupon"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	set_meta("cybersand_feature","shared_workbench")
	var b:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(b.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for s:SpinBox in wb._extent:s.value=512
```

## run.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../../.." && pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -n 9
export STRATA_EVIDENCE="$P/evidence" STRATA_REPORT="$P/evidence/receipt.json"
export XDG_DATA_HOME="$P/profile/data" XDG_CONFIG_HOME="$P/profile/config" XDG_CACHE_HOME="$P/profile/cache" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY=101
mkdir -p "$XDG_DATA_HOME" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME"
timeout 480 bash pilot-work/common/with-display.sh godot --max-fps 60 --rendering-method gl_compatibility --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/witness.gd"
```

## tidy.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../../.." && pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -n 9
export STRATA_EVIDENCE="$P/evidence" STRATA_REPORT="$P/evidence/tidy.json"
export XDG_DATA_HOME="$P/profile/data" XDG_CONFIG_HOME="$P/profile/config" XDG_CACHE_HOME="$P/profile/cache" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY=101
mkdir -p "$XDG_DATA_HOME" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME"
timeout 480 bash pilot-work/common/with-display.sh godot --max-fps 60 --rendering-method gl_compatibility --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/tidy.gd"
```

## select-specks.py

```python
"""Select only detached, tiny concrete islands from this exact coupon."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import label

p = Path(__file__).resolve().parent / "evidence"
a = np.fromfile(p / "04-clean.le16", "<u2").reshape(512, 512)
components, n = label(a[230:234, 56:120] == 58)
specks = []
for i in range(1, n + 1):
    y, x = np.where(components == i)
    if x.size <= 6 and np.all((x > 0) & (x < 63)):
        specks.extend([[int(u)+56, int(v)+230] for u,v in zip(x,y)])
specks.sort(key=lambda v: (v[1],v[0]))
assert len({tuple(v) for v in specks}) == len(specks) == 25
(p / "specks.json").write_text(json.dumps(specks) + "\n")
```

## evidence/receipt.json

```json
{
	"acid_cells_erased": 960,
	"backup_sha": "b111926c8d1d46631c5d84c49abf1a8d7a9d18693f5b6696707b919614be05b5",
	"checks": 76,
	"completed": true,
	"failures": [],
	"flatten": {
		"adoption_usec": 165,
		"authoring_generation": 2,
		"byte_count": 524288,
		"capture_usec": 3286,
		"copy_usec": 933,
		"extent": "(512, 512)",
		"generation": 5,
		"native_boundary_usec": 3297,
		"native_generation": 5,
		"reason": "",
		"revision": 12874,
		"sha256": "a2f2752561121c0099c2ecd9adcdda693b8fbb93202b2aa7b1cd43da25cb6186",
		"stage_usec": 2638,
		"status": "complete",
		"tick": 197,
		"total_usec": 118761,
		"transfer_usec": 16
	},
	"framebuffers": {
		"acid-carved": {
			"content_scale_factor": 1.0,
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"flat-reloaded": {
			"content_scale_factor": 1.0,
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"pre-carve": {
			"content_scale_factor": 1.0,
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
	"gen": {
		"destination": [
			318,
			44
		],
		"nonempty": 4542,
		"seed": 681107,
		"selection": [
			72,
			16,
			112,
			96
		],
		"sha": "8f57c3602fbbdc63a35cb1d625554a7ea5cbcb2d5ca8f220aaf082c0e9304e5d",
		"styles": [
			[
				"cathedral-megaframe",
				62
			],
			[
				"metabolist-spine",
				38
			]
		]
	},
	"hashes": {
		"01-pasted.le16": "eee568b123fd14bc1b52f731fb77ccb26feee77fe74532d1ed23af8b629e777e",
		"02-pre-carve.le16": "de89e7678f5c7710a5e705e725d5324147219403c406180ce44c00d593298995",
		"03-native-carve.le16": "8f005e004f6cab2adfb8e5ca15dc67d81b096e2d62bd814b896e7da1f90b10c5",
		"04-clean.le16": "a2f2752561121c0099c2ecd9adcdda693b8fbb93202b2aa7b1cd43da25cb6186",
		"gen-stamp.le16": "92b150a9d20e946f4305a2bf187bf3157c65cd57261f4780a83c4c8d647efeea"
	},
	"last_slice_ticks": 92,
	"pre_carve": {
		"acid": 960,
		"acid_outside_catch": 0,
		"control": {
			"58": 256
		},
		"cut": {
			"58": 256
		}
	},
	"revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"saved_sha": "7de5c5a199fde64b6e5353b7c70968ef51d740e3a037e6714c6feed7cb8043e1",
	"slices": [
		{
			"acid": 960,
			"acid_outside_catch": 0,
			"control": {
				"58": 256
			},
			"cut": {
				"0": 6,
				"12": 189,
				"58": 61
			},
			"native_ticks": 18
		},
		{
			"acid": 960,
			"acid_outside_catch": 0,
			"control": {
				"58": 256
			},
			"cut": {
				"0": 230,
				"58": 26
			},
			"native_ticks": 32
		},
		{
			"acid": 960,
			"acid_outside_catch": 0,
			"control": {
				"58": 256
			},
			"cut": {
				"0": 230,
				"58": 26
			},
			"native_ticks": 55
		},
		{
			"acid": 960,
			"acid_outside_catch": 0,
			"control": {
				"58": 256
			},
			"cut": {
				"0": 230,
				"58": 26
			},
			"native_ticks": 92
		}
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 25007,
		"generation": 5,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 9,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 9,
		"session_id": "af9ac740ce5176ae6fc5e6727bd49f2c"
	}
}
```

## evidence/tidy.json

```json
{
	"checks": 25,
	"completed": true,
	"edit_message": "Tidy detached concrete flecks only completed · 25 cells confirmed and recorded.",
	"edit_receipt": {
		"after": [
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0,
			0
		],
		"applied": 25,
		"authoring_generation": 1,
		"backend": "CyberNativeCellWorld",
		"before": [
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58,
			58
		],
		"cells": [
			59,
			231,
			0,
			75,
			232,
			0,
			77,
			232,
			0,
			83,
			232,
			0,
			87,
			232,
			0,
			61,
			233,
			0,
			64,
			233,
			0,
			67,
			233,
			0,
			70,
			233,
			0,
			73,
			233,
			0,
			75,
			233,
			0,
			80,
			233,
			0,
			83,
			233,
			0,
			85,
			233,
			0,
			89,
			233,
			0,
			92,
			233,
			0,
			94,
			233,
			0,
			98,
			233,
			0,
			100,
			233,
			0,
			102,
			233,
			0,
			105,
			233,
			0,
			111,
			233,
			0,
			114,
			233,
			0,
			115,
			233,
			0,
			117,
			233,
			0
		],
		"changed": 25,
		"checked": 25,
		"elapsed_usec": 16561,
		"generation": 3,
		"kind": "edit",
		"maximum_slice_usec": 105,
		"observed_generation": 3,
		"operation_id": 1,
		"reason": "",
		"recovery_possible": true,
		"requested_cells": 25,
		"revision": 28,
		"slices": 2,
		"status": "completed",
		"termination": "completed",
		"tick": 0
	},
	"erased_specks": 25,
	"failures": [],
	"framebuffers": {
		"tidied-reload": {
			"content_scale_factor": 1.0,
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
	"material_sha": "6b51be66f8462d8bfebb5d13e92d703944a0c1b7d909b2771749f6c0dbe5003e",
	"open_width": 63,
	"save_sha": "f304dc4a11f89d981ababfb9ec474bfa4b1e56b4bd015dce1065e3c3335f69da",
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 56104,
		"generation": 3,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 6,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 6,
		"session_id": "f0ca6f25174a03f33d5b0fc267e8de2a"
	}
}
```

## evidence/tidy-initial-refusal.json

```json
{
	"checks": 13,
	"completed": true,
	"edit_message": "Paint cells must be unique and in exact row-major order.",
	"edit_receipt": {},
	"failures": [
		"only the approved 25 speck cells changed"
	],
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 48184,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "56428f3843eb792138ef9ea044f5e6c7"
	}
}
```
