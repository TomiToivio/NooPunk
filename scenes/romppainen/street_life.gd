extends Node2D
## Ambient street life for the #1365 street: a few passers-by walking the block.
##
## Simulation only — no case data, no inventory, no combat, no damage. Each walker drifts
## along a fixed lane, turns at the end, and stops to look when Romppainen comes close.
## The motion is deterministic (it follows from tick(dt)), so tests can step it without a
## clock, and the drawing stays rectangle-only: no third-party asset enters the repository.

const PAUSE_DISTANCE := 56.0
const PAUSE_TIME := 1.1

var walkers: Array[Dictionary] = []


func setup(_world: Rect2) -> void:
	walkers.clear()
	walkers.append(_walker("commuter", 300.0, 90.0, 520.0, 44.0, Color("b9a6d7")))
	walkers.append(_walker("courier", 372.0, 640.0, 1210.0, 58.0, Color("7fb7c9")))
	walkers.append(_walker("dog_walker", 452.0, 40.0, 660.0, 36.0, Color("c9b07a")))


func _walker(id: String, y: float, from_x: float, to_x: float, speed: float, colour: Color) -> Dictionary:
	return {
		"id": id,
		"at": Vector2(from_x, y),
		"from_x": from_x,
		"to_x": to_x,
		"speed": speed,
		"direction": 1.0,
		"wait": 0.0,
		"colour": colour,
		"looking": false,
	}


func tick(dt: float, player_position: Vector2) -> void:
	for walker in walkers:
		var at: Vector2 = walker["at"]
		if float(walker["wait"]) > 0.0:
			walker["wait"] = maxf(0.0, float(walker["wait"]) - dt)
			walker["looking"] = true
			continue
		if at.distance_to(player_position) <= PAUSE_DISTANCE:
			walker["wait"] = PAUSE_TIME
			walker["looking"] = true
			continue
		walker["looking"] = false
		at.x += float(walker["direction"]) * float(walker["speed"]) * dt
		if at.x >= float(walker["to_x"]):
			at.x = float(walker["to_x"])
			walker["direction"] = -1.0
		elif at.x <= float(walker["from_x"]):
			at.x = float(walker["from_x"])
			walker["direction"] = 1.0
		walker["at"] = at
	queue_redraw()


func _draw() -> void:
	for walker in walkers:
		var at: Vector2 = walker["at"]
		var colour: Color = walker["colour"]
		draw_rect(Rect2(at + Vector2(-5.0, -14.0), Vector2(10.0, 14.0)), colour)
		draw_rect(Rect2(at + Vector2(-4.0, -19.0), Vector2(8.0, 6.0)), colour)
		draw_rect(Rect2(at + Vector2(-2.0, -11.0), Vector2(4.0, 2.0)), Color("0d0f16"))
		draw_line(at + Vector2(-5.0, 0.0), at + Vector2(-6.0, 5.0), colour, 2.0)
		draw_line(at + Vector2(5.0, 0.0), at + Vector2(6.0, 5.0), colour, 2.0)
		if bool(walker["looking"]):
			draw_rect(Rect2(at + Vector2(-1.0, -26.0), Vector2(2.0, 4.0)), Color("ffd479"))
