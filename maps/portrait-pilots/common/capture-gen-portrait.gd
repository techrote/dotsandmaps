extends "res://tests/test_architectural_generator.gd"

func run() -> void:
	root.size = Vector2i(1550,980)
	change_scene_to_file("res://feature_launcher.tscn")
	await scene_changed
	current_scene.launch("shared_workbench")
	await scene_changed
	host = current_scene
	wb = host.shared_workbench
	dialog = wb._generated_dialog
	if not await until(installed,"ordinary Shared Workbench ready"): quit(1);return
	var ids := OS.get_environment("PORTRAIT_GEN_STYLES").split(",",false)
	var seed_code := int(OS.get_environment("PORTRAIT_GEN_SEED"))
	if seed_code==0: seed_code=605
	var presets: Array = Project.builtin_presets()
	dialog.open_new()
	dialog._architecture_button.pressed.emit()
	var panel: ConfirmationDialog = dialog._architecture
	var chooser: OptionButton = panel._style_controls[0].chooser
	var picker: Array = []
	for i: int in chooser.item_count:
		var n := chooser.get_item_id(i)
		picker.append({"label":chooser.get_item_text(i),"id":str(presets[n].id) if n>=0 and n<presets.size() else "custom"})
	if not check(picker.size()>=20,"actual ordinary UI picker inventory"): quit(1);return
	write_json("picker-order.json",{"revision":OS.get_environment("CYBERSAND_SOURCE_REVISION"),"display_order":picker,"last_twenty":picker.slice(-20)})
	var cases: Array = []
	var formats: Array = []
	for id: String in ids:
		formats.append([id])
	if ids.size()>1 and ids.size()<=5:
		formats.append(Array(ids))
	for format: Array in formats:
		var label: String = str(format[0]) if format.size()==1 else "mixed"
		var p: Dictionary=Project.default_project()
		p.extent=[512,512]
		p.zone_scale=64
		p.seed=seed_code
		p.automatic_tunnels=false
		p.styles=[]
		for id: String in format:
			var matches:=presets.filter(func(x: Dictionary)->bool: return x.id==id)
			if not check(matches.size()==1,"exact stable style exists: "+id): quit(1);return
			p.styles.append({"enabled":true,"share":100.0/format.size(),"preset":matches[0]})
		if not panel.visible:
			dialog.open_new()
			dialog._architecture_button.pressed.emit()
		if not check(panel.set_project(p),label+" accepted by ordinary form"): quit(1);return
		panel._apply()
		if not await until(func()->bool: return dialog._phase=="ready" or dialog._phase=="failed",label+" native result"): quit(1);return
		if not check(dialog._phase=="ready",label+" native dialog preview: "+dialog._status.text): quit(1);return
		var packet: Dictionary=dialog._ready_packet
		var result := Image.create_from_data(512,512,false,Image.FORMAT_RGBA8,dialog._pixels)
		if not check(result.save_png(output_dir().path_join(label+".png"))==OK,label+" exact GEN preview pixels"): quit(1);return
		var bytes := FileAccess.open(output_dir().path_join(label+".mat8"),FileAccess.WRITE)
		bytes.store_buffer(packet.cells)
		bytes.close()
		cases.append({"name":label,"settings":p,"material_sha256":packet.sha256,"recipe_sha256":packet.recipe_sha256,"generator_fingerprint":packet.generator_fingerprint,"receipts":packet.receipt_hashes.size(),"status":dialog._status.text})
	write_json("gen-receipts.json",{"cases":cases,"evidence":"Native Workbench generate preview; palette PNG, not shader framebuffer","revision":OS.get_environment("CYBERSAND_SOURCE_REVISION"),"godot":Engine.get_version_info().string,"display":DisplayServer.get_name()})
	print("PORTRAIT_GEN_CASES ",cases.size())
	quit(0)
