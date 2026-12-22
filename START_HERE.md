# START HERE: NoöPunk game first (#1350)

**CURRENT DIRECTION (2026-12-19, [#1350](https://github.com/TomiToivio/NooPunk/issues/1350)):** NoöPunk's active target is the **game first** — the most simplified playable game platform, a tiny 2D top-down detective slice in a fictional 2045 Helsinki street or district, launched from the existing root Godot project (`project.godot`; the playable slice is `scenes/romppainen/street.tscn`, and the title menu is a legacy path). The #1335 ABSS baseline, the #1310 detective console and the archived RPG stay preserved as optional or historical layers. Older ABSS-first, CWN and Godot instructions below are historical context, not implementation priority.

- **The game-first issue:** [#1350](https://github.com/TomiToivio/NooPunk/issues/1350); the author's prompt is archived in [`Prompts/19_12_2026_GAME_FIRST_PLATFORM_1350.md`](Prompts/19_12_2026_GAME_FIRST_PLATFORM_1350.md).
- **One case substrate:** `src/console/`, `scripts/noopunk_case.py`, `src/rules/investigation.py` — never a second clue model, save format or runtime.
- **Preserved ABSS baseline (optional layer, not a game dependency):** `PYTHONPATH=src python -m social_sim.demo --seed 7 --steps 10` (inventory: [`docs/simulator/ABSS_BASELINE_1335.md`](docs/simulator/ABSS_BASELINE_1335.md)); kernel `src/social_sim/kernel.py`, read-only AI26 adapter `src/social_sim/ai26.py`.
- **Story / Paper / RPG boundaries:** `NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/` are Tomi-only, agent READ ONLY; `NooPunk-RPG/` is PAUSED AND UNTOUCHABLE for agents.

*This #1350 update was edited collaboratively by the human–LLM–language–internet assemblage (Tomi Toivio + LaclauGPT + Language + Internet). AI (愛) - Don't Collapse The Wave Function!*

---

# HISTORICAL START HERE: NoöPunk agent-based social simulation (#1335)

**HISTORICAL DIRECTION (2026-12-01, [#1335](https://github.com/TomiToivio/NooPunk/issues/1335); superseded for priority by #1350):** NoöPunk's active target was an **agent-based social simulation (ABSS) for LaclauGPT**. The ABSS baseline is delivered and preserved as an optional later layer.

- **Run the baseline simulation:** `PYTHONPATH=src python -m social_sim.demo --seed 7 --steps 10` (inventory: [`docs/simulator/ABSS_BASELINE_1335.md`](docs/simulator/ABSS_BASELINE_1335.md))
- **The simulator kernel:** `src/social_sim/kernel.py`; the read-only AI26 adapter: `src/social_sim/ai26.py`

- **Historical adventure fixture (deferred):** `python3 NooPunk-Simulator/Code/adventure.py`
- **Run focused checks:** `python3 -m unittest discover -s tests -p 'test_detective_adventure_1310.py' -v`
- **Story:** `NooPunk-Story/Story/`, authored only by Tomi, agent READ ONLY.
- **Simulator Paper:** `NooPunk-Simulator/Paper/`, authored only by Tomi, agent READ ONLY.
- **`NooPunk-RPG/` is PAUSED AND UNTOUCHABLE** for agents. No CWN systems are required for detective gameplay.
- The first case is a **noncanonical developer fixture**, not Tomi's published script. See [#1310](https://github.com/TomiToivio/NooPunk/issues/1310).

---

# START HERE — NoöPunk vanilla CWN/SWN baseline (issue #848)

> **CURRENT CANONICAL PATHS (#1068, 2026-11-03):** Shared Python rules: [`src/rules/`](src/rules/) (`cwn_*.py` for locked CWN). Tabletop RPG: [`RULEBOOK.md`](RULEBOOK.md) and [`rulebook/00_INDEX.md`](rulebook/00_INDEX.md), with [`rulebook/WITHOUT_NUMBER_BASELINE.md`](rulebook/WITHOUT_NUMBER_BASELINE.md) for published mechanics. Traceability: `data/rules/cwn_traceability.json`, report `docs/rules/CWN_COVERAGE_1068.md`. **All Godot-as-source-of-truth pointers below are historical and superseded.** Read [`AGENTS.md`](AGENTS.md) and [`docs/DESIGN_PRINCIPLES.md`](docs/DESIGN_PRINCIPLES.md) before changing rules.


> **LATEST ARCHITECTURE DIRECTIVE (2026-11-03):** Read [binding design principles](docs/DESIGN_PRINCIPLES.md) first. CWN is immutable; rules and mods are portable, tabletop-playable **Python libraries**, independent of Evennia, Concordia, Pygame and console. The initial milestone is a GM-less single-player UNSA campaign. Older Godot-first and engine-specific guidance below is historical where conflicting.

> **CURRENT DIRECTIVE (2026-10-30).** Issue [#848](https://github.com/TomiToivio/NooPunk/issues/848) supersedes the blank-rulebook and seven-attribute restart (#827, #835). Follow [AGENTS.md](AGENTS.md) and [the baseline decision record](docs/NOOPUNK_BASELINE_848.md). Do not resume the restart or create another Godot project.

## Canonical entry points

- **Pinned baseline SHA:** `36092a56a7637145c805129511eb2b6b688f6ca0` (audited main snapshot; not a rollback instruction).
- **Tabletop rules:** [`rulebook/00_INDEX.md`](rulebook/00_INDEX.md), with vanilla **Cities Without Number** as the primary mechanics and vanilla **Stars Without Number Revised** governing psionics. Use published STR/DEX/CON/INT/WIS/CHA, classes, character generation, checks, combat, hacking, equipment and progression. No NoöPunk-specific statistical modifications.
- **Godot:** repository-root [`project.godot`](project.godot), startup `res://scenes/romppainen/street.tscn`; the legacy title menu is `res://scenes/main.tscn`. Target **2D top-down turn-based** play, not a parallel action RPG.
- **Source-of-truth implementation:** `godot/`, with `src/godot/` compatibility modules audited before consolidation. Existing lore, scenarios, alternate prototypes and history are retained for reference, not promoted into a second rules authority.
- **Superseded:** `noopunk/game/project.godot`, `noopunk/rulebook/RULEBOOK.md` and custom seven-attribute/typed-tag systems. They remain on disk as archive/reference only.
- **Scope exception:** independently authorized `strategy_game/` is not part of this Godot consolidation.

## Run and verify

From the repository root with the project-pinned Godot version (see `project.godot`):

```sh
godot --headless --path . --import
godot --headless --path . --script res://godot/tests/run_tests.gd
godot --path .
```

These are verification commands, **not** a claim that they passed in this documentation change. A passing test suite cannot establish complete CWN/SWN coverage. Record missing procedures and their authoritative published source in the coverage matrix.

## Work on one shared baseline

Before editing, inspect issue #848, `AGENTS.md`, `docs/NOOPUNK_BASELINE_848.md`, and overlapping PRs. Preserve saves and existing gameplay. Implement and test one vanilla, book-traceable subsystem at a time in the canonical root game and tabletop documentation. Every related PR must record its baseline SHA, canonical paths, rules authority, superseded work and actually run tests. **Keep #848 open** until the migration and playable vertical slice are verified.
