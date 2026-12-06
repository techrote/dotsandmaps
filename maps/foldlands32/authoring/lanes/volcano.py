"""Mount Doom / collapsed caldera, Foldlands32 chainage 16,384–22,527.

Native material cells, visual authority only. No liquid, collision, pixels from
an image reference, or implicit alpha/displacement are added to Play here.
"""
import math
import random

L, R = 16384, 22527
OBSIDIAN, BASALT, TAR, WET, SLATE, COAL, CHAR = 101,100,95,60,49,27,90
IRON, OXIDE, CINDER, COPPER, VERD, SILICA, SULFUR, SILT = 117,29,116,53,54,122,126,103

def paint(g):
    poly,line,oval,floor=(g[k] for k in ("poly","line","oval","floor"))
    B,S,F=(g[k] for k in ("B","S","F"))
    rng=random.Random(93802717)

    def sample(knots, step=13, amp=0, phase=0):
        result=[]
        for (x,y),(xx,yy) in zip(knots,knots[1:]):
            for at in range(x,xx,step):
                t=(at-x)/(xx-x)
                # Preserve distinctive hand-set junctions (especially the crater shoulders).
                r=amp*math.sin(math.pi*t)*(.50*math.sin(at/24+phase)+.26*math.sin(at/7+phase)+.24*math.sin(at/53))
                result.append((at,round(y+(yy-y)*t+r)))
        return result+[knots[-1]]

    def closed_stone(k, pts, mat, bottom=1016):
        poly(k,[*pts,(pts[-1][0],bottom),(pts[0][0],bottom)],mat)

    def strip(k, pts, widths, mat):
        top=list(pts)
        if isinstance(widths,(float,int)):
            widths=[widths]*len(top)
        poly(k,top+[(x,round(y+w)) for (x,y),w in reversed(list(zip(top,widths)))],mat)

    # Widely separated shoulder shapes: short fractured shoulder on the west,
    # high two-spired remnant at centre, and a deeply slumped east flank.
    rim=sample([(L+37,730),(16540,679),(16816,629),(17078,592),(17370,533),
       (17611,510),(17868,438),(18062,347),(18280,264),
       (18400,211),(18514,247),(18635,207),(18715,218),(18807,295),
       (18857,344),(18963,374),(19049,408),(19117,391),(19182,385),
       (19242,327),(19324,295),(19412,317),(19495,385),(19632,413),
       (19790,472),(19980,526),(20186,591),(20442,650),(20758,717),
       (20915,741),(21108,775),(21361,805),(21465,837),(21507,1009)],10,18,1)
    far=sample([(L+24,709),(16502,666),(16778,581),(16921,489),(17101,527),
      (17240,437),(17438,454),(17578,362),(17716,411),(17928,379),
      (18253,457),(18619,394),(18800,502),(19301,485),(19719,555),
      (19906,446),(19994,407),(20075,454),(20203,348),(20319,335),
      (20442,438),(20582,487),(20764,435),(20916,470),(21082,508),
      (21239,448),(21378,499),(21555,473),(21787,544),(21941,569),
      (22062,521),(22140,553),(22291,520),(22472,590),(R-35,742)],16,11,16)
    closed_stone(B,far,SLATE,1017)
    strip(B,far,[2+round(8*(.5+.5*math.sin(x/135))) for x,y in far],IRON)
    closed_stone(B,[(x,y+21+round(5*math.sin(x/91))) for x,y in far],WET,1018)
    closed_stone(S,rim,OBSIDIAN,1018)

    # Internal facets keep laminae from reading as a single repeating contour.
    # The core cladding is broken into irregularly spaced slabs and gullies.
    west=[[(17224,584),(17765,490),(18104,356),(18400,212),(18385,306),(18137,462),
       (17956,510),(17836,554),(17700,571),(17605,613),(17308,654)],
      [(17712,663),(18149,512),(18506,371),(18629,211),(18713,219),(18654,335),
       (18544,433),(18343,491),(18132,599),(17966,631)],
      [(18221,646),(18506,536),(18825,392),(18953,374),(19049,408),(18922,444),
       (18702,513),(18524,572),(18431,629)]]
    east=[[(19232,383),(19331,297),(19404,319),(19475,387),(19618,458),
       (19892,532),(20102,640),(19829,601),(19697,545),(19537,508),(19457,475)],
      [(19420,538),(19506,521),(19624,559),(19764,593),(19812,593),(19906,650),
       (20051,704),(20139,715),(20230,772),(20047,741),(19882,685),(19728,647)],
      [(19827,559),(19977,526),(20202,600),(20459,662),(20742,719),(20881,755),
       (20602,714),(20430,700),(20258,652),(20086,622)]]
    for i,p in enumerate(west+east):
        broken=[]
        for (x,y),(X,Y) in zip(p,p[1:]+p[:1]):
            n=max(1,round(math.hypot(X-x,Y-y)/39))
            for j in range(n):
                t=j/n; shift=math.sin(t*math.pi)*rng.uniform(-7,7)
                broken.append((x+t*(X-x),y+t*(Y-y)+shift))
        poly(S,broken,(WET,BASALT,COAL,WET,COAL,BASALT)[i])

    # Hardened scoria below the high skirt is chipped and interrupted;
    # long grey facets would otherwise look like manufactured panels.
    for i in range(176):
        x=rng.randrange(17390,21260)
        ribs=[(17600,612),(18345,467),(18980,498),(19540,511),(20060,635),(20700,762),(21320,854)]
        y=next(y0+(y1-y0)*(x-x0)/(x1-x0) for (x0,y0),(x1,y1) in zip(ribs,ribs[1:]) if x0<=max(17600,x)<x1)
        y+=rng.uniform(-41,47)+2*math.sin(x/31)
        length=rng.uniform(1.8,19.8)
        flow=-.30 if x<18800 else .37
        if i%9==0:
            poly(S,[(x-length*.2,y),(x,y-2),(x+length,y+flow*length),
                (x+length*.23,y+flow*length*.22+2)],COAL)
        else:
            line(S,[(x,y),(x+length*.45,y+flow*length*.45+1),(x+length,y+flow*length)],(WET,CHAR,OBSIDIAN,COAL)[i%4],1)

    # Caldera depression: a shaded fractured spoon rather than a hard round hole.
    lip=sample([(18742,472),(18874,442),(19010,436),(19121,446),(19264,430),
        (19377,445),(19492,482),(19586,516),(19688,544),(19776,589)],9,10,4)
    strip(S,lip,[18+45*math.sin(math.pi*i/(len(lip)-1)) for i in range(len(lip))],CHAR)
    line(S,lip,CINDER,2)
    for a,b,m in [
       ([(17553,628),(17841,573),(18154,489),(18390,364),(18601,295)], 1, CINDER),
       ([(18312,647),(18489,578),(18757,464),(18875,432),(19003,422)], 2, OXIDE),
       ([(18576,603),(18837,513),(18985,479),(19234,476),(19402,457)], 1, COPPER),
       ([(19290,423),(19363,373),(19423,419),(19528,467),(19739,511),(19830,557)], 2, CINDER),
       ([(19668,560),(19882,618),(20110,698),(20256,745),(20503,782),(20704,843)], 1, OXIDE),
       ([(19906,608),(20044,630),(20287,697),(20439,744),(20591,761),(20794,816)], 1, IRON),
       ([(20053,645),(20255,689),(20382,754),(20579,797),(20827,846)], 1, CINDER),
       ([(20411,692),(20563,722),(20763,781),(20933,824),(21150,858),(21345,889)], 1, WET),
    ]:
        line(S,sample(a,7,5,5),m,b)

    # East-side submerged wall recedes to the cave with the natural pool contour;
    # physical water remains the only broad bright band in this pocket.
    shore=sample([(21147,922),(21303,876),(21418,816),(21497,757),(21560,788),
       (21647,803),(21773,857),(21900,883),(22020,865),(22103,828),(22229,808),
       (22315,747),(22402,708),(22442,693),(22491,723),(R-28,819)],9,11,30)
    closed_stone(B,shore,OBSIDIAN,1018)
    strip(B,[(x,y+7) for x,y in shore],[8+int(13*(1+math.sin(x/123))) for x,y in shore],BASALT)
    strip(B,[(x,y+30) for x,y in shore],[6+int(14*(1+math.sin(x/55))) for x,y in shore],WET)
    for i,(a,b) in enumerate([(21383,21512),(21616,21693),(21901,21938),(22146,22261),(22337,22448)]):
        seg=[(x,y+3) for x,y in shore if a<=x<=b]
        if len(seg)>2:
            line(B,seg,VERD if i%2 else CINDER,1)
    for i in range(61):
        x=rng.randrange(21390,22465); y=rng.randrange(819,968)
        if x<22460 and y<floor(x)-7:
            n=rng.randrange(2,13)
            line(B,[(x-n,y+3),(x,y),(x+n,y+1)],(BASALT,WET,VERD,COAL)[i%4],1)

    # Streams of dark oxidized glass: forked, nonuniform, aligned downhill
    # from a few loci rather than vertically wallpapering the cone.
    families=[(17430,623,18084,480,-1),(17901,574,18564,300,-1),
       (18421,604,18963,450,-1),(19366,453,20074,714,1),
       (19749,567,20738,811,1),(20383,715,21330,914,1)]
    for index,(ax,ay,bx,by,v) in enumerate(families):
        for j in range(28):
            a=rng.uniform(.12,.86)
            x=ax+(bx-ax)*a; y=ay+(by-ay)*a+rng.uniform(-25,37)
            dx=rng.uniform(10,54); dy=dx*rng.uniform(.18,.53)*v
            line(S,[(x,y),(x+dx*.4,y+dy*.3+rng.uniform(-4,4)),(x+dx,y+dy)],
              (COAL,BASALT,CINDER,WET,IRON,OBSIDIAN)[(index+j)%6],1)
            # Eye catches painted mineral oxidation only locally, not glowing stripes end to end.
            if j%9==0:
                line(S,[(x+dx*.5,y+dy*.5+2),(x+dx*.73,y+dy*.9),(x+dx*.85,y+dy*1.08)],
                  OXIDE if index%2 else COPPER,1)

    # Foreground stays sparse and traces actual Play terrain instead of
    # obscuring the wing or placing fake ledges across the corridor.
    for a,b,dy in [(16553,16748,7),(16902,17187,10),(17600,17933,8),
      (18112,18405,6),(18815,19046,9),(19622,20003,9),(20300,20444,7),
      (20736,20950,10),(21122,21296,6),(22426,R-45,7)]:
        pts=[(x,max(1,min(1000,floor(x)+dy+round(2*math.sin(x/18))))) for x in range(a,b,7)]
        if len(pts)>2:
            strip(F,pts,[1+int(4*math.sin(math.pi*i/(len(pts)-1))) for i in range(len(pts))],OBSIDIAN)
            for i in (4,10,16,23):
                if i+4>=len(pts):continue
                line(F,[(x,y-1) for x,y in pts[i:i+4]],CINDER if i==10 else IRON,1)
    for x,y,sc,m in [(18591,319,1.1,COPPER),(18870,423,.7,OXIDE),(19342,426,1,COPPER),
      (19745,529,.5,SULFUR),(20053,665,.65,OXIDE),(20535,765,.7,OXIDE),(20841,823,.45,VERD)]:
        for i in range(14):
            t=rng.uniform(-18,18)*sc; s=rng.uniform(-8,8)*sc
            if i%3==0:
                line(S,[(x+t,y+s),(x+t+2+sc,y+s+1)],m,1)
            else:
                line(S,[(x+t,y+s),(x+t+3*sc,y+s+2*sc)],COAL,1)
