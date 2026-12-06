"""Salt-ash country; decorative geological section on the common voyage floor."""

import math
import random


def paint(g):
    bg, mid, near = (g[k] for k in ('B','S','F'))
    floor, poly, line = (g[k] for k in ('floor','poly','line'))
    seed = random.Random(0x9A40CE)
    sandstone, clay, hardpan, earth, slate = 39,103,109,56,49
    chalk, lime, granite, salt, charcoal, rock = 99,38,40,106,27,13
    # Drawing is in world coordinates. Shapes terminate as genuine tapering edges
    # at sector joins; no biome boundary is drawn as an upright box.
    def sub(p, h, taper=True):
        n = len(p)-1
        return [(x,y+h*(0.22+0.78*max(0.0,math.sin(math.pi*i/n))**0.72 if taper else 1)) for i,(x,y) in enumerate(p)]

    def ribbon(k, p, thickness, mat):
        poly(k,p+sub(p,thickness)[::-1],mat)

    def bank(k,p,mat,base=1005):
        poly(k,p+[(p[-1][0],base),(p[0][0],base)],mat)

    def y_on(p,x):
        for (a,y),(b,z) in zip(p,p[1:]):
            if a<=x<=b:
                return y+(x-a)/(b-a)*(z-y)
        return p[-1][1]

    def contour(p,off,phase):
        a,b=p[0][0],p[-1][0]
        return [(x,y_on(p,x)+off+2*math.sin(x/52+phase)+1.1*math.sin(x/17))
                for x in range(round(a)+5,round(b)-4,11)]

    # Three disconnected ridgelines overlap in projection; the huge field of
    # unpainted sky over the playa is deliberate. Peaks are drawn individually,
    # with bedding tilted both directions by a broad fold, not repeated dunes.
    horizons = [
       ([(4096,850),(4200,772),(4388,689),(4495,684),(4554,653),(4637,659),
         (4790,716),(4885,735),(5018,784),(5144,823),(5230,885)],lime),
       ([(4602,908),(4740,820),(4918,746),(5071,693),(5164,687),(5241,619),
         (5343,605),(5390,580),(5441,578),(5503,567),(5576,574),(5699,612),
         (5830,599),(5941,632),(6098,668),(6270,744),(6490,793),(6790,891)],sandstone),
       ([(5764,890),(5941,793),(6108,763),(6270,731),(6450,711),(6590,670),
         (6658,659),(6788,652),(6875,608),(6953,600),(7107,574),(7193,584),
         (7288,628),(7425,683),(7570,717),(7685,760),(7955,846),(8280,906)],earth),
       ([(7560,917),(7801,755),(8070,689),(8211,601),(8308,591),(8386,564),
         (8514,568),(8584,587),(8751,571),(8865,522),(8940,508),(9030,463),
         (9111,462),(9203,469),(9288,514),(9473,565),(9572,639),(9700,705)],lime),
       ([(8645,889),(8823,733),(8884,674),(8990,625),(9120,569),(9275,508),
         (9360,469),(9438,365),(9503,344),(9585,370),(9638,358),(9710,402),
         (9760,383),(9860,324),(9904,309),(9938,333),(9975,354),(10011,414),
         (10060,494),(10140,630),(10196,702),(10239,748)],granite),
    ]
    def bevel(p, phase, power):
        out=[]
        for a,b in zip(p,p[1:]):
            for x in range(round(a[0]),round(b[0]),7):
                weight=math.sin(math.pi*(x-a[0])/(b[0]-a[0]))
                ripple=math.sin(x/23+phase)*.65+math.sin(x/6.8+phase*.2)*.35
                out.append((x,y_on(p,x)+weight*power*ripple))
        return out+[p[-1]]

    for j,(p,m) in enumerate(horizons):
        p=bevel(p,j*.78,8 if j<4 else 13)
        bank(bg,p,m)
        # Oblique sun and rain-weathering facets; a shelf breaks up instead of
        # being outlined in a constant-width stripe against the empty sky.
        if j:
            a,b=p[0][0],p[-1][0]
            for i in range(7):
                u=a+(b-a)*((i+0.45+seed.random()*.5)/8)
                w=seed.randrange(106,248); v=min(b-13,u+w)
                h=y_on(p,u)+21
                dip=seed.randrange(60,153)
                face=[(x,y_on(p,x)+7) for x in range(round(u),round(v),9)]
                if len(face)>2:
                    poly(bg,face+[(v,y_on(p,v)+22),(u+(v-u)*.63+19,h+dip*.74),
                                (u+(v-u)*.36,h+dip),(u-10,h+35)],
                         ((sandstone,earth),(clay,hardpan),(hardpan,earth),(sandstone,lime),(slate,rock))[j][i%2])
        # Unequal bright edge remnants expose only the resistant caps.
        for frac_a,frac_b in ((.11,.28),(.36,.60),(.71,.91)):
            a,b=int(len(p)*frac_a),int(len(p)*frac_b)
            ribbon(bg,sub(p[a:b],4),6,(chalk,salt,hardpan,chalk,slate)[j])
        # One exposed layer rather than a raster-wide etched pattern.
        if j != 0:
            nodes=range(8,len(p)-7)
            belt=[(p[i][0],p[i][1]*.62+p[len(p)//2][1]*.38+79
                      +17*math.sin(i/12+j)+3*math.sin(i/3.7)) for i in nodes]
            a=len(belt)//4; b=3*len(belt)//4
            for segment in (belt[0:a+5],belt[a+7:b],belt[b+3:]):
                if len(segment)>4:
                    ribbon(bg,[(x,max(y,y_on(p,x)+11)) for x,y in segment],11,
                           (earth,clay,hardpan,sandstone,slate)[j])

    # Chalky water-cut aprons. Each fan is measured off the real, independently
    # authored floor and grows down slope into narrower pale capillaries.
    for x,spread,h,heading in [(4710,245,65,-1),(5268,416,106,1),(5830,173,51,1),
                               (6210,390,126,-1),(8814,238,81,1),(9548,474,136,-1)]:
        y=floor(x)
        a=(x-spread*.43,y+30)
        b=(x-spread*.26,y-7)
        tip=(x+heading*spread*.26,y-h)
        c=(x+spread*.12,y-h*.34)
        d=(x+spread*.55,y+27)
        poly(mid,[a,b,tip,c,d],hardpan)
        poly(mid,[(a[0]+17,a[1]-6),(b[0]+13,b[1]-4),tip,(c[0]-8,c[1]+4),(x+spread*.42,y+14),(x,y+3)],sandstone)
        for j in range(6):
            end=x+(j-2.6)*spread*.116
            ey=min(y+18,floor(end)+9)
            dx=end-tip[0]
            p=[(tip[0]+j*1.8,tip[1]+j*3+9),(tip[0]+dx*.22,tip[1]+(ey-tip[1])*.42),
               (tip[0]+dx*.60-9,tip[1]+(ey-tip[1])*.72),(end,ey)]
            line(mid,p,(clay,lime,salt)[j%3],(2,3,1)[j%3])
        line(mid,[b,(tip[0]-7,tip[1]+7),tip,(c[0]-4,c[1]-1)],lime,2)

    # The head of the old slot: an opposed, staggered pair of thinning beds.
    # Dark recess is scenic on Scripted, never represented as native collision.
    def wall(p, orientation, variant):
        pts=bevel([(x,floor(x)+y) for x,y in p],variant*1.4,7+variant*3)
        bank(mid,pts,(hardpan,clay,slate)[variant])
        px0=pts[0][0]; px1=pts[-1][0]
        ox=pts[2][0] if orientation>0 else pts[-3][0]
        for j,(m,w) in enumerate(((sandstone,15),(earth,7),(lime,7),(clay,18),
            (sandstone,13),(earth,7),(charcoal,3),(clay,13),(salt,6),(hardpan,8))):
            xmin=px0+13+j*(1.4 if orientation==1 else 2.7)
            xmax=px1-21-j*(2.0 if orientation==1 else .9)
            if xmax<=xmin:
                continue
            strand=[]
            for xx in range(round(xmin),round(xmax),9):
                face=y_on(pts,xx)
                ref=floor(xx)
                A=max(3,min(70,(ref-face-12)*.37))
                value=ref-121+j*14+orientation*A*math.sin((xx-ox)/238)+math.sin(xx/24+j*.36)*2
                # Stamp only if the sampled top and bottom stay inside rock.
                if face+6 <= value <= ref+9:
                    strand.append((xx,value))
                elif len(strand)>1:
                    ribbon(mid,strand,w,m);strand=[]
                else:
                    strand=[]
            if len(strand)>1:
                ribbon(mid,strand,w,m)
        for j in range(6):
            c=px0+(px1-px0)*(.11+j*.148)
            n=y_on(pts,c)+18
            ht=min(floor(c)-n,seed.uniform(33,105))
            d=orientation*seed.uniform(19,58)
            if ht>12:
                poly(mid,[(c-9,n-4),(c+3,n),(c+d*.36,n+ht*.54),
                         (c+d,n+ht),(c+d-14,n+ht*.88),(c-4,n+ht*.39)],
                     (earth,hardpan,granite)[variant])
        for i in range(27):
            x=seed.uniform(px0+14,px1-18); y=y_on(pts,x)+seed.randrange(15,80)
            if floor(x)-14<y: continue
            # Sunright bevel beside each divergent fracture, but only fragmentary.
            d=seed.uniform(-.13,.29)*orientation
            l=seed.uniform(14,42)
            top=[(x,y),(x+l*d*.32,y+l*.41),(x+l*d,y+l)]
            line(mid,top,slate,1 if i%4 else 2)
            if i%3!=1:
                line(mid,[(u+2,v) for u,v in top[:-1]],lime,1)
        top=contour(pts,3,variant)
        line(mid,top,(lime,sandstone,granite)[variant],3)

    wall([(6470,15),(6576,-55),(6734,-110),(6813,-162),(6911,-157),(6970,-175),
          (7028,-168),(7059,-152),(7078,-154),(7100,-110),(7126,-104),(7147,-39),
          (7190,-19),(7214,22)],1,0)
    wall([(7311,20),(7364,-28),(7391,-39),(7413,-106),(7450,-146),(7478,-146),
          (7542,-151),(7612,-136),(7698,-94),(7821,-52),(7947,-18),(8007,16)],-1,1)
    wall([(9056,30),(9201,-28),(9307,-104),(9385,-196),(9457,-210),(9490,-219),
          (9536,-173),(9601,-167),(9677,-112),(9750,-161),(9801,-253),(9840,-265),
          (9883,-242),(9979,-203),(10049,-144),(10117,-92),(10176,-16),(10215,22)],1,2)

    # Old green runs out in these narrow, partly weathered crusts, not isolated
    # graphic dots. Material sits in concave joints immediately above the floor.
    for x,w,h,m in [(4114,74,18,42),(4216,108,22,97),(4371,55,13,42),(4482,44,8,97),
                   (4561,37,6,42),(4655,19,4,97),(4813,9,3,42)]:
        p=[(x,floor(x)-1),(x+w*.19,floor(x+w*.19)-h*.55),
           (x+w*.46,floor(x+w*.46)-h),(x+w*.72,floor(x+w*.72)-h*.61),
           (x+w,floor(x+w)-1)]
        ribbon(mid,p,h*.7+4,m)
        line(mid,p[1:-1],earth,1)

    # Foreground shadow tongues, bent and in contact with lithic islands.  They
    # remain narrow near the surface so the pilot silhouette reads against sky.
    for j,(x,w,h) in enumerate([(4920,99,16),(5530,178,21),(5680,128,13),
           (6194,178,25),(6872,181,21),(7190,95,17),(7470,191,22),
           (7710,125,12),(8490,192,17),(8658,113,10),(9443,174,24),(10003,121,16)]):
        p=[]
        for dx in range(0,w+1,5):
            u=min(10239,x+dx)
            p.append((u,floor(u)+3-h*math.sin(math.pi*dx/w)**1.8+2*math.sin(u/18)))
        ribbon(near,p,h*.52,earth if j%3 else hardpan)
        line(near,[(u,v-1) for u,v in p[len(p)//4:len(p)*3//4]],sandstone,1)

    # Spatially clustered talus grains align with erosion direction; avoid an
    # even noise fill, dense dots or optical confetti. Native rectangle headroom
    # is also protected by long contiguous bodies and mostly 1px small detail.
    for cx,spread,density in [(4695,140,24),(5309,257,51),(6113,321,49),(7078,242,53),
                         (7372,182,34),(7860,185,37),(8818,206,25),(9577,428,66)]:
        for j in range(density):
            x=round(seed.triangular(cx-spread/2,cx+spread/2,cx))
            h=seed.triangular(0.0,28.0,4.0)
            y=floor(x)-h
            length=seed.choice((3,4,6,9,13))
            if j%6==0:
                poly(mid,[(x,y),(x+length*.27,y-2),(x+length*.53,y-1),
                         (x+length,y+2),(x+2,y+3)],hardpan)
            elif j%4!=0:
                line(mid,[(x,y),(x+length*.47,y+.58),(x+length,y+seed.choice((0,1,2)))],
                     (lime,sandstone,earth)[j%3],1)
