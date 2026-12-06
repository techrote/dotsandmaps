# CyberSand private two-pilot Workbench probe

## What was actually run
Linux Godot 4.7.2, pinned CyberSand evaluator revision
3af38ea9635445c4e415fef8acd688859fd26649. A 512 × 512 ordinary Workbench
loaded two stock Arcadelanders under the same physical session. Independent
input for actor 1 was synthesized at the ordinary host entry point. A
separate client process delivered small UDP input packets over loopback
for actor 2. The host owned both bodies and admitted actions through
`submit_workbench_action`, never client-supplied poses. The host also
returned completed-state samples of the second actor.

Eight asserts passed. By Rapier tick 180 (native tick 179) both bodies
had moved about 33 cells in opposite horizontal directions. The client
received 76 acknowledgements, and the remote inputs did not steal
Workbench's local pilot slot. This is evidence of a usable input seam,
not a LAN or internet playtest. No non-loopback listener or new engine
mode was installed. No shared video was transmitted. The controls are
a test fixture, not driver assist or autopilot.

## Recommended first playable implementation
- One host runs the actual Workbench and owns terrain, liquids, physics
  and both actors. One person at the local keyboard; one guest with a
  viewer and a dedicated actor ID. The guest sees a low-latency view
  of the host (ideally a guest-follow camera) and sends only inputs.
- Avoid synchronized cellular simulation or cross-platform lockstep for
  v0. The repo's determinism admission covers bounded fixtures, not
  production cross-platform lockstep.
- Reuse the tested Workbench action seam. Replace loopback-only fixture
  transport with a deliberately private authenticated connection.
  Host binds each guest to one actor and expires or neutralizes inputs
  on dropout, pause, death, reset or world change. No public port,
  remote editor permissions or arbitrary commands in v0.
- For the first handoff, deliver an ordinary Workbench-host evaluation
  build and a small guest entry point. Qualify Windows host plus another
  machine, recorded shared fly-by and interaction, disconnect/rejoin
  without wrong-actor input, and measured input-to-visible-motion under
  jitter. Only then add a third seat or NPC pilots. NPC/guest controls
  should use the same tick-bound input seam, not add flight assistance.

The scripts below are a loopback-only experiment. Run from the Dot
workshop workspace with the pinned imported evaluator. They are not
a WAN service or a security claim.


## host.gd

```gdscript
extends "res://tools/qualify_workbench_strata2.gd"

class TwoPilotHost extends "res://scripts/main.gd":
	var wire := PacketPeerUDP.new()
	var source_port := 0
	var seq := 0
	var remote_accepted := 0
	var local_accepted := 0
	var bad := 0
	var last_input_tick := -100
	var accepted_on_tick := -1
	const PORTS := {"q":false,"e":false,"s":false,"boost":false}
	func _publish_workbench_keyboard() -> void:
		if paused or physical_actor_session == null: return
		var tick: int=physical_actor_session.tick
		if physical_actor_session.submit_workbench_action(1,{"move":Vector2(-0.12,-0.125)},PORTS,false):
			local_accepted+=1
		for ignored: int in mini(16,wire.get_available_packet_count()):
			var b:=wire.get_packet()
			if b.size()!=12 or wire.get_packet_ip()!="127.0.0.1":
				bad+=1
				continue
			if source_port==0: source_port=wire.get_packet_port()
			var n:=b.decode_u32(0)
			var move:=Vector2(b.decode_float(4),b.decode_float(8))
			if wire.get_packet_port()!=source_port or n<=seq or not move.is_finite() or absf(move.x)>1.0 or absf(move.y)>1.0:
				bad+=1
				continue
			if not physical_actor_session.submit_workbench_action(2,{"move":move},PORTS,false): continue
			seq=n
			remote_accepted+=1
			last_input_tick=tick
			accepted_on_tick=tick
			var pose: Vector2=physical_actor_session.workbench_actor_state(2).position
			var pack:=PackedByteArray()
			pack.resize(16)
			pack.encode_u32(0,seq)
			pack.encode_u32(4,tick)
			pack.encode_float(8,pose.x)
			pack.encode_float(12,pose.y)
			wire.set_dest_address("127.0.0.1",source_port)
			wire.put_packet(pack)

func run()->void:
	phase="loopback-two-pilot"
	scene_id="native-workbench-two-pilot-probe"
	output=OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless=true
	record={"build":"3af38ea9635445c4e415fef8acd688859fd26649","not_a_public_server":true,"host_dry_run":true}
	set_meta("cybersand_feature","shared_workbench")
	var bridge:Object=ClassDB.instantiate(&"CyberDemoBridge")
	set_meta("cybersand_playable_recovery",{"workbench":Setup.fresh(bridge.call(&"default_liquid_policy"),Vector2i(512,512))})
	host=load("res://main.tscn").instantiate()
	host.set_script(TwoPilotHost)
	root.add_child(host);current_scene=host
	wb=host.shared_workbench
	for c:SpinBox in wb._extent:c.value=512
	if not await until(idle,"ordinary Workbench bootstrap",70000):finish();return
	strata=wb.ensure_strata()
	var extent:=Vector2i(512,512)
	var setup:=Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
	setup.edits=[[0,460,512,52,58]]
	var a:=Setup.instance("arcadelander",1,Vector2(190,255))
	var b:=Setup.instance("arcadelander",2,Vector2(320,255))
	for v:Dictionary in [a,b]:
		v.control.source="human"
		v.control.enabled=true
	setup.actors=[a,b]
	setup.selected=1;setup.next_id=3
	if not check(strata.load_document({"setup":setup,"document":Document.default_document(extent)}),"spawn two stock pilots in one Workbench"):finish();return
	if not await until(func()->bool:return idle() and host.physical_actor_session!=null and not host.physical_actor_session.workbench_actor_state(2).is_empty(),"native bodies ready",70000):finish();return
	if not check(wb.pilot_instance(1),"local keyboard slot remains the first body"):finish();return
	if not check(host.wire.bind(34927,"127.0.0.1")==OK,"private loopback UDP bind"):finish();return
	var s:Node=host.physical_actor_session
	var a0:Vector2=s.workbench_actor_state(1).position
	var b0:Vector2=s.workbench_actor_state(2).position
	if not check(wb.toggle_pause(),"ordinary Workbench starts"):finish();return
	if not await until(func()->bool:return host.remote_accepted>=20 and s.tick>=60,"remote actions received and submitted",30000):finish();return
	await until(func()->bool:return s.tick>=180,"both pilots advance",20000)
	var a1:Vector2=s.workbench_actor_state(1).position
	var b1:Vector2=s.workbench_actor_state(2).position
	record.local={"start":[a0.x,a0.y],"end":[a1.x,a1.y],"accepted":host.local_accepted}
	record.remote={"start":[b0.x,b0.y],"end":[b1.x,b1.y],"accepted":host.remote_accepted,"sequence":host.seq}
	record.identity=play_identity()
	check(a1.distance_to(a0)>12 and b1.distance_to(b0)>12,"both authoritative bodies respond to their own input")
	check(absf((a1.x-a0.x)-(b1.x-b0.x))>8.0,"different input yields different body trajectories")
	check(wb.pilot_id()==1 and s.slot_for_instance(1)!=s.slot_for_instance(2),"local selection and remote slot stay separate")
	wb.toggle_pause()
	host.wire.close()
	finish()
```

