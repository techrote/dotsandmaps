# Spillway Relay · cycle 01 · keep the truss, lose the blanket rust

## Question and control
Can selective corrosion make the upper viaduct, basin and return read as
different spaces without changing the airspace? Use the exact 2048² route
blockout following stock GEN seed 428171 (Interlaced Viaduct 48, Metabolist
Spine 32, Megatruss Station 20; zone 128, corridor 12, origin 0,0, doors and
windows on, tunnels off). Compare the original 065 Rusted Steel against
117 Bare Iron plus local rust, and against 050 Wrought Iron with concrete and
dark glass substitutions. The latter is a directional contrast study, not
a clean isolation of each material. Follow the textured game atlas,
cross-checked in the actual renderer, not the ImageGen palette.

## Native evidence
CyberSand 3af38ea9635445c4e415fef8acd688859fd26649, Linux Godot 4.7.2 GL
Compatibility via llvmpipe. Loaded three 2048² temporary native documents,
checked the decoded Play material against the exact expected digests, then
captured identical views for each: whole map, wash transition, and spillway.
**34 checks passed, zero failures.** All use an identical air/occupied mask;
this is not a claim that material-specific collision, save/reload, or route
piloting passed. No liquids, powders or actors were simulated in this cycle.

## Decision
Keep the **117 Bare Iron** variant as the authoring control. It puts the
cross-braces behind the pale stone rhythm instead of cutting orange stripes
through both silhouettes; its local 065 rust still reads below the Y-post.
The broad 050/058/072 treatment has useful quieter glass up close, but
makes the central diagonal too dark from a moving camera. Keep pale stone
at the upper entry, and try 058 selectively on new retaining faces and 072
only in a few small sidelights. The comparison shows that palette alone
cannot make this read as a flood-control site: the lower bowl still has
broken framing but no believable basin floor.

## Next gate
Shape a continuous sloped concrete bowl and attached inspection lip below
the crossing; preserve the Y-post and the clear alternate. Add native Water
003 only once the bowl is closed, with a short, contained silt shelf (002).
Compare against this iron control using the same views at fixed cameras.
Then save and reload a named draft, test escape headroom and both real
Arcadelander routes, and observe containment after settling before promoting
the map. No second map has started.

## comparison.json

```json
{
  "hypothesis": "Dark truss structure plus local corrosion will separate the spillway from the busy district, without changing route clearance.",
  "input_sha256": "731153770262303bf0f9af9b55e00b958de4b1696192701715864e57d8ace444",
  "cases": {
    "control": {
      "rectangles": 21792,
      "digest": "d47ba7aebf259ef37a0618c6439b00d4fd9b512e7b6c13485cd55c388c82f52e",
      "air_mask_unchanged": true,
      "transitions": {}
    },
    "iron": {
      "rectangles": 22515,
      "digest": "1a9ab33fe4d18e8bf34e0b76759b90148f30506f5237718e2a59876c86d98cc9",
      "air_mask_unchanged": true,
      "transitions": {
        "65->117": 522256
      }
    },
    "concrete": {
      "rectangles": 22565,
      "digest": "2c58e34820915d962c620861a4e8debdbe1e162d1fcff2c0c7288eaaa64e84b3",
      "air_mask_unchanged": true,
      "transitions": {
        "65->50": 522256,
        "98->58": 137174,
        "121->72": 47013
      }
    }
  }
}
```

## compare.py

```python
"""Controlled alternates: change material assignments, never the route mask."""
import hashlib, json
from pathlib import Path
from collections import Counter
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter
p = Path(__file__).resolve().parent
src = p.parents[1] / "blockout-mat8.png"
a = np.array(Image.open(src))
y, x = np.indices(a.shape)
steel = a == 65
edge = distance_transform_edt(a != 0)
# Specific damp transition, not an all-over tint or artificially tiled rust.
fl = ((x-1040)/530)**2 + ((y-1520)/270)**2
damp = (fl < 1) & (edge <= 2.85)
wet_joints = damp & (gaussian_filter(steel.astype(np.float32), 5) > .30)
def runs(a):
 out=[]; active={}
 for y,row in enumerate(a):
  edges=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]); new={}
  for x,z in zip(edges[:-1],edges[1:]):
   if row[x]:
    key=(int(x),int(z),int(row[x]));new[key]=active.get(key,y)
  for (x,z,m),v in active.items():
   if (x,z,m) not in new:out.append([x,v,z-x,y-v,m])
  active=new
 for (x,z,m),v in active.items():out.append([x,v,z-x,2048-v,m])
 return sorted(out,key=lambda q:(q[1],q[0],q[4]))
report = {"hypothesis":"Dark truss structure plus local corrosion will separate the spillway from the busy district, without changing route clearance.", "input_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),"cases":{}}
for name in ("control","iron","concrete"):
    b = a.copy()
    if name != "control":
        b[steel] = 117 if name == "iron" else 50
        b[steel & wet_joints] = 65
        if name == "concrete":
            b[(a==98) & (x>500) & (y>450)] = 58
            b[(a==121) & (x>500) & (y>850)] = 72
    assert np.array_equal(a == 0,b == 0)
    rects = runs(b)
    assert len(rects) <= 32768
    sha = hashlib.sha256(b.astype("<u2").tobytes()).hexdigest()
    (p/f"{name}-probe.json").write_text(json.dumps({"edits":rects,"sha":sha},separators=(",",":")))
    if name != "control": Image.fromarray(b).save(p/f"{name}-mat8.png")
    transitions = Counter(zip(a[a!=b].tolist(),b[a!=b].tolist()))
    report["cases"][name] = dict(rectangles=len(rects),digest=sha,air_mask_unchanged=True,transitions={f"{u}->{v}":n for (u,v),n in sorted(transitions.items())})
(p/"comparison.json").write_text(json.dumps(report,indent=2)+"\n")
```

