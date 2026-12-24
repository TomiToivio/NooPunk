extends GodotTest
## Executable checks for the optional street fight layer (#1365).
##
## The fight sits on top of the #1350 street as an *optional encounter*: the street is
## peaceful by default — walking past the goons starts nothing and the HUD shows no HP or
## hostile count — and pressing E on a goon starts the fight. Then: move, aim with the mouse,
## click to fire, Space to dodge, buildings are cover, and a brief shoot-out against three
## goons ends in "won" or "lost" with an immediate R retry. These tests drive the scene's own
## methods, so they exercise the same code path a click or a key press reaches.

const SCENE_PATH := "res://scenes/romppainen/street.tscn"
const STEP := 0.05


func _scene_in_tree() -> Node:
	var packed: PackedScene = load(SCENE_PATH)
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	return scene


func _step(scene: Node, seconds: float) -> void:
	var remaining := seconds
	while remaining > 0.0:
		scene.call("_update_fight", STEP)
		remaining -= STEP


func _clear_shots(scene: Node) -> void:
	for shot in (scene.get("shots") as Array).duplicate():
		scene.call("_remove_shot", shot)


func _start_encounter(scene: Node) -> void:
	scene.call("_start_fight")


func test_the_street_starts_peaceful_and_the_goons_are_off_the_detective_path() -> void:
	var scene := _scene_in_tree()
	check_eq((scene.get("enemies") as Array).size(), 3, "three goons spawn on the street")
	check_eq(int(scene.get("player_hp")), 5, "the player starts at full HP")
	check_eq(str(scene.get("fight_outcome")), "", "the fight starts undecided")
	check(not bool(scene.get("fight_active")), "no fight is running at the start")
	check(not bool(scene.get("hp_label").visible), "peaceful default: the HUD shows no HP")
	check(not bool(scene.get("fight_label").visible), "peaceful default: the HUD shows no fight line")
	check(str(scene.get("hp_label").text) == "HP 5/5", "the HP text is full but hidden at the start")
	for enemy in scene.get("enemies") as Array:
		var pos: Vector2 = enemy["position"]
		check(pos.distance_to(Vector2(470.0, 250.0)) > 150.0, "a goon spawns away from the vendor")
		check(pos.distance_to(Vector2(760.0, 330.0)) > 150.0, "a goon spawns away from the dumpster")
	scene.free()


func test_walking_past_the_goons_never_starts_a_fight() -> void:
	var scene := _scene_in_tree()
	var player: Node2D = scene.get("player")
	var enemy: Dictionary = (scene.get("enemies") as Array)[0]
	player.position = (enemy["position"] as Vector2) + Vector2(40.0, 0.0)
	_step(scene, 0.5)
	check(not bool(scene.get("fight_active")), "standing next to a goon does not start a fight")
	check_eq((scene.get("shots") as Array).size(), 0, "nobody shoots on their own")
	check_eq(int(scene.get("player_hp")), 5, "the player is unhurt")
	check(not bool(scene.get("hp_label").visible), "the HUD stays quiet without an encounter")
	scene.free()


func test_confronting_a_goon_starts_the_optional_encounter() -> void:
	var scene := _scene_in_tree()
	var player: Node2D = scene.get("player")
	var enemy: Dictionary = (scene.get("enemies") as Array)[0]
	player.position = (enemy["position"] as Vector2) + Vector2(40.0, 0.0)
	scene.call("_interact")
	check(bool(scene.get("fight_active")), "E on a goon starts the encounter")
	check(bool(scene.get("hp_label").visible), "the encounter shows the HP readout")
	check(bool(scene.get("fight_label").visible), "the encounter shows the fight line")
	check(str(scene.get("fight_label").text).contains("Fight!"), "the HUD says the fight is on")
	check_eq((scene.get("shots") as Array).size(), 0, "starting the encounter fires nothing by itself")
	scene.free()


func test_fire_spawns_a_shot_and_respects_the_cooldown() -> void:
	var scene := _scene_in_tree()
	scene.set("aim_direction", Vector2.RIGHT)
	check(not bool(scene.call("_fire")), "no firing on the peaceful street")
	_start_encounter(scene)
	check(bool(scene.call("_fire")), "the first click fires inside the encounter")
	check_eq((scene.get("shots") as Array).size(), 1, "one shot exists after firing")
	var shot: Dictionary = (scene.get("shots") as Array)[0]
	check((shot["velocity"] as Vector2).x > 0.0, "the shot flies along the aim direction")
	check(not bool(scene.call("_fire")), "the cooldown refuses an immediate second shot")
	check_eq((scene.get("shots") as Array).size(), 1, "no second shot was spawned")
	scene.free()


func test_buildings_are_cover() -> void:
	var scene := _scene_in_tree()
	scene.call("_spawn_shot", Vector2(600.0, 100.0), Vector2(600.0, 0.0), true)
	_step(scene, 0.1)
	check((scene.get("shots") as Array).is_empty(), "a shot into a building is stopped")
	scene.call("_spawn_shot", Vector2(600.0, 230.0), Vector2(600.0, 0.0), true)
	_step(scene, 0.1)
	check_eq((scene.get("shots") as Array).size(), 1, "a shot down the open street keeps flying")
	scene.free()


