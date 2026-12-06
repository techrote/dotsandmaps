from pathlib import Path
import json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent
m=json.loads((R/'sectors/square-mine-2048-greybox.json').read_text())
x=Image.new('RGB',(2048,2048),(13,21,32));d=ImageDraw.Draw(x)
lut={103:(54,63,71),100:(67,82,93),106:(241,214,151),118:(243,173,77),98:(114,139,147),3:(29,105,157)}
for a,b,w,h,k in m['planes']['play']:d.rectangle((a,b,a+w-1,b+h-1),fill=lut.get(k,(111,121,135)))
pal={'wet':'#7de4db','dry':'#f2b675','shortcut':'#d39bfa'}
idx={'wet':[2,9],'dry':[2,9],'shortcut':[3,7]}
d.line([(r[1],r[2]) for r in m['routes']['wet'][:2]],fill='#edf3e7',width=12)
d.line([(r[1],r[2]) for r in m['routes']['wet'][9:]],fill='#edf3e7',width=12)
for k,(j,h) in idx.items():
 p=[(r[1],r[2]) for r in m['routes'][k][j-1:h+1]]
 d.line(p,fill='#111c2a',width=17)
 d.line(p,fill=pal[k],width=10)
 for xx,yy in p[1:]:
  d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=pal[k],outline='#101624',width=3)
x=x.resize((926,926),Image.Resampling.LANCZOS)
im=Image.new('RGB',(1400,1090),'#111923');dd=ImageDraw.Draw(im)
def f(n):return ImageFont.truetype('DejaVuSans.ttf',n)
def label(x,y,s,sz=24,c='#edf3e7'):dd.text((x,y),s,font=f(sz),fill=c)
label(31,23,'SILTGATE / FLOODED MINE & TEMPLE',41)
label(34,85,'2,048 × 2,048 cells · one native greybox save · route diagram, not a screenshot',20,'#a8b8c1')
im.paste(x,(31,124))
for xx,yy,t in [(439,215,'ARRIVAL'),(462,488,'UPPER FORK'),(690,1223,'FLOODED GALLERY'),
                  (1612,873,'VENTILATION SHAFT'),(1670,1636,'SANCTUARY')]:
 a=31+round(xx*926/2048);b=124+round(yy*926/2048)
 box=dd.textbbox((a,b),t,font=f(15));dd.rounded_rectangle((box[0]-4,box[1]-2,box[2]+4,box[3]+3),4,fill='#172330');label(a,b,t,15)
g=[('wet','Wet route',['Descend the mine shaft.','Skim above the pool and','climb over the far sill.']),
 ('dry','Dry bypass',['Take the upper crosscut.','Descend the ventilation shaft','and rejoin above the temple.']),
 ('shortcut','Sealed shortcut',['Find the pale repair at','x 954, y 704. Open with','Workbench Eraser, then drop.'])]
for i,(k,t,ss) in enumerate(g):
 y=181+i*209;label(992,y,t,28,pal[k]);dd.line([(994,y+45),(1341,y+45)],fill=pal[k],width=4)
 for j,s in enumerate(ss):label(995,y+66+30*j,s,20)
label(995,843,'White: shared arrival / finale',19)
label(995,897,'Blue fill: actual native Water.',18,'#95b8d1')
label(995,931,'Thin pale band: sealed repair.',17,'#a8b8c1')
label(995,957,'Rooms are blockout geometry.',17,'#a8b8c1')
im.save(R/'release/siltgate-route-guide.jpg',quality=95,subsampling=0)
