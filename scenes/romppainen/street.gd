extends Node2D
## Street slice (#1365): a top-down adventure in fictional 2045 Helsinki.
##
## The Deadeye Deepfake Simulacrum reference is the *look*: a super-simple top-down pixel street.
## The game is simulation and adventure first — Etsivä Harri Romppainen walks around, talks to
## people, inspects things on the kerb, and does small jobs without firing a shot. Pedestrians
## walk their own rounds. The shoot-out is one optional layer: the three goons stand on the far
## corner and never start anything — walking up to one and pressing E starts the encounter, never
## ordinary movement. It is never the pitch and never a gate on the case.
## No RPG rules, no ABSS, no network, no LLM.
##
## This script is presentation and input only. The case itself — clues, flags, journal, dialogue,
## endings, saves — is NooPunkCaseState (src/godot/case_state.gd), reused as-is so the repository
## keeps exactly one case model and one save format.
##
## Controls: WASD / arrows move · E interact · 1-9 dialogue choices · J journal ·
## F5 save · F6 load · R restart · click fire and Space dodge only inside the fight encounter.
##
## Art is drawn procedurally from rectangles and a tiny palette, like the older mvp_game slice, so
## every pixel is original by construction and no third-party asset enters the repository.

const CASE_PATH := "res://data/scenarios/romppainen_street/case.json"
const DIALOGUE_PATH := "res://data/scenarios/romppainen_street/dialogue.json"
const SAVE_PATH := "user://romppainen_street_save.json"

const SPEED := 132.0
const INTERACT_RADIUS := 48.0
const PLAYER_START := Vector2(360.0, 300.0)
const WORLD := Rect2(0.0, 0.0, 1280.0, 720.0)

const COLOUR_STREET := Color("0d0f16")
const COLOUR_BUILDING := Color("1a1f2c")
const COLOUR_NEON := Color("ff4f9a")
const COLOUR_NEON_CYAN := Color("57e2ff")
const COLOUR_PLAYER := Color("8ee8ff")
const COLOUR_VENDOR := Color("ffd479")
const COLOUR_OBJECT := Color("9cffb1")
const COLOUR_TEXT := Color("d7dbe6")
const COLOUR_DIM := Color("8892a6")

## Optional shoot-out layer (#1365): a tiny top-down fight on the same street, there if you
## want it. Click to fire, Space to dodge, buildings are cover. Three goons spawn away from
## the detective path and stay idle until fired on or approached, so walking and talking
## never requires a gun; the case pauses in dialogue and on the ending.
const PLAYER_MAX_HP := 5
const ENEMY_HP := 2
const SHOT_SPEED := 620.0
const ENEMY_SHOT_SPEED := 430.0
const SHOT_LIFETIME := 1.2
const SHOT_SIZE := 4.0
const SHOT_HIT_RADIUS := 14.0
const FIRE_COOLDOWN := 0.18
const DODGE_TIME := 0.16
const DODGE_COOLDOWN := 1.0
const DODGE_SPEED_FACTOR := 3.4
const ENEMY_SPEED := 62.0
const ENEMY_FIRE_COOLDOWN := 1.4
const ENEMY_FIRE_RANGE := 460.0
const PLAYER_HIT_RADIUS := 12.0

const COLOUR_ENEMY := Color("ff5566")
const COLOUR_ENEMY_HIT := Color("fff1f1")
const COLOUR_SHOT := Color("ffe066")
const COLOUR_ENEMY_SHOT := Color("ff9d5c")
const COLOUR_HP := Color("8ee8ff")
const COLOUR_HP_LOW := Color("ff5566")

## Spawn points away from the vendor (470, 250) and the dumpster (760, 330).
const ENEMY_SPAWNS := [
	Vector2(1080.0, 150.0),
	Vector2(1120.0, 540.0),
	Vector2(860.0, 610.0),
]

## Building blocks are collision rectangles; they also become visible boxes and neon edges.
const BUILDINGS := [
	Rect2(40.0, 40.0, 260.0, 170.0),
	Rect2(620.0, 60.0, 300.0, 140.0),
	Rect2(80.0, 470.0, 240.0, 170.0),
	Rect2(700.0, 460.0, 280.0, 180.0),
	Rect2(980.0, 240.0, 220.0, 120.0),
]

