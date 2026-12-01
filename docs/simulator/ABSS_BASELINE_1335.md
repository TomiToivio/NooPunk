# ABSS baseline and inventory (#1335)

NoöPunk's active development target is an **agent-based social simulation for LaclauGPT**. This page
inventories what exists, states what the baseline demonstration is, and lists what is deliberately not
built yet.

## Inventory of `src/social_sim/`

| File | Lines | What it is |
|---|---|---|
| `kernel.py` | 460 | The standalone simulator kernel: synthetic actors, typed social ties, seeded per-step rule execution, events that cite the rule and inputs, `snapshot()`/`from_snapshot()` for resuming, `digest()` for reproducibility. Imports nothing from NoöPunk's RPG or engine. |
| `ai26.py` | 733 | The read-only AI26 adapter: validates a canonical LaclauGPT record, projects coded discourse objects into the simulator, labels evidence `observed` and analytical categories `inferred`, and **refuses** rather than coercing (dangling evidence, unsupported schema, rejected review). |
| `graphs.py` | 479 | Graph projections over a simulation: who is tied to whom, over which relation and at which step. |
| `demo.py` | — | Canonical minimal fixture, run and JSON event report (#1338). |
| `baseline.py` | — | Optional configurable synthetic population and compatibility CLI (#1337); delegates run/report generation to the demo. |
| `__init__.py` | 11 | Package surface. |

Tests covering them today — **95 passing** before this increment:

| Test file | Lines | Covers |
|---|---|---|
| `tests/test_social_sim_kernel_1286.py` | 231 | the kernel's refusals, provenance, determinism, snapshot resume |
| `tests/test_social_sim_ai26_1286.py` | 473 | the adapter's validation and its anti-laundering rules |
| `tests/test_simulator_graphs_1309.py` | 259 | graph projections |
| `tests/test_issue40_simulation_core.py` | 459 | the earlier simulation core |
| `tests/test_ai26_research_simulation.py` | 127 | the research-facing AI26 run |
| `tests/test_issue_1335_abss_baseline.py` | 150 | **this increment** (11 tests) |

Docs: `docs/simulator/BOUNDARY_AND_CONTRACTS_1286.md` (the four kinds of material), `SIMULATOR_KERNEL_1286.md`,
`AI26_ADAPTER_1286.md`, `REUSE_LEDGER_1308.md`.

## The baseline demonstration

```bash
PYTHONPATH=src python -m social_sim.baseline --seed 7 --steps 10          # readable summary
PYTHONPATH=src python -m social_sim.baseline --seed 7 --steps 10 --json   # full report
```

```
ABSS baseline — seed 7, 10 steps, rule 'broadcast'
  population : 14 actors, 18 social ties
  events     : 10 (first speaker: a01)
  digest     : 7ddc0c8575922749…
  every actor, tie and event is synthesized or simulated; nothing here is an observation
```

What it contains: two synthetic organisations and twelve individuals affiliated to them, a ring of
colleague ties plus chords, and the kernel's own `broadcast` rule — an actor speaks to a neighbour over a
tie. The population shape and the tie structure are stated in code, not drawn from a random seed, so the
only stochastic element is which tie the rule picks at each step.

Four properties are asserted in `tests/test_issue_1335_abss_baseline.py`:

- **reproducible**: same seed and step count → same digest; a different seed → a different run;
- **resumable**: a snapshot at step 3 plus five more steps equals one eight-step run;
- **scenario-neutral**: the module imports no AI26 adapter, no RPG, no research data (asserted by parsing
  its imports, not by inspection);
- **honest**: every actor and tie is `synthesized`, every event is `simulated`, and the human summary ends
  by saying that nothing here is an observation.

## What is deliberately not built

| Not built | Why |
|---|---|
| Scenario content (AI26, speculative futures) | #1335 retires the scenario as the active target; the baseline exists to be extended, not replaced |
| RPG and player interfaces | optional layers, never prerequisites for the base simulation |
| Any LLM in the agent loop | the kernel calls no provider; agent-level LLM is a separate decision |
| Causal or predictive claims | the kernel explores the consequences of stated assumptions; empirical discourse codes are not causal rules |
| Writing back into LaclauGPT analysis | the adapter is read-only by construction |

## Where this leaves the issue

Acceptance criterion 3 (inventory + minimal reproducible scenario-neutral demonstration) is met by this
increment. Criteria 1 and 2 concern the READMEs and the website; 4 concerns preserving prior material,
which this change does not touch — the scenario archive, the RPG and the manuscript directories are
untouched.

## Reconciliation after #1337 and #1338

Both PRs merged. Keep `demo.py` as the canonical minimal demonstration and shared execution/report path; `baseline.py` supplies only a larger configurable fixture and its existing summary interface. Do not develop a second engine or report implementation. See [minimal demo](SCENARIO_NEUTRAL_DEMO_1335.md).
