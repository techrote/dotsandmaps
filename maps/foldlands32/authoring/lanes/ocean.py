"""Chalk Gate to Silent Ocean: hand-shaped native material silhouettes, global x."""
from math import sin, cos, pi
from random import Random

def paint(g):
    B,S,F=g['B'],g['S'],g['F']
    poly,line,oval,box,bez=(g[k] for k in ('poly','line','oval','box','bez'))
    floor,roof=g['floor'],g['roof']
    r=Random(68848)
    a,z=28672,32767
    TAR,OBS,COAL,SLATE,BAS,DARK,AQUA,DEEP=95,101,130,49,100,72,63,129
    CHALK,LIME,STONE,SOFT,PEARL,SAND,EARTH,CLAY,PALE=99,38,40,44,82,39,56,103,121
    TIDE=730
    def clamp(v,lo,hi): return max(lo,min(hi,v))
    def belt(k,pts,base,m):
        if len(pts)>=2: poly(k,pts+[(pts[-1][0],base),(pts[0][0],base)],m)
    def range_x(x,X,step):
        return sorted(set([x,X]+list(range(x,X,step))))
    def smooth(pts,sub=4):
        """Centripetal-like local rounding; no extended cross-lane tangents."""
        out=[]
        for i in range(len(pts)-1):
            A,Bb,C,D=(pts[max(0,i-1)],pts[i],pts[i+1],pts[min(i+2,len(pts)-1)])
            for k in range(sub):
                t=k/sub
                out.append(tuple(.5*(2*b+(-aa+c)*t+(2*aa-5*b+4*c-d)*t*t+(-aa+3*b-3*c+d)*t**3)
                      for aa,b,c,d in zip(A,Bb,C,D)))
        return out+[pts[-1]]
    # Twilight is broad, broken across the horizon by slow, weathered banks.
    # Dark material slabs retain their own quiet, static STRATA texture.
    for Y,m in [(0,OBS),(212,TAR),(390,DEEP),(566,DARK),(TIDE,AQUA),(810,DARK),(905,DEEP)]:
        if Y in (0,TIDE):
            box(B,a+7,Y,z+1,1024,m)
        else:
            amp=11 if Y>TIDE else 19
            pts=[(u,Y+amp*sin(u/535+Y)+6*sin(u/174)*(1 if Y<TIDE else .2)) for u in range_x(a+7,z,27)]
            belt(B,pts,1023,m)
    # Woolly marine cloud banks taper to near-horizontal filaments.
    for x,y,w,h in [(28920,452,400,59),(29490,426,459,38),(30260,410,649,60),(31158,454,355,27),
                    (31795,480,582,42),(32511,500,230,18)]:
        pts=[(u,y-h*(1-abs(2*(u-x)/w-1)**1.8)+sin(u/32)*h*.16) for u in range_x(x,x+w,8)]
        underside=[(u,y+7+sin(pi*(u-x)/w)*11+sin(u/62)*4) for u in range_x(x,x+w,11)]
        poly(B,pts+underside[::-1],DARK)
        for j in range(2):
            p=[(u,y+15+11*j+sin(u/(95+29*j)+j)*4) for u in range_x(x+10+37*j,x+w-11,9)]
            line(B,p,SLATE if j==0 else DEEP,1+j)
    # The horizon holds a few long, discontinuous sea haze beads, not an outline.
    for x,y,w in [(29140,623,343),(29691,641,728),(30598,623,408),(31320,635,322),
                  (31694,639,490),(32448,651,285)]:
        for j in range(3):
            l=w-r.randrange(15,115)
            p=[(u,y+j*9+sin(u/67+j)*3) for u in range_x(x+j*24,x+l,11)]
            line(B,p,SLATE if j==1 else DARK,2+j)
    # Appalled cliffs / offshore limestone stacks: hand-shaped, asymmetric
    # tall massive forms with broad light-facing surfaces and cold lee faces.
    stacks=[
        (29005,625,440,365,[(.0,0),(.08,.19),(.14,.67),(.31,.92),(.42,.94),(.55,1),(.62,.80),(.65,.54),(.80,.44),(.9,.12),(1,0)]),
        (29470,660,318,244,[(0,0),(.11,.12),(.23,.52),(.35,.82),(.47,1),(.53,.91),(.60,.89),(.65,.54),(.87,.13),(1,0)]),
        (29880,695,225,162,[(0,0),(.13,.21),(.27,.66),(.42,.93),(.55,1),(.59,.81),(.68,.52),(.81,.48),(1,0)]),
        (30195,713,219,94,[(0,0),(.22,.27),(.40,.68),(.51,1),(.59,.85),(.72,.71),(.84,.2),(1,0)]),
        (30877,722,190,84,[(0,0),(.14,.22),(.24,.69),(.4,1),(.46,.93),(.50,.72),(.63,.51),(.79,.47),(1,0)]),
        (31120,721,168,51,[(0,0),(.13,.35),(.33,.70),(.49,1),(.62,.83),(.75,.63),(1,0)]),
    ]
    for i,(x,y,w,h,edge) in enumerate(stacks):
        pts=[(x+w*u,y-f*h) for u,f in edge]
        belt(B,smooth(pts),y+41,[SLATE,SLATE,DARK,DARK,DARK,DARK][i])
        face=pts[2:6]
        poly(B,smooth(face)+[(x+w*.58,y+10),(x+w*.32,y+28),(x+w*.23,y-4)],STONE if i<3 else SLATE)
        if i<3:
            line(B,smooth(face),SOFT if i<2 else STONE,5-i)
            for j in range(3,11):
                yy=y-h*(.91-j*.065)
                p=bez((x+w*(.38-j*.009),yy+11),(x+w*.45,yy+19),(x+w*(.56+j*.006),yy),11)
                line(B,p,SLATE if j%3 else LIME,1+(j%4==0))
        # Detached footing shadow/ochre embankment.
        belt(B,[(x-40,y+23),(x+w*.21,y+14),(x+w*.79,y+25),(x+w+65,y+25)],y+44,DARK)
    # Left handoff is intrinsically linked to the actual cave roof/floor.
    # Linings retreat into the geology, not forward over the pilot.
    global_sill=[(u,clamp(floor(u)+9,0,1004)) for u in range_x(a+7,z,8)]
    belt(S,global_sill,1023,OBS)
    for x,X,land in [(a+7,29235,'chalk'),(29235,30375,'dunes'),(30375,31114,'strand'),(31114,z,'sea')]:
        xs=range_x(x,X,6)
        crest=[(u,clamp(floor(u)+9,0,1004)) for u in xs]
        base={'chalk':BAS,'dunes':EARTH,'strand':SLATE,'sea':DEEP}[land]
        low=[(u,min(1022,y+max(0,min(1,(u-x)/143,(X-u)/153))*(44+18*sin(u/227)+5*sin(u/34)))) for u,y in crest]
        poly(S,crest+low[::-1],base)
        if land=='sea':
            for off,amp,m,w in [(17,2,SLATE,4),(38,9,DARK,4),(71,8,OBS,5),(93,10,DARK,2)]:
                line(S,[(u,min(1021,y+off+amp*sin(u/45)+amp*sin(u/109))) for u,y in crest],m,w)
            continue
        for j in range(9 if land=='chalk' else 6):
            m=([DARK,BAS,LIME,STONE,DARK,SLATE,BAS,LIME,EARTH] if land=='chalk'
               else [LIME,SOFT,CLAY,SAND,EARTH,STONE])[j]
            pts=[(u,clamp(y+3+j*9+(j+2)*sin((u-10*j)/51+j*.58)+j*sin(u/17+j*.3),y+1,1020)) for u,y in crest]
            line(S,pts,m,6-j//2)
        for u in range(x+5,X-32,12):
            dx=r.randint(6,44);y=clamp(floor(u)+r.randint(12,76),8,970)
            p=bez((u,y),(u+dx*.43,y+19),(min(X,u+dx),y+r.randint(10,24)),9)
            line(S,p,r.choice([OBS,SLATE,STONE,LIME]) if land=='chalk' else r.choice([EARTH,CLAY,SAND,SOFT]),r.choice((1,1,2,3)))
    # Crack an open geological seam upward into the daylight. Quartz-like
    # facets fade into chalk bladelets rather than looking like structures.
    roof_pts=[]
    for x in range(a+9,29322,7):
        y=roof(x)
        if y is not None and 5<y<995: roof_pts.append((x,y-2))
        elif len(roof_pts)>2: break
    if len(roof_pts)>2:
        poly(S,roof_pts+[(roof_pts[-1][0],0),(roof_pts[0][0],0)],OBS)
        for j in range(8):
            m=[PEARL,SLATE,DARK,LIME,COAL,STONE,BAS,SOFT][j]
            p=[(x,max(0,y-1-6*j+(j+2)*sin(x/27+j))) for x,y in roof_pts]
            line(S,p,m,max(1,5-j//2))
        for x,y in roof_pts[2:-4:2]:
            h=r.randrange(14,66);w=r.randrange(4,19)
            poly(S,[(x-w,y-h),(x-w*.53,y-h*.23),(x,y-5),(x+w*.17,y-h*.51),(x+w*.56,y-h*.90)],r.choice([DEEP,STONE,BAS,LIME]))
            line(S,[(x-w,y-h),(x-w*.53,y-h*.23),(x,y-5)],r.choice([SLATE,DARK,PALE]),1)
    # Wind scarf deposited across the inland view. Irregular anchored dune
    # ridges have long windward slopes and shorter slip faces.
    for i,(x,w,d) in enumerate([(29212,345,65),(29460,297,49),(29735,430,97),(30085,321,72),(30324,351,57),(30656,183,29)]):
        y=min(TIDE+7,floor(x+w*.5)+19)
        edge=[(x,y+37),(x+w*.08,y+29),(x+w*.25,y+8),(x+w*.55,y-d*.53),
              (x+w*.70,y-d),(x+w*.76,y-d*.90),(x+w*.86,y-d*.42),(x+w,y+37)]
        edge=smooth(edge)
        poly(B,edge+[(x+w*.95,min(1023,y+46)),(x+w*.74,min(1023,y+69)),
                     (x+w*.43,min(1023,y+55)),(x,min(1023,y+40))],EARTH)
        poly(B,edge[0:17]+[(x+w*.66,y-d*.65),(x+w*.36,y+26),(x,y+45)],SAND)
        line(B,edge[4:21],SOFT if i%2==0 else LIME,2+i%2)
        for j in range(r.randrange(13,20)):
            u=x+r.randrange(int(w*.14),int(w*.70));v=y+r.randrange(0,max(12,int(d*.55)))
            q=r.randrange(18,max(24,int(w*.30)))
            p=bez((u,v),(u+q*.58,v-13),(min(x+w,u+q),v-18),11)
            line(B,p,r.choice([SAND,LIME,CLAY,EARTH]),r.choice((1,1,1,2)))
    # Face-bound chimneys and wave-scoured pools. Jagged masses remain well
    # behind Play; near glints stay low on the bed.
    for i,(x,w,h) in enumerate([(29094,87,98),(29309,122,134),(29543,76,78),(30117,84,58),(30565,111,57),(30841,130,35)]):
        y=min(914,floor(x)+21)
        path=[(x,y+26),(x+w*.14,y-h*.21),(x+w*.21,y-h*.76),
              (x+w*.45,y-h),(x+w*.51,y-h*.92),(x+w*.69,y-h*.98),(x+w*.70,y-h*.73),
              (x+w*.78,y-h*.49),(x+w*.83,y-h*.34),(x+w,y+31)]
        belt(B,smooth(path),y+49,[BAS,SLATE,STONE,EARTH,SLATE,DARK][i])
        poly(B,path[1:5]+[(x+w*.40,y-h*.32),(x+w*.59,y+1),(x+w*.36,y+37),(x+w*.13,y+34)],
          [STONE,LIME,SOFT,SAND,STONE,SLATE][i])
        for j in range(17):
            u=x+r.randrange(4,w-15);v=y+r.randrange(-int(h*.34),30)
            if u<x+w*.22 and v<y: continue
            line(B,[(u,v),(u+5,v+2),(u+12,v+r.randrange(1,7))],r.choice([SLATE,BAS,STONE,LIME]),1)
    # Whitewater seams become thin and few as coast slips behind the player.
    for x,X,y,contrast in [(30495,31302,726,True),(30928,31723,746,True),
                           (31409,32285,777,False),(31872,32756,754,False),
                           (32295,32759,827,False)]:
        for j in range(6 if contrast else 4):
            sy=y+j*(7 if contrast else 15)
            cur=x+r.randint(5,55)
            while cur<X-18:
                nxt=min(X,cur+r.randrange(24,108))
                p=bez((cur,sy+2*sin(cur/19)),((cur+nxt)/2,sy+2+6*sin(cur/82)),(nxt,sy+2*sin(nxt/19)),13)
                if contrast:
                    line(F,p,SLATE,3)
                    pts=p[2:r.randrange(8,12)]
                    line(F,[(u,v-1) for u,v in pts],PALE if j%3==0 else STONE,1)
                else: line(B,p,[SLATE,DARK,AQUA][j%3],2)
                cur=nxt+r.randint(13,73)
    # Tiny flecks trace swash under the sill, never fill the serene expanse.
    for i in range(146):
        x=r.randrange(30377,31921); y=r.randrange(716,796)
        if abs(y-(727+(x-30400)/27))>r.randrange(5,27): continue
        line(F,[(x,y),(x+r.randrange(2,8),y+r.randrange(0,2))],
             PALE if i%9==0 else [STONE,AQUA,DARK][i%3],1)
    # Bathymetric folds are backlit terrain, native water remains in Play.
    for j in range(8):
        x=31080+j*115; X=min(z,x+r.randrange(297,880))
        p=[(u, min(1005, floor(u)-19-j*6+12*sin(u/89+j)+3*sin(u/19)))
           for u in range_x(x,X,9)]
        line(B,p,[DARK,SLATE,DEEP,BAS][j%4],2+j%3)
