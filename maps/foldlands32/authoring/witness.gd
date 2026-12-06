extends "res://tools/qualify_workbench_strata2.gd"

var NAME: String
const OpticalRules=preload("res://scripts/depth/strata_optics_configuration.gd")
const UsableCatalog=preload("res://scripts/usable_catalog.gd")
var source: Dictionary

func run() -> void:
	phase=OS.get_environment("REEF_PHASE")
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	record={"phase":phase,"actor":"arcadelander","display":DisplayServer.get_name(),
		"godot":Engine.get_version_info().string,"revision":"3af38ea9635445c4e415fef8acd688859fd26649","physics":"Rapier2D"}
	if not output.is_empty(): DirAccess.make_dir_recursive_absolute(output)
	source=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("REEF_SOURCE")))
	NAME=str(source.name)
	scene_id=NAME
	record.world_x=source.world_x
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
	if phase in ["reopen","capture","capture-stills","capture-detail","open"]:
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
			o.profile="foldlands32-static"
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
			o.planes.background.tint=[.92,1.01,1.08]
			o.planes.background.brightness=1.08
			o.planes.background.defocus=1.8
			o.planes.scripted.participates=false
			o.planes.effects.participates=false
			if int(source.world_x)>=22528 and int(source.world_x)<28672:
				# Native capture showed backscatter lifting the cave into a flat
				# blue-gray mass. Retain fixed focus and darken the static rear.
				o.atmosphere=.06
				o.planes.background.brightness=.82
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
	elif phase=="reopen":
		await fly(s)
	elif phase in ["capture","capture-stills","capture-detail"] and not diagnostic_headless:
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
	for material:int in [int(source.catch.id)]:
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
					if x<int(source.catch.x0)-20 or x>int(source.catch.x1)+20:escape+=1
				if old!=now:diff+=1
		result[str(material)]={"before":before,"after":after,"changed":diff,"outside":escape,
			"bounding_before":bounds0,"bounding_after":bounds1,"center_y_before":float(sy0)/maxi(1,before),"center_y_after":float(sy1)/maxi(1,after)}
	return result

func fly(session: Node)->void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary pilots fitted Vector Rush"):return
	var b:=await play_bytes()
	var start:=int(session.tick)
	var scene_before:=play_identity()
	var goals:Array=source.journey
	var idx:=0
	var trace:Array=[]
	var hits:Array=[]
	var seen_tick:=-1
	var mark:=0
	var previous:=Vector2.ZERO
	var deadline:=Time.get_ticks_msec()+340000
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
		var narrow:=false
		host.qualification_action=control(state,target,t>=0 and t<3,narrow)
		if t%15==0:trace.append({"tick":t,"xy":[pos.x,pos.y],"velocity":[vel.x,vel.y],"goal":idx,"angle":state.rotation,"drift":state.controller.get("drift",false)})
		if t%180==0:print("FOLDLAND_FLIGHT ",t," ",target_row[0]," ",pos," ",vel," angle=",state.rotation," grav=",state.gravity)
		var within:=pos.distance_to(target)<=21
		if within:
			hits.append({"name":target_row[0],"tick":t,"actual":[pos.x,pos.y],"velocity":[vel.x,vel.y],"condition":"within 21 cells"})
			print("FOLDLAND_REACHED ",target_row[0]," ",t," ",pos)
			idx+=1;mark=t
			if idx==goals.size():break
			target_row=goals[idx]
			target=Vector2(target_row[1],target_row[2])
		if t-mark>850:break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Play pauses")
	var id1:=play_identity()
	var a:=await play_bytes()
	var counts:Dictionary={}
	if int(source.catch.id)>0:
		counts=flight_census(b,a)
		var c:Dictionary=counts[str(int(source.catch.id))]
		check(c.before>35,"authored active material was present")
		record.fluid_observation={"changed_more_than_50_cells":c.changed>50,"out_of_seed_width":c.outside,
			"settled_cy_delta":c.center_y_after-c.center_y_before}
	check(id1.native_tick>scene_before.native_tick and id1.rapier_tick>scene_before.rapier_tick,"native and Rapier advance in same session")
	record.flight={"reached":hits,"goals":goals,"trace":trace,"start":scene_before,"finish":id1,"ticks":seen_tick}
	record.play_matter=counts
	check(idx==goals.size(),"Arcadelander crossed the native sector on ordinary controls")

func pictures(extent: Vector2i,s: Node)->void:
	if phase=="capture-detail":
		var focus:float=float(source.journey[3][2])
		var x:=696
		if NAME.begins_with("fl32-01-"):x=572
		if NAME.begins_with("fl32-09-"):x=512
		if NAME.begins_with("fl32-11-"):x=1050
		if NAME.begins_with("fl32-16-"):x=194
		wb._set_view(Vector2(x,clampf(focus-155,185,570)),Vector2i(808,455))
		await capture("middle-fold")
		var comp:=await capture("static-strata-visible")
		check(strata.set_layer_option("scripted","visible",false),"ordinary static rear visibility switch")
		var hide:=await capture("static-rear-hidden")
		record.world_only_presentation=_world_difference(comp,hide)
		check(record.world_only_presentation.changed_samples>0,"world framebuffer changed under visibility switch")
		strata.set_layer_option("scripted","visible",true)
		return
	wb._set_view(Vector2.ZERO,extent)
	await capture("workbench-overview")
	var y0:=clampi(int(source.journey[3][2])-155,185,565)
	for p: Array in [["near-bank",110,y0,680,425],["middle-fold",695,y0,680,425],["far-bank",1330,y0,680,425]]:
		wb._set_view(Vector2(p[1],p[2]),Vector2i(p[3],p[4]))
		await capture(p[0])
	wb._set_view(Vector2(maxi(0,mini(1510,int(source.catch.x0)-90)),y0),Vector2i(520,405))
	var comp:=await capture("static-strata-visible")
	check(strata.set_layer_option("scripted","visible",false),"ordinary static rear visibility switch")
	var hide:=await capture("static-rear-hidden")
	record.world_only_presentation=_world_difference(comp,hide)
	check(record.world_only_presentation.changed_samples>0,"only-world framebuffer changed under visibility switch")
	strata.set_layer_option("scripted","visible",true)
	check((await all_native_hashes())["play"]==str(record.hashes.play),"visibility does not alter native solid and liquid Play")
	if phase=="capture-stills":return
	var tick:=int(s.tick)
	check(wb.toggle_pause(),"real live material simulation starts for capture")
	await until(func()->bool:return int(s.tick)>tick+155,"live powder and Water simulate",40000)
	check(wb.toggle_pause(),"ordinary scene paused after flow")
	await capture("catchment-after-native-play")

