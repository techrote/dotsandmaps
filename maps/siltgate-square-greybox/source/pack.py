"""Bundle exact, independent ultrawide map saves with the matched evaluator launcher."""
from pathlib import Path
import hashlib,json,re,struct,zipfile,sys
here=Path(__file__).resolve().parent
out=here/"release/siltgate-2048-greybox-strata004.zip"
out.parent.mkdir(parents=True,exist_ok=True)
prior=here/"launcher-src"
source=(prior/"launch-portrait.gd").read_text()
batch=(prior/"runner-template.txt").read_text()
meta=json.loads((here/"manifest.json").read_text())
titles={k["label"]:k["title"] for k in meta["sectors"]}
config={}
entries={}
assert len(sys.argv)==2, "supply the exact Siltgate greybox save"
for index,(lane,pathstr) in enumerate(zip(titles,sys.argv[1:]),1):
    path=Path(pathstr)
    raw=path.read_bytes()
    assert raw[:8]==b"CYSSTRAT",path
    v,hl,pl=struct.unpack_from("<III",raw,8)
    assert len(raw)==52+hl+pl
    h=json.loads(raw[52:52+hl])
    opts=h["scene"]["presentation"]
    assert opts["parallax_strength"]==0 and not opts["enabled"]
    assert h["scene"]["extent"]==[2048,2048]
    assert all(v["parallax"]==0 for v in h["scene"]["optics"]["planes"].values())
    a=h["starting_setup"];chosen=next(x for x in a["actors"] if x["id"]==a["selected"])
    assert chosen["model"]=="arcadelander"
    label=path.stem.removeprefix("setup-")
    assert label==lane,(label,lane)
    config[label]={"extent":h["scene"]["extent"],"actor":chosen["model"],"actor_id":chosen["id"],
                   "sha256":hashlib.sha256(raw).hexdigest()}
    entries[path.name]=raw
    entries[f"Open {index:02d} - {titles[lane]}.bat"]=batch.replace("@LABEL@",label).replace("\n","\r\n").encode("ascii")
source=re.sub(r"const CASES := \{.*?\n\}\nvar host","const CASES := "+json.dumps(config,indent=2)+"\nvar host",source,count=1,flags=re.S)
source=source.replace('set_meta("cybersand_feature","shared_workbench")','''set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup_script:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup_script.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})''')
source=source.replace('var actor: Dictionary = host.physical_actor_session.workbench_actor_state(1)','var aid := int(expected.actor_id)\n\tvar actor: Dictionary = host.physical_actor_session.workbench_actor_state(aid)')
source=source.replace('not wb.select_instance(1) or not wb.pilot_instance(1)','not wb.select_instance(aid) or not wb.pilot_instance(aid)')
source=source.replace('print("PORTRAIT READY:', '''if bool(doc.presentation.enabled) or not wb.strata.presenter.effective_visible("play"):
		refuse("This package must launch in native Play-only Comfort mode."); return
	for layer in ["scripted","background","effects"]:
		if wb.strata.presenter.effective_visible(layer):
			refuse("An independently sampled rear plane is visible at launch."); return
	print("COMFORT DEFAULT: Play visible, all rear presentation hidden")
	print("PORTRAIT READY:''')
guide="""SILTGATE - 2048 x 2048 GREYBOX / STRATA 004

Extract this ZIP into a folder immediately inside the matching Strata 004 evaluator.
Double-click Open 01 - Siltgate Square Greybox.bat, then press P.
This is one new map. It does not replace any existing save.
The pale repair can be opened with Workbench Eraser, radius 24,
dragging across x922 to x986 at y704 while paused.
Comfort is the native Play-only view at startup. Windows BAT execution itself
was not exercised; the documented engine witness used Linux.

Pinned evaluator:
https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278
Source revision 3af38ea9635445c4e415fef8acd688859fd26649
"""
entries["launch-portrait.gd"]=source
entries["READ-ME.txt"]=guide
entries["SECTOR-LIST.txt"]="\r\n".join(k for k in titles)+"\r\n"
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for name,body in entries.items():
  info=zipfile.ZipInfo(name,(2026,12,6,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,body)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 assert all(z.read(k)==v for k,v in entries.items() if k.startswith("setup-"))
(out.parent/"save-checksums.json").write_text(json.dumps(config,indent=2)+"\n")
print(out,out.stat().st_size)
