import hashlib, json, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
from PIL import Image,ImageOps
root=Path(__file__).resolve().parent
manifest=json.loads((root/'reference-manifest.json').read_text()); rev=manifest['revision']
records={x['id']:x for x in manifest['sources']}
(root/'refs').mkdir(exist_ok=True)
order=[('shore-0011','Nacre shoals'),('biome-0039','Sail meadow'),('strat-0039a','Crystal rain'),('biome-0007','Lantern forest'),('techn-0012','Leviathan bones'),('strat-0090','Blackglass reach'),('strat-0003','Aurora scar'),('techn-0013','Ringlight haven')]
def download(pair):
 k,beat=pair;rec=records[k];p=root/'refs'/(k+'.png')
 url=rec['url']
 if not p.exists():subprocess.run(['curl','-fLsS',url,'-o',str(p)],check=True)
 actual=hashlib.sha256(p.read_bytes()).hexdigest()
 assert actual==rec['sha256'],(k,actual,rec['sha256'])
 return {'id':k,'beat':beat,'title':rec['title'],'sha256':actual,'url':url,'original_size':list(Image.open(p).size)}
with ThreadPoolExecutor(max_workers=6) as e: rows=list(e.map(download,order))
# User requested end-to-end images: consecutive equal frame windows without AI edits.
w,h=480,285
canvas=Image.new('RGB',(w*len(rows),h),'#293644')
for n,row in enumerate(rows):
 im=Image.open(root/'refs'/(row['id']+'.png')).convert('RGB')
 source_w,source_h=im.size; scale=max(w/source_w,h/source_h)
 cw,ch=w/scale,h/scale
 crop=[(source_w-cw)/2,(source_h-ch)/2,(source_w+cw)/2,(source_h+ch)/2]
 canvas.paste(im.resize((w,h),box=tuple(crop),resample=Image.Resampling.LANCZOS),(n*w,0))
 row['crop_original_px']=crop
 row['strip_box_px']=[n*w,0,(n+1)*w,h]
canvas.save(root/'eight-reference-strip.png')
(root/'reference-manifest-regenerated.json').write_text(json.dumps({'public_repo':'techrote/sandmapsreference','revision':rev,'strip':[canvas.width,canvas.height],'strip_sha256':hashlib.sha256((root/'eight-reference-strip.png').read_bytes()).hexdigest(),'sources':rows},indent=2)+"\n")
print(rev,canvas.size,[(x['id'],x['beat']) for x in rows])
