# Slot 01: a shorter acid pass cleans up, but does not earn a new route

2026-12-06 08:00 UTC workshop. Active workpiece: Hanging Gate, stock 2048 GEN A (Interlock Brutalism 48%, Suspended Arcology 32%, Metabolist Spine 20%, seed 681107). Native engine `3af38ea9635445c4e415fef8acd688859fd26649`; Godot 4.7.2 Linux compatibility path. See `01-native-gen-selection.md` for the unchanged baseline and exact generator inputs. All runs were on separate transient native worlds loaded from the immutable control.

**Question.** Does the thinner stock shelf near (1040,1680) let a short Acid cut create a clearly different traversable descent from (1040,1648) to (1040,1732)? Use a 105×29 measurement core at (1000,1678), temporarily contain the native Acid with game Wall added only in formerly Empty cells, and never clear GEN supports with Erase. Clean only residual Acid and the disposable jig. Native Steel Plate (62) and Aluminium Panel (114) are the actual stock shelf surfaces; use the native material render as art authority.

| Run | Native result | Decision |
| --- | --- | --- |
| Broad initial feed + rewetting | 37/49/72 ticks, then three 48–49 tick refeeds. Removed 1,067/1,089 core stock solids. At final pause, 29 Acid cells had escaped the cleanup extent, and downstream changes included Frosted Glass (121). 52 procedural checks passed, one residual-Acid check failed. | Reject: not contained, unrelated architecture corroded. No cleanup retry on this workpiece. |
| Short feed, earlier false floor | Two pulses of 37+49 observed native ticks, 1,021/1,089 stock core solids removed. Outside the core the changed stock remains nearby: whole-map changed bounds x1024–1111/y1680–1713, 1,071 cells (223 ID62, 848 ID114), 50 outside core. Native cleanup reverted Acid and the temporary catch, leaving zero Acid. 30 checks, zero failures. Exact cleaned plane SHA-256 `1399c250e9e2efa35dd601d053779e84995a3e689773ebd4508821f99038d375`. | Accept as a controlled corrosion experiment only. Reject as map geometry. |

**Traversal and art comparison.** In a padded local crop, the shorter deposit moved the best sampled circle-clearance band from 30 to 32 cells; at 32 the uncut shelf fails connectivity. At 24–30 the uncut shelf already rounds the left edge, and the new corridor still rounds that same edge. The 32-cell path also rounds left, x≈993 at y1699–1727, not through a distinct second passage. These are clearance screens, not flights. Matched native renderer crops in `native/thin-short/comparison.jpg` showed the cut deleted a crisp, readable cantilever and replaced it with a trail of isolated flecks; it does not read as a new opening. Stock and the clean variant each passed 10 native rendering/byte readback assertions. Neither variant was flown in this pass. No production edit, stamp, Flatten or saved map promotion occurred. SHA check verified the immutable control still matches `83baa223dc2be7fb7a4235c614481e54fcdc896070d6341a55e696a1f6454e6b`.

**Next.** Stop attempting full openings on these two shelves. First choose a demonstrable flight journey through stock open GEN architecture and fly a baseline with Arcadelander. An offline screen found no fully encircled sizeable solid island with a clearance-radius ≥24 margin on stock A, so do not assume an easy closed loop; seek a distinct optional branch or a zoned route alternative, or change this same slot's source recipe on evidence. Then use a small native donor stamp as a recognizable landmark outside the flight envelope, and use short contained Acid where the adjacent surface and navigation benefit, not to meet a cosmetic cutting quota. Keep the pack independent of experimental #963.

