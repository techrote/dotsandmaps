extends SceneTree
# External entry point for the matching Strata 004 evaluator. No engine edits.
const CASES := {
	"o08-underdeck-ball": {
		"extent":[576,768], "actor":"acrobat",
		"sha256":"69676f3f90bbef80491bed0a6143ea423d0b93ae3161974017513cab2c2ecc78"},
	"a07-counterweight-city-interior": {
		"extent":[512,832], "actor":"gyrocrate",
		"sha256":"c4911ca72a2a89dca1021a478c1ba51fd13f56b09840812d45d5c7506e14aa68"},
	"x11-peristaltic-stair": {
		"extent":[512,768], "actor":"acrobat",
		"sha256":"7e38aeb6f188d03706c41c8a8367f06bb3ee6b169cefa91b3bbda3040a5e2005"},
}
var host: Control
var wb: Control

func _initialize() -> void:
	launch.call_deferred()

func refuse(message: String) -> void:
	printerr("PORTRAIT LOAD FAILED: " + message)
	quit(1)

func wait_for(predicate: Callable, limit_ms: int) -> bool:
	var deadline := Time.get_ticks_msec() + limit_ms
	while Time.get_ticks_msec() < deadline:
		if predicate.call(): return true
		if is_instance_valid(host) and host.simulation_worker.has_failed(): return false
		await process_frame
	return predicate.call()

func idle() -> bool:
	return is_instance_valid(wb) and not wb.applied.is_empty() and not wb.busy() \
		and host.pending_microscenario_apply.is_empty() and not host.simulation_worker.paint_state().busy

func launch() -> void:
	var args := OS.get_cmdline_user_args()
	var i := args.find("--portrait")
	var label := args[i+1] if i>=0 and i+1<args.size() else ""
	if not CASES.has(label):
		refuse("Open one of the three supplied map BAT files."); return
	var expected: Dictionary = CASES[label]
	var path := "user://workbench/setup-" + label + ".json"
	if not FileAccess.file_exists(path):
		refuse("Named save was not installed at " + ProjectSettings.globalize_path(path)); return
	if FileAccess.get_sha256(path) != expected.sha256:
		refuse("This named save differs from the shipped pilot."); return
	if not ProjectSettings.get_global_class_list().any(func(row: Dictionary) -> bool: return row.get("class") == &"CyberRigidBodyCoupling"):
		refuse("The first-run import did not register Workbench classes."); return
	for native_class in ["CyberNativeCellWorld", "CyberDemoBridge"]:
		if not ClassDB.class_exists(native_class):
			refuse("The evaluator did not register " + native_class + ". Check the bundled native libraries."); return
	var reader := load("res://scripts/depth/workbench_layer_document.gd") as Script
	if reader == null or not reader.can_instantiate():
		refuse("Workbench's STRATA reader did not compile. See the Godot error above."); return
	var payload: Dictionary = reader.call("read_named",label)
	if not payload.get("layered",false):
		refuse(str(payload.get("error","This is not a CYSSTRAT save."))); return
	set_meta("cybersand_feature","shared_workbench")
	var scene := load("res://main.tscn") as PackedScene
	if scene == null:
		refuse("The evaluator's main Workbench scene could not be opened."); return
	host = scene.instantiate()
	root.add_child(host)
	current_scene = host
	wb = host.shared_workbench
	for control: SpinBox in wb._extent: control.value=512
	if not await wait_for(idle,120000):
		refuse("Workbench did not finish starting: " + str(wb.message)); return
	wb._name.text = label
	if not wb.load_setup():
		refuse(str(wb.message)); return
	if not await wait_for(func() -> bool:
		return idle() and wb.strata != null and wb.strata.has_document() and host.physical_actor_session != null,120000):
		refuse("Native map admission did not complete: " + str(wb.message)); return
	var doc: Dictionary = wb.strata.document()
	var actor: Dictionary = host.physical_actor_session.workbench_actor_state(1)
	if doc.get("extent") != expected.extent or doc.planes.size() != 4 \
		or wb.strata.layer_owner.stats().native_world_count != 3 or actor.get("model") != expected.actor:
		refuse("The loaded canvas, native planes or spawn actor are not the shipped pilot."); return
	if not wb.select_instance(1) or not wb.pilot_instance(1):
		refuse("Could not select the intended pilot: " + str(wb.message)); return
	wb._camera.select(1)
	wb.set_camera(1)
	print("PORTRAIT READY: %s / %s / %s / paused=%s" % [label, expected.actor, expected.sha256, str(host.paused)])
	if "--check-only" in args:
		host.queue_free()
		await process_frame
		await process_frame
		quit(0)
