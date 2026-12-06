from pathlib import Path
import hashlib,json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parent
N=2048
def segments(a):
 out=[]; active={}
 for y,row in enumerate(a):
  edges=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]); new={}
  for x,z in zip(edges[:-1],edges[1:]):
   if row[x]:
    k=(int(x),int(z),int(row[x])); new[k]=active.get(k,y)
  for (x,z,m),start in active.items():
   if (x,z,m) not in new:out.append([x,start,z-x,y-start,m])
  active=new
 for (x,z,m),start in active.items():out.append([x,start,z-x,N-start,m])
 return sorted(out,key=lambda t:(t[1],t[0],t[4]))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',32)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',16)
ink=lambda q,n=0: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',q)
META=[
 ("false-alarm","FALSE ALARM","HABITAT FIRE DRILL","QUENCH",77,(625,525),"Water to Lava; vent makes Steam and drops Stone"),
 ("executive-laundry","EXECUTIVE LAUNDRY","PENTHOUSE VALET","TILT",78,(1170,680),"Acid to a sacrificial floor; powder falls onto the valet"),
 ("performance-review","PERFORMANCE REVIEW","DISTRICT PAYROLL","SEND",79,(780,1125),"A small ignition sets off the records conveyor"),
 ("board-meeting","BOARD MEETING","CORPORATE LIFT TRIAL","VOTE",77,(1075,1200),"First barrel tips the next off the platform")]
