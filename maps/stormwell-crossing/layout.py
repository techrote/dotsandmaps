from pathlib import Path
import json,hashlib,math,random
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import distance_transform_edt
R=Path(__file__).resolve().parent
S=1024
raw=(R/'gen/native.mat8').read_bytes()
native=np.frombuffer(raw,np.uint8).reshape(S,S)
P=Image.fromarray(native.copy()); d=ImageDraw.Draw(P)
random.seed(161803)
AIR=0; STEEL=62; RUST=65; AL=114; FROST=121; CC=58; MOSS=97; GLASS=71; DARK=72; ALUMINUM=114; PIPE=68; COPPER=69; TEAL=54; CYAN=77; HONEY=79; WALL=1; BASALT=100; CLAY=103; WATER=3; SAND=2
def rect(x,y,z,w,m): d.rectangle((x,y,z-1,w-1),fill=m)
def poly(p,m):d.polygon(p,fill=m)
def line(p,m,w):d.line(p,fill=m,width=w,joint='curve')
def el(x,y,rx,ry,m):d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=m)
def conduit(path,r=27):
 line(path,AIR,2*r+1)
 for x,y in path:el(x,y,r,r,AIR)
def plate(x,y,w,m=STEEL,h=9):
 poly([(x,y+2),(x+9,y),(x+w-8,y),(x+w,y+3),(x+w-6,y+h),(x+6,y+h)],m)
 rect(x+8,y+1,x+w-8,y+3,AL)
 for u in range(x+8,x+w-5,14):rect(u,y+4,u+3,y+6,RUST)
def slit(x,y,m):rect(x,y,x+3,y+9,m)
# Surface wear and material transitions follow the existing shapes, never random dither in empty space.
arr=np.array(P); yy,xx=np.indices(arr.shape)
pat=(xx*31+yy*7+(xx>>3)*(yy>>4)*13)%131
arr[(arr==AL)&(pat<4)]=CC
arr[(arr==STEEL)&(pat<5)]=RUST
arr[(arr==RUST)&(pat<4)]=65
# Glass reads as enclosed windows instead of opaque filled squares:
# authored mullions preserve module silhouette and physical envelope.
painter=arr.copy()
mask=(arr==FROST)&(yy>124)&(yy<365)
painter[mask & (((xx+5)%13)>1) & (((yy+8)%17)>1)]=GLASS
painter[mask & ((((xx+5)%13)<=1) | (((yy+8)%17)<=1))]=AL
P.paste(Image.fromarray(painter))
# Stress plates tied into the real primary truss.
for x in range(15,1024,80):
 rect(x,37,x+32,42,TEAL)
 rect(x+9,101,x+25,107,AL)
 for u in [x+10,x+20]:rect(u,102,u+2,105,DARK)
for x,y in [(187,183),(263,220),(343,221),(745,185),(906,257)]:
 for v in range(y,y+75,12):
  slit(x+2,v,TEAL);rect(x-4,v+4,x,v+5,AL)
# Centrepiece: a stormwell condenser built around a hollow ring.
# The holes are air, not glass over the Play plane.
el(515,262,74,78,RUST)
el(515,262,67,71,STEEL)
el(515,262,59,63,AIR)
for k in range(12):
 a=math.pi*k/6
 xx0=515+round(math.cos(a)*69);yy0=262+round(math.sin(a)*73)
 el(xx0,yy0,3,3,TEAL)
for x0 in [477,554]:
 line([(x0-18,108),(x0,190)],DARK,5)
 line([(x0-16,109),(x0+2,193)],TEAL,2)
for x0 in [470,558]:
 poly([(x0-11,304),(x0-2,328),(x0+10,313),(x0+5,302)],STEEL)
# Core's hanging thick fins leave an over/through choice apart from the standard course.
poly([(504,209),(526,209),(537,240),(532,277),(518,295),(506,292),(493,272),(495,238)],STEEL)
poly([(508,222),(524,222),(530,241),(525,266),(513,283),(504,263),(503,240)],TEAL)
line([(512,231),(519,242),(518,268)],CYAN,2)
el(515,218,4,5,HONEY)
# Dock and stepped departure/arrival silhouettes.
plate(72,454,127,STEEL,12)
poly([(90,468),(170,468),(160,479),(123,485),(100,482)],RUST)
line([(71,457),(49,482),(8,493)],PIPE,5)
for x in [89,106,146,166]:rect(x,454,x+8,456,CYAN)
plate(846,471,144,STEEL,12)
poly([(858,482),(973,482),(949,493),(882,497)],TEAL)
for x in [856,876,936,956]:rect(x,471,x+9,473,CYAN)
# Exterior cradles to break the skyline instead of a continuous platform.
for x,y,w in [(298,479,78),(647,462,132),(54,508,55),(944,527,57)]:
 plate(x,y,w,STEEL,10)
 line([(x+8,y+9),(x+25,y+25),(x+w-12,y+8)],RUST,4)
