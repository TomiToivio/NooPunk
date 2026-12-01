# Scenario-neutral ABSS demo (#1335)

This is the smallest reproducible demonstration of the existing `src/social_sim/` kernel.
It is deliberately boring: five synthetic actors, three social ties, the documented
`broadcast` rule, a fixed seed and a JSON event log. There is no LLM, network call, AI26
record or RPG dependency.

```bash
cd NooPunk
PYTHONPATH=src python -m social_sim.demo
PYTHONPATH=src python -m social_sim.demo --seed 11 --steps 12 --output /tmp/abss-demo.json
```

The same `--seed` and inputs produce the same `digest` and the same event stream. Different
seeds explore different trajectories. A run record contains:

- the synthetic population and social ties;
- the documented rule assumption and its time unit;
- every simulated event, with its causal rule and input tie;
- the digest;
- a boundary block stating that observed and inferred material are absent, actors are
  synthesized, and events are simulated.

## What this demonstrates

The kernel already has deterministic seeded runs, explicit event provenance, snapshot/replay
and a read-only AI26 adapter. This demo adds a small, inspectable end-to-end path from a
synthetic scenario to a reproducible event log. It is a baseline for later scenario layers,
not evidence about any real population and not a predictive model.

## Boundary

- No observed person or corpus record is instantiated.
- No inferred analytical category is treated as a behavioral rule.
- No simulated event is an empirical finding.
- RPG, detective-adventure and science-fiction interfaces remain optional later layers.
