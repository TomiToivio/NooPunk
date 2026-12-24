extends Node2D
## Ambient street life (#1365): three pedestrians who walk their own beat along the
## Helsinki street and never shoot. Presentation and light simulation only — no case
## state, no fight hooks, no grading, no RNG (deterministic from their start offsets).
## The fight layer stays optional: this walks whether or not the player ever fires.

const COLOURS := [Color("ffd479"), Color("57e2ff"), Color("9cffb1")]
const NAMES := ["Aino", "Pekka", "Leena"]

## Street-space loops that avoid the five BUILDINGS rectangles in street.gd.
const ROUTES := [
	[Vector2(360, 300), Vector2(500, 320), Vector2(500, 420), Vector2(340, 600), Vector2(340, 440)],
	[Vector2(620, 360), Vector2(760, 330), Vector2(900, 340), Vector2(930, 430), Vector2(700, 430), Vector2(560, 420)],
	[Vector2(1050, 430), Vector2(940, 400), Vector2(640, 320), Vector2(600, 300), Vector2(860, 260), Vector2(950, 400)],
]

var walkers: Array[Dictionary] = []


func _ready() -> void:
	for i in ROUTES.size():
		var route: Array = ROUTES[i]
		walkers.append({
			"name": NAMES[i],
			"colour": COLOURS[i],
			"route": route,
			"target": 1 % route.size(),
			"position": route[0],
			"speed": 30.0 + 6.0 * i,
		})


func tick(delta: float) -> void:
	for walker in walkers:
		var route: Array = walker["route"]
		var here: Vector2 = walker["position"]
		var goal: Vector2 = route[walker["target"]]
		var step: float = float(walker["speed"]) * delta
		if here.distance_to(goal) <= step:
			walker["position"] = goal
			walker["target"] = (int(walker["target"]) + 1) % route.size()
		else:
			walker["position"] = here + here.direction_to(goal) * step
	queue_redraw()


func _draw() -> void:
	for walker in walkers:
		var at: Vector2 = walker["position"]
		draw_rect(Rect2(at.x - 4.0, at.y - 4.0, 8.0, 8.0), walker["colour"])
		draw_string(ThemeDB.fallback_font, at + Vector2(-16.0, -10.0), str(walker["name"]),
			HORIZONTAL_ALIGNMENT_LEFT, -1, 10, Color("8892a6"))
