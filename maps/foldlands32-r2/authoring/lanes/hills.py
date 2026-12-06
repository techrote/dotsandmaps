"""Larkfold: original decoration for the western 4096 cells."""
from math import sin,cos,pi
from random import Random
PLANT,EARTH,MOSS,OLD,OAK,DRIFT=11,56,97,42,83,88
CLAY,LOAM,CHALK,SANDSTONE,STONE,SLATE,GREEN=103,109,99,39,13,49,54
CHAR,TERRA,CORK=90,48,91
LENSES=[(0,890,112,64,12),(202,1135,176,82,56),(675,1500,151,92,-24),
 (1050,1974,135,56,38),(1624,2570,196,70,-8),(1895,2726,95,92,38),
 (2424,3215,153,62,-28),(2700,3456,118,57,30),(3045,3735,154,63,-53),
 (3420,3904,94,34,-55),(3672,4108,117,36,-61),(3832,4139,65,27,-48)]
GROVES=[
 (248,[(-75,52),(-32,78),(3,111),(28,58),(59,72)]),
 (567,[(-37,61),(-15,75),(20,89),(52,65),(88,62)]),
 (945,[(-60,46),(-27,64),(0,89),(43,76),(76,47)]),
 (1335,[(-71,45),(-33,64),(3,91),(39,65),(91,44)]),
 (1757,[(-112,68),(-68,72),(-18,123),(28,106),(71,75),(128,51)]),
 (2216,[(-67,68),(-32,83),(0,113),(49,90),(93,53)]),
 (2560,[(-48,46),(-16,81),(23,106),(67,75),(102,47)]),
 (2877,[(-64,54),(-14,91),(37,80),(75,42)]),
 (3238,[(-43,42),(-6,74),(43,50)]),
]
def smooth(seq,x):
    for (a,u),(b,v) in zip(seq,seq[1:]):
        if a<=x<=b:
            t=(x-a)/(b-a);t=t*t*(3-2*t)
            return u+(v-u)*t
    return seq[0][1] if x<seq[0][0] else seq[-1][1]