func test_two_hits_down_a_goon_and_downing_all_wins_the_street() -> void:
	var scene := _scene_in_tree()
	_start_encounter(scene)
	var enemies: Array = scene.get("enemies")
	var player: Node2D = scene.get("player")
	var target: Dictionary = enemies[0]
	target["position"] = player.position + Vector2(160.0, 0.0)
	target["node"].position = (target["position"] as Vector2) - Vector2(10.0, 10.0)
	target["cooldown"] = 99.0
	scene.set("aim_direction", Vector2.RIGHT)
	check(bool(scene.call("_fire")), "the first shot fires")
	_step(scene, 0.35)
	check_eq(int(target["hp"]), 1, "one hit takes the goon to 1 HP")
	scene.set("fire_cooldown", 0.0)
	check(bool(scene.call("_fire")), "the second shot fires")
	_step(scene, 0.35)
	check_eq(int(target["hp"]), 0, "the second hit downs the goon")
	check(not bool(target["node"].visible), "the downed goon is hidden")
	check_eq(int(scene.call("_living_enemies")), 2, "two goons remain")
	for enemy in enemies:
		if int(enemy["hp"]) <= 0:
			continue
		enemy["position"] = player.position + Vector2(120.0, 0.0)
		enemy["node"].position = (enemy["position"] as Vector2) - Vector2(10.0, 10.0)
		enemy["hp"] = 1
		enemy["cooldown"] = 99.0
		scene.set("fire_cooldown", 0.0)
		scene.set("aim_direction", Vector2.RIGHT)
		scene.call("_fire")
		_step(scene, 0.25)
	check_eq(int(scene.call("_living_enemies")), 0, "no goon is left standing")
	check_eq(str(scene.get("fight_outcome")), "won", "the street is clear")
	check(str(scene.get("fight_label").text).contains("clear"), "the HUD says the street is clear")
	check_eq((scene.get("enemies") as Array).size(), 3, "the goons stay in the list, downed")
	scene.free()


func test_the_fight_pauses_in_dialogue_and_the_detective_path_still_closes() -> void:
	var scene := _scene_in_tree()
	_start_encounter(scene)
	var state: NooPunkCaseState = scene.get("state")
	var player: Node2D = scene.get("player")
	state.start_dialogue("noodle_vendor")
	check(not bool(scene.call("_fire")), "no firing while a dialogue is open")
	scene.call("_spawn_shot", player.position, Vector2.ZERO, false)
	_step(scene, 0.3)
	check_eq(int(scene.get("player_hp")), 5, "the fight is paused while the dialogue is open")
	state.end_dialogue()
	_step(scene, 0.05)
	check(int(scene.get("player_hp")) < 5, "the same shot hurts once the dialogue closes")
	state.add_clue("vendor_statement")
	state.add_clue("synthetic_receipt")
	check(state.finished, "the two clues still close the case")
	check(bool(scene.get("ending_panel").visible), "the ending overlay is up")
	check(not bool(scene.call("_fire")), "no firing over the ending overlay")
	scene.free()


func test_dodge_grants_a_short_invulnerability_with_a_cooldown() -> void:
	var scene := _scene_in_tree()
	check(not bool(scene.call("_dodge")), "no dodging on the peaceful street")
	_start_encounter(scene)
	var player: Node2D = scene.get("player")
	check(bool(scene.call("_dodge")), "Space starts a dodge")
	check(float(scene.get("dodge_timer")) > 0.0, "the dodge is active")
	check(not bool(scene.call("_dodge")), "the dodge has a cooldown")
	scene.call("_spawn_shot", player.position, Vector2.ZERO, false)
	_step(scene, 0.05)
	check_eq(int(scene.get("player_hp")), 5, "a shot that lands while dodging does no harm")
	_clear_shots(scene)
	_step(scene, 0.3)
	scene.call("_spawn_shot", player.position, Vector2.ZERO, false)
	_step(scene, 0.05)
	check_eq(int(scene.get("player_hp")), 4, "once the dodge ends, a shot hurts")
	scene.free()


func test_losing_the_fight_shows_the_retry_panel() -> void:
	var scene := _scene_in_tree()
	_start_encounter(scene)
	var player: Node2D = scene.get("player")
	scene.set("player_hp", 1)
	scene.call("_spawn_shot", player.position, Vector2.ZERO, false)
	_step(scene, 0.05)
	check_eq(int(scene.get("player_hp")), 0, "the last hit downs the player")
	check_eq(str(scene.get("fight_outcome")), "lost", "the fight is lost")
	check(bool(scene.get("fight_panel").visible), "the retry panel is up")
	check(str(scene.get("fight_text").text).contains("R"), "the panel names the retry key")
	check(not bool(scene.call("_fire")), "a downed player cannot fire")
	check(not bool(scene.call("_dodge")), "a downed player cannot dodge")
	scene.free()
