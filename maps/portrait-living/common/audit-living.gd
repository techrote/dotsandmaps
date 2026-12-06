extends "res://tools/qualify_workbench_strata2.gd"
# External clean named-load witness. Native Play readback, not the rendered image.
# Leaves controller ownership as saved, and sends no player or NPC actions.
var count_ticks:int = 300
const Fleet = preload("res://scripts/gcr_review_fleet.gd")
const Flight = preload("res://scripts/physical_flight_profile.gd")
const Cat = preload("res://scripts/workbench_actor_catalog.gd")
const Usable = preload("res://scripts/usable_catalog.gd")
var ids: Array[int] = []

func wanted(name: String) -> Array[int]:
	var result: Array[int] = []
	for s in OS.get_environment(name).split(",",false): result.append(int(s))
	return result

func mass_diff(a: PackedByteArray,b: PackedByteArray,selected: Array[int],w:int) -> Dictionary:
	var n0:=0
	var n1:=0
	var vacant:=0
	var new:=0
	var bottom0:=-1
	var bottom1:=-1
	for i:int in range(0,a.size(),2):
		var v0:=a.decode_u16(i) in selected
		var v1:=b.decode_u16(i) in selected
		if v0:
			n0+=1
			bottom0=maxi(bottom0,i/(w*2))
		if v1:
			n1+=1
			bottom1=maxi(bottom1,i/(w*2))
		if v0 and not v1:vacant+=1
		if v1 and not v0:new+=1
	return {"ids":selected,"cells_before":n0,"cells_after":n1,"vacated":vacant,"newly_occupied":new,"bottom_y_before":bottom0,"bottom_y_after":bottom1}

func take_actor_sample(session:Node, current:Dictionary, base:Dictionary, time:int) -> void:
	for id in ids:
		var state:Dictionary=session.workbench_actor_state(id)
		var ctl:Dictionary=session.workbench_control(id)
		if state.is_empty() or ctl.is_empty(): continue
		var row:Dictionary=current[id]
		var p:Vector2=state.position
		row.max_displacement=maxf(float(row.max_displacement),p.distance_to(base[id]))
		row.max_horizontal=maxf(float(row.max_horizontal),absf(p.x-Vector2(base[id]).x))
		row.accepted=ctl.accepted
		row.rejected=ctl.rejected
		row.end=[p.x,p.y]
		row.error=ctl.error
		var diag:Dictionary=ctl.get("diagnostics",{})
		var intent:Dictionary=diag.get("ambient",{}).get("intent",{})
		var override:String=str(intent.get("active_override",""))
		if not override.is_empty():
			row.overrides[override]=int(row.overrides.get(override,0))+1
		if not intent.is_empty() and row.trace.size()<120:
			var d:Vector2=intent.get("direction",Vector2.ZERO)
			var target_info:Dictionary={}
			for mid in diag.get("environment",{}).get("materials",{}):
				var raw:Variant=diag.environment.materials[mid]
				if not raw is Dictionary: continue
				if raw.has("nearest"):
					var target:Vector2=raw.nearest
					target_info[str(mid)]={"nearest":[target.x,target.y],"dot_toward":d.dot(target-p)}
			row.trace.append({"t":time,"pos":[p.x,p.y],"intent":[d.x,d.y],"pace":intent.get("pace"),"override":override,"observed_materials":target_info})

func is_flyer(model:String)->bool:
	return Fleet.index_for_id(model)>=0 or StringName(model) in Flight.IDS or Cat.definition(model).get("profile",{}).get("movement","") in ["flight","hover"]

