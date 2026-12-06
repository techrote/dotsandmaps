extends "res://tools/qualify_workbench_strata2.gd"
var spec:Dictionary
var extent:=Vector2i(2048,2048)
func settled()->bool:
	return idle() and not wb.paint_editor.busy()
func run()->void:
	phase=OS.get_environment("FLIGHT_ROUTE")
	scene_id="hanging-gate-follow-view"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	if not diagnostic_headless:root.size=Vector2i(1024,640)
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
	var exp:=FileAccess.get_file_as_bytes(p.path_join("native/transit-stamp/chancel.le16"))
	var stamp_receipt:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(p.path_join("native/transit-stamp/native.json")))
	if not check(exp.size()==8388608 and stamp_receipt.failures.is_empty() and digest(exp)==stamp_receipt.result_sha,"exact qualified native chancel stamp plane"):finish();return
	spec.routes["landing"]=spec.routes["main"].duplicate(true)
	spec.routes["landing"].append_array([[980,1960],[1025,1961],[1064,1962]])
	spec.routes["pocket_berth"]=spec.routes["pocket"].duplicate(true)
	spec.routes["pocket_berth"].append_array([[980,1960],[1025,1961],[1064,1962]])
	wb._name.text="slot01-hanging-gate-transit-crane"
	var saved_path:=ProjectSettings.globalize_path("user://workbench/setup-slot01-hanging-gate-transit-crane.json")
	record.saved_sha=FileAccess.get_sha256(saved_path)
	if not check(wb.load_setup(),"ordinary Workbench loads actual baked start from disk"):finish();return
	if not await until(func()->bool:return settled() and strata.has_document() and host.physical_actor_session!=null,"native chosen actor and terrain present",100000):finish();return
	var spawn:Dictionary=host.physical_actor_session.workbench_actor_state(1)
	if not check(not spawn.is_empty() and Vector2(spawn.position).distance_to(Vector2(60,1810))<0.25,"actual Arcadelander from exact baked start"):finish();return
	var data:=await play_bytes()
	if not check(data==exp,"exact native candidate cells before flight"):finish();return
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"stock Arcadelander seat"):finish();return
	if not check(not strata.document().presentation.enabled and strata.presenter.effective_visible("play"),"Play-only Comfort active on route"):finish();return
	wb._camera.select(1);wb.set_camera(1)
	record.views=[]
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
	var contact_run:=0
	var lift_tick:=-1
	var lift_pose:=Vector2.ZERO
	var lift_gate_tick:=-1
	var exit_tick:=-1
	var exit_run:=0
	var peak_ascent:=0.0
	var samples:=[]
	var reached:=[]
	var capture_ticks:=[1190,1320,1540,2424] if phase=="landing" else [2240,2380,2570,3470]
	var deadline:=Time.get_ticks_msec()+680000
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
		if not diagnostic_headless and not capture_ticks.is_empty() and tick>=capture_ticks[0]:
			var requested_tick:int=capture_ticks.pop_front()
			var image:=root.get_texture().get_image()
			var path:=output.path_join("follow-"+str(requested_tick)+".png")
			var outcome:=image.save_png(path) if image!=null and not image.is_empty() else ERR_INVALID_DATA
			record.views.append({"requested":requested_tick,"tick":tick,"status":outcome,"position":[pos.x,pos.y],"origin":[host.camera_origin.x,host.camera_origin.y]})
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
		if lift_tick<0:
			if on_berth and contacts>0:
				contact_ticks+=1
				contact_run+=1
			else:
				contact_run=0
			var upright:=absf(wrapf(float(state.rotation),-PI,PI))<.25
			var quiet:=v.length()<1.25 and absf(float(state.angular_velocity))<.12
			dwell=dwell+1 if on_berth and contacts>0 and quiet and upright else 0
			best_dwell=maxi(best_dwell,dwell)
			if contact_run>=12:
				lift_tick=tick
				lift_pose=pos
				samples.append({"event":"lift_requested_from_confirmed_deck_contact","tick":tick,"contacts":contacts,"position":[pos.x,pos.y],"velocity":[v.x,v.y],"rotation":state.rotation})
				print("LAUNCH ",samples.back())
			elif tick-handoff_tick>540:
				break
		if lift_tick>=0:
			peak_ascent=maxf(peak_ascent,lift_pose.y-pos.y)
			var goal:=Vector2(1064,1950) if lift_gate_tick<0 else Vector2(1006,1947)
			host.qualification_action=control(state,goal,false,true)
			if lift_gate_tick<0 and pos.distance_to(goal)<8 and contacts==0 and lift_pose.y-pos.y>=20:
				lift_gate_tick=tick
				samples.append({"event":"airborne_above_deck","tick":tick,"position":[pos.x,pos.y],"contacts":contacts})
				print("LIFT ",samples.back())
			var exit_ok:=lift_gate_tick>=0 and pos.distance_to(Vector2(1006,1947))<10 and contacts==0 and v.length()<9 and absf(wrapf(float(state.rotation),-PI,PI))<.35
			exit_run=exit_run+1 if exit_ok else 0
			if (tick-lift_tick)%30==0 or exit_run==30:
				samples.append({"tick":tick,"position":[pos.x,pos.y],"speed":v.length(),"rotation":state.rotation,"contacts":contacts,"exit_dwell":exit_run})
			if exit_run>=30:
				exit_tick=tick
				break
			if tick-lift_tick>1100:
				break
	host.qualification_action={}
	check(wb.toggle_pause(),"ordinary Workbench pauses at route end")
	var after:=await play_bytes()
	record.route={"expected":flight.size()-1,"reached":reached,"ticks":seen}
	record.berth={"target":[1064,1962],"deck_y":1998,"handoff_tick":handoff_tick,"contact_ticks":contact_ticks,"longest_unpowered_dwell":best_dwell,"samples":samples}
	record.recovery={"lift_request_tick":lift_tick,"airborne_gate_tick":lift_gate_tick,"exit_gate_tick":exit_tick,"exit_dwell":exit_run,"peak_ascent":peak_ascent}
	record.initial_hash=digest(data)
	record.end_hash=digest(after)
	check(reached.size()==flight.size()-1,"all main and berth approach gates reached without teleport")
	check(contact_ticks>0,"authoritative Rapier body contacts on expected deck")
	check(lift_tick>=0 and lift_gate_tick>lift_tick,"contacts sustained for 12 ticks before piloted lift through the airborne gate")
	check(exit_tick>lift_gate_tick and exit_run>=30,"30 stable airborne exit ticks at legible route gate")
	check(record.views.size()==4 and record.views.all(func(v:Dictionary)->bool:return v.status==OK),"matched moving follow captures")
	check(data==after,"flight and landing retain exact native material plane")
