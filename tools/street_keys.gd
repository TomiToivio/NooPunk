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
	print("STREET_KEYS failures=", failures)
	quit(1 if failures else 0)
