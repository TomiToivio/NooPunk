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


## Put the slice scene in the live tree so _ready builds the HUD; the caller frees it.
func _scene_in_tree() -> Node:
	var packed: PackedScene = load(SCENE_PATH)
	var scene: Node = packed.instantiate()
	(Engine.get_main_loop() as SceneTree).root.add_child(scene)
	return scene


## Regression for the windowed playtest of 19 Dec: the case goals wrapped to three lines and the
## clue/keys strip was drawn over them. The two labels must be stacked by a container, not by
## hard-coded y coordinates.
func test_hud_stacks_the_goal_block_and_clue_strip() -> void:
	var scene := _scene_in_tree()
	var goal: Label = scene.get("goal_label")
	var clue: Label = scene.get("clue_label")
	check(goal != null and clue != null, "both HUD labels exist")
	if goal != null and clue != null:
		check(goal.get_parent() is VBoxContainer, "the goal label lives in a stacked container")
		check(goal.get_parent() == clue.get_parent(), "the clue strip shares the goal's container")
		check_eq(clue.get_index(), goal.get_index() + 1, "the clue strip is stacked right under the goals")
	scene.free()


## Regression for the windowed playtest of 19 Dec: J opened a journal underneath the ending
## overlay, so the ending text covered it. Later siblings draw on top, so the journal must be
## added after the overlay.
func test_journal_draws_above_the_ending_overlay() -> void:
	var scene := _scene_in_tree()
	var journal: PanelContainer = scene.get("journal_panel")
	var ending: ColorRect = scene.get("ending_panel")
	check(journal != null and ending != null, "journal and ending panels exist")
	if journal != null and ending != null:
		check(journal.get_parent() == ending.get_parent(), "journal and ending share the HUD root")
		check(journal.get_index() > ending.get_index(), "the journal is drawn after (above) the ending overlay")
		var state: NooPunkCaseState = scene.get("state")
		state.add_clue("synthetic_receipt")
		state.add_clue("vendor_statement")
		check(state.finished, "both clues still close the case")
		check(ending.visible, "the ending overlay is shown when the case closes")
		check(not journal.visible, "the journal starts closed")
	scene.free()


## The interaction prompt belongs to the street: it must not sit under the dialogue panel or
## the ending overlay.
func test_prompt_is_hidden_in_dialogue_and_at_the_ending() -> void:
	var scene := _scene_in_tree()
	var state: NooPunkCaseState = scene.get("state")
	var prompt: Label = scene.get("prompt_label")
	check(prompt != null, "the prompt label exists")
	if prompt != null:
		check(prompt.visible, "the prompt is visible while exploring")
		state.start_dialogue("noodle_vendor")
		check(not prompt.visible, "the prompt is hidden during dialogue")
		state.end_dialogue()
		check(prompt.visible, "the prompt returns after the dialogue")
		state.add_clue("synthetic_receipt")
		state.add_clue("vendor_statement")
		check(not prompt.visible, "the prompt is hidden at the ending")
	scene.free()
