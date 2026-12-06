#!/usr/bin/env python3
"""Build one continuous geology artwork before cutting it into valid native saves."""
from pathlib import Path
from terrain import WIDTH,HEIGHT,SECTOR,floor,roof
from PIL import Image,ImageDraw
import argparse,random,math,json,hashlib,importlib.util,sys
import numpy as np
R=Path(__file__).resolve().parent
W,H,Q=WIDTH,HEIGHT,SECTOR
B,F,S,P='background','effects','scripted','play'
planes={k:Image.new('L',(W,H)) for k in (B,F,S,P)};draw={k:ImageDraw.Draw(v) for k,v in planes.items()}
alias={"B":B,"F":F,"S":S,"P":P}
def xy(p):return [(round(x),round(y)) for x,y in p]
def line(k,p,m,w=1):
 if len(p)>1:draw[alias.get(k,k)].line(xy(p),fill=int(m),width=int(w),joint='curve')
def poly(k,p,m):
 if len(p)>2:draw[alias.get(k,k)].polygon(xy(p),fill=int(m))
def oval(k,x,y,X,Y,m):draw[alias.get(k,k)].ellipse((round(x),round(y),round(X),round(Y)),fill=int(m))
def box(k,x,y,X,Y,m):
 if X>x and Y>y:draw[alias.get(k,k)].rectangle((round(x),round(y),round(X)-1,round(Y)-1),fill=int(m))
def bez(a,b,c,n=24):return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in np.linspace(0,1,n)]
rng=random.Random(168112)
spec=[
 ('willow-country','Willow Country','Low rills cut a broad soil crown.'),
 ('bracken-shoulder','Bracken Shoulder','The last humid folds turn to dry scrub.'),
 ('red-sand-fans','Red Sand Fans','Long alluvial ridges and wind-driven grain.'),
 ('shale-slot','Shale Slot','A river vanished, leaving an incision.'),
 ('desert-ramp','Desert Ramp','Ochre gives way to hard tilted stone.'),
 ('granite-cord','Granite Cord','Exposed roots of the uplift.'),
 ('crown-saddle','Crown Saddle','An airy saddle crosses the highest ridges.'),
 ('ash-fall','Ash Fall','The lee of the mountain drops into an ash apron.'),
 ('mount-doom','Mount Doom','The dark crater rim divides upflow from shadow.'),
 ('glass-caldera','Glass Caldera','A cracked floor holds molten rock in a low basin.'),
 ('deep-dive-pool','Deep Dive Pool','Real water at a low cold sink; descend and skim the air pocket.'),
 ('brine-mouth','Brine Mouth','The first crystal roof over a clear traversable pocket.'),
 ('violet-comb','Violet Comb','The rock roof bends as deeper facets diverge.'),
 ('white-fissure','White Fissure','Pale mineral channels climb back to daylight.'),
 ('chalk-strand','Chalk Strand','Bluffs crumble into salt and the rising beach.'),
 ('open-sea','Open Sea','The land falls away to a quiet broad ocean.')
]
region=[0,4096,10240,16384,22528,28672]
lith=[(97,56,109,61,42,40),(39,56,103,109,65,49),(49,40,38,61,103,100),
 (100,101,65,57,126,49),(72,49,40,106,61,100),(38,61,99,40,106,49)]
def rock(x):
 q=x+87*math.sin(x/174)+38*math.sin(x/52)
 return max(0,min(5,int(np.searchsorted(region,q,side='right')-1)))
fxy=[(x,floor(x)) for x in range(0,W,4)]+[(W-1,floor(W-1))]
box(B,0,0,W,H,0) # Open sky, never a whole glass pane.
poly(P,fxy+[(W-1,H-1),(0,H-1)],100)
# Buried material bands bifurcate and taper. Uneven regional chemistry
# phases, not prefab stripes or repeated blocks.
for x in range(-32,W,96):
 m=lith[rock(x+32)]
 q=[(u,floor(u)+13+2.3*math.sin(u/21)) for u in range(x,x+98,4)]
 poly(P,q+[(x+97,H-1),(x,H-1)],m[5])
