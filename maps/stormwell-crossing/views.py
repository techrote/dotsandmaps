from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent
spec=json.loads((R/'sectors/stormwell-crossing.json').read_text())
report=json.loads((R/'evidence/capture.json').read_text())
assert not report['failures']
def shot(k):
 x,y,w,h=report['framebuffers'][k]['crop']
 return Image.open(R/f'evidence/{k}.png').convert('RGB').crop((x,y,x+w,y+h))
def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def guide_base(w,h,k,title):
 img=Image.new('RGB',(w,h),'#0e171d'); d=ImageDraw.Draw(img)
 d.rectangle((32,28,w-32,31),fill='#79dacc')
 d.text((32,54),title,fill='#e8eeed',font=font(42,True))
 d.text((35,109),k,fill='#91abae',font=font(18))
 return img,d
page,d=guide_base(1630,1090,'NATIVE WORKBENCH CAPTURES  /  GEN-007  /  PLAY-ONLY COMFORT','Stormwell Crossing')
whole=shot('district').resize((815,815),Image.Resampling.LANCZOS)
page.paste(whole,(32,147))
d.text((35,981),'Complete 1024 × 1024 map',fill='#d4e0e0',font=font(22,True))
for i,(k,label) in enumerate([('stormwell','The suspended condenser'),('lower-cistern','The cistern under the broken span'),('gardens','The reclaimed eastern climb')]):
 im=shot(k)
 box_w=713;box_h=255;im.thumbnail((box_w,box_h),Image.Resampling.LANCZOS)
 x=885;y=147+i*291
 d.rectangle((x,y,x+box_w,y+box_h),fill='#080e14')
 page.paste(im,(x+(box_w-im.width)//2,y+(box_h-im.height)//2))
 d.text((x,y+259),label,fill='#c5d6d5',font=font(19))
page.save(R/'release/Native Workbench Views.jpg',quality=92,optimize=True,subsampling=0)
page,d=guide_base(1100,1268,'EXTERNAL ROUTE CARD  /  NOT PART OF THE MAP','Stormwell Crossing')
image=shot('district').resize((1024,1024),Image.Resampling.LANCZOS)
page.paste(image,(38,150))
for name,col in [('descent','#5ce6d4'),('high','#ffc673')]:
 route=[(x+38,y+150) for x,y in spec['routes'][name]]
 d.line(route,fill='#070e14',width=8,joint='curve')
 d.line(route,fill=col,width=3,joint='curve')
 start,end=route[0],route[-1]
 for x,y in [start,end]:d.ellipse((x-8,y-8,x+8,y+8),fill=col,outline='#061018',width=2)
d.line([(43,1210),(94,1210)],fill='#5ce6d4',width=4)
d.text((108,1198),'Cistern descent and east climb',fill='#dce6e3',font=font(21))
d.line([(577,1210),(628,1210)],fill='#ffc673',width=4)
d.text((642,1198),'High crossing',fill='#dce6e3',font=font(21))
page.save(R/'release/External Route Card.jpg',quality=92,optimize=True,subsampling=0)
