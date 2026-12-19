# NoöPunk Simulator — ABSS baseline, preserved optional layer

The current mandate is the game-first P0 in [#1350](https://github.com/TomiToivio/NooPunk/issues/1350): a tiny graphical 2D top-down detective slice launched from the root Godot project. This directory's ABSS baseline (#1335) is delivered and preserved as an optional later layer — not the active deliverable and not a game dependency. NoöPunk is extremely experimental and optional; it is not required for the academic pipeline.

Reuse `src/social_sim/` (existing kernel, seeded events, actor and relation models, snapshots/replay and read-only AI26 adapter) rather than fork it or build another engine. Keep empirical inputs separate from model assumptions and outputs. Run the minimal demo in [SCENARIO_NEUTRAL_DEMO_1335.md](../docs/simulator/SCENARIO_NEUTRAL_DEMO_1335.md).

RPG, science fiction and the previously developed detective adventure are preserved optional layers; the game-first slice reuses the console case substrate (`src/console/`, `scripts/noopunk_case.py`, `src/rules/investigation.py`) rather than duplicating it. Existing `Code/adventure.py` and [adventure documentation](Code/ADVENTURE.md) are historical development material. See [the earlier simulator plan (#1286)](https://github.com/TomiToivio/NooPunk/issues/1286) for historical technical context; use the [current LaclauGPT paper draft](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) and [theory](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) as read-only methodological references.

**`Paper/` and `NooPunk-Story/Story/` remain Tomi-only; `NooPunk-RPG/` remains frozen.** Do not create a second engine or require any RPG runtime.
