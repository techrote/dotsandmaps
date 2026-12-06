extends SceneTree
func _initialize()->void:
	run.call_deferred()
func run()->void:
	var source:=OS.get_environment("ARC_DATA")
	var recipe:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://../examples/worldgen/district-arcology.json"))
	var gen:Object=ClassDB.instantiate(&"CyberWorldGenerator")
	for n in 4:
		recipe.seed=161803+[0,718,3797,9107][n]
		var init:Dictionary=gen.configure(recipe)
		print("GEN ",n," ",init)
		if not init.get("ok",false):quit(1);return
		var mat:=PackedByteArray()
		mat.resize(2048*2048)
		var lut:={}
		for cy in range(-4,12):
			for cx in range(-8,8):
				var d:Dictionary=gen.generate_chunk(Vector2i(cx,cy))
				if not d.get("ok",false) or not d.has("cells"):push_error(str(d));quit(2);return
				var p:PackedByteArray=d.cells
				for v in 128:
					var index:=((cy+4)*128+v)*2048+(cx+8)*128
					for u in 128:mat[index+u]=p[v*128+u]
		var dest:=FileAccess.open(source+"/raw/gen"+str(n)+".bin",FileAccess.WRITE)
		dest.store_buffer(mat);dest.close()
		var h:=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(mat)
		print("NATIVE GEN 2048 ",n," ",h.finish().hex_encode())
	quit()