for i,dep in enumerate([0,4,8,13,18,26,37,51,69,93,115,140,171,212]):
 x=-15
 while x<W:
  j=rock(x+22);m=lith[j];n=rng.randrange(56,168)
  q=[(u,floor(u)+dep+math.sin(u/(39+i*1.4)+i*.77)*(1.0+i*.54)+(.15*i)*math.sin(u/18.8+i*.3))
     for u in range(x,min(W,x+n)+1,4)]
  mm=m[[0,1,4,1,2,0,2,5,3,4,1,3,2,4][i]]
  line(P,q,mm,4 if i in (0,3,4,7) else (2 if i%2 else 3))
  x+=n+rng.randrange(1,11 if i>3 else 7)
# Geological strata above the traversable crystal cave. A true continuous
# collision roof; the entrance / exit taper rather than vertical cut walls.
lo,hi=22340,28940
upts=[(x,roof(x)) for x in range(lo,hi+1,4)]
for step in range(len(upts)-1):
 x,y=upts[step]; b,c=upts[step+1]
 # Strongest roof in the middle; a thinner outcrop at the opening ends.
 depth=round(min(208,max(20,(x-lo)/1.38),max(20,(hi-x)/1.38)))
 depth2=round(min(208,max(20,(b-lo)/1.38),max(20,(hi-b)/1.38)))
 poly(P,[(x,y-depth),(b,c-depth2),(b,c),(x,y)],49)
# Tilted chalk contact, braided marl fingers. Use only the existing
# rock mask so the reference geometry and flyable pocket don't change.
section=np.array(planes[P].crop((27160,0,28941,560)))
X=np.arange(27160,28941)[None,:];Y=np.arange(560)[:,None]
contact=27594+(Y-290)*1.84+25*np.sin(Y/26)+17*np.sin(Y/11.9)
pre=section==49
section[pre & (X>contact+95)]=38
section[pre & (X>contact) & (X<=contact+95)]=40
section[pre & (X>contact-79) & (X<=contact) & (np.cos((X-Y*.9)/19)>.61)]=61
planes[P].paste(Image.fromarray(section),(27160,0));draw[P]=ImageDraw.Draw(planes[P])
line(P,upts,72,5)
for j,dep in enumerate([5,9,17,25,36,52,65,85,111,145]):
 x=lo+dep*2
 while x<hi-dep*2:
  end=min(hi-dep*2,x+rng.randrange(54,151))
  q=[(u,roof(u)-dep-1.7*math.sin(u/(40+j)+dep)-j*.18*math.cos(u/17)) for u in range(x,end,4)]
  line(P,q,[61,40,38,106,72,49,61,72,38,40][j],1+j%3)
  x=end+rng.randrange(3,11)
# Natural wet/sediment events. A few actual cells start above their resting
# line to make the powder avalanche or initial runoff visible in the engine.
events=[
 (1061,1435,3,132,43),(2610,2820,3,125,34),(5270,5710,2,85,17),
 (6922,7102,2,96,17),(9270,9467,2,93,19),(11130,11249,2,89,22),
 (13454,13540,2,99,15),(15040,15330,2,110,19),(17635,17800,2,117,22),
 (19446,19782,8,65,11),(21548,22205,3,205,77),(23088,23399,24,168,49),
 (25621,25864,3,149,35),(27438,27648,24,126,27),(30272,30530,2,63,16)]