## Two points of interest: one NPC, one object. Both resolve through the case file.
const POINTS_OF_INTEREST := [
	{
		"id": "noodle_vendor",
		"kind": "npc",
		"position": Vector2(470.0, 250.0),
		"colour": COLOUR_VENDOR,
		"hint": "E — talk to Ilona, the night noodle vendor",
	},
	{
		"id": "dumpster",
		"kind": "object",
		"position": Vector2(760.0, 330.0),
		"colour": COLOUR_OBJECT,
		"hint": "E — inspect the overflowing dumpster",
	},
	{
		"id": "neighbour",
		"kind": "npc",
		"position": Vector2(150.0, 400.0),
		"colour": COLOUR_VENDOR,
		"hint": "E — talk to the man in the doorway",
	},
	{
		"id": "tram_stop",
		"kind": "object",
		"position": Vector2(600.0, 345.0),
		"colour": COLOUR_OBJECT,
		"hint": "E — read the night tram stop",
	},
	{
		"id": "kiosk",
		"kind": "object",
		"position": Vector2(1010.0, 420.0),
		"colour": COLOUR_OBJECT,
		"hint": "E — look at the shuttered kiosk",
	},
]

const StreetLife := preload("res://scenes/romppainen/street_life.gd")
var street_life: Node2D
var state: NooPunkCaseState
var player: CharacterBody2D
var nearest_poi: Dictionary = {}

var goal_label: Label
var clue_label: Label
var prompt_label: Label
var dialogue_panel: PanelContainer
var dialogue_text: Label
var journal_panel: PanelContainer
var journal_text: Label
var ending_panel: ColorRect
var ending_text: Label

var player_body: ColorRect
var enemies: Array = []
var shots: Array = []
var player_hp := PLAYER_MAX_HP
var aim_direction := Vector2.RIGHT
var last_move_direction := Vector2.RIGHT
var fight_active := false
var fight_outcome := ""
var fire_cooldown := 0.0
var dodge_timer := 0.0
var dodge_cooldown := 0.0
var dodge_direction := Vector2.ZERO
var hurt_flash := 0.0
var mouse_aim := false
var hp_label: Label
var fight_label: Label
var fight_panel: ColorRect
var fight_text: Label
var aim_line: Line2D


func _ready() -> void:
	state = NooPunkCaseState.new(CASE_PATH, DIALOGUE_PATH)
	_build_street()
	_build_player()
	street_life = StreetLife.new()
	add_child(street_life)
	_build_interface()
	_build_fight()
	state.state_changed.connect(_refresh)
	_refresh()
	print("STREET_READY clues=%d case=%s" % [state.clues.size(), str(state.case_data.get("id", ""))])


# -- construction --------------------------------------------------------------------------

func _build_street() -> void:
	var floor_node := ColorRect.new()
	floor_node.color = COLOUR_STREET
	floor_node.mouse_filter = Control.MOUSE_FILTER_IGNORE
	floor_node.position = WORLD.position
	floor_node.size = WORLD.size
	add_child(floor_node)
	floor_node.draw.connect(func():
		for x in range(0, 1280, 40):
			floor_node.draw_rect(Rect2(x, 399, 19, 3), Color("34314b"))
			for y in range(0, 720, 40):
				floor_node.draw_rect(Rect2(x, y, 2, 2), Color("252a39"))
		for i in 9:
			floor_node.draw_rect(Rect2(355, 363 + 9 * i, 62, 4), Color("34314b"))
	)

	for building in BUILDINGS:
		_add_building(building)

	# Invented neon signage: original names, no franchise.
	_add_neon("NUUDELIT 24H", Rect2(452.0, 196.0, 150.0, 26.0), COLOUR_NEON)
	_add_neon("AVOIN", Rect2(700.0, 40.0, 90.0, 22.0), COLOUR_NEON_CYAN)
	_add_neon("SÄHKÖINEN UNI", Rect2(120.0, 430.0, 170.0, 22.0), COLOUR_NEON)

	for poi in POINTS_OF_INTEREST:
		_add_poi(poi)


