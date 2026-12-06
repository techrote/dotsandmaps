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
	if phase in ["wet","dry","shortcut","capture"]:
		wb._name.text=NAME
		if not check(wb.load_setup(),"ordinary named load in fresh process"): finish(); return
	else:
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits=source.planes.play
		var v:=Setup.instance("arcadelander",1,Vector2(source.spawn[0],source.spawn[1]))
		v.control.usable_index=UsableCatalog.index_for(&"line_cutter")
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
			o.profile="siltgate-greybox-comfort"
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
	check(wbc.usable_index==UsableCatalog.index_for(&"line_cutter") and wbc.source=="human","Line Cutter mounted for experimentation; verified gate uses Workbench Eraser")
	if phase=="create":
		wb._name.text=NAME
		check(wb.save_setup(),"native named save writes unstarted four-plane map")
		check(Document.read_named(NAME).get("layered",false),"native named reader decodes CYSSTRAT")
	elif phase in ["wet","dry","shortcut"]:
		if phase=="shortcut":
			var initial:=await play_bytes()
			var m:Dictionary=membrane(initial)
			check(m.solid_in_center>1000,"fresh native save has actual closed shortcut")
			await erase_repair()
			var opened:=await play_bytes()
			var n:Dictionary=membrane(opened)
			record.shortcut={"before":m,"after_ordinary_eraser":n,"method":"Workbench Eraser drag, radius 24"}
			check(n.solid_in_center==0,"ordinary edit opened full pilot-width central slot")
			check(int(n.plug_count)>0 and int(n.plug_count)<int(m.plug_count),"ordinary edit left the shoulders intact")
			if n.solid_in_center!=0: finish();return
			s=host.physical_actor_session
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

func erase_repair() -> void:
	wb.actor_interaction.set_mode("paint")
	wb.paint_editor.select_tool("Eraser")
	wb._brush.value=24
	wb._camera.select(0)
	wb._set_view(Vector2(731,531),Vector2i(451,340))
	await settle()
	var submitted:Transform2D=host.presentation_camera_screen_transform()
	var into_local:Transform2D=host._world_view_screen_transform().affine_inverse()
	var start:=into_local*(submitted*Vector2(922.5,704.5))
	var stop:=into_local*(submitted*Vector2(986.5,704.5))
	var picked0:Vector2i=host.world_cell_from_local_point(start,true)
	var picked1:Vector2i=host.world_cell_from_local_point(stop,true)
	record.repair_input_cells=[[picked0.x,picked0.y],[picked1.x,picked1.y]]
	# Mouse input addresses physical framebuffer pixels. At some non-integer
	# scales the native picker rounds the logical endpoint by a cell. The
	# independent material readback below checks the actual cut, not intent.
	print("REPAIR_NATIVE_INPUT_CELLS ",record.repair_input_cells)
	var e:=InputEventMouseButton.new()
	e.button_index=MOUSE_BUTTON_LEFT;e.pressed=true;e.position=start
	wb._world_input(e)
	for i in range(1,17):
		var m:=InputEventMouseMotion.new()
		m.position=start.lerp(stop,float(i)/16)
		m.relative=(stop-start)/16
		wb._world_input(m)
	e=InputEventMouseButton.new()
	e.button_index=MOUSE_BUTTON_LEFT;e.pressed=false;e.position=stop
	wb._world_input(e)
	await process_frame
	await until(idle,"ordinary native Play Eraser stroke commits",60000)
	record.editor_message=wb.message

func membrane(a:PackedByteArray)->Dictionary:
	var solid:=0;var plug_count:=0
	for y in range(687,722):
		for x in range(849,1058):
			var m:=a.decode_u16((y*2048+x)*2)
			if m==106:plug_count+=1
			if x>=917 and x<993 and m!=0:solid+=1
	return {"solid_in_center":solid,"plug_count":plug_count}

func water_section(a:PackedByteArray)->Dictionary:
	var rect:Array=source.waterbox
	var n:=0;var spill:=0;var top:=2048;var minx:=2048;var maxx:=-1
	for y in 2048:
		for x in 2048:
			if a.decode_u16((y*2048+x)*2)!=3:continue
			n+=1;top=mini(top,y);minx=mini(minx,x);maxx=maxi(maxx,x)
			if x<rect[0]-15 or x>rect[2]+15 or y<rect[1]-24 or y>=rect[3]+7:spill+=1
	return {"count":n,"outside_basin_margin":spill,"crest_y":top,"xspan":[minx,maxx]}

func fly(session: Node)->void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary pilots fitted Vector Rush"):return
	var b:=await play_bytes()
	var start:=int(session.tick)
	var scene_before:=play_identity()
	var flight_clock:=Time.get_ticks_msec()
	var goals:Array=source.routes[phase]
	var idx:=0
	var trace:Array=[]
	var hits:Array=[]
	var seen_tick:=-1
	var mark:=0
	var previous:=Vector2.ZERO
	var deadline:=Time.get_ticks_msec()+410000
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
	record.water_before=water_section(b)
	record.water_after=water_section(a)
	check(int(record.water_before.count)==int(source.water_initial),"exact initial basin volume in material cells")
	check(int(record.water_after.outside_basin_margin)==0 and int(record.water_after.count)>1000,"liquid remains inside wet branch while actor traverses")
	check(id1.native_tick>scene_before.native_tick and id1.rapier_tick>scene_before.rapier_tick,"native and Rapier advance in same session")
	record.flight={"observed_wall_ms":Time.get_ticks_msec()-flight_clock,"reached":hits,"goals":goals,"trace":trace,"start":scene_before,"finish":id1,"ticks":seen_tick}
	check(idx==goals.size(),"Arcadelander crossed the native sector on ordinary controls")

func pictures(extent: Vector2i,s: Node)->void:
	wb._set_view(Vector2.ZERO,extent)
	await capture("whole-greybox")
	wb._set_view(Vector2(465,913),Vector2i(843,643))
	await capture("flooded-gallery")
	wb._set_view(Vector2(1233,1343),Vector2i(745,588))
	await capture("temple-reveal")
	wb._set_view(Vector2(731,531),Vector2i(451,340))
	await capture("shortcut-closed")
	await erase_repair()
	var a:=await play_bytes()
	check(int(membrane(a).solid_in_center)==0,"visible native erosion opened shortcut")
	await capture("shortcut-open")
