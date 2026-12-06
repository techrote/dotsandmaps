#!/usr/bin/env python3
"""Native raster authoring for Nacre Breakwater: every output element is a material cell."""
import argparse,json,math,random
from pathlib import Path
from hashlib import sha256
from PIL import Image,ImageDraw,ImageFont
import numpy as np
R=Path(__file__).resolve().parent
W,H=2048,512
B,F,S,P='background','effects','scripted','play'
ids=(B,F,S,P)
p={n:Image.new('L',(W,H)) for n in ids};d={n:ImageDraw.Draw(i) for n,i in p.items()}
A=argparse.ArgumentParser();A.add_argument('--blockout',action='store_true');args=A.parse_args()
def point(q):return tuple(round(x) for x in q)
def poly(n,pts,m):d[n].polygon([point(q) for q in pts],fill=m)
def line(n,pts,m,w=1):d[n].line([point(q) for q in pts],fill=m,width=w,joint='curve')
def ellipse(n,x,y,X,Y,m):d[n].ellipse(tuple(round(q) for q in (x,y,X,Y)),fill=m)
def box(n,x,y,X,Y,m):
 x,y,X,Y=tuple(round(q) for q in (x,y,X,Y))
 if X>x and Y>y:d[n].rectangle((x,y,X-1,Y-1),fill=m)
def bez(a,b,c,steps=32):
 return [(a[0]*(1-t)**2+2*b[0]*t*(1-t)+c[0]*t*t,a[1]*(1-t)**2+2*b[1]*t*(1-t)+c[1]*t*t)
         for t in np.linspace(0,1,steps)]
r=random.Random(23569)
# Physical material IDs from pinned native catalogue:
NACRE,CHALK,BASALT,WET,PLASTER=38,99,100,61,44
RUST,STONE,AL,CLAY,COPPER,BRONZE=65,40,114,103,53,52
GLASS,DARK,QUARTZ,ICE,FROST,WOOD=71,72,122,9,121,81
CARBON,HEAT,OBS,TAR=130,131,101,95
C_MIN,AMBER,CYAN,LED,GOLD=109,79,77,80,118
WATER,SAND=3,2
# One unbroken regional profile; no enclosing dividers.
floor=[(0,412),(48,395),(146,395),(200,423),(270,420),(347,382),(424,375),(450,409),(480,465),(648,465),(690,431),(747,411),(783,400),(879,400),(915,426),(981,435),(1076,430),(1126,418),(1179,409),(1214,438),(1252,476),(1429,476),(1476,453),(1514,431),(1553,390),(1612,344),(1660,336),(1715,374),(1793,404),(1835,376),(2010,376),(2047,407)]
def fa(x):return float(np.interp(x,[q[0] for q in floor],[q[1] for q in floor]))
poly(P,floor+[(2047,511),(0,511)],BASALT)
for (a,b),m in zip(zip([0,190,445,699,941,1198,1485,1779],[190,445,699,941,1198,1485,1779,2047]),[NACRE,CLAY,QUARTZ,WET,NACRE,OBS,C_MIN,STONE]):
 line(P,[(x,fa(x)) for x in range(a,b+1,4)]+[(b,fa(b))],m,5)
for h,m in [(12,STONE),(21,WET),(33,130)]:
 line(P,[(x,fa(x)+h+2*math.sin(x/31)) for x in range(0,W,4)],m,2)
for x,w,y in [(58,85,395),(791,82,400),(1902,100,376)]:
 box(P,x,y,x+w,y+5,AL)
 for i in range(x+2,x+w-4,12):box(P,i,y,i+5,y+2,CYAN)