## probe.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"

var side:=Vector2i(2048,2048)
func run()->void:
	phase="atlas-hierarchy-control"
	scene_id="spillway-relay-reference"
	output=OS.get_environment("STRATA_EVIDENCE")
	record={"source_revision":"3af38ea9635445c4e415fef8acd688859fd26649","cases":{}}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	root.size=Vector2i(1480,850)
	host=load("res://main.tscn").instantiate()
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(idle,"ordinary Workbench bootstrap",70000):finish();return
	strata=wb.ensure_strata()
	for k:String in ["control","iron","concrete"]:
		var p:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("PROBE_DATA").path_join(k+"-probe.json")))
		var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),side)
		setup.edits=p.edits
		var doc:=Document.default_document(side)
		doc.presentation.enabled=false
		doc.presentation.parallax_strength=0.0
		if not check(strata.load_document({"setup":setup,"document":doc}),"native scene "+k):finish();return
		if not await until(func()->bool:return idle() and strata.has_document(),"native plane "+k,75000):finish();return
		var a:=await play_bytes()
		if not check(digest(a)==p.sha,"native terrain matches "+k):finish();return
		record.cases[k]=p.sha
		await plot(k+"-full",Vector2.ZERO,side)
		await plot(k+"-transition",Vector2(432,716),Vector2i(995,815))
		await plot(k+"-spillway",Vector2(646,1177),Vector2i(907,585))
	finish()
func plot(name:String,origin:Vector2,extent:Vector2i)->void:
	wb._camera.select(0);wb._set_view(origin,extent)
	await capture(name)
	var a:Rect2=root.get_stretch_transform()*host.world_view.get_global_transform_with_canvas()*host.view_content_rect()
	record.framebuffers[name].crop=[roundi(a.position.x),roundi(a.position.y),roundi(a.size.x),roundi(a.size.y)]
```

## render.sh

```bash
#!/bin/bash
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/../../../.." && pwd)"
cd "$root"
exec 9>gen-last8-pack/.active-map.lock
flock -n 9
mkdir -p "$P/native" "$P/profile"
python "$P/compare.py"
export PROBE_DATA="$P" STRATA_REPORT="$P/native/receipt.json" STRATA_EVIDENCE="$P/native" LP_NUM_THREADS=2 PORTRAIT_X_DISPLAY="${PORTRAIT_X_DISPLAY:-99}"
export XDG_CONFIG_HOME="$P/profile/config" XDG_CACHE_HOME="$P/profile/cache" XDG_DATA_HOME="$P/profile/data"
timeout 220 bash pilot-work/common/with-display.sh godot --rendering-method gl_compatibility --max-fps 60 --audio-driver Dummy --path "${ENGINE_PROJECT:-$root/strata-techn0006/engine/godot}" --script "$P/probe.gd" > "$P/native/run.log" 2>&1
```

## native/receipt.json

```json
{
	"cases": {
		"concrete": "2c58e34820915d962c620861a4e8debdbe1e162d1fcff2c0c7288eaaa64e84b3",
		"control": "d47ba7aebf259ef37a0618c6439b00d4fd9b512e7b6c13485cd55c388c82f52e",
		"iron": "1a9ab33fe4d18e8bf34e0b76759b90148f30506f5237718e2a59876c86d98cc9"
	},
	"checks": 34,
	"completed": true,
	"failures": [],
	"framebuffers": {
		"concrete-full": {
			"content_scale_factor": 1.0,
			"crop": [
				403,
				146,
				674,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"concrete-spillway": {
			"content_scale_factor": 1.0,
			"crop": [
				218,
				146,
				1045,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"concrete-transition": {
			"content_scale_factor": 1.0,
			"crop": [
				329,
				146,
				823,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"control-full": {
			"content_scale_factor": 1.0,
			"crop": [
				403,
				146,
				674,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"control-spillway": {
			"content_scale_factor": 1.0,
			"crop": [
				218,
				146,
				1045,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"control-transition": {
			"content_scale_factor": 1.0,
			"crop": [
				329,
				146,
				823,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"iron-full": {
			"content_scale_factor": 1.0,
			"crop": [
				403,
				146,
				674,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"iron-spillway": {
			"content_scale_factor": 1.0,
			"crop": [
				218,
				146,
				1045,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		},
		"iron-transition": {
			"content_scale_factor": 1.0,
			"crop": [
				329,
				146,
				823,
				673
			],
			"pixels": [
				1480,
				832
			],
			"window_size": [
				1480,
				850
			]
		}
	},
	"source_revision": "3af38ea9635445c4e415fef8acd688859fd26649",
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 47018,
		"generation": 4,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 9,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 9,
		"session_id": "75e1e395364491b8c8cb06246f9961b1"
	}
}
```