func _add_building(rect: Rect2) -> void:
	var body := StaticBody2D.new()
	body.position = rect.position + rect.size / 2.0
	var shape := CollisionShape2D.new()
	var box := RectangleShape2D.new()
	box.size = rect.size
	shape.shape = box
	body.add_child(shape)
	add_child(body)

	var block := ColorRect.new()
	block.color = COLOUR_BUILDING
	block.mouse_filter = Control.MOUSE_FILTER_IGNORE
	block.position = rect.position
	block.size = rect.size
	add_child(block)
	block.draw.connect(func():
		var ink := Color("0d111c")
		block.draw_rect(Rect2(Vector2(9, 9), rect.size - Vector2(18, 38)), ink, false, 4)
		for x in range(10, int(rect.size.x) - 16, 16):
			var lit := (x * 7 + int(rect.position.x)) % 13
			var glass := ink if lit < 7 else Color("367487")
			if lit == 12:
				glass = COLOUR_NEON
			block.draw_rect(Rect2(x, rect.size.y - 20, 10, 10), glass)
		for i in 5:
			block.draw_rect(Rect2(rect.size.x - 62, 24 + i * 6, 36, 3), ink)
	)

	var edge := ColorRect.new()
	edge.color = COLOUR_NEON_CYAN
	edge.mouse_filter = Control.MOUSE_FILTER_IGNORE
	edge.position = rect.position
	edge.size = Vector2(rect.size.x, 3.0)
	add_child(edge)


func _add_neon(text: String, rect: Rect2, colour: Color) -> void:
	var sign_node := ColorRect.new()
	sign_node.color = colour
	sign_node.mouse_filter = Control.MOUSE_FILTER_IGNORE
	sign_node.position = rect.position
	sign_node.size = rect.size
	add_child(sign_node)

	var label := Label.new()
	label.text = text
	label.position = rect.position + Vector2(6.0, 1.0)
	label.add_theme_color_override("font_color", COLOUR_STREET)
	label.add_theme_font_size_override("font_size", 14)
	add_child(label)


func _add_poi(poi: Dictionary) -> void:
	var marker := Node2D.new()
	marker.name = str(poi["id"])
	marker.position = poi["position"]
	marker.set_meta("poi", poi)

	var body := ColorRect.new()
	body.color = poi["colour"]
	body.mouse_filter = Control.MOUSE_FILTER_IGNORE
	body.position = Vector2(-11.0, -11.0)
	body.size = Vector2(22.0, 22.0)
	marker.add_child(body)

	var label := Label.new()
	label.text = str(poi["id"]).replace("_", " ")
	label.position = Vector2(-40.0, -34.0)
	label.add_theme_color_override("font_color", COLOUR_DIM)
	label.add_theme_font_size_override("font_size", 12)
	marker.add_child(label)

	add_child(marker)


func _build_player() -> void:
	player = CharacterBody2D.new()
	player.name = "Player"
	player.position = PLAYER_START

	var shape := CollisionShape2D.new()
	var box := RectangleShape2D.new()
	box.size = Vector2(20.0, 20.0)
	shape.shape = box
	player.add_child(shape)

	var camera := Camera2D.new()
	camera.limit_left = int(WORLD.position.x)
	camera.limit_top = int(WORLD.position.y)
	camera.limit_right = int(WORLD.position.x + WORLD.size.x)
	camera.limit_bottom = int(WORLD.position.y + WORLD.size.y)
	camera.position_smoothing_enabled = true
	player.add_child(camera)
	add_child(player)


