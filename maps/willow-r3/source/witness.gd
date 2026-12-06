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
	if phase in ["reopen","capture","capture-stills","capture-detail","capture-flow","capture-swatches","open"]:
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
		doc.presentation.enabled=false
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
			o.profile="willow-backwater-comfort"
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
	check(document.presentation.parallax_strength==0.0,"intentional depth displacement remains zero")
	check(not document.presentation.enabled and strata.presenter.effective_visible("play"),"native save starts Play-only")
	record.rear_effective_visible=[]
	for id in ["scripted","effects","background"]:
		if strata.presenter.effective_visible(id):record.rear_effective_visible.append(id)
	check(record.rear_effective_visible.is_empty(),"no independent rear sampler visible in default frame")
	for id: String in ["background","effects","scripted"]:
		check(Document.plane(document,id).clock.mode=="static","static rear clock "+id)
	# Rear worlds are intentionally not instantiated in Comfort. Read the
	# authoritative Play cells natively, and the retained rear material data
	# from the ordinary named document. The opt-in graphics witness is separate.
	var play:PackedByteArray=await play_bytes()
	check(play==reference_bytes(wb.applied.edits,extent),"native Play matches independently replayed authored layout")
	var actual:Dictionary={"play":digest(play)}
	for hidden in ["background","effects","scripted"]:
		actual[hidden]=digest(reference_bytes(Document.plane(document,hidden).rectangles,extent))
	record.hash_scope={"play":"native material readback", "rear":"stored native scene layout, not instantiated until opt-in"}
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
	elif phase.begins_with("capture") and not diagnostic_headless:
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
	var accepted:=[2,3,7,8,11,14,23,24,82,83,88]
	var before:=PackedInt32Array();before.resize(256)
	var after:=PackedInt32Array();after.resize(256)
	var changes:=PackedInt32Array();changes.resize(256)
	var ys0:=PackedInt64Array();ys0.resize(256)
	var ys1:=PackedInt64Array();ys1.resize(256)
	var width:=int(source.extent[0])
	for y in int(source.extent[1]):
		for x in width:
			var i:=(y*width+x)*2
			var v0:=a.decode_u16(i)
			var v1:=b.decode_u16(i)
			if v0<256:
				before[v0]+=1;ys0[v0]+=y
				if v0!=v1:changes[v0]+=1
			if v1<256:
				after[v1]+=1;ys1[v1]+=y
				if v0!=v1:changes[v1]+=1
	var result:={}
	for m: int in accepted:
		if before[m]>0 or after[m]>0:
			result[str(m)]={"before":before[m],"after":after[m],"changed":changes[m],
				"center_y_before":float(ys0[m])/maxi(1,before[m]),"center_y_after":float(ys1[m])/maxi(1,after[m])}
	return result

func fly(session: Node)->void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary pilots fitted Vector Rush"):return
	var b:=await play_bytes()
	var start:=int(session.tick)
	var scene_before:=play_identity()
	var flight_clock:=Time.get_ticks_msec()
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
	var counts:=flight_census(b,a)
	for key in source.inventory:
		check(counts.has(key) and int(counts[key].before)==int(source.inventory[key]),"exact native initial Play inventory "+key)
	var moved:int=0
	for key in ["2","3","8","14","23","24"]:
		if counts.has(key):moved+=int(counts[key].changed)
	record.active_cells_changed=moved
	record.hydrology_at_route_end=water_section(a)
	check(int(record.hydrology_at_route_end.outside_authored_bank_columns)==0,"flight leaves the backwater inside its rock banks")
	check(id1.native_tick>scene_before.native_tick and id1.rapier_tick>scene_before.rapier_tick,"native and Rapier advance in same session")
	record.flight={"observed_wall_ms":Time.get_ticks_msec()-flight_clock,"reached":hits,"goals":goals,"trace":trace,"start":scene_before,"finish":id1,"ticks":seen_tick}
	record.play_matter=counts
	check(idx==goals.size(),"Arcadelander crossed the native sector on ordinary controls")

func water_section(a:PackedByteArray)->Dictionary:
	var lower:=int(source.catch.x0);var upper:=int(source.catch.x1)
	var count:=0;var outside:=0;var ymin:=9999;var xmin:=9999;var xmax:=-1
	var wood_wet_band:=0
	var width:=int(source.extent[0])
	for y in int(source.extent[1]):
		for x in width:
			var m:=a.decode_u16((y*width+x)*2)
			if m==3:
				count+=1;ymin=mini(ymin,y);xmin=mini(xmin,x);xmax=maxi(xmax,x)
				if x<lower or x>upper:outside+=1
			if (m==7 or m==83) and x>=lower and x<=upper:wood_wet_band+=1
	return {"water_cells":count,"outside_authored_bank_columns":outside,"crest_y":ymin,"xmin":xmin,"xmax":xmax,
		"wood_in_channel_columns":wood_wet_band,"bank":[lower,upper]}

func pictures(extent: Vector2i,s: Node)->void:
	if phase=="capture-swatches":
		wb._set_view(Vector2.ZERO,extent)
		await capture("native-material-swatches")
		return
	var initial:=await play_bytes()
	var before:=water_section(initial)
	wb._set_view(Vector2(206,464),Vector2i(905,475))
	await capture("willow-crowns-before")
	wb._set_view(Vector2(936,514),Vector2i(922,494))
	await capture("quiet-backwater-before")
	var tick:=int(s.tick)
	check(wb.toggle_pause(),"ordinary Play starts the standing-water witness")
	await until(func()->bool:return int(s.tick)>=tick+256,"native runtime reached at least 256 ticks",105000)
	check(wb.toggle_pause(),"pause ordinary Play for direct snapshot")
	var after:=await play_bytes()
	record.hydrology={"before":before,"after":water_section(after),"native_ticks":int(s.tick)-tick}
	record.matter=flight_census(initial,after)
	check(int(record.hydrology.after.wood_in_channel_columns)==0,"no woody collider in the active natural river columns")
	check(int(record.hydrology.after.outside_authored_bank_columns)==0,"banked backwater did not dump downstream")
	check(absi(int(record.hydrology.after.crest_y)-int(before.crest_y))<=5,"backwater crest remained near equilibrium")
	var after_counts:Dictionary=record.matter
	check(after_counts.has("11") and after_counts["11"].after>=after_counts["11"].before,"live willow foliage persists")
	await capture("quiet-backwater-after")
	wb._set_view(Vector2(206,464),Vector2i(905,475))
	await capture("willow-crowns-after")
