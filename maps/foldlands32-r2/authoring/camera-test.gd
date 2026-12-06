extends SceneTree

# Synthetic camera sweep of the pinned production transforms.
# Does not replace the Workbench renderer or count as a live flight/capture.
const Rear = preload("res://scripts/depth/workbench_strata_presentation.gd")
const Pixel = preload("res://scripts/pixel_camera_transform.gd")
class PanStand extends Control:
	var camera_origin := Vector2(120.0, 133.0)
	var current_view_size := Vector2i(320, 180)
	var factor := 2.0

	func view_content_rect() -> Rect2:
		return Rect2(Vector2.ZERO, Vector2(current_view_size) * factor)

func _initialize() -> void:
	call_deferred("_probe")

func _probe() -> void:
	var host := PanStand.new()
	var rear_view := TextureRect.new()
	var rear = Rear.new()
	root.add_child(host)
	host.add_child(rear_view)
	host.add_child(rear)
	if not rear.prepare(Vector2i(512, 512)):
		printerr(rear.last_error)
		quit(1)
		return
	rear.host = host
	rear._view = rear_view
	var landmark := Vector2(199.0, 160.0)
	var batches: Array = []
	for scale: float in [1.0,1.5,2.0,3.0]:
		host.factor = scale
		var frames: Array = []
		for i: int in range(9):
			host.camera_origin = Vector2(120.0+i*0.25, 133.0)
			rear._document = {"presentation":{"enabled":true,"parallax_strength":0.0},
				"planes":[{"id":"background","visible":true,"depth":0.9}]}
			var back: Vector2 = rear.layer_to_screen(landmark, "background")
			var tr := Pixel.presentation_screen_transform(host.camera_origin,host.current_view_size,
				host.view_content_rect(),Transform2D.IDENTITY,Vector2(192,332))
			var play: Vector2 = tr * landmark
			frames.append({"requested_origin_x":host.camera_origin.x,"play_x":play.x,"rear_x":back.x,
				"rear_minus_play_px":snappedf(back.x-play.x,0.0001)})
		batches.append({"px_per_cell":scale,"frames":frames})
	# Confirm zeroing presentation hides decorative planes, not Play.
	rear._document = {"presentation":{"enabled":false,"parallax_strength":0.0},
		"planes":[{"id":"background","visible":true,"depth":0.9}]}
	var fallback := rear.effective_visible("play") and not rear.effective_visible("background")
	print("FOLDLANDS_CAMERA ", JSON.stringify({"save_plane_optout":fallback,"batches":batches}))
	quit(0 if fallback else 1)
