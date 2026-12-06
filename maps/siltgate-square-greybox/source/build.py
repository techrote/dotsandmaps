"""2048-square native greybox, not art. Coordinates are native material cells."""
from pathlib import Path
import json,hashlib,sys
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import label,distance_transform_edt
R=Path(__file__).resolve().parent
(R/"sectors").mkdir(exist_ok=True)
W=H=2048
P=Image.new('L',(W,H),103);d=ImageDraw.Draw(P)
Rock=103;MINE=100;TEMPLE=98;PLUG=106;WATER=3;MARK=118
def rect(x,y,X,Y,m):d.rectangle((x,y,X-1,Y-1),fill=m)
def circle(x,y,r,m):d.ellipse((x-r,y-r,x+r,y+r),fill=m)
def artery(points,r):
 d.line(points,fill=0,width=2*r+1,joint='curve')
 for x,y in points:circle(x,y,r,0)
def poly(p,m):d.polygon(p,fill=m)
# Only a short entrance above ground. A deep subsurface baffle keeps
# the pilot in the topo rather than looping around the outside.
poly([(0,0),(2047,0),(2047,186),(1880,181),(1700,164),(1535,174),(1370,150),
      (1205,186),(1025,175),(850,151),(671,175),(542,181),(365,158),(190,174),(0,166)],0)
# Arrival descent. Heavy walls frame the upper fork.
artery([(409,145),(409,273),(433,462),(433,643),(460,821),(560,1087)],104)
artery([(433,492),(652,508),(885,538),(1135,530),(1390,510),(1510,589)],93)
# Dry bypass snakes through a raised access tunnel.
artery([(1510,580),(1549,739),(1662,950),(1545,1130),(1402,1331),(1398,1451)],107)
# Wet route: the trough is lower than its western approach and eastern sill.
artery([(560,1087),(625,1145),(792,1152),(972,1116),(1081,1098)],108)
poly([(545,1170),(602,1150),(698,1164),(823,1153),(919,1134),(1024,1142),
      (1071,1182),(1046,1243),(1015,1375),(964,1436),(730,1436),(617,1374),(575,1290)],0)
artery([(1081,1098),(1190,1141),(1255,1251),(1369,1374),(1398,1451)],88)
# Shortcut joins the east side of the wet route. One unmistakable pale membrane.
artery([(934,536),(954,641),(954,777),(979,944),(1107,1065)],91)
rect(849,695,1058,714,PLUG)
# Temple compression, reveal and sanctuary. Deliberately build one big landing
# room rather than an array of repeated vaults.
artery([(1398,1451),(1330,1573),(1494,1674),(1721,1704),(1857,1680)],102)
poly([(1440,1625),(1483,1575),(1560,1530),(1702,1515),(1851,1552),(1936,1638),
      (1940,1780),(1854,1837),(1661,1846),(1525,1806),(1440,1745)],0)
# Coarse lower-bank silhouettes, diagonal bollards in dry out-of-route pockets.
for x,y,h in [(1487,1755,35),(1577,1804,32),(1735,1837,54),(1843,1832,24)]:
 poly([(x-30,y+32),(x-17,y+6),(x-9,y-h),(x+8,y-h),(x+17,y+5),(x+25,y+34)],TEMPLE)
# Small non-blocking palette marks: pair at the silt plug and the sanctuary altar.
for x,y,X,Y in [(845,672,869,698),(1041,673,1064,698),(882,696,896,714),(1012,696,1026,714),
                (392,148,424,160),(1595,1816,1634,1824),(1740,1791,1760,1798)]:
 # Mark the existing solid, avoiding a floating object in the drive.
 for u in range(x,X):
  for v in range(y,Y):
   if P.getpixel((u,v))!=0:P.putpixel((u,v),MARK)