### `seam-thin.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
const BOX:=Rect2i(994,1656,117,74)
const CORE:=Rect2i(1000,1678,105,29)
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
	phase="slot01-thin-shelf-acid"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	record={"material_basis":"actual stock GEN A","test_only":true,"core":[1000,1678,105,29],"pulses":[]}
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
			if (x<1000 or x>=1105 or y>=1726) and at(stock,x,y)==0:m=1
			elif y in range(1662,1678) and at(stock,x,y)==0:m=12
			if m!=0:jig.append_array(PackedInt32Array([x,y,m]))
	if not check(wb.paint_editor.commit_cells(jig,"temporary game-Wall catch and game Acid pulse"),"bounded native test jig admitted"):finish();return
	if not await until(settled,"native edit receipt completed",110000):finish();return
	var before:=await play_bytes()
	check(int(measure(before,before).acid_total)>1000,"native Acid present before experiment")
	for ticks:int in [36,48,72]:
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
		store_bytes("pulse-%s.le16" % record.pulses.size(),q)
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
		if row.unbroken_open_columns>=76:break
	store_bytes("last-with-jig.le16",current)
	var cleanup:=PackedInt32Array()
	for y:int in range(BOX.position.y-2,BOX.end.y+2):
		for x:int in range(BOX.position.x-2,BOX.end.x+2):
			if at(current,x,y)==12 or (at(current,x,y)==1 and at(stock,x,y)==0 and BOX.has_point(Vector2i(x,y)) and (x<1000 or x>=1105 or y>=1726)):
				cleanup.append_array(PackedInt32Array([x,y,0]))
	if not cleanup.is_empty():
		if not check(wb.paint_editor.commit_cells(cleanup,"remove residual Acid and disposable catch only"),"cleanup removes only Acid or authoring jig"):finish();return
		if not await until(settled,"cleanup committed",80000):finish();return
	var clean:=await play_bytes()
	record.clean=measure(stock,clean)
	record.cleaned_cells=cleanup.size()/3
	store_bytes("clean.le16",clean)
	check(int(record.clean.acid_total)==0,"zero Acid remains after native erase")
	check(FileAccess.get_sha256(path)==SHA,"GEN A backup remains byte-identical")
	finish()

```

### `seam-thin-short.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
const BOX:=Rect2i(994,1656,117,60)
const CORE:=Rect2i(1000,1678,105,29)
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
	phase="slot01-short-shelf-acid"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	record={"material_basis":"actual stock GEN A","test_only":true,"core":[1000,1678,105,29],"pulses":[]}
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
			if (x<1000 or x>=1105 or y>=1712) and at(stock,x,y)==0:m=1
			elif y in range(1662,1678) and at(stock,x,y)==0:m=12
			if m!=0:jig.append_array(PackedInt32Array([x,y,m]))
	if not check(wb.paint_editor.commit_cells(jig,"temporary game-Wall catch and game Acid pulse"),"bounded native test jig admitted"):finish();return
	if not await until(settled,"native edit receipt completed",110000):finish();return
	var before:=await play_bytes()
	check(int(measure(before,before).acid_total)>1000,"native Acid present before experiment")
	for ticks:int in [36,48]:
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
		store_bytes("pulse-%s.le16" % record.pulses.size(),q)
	var current:=await play_bytes()
	record.refeeds=[]
	for attempt:int in range(0):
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
		if row.unbroken_open_columns>=76:break
	store_bytes("last-with-jig.le16",current)
	var cleanup:=PackedInt32Array()
	for y:int in range(BOX.position.y-2,BOX.end.y+2):
		for x:int in range(BOX.position.x-2,BOX.end.x+2):
			if at(current,x,y)==12 or (at(current,x,y)==1 and at(stock,x,y)==0 and BOX.has_point(Vector2i(x,y)) and (x<1000 or x>=1105 or y>=1712)):
				cleanup.append_array(PackedInt32Array([x,y,0]))
	if not cleanup.is_empty():
		if not check(wb.paint_editor.commit_cells(cleanup,"remove residual Acid and disposable catch only"),"cleanup removes only Acid or authoring jig"):finish();return
		if not await until(settled,"cleanup committed",80000):finish();return
	var clean:=await play_bytes()
	record.clean=measure(stock,clean)
	record.cleaned_cells=cleanup.size()/3
	store_bytes("clean.le16",clean)
	check(int(record.clean.acid_total)==0,"zero Acid remains after native erase")
	check(FileAccess.get_sha256(path)==SHA,"GEN A backup remains byte-identical")
	finish()

