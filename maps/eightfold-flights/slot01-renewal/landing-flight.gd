extends "res://tools/qualify_workbench_strata2.gd"
var spec:Dictionary
var extent:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase=OS.get_environment("FLIGHT_ROUTE")
	scene_id="hanging-gate-native-chancel"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	var p:=OS.get_environment("PROBE_DATA")
	spec=JSON.parse_string(FileAccess.get_file_as_string(p.path_join("stock-flight-routes.json")))
	record={"source":"3af38ea9635445c4e415fef8acd688859fd26649","test_only":true}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(settled,"ordinary Workbench starts",90000):finish();return
	strata=wb.ensure_strata()
	var exp:=FileAccess.get_file_as_bytes(p.path_join("native/chancel/chancel.le16"))
	var stamp_receipt:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(p.path_join("native/chancel/receipt.json")))
	if not check(exp.size()==8388608 and stamp_receipt.failures.is_empty() and digest(exp)==stamp_receipt.result_sha,"exact qualified native chancel stamp plane"):finish();return
	var baseline:Dictionary={"schema":1,"extent":extent,"cells":exp,"sha256":digest(exp)}
	spec.routes["landing"]=spec.routes["main"].duplicate(true)
	spec.routes["landing"].append_array([[980,1960],[1025,1961],[1064,1962]])
	var begin:Array=spec.routes[phase][0]
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
	setup.actors=[Setup.instance("arcadelander",1,Vector2(begin[0],begin[1]))]
	setup.selected=1
	setup.next_id=2
	var doc:=Document.default_document(extent);doc.presentation.enabled=false
	if not check(strata.load_document({"setup":setup,"document":doc,"baseline":baseline}),"actual native terrain with one transplanted GEN stamp"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document() and host.physical_actor_session!=null,"native chosen actor and terrain present",100000):finish();return
	var data:=await play_bytes()
	if not check(data==exp,"exact native candidate cells before flight"):finish();return
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"stock Arcadelander seat"):finish();return
	await fly_to_berth(data)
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


func fly_to_berth(data:PackedByteArray)->void:
	var flight:Array=spec.routes[phase]
	var session:Node=host.physical_actor_session
	var body:RigidBody2D=session.bodies()[0]
	var start:=int(session.tick)
	var seen:=-1
	var i:=1
	var handoff_tick:=-1
	var contact_ticks:=0
	var dwell:=0
	var best_dwell:=0
	var samples:=[]
	var reached:=[]
	var deadline:=Time.get_ticks_msec()+390000
	var target:=Vector2(flight[i][0],flight[i][1])
	host.qualification_action=control(session.workbench_actor_state(1),target,true)
	if not check(wb.toggle_pause(),"ordinary Workbench starts flight"):return
	while Time.get_ticks_msec()<deadline and is_instance_valid(session) and not host.simulation_worker.has_failed():
		await process_frame
		var tick:=int(session.tick)-start
		if tick==seen:continue
		seen=tick
		var state:Dictionary=session.workbench_actor_state(1)
		if state.is_empty():break
		var pos:Vector2=state.position
		var v:Vector2=state.linear_velocity
		if i<flight.size():
			host.qualification_action=control(state,target,tick>=0 and tick<3,true)
			var gate_radius:=2.5 if i==flight.size()-1 else 14.0
			if pos.distance_to(target)<=gate_radius and (i!=flight.size()-1 or v.length()<3.5):
				reached.append({"gate":i,"tick":tick,"target":[target.x,target.y],"position":[pos.x,pos.y]})
				print("GATE ",i," ",tick," ",pos)
				i+=1
				if i<flight.size():
					target=Vector2(flight[i][0],flight[i][1])
				else:
					handoff_tick=tick
					host.qualification_action={"move":Vector2.ZERO,"effort":1.0,"primary":false,"auxiliary":false}
			if tick>3800:break
			continue
		var contact_state:PhysicsDirectBodyState2D=PhysicsServer2D.body_get_direct_state(body.get_rid())
		var contacts:=contact_state.get_contact_count() if contact_state!=null else -1
		var on_berth:=pos.x>=1029 and pos.x<=1129 and pos.y>=1972 and pos.y<1999
		if on_berth and contacts>0:contact_ticks+=1
		var upright:=absf(wrapf(float(state.rotation),-PI,PI))<.25
		var quiet:=v.length()<1.25 and absf(float(state.angular_velocity))<.12
		dwell=dwell+1 if on_berth and contacts>0 and quiet and upright else 0
		best_dwell=maxi(best_dwell,dwell)
		if (tick-handoff_tick)%15==0 or dwell==120:
			samples.append({"tick":tick,"position":[pos.x,pos.y],"speed":v.length(),"rotation":state.rotation,"contacts":contacts,"unpowered":true,"dwell":dwell})
			print("BERTH ",samples.back())
		if dwell>=120 or tick-handoff_tick>540:break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Workbench pauses at route end")
	var after:=await play_bytes()
	record.route={"expected":flight.size()-1,"reached":reached,"ticks":seen}
	record.berth={"target":[1064,1962],"deck_y":1998,"handoff_tick":handoff_tick,"contact_ticks":contact_ticks,"longest_unpowered_dwell":best_dwell,"samples":samples}
	record.initial_hash=digest(data)
	record.end_hash=digest(after)
	check(reached.size()==flight.size()-1,"all main and berth approach gates reached without teleport")
	check(contact_ticks>0,"authoritative Rapier body contacts on expected deck")
	check(best_dwell>=120,"120 consecutive upright settled contact ticks, no input")
	check(data==after,"flight and landing retain exact native material plane")
