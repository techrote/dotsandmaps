extends "res://tools/qualify_workbench_strata2.gd"
const SIDE:=Vector2i(2048,2048)
const SRC:=Rect2i(193,448,63,64)
const DEST:=Vector2i(631,1792)
const CTRL:="slot01-hanging-gate-exit-trim-draft"
const SAVE:="slot01-hanging-gate-transit-crane"
const CONTROL_SHA:="320d8450be3fceca4837fb95298b022d270907adc50b41d997181d3c20014a6d"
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
	phase="hanging-gate-transit-crane"
	scene_id="slot01-renewal"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","donor_xywh":[193,448,63,64],"destination_xy":[631,1792],"test_only":true}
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
	if not check(digest(stock)=="da3192720d3ffde7620438b361494c92f69f9640d4dde6662f0c69da282f3338","stock A native identification"):finish();return
	await plot("control-transit",Vector2(540,1710),Vector2i(360,241))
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
			if x==0 and cell(stock,DEST.x-1,DEST.y+y)!=0:touches+=1
	record.stamp_sha=digest(stamp_bytes)
	record.changed_cells=changed;record.attached_side_cells=touches
	if not check(changed==1256 and touches==48,"stamp independently fits empty work area and has verified side attachment"):finish();return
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
	await plot("candidate-transit",Vector2(540,1710),Vector2i(360,241))
	await plot("candidate-overview",Vector2.ZERO,SIDE)
	if not check(wb.request_flatten().get("ok",false),"native Flatten on quiet authored candidate"):finish();return
	if not await until(func()->bool:return settled() and not wb.is_flatten_pending(),"native Flatten completes",90000):finish();return
	if not check(wb.get_flatten_status().get("sha256")==digest(result) and wb.applied.edits.is_empty(),"material-only exact flatten and edits cleared"):finish();return
	wb._name.text=SAVE
	if not check(wb.save_setup(),"separate candidate save"):finish();return
	var saved:=ProjectSettings.globalize_path("user://workbench/setup-"+SAVE+".json")
	if not check(load_named(SAVE),"ordinary candidate reload"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"candidate material ready after reload",90000):finish();return
	check(await play_bytes()==result and FileAccess.get_sha256(path)==CONTROL_SHA,"exact whole native plane on reload and baseline retained")
	var actor:Dictionary=host.physical_actor_session.workbench_actor_state(1) if host.physical_actor_session!=null else {}
	check(not actor.is_empty() and Vector2(actor.position).distance_to(Vector2(60,1810))<0.25,"baked Arcadelander preserved at exact start")
	check(not strata.document().presentation.enabled and strata.presenter.effective_visible("play"),"Play-only Comfort retained")
	record.saved_sha=FileAccess.get_sha256(saved)
	finish()