```

### `measure-thin.py`

```
"""Compare exact native post-clean material cells against stock A."""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt, label
p=Path(__file__).resolve().parent
initial=np.fromfile(p/'A/native.mat8','u1').reshape(2048,2048)
clean=np.fromfile(p/'native'/sys.argv[1]/'clean.le16','<u2').reshape(2048,2048)
def metrics(mat):
    crop=mat[1584:1816,928:1168]
    dt=distance_transform_edt(np.pad(crop==0,1))[1:-1,1:-1]
    a=(1648-1584,1040-928)
    b=(1732-1584,1040-928)
    trials={}
    for radius in (2,4,8,12,16,20,24,28,32,36,40):
        lab,_=label(dt>=radius)
        trials[radius]=bool(lab[a] and lab[a]==lab[b])
    return {'endpoint_distance_cells':[round(float(dt[a]),2),round(float(dt[b]),2)],
            'connected_xy_4_at_radius':trials,'widest_tested_radius':max([0]+[r for r,v in trials.items() if v])}
result={'control_geometry':metrics(initial),'clean_geometry':metrics(clean),
        'global_differences':int((clean!=initial).sum()),
        'zero_acid':bool(not (clean==12).any()),
        'changed_original_materials':{str(k):int(((initial==k)&(initial!=clean)).sum()) for k in np.unique(initial[initial!=clean])}}
(p/'native'/sys.argv[1]/'clearance.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))

```

### `capture-shelf.gd`

```
extends "res://tools/qualify_workbench_strata2.gd"
const SIDE:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase="slot01-shelf-native-visual-control"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	var base:=OS.get_environment("PROBE_DATA")
	var variant:=OS.get_environment("SHELF_VARIANT")
	record={"variant":variant}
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
	var exp:=PackedByteArray()
	if variant=="stock":
		var expected:=FileAccess.get_file_as_bytes(base.path_join("A/native.mat8"))
		exp.resize(expected.size()*2)
		for i:int in expected.size():exp.encode_u16(i*2,expected[i])
	else:
		exp=FileAccess.get_file_as_bytes(base.path_join("native/thin-short/clean.le16"))
	var baseline:Dictionary={"schema":1,"extent":SIDE,"cells":exp,"sha256":digest(exp)}
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),SIDE)
	var doc:=Document.default_document(SIDE);doc.presentation.enabled=false
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"exact material plane admitted"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"ordinary native admission",90000):finish();return
	if not check(await play_bytes()==exp,"exact stored material cells"):finish();return
	record.material_sha=baseline.sha256
	await plot(variant+"-overview",Vector2(592,1330),Vector2i(1000,599))
	await plot(variant+"-shelf",Vector2(908,1601),Vector2i(302,169))
	finish()
func plot(name:String,origin:Vector2,extent:Vector2i)->void:
	wb._camera.select(0);wb._set_view(origin,extent)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]

```

### `stock-flight-loops.py`

```
"""Screen loops around material islands for stock A. Clearance is not flight."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt, label, find_objects, binary_dilation
p=Path(__file__).resolve().parent
a=np.fromfile(p/'A/native.mat8','u1').reshape(2048,2048)
d=distance_transform_edt(np.pad(a==0,1))[1:-1,1:-1]
screen=[]
for radius in (24,28,30,32):
    blocked=d<radius
    blocks,n=label(blocked,structure=np.ones((3,3),bool))
    gaps,_=label(~blocked)
    areas=np.bincount(gaps.ravel())
    for i,s in enumerate(find_objects(blocks),1):
        if s is None: continue
        y,x=s
        if min(y.start,x.start,2048-y.stop,2048-x.stop)<50:continue
        h,w=y.stop-y.start,x.stop-x.start
        if min(h,w)<62 or max(h,w)<100:continue
        y0,x0=y.start-1,x.start-1
        r=np.s_[y0:y.stop+1,x0:x.stop+1]
        mask=blocks[r]==i
        rim=binary_dilation(mask)&~mask
        g=np.unique(gaps[r][rim]);g=g[g>0]
        if len(g)!=1 or areas[g[0]]<8000:continue
        # One-pixel rim approximates the two passes around a distinct island.
        regions=[(int(j+x0),int(k+y0)) for k,j in np.argwhere(rim)]
        screen.append({'clearance':radius,'box_xywh':[x.start,y.start,w,h],'island_cells':int(mask.sum()),'rim_cells':len(regions),'connected_clear_area':int(areas[g[0]])})
screen.sort(key=lambda s:(-s['clearance'],-s['rim_cells']))
(p/'stock-flight-loops.json').write_text(json.dumps(screen,indent=2)+'\n')
for row in screen[:10]:print(row)

```
