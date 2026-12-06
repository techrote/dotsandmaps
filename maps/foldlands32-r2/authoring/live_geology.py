"""Native deposits and Play-side rock morphology. This is not a rendered texture."""
from math import sin,cos,pi,ceil
import random
import numpy as np
from PIL import Image

# Each basin has a deliberately chosen center and radius. Search only locally
# for a real saddle, and use natural Play banks, never vertical invisible dams.
LAKES={
0:[(388,118,3,24),(1248,207,3,56),(1775,136,3,24)],
1:[(650,243,3,78),(1470,191,3,53),(1795,127,3,35)],
2:[(1070,184,3,40),(1770,124,24,29)],
3:[(1033,163,3,42),(1822,110,24,21)],
4:[(1107,183,24,44),(1710,142,3,32)],
5:[(1035,160,3,41),(574,105,24,24)],
6:[(351,133,3,37),(1390,140,3,30)],
7:[(925,200,3,47),(1740,157,3,40)],
8:[(233,125,3,30),(1575,197,8,44)],
9:[(926,260,8,54),(1758,126,8,28)],
10:[(358,122,3,42),(1320,380,3,186)],
11:[(645,290,24,110),(1518,80,3,32),(1692,65,3,25)],
12:[(1110,268,3,100),(352,145,24,40)],
13:[(365,143,24,52),(1425,160,3,37)],
14:[(879,126,3,37),(221,110,24,20)],
15:[],
}
SLIDES={
0:[(470,135,2,35),(929,118,2,23),(1710,170,2,49)],
1:[(287,155,2,55),(936,169,2,43),(1670,135,2,56)],
2:[(320,224,2,74),(824,199,2,67),(1414,200,2,82),(1840,115,2,52)],
3:[(249,171,2,48),(684,170,2,62),(1284,176,2,54),(1662,144,2,60)],
4:[(397,175,2,61),(932,144,2,60),(1440,162,2,63),(1866,99,2,54)],
5:[(545,155,2,57),(900,141,2,48),(1479,139,2,59)],
6:[(404,140,2,56),(931,129,2,75),(1642,137,2,51)],
7:[(335,206,14,70),(1110,173,2,61),(1664,196,2,65)],
8:[(475,134,2,58),(984,150,2,70),(1312,174,2,65)],
9:[(386,167,2,51),(1480,178,2,63),(1905,103,2,45)],
10:[(299,144,2,54),(599,134,2,55),(2012,29,2,33)],
11:[(266,164,2,46),(1144,165,2,52),(1780,136,2,59)],
12:[(382,140,2,52),(896,133,2,63),(1470,155,2,65)],
13:[(253,119,2,49),(854,182,2,56),(1681,149,2,59)],
14:[(400,196,2,58),(1217,138,2,65),(1701,190,2,63)],
15:[(514,220,2,17),(1370,230,2,20)],
}
ACTIVE={2,3,8,14,23,24}
def apply(g):
 W,H,Q=g['W'],g['H'],g['Q']; P=g['P']; plan=g['planes']; floor=g['floor']; roof=g['roof']
 a=np.array(plan[P]); rnd=random.Random(5548)
 # Preserve the continent's existing ground, clear legacy inland deposits
 # so leftovers cannot make duplicate artificial-looking bars.
 # Reset inland liquid sketch. The main pool is separately rebuilt from
 # its real bed at a fixed hydraulic head, not retained as an x-clipped slab.
 prior=a[:,0:30571]
 prior[np.isin(prior,[2,3,8,14,23,24])]=0
 def top(x):
  f=int(round(floor(x)))
  return next((i for i in range(max(0,f-20),min(H,f+32)) if int(a[i,x]) not in {0,*ACTIVE}), min(H-1,f))
 def ceiling(x):return roof(x)
 def available(x,y,stop,m):
  if y>=stop: return
  yy=max(0,y)
  patch=a[yy:stop,x]
  patch[patch==0]=m
 deposits={}
 for j in range(16):
  shifted=j*Q; sites=[]
  for mid,rad,m,dep in LAKES[j]:
   x0=max(138,mid-rad);x1=min(Q-44,mid+rad)
   main_pool=j==10 and mid==1320
   if main_pool:
    # Locate actual drawable shores, not ends of an arbitrary source crop.
    level=800
    x0=mid
    while x0>14 and top(shifted+x0)>level:x0-=1
    x1=mid
    while x1<Q-16 and top(shifted+x1)>level:x1+=1
   nodes=np.asarray([top(x+shifted) for x in range(x0,x1+1)])
   left,right=int(nodes[0]),int(nodes[-1])
   bottom=int(nodes.max())
   # Pool lies below both exterior spill points. Shallow fringe may drain
   # down a steep side, but never ray-paint a rectangle suspended in air.
   level=max(left+5,right+5,bottom-dep)
   if main_pool:level=800
   # If the nominal basin has no two-sided lip, it becomes a tapered
   # seep stuck to its slope instead of an impossible dammed reservoir.
   seep=(bottom-level)<9
   # Rocky edge dots and current erosion around the waterline are rooted
   # and keep the defined canopy/flight airspace unblocked.
   before=int(np.sum(np.isin(a[:,shifted+x0:shifted+x1+1],list(ACTIVE))))
   for c,f in zip(range(x0,x1+1),nodes):
    t=(c-x0)/max(1,x1-x0)
    span=(sin(pi*t)**.87)
    ht=round((dep*.67 if not seep else min(22,dep))*span)
    wav=round(1.4*sin(c/57)+.8*cos(c/19))
    y=(max(int(f)-ht, level+wav) if not seep else int(f)-ht)
    if main_pool:y=level+round(.8*sin(c/69))
    if ceiling(shifted+c) is not None:y=max(y,round(ceiling(shifted+c)+106))
    available(shifted+c,y,int(f),m)
   after=int(np.sum(np.isin(a[:,shifted+x0:shifted+x1+1],list(ACTIVE))))
   sites.append({"material":m,"range":[x0,x1],"dominant_form":"slope seep" if seep else "basin","cells_added":after-before})
  for mid,rad,m,dep in SLIDES[j]:
   x0=max(160,mid-rad);x1=min(Q-34,mid+rad); sitesize=0
   for c in range(x0,x1+1):
    t=(c-x0)/max(1,x1-x0)
    # Coarse granules are concentrated into three uneven lobes and
    # run from natural ridges into the nearby trough as real powder.
    height=round(dep*(sin(pi*t)**1.48)*(.60+.23*sin(c/44)+.09*sin(c/17)))
    if j==3:
     # Native capture showed uninterrupted gold blankets. Break exposed
     # fingers of bedrock through the steeper heads, retain downstream toes.
     notch=max((max(0,1-abs(c-r)/w) for r,w in [(591,21),(712,25),(1593,23),(1682,31)]),default=0)
     toe=sum(max(0,1-abs(c-r)/w) for r,w in [(776,35),(1748,27)])
     height=max(0,round(height*(1-.93*notch)+13*toe))
    x=c+shifted; foot=top(x)
    fresh=max(22,ceil(g["safe_top"](x)+8))
    cap=int(ceiling(x)+96) if ceiling(x) is not None else 0
    if j==15:
     # On the sea floor, carve the loose sand into the solid bed rather
     # than replacing the 500k-cell sea with a second suspension above it.
     if height and 765<foot<H-3:
      if np.any(a[foot:foot+min(9,height),x]!=0):
       a[foot:foot+min(9,height),x]=m
       sitesize+=min(9,height)
     continue
    y=max(fresh,cap,foot-height)
    if y<foot:
     sitesize+=int(np.sum(a[y:foot,x]==0))
     available(x,y,foot,m)
   sites.append({"material":m,"range":[x0,x1],"dominant_form":"rooted scree / dune" if j!=15 else "submerged mobile banks","cells_added":sitesize})
  deposits[j]=sites
 # Native eye-level outcrops: flaked hard strata below the contour and
 # small cap rocks that never enter the clear route. No large masonry texture.
 shelves=[
 (0,395,158,109),(1,489,139,56),(2,380,177,39),(3,542,166,103),(4,997,219,49),
 (5,431,154,40),(6,985,142,49),(7,584,213,100),(8,918,132,101),(9,471,180,65),
 (10,984,115,100),(14,606,143,38),(15,389,240,49)]
 for j,x0,rad,m in shelves:
  base=j*Q
  coords=[(u+base,top(u+base)) for u in range(max(130,x0-rad),min(Q-40,x0+rad),3)]
  if not coords:continue
  # Build a waveform hugging the original terrain, clipped by actual
  # collision envelope and undersea grain/water inventory.
  for k,(x,f) in enumerate(coords):
   p=k/(max(1,len(coords)-1))
   ext=round(9*(sin(pi*p)**2)*(1+sin(x/29)*.6))
   if j==15:ext=0
   for t in range(x,min(W,x+3)):
    if ext and f-ext>g['safe_top'](t)+12:
     for y in range(int(f-ext),int(f)):
      if a[y,t]==0:a[y,t]=m
    off=int(9+9*sin(t/45.3)+3*sin(t/13.3))
    y=int(top(t)+max(4,off))
    for z in range(y,min(H,y+2)):
     if a[z,t] not in {0,*ACTIVE}:a[z,t]=m if z%3 else 49
 # The old open-ocean picture showed three almost uniform fields.
 # Transfer the natural shelf texture into two genuine Play reef teeth,
 # keep the far end open, and maintain a clear approach above both.
 for mid, half, brink, reach in [(488,70,715,9),(963,57,732,13),(1210,45,758,7)]:
  xmid=15*Q+mid
  for xx in range(xmid-half,xmid+half+1):
   n=(xx-xmid)/half
   foot=top(xx)
   bump=brink+36*abs(n)**1.67+19*abs(n)**3+7*sin(xx/18)
   y=max(ceil(g["safe_top"](xx)+20),round(bump+(foot-bump)*abs(n)**1.31))
   if y>=foot:continue
   arr=a[y:foot,xx]
   arr[(arr==0)|(arr==3)|(arr==2)]=49
   # Broken erosion terraces and a native narrow salt-rich rim.
   for k in range(4):
    yt=round(y+3+17*k+2*sin(xx/23+k))
    if y<=yt<foot and (xx//(17+k)+k)%6!=4:
     a[yt:min(foot,yt+2),xx]=[38,61,40,106][k]
 plan[P].paste(Image.fromarray(a),(0,0))
 g['deposits']=deposits
