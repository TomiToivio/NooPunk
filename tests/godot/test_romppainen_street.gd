extends GodotTest
## Executable checks for the playable platform slice (#1350).
##
## What is asserted is behaviour: the fixture parses, the shared case model records each clue once,
## the case closes only with both clues, saves round-trip and refuse a foreign case, and the scene
## resource loads. The case text is not asserted — the repository forbids prose gates.

const CASE_PATH := "res://data/scenarios/romppainen_street/case.json"
const DIALOGUE_PATH := "res://data/scenarios/romppainen_street/dialogue.json"
const SCENE_PATH := "res://scenes/romppainen/street.tscn"


func _state() -> NooPunkCaseState:
	return NooPunkCaseState.new(CASE_PATH, DIALOGUE_PATH)


func _fixture() -> Dictionary:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(CASE_PATH))
	return parsed if typeof(parsed) == TYPE_DICTIONARY else {}


func test_the_fixture_is_a_labelled_noncanonical_development_case() -> void:
	var fixture := _fixture()
	check(not fixture.is_empty(), "fixture case parses")
	check_eq(fixture.get("development_fixture"), true, "fixture is marked as a development fixture")
	check_eq(fixture.get("canon"), false, "fixture is explicitly noncanonical")
	check(not str(fixture.get("id", "")).is_empty(), "fixture has an id")


func test_the_case_state_reuses_the_shared_model() -> void:
	var state := _state()
	check_eq(state.case_data.get("id"), "romppainen_street_development_fixture", "case id comes from the fixture")
	check_eq(state.stat("INT"), 14, "Romppainen INT comes from the case file")
	check_eq(state.skill("Observation"), 1, "skill comes from the case file")
	check(state.can_use_object("dumpster"), "the dumpster is usable")
	check_eq(state.clue_label("synthetic_receipt"), "A synth-noodle receipt stamped 03:12", "clue labels come from the case file")


func test_npc_dialogue_records_each_clue_exactly_once() -> void:
	var state := _state()
	check(state.start_dialogue("noodle_vendor"), "the vendor dialogue starts")
	var choices := state.available_choices()
	check(choices.size() >= 1, "the first node offers choices")
	check(state.choose(0), "asking about the courier is allowed")
	check(state.has_clue("vendor_statement"), "the statement becomes a clue")
	check_eq(state.clues.size(), 1, "one clue recorded")
	check(state.start_dialogue("noodle_vendor"), "the dialogue can be started again")
	check(state.choose(0), "the same choice can be taken again")
	check_eq(state.clues.size(), 1, "the same clue is still recorded once")


func test_object_effects_are_idempotent() -> void:
	var state := _state()
	var definition := state.object_definition("dumpster")
	var effects: Array = definition.get("effects", [])
	check(not effects.is_empty(), "the dumpster defines effects")
	state.apply_effects(effects)
	state.apply_effects(effects)
	check_eq(state.clues.size(), 1, "inspecting twice records one clue")
	check_eq(state.journal.size(), 1, "and one journal line")


func test_the_case_closes_only_with_both_clues() -> void:
	var state := _state()
	state.add_clue("synthetic_receipt")
	check_eq(state.available_endings().size(), 0, "one clue is not a conclusion")
	state.add_clue("vendor_statement")
	var endings := state.available_endings()
	check_eq(endings.size(), 1, "both clues open the ending")
	check_eq(str(endings[0]), "solved", "the ending is the fixture's")
	check(state.choose_ending("solved"), "the ending can be chosen")
	check(state.finished, "the case is finished")
	check(not state.ending_prose("solved").is_empty(), "the ending has prose from the case file")


