# Playable platform slice — runbook (#1350)

The first playable NoöPunk game platform: a small top-down cyberpunk street in a fictional 2045
Helsinki, with **Etsivä Harri Romppainen** as a visible, controllable character. The reference from
Deadeye Deepfake Simulacrum is the *look* — a very simple top-down pixel street — not a pitch for a
shooter: this is a simulation and adventure slice where Harri walks around doing things. He talks to
people, reads what is on the kerb, takes notes, and the small case is one job among them. The
shoot-out is an optional layer, never the price of entry.

**Everything in the case is a synthetic development fixture, not canon.** The case file says so in data
(`development_fixture: true`, `canon: false`); the detective's real first case is Tomi's to write. No
author prose, no research data, no LLM, no network — the slice runs completely offline.

## Run it

Requires Godot **4.7.2** (the version CI pins and tests) or newer, and this repository:

```bash
godot --path .
```

The project launches directly into the slice (`run/main_scene` = `res://scenes/romppainen/street.tscn`).
The older title menu still exists at `res://scenes/main.tscn`:

```bash
godot --path . res://scenes/main.tscn
```

## Controls

| Key | Action |
|---|---|
| WASD / arrow keys | walk |
| Mouse | aim — only inside the optional fight encounter |
| Left click | fire — only inside the optional fight encounter |
| Space | dodge (a short invulnerable dash) — only inside the optional fight encounter |
| E | interact: talk, inspect, watch a passer-by, or confront a goon |
| 1–9 | pick a dialogue choice |
| J | journal (clues, notes, objective) |
| F5 | save to `user://romppainen_street_save.json` |
| F6 | load that save |
| R | restart the case (or retry the street after a lost fight) |
| Esc | close the dialogue or the journal |

## The tiny case

- **Objective:** collect both leads — the receipt and the vendor's statement.
- **Ilona, the night noodle vendor** (yellow square, mid-street): ask about the courier → a clue.
- **The overflowing dumpster** (green square, east side): inspect → a receipt and a journal note.
- With both clues the ending appears; **R** restarts.

## What else is on the street (24 December 2026)

Walking around is the game; the case is one reason to do it. Five things answer to **E** — two
people and three objects:

- **The man in the doorway** (west side): a neighbour with two or three sentences about the night.
  He adds a journal note, not a clue — the case can be closed without ever talking to him.
- **The 4N night tram stop** (middle of the street): a timetable from 2019; the 4N is not coming.
- **The shuttered kiosk** (east side): a note that says `BACK IN 10`, dated two years ago.
- **Three pedestrians** — Aino, Pekka and Leena — walk loops of their own along the street and
  never shoot. They are pure street life: no health, no inventory, no damage, no case state
  (`street_life.gd`).

The world reacts a little, not at all mechanically: the street never needs the gun, the HUD does not
advertise it, and the fight layer starts only when you choose the encounter.

## The optional street fight (#1365)

The street is a small top-down adventure first — DDS-like in spirit: one screen, a few pixels, no
tutorial. The fight sits on top of the #1350 slice without touching the case model and is optional:
the street is peaceful unless you choose the encounter.

- **The street starts peaceful.** Walking past the goons, standing next to them, or clicking on
  the street starts nothing. The HUD shows no HP and no hostile count until the encounter is on;
  the detective path (vendor, dumpster, two clues, ending) needs no fight.
- **Starting it:** walk to a goon (red square on the far side of the street) and press **E** —
  `E — confront the goons (optional fight)`. While the encounter is on, the HUD shows HP and the
  hostiles left.
- **You:** 5 HP. **Goons:** 2 HP each, they walk toward you and fire back.
- **Cover:** the buildings block every shot — yours and theirs. Shots are the small yellow
  (player) and orange (enemy) pixels.
- **Dodge:** Space is a short dash with a 1 s cooldown; while dodging, shots pass through you.
- **Finish or lose:** downing all three shows *Street clear* — the case stays playable. Being
  downed shows a retry panel; **R** restarts the street at once.
- **The case stays independent:** the fight pauses while a dialogue is open and on the ending
  overlay; the detective smoke tests (`street_smoke.gd`, `street_keys.gd`) still pass unchanged.

## Street life (#1365)