func run() -> void:
	scene_id=OS.get_environment("LIVING_LABEL")
	phase="independent-native-sample"
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"scene":scene_id,"phase":phase,"godot":Engine.get_version_info().string,
		"engine_revision":"3af38ea9635445c4e415fef8acd688859fd26649","display":DisplayServer.get_name(),
		"scope":"Unmodified Workbench; no external control commands. Map native readbacks and actual saved controller activity."}
	var n:=int(OS.get_environment("LIVING_TICKS"))
	if n>0:count_ticks=n
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for control:SpinBox in wb._extent:control.value=512
	if not await until(idle,"ordinary Workbench start",120000):finish();return
	strata=wb.ensure_strata()
	wb._name.text=scene_id
	if not check(wb.load_setup(),"named Load accepts save"):finish();return
	if not await until(func()->bool:return idle() and strata.has_document() and host.physical_actor_session!=null,"native world and actors join",120000):finish();return
	var player_id:int=wb.applied.selected
	var state:Dictionary=host.physical_actor_session.workbench_actor_state(player_id)
	var model:=str(state.get("model",""))
	check(is_flyer(model),"authored player is a native flyer: "+model)
	record.player_id=player_id
	record.player_model=model
	record.start_identity=play_identity()
	record.save_sha256=FileAccess.get_sha256(ProjectSettings.globalize_path(Setup._path(scene_id)))
	var before:=await play_bytes()
	if not check(not before.is_empty(),"initial authoritative Play buffer"):finish();return
	var session:Node=host.physical_actor_session
	var baselines:Dictionary={}
	var actors:Dictionary={}
	var found_script:=false
	var found_ambient:=false
	var equipped:Array=[]
	for actor:Dictionary in wb.applied.actors:
		var id:int=actor.id
		var s:Dictionary=session.workbench_actor_state(id)
		var ctl:Dictionary=session.workbench_control(id)
		if s.is_empty() or ctl.is_empty():continue
		var p:Vector2=s.position
		ids.append(id)
		baselines[id]=p
		actors[id]={"id":id,"model":s.model,"source":ctl.source,"policy":ctl.policy,"start":[p.x,p.y],
			"accepted_start":ctl.accepted,"max_displacement":0.0,"max_horizontal":0.0,"overrides":{},"trace":[]}
		found_script=found_script or (id!=player_id and ctl.source=="scripted")
		found_ambient=found_ambient or (id!=player_id and ctl.source=="policy" and ctl.policy=="ambient")
		if is_flyer(str(s.model)) and int(ctl.usable_index)>=0:
			equipped.append({"id":id,"model":s.model,"usable":Usable.name_for(int(ctl.usable_index)),
				"equipment":ctl.get("observation",{}).get("equipment",{})})
	record.equipped_flyers=equipped
	if OS.get_environment("LIVING_EXPECT_EQUIPMENT")=="1":
		check(not equipped.is_empty(),"native tangible usable mounted on a supplied flyer")
	check(found_script,"saved scripted NPC, not just static sprite")
	check(found_ambient,"saved native Ambient NPC, no external controller process")
	if not check(wb.toggle_pause(),"ordinary Workbench Play starts"):finish();return
	var start:=int(session.tick)
	var last:=-99
	var deadline:=Time.get_ticks_msec()+90000
	while is_instance_valid(session) and Time.get_ticks_msec()<deadline and int(session.tick)<start+count_ticks:
		await process_frame
		var t:=int(session.tick)-start
		if t-last>=6:
			take_actor_sample(session,actors,baselines,t)
			last=t
	var reached:=int(session.tick)-start
	check(reached>=count_ticks,"requested Rapier tick interval completed")
	check(wb.toggle_pause(),"ordinary Workbench Play pauses")
	await until(idle,"pause reaches safe readback boundary",30000)
	record.final_identity=play_identity()
	check(int(record.final_identity.native_tick)>int(record.start_identity.native_tick),"actual native cellular ticks advanced")
	var after:=await play_bytes()
	if not check(after.size()==before.size(),"after buffer same native extent"):finish();return
	var w:=Setup.extent_of(wb.applied).x
	var groups:Dictionary={"powder":wanted("LIVING_POWDERS"),"liquid":wanted("LIVING_LIQUIDS")}
	if groups.powder.is_empty():groups.powder=[2]
	if groups.liquid.is_empty():groups.liquid=[3]
	record.materials={}
	for key:String in groups:
		var delta:=mass_diff(before,after,groups[key],w)
		record.materials[key]=delta
		check(delta.cells_before>=250,key+" stock has at least 250 occupied Play cells")
		check(delta.vacated>=40 and delta.newly_occupied>=40,key+" actually redistributes into different native cells")
		check(delta.cells_after>=delta.cells_before*0.65,key+" retained substantial stock (not simply depleted or despawned)")
	record.actors=actors
	for id in ids:
		var a:Dictionary=actors[id]
		if a.source=="scripted" or (a.source=="policy" and a.policy=="ambient"):
			check(int(a.get("accepted",0))>int(a.accepted_start) and a.max_displacement>=2.0,"NPC #%d owns commands and actually moves"%id)
	record.scope+=" Flight route and controlled reactive response are separate artist/reviewer test cases."
	finish()