# Main flight line uses natural openings left/centre, then climbs through the moss frame.
common=[(130,415),(250,400),(373,429)]
main=common+[(446,464),(448,528),(404,574),(413,649),(465,708),(528,766),(621,771),(712,806),(757,790),(813,741),(865,681),(858,604),(835,537),(882,491),(920,435)]
fast=common+[(496,391),(610,411),(738,404),(849,421),(920,435)]
# Actual access in the structural rhythm. Keep vertical piers except where
# necessities of flight interrupt them. Patch replacement framing after cut.
conduit(main[2:],31)
conduit(fast[2:],24)
# Large legible opening at the bottom of the main circuit: glass cistern
# below the travel envelope, with sand on the sump's upper dry ledges.
poly([(416,793),(443,811),(457,847),(497,882),(649,882),(694,843),(709,806),(727,806),
      (709,857),(680,891),(644,909),(506,909),(472,897),(443,870),(416,830)],BASALT)
line([(424,806),(451,855),(489,888),(535,898),(645,896),(680,880),(705,848),(720,811)],STEEL,5)
poly([(455,846),(691,846),(680,866),(645,884),(499,884),(477,871)],AIR)
line([(456,844),(477,871),(500,885),(646,885),(683,864),(696,841)],WALL,4)
poly([(457,848),(690,848),(681,863),(646,881),(500,882),(478,870)],WATER)
# Reservoir column and open-air movement zone stay separate. Native water is
# trapped by a contiguous physical basin, not decorative backdrop fill.
plate(402,748,57,RUST,6)
plate(648,828,54,STEEL,6)
for x,y in [(418,752),(425,754),(438,755),(657,828),(669,829)]:
 rect(x,y-3,x+6,y-1,SAND)
# Dry slag collected under an abandoned return chute. The bin is built into
# a flank of the brutalist structure and cannot shed material into the course.
poly([(66,789),(84,804),(165,804),(180,792),(180,847),(163,873),(84,873),(66,850)],BASALT)
poly([(72,804),(82,812),(168,812),(173,805),(173,845),(159,865),(88,865),(73,850)],AIR)
poly([(75,839),(87,837),(96,830),(103,832),(115,840),(143,841),(168,845),(157,862),(89,862),(74,850)],SAND)
line([(67,788),(83,808),(162,809),(179,790)],STEEL,3)
line([(88,776),(90,798),(110,810)],RUST,4)
# Broken moss ribs remain original in section. Carefully authored rooted
# drops and damaged edges enrich them; no graphic foliage fills the route.
for i,(x,y) in enumerate([(609,524),(702,551),(941,519),(975,592),(746,654),(925,718),(972,773),(957,884),(708,906),(622,941)]):
 poly([(x-14,y),(x+18,y),(x+16,y+4),(x+7,y+5),(x+2,y+11),(x-7,y+9),(x-17,y+5)],TEAL)
 for j in range(5):
  u=x-10+5*j; l=random.randrange(5,23)
  line([(u,y+4),(u+random.choice([-2,0,2]),y+int(l*.58)),(u-2,y+l)],MOSS,random.choice([1,2,3]))
 rect(x-14,y,x+18,y+1,STEEL)
# Waterworks reclamation: structural root skirts visibly start at the old
# rooftop soil pockets, and branch down across remnants of the east shell.
# Native moss is a static material here; these are deliberate silhouettes.
def root_bar(path,width):
 line(path,TEAL,width)
 line([(x+1,y) for x,y in path],MOSS,max(1,width-2))
