"""Northeast limestone aquifer, fluorite comb, and bleached chalk swallowhole."""
import math
import random

L, E = 22528, 28672
TAR, COAL, OBS, BASALT, CHAR, SLATE, CLAY = 95, 27, 101, 100, 90, 49, 103
VERD, MOSS, MAL, VIOLET, FROST, QUARTZ = 54, 97, 71, 106, 121, 122
SHELL, CHALK, SALT, OCHRE, MARBLE = 38, 99, 106, 39, 98


def paint(g):
    B,S,F = (g[k] for k in ('B','S','F'))
    poly,line,oval = (g[k] for k in ('poly','line','oval'))
    floor,roof = (g[k] for k in ('floor','roof'))
    r = random.Random(300411)
    tau = math.tau

    def under(x):
        ry = roof(int(x))
        if ry is None:
            return 235 + 29*math.sin((x-L)/203) + 19*math.sin(x/117)
        return ry

    def rib(side, x, y, w, h, m0, m1):
        """A tapered scoured fan; thin bifurcations meet the bedrock at angles."""
        endx = x + w
        n = abs(h)
        p = [(x+t*w, y+ h*(math.sin(t*2.07)**1.14)+side*8*t)
             for t in (0,.12,.24,.36,.48,.60,.72,.84,1)]
        poly(B, p+[(endx,y+h*.68+side*8),(x+w*.3,y+h*.14),(x,y)], m0)
        line(B,p[2:],m1,2)
        if n>75:
            line(B,[(u+7,v-side*10) for u,v in p[3:-2]],m0,2)

    def crystal(plane,x,y,h,w,skew,stone,mid,shine):
        """Asymmetric edges terminate at a point, no horizontal faux platform."""
        tip=(x+skew,y+h)
        side=((x-w*.55,y+h*.61),(x+w*.72+skew*.48,y+h*.48))
        ridge=(x+skew*.38+w*.13,y+h*.31)
        poly(plane,[(x-w*.73,y),(x+w*.82,y),side[1],tip,side[0]],stone)
        poly(plane,[ridge,side[1],tip,(x+w*.23,y)],mid)
        line(plane,[ridge,tip],shine,1 if w<17 else 2)
        line(plane,[side[0],(x-w*.39,y+h*.19)],mid,1)

    # The back wall does not fill the sky. Each lens is a shape inset in moss/
    # weathered rock. Long low contrast strata join the lenses where mouths pinch.
    chambers = [
        # clipping span, displacement parameters, paint pigments and pinched lips
        (22618,24656,18,TAR,OBS,SLATE,VERD, 1),
        (24270,26880,-9,TAR,CHAR,SLATE,VIOLET, 2),
        (26600,28600,24,OBS,BASALT,CLAY,CHALK, 3),
    ]
    for a,b,ystep,ground,shale,soft,hint,idx in chambers:
        xs=list(range(a,b,12))+[b]
        amp=[0,112,130,145][idx]
        upper=[];lower=[]
        for x in xs:
            t=(x-a)/(b-a)
            p=math.sin(math.pi*t)**.57
            u0=under(x)
            f=floor(x)
            up=u0 - amp*p + 18*math.sin(x/43) + 10*math.cos(x/128)
            low=f + (65+ystep)*p + 17*math.sin(x/57)
            # At the entrance and final mouth taper below horizon instead of a panel.
            if idx==1:
                up+=170*(max(0,1-5*t)**1.7)
            if idx==3:
                up+=160*(max(0,5*t-4)**1.5)
            upper.append((x,up));lower.append((x,low))
        poly(B,upper+lower[::-1],ground)
        for j in range(3):
            fade=1-j*.11
            u=[(x,y+fade*(22+9*j)+6*math.sin(x/22+j)-14*math.sin(x/111+j)) for x,y in upper]
            f=[(x,y-15-j*13+8*math.sin(x/36+j)-17*math.sin(x/102+j)) for x,y in lower]
            line(B,u,[shale,soft,ground,shale][j],3 if j==0 else 2)
            line(B,f,[shale,shale,soft,ground][j],3)
        # Inward dipping eye-veins on the rear wall. Metered breaks and ribbons of
        # shadow articulate folds without covering the scene in high-contrast noise.
        for i in range(29):
            x=r.randint(a+40,b-116)
            x2=min(b-22,x+r.randint(80,265))
            yy=under(x)+r.randint(42,205)
            y2=min(floor(x2)-68,yy+r.randint(18,115))
            pts=[(x+(x2-x)*t,yy+(y2-yy)*t + 13*math.sin(math.pi*t)+7*math.sin(1.5*tau*t))
                 for t in [j/15 for j in range(16)]]
            line(B,pts,[ground,shale,shale,soft][i%4],1+(i%6==0))
            if i%9==0:
                line(B,[(u+4,v+6) for u,v in pts[5:11]],hint,1)
        for i in range(14):
            x=r.randint(a+35,b-210)
            side= -1 if i%2==0 else 1
            yy = floor(x)+r.randint(-16,27) if side<0 else under(x)+r.randint(-24,7)
            rib(side,x,yy,r.randint(64,190),side*r.randint(52,123),shale,soft if i%4==0 else shale)

    # Brine Mouth: weathered green faults, broad and quiet around the dive line.
    for x,h,w,k in [(23014,105,35,30),(23393,124,32,-24),(23460,96,25,-38),
                    (24005,161,59,35),(24049,131,38,24),(24440,95,23,-33)]:
        y=under(x)-14
        crystal(S,x,y,h,w,k,MOSS,VERD,SLATE)
        crystal(B,x+49,under(x+49)-4,max(53,h-23),w*.58,k*.8,SLATE,MAL,VERD)
    # Green-streaked evaporite at the edge of the live dive: these interrupted
    # dark rear seams are mineral streaks, not a second fake waterfall.
    for i in range(11):
        x=23134+i*17
        y=under(x)+15+r.randrange(48)
        tail=min(floor(x)-97,y+r.randrange(115,215))
        pts=[(x+9*math.sin(t/33+i/5)+t*.12,y+t) for t in range(0,max(0,int(tail-y)),5)]
        if len(pts)>3:
            line(B,pts,[MAL,SLATE,VERD,OBS][i%4],1+i%4)

    # Violet Comb: tapering downward comb at individually evaluated roof anchors.
    # The far faceted eyes are turned diagonally to distinguish native passage
    # from scenic structure; never simulate a spanning opaque floor.
    comb=[(24698,94,29,16),(24740,148,42,44),(24788,115,30,49),
          (25054,112,35,-43),(25106,170,49,-20),(25160,137,35,-9),
          (25547,127,39,21),(25605,191,53,-23),(25678,168,46,-40),(25732,92,27,-57),
          (26131,104,31,12),(26180,159,45,34),(26241,129,36,29),
          (26517,155,43,-24),(26585,115,33,-43)]
    for j,(x,h,w,k) in enumerate(comb):
        y=under(x)
        clearance=max(24,floor(x)-y-151)
        h=min(h,clearance)
        crystal(S,x,y-19,h,w,k,OBS,VIOLET,FROST if j%3==1 else SLATE)
        crystal(B,x+26,y+15,max(h*.83,38),w*.46,k*.94,SLATE,VIOLET,SLATE)
        if j%3==1:
            # Hair-thin fringe fractures are lighter only for the first part.
            for dx in range(-22,22,7):
                y0=y+2+r.randrange(17)
                line(S,[(x+dx,y0),(x+dx*.76+5,y0+24),
                        (x+dx*.44+k*.32,y0+49)],SLATE if dx%2 else VIOLET,1)
    for x,w,h,k in [(24822,21,-78,-14),(25267,22,-93,31),(25762,34,-129,37),
                    (26037,22,-72,39),(26337,29,-90,-26),(26618,34,-102,-42)]:
        y=floor(x)+6
        crystal(B,x,y,h,w,k,OBS,SLATE,VIOLET)

    # White Fissure: old thin ochre seam frays into chalk shoulders. Fewer forms
    # after the last arch, so the emergence out of shade remains legible.
    for j in range(5):
        x0=26733+27*j
        x1=28486-53*j
        pts=[]
        for x in range(x0,x1,12):
            t=(x-x0)/(x1-x0)
            y=floor(x)+26+25*j + 48*math.sin(math.pi*t)-39*t+14*math.sin(x/51+j)
            pts.append((x,y))
        line(B,pts,[SHELL,OCHRE,CHALK,CLAY,SALT][j],2 if j!=1 else 6)
    for j,(x,h,w,k) in enumerate([(26880,76,24,29),(26928,147,46,62),
                  (27001,116,35,18),(27369,109,31,-26),(27422,148,45,-50),
                  (27474,91,23,-54),(27761,120,31,30),(27919,83,29,42)]):
        y=under(x)
        h=min(h,max(32,floor(x)-y-167))
        crystal(S,x,y-8,h,w,k,SHELL,QUARTZ,CHALK if j%2==0 else SALT)
    for x,w,h,k in [(26764,23,-59,28),(27182,31,-104,33),(27224,26,-89,14),
                    (27667,35,-110,-29),(27714,27,-71,-22),(28178,23,-64,24)]:
        y=floor(x)+9
        crystal(B,x,y,h,w,k,SLATE,SHELL,CHALK)

    # Effects are sparse bottom-edge occluders, never traversability imitation.
    for a,b,col,alt in [(22960,23320,VERD,MOSS),(23934,24167,VERD,MOSS),
                        (24790,24931,VIOLET,OBS),(25298,25617,VIOLET,OBS),
                        (26006,26111,VIOLET,OBS),(26457,26628,VIOLET,OBS),
                        (26891,27221,SHELL,CHALK),(27474,27661,SHELL,CHALK),
                        (28045,28394,SHELL,CHALK)]:
        x=a
        while x<b:
            x+=r.randint(14,62)
            if x>=b: break
            f=floor(x)
            h=r.randint(3,24);w=r.randint(7,31)
            y=min(1010,f+4)
            poly(F,[(x-w,y+9),(x-w*.48,y-h*.35),(x+w*.04,y-h),
                    (x+w*.62,y-h*.33),(x+w,y+11)],col)
            if h>=9:
                line(F,[(x-w*.45,y-h*.31),(x+w*.04,y-h),(x+w*.46,y-h*.28)],alt,1)

    for x,y,dx,dy,col in [(23520,504,93,72,VERD),(25330,494,118,55,VIOLET),
                          (25856,601,96,54,VIOLET),(27400,505,90,68,QUARTZ)]:
        # Tiny inclusions in the shaded face; no connected or floating plate.
        for i in range(21):
            u=x+r.randrange(-dx,dx)
            v=y+r.randrange(-dy,dy)
            line(B,[(u,v),(u+r.randint(1,3),v-r.randint(0,3))],col,1)
