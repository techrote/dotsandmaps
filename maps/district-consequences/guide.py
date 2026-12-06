from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import re,json,numpy as np
root=Path(__file__).resolve().parent
cases=['false-alarm','executive-laundry','performance-review','board-meeting']
scores=[
 ('A/C 01','PULL QUENCH','A cold reservoir meets a hot cup.','The steam escapes; the stone stays.'),
 ('A/C 02','SPILL DYE','Acid chews a tiny wooden seam.',"The powder hopper launders the floor."),
 ('A/C 03','SEND MEMO','One spark reaches the inbox conveyor.',"The reply-all is fire and smoke."),
 ('A/C 04','TOPPLE FIRST BARREL','One shove starts a chain of contacts.',"The directors meet lower management.")]
S=1536,1270
page=Image.new('RGB',S,(8,14,18));d=ImageDraw.Draw(page)
F='/usr/share/fonts/truetype/dejavu/'
def font(s,mono=False,bold=False):
 return ImageFont.truetype(F+('DejaVuSansMono' if mono else 'DejaVuSans')+('-Bold' if bold else '')+'.ttf', s)
def txt(x,y,t,n,c='#cfdbdd',mono=False,bold=False):
 d.text((x,y),t,fill=c,font=font(n,mono,bold),anchor='lt')
engine=root.parent/'strata-techn0006/engine/godot/scripts/material_appearance_lut.gd'
colors=np.zeros((256,3),dtype='uint8')
for rgba,num in re.findall(r'0x([\dA-Fa-f]{8}), # (\d+)',engine.read_text()):
 colors[int(num)]=[int(rgba[i:i+2],16) for i in (0,2,4)]
colors[0]=[15,25,31];colors[1]=[53,60,68];colors[26]=[155,99,45]
d.rectangle((46,40,1490,45),fill='#53d2bc')
txt(52,62,'FIELD GUIDE  /  STRATA 004                                      FOUR 2048² TEST DISTRICTS',20,'#6caaa2',True)
txt(47,104,'Department of Consequences',52,'#f1f4ee',False,True)
txt(51,171,'DISTRICT ARCOLOGY     /     ONE NUDGE. THE ENGINE DOES THE REST.',20,'#b8cacc',True)
for i,k in enumerate(cases):
 q=json.loads((root/'sectors'/f'district-{k}.json').read_text()); x=46+(i%2)*731;y=218+(i//2)*487
 c=['#6fe6cf','#ff8fbc','#ffc46a','#91d9ef'][i]
 d.rounded_rectangle((x,y,x+713,y+465),radius=15,fill='#101b21',outline='#30474f',width=2)
 txt(x+20,y+18,scores[i][0],19,c,True,True)
 txt(x+110,y+17,q['title'],27,'#f0f5f3',False,True)
 a=np.zeros((2048,2048),dtype=np.uint8)
 for u,v,w,h,m in q['planes']['play']:a[v:v+h,u:u+w]=m
 ico=Image.fromarray(colors[a]).resize((126,126),Image.Resampling.BOX)
 page.paste(ico,(x+565,y+63));d.rectangle((x+565,y+63,x+690,y+188),outline='#5d747d')
 vx,vy,w,h=q['view']
 tx,ty=q['trigger']
 d.ellipse((x+565+int(tx/2048*126)-4,y+63+int(ty/2048*126)-4,x+565+int(tx/2048*126)+4,y+63+int(ty/2048*126)+4),outline=c,width=2)
 # Uniform detail crop of the installed exhibit, with schematic colors.
 l,t,r,b=vx+22,vy+16,vx+600,vy+455
 roi=Image.fromarray(colors[a[max(0,t):b,l:r]])
 roi.thumbnail((516,269),Image.Resampling.NEAREST)
 factor=min(516/(r-l),269/(b-t))
 roi=Image.fromarray(colors[a[t:b,l:r]]).resize((round((r-l)*factor),round((b-t)*factor)),Image.Resampling.NEAREST)
 ox=x+25+(516-roi.width)//2; oy=y+65+(269-roi.height)//2
 d.rectangle((x+20,y+62,x+543,y+337),fill='#0b1318')
 page.paste(roi,(ox,oy))
 for px,py in q.get('barrels',[]):
  u=ox+(px-l)*factor;v=oy+(py-t)*factor
  d.rectangle((u-4,v-7,u+4,v+7),fill='#e5b486',outline='#716252')
 u=ox+(tx-l)*factor;v=oy+(ty-t)*factor
 d.ellipse((u-9,v-9,u+9,v+9),outline=c,width=2)
 d.line((u+8,v-8,u+27,v-28,u+60,v-28),fill=c,width=2)
 txt(x+25,y+353,scores[i][1],20,c,True,True)
 txt(x+25,y+390,scores[i][2],21)
 txt(x+25,y+420,scores[i][3],21)
txt(55,1219,'MATERIAL PLAN, NOT A GAME SCREENSHOT. CIRCLES MARK THE SINGLE TRIGGER.',18,'#7396a1',True)
page.save(root/'release/District-Arcology-Field-Guide.jpg',quality=92,subsampling=0,optimize=True)
