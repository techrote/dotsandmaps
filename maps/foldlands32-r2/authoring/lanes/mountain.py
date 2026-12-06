"""Mountain Watch: hand-authored masses and contour-following stone. No Play writes."""
from bisect import bisect_right
from math import sin, pi
from random import Random

X0, X1 = 10240, 16384
STONE, GRANITE, SLATE, PACK, RED, ROCK = 13, 40, 49, 56, 103, 100
DARK, LEAD, DOLO, TAN, PALE, SNOW, ASH, OBS = 72, 51, 38, 109, 105, 105, 60, 101

# In local x: western scarp / broad coronet / slumped slab / moraine
# upland / raised east saddle / black foothill. Each horizon is independent.
FAR = [(0,746),(220,625),(487,512),(720,508),(1000,437),(1207,448),
       (1449,296),(1528,174),(1578,148),(1646,165),(1727,242),(1843,265),
       (1958,192),(2022,198),(2122,269),(2245,286),(2386,392),(2549,352),
       (2619,279),(2760,228),(2927,242),(3219,396),(3351,428),(3535,475),
       (3765,420),(3918,427),(4229,331),(4392,321),(4564,215),(4682,217),
       (4734,263),(4919,292),(5116,457),(5301,479),(5512,500),(5664,580),
       (5800,567),(5985,594),(6143,704)]
MIDDLE = [(0,848),(197,785),(316,739),(438,622),(610,626),(780,549),
          (871,543),(1104,442),(1283,486),(1417,474),(1511,398),(1648,318),
          (1718,329),(1837,411),(1956,434),(2077,419),(2296,502),(2407,509),
          (2572,452),(2774,339),(2884,332),(2934,309),(3117,380),(3232,494),
          (3538,561),(3705,587),(3934,535),(4091,550),(4281,525),(4448,427),
          (4582,410),(4661,424),(4751,386),(4811,418),(5012,499),(5228,547),
          (5361,606),(5590,643),(5721,607),(5941,678),(6143,799)]
CLOSE = [(0,900),(171,855),(389,786),(592,771),(795,717),(950,702),(1070,676),
         (1210,694),(1444,598),(1615,605),(1742,542),(1824,571),(1976,649),
         (2174,628),(2353,663),(2512,659),(2676,631),(2864,559),(3001,541),
         (3175,629),(3375,676),(3566,715),(3740,714),(3889,676),(4080,702),
         (4281,636),(4455,617),(4578,534),(4704,510),(4758,537),(4870,599),
         (5055,641),(5220,711),(5530,755),(5710,743),(5907,797),(6143,878)]

