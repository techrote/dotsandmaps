"""Bundle exact, independent ultrawide map saves with the matched evaluator launcher."""
from pathlib import Path
import hashlib,json,re,struct,zipfile,sys
here=Path(__file__).resolve().parent
out=here/"ringlight-expedition-windows.zip"
out.parent.mkdir(parents=True,exist_ok=True)
prior=here/"launcher-src"
source=(prior/"launch-portrait.gd").read_text()
batch=(prior/"runner-template.txt").read_text()
titles={"epic":"Ringlight Expedition"}
config={}
entries={}
assert len(sys.argv)==2, "supply three final save paths (delta, glacial, reef)"
for lane,pathstr in zip(titles,sys.argv[1:]):
    path=Path(pathstr)
    raw=path.read_bytes()
    assert raw[:8]==b"CYSSTRAT",path
    v,hl,pl=struct.unpack_from("<III",raw,8)
    assert len(raw)==52+hl+pl
    h=json.loads(raw[52:52+hl])
    opts=h["scene"]["presentation"]
    assert opts["parallax_strength"]==0
    assert h["scene"]["extent"][0]>=4*h["scene"]["extent"][1]
    a=h["starting_setup"];chosen=next(x for x in a["actors"] if x["id"]==a["selected"])
    assert chosen["model"]=="arcadelander"
    label=path.stem.removeprefix("setup-")
    config[label]={"extent":h["scene"]["extent"],"actor":chosen["model"],"actor_id":chosen["id"],
                   "sha256":hashlib.sha256(raw).hexdigest()}
    entries[path.name]=raw
    entries[f"Open {titles[lane]}.bat"]=batch.replace("@LABEL@",label).replace("\n","\r\n").encode("ascii")
source=re.sub(r"const CASES := \{.*?\n\}\nvar host","const CASES := "+json.dumps(config,indent=2)+"\nvar host",source,count=1,flags=re.S)
source=source.replace('set_meta("cybersand_feature","shared_workbench")','''set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup_script:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup_script.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})''')
source=source.replace('var actor: Dictionary = host.physical_actor_session.workbench_actor_state(1)','var aid := int(expected.actor_id)\n\tvar actor: Dictionary = host.physical_actor_session.workbench_actor_state(aid)')
source=source.replace('not wb.select_instance(1) or not wb.pilot_instance(1)','not wb.select_instance(aid) or not wb.pilot_instance(aid)')
source=source.replace('print("PORTRAIT READY:', '''if float(doc.presentation.parallax_strength) != 0.0:
		refuse("The shipped landscape must load with camera-relative parallax disabled."); return
	if "--verify-static-pan" in args:
		if not await verify_pan(wb.strata.presenter):
			refuse("Static-pan registration did not match across the four layers."); return
	print("PORTRAIT READY:''')
source+='''
# Test-only observation via the real layer-to-screen presentation transform; no
# artificial camera motion in normal launch.
func verify_pan(presenter: Node) -> bool:
	wb._camera.select(0)
	wb.set_camera(0)
	var target := Vector2(270, 175)
	var maximum_delta := 0.0
	var moved := false
	var prior := Vector2.INF
	for i in range(16):
		wb._set_view(Vector2(100.0+i*0.75,47.0),Vector2i(512,256))
		await process_frame
		var p: Vector2 = presenter.layer_to_screen(target,"play")
		if not p.is_finite() or p==Vector2(-1,-1): return false
		if prior.is_finite() and p.distance_to(prior)>0.1: moved=true
		prior=p
		for layer in ["background","effects","scripted"]:
			var d:Vector2=presenter.layer_to_screen(target,layer)
			maximum_delta=maxf(maximum_delta,d.distance_to(p))
	print("STATIC LAYER PAN: 16 positions, moved=%s, max relative px %.9f" % [moved,maximum_delta])
	return moved and maximum_delta<=0.001
'''
guide="""RINGLIGHT EXPEDITION - CYBERSAND STRATA 004

Extract all files into one folder INSIDE the Strata 004 build directory.
Double-click the BAT of the map to install and open its unchanged save.
The launcher selects Arcadelander (Vector Rush). Press P to play.
For ordinary controls see Vector Rush in Workbench. Maps keep their
STRATA layers and have camera-relative parallax set to zero.
Existing saves with different bytes will never be overwritten.

Matching evaluator:
https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278
Source revision 3af38ea9635445c4e415fef8acd688859fd26649
Test harness runs on Linux; Windows BAT execution is not certified.
"""
entries["launch-portrait.gd"]=source
entries["READ-ME.txt"]=guide
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for name,body in entries.items():z.writestr(name,body)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert all(z.read(k)==v for k,v in entries.items() if k.startswith("setup-"))
print(out,out.stat().st_size)
for label in config:print(label)
