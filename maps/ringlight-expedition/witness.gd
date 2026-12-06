extends "res://tools/qualify_workbench_strata2.gd"

const NAME := "ringlight-expedition"
const OpticalRules=preload("res://scripts/depth/strata_optics_configuration.gd")
const UsableCatalog=preload("res://scripts/usable_catalog.gd")
var source: Dictionary

func run() -> void:
	scene_id=NAME
	phase=OS.get_environment("REEF_PHASE")
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"phase":phase,"actor":"arcadelander","display":DisplayServer.get_name(),
		"godot":Engine.get_version_info().string,"revision":"3af38ea9635445c4e415fef8acd688859fd26649","physics":"Rapier2D"}
	if not output.is_empty(): DirAccess.make_dir_recursive_absolute(output)
	source=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("REEF_SOURCE")))
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	if not diagnostic_headless: root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for c: SpinBox in wb._extent: c.value=512
	if not await until(idle,"ordinary Workbench bootstrap",55000): finish(); return
	strata=wb.ensure_strata()
	var extent:=Vector2i(source.extent[0],source.extent[1])
	if phase in ["reopen","capture","overflight"]:
		wb._name.text=NAME
		if not check(wb.load_setup(),"ordinary named load in fresh process"): finish(); return
	else:
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits=source.planes.play
		var v:=Setup.instance("arcadelander",1,Vector2(source.spawn[0],source.spawn[1]))
		v.control.usable_index=UsableCatalog.index_for(&"water_capsule")
		setup.actors=[v]
		setup.selected=1
		setup.next_id=2
		var doc:=Document.default_document(extent)
		doc.presentation.enabled=true
		doc.presentation.mode="stack"
		doc.presentation.parallax_strength=0.0
		doc.presentation.fog_strength=.09
		for p: Dictionary in doc.planes:
			if p.id!="play":p.rectangles=source.planes[p.id]
		Document.plane(doc,"background").opacity=.89
		Document.plane(doc,"effects").opacity=.65
		Document.plane(doc,"scripted").opacity=.97
		if OS.get_environment("REEF_OPTICS")=="1":
			var o:=OpticalRules.defaults()
			o.profile="ringlight-sky-static"
			o.enabled=true
			o.focus_mode="manual"
			o.focus_distance=0.0
			o.dof_width=.15
			o.defocus=2.8
			o.defocus_method="pixel"
			o.transition_speed=0.0
			o.atmosphere=.27
			o.tonal=.52
			o.chromatic=.76
			o.illumination=0.0
			o.shadow=0.0
			o.detail=.77
			o.clarity=0.0
			o.scattering_color=[.44,.65,.78]
			o.effects.illumination=false
			o.effects.shadows=false
			o.planes.background.contrast=.32
			o.planes.background.saturation=.46
			o.planes.background.tint=[.83,1.03,1.19]
			o.planes.background.brightness=1.26
			o.planes.background.defocus=1.8
			o.planes.scripted.participates=false
			o.planes.effects.participates=false
			for id in ["play","background","effects","scripted"]:o.planes[id].parallax=0.0
			doc=Document.with_optics(doc,o)
		var a:=Document.validate(doc)
		var b:=Setup.validate(setup)
		if not check(a.is_empty() and b.is_empty(),"native authored schema "+a+" "+b): finish(); return
		if not check(strata.load_document({"setup":setup,"document":doc}),"ordinary Workbench installs authored map"):finish();return
	if not await until(func()->bool:return idle() and strata.has_document() and host.physical_actor_session!=null,"native planes and actor ready",55000): finish(); return
	var document: Dictionary=strata.document()
	if document.has("optics"):
		record.optics={"id":document.optics.profile,"sha256":OpticalRules.fingerprint(document.optics),"scene_version":document.version,
			"zero_parallax":document.optics.planes.values().all(func(p:Dictionary)->bool:return p.parallax==0.0),
			"static_focus":document.optics.focus_mode=="manual" and document.optics.transition_speed==0}
		check(record.optics.zero_parallax and record.optics.static_focus,"authored optics introduces neither camera parallax nor camera-dependent focus")
	check(document.presentation.parallax_strength==0.0,"native viewer keeps all Play/decorative positions in static register")
	for id: String in ["background","effects","scripted"]:
		check(Document.plane(document,id).clock.mode=="static","static rear clock "+id)
	var actual:=await all_native_hashes()
	record.hashes=actual
	for id: String in IDS:
		check(actual[id]==source.materials[id].sha256_material_le16,"exact native authored material cells "+id)
	var s: Node=host.physical_actor_session
	var pose: Dictionary=s.workbench_actor_state(1)
	var wbc: Dictionary=s.workbench_control(1)
	check(pose.position.distance_to(Vector2(source.spawn[0],source.spawn[1]))<2 and str(pose.model)=="arcadelander","exact Vector Rush at authored start")
	check(wbc.usable_index==UsableCatalog.index_for(&"water_capsule") and wbc.source=="human","real mounted Water Capsule on human pilot")
	if phase=="create":
		wb._name.text=NAME
		check(wb.save_setup(),"native named save writes unstarted four-plane map")
		check(Document.read_named(NAME).get("layered",false),"native named reader decodes CYSSTRAT")
	elif phase in ["reopen","blockout","overflight"]:
		await fly(s)
	elif phase=="capture" and not diagnostic_headless:
		await pictures(extent,s)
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

