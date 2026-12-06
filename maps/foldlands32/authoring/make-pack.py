"""Bundle exact, independent ultrawide map saves with the matched evaluator launcher."""
from pathlib import Path
import hashlib,json,re,struct,zipfile,sys
here=Path(__file__).resolve().parent
out=here/"release/foldlands32-strata004-windows.zip"
out.parent.mkdir(parents=True,exist_ok=True)
prior=here/"launcher-src"
source=(prior/"launch-portrait.gd").read_text()
batch=(prior/"runner-template.txt").read_text()
meta=json.loads((here/"manifest.json").read_text())
titles={k["label"]:k["title"] for k in meta["sectors"]}
config={}
entries={}
assert len(sys.argv)==17, "supply all sixteen exact named saves, sorted 01..16"
for index,(lane,pathstr) in enumerate(zip(titles,sys.argv[1:]),1):
    path=Path(pathstr)
    raw=path.read_bytes()
    assert raw[:8]==b"CYSSTRAT",path
    v,hl,pl=struct.unpack_from("<III",raw,8)
    assert len(raw)==52+hl+pl
    h=json.loads(raw[52:52+hl])
    opts=h["scene"]["presentation"]
    assert opts["parallax_strength"]==0
    assert h["scene"]["extent"]==[2048,1024]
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
guide="""THE FOLDLANDS / CYBERSAND STRATA 004

Extract the matching evaluator and this ZIP into a new folder INSIDE it.
Double-click Install All and Open 01.bat and then press P in Workbench.
Numbered Open files also work one at a time; each verifies the matching build.
To keep the same Workbench open, type any exact save name listed in
SECTOR-LIST.txt and click Load start. The far end of each sector meets the
next authored region at the same global geology, but loading does reset Play
and pilot state. This is not a seamless streaming evaluator, or one
32768-cell-wide native save. An existing differently edited save is not overwritten.

Matching evaluator:
https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278
Source revision 3af38ea9635445c4e415fef8acd688859fd26649
Windows batch execution itself was not tested.
"""
install=r"""@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "MAPDIR=%~dp0"
set "KIT=%MAPDIR%.."
set "REVISION=3af38ea9635445c4e415fef8acd688859fd26649"
if not exist "%KIT%\evaluation-manifest.json" goto failed
if not exist "%KIT%\Open Workbench.cmd" goto failed
if not exist "%KIT%\godot\project.godot" goto failed
findstr /I /C:"%REVISION%" "%KIT%\evaluation-manifest.json" >nul 2>&1
if errorlevel 1 goto failed
set "DEST=%KIT%\userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench"
for %%S in (@ALL@) do (
    if not exist "%MAPDIR%%%S" goto failed
    if exist "%DEST%\%%S" (
        fc /b "%MAPDIR%%%S" "%DEST%\%%S" >nul 2>&1
        if errorlevel 1 (
            echo Existing different save %%S was not overwritten. Back it up or rename it.
            goto failed
        )
    )
)
if not exist "%DEST%\." mkdir "%DEST%"
if not exist "%DEST%\." goto failed
for %%S in (@ALL@) do (
    if not exist "%DEST%\%%S" (
        copy /b /-y "%MAPDIR%%%S" "%DEST%\%%S" <nul >nul
        if errorlevel 1 goto failed
    )
)
call "%MAPDIR%Open 01 - Willow Country.bat"
exit /b %ERRORLEVEL%
:failed
echo Verify the whole ZIP is extracted inside the matching Strata 004 build.
pause
exit /b 1
"""
entries["launch-portrait.gd"]=source
entries["READ-ME.txt"]=guide
entries["SECTOR-LIST.txt"]="\r\n".join(k for k in titles)+"\r\n"
entries["Install All and Open 01.bat"]=install.replace("@ALL@",' '.join("setup-"+k+".json" for k in titles)).replace("\n","\r\n").encode("ascii")
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for name,body in entries.items():
  info=zipfile.ZipInfo(name,(2026,12,6,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,body)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 assert all(z.read(k)==v for k,v in entries.items() if k.startswith("setup-"))
(out.parent/"save-checksums.json").write_text(json.dumps(config,indent=2)+"\n")
print(out,out.stat().st_size)