func _build_interface() -> void:
	var hud := CanvasLayer.new()
	hud.name = "HUD"
	add_child(hud)

	var root := Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(root)

	# The goal block wraps to three lines at 1280x720, so the goal and the clue/keys strip
	# share one VBox instead of fixed y coordinates (they overlapped in the 19 Dec playtest).
	var header := VBoxContainer.new()
	header.name = "Header"
	header.position = Vector2(16.0, 12.0)
	header.add_theme_constant_override("separation", 4)
	header.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(header)
	goal_label = _make_label(header, Vector2.ZERO, 18, COLOUR_TEXT)
	clue_label = _make_label(header, Vector2.ZERO, 14, COLOUR_DIM)
	hp_label = _make_label(header, Vector2.ZERO, 16, COLOUR_HP)
	fight_label = _make_label(header, Vector2.ZERO, 14, COLOUR_DIM)
	prompt_label = _make_label(root, Vector2(16.0, 640.0), 16, COLOUR_NEON_CYAN)

	dialogue_panel = _make_panel(root, Rect2(160.0, 470.0, 960.0, 200.0))
	dialogue_text = _make_label(root, Vector2(180.0, 486.0), 16, COLOUR_TEXT)
	dialogue_text.custom_minimum_size = Vector2(920.0, 170.0)
	dialogue_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	dialogue_panel.visible = false
	dialogue_text.visible = false

	ending_panel = ColorRect.new()
	ending_panel.color = Color(0.02, 0.02, 0.04, 0.92)
	ending_panel.position = Vector2.ZERO
	ending_panel.size = Vector2(1280.0, 720.0)
	ending_panel.visible = false
	root.add_child(ending_panel)
	ending_text = _make_label(ending_panel, Vector2(120.0, 200.0), 18, COLOUR_TEXT)
	ending_text.custom_minimum_size = Vector2(1040.0, 320.0)
	ending_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART

	fight_panel = ColorRect.new()
	fight_panel.color = Color(0.03, 0.01, 0.02, 0.92)
	fight_panel.position = Vector2.ZERO
	fight_panel.size = Vector2(1280.0, 720.0)
	fight_panel.visible = false
	root.add_child(fight_panel)
	fight_text = _make_label(fight_panel, Vector2(120.0, 260.0), 20, COLOUR_TEXT)
	fight_text.custom_minimum_size = Vector2(1040.0, 220.0)
	fight_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART

	# Built after the ending overlay so the journal is drawn above it and stays readable
	# when J is pressed on the ending screen.
	journal_panel = _make_panel(root, Rect2(240.0, 120.0, 800.0, 480.0))
	journal_text = _make_label(root, Vector2(260.0, 136.0), 15, COLOUR_TEXT)
	journal_text.custom_minimum_size = Vector2(760.0, 450.0)
	journal_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	journal_panel.visible = false
	journal_text.visible = false


func _make_label(parent: Node, position: Vector2, size: int, colour: Color) -> Label:
	var label := Label.new()
	label.position = position
	label.add_theme_color_override("font_color", colour)
	label.add_theme_font_size_override("font_size", size)
	parent.add_child(label)
	return label


func _make_panel(parent: Node, rect: Rect2) -> PanelContainer:
	var panel := PanelContainer.new()
	panel.position = rect.position
	panel.size = rect.size
	var style := StyleBoxFlat.new()
	style.bg_color = Color(0.05, 0.06, 0.09, 0.96)
	style.border_color = COLOUR_NEON_CYAN
	style.set_border_width_all(2)
	panel.add_theme_stylebox_override("panel", style)
	parent.add_child(panel)
	return panel


# -- loop ----------------------------------------------------------------------------------

