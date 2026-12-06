from pathlib import Path
import hashlib,json,re,struct,zipfile
R=Path(__file__).resolve().parent
template=R/'templates'
label='stormwell-crossing'
raw=next((R/'runtime').glob('data/**/setup-'+label+'.json')).read_bytes()
v,h,p=struct.unpack_from('<III',raw,8)
assert raw[:8]==b'CYSSTRAT' and 52+h+p==len(raw)
head=json.loads(raw[52:52+h])
doc=head['scene']
assert doc['extent']==[1024,1024] and not doc['presentation']['enabled']
a=head['starting_setup']
assert a['selected']==1 and a['actors'][0]['model']=='arcadelander'
sha=hashlib.sha256(raw).hexdigest()
cfg={label:{'extent':[1024,1024],'actor':'arcadelander','sha256':sha}}
batch=(template/'runner-template.txt').read_text().replace("@LABEL@",label).replace("\n","\r\n")
script=(template/'launch-portrait.gd').read_text()
script=re.sub(r"const CASES := \{.*?\n\}\nvar host","const CASES := "+json.dumps(cfg,indent=2)+"\nvar host",script,count=1,flags=re.S)
script=script.replace('set_meta("cybersand_feature","shared_workbench")','''set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	var setup_script:=load("res://scripts/workbench_setup.gd") as Script
	set_meta("cybersand_playable_recovery",{"workbench":setup_script.call("fresh",bridge.call(&"default_liquid_policy"),Vector2i(512,512))})''')
script=script.replace('or wb.strata.layer_owner.stats().native_world_count != 3 or actor.get("model") != expected.actor:', 'or doc.presentation.enabled or not wb.strata.presenter.effective_visible("play") or actor.get("model") != expected.actor:')
script=script.replace('Open one of the three supplied map BAT files.','Open Stormwell Crossing.bat.')
script=script.replace('PORTRAIT LOAD FAILED','STORMWELL LOAD FAILED').replace('PORTRAIT READY','STORMWELL READY')
entries={
 'Open Stormwell Crossing.bat':batch.encode('ascii'),
 'launch-portrait.gd':script.encode(),
 'setup-'+label+'.json':raw,
 'README.txt':(R/'README.md').read_bytes(),
 'verification/GEN-settings.json':(R/'gen/screenshot-settings.json').read_bytes(),
 'verification/GEN-receipt.json':(R/'gen/receipt.json').read_bytes(),
 'verification/exact-map-sha256.txt':(sha+'  setup-'+label+'.json\n').encode()}
for name in ["create","high","descent","capture"]:
 f=R/'evidence'/f'{name}.json'
 if f.exists():
  body=f.read_bytes();assert not json.loads(body)['failures'];entries['verification/'+name+'.json']=body
lf=R/'evidence/landing.json'
if lf.exists() and not json.loads(lf.read_text())['failures']:
 entries['verification/landing.json']=lf.read_bytes()
mf=R/'evidence/layout-manifest.json'
if mf.exists():entries['verification/layout-manifest.json']=mf.read_bytes()
for file in ["Native Workbench Views.jpg","External Route Card.jpg"]:
 f=R/'release'/file
 if f.exists():entries[file]=f.read_bytes()
out=R/'release'/'Stormwell-Crossing-Strata004.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for name,body in entries.items():z.writestr(name,body)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 assert hashlib.sha256(z.read('setup-'+label+'.json')).hexdigest()==sha
 z.extractall(R/'portable')
print(out,sha)
