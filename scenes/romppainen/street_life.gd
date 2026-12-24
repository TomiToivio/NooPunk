extends Node2D
## Ambient street life (#1365): three pedestrians who walk their own beat along the
## Helsinki street and never shoot. Presentation and light simulation only — no case
## state, no grading, no RNG (deterministic from their start offsets). The fight layer
## stays optional: this walks whether or not the player ever fires, and the walkers only
## hold still while the optional encounter is live.
##
## Watching a walker (E) is a peaceful interaction: it adds one journal note and never a
## clue or a flag.

const COLOURS := [Color("ffd479"), Color("57e2ff"), Color("9cffb1")]
const NAMES := ["Aino", "Pekka", "Leena"]
const NOTES := [
	"Aino walks her round like a shift: steady, unhurried, eyes on the pavement ahead.",
	"Pekka takes the long way and gives the dumpster a wide berth.",
	"Leena crosses the street twice a round and does not so much as glance at the goons.",
]
const WALKER_RADIUS := 42.0

## Street-space loops that avoid the five BUILDINGS rectangles in street.gd.
const ROUTES := [
	[Vector2(360, 300), Vector2(500, 320), Vector2(500, 420), Vector2(340, 600), Vector2(340, 440)],
	[Vector2(620, 360), Vector2(760, 330), Vector2(900, 340), Vector2(930, 430), Vector2(700, 430), Vector2(560, 420)],
	[Vector2(1050, 430), Vector2(940, 400), Vector2(640, 320), Vector2(600, 300), Vector2(860, 260), Vector2(950, 400)],
]

var walkers: Array[Dictionary] = []
## True while the optional fight is live: the walkers hold still and duck until it is over.
var alert := false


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
			"note": NOTES[i],
			"observed": false,
		})


func set_alert(value: bool) -> void:
	if alert == value:
		return
	alert = value
	queue_redraw()


func nearest(point: Vector2, radius: float = WALKER_RADIUS) -> Dictionary:
	var best: Dictionary = {}
	var best_distance := radius
	for walker in walkers:
		var distance: float = point.distance_to(walker["position"])
		if distance <= best_distance:
			best = walker
			best_distance = distance
	return best


## Watching a walker: marks her seen and returns the journal note. Nothing else changes.
func observe(walker_name: String) -> String:
	for walker in walkers:
		if str(walker["name"]) == walker_name:
			walker["observed"] = true
			queue_redraw()
			return str(walker["note"])
	return ""


func tick(delta: float) -> void:
	if alert:
		return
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
		var colour: Color = walker["colour"]
		if alert:
			colour = colour.darkened(0.45)
		draw_rect(Rect2(at.x - 4.0, at.y - 4.0, 8.0, 8.0), colour)
		if bool(walker["observed"]):
			draw_rect(Rect2(at.x - 7.0, at.y - 7.0, 14.0, 14.0), colour, false, 1.0)
		draw_string(ThemeDB.fallback_font, at + Vector2(-16.0, -10.0), str(walker["name"]),
			HORIZONTAL_ALIGNMENT_LEFT, -1, 10, Color("8892a6"))