# Liquid height follows the lowest saddle. Fill exactly one basin at a flat native head.
a=np.array(P)
region=(a==0)&(np.indices(a.shape)[0]>=1298)
components,_=label(region)
sel=components[1368,801];assert sel!=0
water=components==sel
ys,xs=np.where(water)
assert 12000<len(xs)<65000 and min(xs)>530 and max(xs)<1100,(len(xs),xs.min(),xs.max(),ys.min(),ys.max())
a[water]=WATER
P.paste(Image.fromarray(a),(0,0))
wetbox=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]
def paths(a):return [[label,x,y] for label,x,y in a]
A=("Upper fork",435,500)
T=[("Temple sill",1380,1448),("Low antechamber",1340,1562),("Temple ramp",1505,1663),("Sanctuary",1755,1680)]
wet=paths([("Headframe",410,280),A,("Winze",460,800),("Lower turn",551,1064),("Flooded gallery lip",632,1142),("Water view",813,1139),
 ("Far sill",1023,1102),("Rise out",1183,1139),("Bend down",1267,1250),("Join below",1368,1361)]+T)
dry=paths([("Headframe",410,280),A,("Upper mine track",684,514),("Crosscut",1000,537),("Dry fork mouth",1407,529),("Jink",1519,627),
 ("Vent shaft",1550,744),("Outer buttress",1648,949),("Dry return",1542,1130),("Low dry landing",1417,1313)]+T)
shortcut=paths([("Headframe",410,280),A,("Upper mine track",685,514),("Cut shaft",952,551),("Approach the repair",954,638),
 ("Opened repair",954,739),("Drop behind the wall",980,938),("Exit above water",1107,1069),("Rise out",1183,1139),
 ("Bend down",1267,1250),("Join below",1368,1361)]+T)
routes={"wet":wet,"dry":dry,"shortcut":shortcut}
def rects(a):
 h=a.shape[0];ongoing={};out=[]
 for y,row in enumerate(a):
  b=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]);new={}
  for u,v in zip(b[:-1],b[1:]):
   m=int(row[u])
   if m:new[(int(u),int(v),m)]=ongoing.get((int(u),int(v),m),y)
  for (u,v,m),t in ongoing.items():
   if (u,v,m) not in new:out.append([u,t,v-u,y-t,m])
  ongoing=new
 for (u,v,m),t in ongoing.items():out.append([u,t,v-u,h-t,m])
 return sorted(out,key=lambda q:(q[1],q[0],q[4]))
# Plan validation: conservative initial clearance with liquid as an obstacle;
# shortcut analyzed after the center of the membrane is opened geometrically.
mask=a>0
audit={}
for k,p in routes.items():
 b=mask.copy()
 if k=='shortcut': b[688:722,916:997]=False
 dist=distance_transform_edt(~b)
 v=[]
 for (_,x,y),(_,X,Y) in zip(p[:-1],p[1:]):
  n=max(abs(X-x),abs(Y-y))+1
  xx=np.linspace(x,X,n).round().astype(int);yy=np.linspace(y,Y,n).round().astype(int)
  i=int(np.argmin(dist[yy,xx]));v.append([round(float(dist[yy[i],xx[i]]),1),int(xx[i]),int(yy[i])])
 audit[k]=sorted(v)[0]
 assert audit[k][0]>25,(k,audit[k])
src={'name':'square-mine-2048-greybox','title':'Siltgate / Square Greybox','extent':[W,H],'world_x':0,'spawn':[408,113],
     'routes':routes,'journey':wet,'waterbox':wetbox,'water_initial':int(water.sum()),
     'plug_box':[869,695,1041,714],'audit':audit,'planes':{},'materials':{},'inventory':{}}
for k in ('play','background','effects','scripted'):
 z=a if k=='play' else np.zeros((H,W),np.uint8);rr=rects(z)
 src['planes'][k]=rr;src['materials'][k]={'rectangles':len(rr),'sha256_material_le16':hashlib.sha256(z.astype('<u2').tobytes()).hexdigest()}
 assert len(rr)<32768
src['inventory']={"3":int(water.sum()),"106":int((a==PLUG).sum())}
(R/'sectors'/(src['name']+'.json')).write_text(json.dumps(src,separators=(',',':'))+'\n')
print({k:src[k] for k in ('extent','waterbox','water_initial','audit','materials')})
