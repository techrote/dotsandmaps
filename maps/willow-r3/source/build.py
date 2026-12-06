"""Willow Country / terrace study. All visible geometry consists of native Play materials."""
from pathlib import Path
from PIL import Image,ImageDraw
from math import sin,cos,pi,exp
import numpy as np,random,json,hashlib
R=Path(__file__).resolve().parent
W,H=2048,1024
P='play'
B='background'
r=random.Random(730337)
g=Image.new('L',(W,H));d=ImageDraw.Draw(g)
BG=Image.new('L',(W,H));bgd=ImageDraw.Draw(BG)
def pts(p):return [(round(x),round(y)) for x,y in p]
def stroke(p,m,w=1):d.line(pts(p),fill=m,width=w,joint='curve')
def poly(p,m):d.polygon(pts(p),fill=m)
def bez(a,b,c,n=35):return [(a[0]*(1-t)**2+2*b[0]*t*(1-t)+c[0]*t*t,a[1]*(1-t)**2+2*b[1]*t*(1-t)+c[1]*t*t) for t in np.linspace(0,1,n)]
def oval(x,y,X,Y,m):d.ellipse((round(x),round(y),round(X),round(Y)),fill=m)
knots=[(0,745),(113,729),(191,689),(262,655),(349,673),(431,667),(513,693),(559,721),(609,734),(652,770),
 (731,738),(778,692),(846,662),(927,663),(1003,687),(1055,733),(1098,762),(1145,807),(1192,852),(1334,864),
 (1403,842),(1454,801),(1492,770),(1540,730),(1587,713),(1644,700),(1726,664),(1810,639),(1902,647),(2047,668)]
X,Y=zip(*knots)
def floor(x):
 j=max(0,min(len(X)-2,int(np.searchsorted(X,x,side='right'))-1));l=X[j+1]-X[j]
 t=min(1,max(0,(x-X[j])/l))
 i=max(0,j-1);k=min(len(X)-1,j+2)
 m0=(Y[j+1]-Y[i])/(X[j+1]-X[i]);m1=(Y[k]-Y[j])/(X[k]-X[j])
 v=(2*t**3-3*t*t+1)*Y[j]+(t**3-2*t*t+t)*l*m0+(-2*t**3+3*t*t)*Y[j+1]+(t**3-t*t)*l*m1
 return v+2.4*sin(x/25)+1.3*sin(x/11)+.8*sin(x/4.1)
# Deep weathered soil, irregular pockets at actual exposed cuts, not decorative periodic lines.
PARENT,TOP,MARSH,BASALT,OBS,QUARTZ,PLANT,WOOD,LOG,ASH=103,56,109,100,101,122,11,7,83,14
contour=[(x,round(floor(x))) for x in range(W)]
poly(contour+[(W-1,H-1),(0,H-1)],PARENT)
base=[(x,round(floor(x)+104+39*sin(x/157)+15*cos(x/53))) for x in range(0,W,5)]
poly(base+[(W-1,H-1),(0,H-1)],103)
# Talus angular source columns along weathered faces, native materials selected for
# smooth clay, faceted basalt and shell-like obsidian, never stock Slate courses.
for a,b,depth,mt in [(390,656,91,BASALT),(681,766,58,OBS),(974,1096,103,BASALT),(1497,1588,75,OBS),(1910,2023,80,BASALT)]:
 edge=[(x,round(floor(x)+2+7*sin(x/31))) for x in range(a,b,4)]
 deep=[(x,round(floor(x)+depth*sin(pi*(x-a)/(b-a))**.72+8*sin(x/14))) for x in range(a,b,4)]
 poly(edge+deep[::-1],mt)
 for k in range(3):
  aa=a+22+k*23
  curve=bez((aa,floor(aa)+10),(aa-12,floor(aa)+43),(aa+24,floor(aa)+55+k*6))
  stroke(curve,103,3)
# Topsoil forms lobes, exposed clay intrusions and deep root pockets. Wide near-surface
# mass variation rather than a stripe under every contour.
for a,b,dep in [(0,416,61),(488,688,34),(697,1034,75),(1125,1177,22),(1434,1744,62),(1737,2047,69)]:
 t=[(x,round(floor(x))) for x in range(a,b+1,4)]
 bottom=[(x,round(floor(x)+7+(dep-7)*max(0,sin(pi*(x-a)/(b-a)))**.5+7*sin(x/21)+6*sin(x/51))) for x in range(a,b+1,4)]
 poly(t+bottom[::-1],TOP)
 for j in range(3):
  x=r.randrange(a+5,b-5); ww=r.randrange(8,43)
  if abs(x-1280)>110:
   y=floor(x)+r.randrange(7,18)
   poly([(x-ww,y-1),(x-ww*.5,y+4),(x+ww*.2,y+9),(x+ww,y+20),(x+ww*.5,y+24),(x-ww*.9,y+15)],PARENT)
# Cohesive river basin: search the real ground from its center outward, fill one
# connected waterline, and never seed liquid on hillsides or in canopy columns.
data=np.asarray(g).copy()
def surface(x):
 y=round(floor(x))
 return next((yy for yy in range(max(0,y-17),min(H,y+17)) if int(data[yy,x])!=0),y)
