from pathlib import Path
import hashlib,json,re,struct,zipfile
r=Path(__file__).resolve().parent
out=r/'release'/'District-Arcology-Department-of-Consequences.zip'
old=r/'templates'
source=(old/'launch-portrait.gd').read_text()
batch=(old/'runner-template.txt').read_text()
keys=['false-alarm','executive-laundry','performance-review','board-meeting']
config={}; entries={}
for ix,key in enumerate(keys,1):
 label='district-'+key
 spec=json.loads((r/'sectors'/f'{label}.json').read_text())
 hit=list((r/'runtime'/label).glob('data/**/setup-'+label+'.json'))
 assert len(hit)==1,hit
 raw=hit[0].read_bytes()
 assert raw[:8]==b'CYSSTRAT'
 v,h,p=struct.unpack_from('<III',raw,8)
 assert 52+h+p==len(raw)
 head=json.loads(raw[52:52+h]); scene=head['scene']
 assert scene['extent']==[2048,2048] and not scene['presentation']['enabled']
 config[label]={'extent':[2048,2048],'actor':'arcadelander','sha256':hashlib.sha256(raw).hexdigest(),'title':spec['title'],
    'trigger':spec['trigger'],'radius':spec['radius'],'material':{'Eraser':0,'Fire':6,'Acid':12}[spec['paint']],
    'button':['Pull QUENCH','Spill DYE','Send MEMO','Topple first barrel'][ix-1],'view':spec['view'], 'kind':'topple' if ix==4 else 'brush'}
 entries[hit[0].name]=raw
 entries[f"Open {ix:02d} - {spec['title'].title()}.bat"]=batch.replace("@LABEL@",label).replace("\n","\r\n").encode('ascii')
source=re.sub(r"const CASES := \{.*?\n\}\nvar host","const CASES := "+json.dumps(config,indent=2)+"\nvar host",source,count=1,flags=re.S)
source=source.replace('set_meta("cybersand_feature","shared_workbench")','''set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup_script:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup_script.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})''')
source=source.replace('or wb.strata.layer_owner.stats().native_world_count != 3 or actor.get("model") != expected.actor:', 'or bool(doc.presentation.enabled) or actor.get("model") != expected.actor:')
a=source.index('\twb._camera.select(1)');b=source.index('\tif "--check-only" in args:',a)
source=source[:a]+'''	frame_exhibit(expected)
	print("DISTRICT READY: %s / %s / paused=%s" % [label,expected.sha256,str(host.paused)])
	if "--trip-check" in args:
		await trip(expected)
		if not triggered or host.paused:
			refuse("The single-shot reaction control failed.");return
		print("DISTRICT TRIP OK: ",label)
		host.queue_free()
		await process_frame
		await process_frame
		quit(0)
		return
	if not "--check-only" in args:
		add_desk(expected)
''' +source[b:]
source += '''
var triggered := false
var button: Button

func frame_exhibit(expected: Dictionary) -> void:
	var v: Array=expected.view
	wb._camera.select(0)
	wb._set_view(Vector2(v[0],v[1]),Vector2i(v[2],v[3]))

func trip(expected: Dictionary) -> void:
	if triggered or not idle(): return
	if is_instance_valid(button):button.disabled=true
	if not host.paused and not wb.toggle_pause():
		if is_instance_valid(button):button.disabled=false
		return
	frame_exhibit(expected)
	if not await wait_for(idle,10000):
		if is_instance_valid(button):button.disabled=false
		return
	var helper:Script=load(get_script().resource_path.get_base_dir().path_join("trip.gd"))
	if expected.kind=="topple":
		triggered=wb.toggle_pause() and await helper.call("topple",wb)
		if is_instance_valid(button):button.text="Barrel nudged" if triggered else "Nudge refused"
		return
	if not await helper.call("apply",wb,Vector2i(expected.trigger[0],expected.trigger[1]),int(expected.radius),int(expected.material)):
		if is_instance_valid(button):
			button.text="Edit refused; click to retry"
			button.disabled=false
		return
	await process_frame
	if not await wait_for(idle,25000):return
	triggered=wb.toggle_pause()
	if is_instance_valid(button):button.text="Trip sent" if triggered else "Paused: use P"

func add_desk(expected: Dictionary) -> void:
	var overlay:=CanvasLayer.new()
	overlay.layer=100
	host.add_child(overlay)
	var panel:=PanelContainer.new()
	overlay.add_child(panel)
	panel.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_LEFT)
	panel.position.y-=70
	panel.position.x+=18
	var row:=HBoxContainer.new()
	panel.add_child(row)
	var exhibit:=Button.new()
	exhibit.text="Show exhibit";exhibit.focus_mode=Control.FOCUS_NONE
	exhibit.pressed.connect(func()->void:frame_exhibit(expected))
	row.add_child(exhibit)
	button=Button.new()
	button.text=expected.button;button.focus_mode=Control.FOCUS_NONE
	button.pressed.connect(func()->void:trip.call_deferred(expected))
	row.add_child(button)
	var follow:=Button.new()
	follow.text="Follow Arcadelander";follow.focus_mode=Control.FOCUS_NONE
	follow.pressed.connect(func()->void:wb._camera.select(1);wb.set_camera(1))
	row.add_child(follow)
'''
entries['launch-portrait.gd']=source.replace('PORTRAIT LOAD FAILED','DISTRICT LOAD FAILED')
entries['trip.gd']=(r/'trip.gd').read_bytes()
entries['READ-ME.txt']='''DISTRICT ARCOLOGY: DEPARTMENT OF CONSEQUENCES
Four native 2048 x 2048 CyberSand Workbench maps

Extract this whole ZIP into a folder directly inside the matched Strata 004 evaluator.
Double-click one of the numbered BAT files. The exhibit framed on load is armed and paused.
Click the named trigger at the bottom of the window. It does one normal Workbench
brush edit (or one physical shove in Board Meeting), then lets the native simulation run.
No reaction is animated or scripted.
To fly: P to unpause if needed, Follow Arcadelander to follow the pilot. A/D to tilt,
W for thrust. Show exhibit returns the camera to the trap. Reopen the BAT to reset.
The saves also work in the ordinary named Load panel after install. A save of the
same name with different contents is never overwritten by the BAT.
The lead reactions are:
01 False Alarm: water jet hits the hot cup, making steam and leaving stone.
02 Executive Laundry: acid eats a wooden seam under a dye hopper.
03 Performance Review: the payroll memo lights the entire inbox conveyor.
04 Board Meeting: one Rapier barrel shoves another off the directors' platform.
Play-only Comfort is on by default, with the generated rear data retained.
Pinned Strata 004 evaluator (source 3af38ea9635445c4e415fef8acd688859fd26649):
https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278
'''
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for k,v in entries.items():z.writestr(k,v)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 (r/'launcher-check').mkdir(exist_ok=True)
 z.extractall(r/'launcher-check')
(r/'release'/'checksums.json').write_text(json.dumps(config,indent=2)+'\n')
print(out,out.stat().st_size)
