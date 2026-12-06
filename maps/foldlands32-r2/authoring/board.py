from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,json
R=Path(__file__).resolve().parent; D=R/'release'; F=D/'evidence'; F.mkdir(exist_ok=True)
font=lambda t:ImageFont.truetype('DejaVuSans.ttf',t)
manifest=json.loads((R/'ship/manifest.json').read_text())
pictures=[];facts=[]
for i in [0,3,10,12,15]:
 s=manifest['sectors'][i]; k=s['label']
 root=R/'final' if (R/'ship/sectors'/f'{k}.json').read_bytes()==(R/'final/sectors'/f'{k}.json').read_bytes() else R/'ship'
 e=root/'evidence'/k
 logo=None
 for t in ['capture-flow','capture-detail','capture']:
  f=e/f'{t}.json'
  if f.exists():
   q=json.loads(f.read_text())
   if q.get('completed') and not q['failures']:logo=q
 if logo is None:continue
 f=e/'comfort-default.png'
 crop=(77,149,1401,826)
 a=Image.open(f).convert('RGB').crop(crop)
 if (e/'after-125-ticks.png').exists():
  b=Image.open(e/'after-125-ticks.png').convert('RGB').crop(crop)
  u=np.asarray(a,dtype='int16');v=np.asarray(b,dtype='int16')
  delta=np.max(np.abs(u-v),axis=-1)>12
  facts.append({'sector':k,'world_crop_xyxy':crop,'pixels_over_12_rgb_levels':int(delta.sum()),'sample_pixels':int(delta.size),'scope':'after 125 or more native ticks, same free-camera viewport; changes may include shader and particle positions'})
 pictures.append((a,s['title']+' / Comfort default'))
 if i in [0,10] and (e/'after-125-ticks.png').exists():pictures.append((b,s['title']+' / after 125 native ticks'))
if not pictures:raise RuntimeError('no exact current graphical witnesses')
cols=2;w=1632;head=99;step=400
canvas=Image.new('RGB',(w,head+step*((len(pictures)+1)//2)+28),(15,22,32)); draw=ImageDraw.Draw(canvas)
draw.text((24,16),'FOLDLANDS R2 / LIVING TERRAIN',font=font(35),fill='#e7f3eb')
draw.text((26,61),'In-engine frames. Comfort keeps rear layers off; foreground materials are native Play cells.',font=font(17),fill='#b6d9d2')
for i,(img,name) in enumerate(pictures):
 x=23+(i%2)*803;y=head+i//2*step
 draw.text((x,y),name,font=font(19),fill='#d7e7e7')
 img.thumbnail((784,360),Image.Resampling.LANCZOS);canvas.paste(img,(x,y+28))
canvas.save(D/'foldlands-r2-native-before-after.jpg',quality=94,subsampling=0)
(F/'frame-motion-comparison.json').write_text(json.dumps(facts,indent=2)+'\n')
print(len(pictures),facts)
