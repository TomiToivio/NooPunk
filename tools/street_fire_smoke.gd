extends SceneTree
## godot --headless --fixed-fps 60 --script tools/street_fire_smoke.gd
const Fire := preload("res://scenes/romppainen/street_fire.gd")
var failures := 0


func _initialize() -> void:
	_play.call_deferred()


func _check(ok: bool, message: String) -> void:
	if not ok:
		push_error(message)
		failures += 1


func _play() -> void:
	change_scene_to_file("res://scenes/romppainen/street.tscn")
	await scene_changed
	var game: Fire = current_scene.arcade
	var start: Vector2 = current_scene.player.position
	var dt := 1.0 / 60
	for frame in 300:
		game.tick(dt, start, Vector2.ZERO, false)
	_check(game.hp == 3 and game.shots.is_empty(), "No surprise damage before firing")
	game.tick(dt, start, Vector2(220, 130), true)
	for frame in 20:
		game.tick(dt, start, Vector2.ZERO, false)
	_check(game.shots.is_empty(), "Building should stop the first shot")
	for frame in 720:
		game.tick(dt, start, Vector2.ZERO, false)
	_check(game.phase == Fire.Phase.DOWN, "Standing still under fire must lose")
	var key := InputEventKey.new()
	key.physical_keycode = KEY_R
	key.keycode = KEY_R
	key.pressed = true
	current_scene._unhandled_input(key)
	_check(game.phase == Fire.Phase.LIVE, "Retry stays in the drill")
	_check(game.hp == 3 and game.drones.size() == 5, "Restart resets the encounter")
	for target in Fire.POSTS:
		game.tick(dt, start, target, true)
		for frame in 12:
			game.tick(dt, start, target, false)
	for frame in 90:
		game.tick(dt, start, start, false)
	_check(game.phase == Fire.Phase.CLEAR and game.shots.is_empty(), "Five aimed shots win")
	_check(current_scene.state.clues.is_empty(), "Combat must not award evidence")
	print("STREET_FIRE failures=", failures)
	quit(failures)