func _physics_process(_delta: float) -> void:
	if state == null or state.in_dialogue() or state.finished or journal_panel.visible:
		player.velocity = Vector2.ZERO
		return
	var direction := Input.get_vector("move_left", "move_right", "move_forward", "move_back")
	if direction.is_zero_approx():
		direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if direction.length() > 0.0:
		last_move_direction = direction.normalized()
	player.velocity = direction * SPEED
	if dodge_timer > 0.0:
		player.velocity = dodge_direction * SPEED * DODGE_SPEED_FACTOR
	player.move_and_slide()

	var inset := 16.0
	player.position.x = clampf(player.position.x, WORLD.position.x + inset, WORLD.position.x + WORLD.size.x - inset)
	player.position.y = clampf(player.position.y, WORLD.position.y + inset, WORLD.position.y + WORLD.size.y - inset)

	# The street is peaceful by default: the fight only runs once the player has chosen to
	# confront the goons. Walking past them never starts anything.
	_update_fight(_delta)
	_update_aim_line()

	# The street life holds still and ducks while the optional fight is live, then resumes.
	street_life.set_alert(fight_active and fight_outcome == "")
	street_life.tick(_delta)

	nearest_poi = _nearest_poi()
	var enemy := _nearest_enemy()
	var walker := _nearest_walker()
	if not nearest_poi.is_empty():
		prompt_label.text = str(nearest_poi["hint"])
	elif fight_active and fight_outcome == "":
		prompt_label.text = ""
	elif not enemy.is_empty() and fight_outcome == "":
		prompt_label.text = "E — confront the goons (optional fight)"
	elif not enemy.is_empty():
		prompt_label.text = "The goons on the corner are down."
	elif not walker.is_empty():
		prompt_label.text = "E — watch " + str(walker["name"])
	else:
		prompt_label.text = "Walk the street — talk to the vendor, inspect the alley, watch the night move."


func _nearest_poi() -> Dictionary:
	var best: Dictionary = {}
	var best_distance := INTERACT_RADIUS
	for poi in POINTS_OF_INTEREST:
		var distance: float = player.position.distance_to(poi["position"])
		if distance <= best_distance:
			best = poi
			best_distance = distance
	return best


func _nearest_walker() -> Dictionary:
	return street_life.nearest(player.position)


func _nearest_enemy() -> Dictionary:
	var best: Dictionary = {}
	var best_distance := INTERACT_RADIUS
	for enemy in enemies:
		if int(enemy["hp"]) <= 0:
			continue
		var distance: float = player.position.distance_to(enemy["position"])
		if distance <= best_distance:
			best = enemy
			best_distance = distance
	return best


func _unhandled_input(event: InputEvent) -> void:
	if state == null:
		return
	if event is InputEventMouseMotion:
		mouse_aim = true
		return
	if event.is_action_pressed("restart_game"):
		get_tree().reload_current_scene()
		return
	if event.is_action_pressed("save_case"):
		_save()
		return
	if event.is_action_pressed("load_game"):
		_load()
		return
	if event.is_action_pressed("toggle_journal"):
		_set_journal_visible(not journal_panel.visible)
		return
	if event.is_action_pressed("ui_cancel"):
		if state.in_dialogue():
			state.end_dialogue()
		elif journal_panel.visible:
			_set_journal_visible(false)
		return
	if state.finished:
		return
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		_fire()
		return
	if event is InputEventKey and event.pressed and not event.echo and (event.keycode == KEY_SPACE or event.physical_keycode == KEY_SPACE):
		_dodge()
		return
	if event.is_action_pressed("interact") and not state.in_dialogue():
		_interact()
		return
	if state.in_dialogue():
		_handle_choice_keys(event)


func _interact() -> void:
	nearest_poi = _nearest_poi()
	if not nearest_poi.is_empty():
		_interact_with_poi(nearest_poi)
		return
	var enemy := _nearest_enemy()
	if not enemy.is_empty():
		# The fight is an optional encounter: it starts here, on the player's choice, and
		# never from walking past the goons.
		if fight_outcome == "":
			_start_fight()
		else:
			state.add_journal("The goons on the corner are down.")
		return
	var walker := _nearest_walker()
	if not walker.is_empty():
		var note: String = street_life.observe(str(walker["name"]))
		if not note.is_empty():
			state.add_journal(note)
		return
	state.add_journal("Nothing within reach.")


func _interact_with_poi(poi: Dictionary) -> void:
	if str(poi["kind"]) == "npc":
		if not state.start_dialogue(str(poi["id"])):
			state.add_journal("They have nothing to say.")
		return
	var object_id := str(poi["id"])
	if not state.can_use_object(object_id):
		state.add_journal("Locked for now: " + object_id + ".")
		return
	var definition := state.object_definition(object_id)
	state.apply_effects(definition.get("effects", []))


func _handle_choice_keys(event: InputEvent) -> void:
	if not (event is InputEventKey) or not event.pressed or event.echo:
		return
	var key_event := event as InputEventKey
	var key: int = int(key_event.keycode)
	if key < int(KEY_1) or key > int(KEY_9):
		return
	var index := key - int(KEY_1)
	if not state.choose(index):
		state.add_journal("That is not an option.")