A light peaceful simulation layer: three pedestrians (Aino, Pekka, Leena — small coloured squares
with their names) walk their own fixed waypoint rounds along the open pavement and never shoot.
They are deterministic (no RNG, no physics).

- Walk up to one and press **E** (`E — watch Aino`): the observation goes to the journal as a
  short note. It never adds a clue or advances the case.
- While the optional fight is live they stop and duck; they resume their rounds after it is won
  or lost.
- Paths avoid the buildings and stay in the world (checked by `tests/godot/test_street_life.gd`).

The earlier five-drone arcade (`street_fire.gd`, from the first half of #1365) is no longer wired
into the street (24 December 2026): the goon layer above is the one fight layer the scene uses.

## Windowed playtest — 19 December 2026

A windowed run on `f87c1d7` (Godot 4.7.2, 1280x720, arrow keys and WASD only) went from spawn through
Ilona, the receipt, the ending and R restart. Where the player hesitated, and what changed here:

- **At launch the HUD did not say how to move.** The clue strip listed only J/F5/F6/R, and its fixed
  y coordinate drew it over the three-line goal block. The goal and strip now share a VBox; the strip
  also names WASD / arrows, E, 1-9, J and R.
- **In dialogue the street prompt stayed under the dialogue panel**, and nothing said a number key
  answers. The prompt is hidden while a dialogue is open; the strip says `1–9 — choose`.
- **On the ending the prompt stayed under the overlay**, and J opened the journal *behind* the
  ending text. The prompt is hidden when the case is finished; the journal is drawn after the
  ending overlay and the ending steps aside while the journal is open (Esc brings it back).
- R restarted cleanly at spawn with an empty case; the natural next press after the ending was J to
  re-read the journal, which now works.

This was an agent's windowed run, not a person at the keyboard: the human playtest receipt is still
open.

## How it is built (and what it does not add)

- **One case model.** The slice instantiates `NooPunkCaseState` (`src/godot/case_state.gd`) — the same
  engine the Lakkahaltia case and its tests already use — with the fixture's `case.json` and
  `dialogue.json`. Clues, flags, journal, endings and the save format are the existing ones; the slice
  adds **no second clue model, save format or engine**.
- **Presentation only.** `scenes/romppainen/street.gd` draws the street from rectangles, moves a
  `CharacterBody2D` with the project's existing `move_*` input actions, and calls into the case state.
- **Original art by construction.** Buildings, neon signage and characters are coloured rectangles with
  invented Finnish shop names (`NUUDELIT 24H`, `AVOIN`, `SÄHKÖINEN UNI`). No third-party asset, no
  reference-game art, text or music.

## Test it

```bash
# the whole Godot suite (includes tests/godot/test_romppainen_street.gd)
godot --headless --path . --script res://tools/run_godot_tests.gd

# the play loop without a renderer: both POIs, both clues, the ending
godot --headless --path . --script res://tools/street_smoke.gd

# the keyboard path: arrow keys move, E talks, E inspects, R restarts, a wall stops the player
godot --headless --path . --fixed-fps 60 --script res://tools/street_keys.gd

# the fight: real clicks and Space, goons down, win, lose, retry panel
godot --headless --path . --fixed-fps 60 --script res://tools/street_fight_smoke.gd

# the scene alone must print STREET_READY and no script error
godot --headless --path . res://scenes/romppainen/street.tscn --quit-after 60
```

`tools/godot_smoke.sh` runs the same checks in CI. The play smoke drives the scene's own `_interact()`
so it exercises the code path an `E` press reaches.

## Deferred on purpose (#1350)

Full RPG and tabletop rules, CWN/SWN parity, leveling, inventory/economy, combat, detailed hacking, PSI,
ABSS integration, procedural city or population, LLM agents, live APIs, multiplayer, multiple frontends,
large maps, a custom engine and polished assets. The next increment comes from playtesting: pick one
feature, add it, play again.

## Known limits

- Placeholder art only; no audio.
- One map, five interactables (two NPCs, three objects), three pedestrians, one ending — plus the
  optional #1365 street fight (three goons, no other combat).
- The save is a development convenience, not a product feature.

AI (愛) - Don't Collapse The Wave Function! (ΨΦ愛)