def dam(x,y,b,m): box(P,x,y,x+7,b,m)
dam(480,383,466,QUARTZ);dam(649,383,471,QUARTZ)
box(P,524,380,605,414,WATER);box(P,488,420,547,437,WATER)
dam(1250,410,480,OBS);dam(1426,405,481,OBS)
poly(P,[(1276,415),(1330,390),(1397,407),(1414,430),(1280,434)],SAND)
# A true low aperture under the fossil, open above the roof for an optional overflight.
roof=list(zip([935,970,1008,1080,1125,1152,1176,1187,1151,1118,1074,1010,970,939],
              [281,251,220,228,224,233,260,285,280,261,266,254,283,299]))
poly(P,roof,NACRE); line(P,roof[7:],CHALK,3)
for x,y in [(945,320),(1168,318),(1550,330)]:
 box(S,x-4,y-5,x+4,y+5,WET); box(S,x-2,y-2,x+2,y+2,CYAN)
spawn=[101,371]
ascent=[['Clear Nacre Launch',106,308],['Sailhead ridge',317,244],['Glassrain ravine',554,311],
 ['Grove approach',787,332],['Lantern Grove landing',828,404],
 ['Lift from grove',841,322],['West fossil mouth',942,342],['Under the ribs',1053,329],
 ['East fossil mouth',1192,314],['Blackglass low reach',1381,320],['Fault rise',1510,279],
 ['Aurora saddle',1655,238],['Haven approach',1818,306],['Ringlight landing',1950,380]]
