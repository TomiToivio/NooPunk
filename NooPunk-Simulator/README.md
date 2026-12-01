# NoöPunk Simulator — ABSS first

The current mandate is [#1335](https://github.com/TomiToivio/NooPunk/issues/1335): a basic, standalone agent-based social simulation informed by LaclauGPT. NoöPunk is extremely experimental and optional; it is not required for the academic pipeline.

Reuse `src/social_sim/` (existing kernel, seeded events, actor and relation models, snapshots/replay and read-only AI26 adapter) and its existing tests. Start with a scenario-neutral synthetic experiment. Keep empirical inputs separate from model assumptions and outputs. Run the minimal demo in [SCENARIO_NEUTRAL_DEMO_1335.md](../docs/simulator/SCENARIO_NEUTRAL_DEMO_1335.md).

RPG, science fiction and the previously developed detective adventure are deferred optional layers. Existing `Code/adventure.py` and [adventure documentation](Code/ADVENTURE.md) are historical development material, not the active target. See [the earlier simulator plan (#1286)](https://github.com/TomiToivio/NooPunk/issues/1286) for historical technical context; use the [current LaclauGPT paper draft](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) and [theory](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) as read-only methodological references.

**`Paper/` and `NooPunk-Story/Story/` remain Tomi-only; `NooPunk-RPG/` remains frozen.** Do not create a second engine or require any RPG runtime.
