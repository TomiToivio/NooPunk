# NoöPunk — Game First

**NoöPunk is the extremely experimental, optional agent-based social simulation and game component of [LaclauGPT](https://github.com/TomiToivio/LaclauGPT).** Current direction: [#1350](https://github.com/TomiToivio/NooPunk/issues/1350) — game first.

It has three goals:

1. **A playable game:** a compact, original, 2D top-down detective game — Etsivä Harri Romppainen running around in a cyberpunk Helsinki.
2. **Agent-based social simulation:** build a basic, inspectable simulator of social agents, relations, communication and emergent political dynamics, informed by LaclauGPT.
3. **Science fiction and role-playing games:** explore a more futuristic and speculative version of the AI26 scenario, for lulz — and Tomi Toivio's strange obsession with combining computational social science and RPGs.

## Game first

The immediate priority is the most simplified playable game platform possible: a tiny local single-player slice with a controllable character, one walkable map, one interact action, one clue and a simple conclusion — starting in a small fictional 2045 Helsinki street or district.

Run it from a checkout with Godot 4.7.2 or newer:

```bash
godot --path .
```

That launches directly into the street slice (`scenes/romppainen/street.tscn`). The old title menu stays reachable as an explicit legacy path at `godot --path . res://scenes/main.tscn`; controls, the case and the tests are in [the slice runbook](docs/adventure/GAME_SLICE_1350.md).

Built on the existing root Godot project and the existing case substrate (`NooPunkCaseState`), with a deliberately inexpensive original placeholder art style. No new engine, no restored full-RPG mechanics, and no ABSS, LLM or network requirement. See [the game-first direction (#1350)](https://github.com/TomiToivio/NooPunk/issues/1350); the author's prompt is archived verbatim in [Prompts/19_12_2026_GAME_FIRST_PLATFORM_1350.md](Prompts/19_12_2026_GAME_FIRST_PLATFORM_1350.md).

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