descent=[]
cont=[{'id':1,'model':'arcadelander','position':spawn,'usable':'water_capsule','role':'human exploration flyer'}]
if args.blockout: box(B,0,0,W,H,DARK)
else:
 box(B,0,0,W,H,120)
 ellipse(B,1517,-119,1960,260,FROST);ellipse(B,1580,-114,1978,231,35)
 for oy,m in [(0,121),(7,120),(18,121),(22,124)]:
  line(B,[(x,135+oy+(1650-x)*.17) for x in range(1352,2048,6)],m,2)
 for j in range(25):
  x=j*86-48; y=352+r.randrange(-59,12)
  points=[(x,y+73),(x+17,y+34),(x+42,y),(x+73,y-11),(x+99,y+25),(x+138,y+47),(x+183,y+67)]
  poly(B,points+[(x+183,481),(x,481)],72 if j%3 else 71)
  if j%3==0:line(B,points,120,2)
 # Final art pass: cloud bands pull toward the shared horizon, then the
 # natural roof thickens into woodland and basalt before breaking at the fault.
 for cx,lvl,w,h,mat in [(-20,123,390,40,121),(15,153,282,33,122),(99,200,382,51,71),
                        (464,110,354,61,72),(790,85,471,59,71),(1357,123,293,66,72),
                        (1650,160,295,53,71),(1787,214,284,36,121)]:
  cloud=[(cx,lvl+h*.58),(cx+w*.07,lvl+h*.39),(cx+w*.17,lvl+h*.51),(cx+w*.35,lvl+h*.11),(cx+w*.45,lvl),(cx+w*.59,lvl+h*.18),(cx+w*.76,lvl+h*.24),(cx+w*.87,lvl+h*.49),(cx+w,lvl+h*.73)]
  poly(B,cloud+[(cx+w*.82,lvl+h*.93),(cx+w*.64,lvl+h*.81),(cx+w*.48,lvl+h),(cx+w*.21,lvl+h*.84)],mat)
 # The section is continuous, visibly weathered, but never becomes collision.
 ceiling=[(417,239),(448,192),(464,156),(501,139),(549,141),(574,123),(603,129),(626,159),(664,135),(711,129),
          (747,153),(776,118),(820,132),(869,114),(904,128),(927,161),(956,146),(1007,184),(1037,162),
          (1078,155),(1122,156),(1142,169),(1186,144),(1230,132),(1252,101),(1290,103),(1326,104),
          (1360,131),(1388,116),(1431,145),(1458,175),(1498,184),(1528,211)]
 crown=[(x,y-15-27*math.sin(i*.52)**2) for i,(x,y) in enumerate(ceiling)]
 poly(B,crown+list(reversed(ceiling)),72); line(B,ceiling,105,2)
 for i,(x,y) in enumerate(ceiling):
  if i%3==0:
   poly(B,[(x-6,y-5),(x+14,y-10),(x+22,y-1),(x+12,y+20+(i%4)*5),(x+5,y+8)],72)
  if i in (3,7,9,13,16,21,28,32):
   line(F,[(x,y),(x-3,y+13),(x+3,y+25)],121 if i<20 else 65,1)
 # Seam result: one weathered sediment spine through the biomes, with falls cutting it instead of interrupting the bed.
 for y,m in [(351,72),(366,120),(379,71),(393,120)]:
  line(B,[(x,y+10*math.sin(x/113)+6*math.cos(x/41)) for x in range(0,W,4)],m,2)
 # Nacre silhouette with negative-space lungs.
 shell=[(-6,387),(12,338),(84,317),(122,270),(174,288),(194,327),(237,348),(264,413),(0,438)]
 poly(S,shell,NACRE);line(S,shell[:-1],PLASTER,4)
 for j in range(30):
  x=r.randrange(10,235); y=r.randrange(310,413)
  if p[S].getpixel((x,y))==NACRE:
   a=r.randrange(4,17); b=r.randrange(4,13)
   ellipse(S,x-a,y-b,x+a,y+b,CHALK);ellipse(S,x-a+2,y-b+2,x+a-1,y+b-1,0)
 # Sail meadow fan: translucency is native glass, ribs are copper.
 for x,y,w,h in [(237,409,112,86),(294,388,111,116),(373,374,105,135)]:
  u=bez((x,y),(x+w*.32,y-h),(x+w,y-h),36)
  v=bez((x+w,y-h),(x+w*.73,y+4),(x,y),36)
  poly(S,u+v,GLASS);line(S,u,118,2);line(S,v,COPPER,2)
  for j in range(1,7): line(S,bez(u[j*5],(x+w*.58,y-h*.48),v[min(34,38-j*5)],15),BRONZE,1)
 # A fractured limestone overhang fades day into the first aquatic grotto.
 shelves=[(408,353),(445,320),(462,244),(483,195),(530,183),(564,166),(592,203),(566,235),(529,235),(494,281),(474,332)]
 poly(B,shelves+[(450,394)],STONE);line(S,shelves[1:-2],WET,3)
 for x,y,n in [(511,246,48),(574,213,42),(630,275,63)]:
  for j in range(n):
   a=x+r.randrange(-18,24); b=y+r.randrange(0,144)
   line(F,[(a,b),(a+1,b+r.randrange(3,20))],r.choice([77,121,122,71]),r.choice([1,1,2]))
  for j in range(5):
   a=x+r.randrange(-28,34); b=fa(a)-9; h=r.randrange(10,43)
   poly(S,[(a-5,b),(a-1,b-h+5),(a+4,b-h),(a+9,b-8),(a+8,b)],r.choice([77,122,121]))
 # Bioluminescent vegetation, not repeated terrain shelves.
 for x in [687,735,773,874,899,933]:
  y=fa(x)+2; h=r.randrange(67,142)
  q=(x+r.randrange(-22,26),y-h)
  line(S,bez((x,y),(x+17,y-h*.48),q),81,r.randrange(5,10))
  for rx,ry,rr in [(-12,-7,20),(10,3,18),(-17,15,15),(14,19,14)]:
   ellipse(B,q[0]+rx-rr,q[1]+ry-rr*.48,q[0]+rx+rr,q[1]+ry+rr*.48,72)
  for i in range(6):
   tip=(q[0]+r.randrange(-32,37),q[1]+r.randrange(-14,35))
   line(S,[q,tip],81,2)
   ellipse(F,tip[0]-6,tip[1]-3,tip[0]+6,tip[1]+3,r.choice([77,79,121]))
 # Fossil ribs weather into the same mineral seam entering Blackglass.
 for k in range(8):
  x=969+k*24;y=fa(x)-5
  a=bez((x,y),(x+55,175+2*k),(x+88,233+3*k),42)
  line(B,a,STONE,9);line(S,a,99,3);line(S,[(u+2,v+2) for u,v in a],103,2)
 ellipse(S,943,214,1028,254,NACRE);ellipse(S,967,222,985,238,0)
 for i in range(15):
  x=1160+i*19
  ymax=fa(x)-10
  pts=[(x-19,ymax),(x-5,ymax-47-i%4*9),(x+7,ymax-63-i%3*19),(x+27,ymax)]
  if i>=4:poly(B,pts,OBS);line(S,pts[1:],r.choice([130,65,53]),2)
 for dy,m in [(0,53),(4,65),(8,100)]:
  line(S,[(x,fa(x)-36+dy+(x-1180)*.03+7*math.sin(x/44)) for x in range(1165,1480,4)],m,3)
 # Vertical fault becomes distant aurora above a shallow rise, not a physical slot.
 for j,x in enumerate([1559,1581,1618,1636,1664,1714]):
  pts=[(x+24,22),(x-18,141),(x+13,231),(x-20,fa(x)-14)]
  line(B,pts,65,12);line(F,pts,r.choice([79,118,121]),j%4+2)
 # The end is one small beacon-lit refuge, not a maze of platforms.
 for x,y,w,h in [(1813,316,70,58),(1885,308,65,68),(1958,322,61,52)]:
  poly(S,[(x-7,y+7),(x+12,y-11),(x+w-10,y-11),(x+w+7,y+7),(x+w,y+h),(x,y+h)],130)
  box(S,x+6,y+9,x+w-7,y+h-8,72)
  for q in range(x+10,x+w-12,13): 
   box(S,q,y+16,q+8,y+34,53);box(S,q+1,y+18,q+7,y+29,CYAN)
 poly(B,[(1720,431),(1753,365),(1791,328),(1836,349),(1874,326),(1917,350),(1965,305),(2016,318),(2048,345),(2048,460)],72)
 line(S,[(1779,382),(1834,378),(1871,390),(1950,385),(1993,386),(2048,399)],53,2)
 for x in [1830,1990]:
  line(S,[(x,286),(x,321)],AL,2);ellipse(F,x-3,283,x+3,289,79)
 for _ in range(980):
  x=r.randrange(W);y=r.randrange(374,510)
  q=int(p[P].getpixel((x,y)))
  if q in (BASALT,STONE,WET,130):
   box(P,x,y,x+r.randrange(1,6),y+r.randrange(1,3),r.choice([BASALT,STONE,WET,130]))
def rectangles(ar):
 held={};out=[]
 for y,row in enumerate(ar):
  xs=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]);new={}
  for a,b in zip(xs[:-1],xs[1:]):
   m=int(row[a])
   if m:new[(int(a),int(b),m)]=held.get((int(a),int(b),m),y)
  for (a,b,m),t in held.items():
   if (a,b,m) not in new:out.append([a,t,b-a,y-t,m])
  held=new
 for (a,b,m),t in held.items():out.append([a,t,b-a,H-t,m])
 return sorted(out,key=lambda r:(r[1],r[0],r[4]))
data={'format':'epic-coast-native-v1','name':'ringlight-expedition','extent':[W,H],'spawn':spawn,'actor':cont,'ascent':ascent,'return':descent,'planes':{},'materials':{},'present':{'parallax_strength':0.0,'static_rear_clocks':True}}
for n,img in p.items():
 a=np.array(img);rr=rectangles(a)
 assert len(rr)<32768,(n,len(rr))
 data['planes'][n]=rr
 data['materials'][n]={'rectangles':len(rr),'sha256_material_le16':sha256(a.astype('<u2').tobytes()).hexdigest()}
 print(n,len(rr))
(R/('blockout.json' if args.blockout else 'source.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
