extends GodotTest
## Executable checks for the ambient street life (#1365). Pedestrians walk their beat,
## never enter the buildings, stay in the world and behave deterministically — with no
## shooting involved.

const LIFE_PATH := "res://scenes/romppainen/street_life.gd"
const BUILDINGS := [
	Rect2(40.0, 40.0, 260.0, 170.0),
	Rect2(620.0, 60.0, 300.0, 140.0),
	Rect2(80.0, 470.0, 240.0, 170.0),
	Rect2(700.0, 460.0, 280.0, 180.0),
	Rect2(980.0, 240.0, 220.0, 120.0),
]
const WORLD := Rect2(0.0, 0.0, 1280.0, 720.0)


func _spawn() -> Node2D:
	var life: Node2D = load(LIFE_PATH).new()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(life)
	return life


func test_three_pedestrians_start_on_their_routes() -> void:
	var life := _spawn()
	check_eq(life.walkers.size(), 3, "three walkers")
	for walker in life.walkers:
		check(not str(walker["name"]).is_empty(), "every walker has a name")
		check(walker["route"].size() >= 4, "every route has at least four waypoints")
	life.queue_free()


func test_walking_moves_them() -> void:
	var life := _spawn()
	var before: Array = life.walkers.map(func(w): return w["position"])
	life.tick(1.0)
	var moved := false
	for i in life.walkers.size():
		if life.walkers[i]["position"] != before[i]:
			moved = true
	check(moved, "tick moves the walkers")
	life.queue_free()


func test_they_never_enter_a_building_and_stay_in_the_world() -> void:
	var life := _spawn()
	var blocked := false
	var outside := false
	for i in 3000:
		life.tick(0.1)
		for walker in life.walkers:
			var at: Vector2 = walker["position"]
			if not WORLD.has_point(at):
				outside = true
			for building in BUILDINGS:
				if building.has_point(at):
					blocked = true
	check(not blocked, "no walker enters a building")
	check(not outside, "no walker leaves the world")
	life.queue_free()


func test_deterministic() -> void:
	var a := _spawn()
	var b := _spawn()
	for i in 200:
		a.tick(0.1)
		b.tick(0.1)
	var same := true
	for i in a.walkers.size():
		if a.walkers[i]["position"] != b.walkers[i]["position"]:
			same = false
	check(same, "two runs with the same ticks land the same")
	a.queue_free()
	b.queue_free()


func test_the_street_scene_has_the_life_layer() -> void:
	var packed: PackedScene = load("res://scenes/romppainen/street.tscn")
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	check(scene.get("street_life") != null, "the street builds the street_life node")
	scene.queue_free()


func test_watching_a_walker_writes_a_journal_note_not_a_clue() -> void:
	var packed: PackedScene = load("res://scenes/romppainen/street.tscn")
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	var state: NooPunkCaseState = scene.get("state")
	var player: Node2D = scene.get("player")
	var life: Node = scene.get("street_life")
	var walker: Dictionary = (life.walkers as Array)[0]
	player.position = walker["position"]
	scene.call("_interact")
	check_eq(state.journal.size(), 1, "watching a walker writes one journal line")
	check_eq(state.clues.size(), 0, "watching a walker never drops a clue")
	check(not state.finished, "the case does not advance from watching")
	scene.call("_interact")
	check_eq(state.journal.size(), 1, "watching the same walker again adds nothing")
	scene.queue_free()


func test_the_optional_fight_quiets_the_street_life() -> void:
	var packed: PackedScene = load("res://scenes/romppainen/street.tscn")
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	var life: Node = scene.get("street_life")
	check(not bool(life.alert), "the street is calm by default")
	scene.call("_set_sparring", true)
	check(bool(life.alert), "starting the encounter alerts the street")
	var before: Array = []
	for walker in life.walkers as Array:
		before.append(walker["position"])
	life.tick(1.0)
	var moved := false
	for i in (life.walkers as Array).size():
		if life.walkers[i]["position"] != before[i]:
			moved = true
	check(not moved, "alarmed walkers hold still")
	scene.call("_set_sparring", false)
	life.tick(1.0)
	var walks_again := false
	for i in (life.walkers as Array).size():
		if life.walkers[i]["position"] != before[i]:
			walks_again = true
	check(walks_again, "they walk again once the alert ends")
	scene.queue_free()
