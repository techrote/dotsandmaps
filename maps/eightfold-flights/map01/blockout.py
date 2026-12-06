"""First route study only. Consume the actual GEN material plane; no repeated overlays."""
from pathlib import Path
import json,math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt
D=Path(__file__).resolve().parent
GEN=D/'gen/native.mat8'
N=2048
src=np.frombuffer(GEN.read_bytes(),np.uint8).reshape(N,N)
p=Image.fromarray(src.copy())
d=ImageDraw.Draw(p)
common=[(145,299),(285,297),(452,331),(581,394),(674,496),(799,572)]
down=common+[(873,714),(806,845),(641,978),(535,1103),(543,1254),(661,1369),(831,1455),(1067,1490),(1251,1465),(1373,1354),(1481,1285)]
upper=common+[(959,658),(1106,767),(1232,903),(1316,1020),(1425,1116),(1481,1285)]
return_route=[(1516,1200),(1568,1105),(1640,1012),(1761,938),(1880,925)]
routes={'spillway':down+return_route,'gantry':upper+return_route}
def poly(q,m=0):d.polygon(q,fill=m)
def oval(x,y,w,h,m=0):d.ellipse((x-w,y-h,x+w,y+h),fill=m)
def tube(q,r):
 d.line(q,fill=0,width=2*r+1,joint='curve')
 for x,y in q:oval(x,y,r,r)
# Distinct founding voids where a portion of the repetitive arch fields fell
# away. Cut the curved wash channel, keep the crown and side vaults.
poly([(97,245),(206,208),(416,237),(578,292),(682,382),(728,461),
      (691,554),(600,480),(496,403),(353,381),(157,367),(86,336)])
poly([(642,460),(734,422),(858,460),(945,518),(1007,622),(991,744),
      (901,859),(785,947),(707,1058),(591,1118),(493,1071),(567,964),
      (698,874),(731,789),(734,687),(684,599)])
# Broad low basin with a raised shallow ledge on each approach. The route
# crosses above the future waterline, so it stays flyable after settling.
poly([(449,1217),(586,1205),(693,1264),(759,1349),(873,1406),(1037,1428),
      (1218,1398),(1359,1327),(1453,1300),(1491,1362),(1398,1504),(1277,1585),
      (1112,1638),(903,1638),(735,1552),(600,1420),(505,1357)])
# Carved gantry only threads through suitable bays, leaving the megatruss mass
# perceptible either side of the route.
poly([(1088,738),(1209,812),(1291,903),(1379,1055),(1495,1123),
      (1510,1226),(1428,1179),(1297,1125),(1203,962)])
for key,q in routes.items():tube(q,47 if key=='spillway' else 37)
# Anchor plates at entry and return, inset where the stock spans can carry them.
for x,y,w,m in [(88,365,131,62),(1829,995,155,62)]:
 poly([(x,y),(x+w-12,y),(x+w,y+7),(x+w-17,y+17),(x+12,y+18),(x,y+12)],m)
 d.line([(x+17,y+2),(x+w-25,y+2)],fill=114,width=3)
a=np.asarray(p)
dist=distance_transform_edt(a==0)
report={}
for k,q in routes.items():
 values=[]
 for (x,y),(u,v) in zip(q,q[1:]):
  for t in np.linspace(0,1,math.ceil(math.hypot(u-x,v-y))+1):
   values.append(dist[round(y+t*(v-y)),round(x+t*(u-x))])
 report[k]=round(float(min(values)),2)
 assert report[k]>=33,report
p.save(D/'blockout-mat8.png')
(D/'course-study.json').write_text(json.dumps({'status':'route blockout only; no save or flown proof','extent':[N,N],'spawn':common[0],'routes':routes,'distance_to_occupied_cell_on_centerline':report,'occupied_gen_cells_untouched':int(((src==a)&(src!=0)).sum()),'occupied_gen_cells_before':int((src!=0).sum())},indent=2)+'\n')
print(report)