def paint(g):
    r = Random(620429)
    def poly(k,points,material):
        g['poly'](g[k],points,material)
    def line(k,points,material,width=1):
        g['line'](g[k],points,material,width)
    def terrain(x):
        return int(g['floor'](max(X0,min(X1-1,x))))
    def ridge(knots, n, scale):
        ks=[v[0] for v in knots]
        out=[]
        for q in range(X1-X0):
            i=max(0,min(len(ks)-2,bisect_right(ks,q)-1))
            a,y=knots[i]; b,z=knots[i+1]; u=(q-a)/(b-a)
            # Fixed microchips and asymmetric broad rubs, no mirror symmetry.
            wave=scale*(.49*sin(q/(43+n*3)+n)+.26*sin(q/13+n)+.16*sin(q/5+n))
            taper=min(1,q/120,(6143-q)/120)
            out.append(round(y+(z-y)*u+wave*taper))
        return out

    f=ridge(FAR,3,14); s=ridge(MIDDLE,1,14); c=ridge(CLOSE,2,11)
    def y_at(arr,x): return arr[max(0,min(len(arr)-1,x-X0))]
    def face(k, h, color, start=0, end=6143):
        x0,x1=X0+start,X0+end
        pts=[(x,h[x-X0]) for x in range(x0,x1,4)]
        pts.append((x1,h[end]))
        poly(k,pts+[(x1,1023),(x0,1023)],color)

    face('B',f,STONE)
    # Cold steep fractures, each with a deliberately different lee direction.
    for a,b,pivot,d,light in ((210,1350,1130,288,SLATE),(1280,2130,1655,471,SLATE),
            (1982,2677,2256,265,SLATE),(2603,3305,2766,360,SLATE),
            (3330,4290,3918,330,SLATE),(4201,5139,4653,445,SLATE),(5180,6090,5522,221,SLATE)):
        x0,x1,xp=(X0+q for q in (a,b,pivot))
        h=lambda x:y_at(f,x)
        poly('B',[(x,h(x)+7) for x in range(x0,x1,15)]+[(x1,h(x1)+7),
             (xp+min(164,(b-pivot)//2),min(975,h(xp)+d-36)),
             (xp-45,min(985,h(xp)+d)),(x0,h(x0)+136)],light)
    # Restrained pale headstock, not a white cap pasted on every peak.
    for a,b,stroke in [(1390,1880,PALE),(1951,2060,DOLO),(2725,3027,PALE),(4507,4809,PALE)]:
        for j in range(4):
            vals=[]
            for q in range(a+j*9,b-j*14,9):
                v=f[q]+6+9*j+round((j+2)*sin(q/(22+3*j)))
                vals.append((X0+q,v))
            line('B',vals,stroke if j<2 else DOLO,2 if j<2 else 1)
    # Fold geometry: geologic contact curves drift both vertically and sidewise;
    # each polyline pair is a variable-thickness ribbon beneath the slope.
    def ribbons(key,h,a,b,count,inks,seed):
        v=Random(seed)
        for i in range(count):
            lo=a+v.randrange(0,max(1,(b-a)//5)); hi=b-v.randrange(0,max(1,(b-a)//5))
            if hi-lo<18: continue
            mid=lo+(hi-lo)*v.uniform(.25,.75)
            tilt=v.uniform(-66,105); w=v.uniform(12,68); freq=v.uniform(75,176)
            base=v.uniform(12,165)+i*2; width=v.randrange(3,10)
            pts=[]; lay=[]
            for q in range(lo,hi+1,7):
                p=(q-lo)/(hi-lo); arch=sin(p*pi)
                yy=max(h[q]+5, h[q]*.62+h[round(mid)]*.38+base+
                       tilt*(p-.5)+w*sin(q/freq+seed)*arch)
                d=max(1,round((width+2*sin(q/27+i))*arch))
                pts.append((X0+q,round(yy))); lay.append((X0+q,round(yy)+d))
            m=inks[i%len(inks)]
            poly(key,pts+lay[::-1],m)
            if i%3==0: line(key,pts,LEAD if m!=LEAD else ROCK,1)

    # Older quartz sheets are richer near major snapped shoulders. These
    # bends cross a broad face, not simply the immediate silhouette.
    for i,(lo,hi) in enumerate([(650,1480),(1280,2040),(1942,2530),
        (2570,3240),(3750,4540),(4350,5012),(5070,5928)]):
        ribbons('B',f,lo,hi,9,(SLATE,LEAD,DARK,STONE,LEAD,ROCK),1906+i)
    # Upper snow survives in a small number of lee drainages cut across the
    # coronet and re-entrant; taper slivers down irregular rock facets.
    for a,b,depth,m in [(1490,1553,112,SNOW),(1556,1603,67,DOLO),
                        (1602,1665,89,STONE),(1675,1738,58,DOLO),
                        (2781,2860,82,DOLO),(4518,4581,108,SNOW),
                        (4622,4667,71,DOLO),(4693,4730,59,STONE)]:
        v=(a+b)//2
        crest=[(X0+x,f[x]+3) for x in range(a,b,5)]+[(X0+b,f[b]+3)]
        tip=(X0+v+18,f[v]+depth)
        poly('B',crest+[(tip[0]+6,tip[1]-9),tip,(X0+v-9,f[v]+33)],m)
        h=f[a]+8
        line('B',[(X0+a,h),(X0+v-10,h+29),(X0+v+5,h+55),(tip[0]-3,tip[1]-5)],LEAD,2)

    face('S',s,ROCK)
    for a,b,pivot in [(20,1200,880),(1084,2280,1687),(2190,3260,2834),
                      (3200,4140,3743),(4070,5220,4720),(5170,6143,5612)]:
        x0,x1,xt=(X0+q for q in (a,b,pivot))
        h=lambda x:y_at(s,x)
        poly('S',[(x,h(x)+1) for x in range(x0,x1,14)]+[(x1,h(x1)+1),
          (min(x1,xt+216),min(1003,h(xt)+393)),(max(x0,xt-240),min(1001,h(xt)+345)),(x0,h(x0)+68)],
          GRANITE if a<1100 else SLATE)
    for i,(a,b) in enumerate([(20,1084),(864,1744),(1590,2420),(2220,3129),(2840,3482),
                              (3370,4178),(4020,4990),(4755,5492),(5420,6120)]):
        ribbons('S',s,a,b,10,(PACK,TAN,RED,DOLO,LEAD,PACK) if i<2 else (DARK,SLATE,LEAD,DOLO,ROCK,SLATE),1149+i)
    # Angular gullies incised down-gradient; highlight only one exposed lip.
    for i in range(65):
        q=r.randrange(180,5985)
        y=s[q]+r.randrange(16,92)
        dx=r.randrange(30,160)*(1 if i%4 else -1)
        length=r.randrange(38,169)
        pts=[(X0+q+(dx*j)//6+r.randrange(-2,3),y+(length*j)//6+r.randrange(-3,3)) for j in range(7)]
        pts=[(max(X0,min(X1-1,x)),min(1018,z)) for x,z in pts]
        line('S',pts,DARK,r.randrange(1,4))
        if i%3==0: line('S',[(x+1 if x<X1-1 else x,z+2) for x,z in pts[1:5]],GRANITE,1)

    # Near art never writes above the ridgeline, nor onto live ground. Oceanic
    # void in the saddle remains quiet rather than filled by repeated noise.
    for i,(a,b) in enumerate([(150,1110),(940,1970),(1980,2675),(2680,3320),(4010,4848),(4850,6084)]):
        pts=[]; base=[]
        for q in range(a,b,6):
            x=X0+q; y=c[q]; floor=terrain(x)
            # Some ridge faces meet the real surface; some show as airy volumes.
            z=max(y+1,min(1020,floor+18))
            if not pts: z=y
            pts.append((x,y));base.append((x,z))
        if base:base[-1]=pts[-1]
        poly('F',pts+base[::-1],PACK if i==0 else (DARK if i in (2,4,5) else SLATE))
        ribbons('F',c,a+12,b-13,6,(TAN,RED,DOLO,PACK) if i==0 else (LEAD,ROCK,SLATE,DOLO,DARK),621+i)

    # Talus grains clustered on three geology-dependent runouts (not a texture
    # over the whole screen); build tall-to-fine rhythm towards their toes.
    fans=[(720,1130,19),(1820,2286,36),(2930,3340,22),(4757,5217,47)]
    for j,(a,b,drop) in enumerate(fans):
        for k in range(215):
            q=r.randrange(a,b); p=(q-a)/(b-a)
            x=X0+q; y=c[q]+drop+int(r.triangular(0,87,24)+29*p)
            if y+4>=terrain(x) or y>990:continue
            m=((DOLO,TAN,GRANITE,ROCK,PACK) if j==0 else (DOLO,LEAD,GRANITE,SLATE,PALE))[r.randrange(5)]
            width=2+int(9*(1-p)*r.random())
            poly('F',[(x,y+1),(x+width//2,y-2),(x+width,y+1),(x+width//2,y+3)],m)
    # Sparse scratches catch light where sheets turn toward the saddle.
    for i in range(215):
        q=r.randrange(316,5819)
        h=s[q]
        y=h+r.randrange(15,152)
        if y>min(c[q]+8,947):continue
        x=X0+q; width=r.randrange(2,19)
        line('S',[(x,y),(x+width//2,y+1+r.randrange(0,3)),(x+width,y+4)],DOLO if i%4==0 else ROCK,1)