func _refresh() -> void:
	if state.finished:
		_show_ending()
		return
	ending_panel.visible = false
	prompt_label.visible = not state.in_dialogue()
	var required: Array = state.case_data.get("resolution", {}).get("requires_clues", [])
	var goal_lines: Array[String] = []
	for clue_id in required:
		var mark := "✓" if state.has_clue(str(clue_id)) else "·"
		goal_lines.append("%s %s" % [mark, state.clue_label(str(clue_id))])
	goal_label.text = "NOÖPUNK   /   HELSINKI 2045"
	if not state.clues.is_empty() or state.in_dialogue():
		goal_label.text = "Case: the alley at 03:12 (development fixture)\n" + "\n".join(goal_lines)
	clue_label.text = "Clues: %d/%d · WASD / arrows — move · E — interact · 1–9 — choose · J journal · F5 save · F6 load · R restart" % [state.clues.size(), required.size()]

	if state.in_dialogue():
		var choices: Array = state.available_choices()
		var lines: Array[String] = []
		for choice in choices:
			lines.append("%d. %s" % [int(choice["index"]) + 1, str(choice["text"])])
		dialogue_text.text = "%s: %s\n\n%s" % [state.last_speaker, state.last_text, "\n".join(lines)]
		dialogue_panel.visible = true
		dialogue_text.visible = true
	else:
		dialogue_panel.visible = false
		dialogue_text.visible = false

	if not state.finished:
		var endings: Array = state.available_endings()
		if not endings.is_empty():
			state.choose_ending(str(endings[0]))
	_update_fight_hud()


func _show_ending() -> void:
	fight_panel.visible = false
	dialogue_panel.visible = false
	dialogue_text.visible = false
	journal_panel.visible = false
	journal_text.visible = false
	prompt_label.visible = false
	ending_panel.visible = true
	var prose := state.ending_prose(state.chosen_ending)
	var label := state.ending_label(state.chosen_ending)
	ending_text.text = "%s\n\n%s\n\nR — restart the case" % [label, prose]


func _set_journal_visible(is_visible: bool) -> void:
	journal_panel.visible = is_visible
	journal_text.visible = is_visible
	if is_visible:
		_fill_journal()
	# On the ending screen the ending overlay steps aside for the journal instead of letting
	# ending prose peek out on both sides of the panel; closing the journal brings it back.
	if state != null and state.finished:
		ending_panel.visible = not is_visible


func _fill_journal() -> void:
	var lines: Array[String] = ["Journal", "-------", ""]
	for clue_id in state.clues:
		lines.append("Clue: " + state.clue_label(str(clue_id)))
	for line in state.journal:
		lines.append("· " + str(line))
	if state.clues.is_empty() and state.journal.is_empty():
		lines.append("(empty — walk to the vendor and the dumpster)")
	journal_text.text = "\n".join(lines)


# -- persistence ---------------------------------------------------------------------------

func _save() -> void:
	var file := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if file == null:
		state.add_journal("Could not write the save file.")
		return
	file.store_string(JSON.stringify(state.to_dict()))
	file.close()
	state.add_journal("Saved.")


func _load() -> void:
	if not FileAccess.file_exists(SAVE_PATH):
		state.add_journal("No save file yet.")
		return
	var text := FileAccess.get_file_as_string(SAVE_PATH)
	var parsed: Variant = JSON.parse_string(text)
	if typeof(parsed) != TYPE_DICTIONARY:
		state.add_journal("The save file is unreadable.")
		return
	var loaded := NooPunkCaseState.new(CASE_PATH, DIALOGUE_PATH)
	if not loaded.from_dict(parsed):
		state.add_journal("The save file does not match this case.")
		return
	state = loaded
	state.state_changed.connect(_refresh)
	var saved_position: Array = state.player_position
	if saved_position.size() == 3:
		player.position = Vector2(float(saved_position[0]), float(saved_position[1]))
	_refresh()


