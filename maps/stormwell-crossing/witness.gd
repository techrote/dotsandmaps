extends "res://tools/qualify_workbench_strata2.gd"

var spec:Dictionary
var extent:=Vector2i(1024,1024)
const CASE:="stormwell-crossing"

func run()->void:
	phase=OS.get_environment("STORM_PHASE")
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	scene_id=CASE
	spec=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("STORM_SOURCE")))
	record={"phase":phase,"display":DisplayServer.get_name(),
		"revision":"3af38ea9635445c4e415fef8acd688859fd26649","godot":Engine.get_version_info().string,
		"material_clearance":spec.minimum_clearance,"generator_hash":spec.source_gen_sha256}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	if not diagnostic_headless:root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(idle,"ordinary Workbench bootstrap",75000):finish();return
	strata=wb.ensure_strata()
	if phase=="create":
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits=spec.planes.play
		setup.actors=[Setup.instance("arcadelander",1,Vector2(spec.spawn[0],spec.spawn[1]))]
		setup.selected=1
		setup.next_id=2
		var doc:=Document.default_document(extent)
		doc.presentation.enabled=false
		doc.presentation.parallax_strength=0.0
		var optics:=preload("res://scripts/depth/strata_optics_configuration.gd").defaults()
		optics.enabled=false
		for id:String in ["play","background","scripted","effects"]:optics.planes[id].parallax=0.0
		doc=Document.with_optics(doc,optics)
		for layer:Dictionary in doc.planes:
			if layer.id!="play":layer.rectangles=spec.planes[layer.id]
		Document.plane(doc,"background").opacity=.56
		Document.plane(doc,"effects").opacity=.31
		Document.plane(doc,"scripted").opacity=.56
		var val:=Document.validate(doc)+Setup.validate(setup)
		if not check(val.is_empty(),"native validates four editable planes: "+val):finish();return
		if not check(strata.load_document({"setup":setup,"document":doc}),"ordinary Workbench admits authored scene"):finish();return
	else:
		wb._name.text=CASE
		if not check(wb.load_setup(),"ordinary layered save reload"):finish();return
	if not await until(func()->bool:return idle() and strata.has_document() and host.physical_actor_session!=null,"native actor and terrain ready",75000):finish();return
	check(not strata.document().presentation.enabled and strata.presenter.effective_visible("play"),"Play-only Comfort")
	for k:String in ["background","scripted","effects"]:
		check(not strata.presenter.effective_visible(k),"rear sampling in Comfort off "+k)
		check(digest(reference_bytes(Document.plane(strata.document(),k).rectangles,extent))==spec.sha[k],"storable editable layer "+k)
	var data:=await play_bytes()
	if data.is_empty():finish();return
	check(digest(data)==spec.sha.play,"exact native authority at load")
	check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary Arcadelander pilot")
	if phase=="create":
		wb._name.text=CASE
		check(wb.save_setup(),"ordinary Workbench writes named CYSSTRAT save")
	elif phase in ["descent","high","landing"]:
		await fly(data)
	elif not diagnostic_headless:
		await pictures()
	finish()

func tally(data:PackedByteArray)->Dictionary:
	var water:=0;var sand:=0;var outside:=0;var top:=1024
	if data.is_empty():return {}
	for y in 1024:
		for x in 1024:
			var m:=data.decode_u16((y*1024+x)*2)
			if m==2:sand+=1
			if m!=3:continue
			water+=1;top=mini(top,y)
			if x<414 or x>736 or y<801 or y>913:outside+=1
	return {"water":water,"sand":sand,"outside_cistern":outside,"surface":top}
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


func fly(data:PackedByteArray)->void:
	var flight:Array=spec.routes["high" if phase=="landing" else phase].duplicate(true)
	if phase=="landing":flight.append([920,450])
	var session:Node=host.physical_actor_session
	var start:=int(session.tick)
	var i:=1;var reached:=[]
	var mark:=0;var seen:=-1
	var deadline:=Time.get_ticks_msec()+245000
	var target:=Vector2(flight[i][0],flight[i][1])
	host.qualification_action=control(session.workbench_actor_state(1),target,true)
	if not check(wb.toggle_pause(),"ordinary Workbench starts flight"):return
	while Time.get_ticks_msec()<deadline and is_instance_valid(session) and not host.simulation_worker.has_failed():
		await process_frame
		var t:=int(session.tick)-start
		if t==seen:continue
		seen=t
		var state:Dictionary=session.workbench_actor_state(1)
		if state.is_empty():break
		var pos:Vector2=state.position
		host.qualification_action=control(state,target,t>=0 and t<3,true)
		if t%90==0:print("FLIGHT ",phase," ",t," ",target," ",pos," ",state.linear_velocity)
		if pos.distance_to(target)<=14:
			reached.append({"i":i,"tick":t,"target":[target.x,target.y],"observed":[pos.x,pos.y]})
			print("GATE ",phase," ",i," ",t," ",pos)
			i+=1;mark=t
			if i==flight.size():break
			target=Vector2(flight[i][0],flight[i][1])
		if t-mark>500:break
	if phase=="landing" and i==flight.size():
		# Let the ordinary airframe settle on the actual collision pad without
		# force injection or a pose reset.
		host.qualification_action={"move":Vector2.ZERO,"effort":1.0}
		var target_tick:=int(session.tick)+275
		await until(func()->bool:return int(session.tick)>=target_tick,"settling at eastern berth",30000)
		var landed:Dictionary=session.workbench_actor_state(1)
		var at:Vector2=landed.position
		var speed:float=landed.linear_velocity.length()
		record.berth={"position":[at.x,at.y],"speed":speed,"angle":landed.rotation}
		check(at.x>=849 and at.x<=983 and at.y>=452 and at.y<=477 and speed<3.5,"Arcadelander settles on the physical eastern berth")
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Workbench pauses at route end")
	record.route={"expected":flight.size()-1,"reached":reached,"ticks":seen}
	var after:=await play_bytes()
	record.liquids_before=tally(data)
	record.liquids_after=tally(after)
	check(i==flight.size(),"all native route gates reached through actual actor")
	check(int(record.liquids_after.get("water",0))>5500 and record.liquids_after.get("outside_cistern",-1)==0,"native cistern stays contained with flight active")
	check(int(record.liquids_after.get("sand",0))>=1450,"native powder stays present")
	check(seen>60 and play_identity().native_tick>0,"Rapier and material solver advanced together")

func plot(name:String,origin:Vector2,size:Vector2i)->void:
	wb._camera.select(0)
	wb._set_view(origin,size)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]

func pictures()->void:
	await plot("district",Vector2.ZERO,extent)
	await plot("stormwell",Vector2(245,107),Vector2i(571,390))
	await plot("gardens",Vector2(661,475),Vector2i(363,405))
	await plot("lower-cistern",Vector2(351,625),Vector2i(530,361))