wet={}
for a,b,m,depression,h in events:
 j=a//Q
 mid=(a+b)//2
 low=round(max(floor(x) for x in range(a,b,8)))
 # Native textures are already strong. Polishing the dynamic births:
 # nothing begins as a horizontal floating block, and every pocket is
 # supported by its downhill strata except narrow edge seepage.
 line_level=764 if j==10 else low-(27 if m==8 else max(17,min(49,h)))
 for x in range(a,b+1):
  t=(x-a)/max(1,b-a)
  foot=next((yt for yt in range(max(1,round(floor(x))-12),min(H-1,round(floor(x))+12)) if planes[P].getpixel((x,yt))!=0),round(floor(x)))
  if m==2:
   d=max(0,math.sin(t*math.pi))**1.28
   throat=(.72+.18*math.sin(x/23)+.13*math.cos(x/11))
   y=foot-round(h*d*throat)
  else:
   y=line_level+round(1.6*math.sin(x/48)+.8*math.cos(x/17))
   if j!=10:y=max(y,foot-h)
  if foot>y:box(P,x,y,x+1,foot,m)
 wet[j]={"id":m,"x0":a-j*Q,"x1":b-j*Q}
# Ocean native water covers a shallow step and the far shelf. It is already
# largely settled, unlike the hillside pools. No fabricated sea walls.
sea=np.array(planes[P].crop((30571,734,W,H)))
sea_floors=np.asarray([round(floor(x))-3 for x in range(30571,W)])
sea[(sea==0)&((np.arange(734,H)[:,None])<sea_floors[None,:])]=3
planes[P].paste(Image.fromarray(sea),(30571,734))
draw[P]=ImageDraw.Draw(planes[P])
wet[15]={"id":3,"x0":0,"x1":2047}
# Scattered lithic flecks run with bedding and avoid liquids.
for i in range(13000):
 x=rng.randrange(3,W-5); j=rock(x)
 y=min(H-2,round(floor(x))+rng.randrange(4,182))
 if planes[P].getpixel((x,y)) in (0,2,3,8,24):continue
 w=rng.randrange(3,13)
 if any(planes[P].getpixel((x+u,y)) in (0,2,3,8,24) for u in range(min(w,W-x))):continue
 line(P,[(x,y),(min(x+w,W-1),y)],lith[j][rng.randrange(1,6)],1)
# A quiet continent-wide horizon. Artists can add nearer atmospheres.
pts=[(x,569+30*math.sin(x/783)+31*math.sin(x/375)+9*math.cos(x/99)) for x in range(0,W,14)]
poly(B,pts+[(W-1,H-1),(0,H-1)],49)
for x in range(-75,W,395):
 q=bez((x,594),(x+198,492+67*math.sin(x/895)),(x+470,589),42)
 line(B,q,72,4)
def invoke():
 for k in ('hills','desert','mountain','volcano','crystal','ocean'):
  p=R/'lanes'/f'{k}.py'
  if not p.is_file():
   if options.blockout:continue
   raise SystemExit(f'Missing art lane: {k}')
  s=importlib.util.spec_from_file_location(k,p); mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod);mod.paint(globals())
def rectangles(ar):
 pending={};out=[]
 for y,row in enumerate(ar):
  xs=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]);now={}
  for a,b in zip(xs[:-1],xs[1:]):
   m=int(row[a])
   if m:now[(int(a),int(b),m)]=pending.get((int(a),int(b),m),y)
  for (a,b,m),t in pending.items():
   if (a,b,m) not in now:out.append([a,t,b-a,y-t,m])
  pending=now
 for (a,b,m),t in pending.items():out.append([a,t,b-a,H-t,m])
 return sorted(out,key=lambda z:(z[1],z[0],z[4]))
