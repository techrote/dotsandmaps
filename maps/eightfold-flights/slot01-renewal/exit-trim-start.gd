extends "res://tools/qualify_workbench_strata2.gd"
const SIDE:=Vector2i(2048,2048)
const OLD:="slot01-hanging-gate-pilot-draft"
const SAVE:="slot01-hanging-gate-exit-trim-draft"
const SHA:="366a356dcbfe48da035f500ab37dce8b919d8073081edf11160237652083ef62"
const OLD_SHA:="d458f3ce418f30a936807a7ad1f50ebe579e5aabc00489029f52e13e4c2b0b7b"
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func plot(name:String,origin:Vector2,size:Vector2i)->void:
	wb._camera.select(0);wb._set_view(origin,size)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]
func run()->void:
	phase="hanging-gate-exit-trim"
	scene_id=SAVE
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","spawn":[60,1810],"test_only":true}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench ready",75000):finish();return
	strata=wb.ensure_strata()
	var old_path:=ProjectSettings.globalize_path("user://workbench/setup-"+OLD+".json")
	wb._name.text=OLD
	if not check(FileAccess.get_sha256(old_path)==OLD_SHA and wb.load_setup(),"exact immutable named-start control loaded"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document(),"draft ready",75000):finish();return
	var exact:=await play_bytes()
	if not check(exact.size()==8388608 and digest(exact)==SHA,"exact prior qualified material plane"):finish();return
	var control_hash:=digest(exact)
	exact=FileAccess.get_file_as_bytes(output.path_join("trim.le16"))
	if not check(exact.size()==8388608 and digest(exact)=="da3192720d3ffde7620438b361494c92f69f9640d4dde6662f0c69da282f3338","exact occupancy-preserving exit trim candidate"):finish();return
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),SIDE)
	setup.actors=[Setup.instance("arcadelander",1,Vector2(60,1810))]
	setup.selected=1;setup.next_id=2
	var doc:=Document.default_document(SIDE);doc.presentation.enabled=false;doc.presentation.parallax_strength=0.0
	var baseline:Dictionary={"schema":1,"extent":SIDE,"cells":exact,"sha256":digest(exact)}
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"native named-start candidate loaded"):finish();return
	if not await until(func()->bool:return settled() and host.physical_actor_session!=null,"native Arcadelander ready",90000):finish();return
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary Arcadelander seat"):finish();return
	if not await until(settled,"pilot ready for save",75000):finish();return
	wb._name.text=SAVE
	if not check(wb.save_setup() and wb.load_setup(),"ordinary native save and reload"):finish();return
	if not await until(func()->bool:return settled() and host.physical_actor_session!=null,"reloaded native actor ready",90000):finish();return
	check(await play_bytes()==exact and FileAccess.get_sha256(old_path)==OLD_SHA,"unchanged exact terrain and frozen source")
	var state:Dictionary=host.physical_actor_session.workbench_actor_state(1)
	check(not state.is_empty() and Vector2(state.position).distance_to(Vector2(60,1810))<0.25,"baked actor at specified spawn after load")
	check(not strata.document().presentation.enabled and strata.presenter.effective_visible("play"),"Play-only Comfort after load")
	record.pilot_id_after_load=wb.pilot_id()
	record.material_sha=digest(exact)
	record.control_sha=control_hash
	record.start_sha=FileAccess.get_sha256(ProjectSettings.globalize_path("user://workbench/setup-"+SAVE+".json"))
	if not diagnostic_headless:
		await plot("hanging-gate-spawn",Vector2(0,1738),Vector2i(204,151))
		await plot("hanging-gate-touch-and-go",Vector2(900,1855),Vector2i(296,192))
		await plot("hanging-gate-berth-close",Vector2(964,1910),Vector2i(212,138))
	finish()
