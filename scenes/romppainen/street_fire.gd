extends Node2D
## Disposable arcade round. No case data, inventory or persistent state.
enum Phase { READY, LIVE, CLEAR, DOWN }
const PINK := Color("ff497f")
const ICE := Color("72faff")
const GOLD := Color("ffcd56")
const POSTS := [Vector2(160, 340), Vector2(570, 160), Vector2(610, 520),
	Vector2(890, 295), Vector2(1100, 420)]
var phase := Phase.READY
var hp := 3
var cooldown := 0.0
var grace := 0.0
var drones: Array[Dictionary] = []
var shots: Array[Dictionary] = []
var sparks: Array[Dictionary] = []
var aim := Vector2.RIGHT
var hero: Vector2
var walls: Array
var bounds: Rect2


func setup(start: Vector2, buildings: Array, world: Rect2) -> void:
	phase = Phase.READY
	hp = 3
	cooldown = 0.0
	grace = 0.0
	drones.clear()
	shots.clear()
	sparks.clear()
	hero = start
	queue_redraw()
	walls = buildings
	bounds = world
	for post in POSTS:
		drones.append({"at": post, "delay": 0.7 + 0.37 * drones.size()})


func _burst(at: Vector2, colour: Color) -> void:
	for i in 8:
		sparks.append({"at": at, "v": Vector2.RIGHT.rotated(i * PI / 4) * 114,
			"life": 0.19, "colour": colour})


func _blocked(at: Vector2) -> bool:
	if not bounds.has_point(at):
		return true
	for wall in walls:
		if wall.has_point(at):
			return true
	return false


func tick(dt: float, pos: Vector2, cursor: Vector2, fire: bool) -> void:
	hero = pos
	aim = hero.direction_to(cursor)
	queue_redraw()
	for spark in sparks.duplicate():
		spark.at += spark.v * dt
		spark.life -= dt
		if spark.life <= 0:
			sparks.erase(spark)
	if phase == Phase.READY and fire:
		phase = Phase.LIVE
	if phase != Phase.LIVE:
		return
	cooldown -= dt
	grace -= dt
	if fire and cooldown <= 0 and aim != Vector2.ZERO:
		shots.append({"at": hero, "v": aim * 620, "enemy": false})
		cooldown = 0.14
	for drone in drones:
		drone.delay -= dt
		if drone.delay <= 0:
			var dir := (hero - Vector2(drone.at)).normalized()
			if dir == Vector2.ZERO:
				dir = Vector2.RIGHT
			shots.append({"at": drone.at, "v": dir * 175, "enemy": true})
			drone.delay = 1.65
	for shot in shots.duplicate():
		shot.at += shot.v * dt
		if _blocked(shot.at):
			shots.erase(shot)
		elif shot.enemy:
			if hero.distance_to(shot.at) < 14:
				shots.erase(shot)
				if grace <= 0:
					hp -= 1
					grace = 0.85
					_burst(hero, GOLD)
					if hp == 0:
						phase = Phase.DOWN
		else:
			for drone in drones:
				if drone.at.distance_to(shot.at) < 17:
					_burst(drone.at, PINK)
					drones.erase(drone)
					shots.erase(shot)
					if drones.is_empty():
						phase = Phase.CLEAR
					break
		if phase != Phase.LIVE:
			shots.clear()
			break


func _pixel(at: Vector2, w: int, h: int, colour: Color) -> void:
	draw_rect(Rect2(at.round(), Vector2(w, h)), colour)


func _draw() -> void:
	for drone in drones if phase != Phase.READY else []:
		var at: Vector2 = drone.at
		var hot: bool = phase == Phase.LIVE and drone.delay < 0.32
		var light := GOLD if hot else PINK
		_pixel(at + Vector2(-11,-7), 22, 14, light)
		_pixel(at + Vector2(-7,-3), 14, 6, Color.BLACK)
		_pixel(at + Vector2(-2,-2), 4, 4, Color.WHITE)
		for side in [-1, 1]:
			_pixel(at + Vector2(side * 15 - 2,-10), 4, 20, light)
			_pixel(at + Vector2(side * 15 - 6,-12), 12, 3, light)
		if hot:
			draw_arc(at, 22, 0, TAU, 16, GOLD, 2)
	for shot in shots:
		if shot.enemy:
			_pixel(shot.at - Vector2(5,5), 10, 10, PINK)
			_pixel(shot.at - Vector2(2,2), 4, 4, Color.WHITE)
		else:
			draw_line(shot.at, shot.at - shot.v * 0.017, ICE, 4)
	for spark in sparks:
		_pixel(spark.at, 4, 4, spark.colour)
	var coat := GOLD if grace > 0 else ICE
	_pixel(hero + Vector2(-9,-5), 18, 12, coat)
	_pixel(hero + Vector2(-6,-12), 12, 8, coat)
	_pixel(hero + Vector2(-5,-9), 10, 3, Color.BLACK)
	for side in [-1, 1]:
		_pixel(hero + Vector2(side * 6 - 3,7), 6, 5, coat)
	if phase == Phase.LIVE:
		draw_line(hero, hero + aim * 22, Color.WHITE, 4)
