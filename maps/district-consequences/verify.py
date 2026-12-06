import json,math
from pathlib import Path
p=Path(__file__).resolve().parent
E=p/'evidence'; labels=['false-alarm','executive-laundry','performance-review','board-meeting']
def tracked(k,phase):
 d=json.loads((E/f'district-{k}'/f'{phase}.json').read_text())
 assert not d['failures'] and len(d['material_trace'])==6,(k,phase,d)
 return d
pairs=[(tracked(k,'bnudge' if i==3 else 'firecheck'),tracked(k,'bhold' if i==3 else 'control')) for i,k in enumerate(labels)]
f,fc=pairs[0]; fa=f['material_trace']; assert fa[-1]['counts']['13']>=38 and max(x['counts']['22'] for x in fa)>20
assert not any(x['counts']['13'] or x['counts']['22'] or x['water_low'] for x in fc['material_trace'])
a,ac=pairs[1]; aa=a['material_trace']
assert a['baseline']['counts']['7']==a['after_click']['counts']['7']==21
assert aa[-1]['counts']['7']<21 and max(x['sand_low'] for x in aa)>300
assert not any(x['sand_low'] or x['counts']['7']!=21 for x in ac['material_trace'])
s,sc=pairs[2]; sa=s['material_trace']
assert sa[-1]['counts']['26']==0 and max(x['counts']['4'] for x in sa)>500
assert all(x['counts']['26']==3480 and x['counts']['6']==0 for x in sc['material_trace'])
b,bc=pairs[3]; ba=b['material_trace']; cb=bc['material_trace']
drop=round(ba[-1]['barrels'][1][1]-cb[-1]['barrels'][1][1],1)
assert drop>100 and all(math.hypot(x['barrels'][1][0]-1269,x['barrels'][1][1]-1344)<1 for x in cb)
wobble=max(abs(x['barrels'][2][2]) for x in ba)
out={'summary': {'false_alarm':{'stone_persists':fa[-1]['counts']['13'],'steam_highest_y':min(x['steam_high_y'] for x in fa),'liquid_cup_top_y':742},
            'executive_laundry':{'wood_at_load':21,'wood_immediately_after_stamp':21,'wood_after_native_reaction':aa[-1]['counts']['7'],'peak_sand_in_catch':max(x['sand_low'] for x in aa)},
            'performance_review':{'inert_powder_cells_in_control':3480,'after_ignition':0,'smoke_peak':max(x['counts']['4'] for x in sa)},
            'board_meeting':{'second_barrel_drop_cells':drop,'third_barrel_wobble_radians':wobble,'no_trigger_second_barrel_drop':0}},
     'cases':{k:{'treatment':x,'control':y} for k,(x,y) in zip(labels,pairs)}}
(p/'release'/'Qualification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out['summary']))
