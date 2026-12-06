from PIL import Image, ImageOps, ImageFont, ImageDraw
from pathlib import Path
C=Path(__file__).resolve().parent; R=C.parent
bg='#111c2d'; fg='#f1f8fb'; accent='#86e4ed'
font=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',z)
dest=Image.new('RGB',(1560,1420),bg); g=ImageDraw.Draw(dest)
def text(x,y,t,z=18,color=fg):g.text((x,y),t,font=font(z),fill=color)
def put(path,x,y,w,h=None,crop=None):
 im=Image.open(path).convert('RGB')
 if crop:im=im.crop(crop)
 if h: im=ImageOps.contain(im,(w,h),Image.Resampling.LANCZOS)
 else: im=im.resize((w,round(im.height*w/im.width)),Image.Resampling.LANCZOS)
 dest.paste(im,(x,y))
text(24,20,'RINGLIGHT EXPEDITION',34)
text(24,68,'8 donor artworks, 1 continuous montage, 2 ways to repair the joins',20,accent)
text(24,108,'01  HAND-BUILT PHOTO COLLAGE',18)
put(C/'hand-collage.png',24,138,1512)
for x in [713,1764]:
 g.line([(24+x*1512/3000,139),(24+x*1512/3000,363)],fill='#ffe296',width=3)
text(24,386,'02  WHOLE-COAST IMAGEGEN PASS / ONE HORIZON AND PALETTE',18)
I=Image.open(C/'imagegen-whole.png')
put(C/'imagegen-whole.png',24,417,1512,366,(0,0,I.width,round(I.height*.758)))
text(24,802,'03  LOCAL SEAMS / TERRAIN THAT DOES THE TRANSITION WORK',18)
for i,(slug,label) in enumerate([('reef-to-crystal','Sail meadow to Crystal Rain'),('fossil-to-basalt','Fossil vault to Blackglass')]):
 x=24+756*i
 text(x,840,label,23,accent)
 for j,f in enumerate([f'seam-{slug}.png',f'imagegen-{slug}.png']):
  xx=x+370*j
  text(xx,882,['INPUT CROP','LOCAL REPAIR'][j],15)
  put(C/f,xx,908,354,340)
text(24,1270,'Left: daylight limestone fractures into running water. Right: the vault changes from silica bands to heat-darkened rock.',18)
text(24,1310,'Whole pass for the shared horizon. Crop passes for individual joints. Reference art only, not the playable canvas.',18,accent)
dest.crop((0,0,1560,1360)).save(R/'ringlight-collage-comparison.jpg',quality=94,subsampling=0)
