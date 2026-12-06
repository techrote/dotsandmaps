#!/usr/bin/env python3
"""Postflight sanity check against authored hard masks; not live contact telemetry."""
import numpy as np, json
from scipy.ndimage import distance_transform_edt
from pathlib import Path
R=Path(__file__).resolve().parent; D=R/'release/evidence'
q=json.loads((D/'qualification.json').read_text())
out=[]
for s in q['rows']:
 key=s['label']; data=json.loads((R/'ship/sectors'/f'{key}.json').read_text())
 p=R/s['receipt_dir']/'evidence'/key/'reopen.json'
 if not p.is_file():continue
 native=json.loads(p.read_text()); v=native['flight']
 arr=np.zeros((1024,2048),np.uint8)
 for x,y,w,h,m in data['planes']['play']:arr[y:y+h,x:x+w]=m
 # Confirmed native hard mask excludes Plant and tested active materials.
 # Static shader foliage appearance does not turn into an obstacle.
 moves=(0,2,3,8,11,14,23,24)
 hard=~np.isin(arr,moves); dist=distance_transform_edt(~hard)
 hits=[]
 for row in v['trace']:
  x,y=[int(round(n)) for n in row['xy']]
  if 0<=x<2048 and 0<=y<1024:hits.append([float(dist[y,x]),x,y,row['tick']])
 a=sorted(hits)
 out.append({'sector':key,'samples':len(hits),'nearest_authored_hard_centerline':a[0] if a else None,
             'phases_observed':len(v['reached']),'controls':'ordinary Workbench pilot input'})
(D/'postflight-clearance.json').write_text(json.dumps({'scope':'same final before-run hard geometry sampled along recorded Linux pilot trace; not a collision detector or Windows timing claim','sectors':out},indent=2)+'\n')
print(len(out),sorted((d['nearest_authored_hard_centerline'][0],d['sector']) for d in out if d['nearest_authored_hard_centerline'])[:5])
