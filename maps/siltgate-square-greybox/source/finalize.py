from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,struct,zipfile,hashlib,shutil
R=Path(__file__).resolve().parent
O=R/'release'; E=O/'evidence'
case='square-mine-2048-greybox'
root=R/'evidence'/case
sc=R/'replay/evidence'/case
read=lambda p:json.loads(p.read_text())
a=read(R/'sectors'/f'{case}.json')
fs={'create':root/'create.json','wet':root/'wet.json','dry':root/'dry.json','shortcut':sc/'shortcut.json','capture':root/'capture.json'}
expected={k:s['sha256_material_le16'] for k,s in a['materials'].items()}
proof={'dimension':a['extent'],'route_phase_results':{},'render_notes':[]}
for k,p in fs.items():
 b=read(p)
 assert not b['failures'] and b['hashes']==expected and b['completed'],(k,b.get('failures'))
 if k in a['routes']:
  n=len(b['flight']['reached']);assert n==len(a['routes'][k])
  assert b['water_after']['outside_basin_margin']==0
  proof['route_phase_results'][k]={'checkpoints':n,'ticks':b['flight']['ticks'],'water_before':b['water_before'],'water_after':b['water_after']}
  if k=='shortcut':
   assert b['shortcut']['before']['solid_in_center']>=1000
   assert b['shortcut']['after_ordinary_eraser']['solid_in_center']==0
   proof['shortcut']=b['shortcut']
 shutil.copyfile(p,E/f'{k}.json')
with zipfile.ZipFile(O/'siltgate-2048-greybox-strata004.zip') as z:
 assert z.testzip() is None
 data=z.read(f'setup-{case}.json')
 nb=struct.unpack_from('<I',data,12)[0]
 assert data[:8]==b'CYSSTRAT'
 s=json.loads(data[52:52+nb]);assert s['scene']['extent']==[2048,2048]
 sha=hashlib.sha256(data).hexdigest()
 assert sha in (E/'launcher-linux.log').read_text()
 proof['save_sha256']=sha
 proof['play_comfort_default']=s['scene']['presentation']['enabled']==False
(E/'qualification.json').write_text(json.dumps(proof,indent=2)+'\n')
# Conservative crop only. In-engine views, no generated scenery.
font=lambda n: ImageFont.truetype('DejaVuSans.ttf',n)
canvas=Image.new('RGB',(1550,1040),'#151d28');d=ImageDraw.Draw(canvas)
d.text((23,15),'SILTGATE / NATIVE WORKBENCH CHECKS',font=font(35),fill='#e8eee9')
d.text((25,62),'2048 square greybox. Actual native screens, not final artwork.',font=font(19),fill='#afc4cf')
pictures=[('flooded-gallery','Wet branch: standing water and the raised far sill'),
          ('temple-reveal','Temple: approach, floor and reveal room'),
          ('shortcut-closed','Shortcut: actual closed silt repair'),
          ('shortcut-open','Shortcut: the same spot after ordinary Eraser drag')]
for j,(k,t) in enumerate(pictures):
 x=25+(j%2)*753;y=105+j//2*450; im=Image.open(root/(k+'.png')).convert('RGB')
 d.text((x,y),t,font=font(18),fill='#cde2df')
 cropped=im.crop((245,149,1242,818));cropped.thumbnail((730,397),Image.Resampling.LANCZOS)
 canvas.paste(cropped,(x,y+29))
canvas.crop((0,0,1550,1014)).save(O/'siltgate-native-views.jpg',quality=93,subsampling=0)
print(proof)