# -- fight layer (#1365) --------------------------------------------------------------------

func _build_fight() -> void:
	for spawn in ENEMY_SPAWNS:
		_add_enemy(spawn)
	aim_line = Line2D.new()
	aim_line.width = 2.0
	aim_line.default_color = COLOUR_PLAYER
	aim_line.add_point(Vector2.ZERO)
	aim_line.add_point(Vector2.ZERO)
	add_child(aim_line)


func _add_enemy(position_on_street: Vector2) -> void:
	var body := ColorRect.new()
	body.mouse_filter = Control.MOUSE_FILTER_IGNORE
	body.color = COLOUR_ENEMY
	body.position = position_on_street - Vector2(10.0, 10.0)
	body.size = Vector2(20.0, 20.0)
	add_child(body)
	enemies.append({
		"position": position_on_street,
		"hp": ENEMY_HP,
		"cooldown": ENEMY_FIRE_COOLDOWN,
		"node": body,
		"flash": 0.0,
	})


func _spawn_shot(from: Vector2, velocity: Vector2, from_player: bool) -> void:
	var node := ColorRect.new()
	node.mouse_filter = Control.MOUSE_FILTER_IGNORE
	node.color = COLOUR_SHOT if from_player else COLOUR_ENEMY_SHOT
	node.size = Vector2(SHOT_SIZE, SHOT_SIZE)
	node.position = from - node.size / 2.0
	add_child(node)
	shots.append({
		"position": from,
		"velocity": velocity,
		"from_player": from_player,
		"life": SHOT_LIFETIME,
		"node": node,
	})


func _fire() -> bool:
	if not fight_active:
		return false
	if state == null or state.in_dialogue() or state.finished or fight_outcome == "lost":
		return false
	if journal_panel != null and journal_panel.visible:
		return false
	if fire_cooldown > 0.0:
		return false
	fire_cooldown = FIRE_COOLDOWN
	var dir: Vector2 = aim_direction.normalized() if aim_direction.length() > 0.0 else Vector2.RIGHT
	_spawn_shot(player.position + dir * 14.0, dir * SHOT_SPEED, true)
	return true


func _dodge() -> bool:
	if not fight_active:
		return false
	if state == null or state.in_dialogue() or state.finished or fight_outcome == "lost":
		return false
	if dodge_cooldown > 0.0:
		return false
	dodge_direction = last_move_direction if last_move_direction.length() > 0.0 else aim_direction
	dodge_timer = DODGE_TIME
	dodge_cooldown = DODGE_COOLDOWN
	return true


func _blocked_by_building(point: Vector2) -> bool:
	for building in BUILDINGS:
		if building.has_point(point):
			return true
	return false


func _living_enemies() -> int:
	var living := 0
	for enemy in enemies:
		if int(enemy["hp"]) > 0:
			living += 1
	return living


