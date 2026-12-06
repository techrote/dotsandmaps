#!/usr/bin/env python3
"""Package the original one-canvas material-ID planes, not rendered images."""
from pathlib import Path
from PIL import Image,ImageDraw
import argparse,io,json,zipfile,numpy as np, hashlib
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
m=json.loads((a.inputs/'manifest.json').read_text())
assert m['extent']==[32768,1024] and len(m['seams'])==15
result={}
for key in ['background','effects','scripted','play']:
 out=Image.new('L',tuple(m['extent']))
 for a0 in m['sectors']:
  f=a.inputs/'sectors'/(a0['label']+'.json'); d=json.loads(f.read_text())
  native=Image.new('L',(2048,1024)); draw=ImageDraw.Draw(native)
  for x,y,w,h,material in d['planes'][key]:
   assert x+w<=2048 and y+h<=1024 and 0<material<256
   draw.rectangle((x,y,x+w-1,y+h-1),fill=material)
  sha=hashlib.sha256(np.asarray(native).astype('<u2').tobytes()).hexdigest()
  assert sha==a0['materials'][key]['sha256_material_le16']
  out.paste(native,(a0['world_x'][0],0))
 arr=np.asarray(out)
 for seam in m['seams']:
  x=seam['x']; digest=hashlib.sha256(arr[:,x-1:x+1].astype('<u2').tobytes()).hexdigest()
  assert digest==seam['plane_edge_pair_sha256'][key]
 f=io.BytesIO();out.save(f,format='png',compress_level=8)
 assert Image.open(io.BytesIO(f.getvalue())).tobytes()==out.tobytes()
 result[f'{key}-32k-material-id.png']=f.getvalue()
 result['manifest.json']=(a.inputs/'manifest.json').read_bytes()
 result['README.txt']=('''The Foldlands, one 32768 x 1024 source canvas, four planes.

Every PNG sample is an integer native material ID (0 = empty).
These are lossless indexed DATA masks, not visual artwork for the Workbench to import.
Do not color-convert, resample, anti-alias, or treat gray levels as lighting.

These planes are byte-verified against each editable native Workbench sector.
Use the manifest and pinned CyberSand catalogue to interpret material codes.
The stock Strata 004 evaluator loads the 16 named CYSSTRAT saves in the other ZIP, not these masks.
''').encode()
with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for k,v in result.items():
  q=zipfile.ZipInfo(k,(2026,12,6,0,0,0));q.compress_type=zipfile.ZIP_DEFLATED;z.writestr(q,v)
with zipfile.ZipFile(a.output) as z:assert z.testzip() is None
print(a.output,a.output.stat().st_size)
