# The first LaclauGPT-compatible ABSS scenario (#1348)

*Status:* implemented on `main`. Scenario module: `src/social_sim/discourse_ai.py`.
Tests: `tests/test_issue_1348_discourse_abss.py` (10 tests).
This is a **synthetic, seeded demonstration** — it explores the consequences of
stated rules and is not evidence about any real discourse, city or lab.

## What it is

One signifier (`safe AI`), four demands, six invented actors. Each step an actor
links its demand to the signifier; actors that link the same demand get an
*equivalence* tie, actors whose demands are defined as opposed get an
*antagonism* tie. The scenario is built on the existing `src/social_sim/kernel.py`
— same `Actor` / `SocialEdge` / `Event` / `Simulation` model, same provenance
labels, same seeded digest. No second kernel.

```bash
PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12
PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12 --json run.json
PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12 --variant polarized
```

## The scenario

| Actor | Kind | Demand linked to `safe AI` |
|---|---|---|
| `org.union` | organization | `jobs` — "safe AI means grid jobs" |
| `org.mesh` | organization | `neighbourhood_power` — "safe AI means the lights stay on" |
| `org.city` | organization | `lab_oversight` — "safe AI means democratic oversight of the labs" |
| `org.lab` | organization | `market_ai` — "safe AI means Finland's AI exports" |
| `a.broker` | individual (org.city) | `lab_oversight` |
| `a.journalist` | individual (org.mesh) | `neighbourhood_power` |

Initial ties: a contact chain union–mesh–city–lab plus two reporting ties
(journalist–union, journalist–lab). Every actor, tie and demand is invented.

## Modelled assumptions (stated, not hidden)

1. **`articulate`** — one actor per step links its demand to the signifier. The
   actor is drawn uniformly by the seeded generator among the six actors. An
   actor may restate a demand; a restatement adds salience and no new tie.
2. **`equivalence`** — a link creates an equivalence tie to every actor that
   had already linked the same demand.
3. **`antagonism`** — a link creates an antagonism tie to every actor that had
   linked a demand *defined as opposed* to it. In the default **`open`**
   variant only `lab_oversight` ⟷ `market_ai` is opposed; the **`polarized`**
   variant makes every distinct demand opposed to every other. This is a
   modelling choice, not a finding.
4. **`articulate` (communication)** — the linking actor also speaks to one
   seeded tie neighbour, recorded as a `communicate` event.
5. Nothing is deleted. A blocked or repeated act is recorded, not silently
   dropped.

## Discourse-theoretical mapping — construct vs. assumption

| Laclau & Mouffe construct | Model element | Status |
|---|---|---|
| empty signifier | `SIGNIFIER = "safe AI"` | analytical construct (the name is a label) |
| particular demand | `DEMANDS` | analytical construct |
| articulation (linking a demand to the signifier) | `link_demands` event | **modelled assumption** (`articulate`) |
| chain of equivalence | `equivalence` tie / `support` event | **modelled assumption** (`equivalence`) |
| antagonism | `antagonism` tie / `contest` event | **modelled assumption** (`antagonism`, variant-dependent) |
| salience of a demand | `salience` count | descriptive count of simulated links |

The mapping says how the model is read. It does **not** assert that linking a
demand to a signifier causes an alliance, or that any pair of demands is in
fact opposed. Laclau/Mouffe concepts are analytical constructs here, not
causal mechanics.

## Provenance and boundary

Every record carries a provenance label. In this scenario:

- **observed** — not used;
- **inferred** — not used;
- **synthesized** — actors, demands, ties;
- **simulated** — links, equivalence/antagonism ties, communication.

The run record states this in its `boundary` block. The test suite asserts that
no record claims `observed` or `inferred` material, and that every event cites
a rule in the registry (`articulate`, `equivalence`, `antagonism`) with origin
`simulated`.

## Validation protocol

- **Deterministic replay** — same `(seed, steps, variant)` gives the same event
  stream and digest; a different seed gives a different digest
  (`test_same_seed_reproduces_the_identical_stream_and_digest`,
  `test_a_different_seed_explores_a_different_run`).
- **Schema and provenance checks** — every event names its rule and is
  `simulated`; equivalence ties only join equal demands; antagonism ties only
  join opposed demands (`test_equivalence_and_antagonism_ties_follow_the_demand_map`).
- **Counterfactual variant** — `open` vs `polarized` differs in digest and
  antagonism count (`test_the_polarized_variant_is_a_real_counterfactual`).
- **Refusals** — an unknown variant raises `KernelError`, never silently
  defaults (`test_unknown_variant_is_refused`).
- **CLI** — `main()` writes a JSON record whose digest equals the library run
  (`test_cli_writes_a_json_record`).

Run: `/usr/bin/python3 -m pytest tests/test_issue_1348_discourse_abss.py -q`.

### Limitations and failure cases

- Six actors, one demand per actor: too small to be a social model; it is a
  deliberately inspectable demonstration.
- No material infrastructure, no media, no LLMs, no temporal dynamics beyond
  the step counter. Articulation is reduced to a link event.
- A chosen actor's demand can repeat; the actor draw is uniform, which is an
  assumption about attention, not a finding.
- Because the draw is seeded per `(seed, step, variant)`, different seeds can
  produce very different salience — that is the point of reporting sensitivity
  rather than one run.

## Optional, read-only interface to LaclauGPT

This scenario does **not** depend on LaclauGPT and LaclauGPT does not depend on
it. Where authorized aggregate material is wanted, the existing
`src/social_sim/ai26.py` adapter is the single door: it validates a canonical
LaclauGPT record and projects only explicitly stated relations (no
co-occurrence inference), labels `observed` vs `inferred` material, and
refuses rather than coerces. No EP24 records, no identifiers, no prompts, no
credentials, no cross-repo permission inheritance. Core LaclauGPT's
Collection → Analysis → Visualization pipeline is untouched.

## Scientific coordination note

- This is the bounded first scenario required by #1348; the scenario-neutral
  baseline stays unchanged (#1335).
- The optional RPG layer (#1349) consumes the same demand / actor / tie
  vocabulary; it does not add a second simulation engine.
- The companion game experiment is #1358 (a deterministic strategy game on a
  related vocabulary, not this scenario).

AI (愛) - Don't Collapse The Wave Function!