func flight_census(a: PackedByteArray,b: PackedByteArray)->Dictionary:
	var result:={}
	for material:int in [2,3]:
		var before:=0
		var after:=0
		var sy0:=0
		var sy1:=0
		var diff:=0
		var escape:=0
		var bounds0:=[2048,512,0,0]
		var bounds1:=[2048,512,0,0]
		for y in int(source.extent[1]):
			for x in int(source.extent[0]):
				var i:=(y*int(source.extent[0])+x)*2
				var old:=a.decode_u16(i)==material
				var now:=b.decode_u16(i)==material
				if old:
					before+=1;sy0+=y
					bounds0=[mini(bounds0[0],x),mini(bounds0[1],y),maxi(bounds0[2],x),maxi(bounds0[3],y)]
				if now:
					after+=1;sy1+=y
					bounds1=[mini(bounds1[0],x),mini(bounds1[1],y),maxi(bounds1[2],x),maxi(bounds1[3],y)]
					if (material==3 and (x<480 or x>654 or y<375)) or (material==2 and (x<1250 or x>1432 or y<383)):escape+=1
				if old!=now:diff+=1
		result[str(material)]={"before":before,"after":after,"changed":diff,"outside":escape,
			"bounding_before":bounds0,"bounding_after":bounds1,"center_y_before":float(sy0)/maxi(1,before),"center_y_after":float(sy1)/maxi(1,after)}
	return result

