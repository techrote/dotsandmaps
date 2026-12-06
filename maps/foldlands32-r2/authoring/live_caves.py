"""Physical crystal edges for the Comfort view; no rear-only silhouettes."""
import math
import random

LO, HI = 22528, 28672
SLATE, GRANITE, BASALT, OBS = 49, 40, 100, 101
MOSS, LIMESTONE, QUARTZ, SALT, CHALK, SANDSTONE = 97, 38, 122, 106, 99, 39
LIVE_SINKS = [(23088,23399), (25621,25864), (27438,27648)]

def apply(g):
    """Call after base solid strata; before route samples and ideally wet events."""
    P, poly, line = g.get("P", "play"), g["poly"], g["line"]
    roof, floor = g["roof"], g["floor"]
    route = g.get("routes_y")
    r = random.Random(314159)
    stats = {"roof_growths": 0, "floor_growths": 0, "route_margin": 70}

    def guard(x,side,reach):
        """Do not enter the 70-cell flight envelope even when a fan leans."""
        low, high = roof(x), floor(x)
        if low is None: return 0
        if route is None:
            # Bound both intrusion and residual aperture without a pilot model.
            return min(reach, 40 if side > 0 else 27, max(0, (high-low-150)*.5))
        y = route(x)
        if y is None:
            return min(reach, 40 if side > 0 else 27, max(0, (high-low-150)*.5))
        return min(reach, max(0, y-low-70 if side>0 else high-y-70))

    def facet(x,side,height,width,lean,shadow,body,bright):
        lip = roof if side>0 else floor
        left = math.floor(x - width*.84 + min(0,lean))
        right = math.ceil(x + width*.84 + max(0,lean))
        h = min([height]+[guard(u,side,height) for u in range(left,right+1)])
        if h < 12: return
        def at(a,b): return (a,lip(a)+side*b)
        base1 = at(x-width*.73,-7)
        base2 = at(x+width*.75,-8)
        crest = at(x+lean,h)
        a = at(x-width*.48+lean*.44,h*.49)
        b = at(x+width*.53+lean*.54,h*.56)
        ridge = at(x+lean*.35+width*.10,0)
        poly(P,[base1,base2,b,crest,a],shadow)
        poly(P,[ridge,base2,b,crest],body)
        if width>=10:
            line(P,[ridge,at(x+lean*.65+width*.05,h*.67),crest],bright,1 if width<18 else 2)
        stats["roof_growths" if side>0 else "floor_growths"] += 1

    # Brine Mouth's small slate-green serrations, the shadowy quartz comb,
    # then much paler terminal shell. Leave most rock unmarked; the clusters
    # need recognisable gaps and an irregular hand-cut profile.
    clusters=[
      (22758,23,1),(23034,29,1),(23451,40,1),(23596,30,1),(24013,43,1),(24393,34,1),
      (24736,43,2),(24981,31,2),(25121,47,2),(25580,44,2),(25673,48,2),(26184,45,2),
      (26492,36,2),(26619,35,2),(26930,44,3),(27025,31,3),(27399,47,3),
      (27486,41,3),(27770,36,3),(27931,29,3),(28208,33,3),(28412,23,3),
    ]
    pigments={1:(BASALT,SLATE,SALT),2:(OBS,QUARTZ,GRANITE),3:(LIMESTONE,QUARTZ,CHALK)}
    for j,(x,h,zone) in enumerate(clusters):
        sign = -1 if j%3==0 else 1
        shadow,body,light=pigments[zone]
        if zone==1 and j%2==0: body=MOSS
        for idx,off in enumerate([-42,-21,0,19,45] if j%4 else [-32,-9,16,36]):
            u=x+off+r.randrange(-3,4)
            reach=h*max(.39,1-abs(off)/(53+r.randrange(0,12)))+r.randint(-4,5)
            w=r.randrange(9,19)
            facet(u,1,reach,w,sign*r.randrange(5,15),shadow,body,light)

    # Ground clusters are both shorter and less frequent. In particular do not
    # color or obstruct any of the shared authored liquid tests/containment.
    for j,x in enumerate([22797,23508,24098,24423,24853,25220,25529,
                          26090,26320,26690,26995,27291,27888,28190,28442]):
        for i,dx in enumerate([-22,0,19]):
            px=x+dx
            if any(lo-52<px<hi+52 for lo,hi in LIVE_SINKS): continue
            shadow,body,light=pigments[1 if x<24500 else 2 if x<26700 else 3]
            facet(px,-1,[12,26,18][i]+r.randrange(-4,3),r.randrange(8,16),
                  r.choice([-1,1])*r.randrange(4,12),shadow,body,light)

    # Parallel seam pairs of unequal length, broken at the surface. Draw all
    # their cells on the interior solid side, away from physics and rejects.
    for x0,x1,m0,m1 in [(22680,24392,GRANITE,MOSS),(24656,26737,OBS,QUARTZ),
                         (26820,28603,SANDSTONE,CHALK)]:
        x=x0
        while x<x1-19:
            b=min(x1,x+r.randint(21,92))
            n=list(range(x,b,4))+[b]
            q=[(u,roof(u)-12-8*math.sin((u-x)/(b-x)*math.pi)-3*math.sin(u/17)) for u in n]
            line(P,q,m0,2)
            if r.randrange(3)==0:
                line(P,[(u,v-5+1.2*math.sin(u/13)) for u,v in q[1:]],m1,1)
            x=b+r.randint(7,53)
    return stats
