# First LaclauGPT-compatible ABSS experiment (#1348) — discourse and social-network dynamics

A small **synthetic** scenario over the existing scenario-neutral ABSS kernel (`src/social_sim/`,
#1286/#1335). It is a bounded demonstration, not a finding: no AI26 record, no EP24 record, no
LLM, no network service and no private data are read. Every actor and tie is `synthesized`;
every event is `simulated` — the kernel's four origin classes stay apart.

| | |
|---|---|
| Code | `src/social_sim/discourse_experiment.py`, `src/social_sim/laclau_interface.py` |
| Tests | `tests/test_social_sim_discourse_1348.py` (16 tests) |
| Example aggregate | `data/social_sim/laclau_public_aggregate_synthetic.json` |
| Cross-cutting | no change to the LaclauGPT Collection → Analysis → Visualization pipeline |

## Run it

```bash
python -m social_sim.discourse_experiment --seed 7 --steps 12 --log        # readable event log
python -m social_sim.discourse_experiment --seed 7 --steps 12 --output run.json
python -m social_sim.discourse_experiment --counterfactual                # all parameter variants
python -m social_sim.discourse_experiment --seed 7 --steps 12 \
    --aggregate data/social_sim/laclau_public_aggregate_synthetic.json
```

## The scenario

- **Signifier**: `AI` — one contested signifier.
- **Demands**: `jobs`, `growth`, `rights`, `security` (synthetic analytic categories).
- **Actors** (8, invented): four organizations — `org.labour` (jobs), `org.chamber` (growth),
  `org.rights` (rights), `org.civic` (security) — and four affiliated individuals
  (`a.driver`, `a.founder`, `a.advocate`, `a.inspector`) each carrying its organization's demand.
- **Antagonistic pairs** (a stated modelling choice): `rights ↔ security`, `jobs ↔ growth`.

## The rules (each event names the rule that produced it)

1. **`articulate`** — per step, each not-yet-linked actor links its demand to the signifier with
   probability `p_articulate` → `LINK_DEMANDS` event with `payload = {signifier, demand}`.
2. **`equivalence`** — actors whose demand is in the chain form an equivalence group; each new
   pair gets one `equivalence` SocialEdge and one `SUPPORT` event.
3. **`contest`** — when both demands of an antagonistic pair are in the chain: one `contest`
   event and one `opposition` SocialEdge (only when `antagonism` is on).

Antagonism is a switch; nothing else about a variant differs:

| variant | `p_articulate` | `antagonism` | seed-7 result (12 steps) |
|---|---|---:|---|
| `baseline` | 0.2 | on | `growth → jobs → rights → security`; 8 link, 4 support, 2 contest |
| `slow` | 0.1 | on | same chain order, fewer articulations per step |
| `no_antagonism` | 0.2 | off | same chain, 0 contest, 0 opposition ties |

`--counterfactual` prints the variants side by side with digests. The parameters are knobs on
a stated assumption, not estimates of a real discourse.

## The event record

Every record is JSON: `experiment`, `experiment_version`, `seed`, `steps`, `variant`,
`parameters`, `assumptions`, `population`, `social_ties`, `events`, `summary`, `digest`,
`boundary` (plus `aggregate_contract` when an aggregate is supplied). Each event uses the
kernel `Event` fields (`event_id`, `step`, `sequence`, `kind`, `actor`, `target`, `rule`,
`inputs`, `payload`, `provenance.origin = simulated`).

`summary` gives tables a reader can re-check against the event log: `demands_in_chain`,
`chain_by_step` (the chain after each step — the **timeline**), `event_counts`,
`equivalence_ties`, `opposition_ties`. `social_ties` is the **graph** (equivalence/opposition
edges). `digest` is the SHA-256 of the event list.

## Discourse-theoretical mapping — empirical concept vs modelled assumption

The Laclau/Mouffe vocabulary is an *analyst's reading*. What the simulation does is a stated
causal rule. These are kept separate (and are **not** empirical evidence):

| Concept | What a LaclauGPT study does with it (empirical) | What the simulation does (modelled assumption) | Not claimed |
|---|---|---|---|
| **Articulation** | codes claims that link a demand to a signifier | an actor links its demand to the signifier with probability `p_articulate` — the knob, not a measured rate | that this probability exists or is measurable |
| **Equivalence / chain** | shows which demands are linked together | a demand enters the chain; its actors get an `equivalence` tie | that shared demand means a shared political identity |
| **Antagonism / frontier** | reads who or what is placed outside the chain | a hard-coded list of antagonistic demand pairs fires a `contest` event | that these demands are essentially opposed |
| **Signifier / nodal point** | a signifier whose meaning is contested in the corpus | a fixed label `AI` that actors attach their demands to | that the meaning is exhausted by these demands |
| **Alliance / tie change** | relates actors through claims | SocialEdges `equivalence` / `opposition` are added, never removed | that ties measure communication or friendship |

The four `Origin` classes make the boundary explicit: `observed` and `inferred` are "not used"
(`record["boundary"]`); `synthesized` = actors/demands/lists; `simulated` = events and ties.

## Validation protocol

1. **Determinism** — the same `(seed, steps, variant)` gives the same `digest` and the same
   event list (tested); a different seed gives a different digest (tested).
2. **Schema and provenance** — every event carries a rule in `{articulate, equivalence,
   contest}`, a kind in `{link_demands, support, contest}`, sequential `sequence`, unique
   `event_id`, and `provenance.origin == simulated` (tested).
3. **Bounded state** — the chain only grows, and equals the list of articulated demands; the
   equivalence/opposition tie counts match the SocialEdges (tested).
4. **Sensitivity / alternative rule** — `no_antagonism` removes every contest event and
   opposition tie while leaving the chain intact; `slow` changes the digest (tested). The
   comparison is a counterfactual on the *assumption*, not an estimate.
5. **Failure cases** — an unknown variant raises; a malformed aggregate is refused (below).

## Limitations and counterexamples

- Small synthetic population (8 actors, 4 demands); one signifier; no time or duration.
- The language is *about* discourse, not a discourse model learned from text.
- Two actors can share a demand without trusting each other; the `equivalence` tie is a
  bookkeeping device, not a claim about their relation.
- A real front would be *measured* (codes with reliability); here the pairs are stipulated.
- Simulation outcomes cannot be used as empirical evidence (#1348, #1335 guardrail).

## Optional read-only interface to LaclauGPT (`laclau-public-aggregate` v1)

A narrow, versioned contract for an exported **authorized, public-safe** LaclauGPT aggregate.
It is read-only, local, and does not know any LaclauGPT path or database
(`src/social_sim/laclau_interface.py`):

- required: `contract: "laclau-public-aggregate"`, `contract_version: 1`,
  `permission.public_safe: true`, `scope`, `signifier {id,label}`, `actors [{id,label,kind}]`,
  `demands [{id,label}]`, `links [{actor,signifier,demand,count}]`;
- **refused** (`InterfaceError`): a forbidden field anywhere (`records`, `text`, `transcript`,
  `prompt`, `credentials`, `private`, `ep24`, `ai26`, …), `public_safe != true`, an unknown
  actor/demand/signifier reference, a duplicate id, a wrong version;
- the example fixture is synthetic and explicitly marked as *not* a LaclauGPT export;
- passing it to the experiment only records `aggregate_contract` (contract, version, scope,
  sha256) — it does not change the synthetic run (tested).

There is no cross-repository permission inheritance and no EP24 identifier, prompt, text or
credential in the contract.

## Reproducibility

- Python 3; no third-party dependency; no network.
- `python -m social_sim.discourse_experiment --seed 7 --steps 12 --output run.json` reproduces
  `digest` deterministically; `--counterfactual` produces the variant table.
- Tests: `PYTHONPATH=src pytest tests/test_social_sim_discourse_1348.py -q` (16 tests).

## Coordination

- Consumer: the NoöPunk RPG tabletop + digital track **#1349** consumes this experiment's
  contract (its tabletop encounter mirrors the same social process; see the #1349 track).
- LaclauGPT keeps its default pipeline unchanged (Collection → Analysis → Visualization);
  this experiment is optional and reads nothing from it.
- Related: #1335 (scenario-neutral core), #1286 (kernel boundary), #1350 (game-first P0).

---

AI (愛) - Don't Collapse The Wave Function! (ΨΦ愛)