## client.py

```python
"""Separate UDP client; sends input, not position or world state."""
from pathlib import Path
import json,socket,struct,time
p=Path(__file__).resolve().parent
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.settimeout(0.06)
target=('127.0.0.1',34927)
rows=[]; seq=0
deadline=time.monotonic()+112
while time.monotonic()<deadline:
    seq+=1
    s.sendto(struct.pack('<Iff',seq,0.12,-0.125),target)
    try:
        b,src=s.recvfrom(256)
        if src==target and len(b)==16:
            rows.append(struct.unpack('<IIff',b))
    except TimeoutError: pass
    if rows and rows[-1][1]>=172: break
    time.sleep(0.028)
(p/'evidence/client.json').write_text(json.dumps({'acks':len(rows),'first':rows[0] if rows else None,'last':rows[-1] if rows else None},indent=2))
if len(rows)<20: raise SystemExit(1)
```

## run.sh

```bash
#!/bin/bash
set -eu
P="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$P/.." && pwd)"
cd "$root"
# Share the sandbox network namespace; do not expose any listener beyond loopback.
exec 9>gen-last8-pack/.active-map.lock
flock -w 700 9
export STRATA_EVIDENCE="$P/evidence" STRATA_REPORT="$P/evidence/host.json"
export XDG_DATA_HOME="$P/profile/data" XDG_CACHE_HOME="$P/profile/cache" XDG_CONFIG_HOME="$P/profile/config"
mkdir -p "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME"
python "$P/client.py" >"$P/evidence/client.log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
timeout 135 godot --headless --audio-driver Dummy --path "$root/strata-techn0006/engine/godot" --script "$P/host.gd" >"$P/evidence/host.log" 2>&1
wait "$pid"
```

## evidence/host.json

```json
{
	"build": "3af38ea9635445c4e415fef8acd688859fd26649",
	"checks": 8,
	"completed": true,
	"failures": [],
	"host_dry_run": true,
	"identity": {
		"actor_body_ids": [
			"380087838318",
			"380154947186",
			"380222056054",
			"380289164922",
			"380859590289",
			"380926699157",
			"380993808025",
			"381060916893"
		],
		"actor_session_id": "379936843366",
		"native_tick": 179,
		"physical_epoch": 1,
		"rapier_tick": 180,
		"worker_id": "-9223371939446257917",
		"world_generation": 3
	},
	"local": {
		"accepted": 191,
		"end": [
			157.047439575195,
			264.176025390625
		],
		"start": [
			190.0,
			255.0
		]
	},
	"not_a_public_server": true,
	"remote": {
		"accepted": 76,
		"end": [
			352.733428955078,
			264.110290527344
		],
		"sequence": 139,
		"start": [
			320.0,
			255.0
		]
	},
	"teardown": {
		"cache_hits": 0,
		"construction_usec": 35512,
		"generation": 2,
		"last_edit_usec": 0,
		"layers": {},
		"native_snapshot_calls": 3,
		"native_world_count": 0,
		"owns_play_world": false,
		"pending_native_world_count": 0,
		"pending_token": -1,
		"retired_worlds": 3,
		"session_id": "3ed4af916b50df4281271f9a9f36a981"
	}
}
```

## evidence/client.json

```json
{
  "acks": 76,
  "first": [
    64,
    2,
    320.0,
    255.01998901367188
  ],
  "last": [
    139,
    173,
    350.0060119628906,
    262.0226135253906
  ]
}
```