func _update_fight(delta: float) -> void:
	if state == null or state.in_dialogue() or state.finished:
		return
	fire_cooldown = maxf(0.0, fire_cooldown - delta)
	dodge_cooldown = maxf(0.0, dodge_cooldown - delta)
	dodge_timer = maxf(0.0, dodge_timer - delta)
	hurt_flash = maxf(0.0, hurt_flash - delta)
	if player_body != null:
		player_body.color = COLOUR_HP_LOW if hurt_flash > 0.0 else COLOUR_PLAYER
	if fight_outcome == "lost":
		return

	if mouse_aim:
		var to_mouse := get_global_mouse_position() - player.position
		if to_mouse.length() > 1.0:
			aim_direction = to_mouse.normalized()

	for shot in shots.duplicate():
		var pos: Vector2 = shot["position"] + shot["velocity"] * delta
		shot["position"] = pos
		shot["life"] = float(shot["life"]) - delta
		shot["node"].position = pos - Vector2(SHOT_SIZE, SHOT_SIZE) / 2.0
		var dead: bool = float(shot["life"]) <= 0.0 or not WORLD.has_point(pos) or _blocked_by_building(pos)
		if not dead and bool(shot["from_player"]):
			for enemy in enemies:
				if int(enemy["hp"]) > 0 and pos.distance_to(enemy["position"]) <= SHOT_HIT_RADIUS:
					enemy["hp"] = int(enemy["hp"]) - 1
					enemy["flash"] = 0.12
					dead = true
					if int(enemy["hp"]) <= 0:
						enemy["node"].visible = false
					break
		elif not dead and dodge_timer <= 0.0 and pos.distance_to(player.position) <= PLAYER_HIT_RADIUS:
			player_hp -= 1
			hurt_flash = 0.15
			dead = true
			if player_hp <= 0:
				player_hp = 0
				_lose_fight()
		if dead:
			_remove_shot(shot)

	for enemy in enemies:
		if int(enemy["hp"]) <= 0:
			continue
		enemy["cooldown"] = maxf(0.0, float(enemy["cooldown"]) - delta)
		var enemy_pos: Vector2 = enemy["position"]
		var to_player := player.position - enemy_pos
		if fight_active:
			if to_player.length() > 1.0:
				var next: Vector2 = enemy_pos + to_player.normalized() * ENEMY_SPEED * delta
				if not _blocked_by_building(next):
					enemy["position"] = next
					enemy["node"].position = next - Vector2(10.0, 10.0)
			if float(enemy["cooldown"]) <= 0.0 and to_player.length() <= ENEMY_FIRE_RANGE:
				enemy["cooldown"] = ENEMY_FIRE_COOLDOWN
				_spawn_shot(enemy_pos, to_player.normalized() * ENEMY_SHOT_SPEED, false)
		if float(enemy["flash"]) > 0.0:
			enemy["flash"] = maxf(0.0, float(enemy["flash"]) - delta)
			enemy["node"].color = COLOUR_ENEMY_HIT if float(enemy["flash"]) > 0.0 else COLOUR_ENEMY

	if fight_outcome == "" and fight_active and _living_enemies() == 0:
		fight_outcome = "won"
		street_life.set_alert(false)
	_update_fight_hud()


func _remove_shot(shot: Dictionary) -> void:
	if is_instance_valid(shot["node"]):
		shot["node"].queue_free()
	shots.erase(shot)


func _lose_fight() -> void:
	if fight_outcome == "lost":
		return
	fight_outcome = "lost"
	street_life.set_alert(false)
	dodge_timer = 0.0
	player.velocity = Vector2.ZERO
	fight_panel.visible = true
	fight_text.text = "STREET FIGHT LOST\n\nR — retry the street"


func _update_fight_hud() -> void:
	if hp_label == null:
		return
	hp_label.text = "HP %d/%d" % [player_hp, PLAYER_MAX_HP]
	hp_label.add_theme_color_override("font_color", COLOUR_HP_LOW if player_hp <= 2 else COLOUR_HP)
	var living := _living_enemies()
	# Peaceful default: no HP, no hostile count and no fight hints on the HUD until the
	# optional encounter has actually started.
	var fighting := fight_active or fight_outcome != ""
	hp_label.visible = fighting
	fight_label.visible = fighting
	if fight_outcome == "won":
		fight_label.text = "Street clear — the goons are down."
	elif fight_outcome == "lost":
		fight_label.text = "Down. Press R to retry."
	elif fight_active:
		fight_label.text = "Fight! %d hostile(s) left · click — fire · Space — dodge" % living
	else:
		fight_label.text = ""


## Start the optional goon encounter. Only _interact() calls this — the player has to walk
## up to a goon and press E. Nothing triggers it from movement or from firing.
func _start_fight() -> void:
	if fight_active or fight_outcome != "":
		return
	fight_active = true
	street_life.set_alert(true)
	_update_fight_hud()


func _update_aim_line() -> void:
	if aim_line == null:
		return
	aim_line.visible = fight_active and fight_outcome == ""
	var dir: Vector2 = aim_direction.normalized() if aim_direction.length() > 0.0 else Vector2.RIGHT
	aim_line.set_point_position(0, player.position + dir * 16.0)
	aim_line.set_point_position(1, player.position + dir * 48.0)
	aim_line.default_color = COLOUR_SHOT if fire_cooldown > 0.0 else COLOUR_PLAYER