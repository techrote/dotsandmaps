from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, json,hashlib
R=Path(__file__).parent
# Visual coordinates measured on 344px-wide proxies; crops retain native source pixels.
strips=[
# id, crop xyxy (344px proxies), world box, seam mask polygon in local placement fractions
('shore-0011',(0,0,344,173),(0,0,432,450),[(0,0),(1,0),(.95,.24),(.92,.57),(1,.84),(1,1),(0,1)]),
('biome-0039',(16,33,344,195),(355,47,790,450),[(.03,0),(1,0),(1,1),(0,1),(.12,.66),(0,.44)]),
('strat-0039a',(82,0,334,195),(713,0,1155,450),[(.41,0),(1,0),(1,1),(0,1),(.12,.72),(.28,.38)]),
('biome-0007',(16,0,344,195),(1077,0,1515,450),[(.11,0),(1,0),(1,1),(0,1),(.19,.70),(.10,.47)]),
('techn-0012',(171,0,344,123),(1425,27,1850,450),[(.20,0),(1,0),(1,1),(0,1),(.16,.83),(.16,.58)]),
('strat-0090',(42,0,344,195),(1764,0,2265,450),[(.09,0),(1,0),(1,1),(0,1),(.13,.67),(.23,.40)]),
('strat-0003',(63,0,294,195),(2160,0,2597,450),[(.22,0),(1,0),(1,1),(0,1),(.08,.77),(.17,.37)]),
('techn-0013',(24,0,344,195),(2485,0,3000,450),[(.30,0),(1,0),(1,1),(0,1),(.07,.75),(.19,.44)]),
# Nacre arch in front of prairie: harder silhouette under one shared sky.
('shore-0011',(130,57,238,172),(331,233,531,450),[(0,.70),(.09,.45),(.22,.33),(.39,.30),(.57,.44),(.72,.46),(.79,.59),(1,.78),(1,1),(0,1)]),
# Shallow blue forest lip crossfades beneath the first fossil vault, keeping shared ground.
('biome-0007',(220,99,344,195),(1440,239,1635,450),[(0,.11),(.20,.12),(.42,.29),(.56,.43),(.73,.74),(1,.82),(1,1),(0,1)])
]
im=Image.new('RGB',(3000,450),'#211c32')
for k,c,b,poly in strips:
 s=Image.open(R/'refs'/f'{k}.png').convert('RGB'); w,h=s.size
 w0,h0=b[2]-b[0],b[3]-b[1]
 a=s.resize((w0,h0),Image.Resampling.LANCZOS,box=tuple(min(v*w/344,[w,h][i%2]) for i,v in enumerate(c)))
 m=Image.new('L',a.size);ImageDraw.Draw(m).polygon([(round(x*(w0-1)),round(y*(h0-1))) for x,y in poly],fill=255)
 arr=np.asarray(m.filter(ImageFilter.GaussianBlur(13))).copy()
 # Fade non-wall edges to avoid rectangular crop boundaries.
 xx=np.arange(w0)
 left=np.clip(xx/25,0,1) if b[0] else np.ones(w0)
 right=np.clip((w0-1-xx)/20,0,1) if b[2]<3000 else np.ones(w0)
 arr=(arr*left[None,:]*right[None,:]).astype('uint8')
 im.paste(a,b[:2],Image.fromarray(arr))
im.save(R/'hand-collage.png')
im.resize((1500,225),Image.Resampling.LANCZOS).save(R/'collage-preview.jpg')
for name,box in [('reef-to-crystal',(535,0,1055,450)),('fossil-to-basalt',(1530,0,2070,450))]:
 im.crop(box).save(R/f'seam-{name}.png')
(R/'collage-placements.json').write_text(json.dumps({'inputs':strips,'source_coords':'344px-wide donor proxies','output':[3000,450],'sha256':hashlib.sha256((R/'hand-collage.png').read_bytes()).hexdigest(),'seam_windows':{'reef-to-crystal':[535,0,1055,450],'fossil-to-basalt':[1530,0,2070,450]}},indent=2))
