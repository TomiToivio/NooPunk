# The Discourse-Theoretical Knot as a cyberpunk strategy game (#1358)

*Who owns the night shift?* — Helsinki, 2045. A blackout is coming. The player is the
**Grid Workers' Cooperative**; two rival AI labs, the cooperative and a neighbourhood mesh
network all demand "safe AI". Over six turns the player links demands to that signifier and
moves infrastructure. At dawn: a city vote, a grid report and a readable recap.

This is a **small Christmas side experiment** (#1358). It is independent of the detective
game (#1350 stays first) and of the wider integration (#1355). It reuses the shared event
format below and the `src/social_sim/` package where useful — it is not a second kernel.

**All actors, resources and events are synthetic.** The game explores the consequences of
the rules stated here; it is not evidence about any real city, lab or election.

## Run it

```bash
PYTHONPATH=src python -m social_sim.knot_game                       # interactive (six turns)
PYTHONPATH=src python -m social_sim.knot_game --seed 7 \
  --script "jobs+bargain_substation,neighbourhood_power+reroute_compute,lab_oversight+reroute_compute,neighbourhood_power+reroute_compute,neighbourhood_power+reroute_compute,lab_oversight+reroute_compute"
PYTHONPATH=src python -m social_sim.knot_game --seed 7 --script "..." --json knot-run.json
PYTHONPATH=src python -m social_sim.knot_game --seed 7 --script "..." --no-veto   # counterfactual
PYTHONPATH=src python -m social_sim.knot_game --seed 7 --script "..." \
  --replay-turn 3 --replay-public lab_oversight --replay-infra deal_with_lab      # replay one turn
```

A turn is written `demand+infra`; six comma-separated turns make a complete script.
Tests: `tests/test_issue_1358_knot_game.py`.

## The board

| Actor | What it is | What it wants |
|---|---|---|
| `coop` | the Grid Workers' Cooperative — the player | hold the coalition and the grid |
| `mesh` | the Kallio neighbourhood mesh network | "safe AI" means the lights stay on (`neighbourhood_power`) |
| `city` | the city vote (Helsinki, 2045) | "safe AI" means democratic lab oversight (`lab_oversight`) |
| `lab_north` | the incumbent AI lab — owns the cluster and the north substation at the start | keep control of the cluster |
| `lab_south` | the rival AI lab | not simulated as a mover (a deal target only) |
| `dispatcher` | the automated load dispatcher | **its own rule**: on a surge it sheds residential load to protect the hospital |

State: `safety_chain` (demands linked to "safe AI"), `salience`, `trust` (mesh, city),
`allies`, `substations` (south=coop, north=lab_north, east=**locked**), `cluster_control`
(lab_north at the start), `power` (residential, hospital), `outages`, `deals`, `coop_veto`.

## The rules (our experimental interpretation)

**One public move per turn — link a demand to "safe AI"** (Laclau: articulation):

| demand | trust given | reading |
|---|---|---|
| `jobs` | mesh +20, city +5 | "safe AI means grid jobs" |
| `neighbourhood_power` | mesh +20, city +15 | "safe AI means the lights stay on" |
| `lab_oversight` | city +30, mesh +5 | "safe AI means democratic lab oversight" |

A new demand is the full trust block; linking an existing demand only adds `salience`
(it restates the chain and buys no new trust). An ally joins at trust ≥ 50 and walks out
below 25. `mesh`'s signature demand is `neighbourhood_power`, `city`'s is `lab_oversight`.

**One infrastructure move per turn:**

| move | fires when | rule |
|---|---|---|
| `bargain_substation` | an ally (mesh or city) exists | `capacity.ally_opens_substation`: the locked east substation becomes the cooperative's |
| `reroute_compute` | the cooperative holds the east substation **and** an ally exists | `deterritorialisation.reroute`: `cluster_control := coop` |
| `deal_with_lab` | always | `deal.cut_with_lab`; if `lab_oversight` is in the chain the city calls it a betrayal (−30 trust, may walk out) |

A move that cannot fire is **blocked** — recorded with `before == after` and a rule name
(`capacity.requires_access`, `capacity.requires_ally`, `capacity.already_owned`, …), never
silently skipped.

**The automated dispatcher (its own rule).** On turns 3 and 5 it sheds 30 units of
residential load to protect the hospital (`dispatcher.protect_hospital`). The player sees
who lost power. Then the **blackout test**: an ally whose signature demand is not in the
` safety_chain` blames the coalition (−30 trust, and may walk out) — a blackout can split
yesterday's alliance over what "safety" means.

**The lab transfer request (the veto rule).** At the end of a turn, if the east substation
is still locked and `lab_north` still controls the cluster, the lab asks for the east
feeder: `transfer_request`. With `coop_veto=True` (the default) the cooperative's operator
**vetoes** the transfer (`veto.operator`, blocked event). With `--no-veto` the transfer
executes (`transfer.executes`: east → `lab_north`), which permanently blocks the bargain
and the reroute.

**The vote, after turn 6.** Votes: coop 30, mesh 25, city 30 (the labs' bloc is the rest).
The cooperative wins the mandate with a majority (> 50) of its coalition. The `grid_report`
then says who won the mandate, **who actually controls the cluster** (`cluster_control`),
whose lights stayed on (`outages`, `residential_power`, `hospital_power`) and whether the
coalition won the vote without the machinery to enact it
(`mandate_without_machines`).

## Theoretical mapping (recorded from the rules, never from the real world)

| Lens | Rule in the game | What the event log records |
|---|---|---|
| Laclau — articulation, equivalence, antagonism | `articulation.link_demand`; coalition join/walkout; `coalition.blackout_test` | each demand, who is in the coalition, and exclusions before/after the vote |
| DeLanda — assemblages and capacities | `reroute_compute` needs access (substation) **and** an ally; blocked actions | which dependencies enabled or blocked the transfer (`before`/`after`) |
| Deleuze & Guattari — deterritorialisation / reterritorialisation | `deterritorialisation.reroute`; `deal.cut_with_lab` | the broken tie (lab cluster) and the newly stabilised one (cooperative grid / lab deal) |
| Carpentier — the discursive-material knot | the `safety_chain` is tested against `power` and `substations` each turn | the same turn where meaning and material state changed each other |

These are **experimental interpretations**, not causal claims about any real polity.

## The shared event format (#409 / #1348)

Every event is one JSON object; the fields are exactly what issue #409 asks for:

```json
{
  "seq": 3,
  "event_id": "knot-6f0c…",
  "seed": 7,
  "rules_version": "knot-game-v1",
  "turn": 1,
  "actor": "coop",
  "action": "reroute_compute",
  "demand": "",
  "resource": "cluster",
  "before": {"cluster_control": "lab_north"},
  "after": {"cluster_control": "lab_north"},
  "rule": "capacity.requires_access",
  "detail": "blocked: the cooperative has no access right to the east feeder"
}
```

`action` names the move; `demand` the demand linked (public moves only); `resource` the
affected field (e.g. `cluster`, `substation.east`, `power.residential`, `safety_chain`,
`coalition`); `before`/`after` the state that actually changed; `rule` the rule that
fired; `detail` the human-readable sentence. `event_id` is a hash of the event's own
content; `event_digest` hashes the whole stream.

A run record (`run_game`) holds: `game`, `rules_version`, `seed`, `coop_veto`, `script`,
`turns` (snapshot **before** each turn), `events`, `final_state`, `report`, `recap`,
`event_digest`.

## Reproducibility and replay

* **Deterministic:** the same `(seed, rules_version, script, coop_veto)` produces the same
  event stream and digest. There is no RNG in the rules; the seed is carried in every event.
* **Replay one turn:** `replay_from(record, turn, public, infra)` starts from the snapshot
  before `turn`, plays the alternative move there and continues the original script.
* **Counterfactual:** the same seed and script with `coop_veto=False`.

## Two strategies in the same starting city

| | broad coalition | jobs-only line |
|---|---|---|
| script | `BROAD` (all three demands, bargain, reroute) | `JOBS_ONLY` (jobs every turn) |
| coalition at the vote | coop + mesh + city | coop only (mesh walks out in the turn-3 blackout) |
| vote | **coop 85–15** | **lab_north 70–30** |
| cluster control | coop | coop (rerouted before the split) |
| lights | residential shed on turns 3 and 5 | same |

The veto counterfactual on one script (`VETO_SCRIPT`): with veto, the east substation is
bargained and the cluster rerouted → `cluster_control = coop`; without veto the transfer on
turn 1 gives the east feeder to the lab → the reroute is blocked forever →
`cluster_control = lab_north` and the report says *"the cooperative won the vote — and the
machines refused to switch over."* First divergent turn: **1**.

## Limits

* Synthetic actors and resources; one scenario, one experimental rule set.
* The `dispatcher` rule (sheds residential load to protect the hospital) is a stated
  assumption, not a model of real grid operations.
* The `coop_veto` rule is a modelling parameter; the counterfactual shows how the
  assumption changes outcomes, not what vetoes do in real grids.
* The theoretical mapping is interpretive: Laclau, DeLanda, Deleuze & Guattari and
  Carpentier are used as heuristic lenses, not as validated causal mechanisms.
* No LLM, network call, real dataset or LaclauGPT record is read by the game.

## Links

* Companion modelling example (optional Stage 3): LaclauGPT issue #409.
* Shared event format and the sibling simulation: NoöPunk #1348.
* Wider integration: #1355. The detective game #1350 stays first.

---

*Edited collaboratively by the human–LLM–language–internet assemblage
(Tomi Toivio + LaclauGPT + Language + Internet).*
AI (愛) - Don't Collapse The Wave Function! (ΨΦ愛)
