import json,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter

here=Path(__file__).resolve().parent
meta=json.loads((here/'geometry.json').read_text())
size=tuple(meta['canvas_px'])
orig=Image.open(sys.argv[1]).convert('RGBA')
art=Image.open(sys.argv[2]).convert('RGBA')
assert orig.size==art.size==size,'Inputs must share the fixed source canvas'
mask=Image.new('L',size)
ImageDraw.Draw(mask).polygon([tuple(x) for x in meta['cut_polygon_px']],fill=255)
trim=mask.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.1))
a=np.array(orig); g=np.array(art); m=np.array(mask)>0
alpha=np.minimum(np.array(trim),np.array(mask))
g[:,:,3]=alpha
g[alpha==0]=0
f=np.zeros_like(a);f[m]=a[m]
b=a.copy();b[m]=0
# Render a cut view for editing: use original under the thin blend rim.
interior=Image.alpha_composite(orig,Image.fromarray(g))
i=np.array(interior);i[~m]=0
planes=[Image.fromarray(x) for x in [b,i,f]]
out=here/'media'
out.mkdir(exist_ok=True)
png=here/'A07-Counterweight-City-Plates'
png.mkdir(exist_ok=True)
for name,plane in zip(('base','interior','facade'),planes):
    plane.save(png/(name+'.png'),optimize=True)
    plane.save(out/(name+'.webp'),lossless=True,method=6,exact=True)
    assert np.array_equal(np.array(Image.open(out/(name+'.webp')).convert('RGBA')),np.array(plane))
opened=Image.alpha_composite(*planes[:2])
closed=Image.alpha_composite(opened,planes[2])
assert np.array_equal(np.array(closed),a)
assert np.array_equal(np.array(opened)[~m],a[~m])
assert np.count_nonzero(np.any(np.array(opened)!=a,axis=2))>180_000
opened.save(png/'cutaway-preview.png')
orig.save(png/'source.png')
print(f'{int(m.sum()):,} addressable face pixels; closed exact; cutaway exterior untouched; WebPs verified')
