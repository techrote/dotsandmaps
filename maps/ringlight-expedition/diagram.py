from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import json,os
R=Path(__file__).resolve().parent
g=json.loads((R/'source.json').read_text())
lut={m['id']:np.array(m['rgba'][:3]) for m in json.loads(Path(os.environ['MATERIAL_CATALOGUE']).read_text())['native']['materials'] if m['valid']}
w,h=g['extent']
p=np.full((h,w,3),(30,39,59),dtype=float)
for n,alpha in [('background',.82),('effects',.76),('scripted',.94),('play',1.0)]:
 for x,y,X,Y,m in g['planes'][n]:
  p[y:y+Y,x:x+X]=p[y:y+Y,x:x+X]*(1-alpha)+lut[m]*alpha
im=Image.fromarray(p.astype(np.uint8)); d=ImageDraw.Draw(im)
font=lambda a:ImageFont.truetype('DejaVuSans-Bold.ttf',a)
def note(x,y,t,c,sz=17):
 b=d.textbbox((x,y),t,font=font(sz));d.rounded_rectangle((b[0]-6,b[1]-3,b[2]+6,b[3]+4),radius=3,fill='#152932',outline='#4b5965')
 d.text((x,y),t,fill=c,font=font(sz))
for f,col in [('evidence/overflight.json','#ffbc67'),('evidence/reopen.json','#a9fff0')]:
 a=json.loads((R/f).read_text())
 assert a['completed'] and not a['failures']
 pts=[tuple(q['xy']) for q in a['flight']['trace']]
 if 'overflight' in f: pts=[p for p in pts if 854 < p[0] <1375]
 d.line(pts,fill='#12323a',width=8);d.line(pts,fill=col,width=4)
for s,x,y in [('Nacre Launch',52,256),('Sailhead',237,190),('Glassrain',497,252),('Halfway dock',760,259),('Fossil Gate',972,277),('Blackglass',1280,251),('Aurora Saddle',1515,189),('Haven',1891,250)]:
 note(x,y,s,'#f4ecdf')
note(33,25,'Ringlight Expedition / observed Arcadelander paths','#a9fff0',28)
note(35,65,'Cyan: grain-side expedition  •  amber: roof bypass  •  material diagram, not game capture','#f4ecdf',17)
im.save(R/'route-overlay.png',optimize=True)
