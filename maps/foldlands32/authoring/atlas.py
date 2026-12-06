#!/usr/bin/env python3
"""Lossless authored material-code atlas and legible journey sheet."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import os,json,numpy as np
R=Path(__file__).resolve().parent
C=Path(os.environ.get('MATERIAL_CATALOGUE',R/'../strata-techn0006/engine/materials/catalogue/catalogue.json'))
R=Path(os.environ.get("TERRA_DATA",R))
M=json.loads((R/'manifest.json').read_text())
L=np.zeros((256,3),np.float32)
for m in json.loads(C.read_text())['native']['materials']:
 if m['valid']:L[m['id']]=m['rgba'][:3]
FULL=Image.new('RGB',tuple(M['extent'])); T=FULL.copy()
def font(z,bold=False):return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',z)
cl=['#a4dad1','#e5c286','#c5d6e2','#d49f76','#bfabdf','#a2d6dc']
for i,a in enumerate(M['sectors']):
 f=a['label'];s=json.loads((R/'sectors'/f'{f}.json').read_text())
 ar=np.empty((1024,2048,3),np.float32);ar[:]=[15,22,35]
 for k,op in [('background',.86),('effects',.79),('scripted',.95),('play',1)]:
  for x,y,w,h,mid in s['planes'][k]:
   dest=ar[y:y+h,x:x+w];dest[:]=dest*(1-op)+L[mid]*op
 im=Image.fromarray(ar.astype('uint8'));x=a['world_x'][0];FULL.paste(im,(x,0))
 witness=Path(os.environ.get('FOLD_EVIDENCE',R/'evidence'))/f/'reopen.json'
 d=ImageDraw.Draw(im)
 if witness.is_file():
  w=json.loads(witness.read_text())
  trace=[q['xy'] for q in w.get('flight',{}).get('trace',[])]
  if len(trace)>1:d.line([tuple(q) for q in trace],fill='#101c23',width=11);d.line([tuple(q) for q in trace],fill=('#81fae0' if not w.get('failures') else '#f09582'),width=5)
 T.paste(im,(x,0))
O=Path(os.environ.get('FOLD_ATLAS_OUT',R/'release')); O.mkdir(exist_ok=True)
FULL.save(O/'foldlands32-material-atlas.png',optimize=True)
out=Image.new('RGB',(1728,1864),(16,25,35));d=ImageDraw.Draw(out)
d.text((36,25),'THE FOLDLANDS',font=font(40,True),fill='#f3e7d0')
d.text((38,83),'32,768 × 1,024 editable STRATA cells · one freehand natural transect · 16 native saves',font=font(22),fill='#b4c6cd')
out.paste(FULL.resize((1656,52),Image.Resampling.LANCZOS),(36,128))
for i,a in enumerate(M['sectors']):
 xx=36+(i%4)*418; yy=202+i//4*330; sx=a['world_x'][0]
 m=FULL.crop((sx,106,sx+2048,1024)).resize((402,180),Image.Resampling.LANCZOS)
 out.paste(m,(xx,yy+38))
 color=cl[[0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,5][i]]
 d.text((xx,yy),f'{i+1:02}  {a["title"]}',font=font(19,True),fill=color)
 for k in range(2):
  # Wrap the explanations within the thumbnail width.
  words=a['description'].split(); parts=[];cur=''
  for w in words:
   z=(cur+' '+w).strip()
   if d.textlength(z,font=font(15))<392:cur=z
   else:parts.append(cur);cur=w
  parts.append(cur)
  if k<len(parts):d.text((xx,yy+234+k*21),parts[k],font=font(15),fill='#cad4d3')
out=out.crop((0,0,1728,1506))
out.save(O/'foldlands32-overview.jpg',quality=93,subsampling=0)
routes=Image.new('RGB',(1728,1020),(16,25,35));dd=ImageDraw.Draw(routes)
dd.text((32,21),'FOLDLANDS / OBSERVED NATIVE FLIGHT',font=font(31,True),fill='#d6f7ef')
dd.text((32,67),'Material-code diagram. Cyan: passing recorded flight. Coral: partial or otherwise failed receipt.',font=font(17),fill='#b4c6cd')
for i in range(4):
 m=T.crop((8192*i,0,8192*(i+1),1024));routes.paste(m.resize((1664,208),Image.Resampling.LANCZOS),(32,116+216*i))
routes.save(O/'foldlands32-routes.jpg',quality=92,subsampling=0)
