extends "res://tools/qualify_workbench_strata2.gd"

var src: Dictionary
var extent:=Vector2i(2048,2048)
var view: Array
const Catalog=preload("res://scripts/usable_catalog.gd")

func run()->void:
	phase=OS.get_environment("ARC_PHASE")
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=DisplayServer.get_name()=="headless"
	src=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("ARC_SOURCE")))
	scene_id=src.name
	view=src.view
	record={"seed":src.seed,"generated_sha256":src.base_sha256,"phase":phase,"display":DisplayServer.get_name(),
		"godot":Engine.get_version_info().string,"source":"3af38ea9635445c4e415fef8acd688859fd26649","material_trace":[]}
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
	if not await until(idle,"ordinary Workbench bootstrap",55000):finish();return
	strata=wb.ensure_strata()
	if phase=="create":
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits=src.planes.play
		var v:=Setup.instance("arcadelander",1,Vector2(src.spawn[0],src.spawn[1]))
		setup.actors=[v]
		if src.has("barrels"):
			for n:int in src.barrels.size():
				setup.actors.append(Setup.instance("reference_barrel",n+2,Vector2(src.barrels[n][0],src.barrels[n][1])))
		setup.selected=1
		setup.next_id=setup.actors.size()+1
		var doc:=Document.default_document(extent)
		doc.presentation.enabled=false
		doc.presentation.parallax_strength=0.0
		for p:Dictionary in doc.planes:
			if p.id!="play":p.rectangles=src.planes[p.id]
		if not check(Document.validate(doc).is_empty() and Setup.validate(setup).is_empty(),"named native material bounds and rectangle limits: "+Document.validate(doc)+" "+Setup.validate(setup)):finish();return
		if not check(strata.load_document({"setup":setup,"document":doc}),"ordinary Workbench admits authored map"):finish();return
	else:
		wb._name.text=src.name
		if not check(wb.load_setup(),"fresh-process named native load"):finish();return
	if not await until(func()->bool:return idle() and strata.has_document() and host.physical_actor_session!=null,"native 2048 square and Arcadelander ready",72000):finish();return
	check(not strata.document().presentation.enabled,"Play-only Comfort default")
	var a:=await play_bytes()
	check(digest(a)==src.hashes.play,"native 2048 material authority exact before sim")
	check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary pilot")
	if phase=="create":
		wb._name.text=src.name
		check(wb.save_setup(),"ordinary Workbench named four-plane save")
		check(Document.read_named(src.name).get("layered",false),"native saved layered payload")
	else:
		await trials(a)
	finish()

func histogram(a:PackedByteArray)->Dictionary:
	var n:={}
	for id in src.ids:n[str(int(id))]=0
	var low_water:=0;var low_powder:=0;var top:=2048;var wood:=0
	var roi:Array=src.roi
	for y:int in range(roi[1],roi[3]):
		for x:int in range(roi[0],roi[2]):
			var id:=a.decode_u16((y*2048+x)*2)
			var k:=str(id)
			if n.has(k):n[k]+=1
			if y>int(roi[3])-95 and id==3:low_water+=1
			if y>int(roi[3])-65 and id==2:low_powder+=1
			if id==22:top=mini(top,y)
			if id==7:wood+=1
	return {"counts":n,"water_low":low_water,"sand_low":low_powder,"steam_high_y":top}

func pull()->void:
	var helper:Script=load(get_script().resource_path.get_base_dir().path_join("trip.gd"))
	var p:=Vector2i(src.trigger[0],src.trigger[1])
	var material:=0 if src.paint=="Eraser" else (12 if src.paint=="Acid" else 6)
	check(await helper.call("apply",wb,p,int(src.radius),material),"one exact ordinary brush nudge enqueued")
	await process_frame
	await until(idle,"single Workbench brush nudge commits",60000)
	record["trigger"]=[p.x,p.y,src.radius,material]
	record.editor_message=wb.message
	print("ARC TRIP ",record.trigger," ",record.editor_message)

func trials(a:PackedByteArray)->void:
	wb._camera.select(0)
	wb._set_view(Vector2(view[0],view[1]),Vector2i(view[2],view[3]))
	var baseline:=histogram(a)
	record.baseline=baseline
	if not diagnostic_headless:
		await capture("armed")
		var area:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
		record.capture_crop=[roundi(area.position.x),roundi(area.position.y),roundi(area.size.x),roundi(area.size.y)]
		if not await until(idle,"renderer settles before click",5000):return
	if phase not in ["control","bhold"] and not src.has("barrels"):await pull()
	await settle()
	var after_click:=await play_bytes()
	if after_click.is_empty():return
	record.after_click=histogram(after_click)
	check(digest(after_click)!=digest(a) if phase not in ["control","bhold"] and not src.has("barrels") else digest(after_click)==digest(a),"treatment has exactly one real edit; control has none")
	var t0:int=play_identity().native_tick
	var physically_triggered:=false
	for delta:int in [25,60,115,180,270,390]:
		if not check(wb.toggle_pause(),"ordinary Play resumes"):return
		if src.has("barrels") and phase not in ["control","bhold"] and not physically_triggered:
			var helper:Script=load(get_script().resource_path.get_base_dir().path_join("trip.gd"))
			check(await helper.call("topple",wb),"only the first stock barrel gets a shove")
			physically_triggered=true
		if not await until(func()->bool:return play_identity().native_tick>=t0+delta,"native solver reaches tick %s"%delta,105000):return
		if not check(wb.toggle_pause(),"ordinary Play pauses for material readback"):return
		await process_frame
		var cells:=await play_bytes()
		var row:=histogram(cells);row["tick"]=int(play_identity().native_tick)-t0
		if src.has("barrels"):
			var poses:=[]
			for id:int in [2,3,4]:
				var hit:Dictionary=host.physical_actor_session.workbench_actor_state(id)
				var pos:Vector2=hit.position
				poses.append([pos.x,pos.y,hit.rotation])
			row["barrels"]=poses
		record.material_trace.append(row)
		print("ARC DATA ",src.name," ",phase," ",JSON.stringify(row))
		if not diagnostic_headless and delta in [25,60,115,180,270]:await capture("tick-"+str(delta))
		if not diagnostic_headless and not await until(idle,"renderer settles before resume",6000):return
	var t1:=play_identity()
	check(t1.native_tick>t0 and t1.rapier_tick>0,"native material and Rapier lanes both advance")
