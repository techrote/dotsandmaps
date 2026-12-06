"""Full-map QA on exact authored native cell IDs. No motion claims from raster data."""
from pathlib import Path
import json,sys,collections
import numpy as np
from scipy.ndimage import binary_dilation,label
R=Path(__file__).resolve().parent
T=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else R
base=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else R.parent/'foldlands32/cave-finish'
P={2,14,23};L={3,8,24};TREE={7,11,82,83,88}
def raster(rows):
 a=np.zeros((1024,2048),np.uint8)
 for x,y,w,h,m in rows:a[y:y+h,x:x+w]=m
 return a
def counts(rows):
 c=collections.Counter()
 for x,y,w,h,m in rows:c[m]+=w*h
 return c
total=collections.Counter();rows=[];unfounded=[]
for a,b in zip(sorted((base/'sectors').glob('*.json')),sorted((T/'sectors').glob('*.json'))):
 old,new=json.loads(a.read_text()),json.loads(b.read_text())
 p=counts(old['planes']['play']);q=counts(new['planes']['play'])
 assert new['inventory']=={str(m):q[m] for m in P|L|TREE if q[m]}
 for k in ('background','scripted','effects','play'):
  assert len(new['planes'][k])<=32768
 i=1+new['world_x']//2048
 ar=raster(new['planes']['play'])
 motion=np.isin(ar,list(P|L))
 hard=~np.isin(ar,[0,*P,*L,*TREE])
 near=binary_dilation(hard)
 conn,n=label(motion, structure=np.ones((3,3)))
 grounded=np.bincount(conn[near&motion],minlength=n+1)>0 if n else np.array([True])
 sizes=np.bincount(conn.ravel(),minlength=n+1)
 suspended=int(np.sum(sizes[1:][~grounded[1:]]))
 t=np.isin(ar,list(TREE));tc,nt=label(t,structure=np.ones((3,3)))
 touched=np.bincount(tc[near&t],minlength=nt+1)>0 if nt else np.array([True])
 tc_sizes=np.bincount(tc.ravel(),minlength=nt+1)
 free_tree=int(np.sum(tc_sizes[1:][~touched[1:]]))
 danger=int(np.sum((ar==11)&binary_dilation(ar==8)))
 c={"sector":i,"label":new['name'],"counts":new['inventory'],"detached_mobile_cells_offline":suspended,
    "detached_tree_cells_offline":free_tree,"plant_cells_abutting_lava":danger,"sites":len(new['sites'])}
 for key,ids in [('powder',P),('liquid',L)]:
  for suffix,d in [('before',p),('after',q)]:
   key0=key+'_'+suffix;c[key0]=sum(d[k] for k in ids)
   if i!=16:total[key0]+=c[key0]
 if free_tree or suspended or danger:unfounded.append(c)
 rows.append(c)
 print(f"{new['name']}: powder {c['powder_before']}→{c['powder_after']}; liquids {c['liquid_before']}→{c['liquid_after']}; exposed loose={suspended}, free tree={free_tree}, lava/Plant={danger}")
(T/'inventory-audit.json').write_text(json.dumps({'scope':'native authored material ID cells; 8-neighbor component contact; totals exclude Open Sea','inland':dict(total),'sectors':rows},indent=2)+'\n')
print(total)