def paint(g):
    B,S,F=[g[k] for k in ('B','S','F')]
    poly,line,oval,bez,floor=[g[k] for k in ('poly','line','oval','bez','floor')]
    rng=Random(178932)
    def prof(a,b,fn,step=11):
        return [(x,fn(x)) for x in range(a,b,step)]+[(b,fn(b))]
    def band(k,up,down,mat):
        poly(k,list(up)+list(reversed(down)),mat)
    def dry(x):
        return smooth([(0,.06),(1200,.12),(1770,.015),(2380,.15),
            (2930,.27),(3310,.45),(3630,.72),(3880,.97),(4094,1)],x)
    # Entirely original low silhouettes, an organic incline across the join.
    bg=[[(0,422),(242,354),(522,407),(857,472),(1288,362),(1603,428),
          (1874,488),(2314,386),(2669,428),(2850,501),(3124,448),(3438,422),
          (3698,488),(3975,469),(4148,532)],
        [(0,518),(282,459),(548,513),(788,566),(1082,492),(1480,454),(1645,524),
         (1935,553),(2240,462),(2508,469),(2697,549),(2976,582),(3279,531),
         (3543,482),(3746,539),(4008,522),(4148,594)]]
    for i,anchors in enumerate(bg):
        def y(x):return smooth(anchors,x)+7*sin(x/112+i)+2.8*sin(x/36)
        a=prof(0,4148,y,14)
        b=[(x,cy+(91 if i else 72)+22*sin(x/208+2*i)) for x,cy in a]
        b[-1]=a[-1]
        band(B,a,b,SLATE if i==0 else EARTH)
        for offset,ink in [(4,CLAY),(12,GREEN if i==0 else STONE),(24,LOAM)]:
            for p,q in [(8,575),(694,1181),(1288,1718),(1900,2344),(2517,2812),(2986,3370),(3518,3951),(4023,4137)]:
                line(B,prof(p,q,lambda x:y(x)+offset+2.2*sin(x/36+offset),13),ink,1)
    # Pinched and independently folded buried lenses; exposed material bands
    # run lengthwise in their formation instead of independent noisy cells.
    for i,(a,b,depth,amp,lean) in enumerate(LENSES):
        wet=(a+b)/2<3350
        pal=(LOAM,EARTH,CLAY,CORK,STONE) if wet else (EARTH,CLAY,SANDSTONE,TERRA,CHALK)
        def y(x):
            t=(x-a)/(b-a)
            return floor(x)+depth+amp*sin(t*pi*1.2)+lean*sin(t*pi*.82)+4.4*sin(x/61)
        for j,kk in enumerate((-.72,-.38,-.07,.30,.55)):
            def yy(x):
                t=(x-a)/(b-a); pinch=max(0,sin(pi*t))
                return y(x)+kk*88*pinch + 3*sin(x/(49+5*j)+j)
            top=prof(a,b,yy,13)
            bot=[(x,min(1023,cy+max(1,(7+j*3)*sin(pi*(x-a)/(b-a))))) for x,cy in top]
            band(S,top,bot,pal[(j+i)%len(pal)])
            if j in (1,4) and i%2:
                p=a+int((b-a)*(.13+.05*j));q=b-int((b-a)*.20)
                line(S,prof(p,q,lambda x:yy(x)+5+.016*(x-p),12),pal[-1],1)
        for j in range(5):
            x=rng.randrange(a+35,b-34);cy=y(x)+rng.randrange(-15,22);n=rng.randrange(20,84)
            line(S,bez((x,cy),(x+n*.50,cy-5),(min(b,x+n),cy+5),10),pal[j],1)
    # Seen above the physical lip: three rear slopes divided by low moist
    # troughs. They terminate above the playing surface, not at a tile edge.
    for i,(a,b,depth,span) in enumerate([(0,604,73,38),(273,1008,123,22),
      (642,1375,87,49),(1139,1921,87,-31),(1617,2350,146,30),
      (2205,2756,120,-38),(2541,3230,106,43),(2940,3473,102,-38),
      (3434,3822,111,-57),(3693,4148,120,-56)]):
        wet=b<3550
        def hood(x):
            t=(x-a)/(b-a)
            f=sin(pi*t)**.81
            return floor(x)-(depth+span*(t-.50))*f+sin(x/38)*4*f
        top=prof(a,b,hood,9)
        base=prof(a,b,lambda x:floor(x)+2,9)
        band(B,top,base,EARTH if wet else CLAY)
        for j in range(5):
            def path(x):
                t=(x-a)/(b-a)
                w=(.16+j*.124)*sin(pi*t)
                return hood(x)+w*(floor(x)-hood(x))+3*sin(x/50+j+1)
            p=a+10+j*8;q=b-18-j*7
            above=prof(p,q,path,10); below=[(x,y+2+(j*2%5)*sin(pi*(x-p)/(q-p))) for x,y in above]
            band(B,above,below,(LOAM,CLAY,EARTH,OLD,STONE)[j] if wet else (EARTH,CHALK,TERRA,SANDSTONE,TERRA)[j])
        if wet:
            for j in range(8):
                x=a+(b-a)*(.22+.074*j);y=hood(x);h=5+(2*j+i)%11
                line(B,bez((x,y+3),(x+3,y-h*.55),(x+5,y-h),8),OLD,2)
        else:
            for j in range(7):
                x=a+(b-a)*(.17+.10*j); y=hood(x)
                line(B,[(x-7,y+12),(x,y+16),(x-2,y+26),(x+6,y+36)],EARTH,2)
    def tree(k,x,y,h,i):
        bend=(-1 if i%5==0 else 1)*(5+i%9);w=max(2,h*.075)
        poly(k,[(x-w,y+6),(x-w*.5,y-h*.34),(x+bend,y-h*.81),
                (x+bend+w*.45,y-h*.67),(x+w,y+5)],OAK if k==B else EARTH)
        for s in [-1,1]:
            to=(x+bend+s*h*.24,y-h*(.77 if s<0 else .65))
            line(k,bez((x,y-h*.24),(x+bend*.6,y-h*.5),to,8),OAK,2)
        for j,(u,v,s) in enumerate([(-.22,.69,.32),(.21,.70,.29),(-.10,.86,.33),(.12,.91,.30),(-.02,1.00,.21),(0,.80,.34)]):
            a=x+bend+u*h;b=y-v*h;r=s*h
            edge=[(a+r*cos(t*pi/6)*(1+.095*sin(t*2+i)),b+.51*r*sin(t*pi/6)) for t in range(12)]
            poly(k,edge,OLD if j%2 or k==B else MOSS)
            if k==S and j in (1,3,5):
                line(k,bez((a-r*.55,b-4),(a-r*.02,b-r*.29),(a+r*.54,b-4),9),PLANT,2)
                if (j+i)%3==0: line(k,[(a-r*.23,b-r*.24),(a-1,b-r*.28),(a+r*.14,b-r*.22)],GREEN)
        if k==S:
            for j,sgn in enumerate([-1,1,-1]):
                d=h*(.25+.12*j)
                line(S,bez((x+4*sgn,y),(x+sgn*d*.44,y+5+j*5),(x+sgn*d,y+11+j*7),9),OAK if j%2 else DRIFT,2)
    for ni,(center,offsets) in enumerate(GROVES):
        for j,(off,h) in enumerate(offsets):
            x=center+off
            if (j+ni)%4!=0:
                tree(B,x+10+j*5,floor(x)-31-j*4,h*.82,j+ni+2)
            tree(S,x,floor(x)-1,h,j+ni+13)
    for a in range(3,4120,27):
        d=dry(a)
        if rng.random()<.10+.15*d:continue
        b=min(4149,a+rng.randrange(13,48)); wet=rng.random()>d
        def y(x):return floor(x)+1.5*sin(x/7+a*.86)
        u=prof(a,b,lambda x:y(x)-2,4)
        l=prof(a,b,lambda x:y(x)+1+4*sin(pi*(x-a)/(b-a)),4)
        band(S,u,l,rng.choice((MOSS,OLD,PLANT,OLD)) if wet else rng.choice((CLAY,CORK,SANDSTONE,CHALK)))
        if wet:
            for j in range(2+(a%7==0)*2):
                x=rng.uniform(a,b);cy=floor(x);h=rng.uniform(4,11);dr=rng.uniform(3,7)
                line(S,bez((x,cy),(x+dr*.25,cy-h*.65),(x+dr,cy-h),6),PLANT if j%2 else MOSS)
                if j==0:line(S,[(x+dr*.45,cy-h*.58),(x+dr*.82,cy-h*.62),(x+dr*1.45,cy-h*.92)],OLD)
        elif a>3450:
            x=(a+b)*.5;cy=floor(x)
            line(S,[(x-4,cy-1),(x+2,cy+4),(x-1,cy+9),(x+3,cy+11)],EARTH)
            line(S,[(x+2,cy+4),(x+7,cy+6),(x+10,cy+5)],LOAM)
    # Hand-placed root fans and a suite of increasingly desiccated scrub.
    for x,h in [(113,29),(714,23),(1217,25),(1511,32),(1996,27),(2326,34),(2797,22),(3133,29),(3477,26),(3734,21),(3928,13)]:
        y=floor(x);p=bez((x,y+5),(x-4,y-h*.5),(x+5,y-h),11)
        line(S,p,CHAR if x>3400 else OAK,3)
        line(S,p[2:-1],DRIFT,1)
        for j,sgn in [(4,1),(5,-1),(7,1)]:
            a,b=p[j];q=(a+sgn*(6+j*.6),b-4-j*.5)
            line(S,bez((a,b),(a+sgn*5,b-1),q,7),OAK)
            if x<3200:oval(S,q[0]-3,q[1]-2,q[0]+4,q[1]+3,MOSS)
    for j,(a,b) in enumerate([(143,203),(862,933),(1440,1500),(2050,2165),(2713,2790),(3070,3110),(3559,3580)]):
        for x in range(a,b,8):
            y=floor(x)+2;h=rng.randrange(9,18)
            line(F,bez((x,y),(x+2,y-h*.67),(x+7+rng.randrange(7),y-h),8),MOSS if j<5 else CORK)
            if x%3==0:line(F,[(x+3,y-4),(x+9,y-9)],OLD)
    for a,b,depth in [(456,614,31),(1038,1173,46),(1559,1681,24),(2063,2161,45),(2493,2662,30)]:
        def y(x):return floor(x)+depth+13*sin((x-a)/(b-a)*pi)
        line(S,prof(a,b,y,7),EARTH,4)
        line(S,prof(a+10,b-8,lambda x:y(x)+2,7),GREEN,1)
