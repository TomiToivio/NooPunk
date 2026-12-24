extends GodotTest
## Executable checks for the street's adventure layer (24 December 2026).
##
## The street is a simulation and adventure first: passers-by walk the lanes, five things
## answer to E, and none of it needs the gun. These tests step the same code the game does.

const SCENE_PATH := "res://scenes/romppainen/street.tscn"


func _scene_in_tree() -> Node:
	var packed: PackedScene = load(SCENE_PATH)
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	return scene


func test_the_street_has_three_passers_by() -> void:
	var scene := _scene_in_tree()
	var life: Node2D = scene.get("life")
	check(life != null, "the street builds the street-life node")
	var walkers: Array = life.get("walkers")
	check_eq(walkers.size(), 3, "three passers-by walk the lanes")
	for walker in walkers:
		check((walker["colour"] as Color).a > 0.0, "every walker is drawable")
		check(float(walker["speed"]) > 0.0, "every walker walks")
	scene.free()


func test_a_walker_turns_at_the_end_of_the_lane() -> void:
	var scene := _scene_in_tree()
	var life: Node2D = scene.get("life")
	var walkers: Array = life.get("walkers")
	var walker: Dictionary = walkers[0]
	life.call("tick", 10.0, Vector2(600.0, 650.0))
	check_eq(float(walker["at"].x), 520.0, "the first passer-by stops at the east end of the lane")
	check_eq(float(walker["direction"]), -1.0, "and turns around")
	life.call("tick", 1.0, Vector2(600.0, 650.0))
	check(float(walker["at"].x) < 520.0, "and walks back west")
	scene.free()


func test_a_walker_stops_to_look_at_romppainen() -> void:
	var scene := _scene_in_tree()
	var life: Node2D = scene.get("life")
	var walkers: Array = life.get("walkers")
	var walker: Dictionary = walkers[0]
	var at: Vector2 = walker["at"]
	life.call("tick", 0.1, at + Vector2(20.0, 0.0))
	check(bool(walker["looking"]), "a walker close to the player stops to look")
	check(at.distance_to(walker["at"]) < 0.01, "and does not move while looking")
	check(float(walker["wait"]) > 0.0, "the pause has a duration")
	scene.free()


func test_the_street_has_five_interactables() -> void:
	var scene := _scene_in_tree()
	var constants: Dictionary = scene.get_script().get_script_constant_map()
	var pois: Array = constants["POINTS_OF_INTEREST"]
	check_eq(pois.size(), 5, "five things answer to E on the street")
	var ids: Array[String] = []
	for poi in pois:
		ids.append(str(poi["id"]))
	for expected in ["noodle_vendor", "dumpster", "neighbour", "tram_stop", "kiosk"]:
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
	check(fight.text.contains("not noticed you"), "the idle fight line says the goons are calm")
	scene.free()
