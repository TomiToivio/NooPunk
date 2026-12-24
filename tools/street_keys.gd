extends SceneTree
## Exercise the #1350 launch scene with keyboard events and actual physics ticks.
## godot --headless --fixed-fps 60 --script res://tools/street_keys.gd

func _initialize() -> void:
	_play.call_deferred()

func _key(code: Key, down: bool) -> void:
	var event := InputEventKey.new()
	event.physical_keycode = code
	event.keycode = code
	event.pressed = down
	Input.parse_input_event(event)
	Input.flush_buffered_events()

func _press(code: Key, ticks := 1) -> void:
	_key(code, true)
	for i in ticks:
		await physics_frame
	_key(code, false)
	await physics_frame

var failures := 0

func _check(ok: bool, message: String) -> void:
	if not ok:
		push_error(message)
		failures += 1

func _play() -> void:
	change_scene_to_file(ProjectSettings.get_setting("application/run/main_scene"))
	await scene_changed
	await physics_frame
	var street := current_scene
	var start: Vector2 = street.player.position
	var click := InputEventMouseButton.new()
	click.button_index = MOUSE_BUTTON_LEFT
	click.pressed = true
	Input.parse_input_event(click)
	Input.flush_buffered_events()
	await _press(KEY_S, 22)
	click.pressed = false
	Input.parse_input_event(click)
	Input.flush_buffered_events()
	_check(street.arcade.phase == street.StreetFire.Phase.READY and street.arcade.shots.is_empty(), "Clicks are harmless while walking")
	var curb: Vector2 = street.walker.position
	await _press(KEY_E, 30)
	_check(street.walker.position.y > curb.y + 10, "Request green and watch the pedestrian cross")
	_check(street.state.clues.is_empty(), "Crossing grants no evidence")
	for frame in 600:
		await physics_frame
	_check(street.walker.position.y < 440 and street.walker.position.y > 360, "Pedestrian crosses back without input")
	await _press(KEY_R)
	await process_frame
	await physics_frame
	street = current_scene
	await _press(KEY_RIGHT, 10)
	_check(street.player.position.x > start.x, "Right arrow must move Harri")
	await _press(KEY_R)
	await process_frame
	await physics_frame
	street = current_scene
	await _press(KEY_D, 50)
	await _press(KEY_W, 23)
	_check(street.player.position.distance_to(Vector2(470, 250)) < 10, "Walk to Ilona")
	await _press(KEY_E)
	await _press(KEY_1)
	await _press(KEY_1)
	_check(street.state.has_clue("vendor_statement"), "Ask about the courier")
	await _press(KEY_S, 36)
	await _press(KEY_D, 132)
	_check(street.player.position.distance_to(Vector2(760, 330)) < 10, "Walk to dumpster")
	await _press(KEY_E)
	_check(street.state.has_clue("synthetic_receipt"), "Inspect dumpster")
	_check(street.state.finished and street.ending_panel.visible, "Show solved case")
	await _press(KEY_R)
	await process_frame
	await physics_frame
	_check(current_scene.player.position == start, "Restart at spawn")
	_check(current_scene.state.clues.is_empty() and not current_scene.state.finished, "Reset case")
	await _press(KEY_W, 80)
	await _press(KEY_A, 80)
	var x: float = current_scene.player.position.x
	_check(x >= 309 and x <= 311, "West wall stops Harri")
	await _press(KEY_R)
	await process_frame
	await physics_frame
	street = current_scene
	await _press(KEY_D, 50)
	await _press(KEY_W, 23)
	await _press(KEY_E)
	await _press(KEY_F)
	_check(street.state.in_dialogue() and street.arcade.phase == street.StreetFire.Phase.READY, "Drill blocked during conversation")
	await _press(KEY_1)
	await _press(KEY_1)
	await _press(KEY_F, 50)
	_check(street.arcade.phase == street.StreetFire.Phase.LIVE and not street.arcade.shots.is_empty(), "F starts the drill")
	await _press(KEY_R)
	_check(street.arcade.hp == 3 and street.arcade.shots.is_empty(), "Retry clears projectiles")
	await _press(KEY_ESCAPE)
	_check(street.arcade.phase == street.StreetFire.Phase.READY and street.state.has_clue("vendor_statement"), "Exit retains evidence")
	await _press(KEY_E)
	_check(street.state.in_dialogue(), "Can talk again after the drill")
	print("STREET_KEYS failures=", failures)
	quit(1 if failures else 0)