def digest(a):return hashlib.sha256(a.astype('<u2').tobytes()).hexdigest()
# Flight planned from local topological clearances, not the background art.
# Cave targets stay under the physical roof. Mount Doom requires a proper
# climb/descent at the flank. Liquid surfaces are read in Play.
targets=[]
for i in range(16):
 k=i*Q
 y=[]
 pp=planes[P].load()
 for x in [k+120,k+390,k+672,k+946,k+1226,k+1484,k+1760,k+1945]:
  a=roof(x); local=[floor(x+d) for d in range(-53,54,7)];f=min(local)
  # Avoid crossing liquid or small rocks in foreground; offset above usual
  # terrain, but stay inside the corridor in cave sectors.
  top=f
  for z in range(max(80,int(f)-280),min(H,int(f)+10)):
   if pp[x,z] in (2,3,8,24):top=min(top,z);break
  if a is not None:
   clearance=max(roof(x+d) or a for d in range(-42,43,7))
   yy=max(clearance+66,min(top-66,clearance+(top-clearance)*.48))
  else:
   yy=top-(111 if i in [8,10,14,15] else 96)
  if i==10 and x-k in (1484,1760):yy=min(yy,740)
  if i==0 and x-k in (390,672):yy=min(yy,510)
  y.append([f'{spec[i][1]} / {x-k}',x-k,round(yy)])
 targets.append(y)
def routes_y(x):
 j=max(0,min(15,int(x//Q)))
 local=x-j*Q; points=targets[j]
 return float(np.interp(local,[p[1] for p in points],[p[2] for p in points]))
def safe_top(x):return max(routes_y(x+d)+46 for d in [-25,-12,0,12,25])
options=argparse.ArgumentParser()
options.add_argument('--blockout',action='store_true')
options.add_argument('--output',type=Path,default=R)
options=options.parse_args()
if not options.blockout:invoke()
import live_geology,live_trees,live_caves
live_caves.apply(globals())
live_geology.apply(globals())
tree_report=live_trees.apply(globals())

out=options.output
(out/'sectors').mkdir(parents=True,exist_ok=True)
arrays={k:np.array(img) for k,img in planes.items()}
world={"title":"Foldlands R2 / Living Terrain + Comfort","presentation_default":"Play-only; layered rear data retained as opt-in","extent":[W,H],"native_extent":[Q,H],
       "planes":{"background":"far geology and atmosphere","effects":"restrained lighting and ore glints","scripted":"static rear relief and vegetation","play":"solid, liquid and powder collision plane"},
       "sectors":[],"seams":[]}
for i,(k,title,about) in enumerate(spec):
 offset=i*Q;label=f'fl2-{i+1:02}-{k}'
 spawn=[74, min(round(floor(offset+74))-20,targets[i][0][2]+7)] if i!=0 else [74,round(floor(74))-23]
 d={"name":label,"title":title,"world_x":offset,"extent":[Q,H],"spawn":spawn,"journey":targets[i],
    "catch":wet.get(i,{"id":0,"x0":0,"x1":0}),"planes":{},"materials":{},"sites":deposits[i],"inventory":{}}
 for p,a in arrays.items():
  sl=a[:,offset:offset+Q]; rr=rectangles(sl)
  if len(rr)>32768:raise OverflowError((label,p,len(rr)))
  if p==P:
   n=np.bincount(sl.ravel(),minlength=256); d['inventory']={str(k):int(n[k]) for k in [2,3,7,8,11,14,23,24,82,83,88] if n[k]>0}
  d['planes'][p]=rr
  d['materials'][p]={"rectangles":len(rr),"sha256_material_le16":digest(sl)}
 (out/'sectors'/f'{label}.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
 world['sectors'].append({"label":label,"title":title,"description":about,"world_x":[offset,offset+Q-1],"spawn":spawn,"materials":d['materials'],"catch":d['catch'],"sites":d['sites'],"inventory":d['inventory']})
 if i:
  world['seams'].append({"x":offset,"floor_jump":round(floor(offset)-floor(offset-1),2),"plane_edge_pair_sha256":{p:digest(a[:,offset-1:offset+1]) for p,a in arrays.items()}})
 print(label,[d['materials'][p]['rectangles'] for p in planes],flush=True)
assert len(world['seams'])==15
(out/'tree-placement.json').write_text(json.dumps(tree_report,indent=2)+'\n')
(out/'manifest.json').write_text(json.dumps(world,indent=2)+'\n')
