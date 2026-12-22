# NoöPunk RPG — minimum tabletop ruleset and digital encounter (#1349)

Status: **design + a working minimum slice**; synthetic, noncanonical. This is the narrow
answer to #1349 — a rulebook plan, a playable minimum, three sample characters, one test
encounter, and a computer-playable encounter that consumes the #1348 simulation contract and
does **not** start a second ABSS engine. No canonical story text is written here.

| | |
|---|---|
| Tabletop rules | this document (§4–§6) |
| Sample characters | this document §5; `SAMPLE_CHARACTERS` in `src/social_sim/rpg_encounter.py` |
| Computer version | `src/social_sim/rpg_encounter.py` |
| Tests | `tests/test_social_sim_rpg_1349.py` (15 tests) |
| Simulation contract consumed | #1348 `discourse-and-network-1348` v1 (`src/social_sim/discourse_experiment.py`) |

## 1. What exists, and what this document decides

This is an **optional layer**. It does not touch #1350's game-first work, the #1335 ABSS core
or the protected author-only paths (`NooPunk-RPG/`, `NooPunk-Story/Story/`,
`NooPunk-Simulator/Paper/`).

## 2. Inventory of existing RPG/CWN decisions

| decision | current status | what it says | source |
|---|---|---|---|
| **#19** CWN SRD as open starting point | source policy | CWN/WWN SRDs are CC0; SWN/AWN blocked-unverified; no commercial text; each subsystem reviewed separately | `docs/CWN_CHASSIS.md` |
| **#22** skills | MODIFY (approved) | trained skills level 0–4 (+0…+4); unskilled permitted attempt −1; trained-only attempt BLOCKED; the 20-skill list; specialisations, caps, XP and Focus deferred | `docs/CWN_CHASSIS.md` |
| **#25** 2d6 checks | approved | `2d6 + attribute modifier + skill` against a difficulty ladder | `docs/CWN_CHASSIS.md` |
| **#566** ruling (2026-10-25) | **superseded** | kept 1d10 / FIT·REF·INT·SOC·CYB·PSY | superseded by the ruling below |
| **Author ruling 2026-10-26 — Without Number baseline** | **current for the tabletop layer** | `2d6 + attribute modifier + skill` against `6 / 8 / 10 / 12 / 14`; attributes `STR/DEX/CON/INT/WIS/CHA` 3–18, modifiers −2…+2; skills from the WN list; implemented in `src/rules/wn_core.py`, contract `data/rules/wn_core.json` | `docs/design/RULING_2026-10-26_WN_BASELINE.md` |
| **#111** independent 1d10 kernel | legacy | `STAT + Skill + 1d10 ≥ DV`; `data/rules/core.json` | legacy layer, not used here |
| **#389/#482** Fate 4dF crossover | separate layer | `strategy_game/` layer B | not used here |
| **#1349** (this issue, 2026-12-14) | newest direction for this slice | names `FIT / REF / INT / CHA / CYB / PSY`, human modifier range −3…+3; "newest explicit author decision" wins | this issue |

**Contradiction recorded (not papered over).** The 2026-10-26 ruling sets attributes
`STR/DEX/CON/INT/WIS/CHA` (modifiers −2…+2, per `wn_core.py`); #1349 (newer) names the NoöPunk
six `FIT/REF/INT/CHA/CYB/PSY` with −3…+3. **This minimum uses the #1349 six and the −3…+3
band**, and keeps the WN check arithmetic (`2d6 + modifier + skill` against the
6/8/10/12/14 ladder). The attribute list and the modifier band remain an open author
decision (#566); nothing in `src/rules/wn_core.py` is changed.

## 3. Rulebook plan (proposed — contents outline)

- **Phase 0 — this slice:** attributes & modifiers; skills; checks; one social procedure;
  one investigation procedure; sample characters; one playable encounter.
- **Phase 1 — later:** conditions, chase, equipment basics, advancement.
- **Deferred (not in the minimum):** combat, cyberware, hacking/cyberspace, PSI and NHI
  systems, detailed social networks, economy, levelling, large scale campaign play.

Nothing beyond Phase 0 is implemented here.

## 4. The minimum tabletop ruleset

### 4.1 Attributes and modifiers

Six attributes on 3–18: `FIT REF INT CHA CYB PSY`. A human modifier is read off one band:

| attribute | 3–4 | 5–6 | 7–8 | 9–12 | 13–14 | 15–16 | 17–18 |
|---|---|---|---|---|---|---|---|
| modifier | −3 | −2 | −1 | 0 | +1 | +2 | +3 |

### 4.2 Skills

A skill is either **trained** at a level 0–4 (+0…+4) or **untrained**.
An untrained *permitted* attempt takes **−1**; a **trained-only** skill is **BLOCKED** (no roll).
Skill list follows #22 (Administer, Connect, Drive, Exert, Fix, Medical, Science, Lead, Notice,
Perform, Program, Punch, Shoot, Sneak, Stab, Survive, Talk, Trade, Work).

### 4.3 Checks

`2d6 + attribute modifier + skill level` against a difficulty from `6 / 8 / 10 / 12 / 14`
(easy / everyday / tough / hard / extreme). A total **equal** to the difficulty succeeds.
A blocked check has no total.

### 4.4 Social encounter procedure (the *Talk* check)

Talking to a faction is one round: **CHA + Talk against tough (10)**. On success the faction's
demand joins the chain linked to the signifier; on failure nothing changes. One action per
round.

### 4.5 Investigation procedure

Finding a clue is one **INT + Notice against everyday (8)** check; on success the clue is
recorded. (Only this single check is part of the minimum.)

### 4.6 Not included

