extends GodotTest
## Executable checks for the adventure layer added on 24 December 2026 (#1365).
##
## The street is a simulation and adventure first: more things answer to E, none of them
## hands out a case clue, and the launch HUD does not pitch a gun. These tests step the
## same code paths the game reaches.

const SCENE_PATH := "res://scenes/romppainen/street.tscn"


func _scene_in_tree() -> Node:
	var packed: PackedScene = load(SCENE_PATH)
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	return scene


func test_the_street_has_six_interactables() -> void:
	var scene := _scene_in_tree()
	var constants: Dictionary = scene.get_script().get_script_constant_map()
	var pois: Array = constants["POINTS_OF_INTEREST"]
	check_eq(pois.size(), 6, "six things answer to E on the street")
	var ids: Array[String] = []
	for poi in pois:
		ids.append(str(poi["id"]))
	for expected in ["noodle_vendor", "dumpster", "neighbour", "tram_stop", "kiosk", "crossing"]:
		check(ids.has(expected), "the street lists " + expected)
	scene.free()


func test_the_new_interactables_are_reachable_and_add_notes() -> void:
	var scene := _scene_in_tree()
	var state: NooPunkCaseState = scene.get("state")
	check(state.can_use_object("tram_stop"), "the tram stop is usable")
	check(state.can_use_object("kiosk"), "the kiosk is usable")
	var before := state.journal.size()
	state.apply_effects(state.object_definition("tram_stop").get("effects", []))
	state.apply_effects(state.object_definition("kiosk").get("effects", []))
	check_eq(state.journal.size(), before + 2, "each new object adds one journal note")
	check(state.start_dialogue("neighbour"), "the neighbour dialogue starts")
	state.end_dialogue()
	check_eq(state.clues.size(), 0, "the extra interactables do not hand out case clues")
	scene.free()


func test_walking_does_not_start_the_fight() -> void:
	var scene := _scene_in_tree()
	check(not bool(scene.get("fight_active")), "the shoot-out has not started at spawn")
	check_eq(int(scene.get("player_hp")), 5, "Harri is unhurt")
	for i in 30:
		scene.call("_update_fight", 0.05)
	check(not bool(scene.get("fight_active")), "walking the street never starts the shoot-out")
	scene.free()


func test_the_launch_hud_does_not_advertise_the_gun() -> void:
	var scene := _scene_in_tree()
	var goal: Label = scene.get("goal_label")
	var fight: Label = scene.get("fight_label")
	check(not goal.text.to_lower().contains("shoot"), "the goal line does not pitch shooting")
	check(not fight.text.to_lower().contains("click"), "the idle fight line does not order a shot")
	check(not fight.visible and scene.enemies.is_empty(), "No opponents or combat HUD while exploring")
	scene.free()