tilt=[surface(x) for x in range(W)]
level=783;x0=x1=1278
while x0>0 and tilt[x0]>level:x0-=1
while x1+1<W and tilt[x1]>level:x1+=1
assert 1030<x0<x1<1550
for x in range(x0+1,x1):
 for y in range(level,tilt[x]):
  if not data[y,x]:data[y,x]=3
g.paste(Image.fromarray(data),(0,0))
# River boulders and a glacial pocket: irregular silhouettes with smaller
# exposed fragments; shore-facing talus only, not sand dumped across water.
def erratic(x,y,w,h,ash=False):
 m=OBS if ash else BASALT
 p=[(x-w*.58,y+4),(x-w*.44,y-h*.47),(x-w*.1,y-h),(x+w*.26,y-h*.86),(x+w*.47,y-h*.43),(x+w*.6,y+3)]
 poly(p,m)
 stroke([(x-w*.37,y-h*.36),(x-w*.1,y-h*.83),(x+w*.19,y-h*.72)],103,2)
 if w>30:stroke([(x-w*.11,y-h*.66),(x+w*.05,y-h*.40),(x+w*.15,y-h*.11)],QUARTZ,1)
for x,w,h in [(201,24,12),(416,32,13),(543,42,22),(587,31,16),(658,18,6),(704,23,13),(949,19,9),(1036,32,15),(1072,29,13),(1517,41,15),(1549,27,12),(1641,23,7),(1740,30,11),(1894,15,8),(1971,24,10)]:
 if x0-37 < x < x1+37:continue
 erratic(x,tilt[x],w,h,x%3==0)
# Sketch a couple of dry bank-side colluvial fans. Thickness pinches out on
# the surrounding slope; native sand stays out of the water source.
for mid,rad,dep in [(585,55,18),(699,34,11),(1570,49,14)]:
 for x in range(mid-rad,mid+rad+1):
  y=tilt[x]; h=round(dep*(1-abs(x-mid)/rad)**.77*(.72+.17*sin(x/15)+.06*sin(x/5)))
  for yy in range(y-h,y):
   if g.getpixel((x,yy))==0:g.putpixel((x,yy),2)