Combat, cyberware, hacking, PSI/NHI mechanics, equipment tables, advancement, long campaign
procedures — deliberately absent, see §3.

## 5. Sample characters (synthetic, noncanonical)

| character | FIT | REF | INT | CHA | CYB | PSY | trained skills |
|---|---:|---:|---:|---:|---:|---:|---|
| **detective** | 10 | 11 | 13 | 12 | 8 | 12 | Talk 2, Notice 2, Connect 1 |
| **vendor** | 9 | 10 | 11 | 14 | 7 | 11 | Talk 3, Trade 2, Notice 1 |
| **researcher** | 8 | 9 | 14 | 10 | 10 | 13 | Science 3, Notice 2, Talk 1 |

## 6. The test encounter — *The Night Shift Committee*

**Same social process as #1348, without forcing a fictional outcome.** Signifier `AI`; the
four demands `jobs`, `growth`, `rights`, `security`; the antagonistic pairs
`rights ↔ security` and `jobs ↔ growth`. The starting chain is taken from a #1348 experiment
record (`discourse-and-network-1348` v1); the player (the detective) talks to the factions to
link the missing demands.

- **State.** Starting chain from the record; e.g. seed 7, 2 steps → `growth, jobs, rights`.
- **Rounds.** Each round the player selects `talk:<demand>` (CHA + Talk vs 10) or `wait`.
  Success → that demand is in the chain. The encounter ends at four linked demands
  (`shared-meaning`) or when the script runs out (`partial` if ≥2 linked, `split` otherwise).
- **Worked example** (seed 7, detective, script `talk:jobs,talk:rights,talk:security,talk:growth`):

| round | action | 2d6 | + mod + skill | total | vs 10 | effect |
|---|---:|---:|---:|---:|---:|---|
| 1 | talk:jobs | 7 | 0 + 2 | 9 | fail | no_change |
| 2 | talk:rights | 12 | 0 + 2 | 14 | success | already_linked |
| 3 | talk:security | 11 | 0 + 2 | 13 | success | linked:security |

→ `outcome = shared-meaning`, chain `growth → jobs → rights → security`.

- **Playable at a table.** A GM resolves the same checks with real dice: the table in §4 is
  the whole procedure. Nothing about the outcome is scripted — a failed check leaves the
  demand out.
- **Why it is "tested":** the digital run is deterministic (digest) and the check arithmetic
  is compared against the tabletop reference (§7).

## 7. The computer-playable version

`src/social_sim/rpg_encounter.py` — **not** a second ABSS engine:

- `start_encounter(record, seed=7)` validates the #1348 record (`experiment`,
  `experiment_version`, `summary.demands_in_chain`) and seeds the chain from it;
- `play_turn(state, character, action)` resolves `talk:<demand>` with `resolve_check`
  (`2d6 + attribute modifier + skill level` vs difficulty) and records the check;
- `play_encounter(record, character, script, seed)` → JSON transcript with `rounds`,
  `chain`, `outcome`, `digest`; `render_log` prints the readable log;
- `save_state` / `load_state` round-trip the encounter state (JSON);
- `totals_by_roll(character, ability, skill)` is the tabletop reference: a test compares every
  2d6 face 2–12 to `resolve_check`, i.e. the tabletop↔digital agreement check;
- CLI: `python -m social_sim.rpg_encounter --record abss.json --seed 7 --script "talk:jobs,talk:rights,talk:security,talk:growth" --log`.

## 8. Tests and checklists

`tests/test_social_sim_rpg_1349.py` (15 tests) covers:

| checklist | how it is checked |
|---|---|
| mechanical consistency | modifier bands, skill levels 0–4, untrained −1, trained-only blocked, total = 2d6 + mod + skill, boundary at equality, tabletop reference table agrees |
| saves | `save_state` / `load_state` round-trip equality |
| playability | scripted encounter reaches an outcome (`shared-meaning` / `partial` / `split`); deterministic digest |
| provenance | encounter consumes only the #1348 record; does not mutate it; transcript names character/seed/starting chain |
| content licensing | original text; CWN/WWN SRD is CC0 (no copied text); skill names follow #22 |

## 9. Separation: empirical evidence, synthetic simulation, fictional storytelling

| layer | here | may be used as | may not be used as |
|---|---|---|---|
| **empirical evidence** | not used | corpus/observer evidence | — |
| **synthetic ABSS simulation** | #1348 record (`discourse-and-network-1348` v1) | a stated-assumption experiment | evidence about people |
| **fictional storytelling** | this encounter; sample characters | play, illustration | a claim about the world; canon without the author |

## 10. Licensing and provenance

- Rules text here is original. CWN/WWN SRDs are CC0 (per #19/#569); no third-party text is
  copied. The #22 skill names are from the project's own decision record.
- Characters are synthetic samples ("detective", "vendor", "researcher") — not canon names
  and not author lore.

## 11. Coordination with the Noösfääri writing track

Story setting, characters and author-approved lore belong to the Noösfääri writing issue
[*NoöPunk: Etsivä Romppainen — taustatarina ja maailmankuva RPG:tä varten*
(Noosfaari #13)](https://github.com/TomiToivio/Noosfaari/issues/13). This document does not
write or overwrite any story text; it links to it.

## 12. Open questions (author decision)

1. Final attribute list: the #1349 six (`FIT REF INT CHA CYB PSY`) vs the 2026-10-26 WN six
   (`STR DEX CON INT WIS CHA`) — #566 is open.
2. Modifier band −3…+3 (this document) vs −2…+2 (`wn_core.py`).
3. Whether any subsystem beyond Phase 0 should be drafted next.

---

AI (愛) - Don't Collapse The Wave Function! (ΨΦ愛)