func test_save_roundtrip_and_foreign_saves_are_refused() -> void:
	var state := _state()
	state.add_clue("synthetic_receipt")
	state.set_flag("met_vendor")
	state.add_journal("noted")
	var saved := state.to_dict()

	var restored := _state()
	check(restored.from_dict(saved), "a save of the same case loads")
	check_eq(restored.clues.size(), 1, "clues survive the round trip")
	check(restored.has_flag("met_vendor"), "flags survive the round trip")
	check_eq(restored.journal.size(), 1, "journal survives the round trip")

	var wrong_version := saved.duplicate(true)
	wrong_version["save_version"] = 999
	check(not _state().from_dict(wrong_version), "a save with an unknown version is refused")

	var wrong_case := saved.duplicate(true)
	wrong_case["case_id"] = "some_other_case"
	check(not _state().from_dict(wrong_case), "a save from another case is refused")


func test_the_slice_scene_loads() -> void:
	var packed: PackedScene = load(SCENE_PATH)
	check(packed != null, "the slice scene loads")
	if packed == null:
		return
	var scene: Node = packed.instantiate()
	check(scene != null, "the slice scene instantiates")
	var script: Script = scene.get_script()
	check(script != null, "the slice scene carries its controller script")
	scene.free()


# -- windowed playtest regressions (19 Dec 2026) ---------------------------------------------

func _scene_in_tree() -> Node:
	var packed: PackedScene = load(SCENE_PATH)
	var scene: Node = packed.instantiate()
	var tree: SceneTree = Engine.get_main_loop() as SceneTree
	tree.root.add_child(scene)
	return scene


func test_the_goal_block_and_clue_strip_share_a_stacked_header() -> void:
	var scene := _scene_in_tree()
	var goal: Label = scene.get("goal_label")
	var clue: Label = scene.get("clue_label")
	var header := goal.get_parent()
	check(header is VBoxContainer, "the goal and the clue strip sit in a stacked header")
	check(clue.get_parent() == header, "the clue strip is a sibling of the goal inside that header")
	check(goal.visible and clue.visible, "both the goal and the clue strip start visible")
	scene.free()


func test_the_launch_hud_names_the_movement_and_interact_keys() -> void:
	var scene := _scene_in_tree()
	var clue: Label = scene.get("clue_label")
	check(clue.text.contains("WASD / arrows"), "the HUD names the movement keys")
	check(clue.text.contains("E — interact"), "the HUD names the interact key")
	scene.free()


func test_the_prompt_hides_in_dialogue_and_on_the_ending() -> void:
	var scene := _scene_in_tree()
	var state: NooPunkCaseState = scene.get("state")
	var prompt: Label = scene.get("prompt_label")
	check(prompt.visible, "the prompt is visible in the street")
	state.start_dialogue("noodle_vendor")
	check(state.in_dialogue(), "the dialogue opens through the shared case model")
	check(not prompt.visible, "the street prompt hides while the dialogue panel is open")
	state.end_dialogue()
	check(prompt.visible, "the street prompt returns when the dialogue closes")
	state.add_clue("synthetic_receipt")
	state.add_clue("vendor_statement")
	check(state.finished, "both clues close the case")
	check(not prompt.visible, "the street prompt hides under the ending overlay")
	scene.free()


func test_the_journal_is_readable_on_the_ending_screen() -> void:
	var scene := _scene_in_tree()
	var state: NooPunkCaseState = scene.get("state")
	var journal: PanelContainer = scene.get("journal_panel")
	var journal_text: Label = scene.get("journal_text")
	var ending: ColorRect = scene.get("ending_panel")
	state.add_clue("synthetic_receipt")
	state.add_clue("vendor_statement")
	check(state.finished and ending.visible, "the ending overlay is up")
	check(ending.get_index() < journal.get_index(), "the journal is drawn after the ending overlay")
	scene.call("_set_journal_visible", true)
	check(journal.visible and journal_text.visible, "J opens the journal on the ending screen")
	check(not ending.visible, "the ending overlay steps aside while the journal is open")
	scene.call("_set_journal_visible", false)
	check(not journal.visible and ending.visible, "closing the journal brings the ending back")
	scene.free()
