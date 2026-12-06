extends "res://tests/test_architectural_generator.gd"

func run() -> void:
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench;dialog=wb._generated_dialog
	for c:SpinBox in wb._extent:c.value=512
	if not await until(installed,"Workbench ready"):quit(1);return
	var p:Dictionary=Project.default_project()
	p.automatic_tunnels=false
	p.styles=[]
	for row:Array in [["suspended-arcology",50.0,true],["interlock-brutalism",30.0,true],["overgrown-ruins",20.0,true],["civic-atrium",0.0,false],["transit-spine",0.0,false]]:
		var preset:Array=Project.builtin_presets().filter(func(x:Dictionary)->bool:return x.id==row[0])
		if not check(preset.size()==1,"preset "+str(row[0])):quit(1);return
		p.styles.append({"enabled":row[2],"share":row[1],"preset":preset[0]})
	dialog.open_new()
	dialog._architecture_button.pressed.emit()
	var panel:ConfirmationDialog=dialog._architecture
	if not check(panel.set_project(p),"screenshot settings loaded into the real form"):quit(1);return
	panel._apply()
	if not await until(func()->bool:return dialog._phase in ["ready","failed"],"generated"):quit(1);return
	if not check(dialog._phase=="ready",dialog._status.text):quit(1);return
	var packet:Dictionary=dialog._ready_packet
	Image.create_from_data(1024,1024,false,Image.FORMAT_RGBA8,dialog._pixels).save_png(output_dir().path_join("preview.png"))
	var f:=FileAccess.open(output_dir().path_join("native.mat8"),FileAccess.WRITE)
	f.store_buffer(packet.cells);f.close()
	write_json("screenshot-settings.json",p)
	write_json("receipt.json",{"hash":packet.sha256,"recipe":packet.recipe_sha256,"receipts":packet.receipt_hashes.size(),"status":dialog._status.text})
	print("GEN: ",dialog._status.text)
	quit()
