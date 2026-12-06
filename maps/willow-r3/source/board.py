from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
R=Path(__file__).resolve().parent;E=R/'evidence/willow-r3-backwater';S=R/'evidence/willow-r3-material-swatches'
D=R/'release'
fg='#e7ebe0';acc='#9cc5aa'
def font(n):return ImageFont.truetype('DejaVuSans.ttf',n)
out=Image.new('RGB',(1600,1080),'#131b24');dr=ImageDraw.Draw(out)
def title(x,y,s,z=24,c=fg):dr.text((x,y),s,font=font(z),fill=c)
def view(p,rect,w):
 im=Image.open(p).convert('RGB').crop(rect);return im.resize((w,round(im.height*w/im.width)),Image.Resampling.LANCZOS)
title(27,20,'WILLOW COUNTRY / THE BACKWATER',37)
title(27,69,'Original native terrain • six mature, pendulous willow forms • one real banked pool',19,acc)
for i,(a,b) in enumerate([('willow-crowns','Willow groves'),('quiet-backwater','Banked backwater')]):
 y=118+i*398
 for j,t in enumerate(['before','after']):
  x=26+j*785
  title(x,y,b+(' / first frame' if j==0 else ' / after 256 ticks'),22)
  p=view(E/f'{a}-{t}.png',(94,141,1387,816),758)
  # Maintain aspect; the native view is simply trimmed of UI.
  p.thumbnail((758,335),Image.Resampling.LANCZOS)
  out.paste(p,(x,y+33))
title(28,941,'Observed in the pinned Workbench: the pool crest shifted one cell, no water escaped its banks,',20,acc)
title(28,975,'and no wood occupied the wet channels. No rear layer is needed for these views.',20,acc)
out.crop((0,0,1600,1030)).save(D/'willow-country-native-study.jpg',quality=95,subsampling=0)
raw=Image.open(S/'native-material-swatches.png').convert('RGB')
im=raw.crop((388,404,1086,748));im=im.resize((902,445),Image.Resampling.LANCZOS)
a=Image.new('RGB',(936,550),'#131b24');d=ImageDraw.Draw(a)
d.text((17,15),'Actual Workbench materials / Slate courses excluded',font=font(26),fill=fg)
a.paste(im,(17,50))
labels=['Slate 49','Raw clay 103','Packed earth 56','Basalt 100','Obsidian 101','Rammed earth 109','Plant 11','Oak 83']
for i,label in enumerate(labels):
 d.text((24+i%4*225,220 if i<4 else 509),label,font=font(18),fill=acc)
a.save(D/'native-material-comparison.jpg',quality=94,subsampling=0)
