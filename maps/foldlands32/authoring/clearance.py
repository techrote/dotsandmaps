#!/usr/bin/env python3
"""Offline straight-line hull envelope sanity check, not runtime qualification."""
from pathlib import Path
from scipy.ndimage import distance_transform_edt
import numpy as np,json,sys
R=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
rows=[]
for f in sorted((R/'sectors').glob('*.json')):
 d=json.loads(f.read_text())
 ar=np.zeros((1024,2048),dtype=bool)
 for x,y,w,h,m in d['planes']['play']:ar[y:y+h,x:x+w]=True
 dd=distance_transform_edt(~ar)
 points=[(n,x,y) for n,x,y in d['journey']]
 mins=[]
 for a,b in zip(points,points[1:]):
  _,x,y=a;_,X,Y=b
  n=max(abs(X-x),abs(Y-y))+1
  vx=np.rint(np.linspace(x,X,n)).astype(int);vy=np.rint(np.linspace(y,Y,n)).astype(int)
  z=dd[vy,vx]; q=int(np.argmin(z))
  mins.append({"first":a[0],"last":b[0],"xy":[int(vx[q]),int(vy[q])],"minimum":round(float(z[q]),3)})
 rows.append({"label":d['name'],"min":min(r['minimum'] for r in mins),"segments":mins})
 print(d['name'], sorted(mins,key=lambda r:r['minimum'])[0])
(R/'clearance.json').write_text(json.dumps({"method":"linear segments between authored gates, Euclidean distance to initially occupied Play cells; not actual pilot clearance or dynamics","reports":rows},indent=2)+'\n')
