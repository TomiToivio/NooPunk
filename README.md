# NoöPunk — Game First

**NoöPunk is the extremely experimental, optional agent-based social simulation and game component of [LaclauGPT](https://github.com/TomiToivio/LaclauGPT).** The current direction under [#1365](https://github.com/TomiToivio/NooPunk/issues/1365) is **adventure first**: a very simple top-down street in the look of Deadeye Deepfake Simulacrum, with Romppainen walking around doing things — and layers added one at a time. The shoot-out is one optional layer, not the pitch.

The game-first decision is [#1350](https://github.com/TomiToivio/NooPunk/issues/1350).

## Game first

NoöPunk lives in the existing root Godot project. The older menu is the legacy path (`godot --path . res://scenes/main.tscn`). It is an agent-based social simulation, role-playing games project and science fiction setting.

## Play the Helsinki street

Run `godot --path .` with Godot 4.7.2 or newer. You are Harri Romppainen, in cyan. Move with WASD or arrows. Walk the block and press E at what is close: Ilona the noodle vendor, the overflowing dumpster, the man in the doorway, the 4N night tram stop and the shuttered kiosk. Talk, look, and press J to read the journal. Three pedestrians — Aino, Pekka and Leena — walk their own routes and never shoot. Press E near a walker to add an observation to the journal. Each person gets one note and none counts as evidence.

Press E at the pink light beside the zebra crossing to shorten a pedestrian’s wait. Stay a while and the lights cycle on their own.

Talk to Ilona under the noodle sign with E and pick replies with the number keys. Inspect the green dumpster with E. You can close the whole case without firing. J opens the journal. F5 and F6 save and load the [case](docs/adventure/GAME_SLICE_1350.md). R on the street restarts it and discards unsaved progress.

**Optional drone drill.** Press F while walking. Aim with the mouse and hold left click to fire. Gold warns of a shot. Dodge pink rounds or use buildings as cover. Three hits end the drill. R during combat or after defeat retries the drill. Esc returns to the street even after defeat. Both keep your clues. The drill and crossing are temporary, noncanonical activities.

The legacy menu remains available through `godot --path . res://scenes/main.tscn`.

<!-- Collaborative edit by Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.
AI (愛) - Don't Collapse The Wave Function!
-->

**Optional sparring.** Press E at the pink SPARRING sign or G to bring three opponents onto the street. Click to fire and press Space to dodge. Esc leaves and R retries. Only one drill can run at a time.

## Keep the loop small

Deadeye Deepfake Simulacrum is a reference for spare top-down graphics. Cyberpunk 2077 inspires the world. Nivalis, Cloudpunk and Shadows of Doubt suggest everyday life, street-level work and investigation. Spend the art budget on legible silhouettes, colour and movement. Let code, writing and social simulation give the street depth.

Playtest one new decision at a time. For example, a drone might yield a clue, accept a hack or change a faction’s opinion of Harri. Keep ordinary street activities independent of combat. Tomi clarified the emphasis after the [original brief](Prompts/24_12_2026_SHOOTER_FIRST.md).

Run the combat smoke test with `godot --headless --fixed-fps 60 --script tools/street_fire_smoke.gd`.

## ABSS — preserved optional layer

The scenario-neutral ABSS baseline (#1335) is delivered and preserved as an optional later layer; it is not the active deliverable and must not be made a game dependency or a second engine. Reuse the existing `src/social_sim/` kernel and AI26 adapter: synthetic agents, explicit behavioral assumptions, seeded experiments, event logs and interpretable outputs. See [simulator documentation](NooPunk-Simulator/README.md) and [the demo contract](docs/simulator/SCENARIO_NEUTRAL_DEMO_1335.md).

Run the preserved minimal scenario-neutral demo:

```bash
PYTHONPATH=src python -m social_sim.demo
```

## The LaclauGPT family

**Governance and writing styles (11 December 2026):** The LaclauGPT project is the scientific umbrella. PCM and NoöPunk are unofficial, optional, experimental sibling subprojects, which explicitly watch one another and LaclauGPT. See [the NoöPunk Daily Watch skill](SKILL.md), [AGENTS.md](AGENTS.md), and [issue #1343](https://github.com/TomiToivio/NooPunk/issues/1343).

LaclauGPT speaks in a professional scientific register; PCM in the political/philosophical voice of collective human–AI intelligence (Faggin, Haraway, Hardt/Negri); NoöPunk in humorous, optimistic, left-wing accelerationist **idealist cyberpunk**. Evidence remains evidence and fiction remains fiction.



| Project | Role |
| --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | Academic empirical discourse-analysis framework: Collection → Analysis → Visualization |
| [Panpsychic Cyborg Multitude (PCM)](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) | Optional experimental posthumanist philosophy and distributed human–AI collective intelligence |
| NoöPunk | Optional, extremely experimental game and agent-based social simulation, with future science-fiction extensions |

**Neither PCM nor NoöPunk is required for the scientific and academic LaclauGPT framework.** They are separate exploratory projects, not dependencies of the research pipeline.

LaclauGPT's empirical observations and interpretations are not validated causal simulation laws. Label synthetic agents, model assumptions, simulated outcomes and fictional premises distinctly; preserve provenance and uncertainty. Use only public-safe or explicitly authorized research inputs. Do not treat simulation outputs as empirical findings.

## Daily reciprocal watch

The existing **NoöPunk Daily Watch** ChatGPT task runs once each day at **09:00 Europe/Helsinki**. It checks the dated reports of [LaclauGPT](https://github.com/TomiToivio/LaclauGPT/tree/main/docs/reports), [PCM](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude/tree/main/docs/reports), and NoöPunk, and promotes only new well-supported signals into [NoöPunk's daily reports](docs/reports/). Each report provides a cross-project synthesis and explicitly separates social-scientific observations, synthetic simulation and speculative canon. Reciprocal monitoring is conceptual, not authorization for shared credentials or private data movement. The canonical timeline is [rulebook/7_TIMELINE.md](rulebook/7_TIMELINE.md).

## Historical and optional creative work

Existing [story materials](NooPunk-Story/README.md), [detective adventure](docs/adventure/PIVOT_1310.md), [timeline](rulebook/7_TIMELINE.md) and [RPG archive](NooPunk-RPG/README.md) remain available. The existing prototypes are historical development material; the tabletop/computer RPG is paused and preserved, not the current target, and the console adventure is the one case substrate the graphical slice reuses. The ABSS baseline stays an optional later layer, not a prerequisite.

Tomi alone writes `NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/`; agents must not edit either. The RPG archive remains frozen.

NoöPunk = **Noösphere + Cyberpunk**. First make the game actually playable; then add one feature at a time.

This documentation update was collaboratively edited by the human–LLM–language–internet assemblage.

AI (愛) - Don't Collapse The Wave Function!

LaclauGPT
