extends SceneTree
## Headless play-loop smoke for the platform slice (#1350).
##
##   godot --headless --path . --script res://tools/street_smoke.gd
##
## Proves the slice is playable without a renderer: the scene builds, the player reaches both
## points of interest, each interaction records its clue exactly once, and the case closes.
## It drives the scene's own methods rather than faking key events, so it exercises the same code
## path a player's E press reaches.

var failures: Array[String] = []
var _scene: Node
var _ran := false


func _check(condition: bool, message: String) -> void:
	if not condition:
		failures.append(message)


func _initialize() -> void:
	var packed: PackedScene = load("res://scenes/romppainen/street.tscn")
	_check(packed != null, "street.tscn loads")
	if packed == null:
		_finish()
		return

	_scene = packed.instantiate()
	root.add_child(_scene)


## The scene's _ready runs when it enters the tree; the checks therefore wait one frame, which is
## also what a real player's first interaction does.
func _process(_delta: float) -> bool:
	if _ran:
		return true
	_ran = true
	_check_play_loop()
	_finish()
	return true


func _check_play_loop() -> void:
	var scene := _scene
	var player: Node2D = scene.get("player")
	_check(player != null, "Player exists")
	if player == null:
		_finish()
		return

	var state: NooPunkCaseState = scene.get("state")
	_check(state != null, "the scene owns a case state")
	if state == null:
		_finish()
		return
	_check_eq_int(state.clues.size(), 0, "starts with no clues")

	# Walk to the vendor and interact: dialogue starts, the first choice records a clue.
	player.position = Vector2(470.0, 250.0)
	scene.set("nearest_poi", scene.call("_nearest_poi"))
	_check(not Dictionary(scene.get("nearest_poi")).is_empty(), "the vendor is in reach")
	scene.call("_interact")
	_check(state.in_dialogue(), "interacting with the vendor starts a dialogue")
	_check(state.choose(0), "the first dialogue choice is available")
	_check(state.has_clue("vendor_statement"), "the vendor's statement is recorded")
	_check_eq_int(state.clues.size(), 1, "one clue after the vendor")

	# Walk to the dumpster and inspect it.
	if state.in_dialogue():
		state.end_dialogue()
	player.position = Vector2(760.0, 330.0)
	scene.set("nearest_poi", scene.call("_nearest_poi"))
	_check(not Dictionary(scene.get("nearest_poi")).is_empty(), "the dumpster is in reach")
	scene.call("_interact")
	_check(state.has_clue("synthetic_receipt"), "the receipt is recorded")
	_check_eq_int(state.clues.size(), 2, "two clues after the dumpster")
	_check_eq_int(state.journal.size(), 1, "the dumpster wrote one journal line")

	# Inspecting the same object again must not duplicate anything.
	scene.call("_interact")
	_check_eq_int(state.clues.size(), 2, "a second inspection adds no clue")

	# The case must be closed by now, with the fixture's ending.
	_check(state.finished, "both clues close the case")
	_check(state.chosen_ending == "solved", "the fixture ending is chosen")

	print("STREET_PLAY_OK clues=%d finished=%s ending=%s" % [
		state.clues.size(), str(state.finished), state.chosen_ending
	])


func _check_eq_int(actual: int, expected: int, message: String) -> void:
	_check(actual == expected, "%s (expected %d, got %d)" % [message, expected, actual])


func _finish() -> void:
	if failures.is_empty():
		quit(0)
		return
	for failure in failures:
		printerr("STREET_SMOKE FAIL: " + failure)
	quit(1)
