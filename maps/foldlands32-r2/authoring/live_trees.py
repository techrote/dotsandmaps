"""Rooted, destructible foreground plants for Foldlands. All writes to Play."""
from collections import Counter
from math import sin,cos,pi,ceil
from PIL import Image,ImageDraw

LEAF,WOOD,OAK,BIRCH,DRIFT=11,7,83,82,88
# Hand placed staggered foreground specimens, not the existing rear silhouettes.
# Tuple: x, nominal height, tilt, branching form. No trees in primary volcanic,
# flooded Deep Dive Pool, native Brine Mouth or excavated crystal cave airspace.
SPEC=[
 (341,36,4,'alder'),(412,52,-6,'alder'),(487,32,5,'willow'),(581,31,-4,'alder'),(690,38,5,'willow'),
 (815,34,6,'willow'),(1058,42,-5,'alder'),(1092,28,7,'willow'),
 (1438,36,-5,'alder'),(1522,47,6,'willow'),(1609,31,5,'alder'),
 (1857,40,-3,'alder'),(2076,31,3,'alder'),(2255,37,4,'willow'),
 (2328,42,-6,'alder'),(2407,27,2,'willow'),(2743,48,-3,'willow'),
 (2820,37,6,'alder'),(2993,38,2,'alder'),(3091,27,6,'alder'),
 (3245,26,5,'scrub'),(3433,24,-4,'scrub'),(3612,20,5,'scrub'),
 (3761,18,5,'scrub'),(3890,14,-3,'scrub'),(4520,14,5,'scrub'),
 (7324,15,-3,'scrub'),(9853,16,5,'scrub'),
 (10990,20,5,'scrub'),(11244,25,5,'alder'),(11545,22,5,'scrub'),
 (12216,20,-4,'scrub'),(13170,23,4,'scrub'),
 (21242,25,5,'willow'),(21400,31,7,'willow'),
 (29218,29,7,'alder'),(29316,33,8,'willow'),
 (29625,27,6,'willow'),(29820,25,5,'scrub'),(30112,19,5,'scrub'),
 (30307,17,5,'scrub'),(30610,16,5,'scrub'),
]
# Existing wet/loose cells are never replaced, even below the contact line.
DYNAMIC={2,3,4,6,8,12,14,15,16,17,19,20,21,22,23,24,25,26,32,33,34,36,37}
def apply(g):
    layer=g['planes'][g['P']]
    land=g['floor'];safe=g['safe_top']
    W,H=layer.size; p=layer.load()
    records=[]
    sector=int(g.get('Q',2048))
    offsets=(0,12,-12,23,-23,36,-36,52,-52,71,-71,89,-89,114,-114,143,-143)
    def one(x,h,tilt,kind):
        y0=round(land(x)); y=None
        # Contact uses actual occupied authored terrain, not just profile y.
        for yy in range(max(1,y0-19),min(H-7,y0+31)):
            if p[x,yy] in DYNAMIC:return None
            if p[x,yy-1]==0 and all(p[x,yy+j] not in DYNAMIC|{0,LEAF,WOOD,OAK,BIRCH,DRIFT} for j in range(5)):
                y=yy;break
        if y is None:return None
        for hh in range(h,7 if kind=='scrub' else 10,-3):
            radius=int(hh*.68+abs(tilt)+9)
            left,right=x-radius,x+radius+1
            if left<300 or right>=W or left//sector!=(right-1)//sector:continue
            top=max(0,y-hh-8);bottom=min(y+8,H)
            if top>=bottom:continue
            tile=Image.new('L',(right-left,bottom-top)); d=ImageDraw.Draw(tile)
            def pts(q):return [(round(a-left),round(b-top)) for a,b in q]
            def line(q,m,w=1):d.line(pts(q),fill=m,width=w,joint='curve')
            def poly(q,m):d.polygon(pts(q),fill=m)
            def brush(cx,cy,wx,hy,phase):
                edge=[]
                for i in range(18):
                    t=i*pi/9;n=1+0.17*sin(i*phase+.51)+.11*cos(i*1.73+phase)
                    edge.append((cx+wx*n*cos(t),cy+hy*n*sin(t)))
                poly(edge,LEAF)
            twig=OAK if kind=='alder' else WOOD
            s=1 if tilt>0 else -1
            form={
              'alder':[(-.36,.68,.19,.14),(.36,.64,.20,.13),(-.22,.83,.20,.13),(.18,.84,.23,.16),(.02,.96,.17,.12)],
              'willow':[(-.39,.64,.24,.105),(.36,.67,.24,.10),(-.21,.76,.21,.10),(.19,.81,.28,.115),(-.06,.89,.21,.09)],
              'scrub':[(-.25,.54,.19,.125),(.30,.48,.21,.14),(.04,.67,.23,.13)],
              'flag':[(-.11,.78,.23,.12),(.25,.73,.31,.10),(.49,.66,.18,.10)],
              'spray':[(-.26,.60,.09,.145),(.31,.64,.10,.14),(.32,.50,.11,.09),(.04,.79,.11,.10),(-.11,.89,.10,.13)]
            }[kind]
            flavor=((x*37)%23-11)/100
            for i,(u,v,w,j) in enumerate(form):
                bx=x+tilt*v+hh*u*(1+flavor*2); by=y-hh*(v+(i%3-1)*flavor)
                gx=x+tilt*.49+hh*u*.35; gy=y-hh*(v*.64)
                line([(x+s*2,y-hh*(.25+(.05*(i%2)))),(gx,gy),(bx,by+hh*j*.64)],twig,2 if hh>23 else 1)
                brush(bx,by,hh*w,max(2.2,hh*j),1.13+i*.41+(x%7)*.07)
                if kind in ('willow','spray'):
                    for j2 in range(3):
                        q=bx-hh*w*.6+j2*hh*w*.49
                        line([(q,by+hh*j*.31),(q+s,by+hh*j*.84),
                              (q+s*2,by+hh*j*.84+2+(j2+i)%4)],LEAF,1+(j2==0))
            # Edged asymmetric buttress. Native logs/wood support it physically.
            poly([(x-4,y+4),(x-2,y-hh*.43),(x+tilt*.51-1,y-hh*.54),
                  (x+tilt,y-hh*.84),(x+tilt+1,y-hh*.80),(x+tilt*.49+1,y-hh*.45),
                  (x+2,y-hh*.18),(x+5,y+4)],twig)
            if hh>=27:
                line([(x-1,y+3),(x-1,y-hh*.17),(x+tilt*.27,y-hh*.42)],BIRCH if kind=='alder' else DRIFT)
                for sg in [-1,1]:
                    xx=x+sg*(5+hh//7); yy=round(land(xx))
                    line([(x,y-2),(x+sg*4,max(y-3,(y+yy)//2)),(xx,yy+1)],twig,2)
            cells=[]; min_gap=H
            for iy in range(tile.height):
                for ix in range(tile.width):
                    v=tile.getpixel((ix,iy))
                    if not v:continue
                    tx,ty=left+ix,top+iy
                    bound=safe(tx)
                    if bound is None or ty<ceil(bound)+4:
                        cells=None;break
                    old=p[tx,ty]
                    if old in DYNAMIC|{LEAF,WOOD,OAK,BIRCH,DRIFT}:
                        cells=None;break
                    if old!=0 and (v==LEAF or ty>y+4):continue
                    min_gap=min(min_gap,ty-ceil(bound))
                    cells.append((tx,ty,v))
                if cells is None:break
            if not cells:continue
            if not any(tx==x and ty==y and v!=LEAF for tx,ty,v in cells):continue
            for tx,ty,v in cells:p[tx,ty]=v
            return {'x':x,'root_y':y,'species_form':kind,'scale':hh,
                    'bounds':[min(c[0] for c in cells),min(c[1] for c in cells),max(c[0] for c in cells)+1,max(c[1] for c in cells)+1],
                    'clearance_to_safe_top':min_gap,'materials':dict(Counter(v for _,_,v in cells))}
        return None
    accepted=set()
    # Preserve the original, well-spaced specimens before infilling omissions.
    # Shift alternatives use their own terrain contact / width verification.
    for pass_count in (0,1,2):
        for base,h,tilt,kind in SPEC:
            if base in accepted:continue
            if kind=='scrub' and base%3==1:kind='flag'
            if kind=='willow' and base%4==0:kind='spray'
            for dx in ((0,) if pass_count==0 else offsets[1:] if pass_count==1 else offsets):
                x=base+dx
                if x//sector!=base//sector or x<316 or x>=30571:continue
                if any(abs(x-r['x'])<max(29,min(h,r['scale'])*.90) for r in records):continue
                newkind=kind if pass_count<2 else 'scrub'
                newh=h if pass_count<2 else min(h,17)
                item=one(x,newh,tilt,newkind)
                if item:
                    item.update({'candidate_x':base,'placement_shift':dx})
                    records.append(item);accepted.add(base)
                    break
    return {'planted':len(records),'not_planted':[sp[0] for sp in SPEC if sp[0] not in accepted],
            'trees':sorted(records,key=lambda r:r['x'])}