# Small stone crumbs buried in weathering pockets; irregular size and no repeating rows.
for x,b,h,n in [(465,178,70,34),(729,116,101,34),(1040,189,136,56),(1518,168,133,50),(1950,105,59,29)]:
 for k in range(n):
  u=max(3,min(W-4,x+r.randrange(-b,b)))
  v=tilt[u]+r.randrange(14,h); ww=r.randrange(3,13); hh=r.randrange(2,7)
  if v+hh>=H or g.getpixel((u,v)) in [3,0]:continue
  poly([(u-ww,v),(u-ww//3,v-hh),(u+ww//2,v-hh+1),(u+ww,v+hh//2),(u,v+hh)],r.choice([100,101,103,56]))
# The real reference is mature Salix babylonica: low leaning fork, wide umbrella
# with perforations, and long almost vertical sprays. A whole tree lives in Play.
trees=[]
def willow(cx,height,spread,lean,variant):
 y=tilt[cx]
 assert cx+spread+35<x0 or cx-spread-35>x1,(cx,spread,x0,x1)
 top=y-height; branch=[]
 # Build a clean silhouette and keep a believable textured trunk flare.
 pol=[(cx-13,y+8),(cx-8,y-9),(cx+lean*.30-5,y-height*.39),
      (cx+lean*.64-3,y-height*.63),(cx+lean-1,top+30),
      (cx+lean+3,top+31),(cx+lean*.72+6,y-height*.55),(cx+lean*.39+7,y-height*.29),(cx+14,y+6)]
 poly(pol,LOG)
 stroke(bez((cx-7,y),(cx+lean*.38-5,y-height*.5),(cx+lean,top+38)),WOOD,3)
 for k in [-2,-1,1,2]:
  dx=k*(11+(variant%4)*2)
  stroke(bez((cx,y-8),(cx+dx*.47,y+4),(cx+dx,tilt[cx+dx]+2)),LOG,2+int(abs(k)==1))
 # Arching framework and asymmetric edges. Spray length follows local stem:
 # long at outer crown, translucent gaps around the trunk, no globose pom-poms.
 for k in range(10):
  sign=-1 if k%2==0 else 1
  u=(k//2+1)/5
  x2=cx+lean+sign*(spread*(.28+.61*u))+r.randrange(-7,8)
  yy=top+10+height*(.22*u)+r.randrange(-11,9)
  a=(cx+lean*.47,y-height*(.43+.025*(k%3)))
  b=(cx+lean+sign*spread*.56,top-height*.11+13*u)
  q=bez(a,b,(x2,yy),42)
  stroke(q,LOG,5 if u>=.8 else 4);stroke(q[13:],WOOD,2)
  branch.append(q)
 n=32 if height>100 else 24
 for k in range(n):
  dx=-spread+2*spread*k/(n-1)+r.randrange(-3,4)
  rel=abs(dx)/spread; sx=cx+lean+dx
  y0=top+round(rel**1.65*height*.37)+r.randrange(-9,13)
  span=height*(.30+.35*rel+.30*r.random())
  if abs(dx)<spread*.17 and k%3==0:span=height*.38
  # hanging sprays hook upward at the root and then straighten; uneven lace
  bend=5*sin(k*.47)+2*variant; dy=span
  q=[(sx+8*sin(t*pi*.66)+bend*t,y0+dy*t) for t in np.linspace(0,1,25)]
  if k%5==0:stroke(q[:7],WOOD,1)
  for i in range(0,23):
   if (i+2*k)%8==0:continue
   v,w=q[i];u,z=q[i+1]
   stroke([(v,w),(u,z)],PLANT,2 if i<15 and k%4!=0 else 1)
   if (i+k)%3==0 and i>2:
    sign=1 if (i+k)%2 else -1
    stroke([(v,w),(v+sign*r.uniform(2,6),w+r.uniform(3,9))],PLANT,1)
 for k in range(42):
  u=r.uniform(-.89,.89)*spread; x=cx+lean+u; yy=top+height*(.04+.36*abs(u)/spread)+r.uniform(-8,10)
  oval(x-5,yy-2,x+6,yy+3,PLANT)
 trees.append({"x":cx,"soil_y":y,"height":height,"spread_radius":spread,"initial_wood_to_wet_bank_min_dx":min(abs(cx-x0),abs(cx-x1))-30})
for q in [(308,114,74,-12,0),(442,153,101,19,1),(803,88,60,-13,2),(912,165,104,-18,3),(1687,149,96,17,4),(1872,128,83,-16,5)]:
 willow(*q)
# Low native grasses and isolated fernlike ends follow contour, except in a wide
# water setback. Preserve a clean ring visible around the river and no trunks in it.
for a,b,n in [(119,690,140),(744,1032,134),(1554,2024,150)]:
 for i in range(n):
  x=r.randrange(a,b);h=r.randrange(2,15);y=tilt[x]
  if x0-68 < x < x1+68:continue
  if g.getpixel((x,max(0,y-h//3))) not in [0,56,103]:continue
  tilt_l=r.randint(-6,8)
  stroke([(x,y-1),(x+tilt_l*.31,y-h*.63),(x+tilt_l,y-h)],PLANT,1+(r.random()<.19))
# Background opt-in only; simple broad hills, no patterned course.
q=[(x,510+46*sin(x/199.0+.8)+21*cos(x/108)+9*sin(x/45)) for x in range(0,W,4)]
bgd.polygon(pts(q+[(W-1,H-1),(0,H-1)]),fill=103)
def rect(ar):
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
 return sorted(out,key=lambda x:(x[1],x[0],x[4]))
def dige(a):return hashlib.sha256(a.astype('<u2').tobytes()).hexdigest()
def finish(name,canv,spawn,goals,metadata):
 data={'name':name,'title':'Willow Country / The Backwater','world_x':0,'extent':list(canv[P].size),'spawn':spawn,
       'journey':goals,'planes':{},'materials':{},'catch':{'id':3,'x0':x0,'x1':x1},'inventory':{},'hydrology':metadata}
 for k,img in canv.items():
  a=np.array(img);rr=rect(a);assert len(rr)<=32768,(k,len(rr))
  data['planes'][k]=rr;data['materials'][k]={'rectangles':len(rr),'sha256_material_le16':dige(a)}
  if k==P:
   counts=np.bincount(a.ravel(),minlength=256)
   data['inventory']={str(k):int(counts[k]) for k in [2,3,7,11,83] if counts[k]}
 (R/'sectors'/f'{name}.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
 print(name,data['inventory'],data['materials'])
name='willow-r3-backwater'
goals=[['Launch shelf',119,646],['Climb in the clearing',118,558],['Gain canopy height',137,472],
       ['Above west grove',313,447],['Clear tallest willow',513,427],['Past the west canopy edge',616,467],
       ['Hollow cruise',683,546],['Climb above middle grove',690,469],['Middle canopy clearance',905,416],
       ['Past the middle crown',1051,441],['Drop toward river',1177,568],['Blue water view',1290,636],
       ['Begin climb before east crown',1372,534],['Climb east grove',1535,473],['East canopy clearance',1762,426],['Far shoulder',1945,447]]
finish(name,{P:g,B:BG,'effects':Image.new('L',(W,H)),'scripted':Image.new('L',(W,H))},[75,round(floor(75))-27],goals,
       {'initial_level':level,'bank_span':[x0,x1],'forest':trees,'intent':'quiet connected backwater and narrow dry colluvial fans'})
if True:
 q=Image.new('L',(512,512));z=ImageDraw.Draw(q)
 for i,m in enumerate((49,103,56,100,101,109,11,83)):
  x=(i%4)*128;y=(i//4)*140+200
  z.rectangle((x+4,y+4,x+123,y+105),fill=m)
 finish('willow-r3-material-swatches',{P:q,**{k:Image.new('L',(512,512)) for k in [B,'effects','scripted']}},[75,133],[],{})
