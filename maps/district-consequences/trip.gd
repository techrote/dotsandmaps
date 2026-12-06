extends RefCounted

# Exactly the standard paused human brush planner/transaction. A "trip"
# means one authored material edit; no follow-up edits, forces or explosions.
static func apply(wb: Control, p: Vector2i, radius: int, material: int) -> bool:
	var editor:Node=wb.paint_editor
	var token:=int(Time.get_ticks_usec())
	var result:Dictionary={}
	var receive:=func(t:int,receipt:Dictionary)->void:
		if t==token:result.merge(receipt,true)
	editor.deferred_brush_finished.connect(receive)
	if not editor.begin_deferred_brush(p,material,radius,token):
		editor.deferred_brush_finished.disconnect(receive)
		return false
	var until:=Time.get_ticks_msec()+35000
	while result.is_empty() and Time.get_ticks_msec()<until and is_instance_valid(editor):
		await wb.get_tree().process_frame
	if not is_instance_valid(editor):return false
	editor.deferred_brush_finished.disconnect(receive)
	return int(result.get("applied",0))>0 and str(result.get("status",""))!="refused"

# The visible test button applies a single bounded push to the first prop.
# All other bodies move only through Rapier contacts and gravity.
static func topple(wb: Control) -> bool:
	var session:Node=wb.host.physical_actor_session
	if session==null or wb.host.paused:return false
	await wb.get_tree().physics_frame
	var slot:int=session.slot_for_instance(2)
	if slot<0:return false
	var rig:Node=session._rigs[slot]
	var body:RigidBody2D=rig.bodies()[0]
	if not is_instance_valid(body):return false
	body.sleeping=false
	body.apply_impulse(Vector2(156.0,0.0),Vector2(0.0,-2.0))
	return true
