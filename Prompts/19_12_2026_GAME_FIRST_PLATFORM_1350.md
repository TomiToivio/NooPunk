# Prompt: NoöPunk goes game first — a simplified graphical game platform

- **Date:** 2026-12-19
- **Topic:** issue #1350
- **Source:** Tomi's own issue text in NoöPunk, <https://github.com/TomiToivio/NooPunk/issues/1350>
- **Archive status:** original author prompt, retained verbatim for future reuse. It **is** a current author decision for the game-first priority it describes, but the archive itself grants no further scope and promotes no abandoned idea to canon.

## Original prompt (verbatim issue text)

## New author priority — 2026-12-19

> First make the most simplified game platform possible, i.e. a Blade Runner-like detective running around in a cyberpunk world. Something like [Deadeye Deepfake Simulacrum](https://store.steampowered.com/app/1545990/Deadeye_Deepfake_Simulacrum/).

**Game platform first.** This is the new highest-priority development direction within NoöPunk, superseding the ABSS-first ordering in #1335 and the simulation/tabletop-first dependencies in #1348 and #1349. The goal is to have something Tomi can actually play as soon as possible. NoöPunk is still Noösphere + Cyberpunk: original, humorous, humane, speculative idealist cyberpunk.

Use Blade Runner as a broad noir/detective atmospheric reference and Deadeye Deepfake Simulacrum as a reference for a compact, low-fidelity, top-down cyberpunk game with a visible controllable character. **Not a clone:** create original NoöPunk characters, maps, graphic style, UI, dialogue and assets; do not reproduce the references' levels, art, text, music or proprietary mechanics/assets. No requirement to reproduce all their features.

## P0: a tiny game that runs

Start with Etsivä Harri Romppainen in a small fictional 2045 Helsinki street/district. A suggested presentation is simple 2D top-down, with deliberately inexpensive original placeholder art. Gray boxes plus neon signs are enough — the detective must be able to move.

- Launch directly into a local single-player game with a controllable character, readable camera/view, keyboard movement, collision and one walkable map. No setup beyond a documented run command and the necessary game runtime.
- Add one or two points of interest (e.g. a door, person or evidence object), a single interact action and short UI feedback.
- Make the first tiny playable investigation: speak to one fictional NPC or inspect an object, collect one clue, and reach a simple conclusion/endpoint. Use a clearly marked noncanonical synthetic development case unless Tomi approves story content.
- Keep the interface minimal (movement, interact, evidence/goal feedback, restart/quit). Use original simple art rather than blocking on polished graphics.
- Ship the smallest working increment first: walking around is milestone 1; interaction and one case are milestone 2. Iterate by actually playing.

## Implementation and overlap ledger

This is a new priority decision and a **graphical playable slice**, not a new game engine or a duplicate of a completed text-adventure tracker. Repository preflight:

- #1310 is closed after the original IF scaffold; it already reports scene/choice/clue/notebook/save handling and a synthetic case, with PRs #1311/#1313/#1328. In particular #1328 changed `NooPunk-Simulator/Code/adventure.py` and `tests/test_detective_adventure_1310.py`. Read `docs/adventure/PIVOT_1310.md`; inspect the actual existing console `src/console/`, `scripts/noopunk_case.py`, `src/rules/investigation.py` and the existing adventure runtime before deciding the single authoritative case-state interface. Never implement a second clue model or save format.
- The root `project.godot` already defines movement, interact and journal inputs with `scenes/main.tscn`; older top-down prototypes exist (#827/#829, #749, #848/#897). Start by auditing the existing graphical front end, scene, assets and module boundaries against current main. Prefer the existing root Godot project if it can be stripped to a small independent scene without inheriting the full RPG rules; reuse rather than create a separate engine. A different lightweight presentation adapter needs justification and no duplicate runtime. The graphical front end is specifically in scope here; no broad revival of old features.
- #1335's scenario-neutral ABSS core `src/social_sim/` is already delivered (#1337–#1339); preserve it for optional later integration. Do not fork it, make it a dependency, or move real research data into NoöPunk.
- #1348 and #1349 are ongoing longer-term simulation and tabletop/RPG design trackers, not blocking requirements for this sprint. #1329 remains author-dependent canonical writing, not a gate for synthetic playtesting. No open PR was returned in the preflight; recheck current main and active work before claiming implementation.
- Expected edits: root `README.md`, `AGENTS.md` and any existing canonical development guidance to reflect this priority; narrowly scoped existing Godot scene/controller/UI and relevant tests/docs. Audit exact paths and existing functionality before committing; choose a single game frontend and authoritative shared case contract. Preserve compatibility and never change tests merely to conceal regressions. Use reviewed issue-specific PRs.

## Explicitly defer

- Full RPG system and tabletop rules, CWN/SWN parity expansion, leveling, inventory/economy, combat, detailed hacking, PSI and complex mechanics.
- Full ABSS integration, procedural city/population, LLM agents, live API or research-data integration, multiplayer, multiple frontends, large maps, custom engine and fancy assets.
- Lore encyclopedias and canonical story writing. Preserve `NooPunk-RPG/` as frozen, `NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/` as Tomi-only; no modifications there. Existing scientific and story assets stay intact. The game must work completely offline with invented data and no ABSS, LLM, private research or network requirement.

These may be explored after the first playable game is useful and enjoyable; don't let future architecture delay it. NoöPunk remains optional to the LaclauGPT academic pipeline.

## Acceptance

- [ ] README/AGENTS and relevant tracker pointers designate this as P0 game-first direction; no contradictions with older ABSS-first guidance.
- [ ] One documented local launch path and a playable small graphical cyberpunk scene.
- [ ] Responsive movement and collision; at least one reachable interactive object/NPC.
- [ ] One tiny playable noncanonical investigation with an observable end state and a restart path; no mandatory full RPG or ABSS.
- [ ] Basic automated smoke/regression tests where applicable plus a short human playtest receipt; preserve existing tests and protected paths.
- [ ] No new duplicate engine, no unlicensed copied assets, no canonical human-only manuscript edits.

**Priority rule:** make the smallest playable game first; then add one feature at a time based on playtesting and Tomi's decisions. No deadline imposed; other tracks are deferred, not discarded.

AI (愛) - Don't Collapse The Wave Function!

