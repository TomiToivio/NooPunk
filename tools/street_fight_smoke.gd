extends SceneTree
## Headless play-loop smoke for the street fight layer (#1365).
##
##   godot --headless --path . --fixed-fps 60 --script res://tools/street_fight_smoke.gd
##
## Boots the real launch scene and plays a brief fight with real input events and physics
## ticks: a mouse click fires along the aim, two hits down a goon, downing all three clears
## the street, Space starts a dodge, and one hit at 1 HP raises the retry panel. The case path
## has its own independent smokes (street_smoke.gd, street_keys.gd).

var failures: Array[String] = []


func _check(condition: bool, message: String) -> void:
	if not condition:
		failures.append(message)


func _click() -> void:
	var event := InputEventMouseButton.new()
	event.button_index = MOUSE_BUTTON_LEFT
	event.pressed = true
	event.position = Vector2(640.0, 360.0)
	Input.parse_input_event(event)
	Input.flush_buffered_events()
	var release := InputEventMouseButton.new()
	release.button_index = MOUSE_BUTTON_LEFT
	release.pressed = false
	release.position = Vector2(640.0, 360.0)
	Input.parse_input_event(release)
	Input.flush_buffered_events()


func _key(code: Key) -> void:
	var event := InputEventKey.new()
	event.physical_keycode = code
	event.keycode = code
	event.pressed = true
	Input.parse_input_event(event)
	Input.flush_buffered_events()
	var up := InputEventKey.new()
	up.physical_keycode = code
	up.keycode = code
	up.pressed = false
	Input.parse_input_event(up)
	Input.flush_buffered_events()


func _wait(ticks: int) -> void:
	for i in ticks:
		await physics_frame


func _play() -> void:
	change_scene_to_file(ProjectSettings.get_setting("application/run/main_scene"))
	await scene_changed
	await physics_frame
	var scene := current_scene
	_click()
	await _wait(3)
	_check(scene.enemies.is_empty() and scene.shots.is_empty(), "No surprise fight")
	var origin: Vector2 = scene.player.position
	scene.player.position = scene.SPARRING_SIGN
	await _wait(3)
	_check(not scene.sparring, "Walking to the sign is peaceful")
	_key(KEY_E)
	await _wait(2)
	_check(scene.sparring and scene.street_life.alert, "E starts sparring at the sign")
	_key(KEY_ESCAPE)
	await _wait(2)
	_check(not scene.sparring and not scene.street_life.alert, "Escape restores the street")
	scene.player.position = origin
	_key(KEY_G)

	_check((scene.get("enemies") as Array).size() == 3, "three goons spawn")
	_check(int(scene.get("player_hp")) == 5, "the player starts at 5 HP")

	# First goon: park it in front of the player and take it down with two real clicks.
	var enemy: Dictionary = (scene.get("enemies") as Array)[0]
	var player: Node2D = scene.get("player")
	enemy["position"] = player.position + Vector2(120.0, 0.0)
	enemy["node"].position = (enemy["position"] as Vector2) - Vector2(10.0, 10.0)
	enemy["cooldown"] = 99.0
	scene.set("aim_direction", Vector2.RIGHT)
	_click()
	_check((scene.get("shots") as Array).size() == 1, "a click spawns a shot")
	await _wait(30)
	_check(int(enemy["hp"]) == 1, "the first shot hits the goon once")
	await _wait(20)
	_click()
	await _wait(35)
	_check(int(enemy["hp"]) == 0, "the second click downs the goon")
	_check(not bool(enemy["node"].visible), "the downed goon is hidden")

	# The other two go down the same way.
	for other in scene.get("enemies") as Array:
		if int(other["hp"]) <= 0:
			continue
		other["position"] = player.position + Vector2(110.0, 0.0)
		other["node"].position = (other["position"] as Vector2) - Vector2(10.0, 10.0)
		other["hp"] = 1
		other["cooldown"] = 99.0
		scene.set("aim_direction", Vector2.RIGHT)
		await _wait(15)
		_click()
		await _wait(30)
	_check(str(scene.get("fight_outcome")) == "won", "downing all three wins the street")

	# Dodge: Space gives a short invulnerability window.
	await _wait(70)
	_key(KEY_SPACE)
	await physics_frame
	_check(float(scene.get("dodge_timer")) > 0.0, "Space starts a dodge")

	# Lose: one hit at 1 HP raises the retry panel.
	scene.set("player_hp", 1)
	scene.set("fight_active", true)
	scene.set("fight_outcome", "")
	scene.set("dodge_timer", 0.0)
	scene.set("dodge_cooldown", 0.0)
	scene.call("_spawn_shot", player.position, Vector2.ZERO, false)
	await _wait(3)
	_check(int(scene.get("player_hp")) == 0, "the last hit downs the player")
	_check(str(scene.get("fight_outcome")) == "lost", "the fight is marked lost")
	_check(bool(scene.get("fight_panel").visible), "the retry panel is up")

	_key(KEY_R)
	_check(scene.player_hp == 5 and scene.enemies.size() == 3 and scene.shots.is_empty(), "Fresh sparring round")
	_key(KEY_ESCAPE)
	await _wait(2)
	_check(not scene.sparring and not scene.fight_panel.visible and scene.enemies.is_empty(), "Leave after retry")
	for failure in failures:
		push_error(failure)
	print("STREET_FIGHT failures=", failures.size())
	quit(1 if not failures.is_empty() else 0)


func _initialize() -> void:
	_play.call_deferred()