for i,(slug,title,dept,button,accent,base,note) in enumerate(META):
 src=(R/'raw'/f'gen{i}.bin').read_bytes()
 a=np.frombuffer(src,dtype=np.uint8).reshape(N,N)
 p=Image.fromarray(a.copy()); d=ImageDraw.Draw(p);d.fontmode="1"
 X,Y=base
 def vr(x,y,w,h,m):d.rectangle((x,y,x+w-1,y+h-1),fill=m)
 def r(x,y,w,h,m):vr(x+X,y+Y,w,h,m)
 def poly(points,m):d.polygon([(x+X,y+Y) for x,y in points],fill=m)
 def rounded(x,y,w,h,z,m):d.rounded_rectangle((x+X,y+Y,x+X+w-1,y+Y+h-1),radius=z,fill=m)
 def label(s,x,y,m,size=32): d.text((x+X,y+Y),s,fill=m,font=ink(size),anchor="lt",stroke_width=0)
 def path(nodes,width):
  k=[(x+X,y+Y) for x,y in nodes];d.line(k,fill=0,width=width,joint='curve')
  for x,y in k: d.ellipse((x-width//2,y-width//2,x+width//2,y+width//2),fill=0)
 # Clear a navigable outer loop. Preserve original rooms, built forms and
 # the central skyscraper everywhere beyond the four connecting cuts.
 if i==0: loop=[(-280,65),(-219,-115),(85,-160),(540,-143),(722,125),(717,440),(613,549),(90,552),(-259,432),(-280,65)]
 elif i==1: loop=[(-663,100),(-507,-78),(-130,-123),(297,-135),(677,-50),(737,385),(534,548),(179,551),(-398,415),(-663,100)]
 else: loop=[(-485,-55),(-310,-225),(39,-173),(342,-180),(711,-73),(790,290),(650,524),(222,600),(-315,459),(-485,-55)]
 path(loop,110)
 path([(-277 if i==0 else -130,168),(-110,203),(28,186)],94)
 path([(460,264),(607,243),(707,240)],98)
 path([(262,409),(267,509),(268,549)],110)
 # Giant octagonal cross-section with three apertures (left, right, sump).
 poly([(-45,18),(32,-58),(446,-58),(521,12),(521,339),(455,409),
       (331,409),(331,450),(187,450),(187,409),(24,409),(-45,343)],62)
 poly([(-28,28),(40,-42),(436,-42),(504,24),(504,327),(446,392),
       (315,392),(315,432),(204,432),(204,392),(34,392),(-28,336)],0)
 # Beveled apertures deliberately leave visible wall-section ends.
 r(-65,151,100,80,0);r(469,224,85,80,0);r(218,380,82,81,0)
 # Deep fascia on roof anchors labels; cyan / fuchsia / amber accent.
 r(38,-46,404,56,63);r(43,-38,390,1,accent);r(43,6,390,1,accent)
 label(title,58,-25,80,24)
 for u in [52,177,301,425]:
  poly([(u,11),(u+25,11),(u+11,29),(u,29)],66)
 # Two side apertures are pilot-wide, but capture all gravity-driven products
 # inside the exhibit using walls/sills at the sides of the enclosed tray.
 r(66,74,12,261,62);r(414,74,12,261,62)
 # Chamber has a separate high-level vent, kept separate from the outer level.
 r(70,70,352,10,62)
 r(66,331,360,12,62)
 for y in [105,153,201,249,297]:
  r(68,y,8,3,accent);r(416,y,8,3,accent)
 # Labels and lighting remain real static Play art. Decorative accents in
 # the side aisle are deliberately out of the flyable centreline.
 r(-25,240,82,22,63);label("TRIP",-19,242,80,15)
 r(441,312,54,19,63);label("EXIT",445,315,80,14)
 label(dept,103,40,80,16)
 for x in [82,115,148,381]:
  for y in [333,339]:r(x,y,17,2,76)
 # Engine-qualified inserts are installed below. All three are at the same
 # scale as the visible roof and escape vents, not pasted artwork.
 if i==0:
  # Proportions from matched gate/Lava control. Draw a grinning outlet around
  # it without altering the contact chamber or letting Water bypass the gate.
  sx,sy=125,-40
  for x,y,w,h in [(28,122,4,202),(236,122,4,202),(28,324,212,5),(58,113,3,106),(122,113,3,106),
                  (58,215,67,4),(103,248,3,51),(144,229,3,70),(103,299,44,5)]:
   r(x+sx,y+sy,w,h,58)
  r(106+sx,215+sy,16,4,121)
  r(61+sx,168+sy,61,47,3);r(106+sx,257+sy,38,42,8)
  r(179,216,23,5,40);r(293,216,23,5,40)
  r(183,208,14,8,121);r(298,208,14,8,121)
  r(183,270,142,6,63);label("CERTIFIED DRY",187,280,80,12)
  trigger=[239,177];ids=[3,8,13,22];roi=[150,74,369,292]
 elif i==1:
  # Walk-in wardrobe. A tiny Acid brush wets the hem. Wood wears through,
  # letting the overhead dye hopper dump into an empty yellow washing drum.
  sx,sy=164,98
  for x,y,w,h in [(0,0,4,176),(160,0,4,176),(0,176,164,4),(29,24,5,68),
                  (135,24,5,68),(29,87,56,5),(106,87,34,5)]:
   r(x+sx,y+sy,w,h,1)
  r(34+sx,58+sy,100,29,2)
  r(85+sx,87+sy,21,1,7)
  r(213,262,70,10,63)
  # Drum fascia and cuff sit *outside* the chute.
  r(141,242,21,16,119);r(329,242,21,16,119)
  label("CLEAN ONLY",196,282,80,14)
  trigger=[259,179];ids=[12,2,7,0];roi=[157,96,335,277]
 elif i==2:
  # A conveyor of papers on a long fireproof tray, awaiting one ignition.
  r(85,216,302,13,40);r(85,198,6,31,40);r(381,198,6,31,40)
  r(91,204,290,12,26)
  for x in [117,176,235,294,353]:
   r(x,130,21,74,47);r(x-13,115,47,26,94)
   for y in [119,126,133]:r(x-10,y,40,1,83)
  r(112,299,246,12,40)
  for x in [132,213,292]:
   r(x,278,33,21,76);r(x-8,273,49,6,119)
  label("FILES   FILES   FILES",141,242,80,13)
  trigger=[98,203];ids=[26,6,4,47,94];roi=[78,90,402,325]
 else:
  # Three stock passive barrels, two ledges and a sunken mail cart.
  r(118,88,240,22,63);label("BOARD ROLLCALL",148,91,80,17)
  r(133,151,70,10,58);r(199,161,5,6,76)
  r(253,179,23,9,58);r(270,188,6,6,76)
  r(144,268,15,27,58);r(344,268,15,27,58)
  r(144,295,215,9,58)
  poly([(160,254),(160,295),(199,295),(192,285),(174,267)],58)
  poly([(342,243),(342,295),(304,295),(313,280),(324,260)],58)
  r(193,285,119,10,2)
  label("LOWER MANAGEMENT",158,308,80,14)
  trigger=[172,144];ids=[2,58];roi=[110,81,367,329]
 tx,ty=trigger
 # Color-pair locator and identifying sign. Set back from the working chamber.
 label(button,153,350,accent,18)
 r(208,359,93,2,accent)
 # Optional depth planes retain the unmodified District Arcology pattern;
 # no independently snapped layer is shown by default.
 out=np.asarray(p)
 rear=np.where(a>0,72,0).astype('uint8')
 cells=segments(out); bg=segments(rear)
 hashes={j:hashlib.sha256(buf.astype('<u2').tobytes()).hexdigest() for j,buf in [('play',out),('background',rear),('effects',np.zeros_like(out)),('scripted',np.zeros_like(out))]}
 totals=int((a>0).sum()); retained=int(((a==out)&(a>0)).sum())
 pref=f"district-{slug}"
 print(pref,len(cells),len(bg),retained,totals)
 assert len(cells)<=32768 and len(bg)<=32768
 doc=dict(name=pref,title=title,note=note,extent=[N,N],seed=161803+[0,718,3797,9107][i],spawn=[X+33,Y+184],view=[X-75,Y-74,662,565],
          trigger=[X+tx,Y+ty],paint=(["Eraser","Acid","Fire","Eraser"][i]),radius=([9,5,2,22][i]),
          roi=[roi[0]+X,roi[1]+Y,roi[2]+X,roi[3]+Y],ids=ids,base_sha256=hashlib.sha256(src).hexdigest(),
          retained=[retained,totals], planes=dict(play=cells,background=bg,scripted=[],effects=[]),hashes=hashes)
 if i==3: doc["barrels"]=[[X+x,Y+y] for x,y in [(172,143),(194,143),(267,171)]]
 (R/'sectors'/f'{pref}.json').write_text(json.dumps(doc,separators=(',',':'))+'\n')