func fly(session: Node)->void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary pilots fitted Vector Rush"):return
	var b:=await play_bytes()
	var start:=int(session.tick)
	var scene_before:=play_identity()
	var goals:Array=source.ascent.duplicate(true)
	if phase=="overflight":
		goals=goals.slice(0,6)+[["Climb west of fossil",900,199],["Above the highest rib ridge",1064,159],["Clear the east roof edge",1223,183]]+goals.slice(9)
	var idx:=0
	var trace:Array=[]
	var hits:Array=[]
	var seen_tick:=-1
	var mark:=0
	var previous:=Vector2.ZERO
	var deadline:=Time.get_ticks_msec()+210000
	var target_row: Array=goals[0]
	var target:=Vector2(target_row[1],target_row[2])
	host.qualification_action=control(session.workbench_actor_state(1),target,true)
	if not check(wb.toggle_pause(),"ordinary Play starts concurrent flight and native materials"):return
	while Time.get_ticks_msec()<deadline and is_instance_valid(session) and not host.simulation_worker.has_failed():
		await process_frame
		var t:=int(session.tick)-start
		if seen_tick==t:continue
		seen_tick=t
		var state:Dictionary=session.workbench_actor_state(1)
		if state.is_empty():break
		var pos:Vector2=state.position
		var vel:Vector2=state.linear_velocity
		var is_landing:=str(target_row[0]).contains("landing")
		var land_floor:=376.0 if str(target_row[0]).begins_with("Ringlight") else 400.0
		host.qualification_action=control(state,target,t>=0 and t<3,is_landing)
		if t%15==0:trace.append({"tick":t,"xy":[pos.x,pos.y],"velocity":[vel.x,vel.y],"goal":idx,"angle":state.rotation,"drift":state.controller.get("drift",false)})
		if t%180==0:print("RINGLIGHT_FLIGHT ",t," ",target_row[0]," ",pos," ",vel," angle=",state.rotation," grav=",state.gravity)
		var within:=pos.distance_to(target)<=21
		if is_landing:
			var support:Dictionary=session._rigs[0]._support
			within=not support.is_empty() and absf(Vector2(support.position).y-land_floor)<=3 and absf(pos.x-target.x)<=14 and absf(vel.y)<8 and absf(vel.x)<15 and pos.y<land_floor-1
		if within:
			hits.append({"name":target_row[0],"tick":t,"actual":[pos.x,pos.y],"velocity":[vel.x,vel.y],"condition":"real support and near-rest" if is_landing else "within 21 cells"})
			print("RINGLIGHT_REACHED ",target_row[0]," ",t," ",pos)
			idx+=1;mark=t
			if idx==goals.size():break
			target_row=goals[idx]
			target=Vector2(target_row[1],target_row[2])
		if t-mark>950:break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Play pauses")
	var id1:=play_identity()
	var a:=await play_bytes()
	var counts:=flight_census(b,a)
	for id in ["2","3"]:
		var c: Dictionary=counts[id]
		check(c.before>2000 and c.after>1500 and c.changed>1200 and c.center_y_after>c.center_y_before+12,"actual native material redistributes "+id)
		check(c.outside==0,"native material remains inside its catch + away from flight "+id)
	check(id1.native_tick>scene_before.native_tick and id1.rapier_tick>scene_before.rapier_tick,"native and Rapier advance in same session")
	record.flight={"reached":hits,"goals":goals,"trace":trace,"start":scene_before,"finish":id1,"ticks":seen_tick}
	record.play_matter=counts
	check(idx==goals.size(),"Arcadelander expedition including real grove and haven landings")

func pictures(extent: Vector2i,s: Node)->void:
	wb._set_view(Vector2.ZERO,extent)
	await capture("workbench-overview")
	for p: Array in [["shore-and-sails",0,170,495,342],["crystal-and-grove",427,168,492,344],["fossil-vault",897,188,351,324],["blackglass-and-fault",1194,110,516,402],["ringlight-haven",1640,123,408,389]]:
		wb._set_view(Vector2(p[1],p[2]),Vector2i(p[3],p[4]))
		await capture(p[0])
	wb._set_view(Vector2(451,296),Vector2i(477,215))
	var comp:=await capture("static-strata-visible")
	check(strata.set_layer_option("scripted","visible",false),"ordinary static rear visibility switch")
	var hide:=await capture("static-rear-hidden")
	record.world_only_presentation=_world_difference(comp,hide)
	check(record.world_only_presentation.changed_samples>100,"only-world framebuffer changed under visibility switch")
	strata.set_layer_option("scripted","visible",true)
	check((await all_native_hashes())["play"]==str(record.hashes.play),"visibility does not alter native solid and liquid Play")
	var tick:=int(s.tick)
	check(wb.toggle_pause(),"real live material simulation starts for capture")
	await until(func()->bool:return int(s.tick)>tick+155,"live powder and Water simulate",40000)
	check(wb.toggle_pause(),"ordinary scene paused after flow")
	await capture("lagoon-after-native-play")