for x,y,w,h in [(562,525,93,36),(692,578,62,42),(914,515,89,48),(932,633,73,46),(767,834,59,60),(968,856,45,53),(533,946,86,47)]:
 poly([(x-w//2,y-4),(x-w//3,y-12),(x-8,y-18),(x+9,y-13),(x+w//4,y-13),
       (x+w//2,y-6),(x+w//2-4,y+5),(x+7,y+8),(x-10,y+6),(x-w//3,y+8)],TEAL)
 line([(x-w//2,y-4),(x-12,y-14),(x+18,y-11),(x+w//2,y-6)],MOSS,3)
 for j in range(9):
  u=x-w//2+j*(w-9)//8+3
  lean=random.randrange(-17,18)
  drop=random.randrange(h//3,h)
  root_bar([(u,y-2),(u+lean//3,y+drop//3),(u+lean,y+drop)],random.choice([2,3,4]))
  if j%3==1:
   root_bar([(u+lean//3,y+drop//3),(u+lean//2+9,y+2*drop//3),(u+lean+7,y+drop//2+16)],2)
  if j%4==0:
   for n in range(4):
    el(u-3+n*3+random.randrange(-2,2),y-8-random.randrange(0,10),3,2,MOSS)
# Copper returning from the cistern climbs the structural west stair.
# Bolted saddles break the solid runs before each spill and terrace.
for off in [0,8,15]:
 line([(323+off,674),(347+off,696),(350+off,768),(367+off,798),(402+off,813)],RUST,5)
 line([(322+off,675),(345+off,697),(348+off,766),(365+off,798),(400+off,812)],TEAL,2)
for y in [706,735,764]:
 rect(341,y,368,y+5,STEEL)
 rect(344,y+1,364,y+3,AL)
# Ribbed access turret on the far bank, stepped around the return climb.
poly([(920,584),(938,566),(986,566),(1005,585),(1005,704),(992,722),(933,722),(919,708)],RUST)
poly([(929,589),(944,575),(980,575),(996,590),(996,701),(990,712),(940,712),(929,698)],AIR)
for yy0 in range(593,699,15):
 plate(929,yy0,67,STEEL,5)
 rect(941,yy0-4,985,yy0,GLASS)
 for u in [936,991]:rect(u,yy0-5,u+2,yy0+4,TEAL)
rect(954,566,973,570,CYAN)
# One distinct strong architectural pocket below the west gantries:
# a blind nested arch with incomplete metal louvres, not a repeated grid.
P1=[(43,639),(46,605),(74,581),(125,581),(169,608),(178,644),(178,683),(43,683)]
P2=[(53,641),(57,611),(80,591),(121,591),(161,616),(168,645),(168,673),(53,673)]
poly(P1,STEEL);poly(P2,AIR)
line([(50,640),(55,608),(78,586),(123,586),(165,612),(174,645)],TEAL,3)
for y in [617,628,644,659]:
 rect(64,y,150,y+3,65)
 rect(72,y-2,133,y,71)
for y in [599,607,666]:rect(75,y,83,y+2,CYAN)
# Containment ribs make the cistern feel attached to the span below.
for x,y in [(472,901),(518,909),(577,909),(629,908),(673,888)]:
 poly([(x-11,y),(x+8,y),(x+3,y+33),(x-8,y+38),(x-13,y+30)],STEEL)
 line([(x-8,y+3),(x-7,y+29)],RUST,2)
# Hanging repairs carry load toward the visual centre without blocking the
# aerial lanes under the machinery.
for x,y,dir in [(203,181,1),(269,271,-1),(340,223,1),(739,218,-1),(818,325,-1),(911,259,-1)]:
 line([(x,y),(x+dir*18,y+12),(x+dir*34,y+12)],TEAL,3)
 rect(min(x,x+dir*10),y-3,max(x,x+dir*10)+1,y+1,AL)
for x,y in [(473,260),(556,265),(515,321)]:
 for k in range(3):
  if x==515:rect(x-8+k*6,y,x-4+k*6,y+3,HONEY)
  else:rect(x,y-8+k*6,x+3,y-4+k*6,HONEY)
# Upper braces frame the launch-side lower gallery; part sizes match GEN.
for x,y in [(193,574),(343,601),(338,737),(151,824),(290,855),(492,952),(811,920),(963,945)]:
 poly([(x,y),(x+41,y),(x+29,y+6),(x+13,y+9),(x+6,y+19),(x,y+20)],RUST)
 rect(x+3,y+1,x+35,y+3,AL)
 for k in range(3):
  rect(x+8+k*7,y+4,x+11+k*7,y+6,TEAL)
# Art frame puts short warm navigation fixtures in negative space without
# obstructing the live pilot. Paired pulses on shortcut, cool on descent.
dist_fast=None
for x,y,m in [(382,462,CYAN),(420,504,CYAN),(403,547,CYAN),(370,612,CYAN),(374,669,CYAN),
 (475,739,CYAN),(541,798,CYAN),(610,802,CYAN),(729,851,CYAN),(807,780,CYAN),(886,708,CYAN),
 (904,645,CYAN),(891,575,CYAN),(874,519,CYAN),(479,357,HONEY),(604,375,HONEY),(746,365,HONEY),(863,386,HONEY)]:
 poly([(x-9,y+5),(x-3,y),(x+8,y),(x+10,y+3),(x+6,y+6),(x-7,y+7)],RUST)
 rect(x-2,y,x+8,y+1,STEEL)
 rect(x,y+1,x+6,y+3,m)
# Recoverable preferred routes; only preserve authored geometry invisible to
# the flight hull at turns. Also establishes clean portal silhouettes.
clear=Image.new('1',(S,S));cd=ImageDraw.Draw(clear)
for route,rr in [(main,22),(fast,21)]:
 cd.line(route,fill=1,width=2*rr+1,joint='curve')
 for x,y in route:cd.ellipse((x-rr,y-rr,x+rr,y+rr),fill=1)
live=np.array(P);live[np.array(clear)]=0
P.paste(Image.fromarray(live))
# Opt-in depth: rear turbines, damp service shadow and still near cable.
def layer0():i=Image.new('L',(S,S));return i,ImageDraw.Draw(i)
BG,b=layer0()
for q in [(-120,317,257,790),(232,405,505,851),(470,338,771,939),(690,400,1081,872)]:
 x,y,z,w=q
 b.rounded_rectangle(q,radius=12,fill=72)
 for v in range(y+11,w-9,54):
  b.rectangle((x+12,v,z-12,v+35),fill=0)
  b.line([(x+12,v+44),(z-14,v+44)],fill=63,width=2)
for x in [49,266,524,788,973]:
 b.line([(x,67),(x+28,376),(x+11,865)],fill=74,width=7)
FG,f=layer0()
for p in [[(0,90),(13,172),(31,253),(23,318)],[(1017,101),(1003,211),(972,296),(1008,348)]]:
 f.line(p,fill=74,width=6,joint="curve")
FX,e=layer0()
for x,y in [(515,241),(120,460),(874,477),(621,846)]:e.ellipse((x-9,y-3,x+9,y+3),fill=77)
def runs(a):
 out=[]; active={}
 for y,row in enumerate(a):
  edges=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]); new={}
  for x,z in zip(edges[:-1],edges[1:]):
   if row[x]:
    k=(int(x),int(z),int(row[x])); new[k]=active.get(k,y)
  for (x,z,m),v in active.items():
   if (x,z,m) not in new:out.append([x,v,z-x,y-v,m])
  active=new
 for (x,z,m),v in active.items():out.append([x,v,z-x,S-v,m])
 return sorted(out,key=lambda q:(q[1],q[0],q[4]))
planes={'play':live,'background':np.array(BG),'effects':np.array(FX),'scripted':np.array(FG)}
dists=distance_transform_edt(live==0)
clearance={}
for k,course in {'descent':main,'high':fast}.items():
 values=[]
 for (x,y),(u,v) in zip(course,course[1:]):
  n=int(math.hypot(u-x,v-y))+1
  for t in np.linspace(0,1,n):
   values.append(dists[round(y+t*(v-y)),round(x+t*(u-x))])
 clearance[k]=float(min(values))
 assert clearance[k]>=17
counts={k:len(runs(a)) for k,a in planes.items()}
assert max(counts.values())<32768
info={'name':'stormwell-crossing','extent':[S,S],'spawn':list(main[0]),'world_x':0,
 'routes':{'descent':main,'high':fast},'minimum_clearance':clearance,
 'source_gen_sha256':hashlib.sha256(raw).hexdigest(),'gen_exact_remaining':int(((native==live)&(native!=0)).sum()),
 'gen_total_occupied':int((native!=0).sum()),'water_initial':int((live==3).sum()),'powder_initial':int((live==2).sum()),
 'rectangles':counts,'planes':{k:runs(a) for k,a in planes.items()},
 'sha':{k:hashlib.sha256(a.astype('<u2').tobytes()).hexdigest() for k,a in planes.items()}}
(R/'sectors'/f"{info['name']}.json").write_text(json.dumps(info,separators=(',',':'))+'\n')
P.save(R/'evidence'/'layout-indexed.png')
print({k:v for k,v in info.items() if k not in ('planes','sha','routes')})
