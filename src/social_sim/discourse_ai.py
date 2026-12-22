"""The first LaclauGPT-compatible ABSS scenario: articulating ``safe AI`` (#1348).

A tiny, synthetic, deterministic discourse scenario built on the existing
``src/social_sim/kernel.py`` — no new kernel, no LLM, no network, no research
record. Four invented organisations and two individuals link *demands* to one
signifier (``safe AI``); actors that link the same demand form an equivalence
tie, actors whose demands are defined as opposed are recorded as antagonists.

**Theoretical mapping is an analytical construct, not a causal claim**

* **Laclau & Mouffe** — ``signifier`` is an empty signifier; ``demand`` is a
  particular demand linked to it; a shared demand is the smallest unit of a
  *chain of equivalence*; opposing demands are *antagonism*. The mapping says
  how the model is *read*, not that this is how politics works.
* **DeLanda / Carpentier** — the link is recorded against the material state
  as well (``link`` and ``tie`` events carry the actor and the demand), and a
  link never silently disappears.
* **"Discourse-theoretical knot" (#434 in LaclauGPT-Private)** — the same
  demands are articulated by actors who also hold infrastructure; the scenario
  tests *articulation alone* and does not model material effects.

**Modelled assumptions (stated, not hidden)**

1. Each step, one actor publishes a link between its demand and the signifier.
   The actor is drawn uniformly by the seeded generator among the six actors;
   an actor may restate a demand it has already linked (its salience).
2. A link published by an actor creates an ``equivalence`` tie to every other
   actor that had already linked the same demand, and an ``antagonism`` tie to
   every actor that had linked a demand opposed to it.
3. Ties are copied into the kernel's social edges (``relation`` is
   ``equivalence`` or ``antagonism``) and communication: the linking actor
   speaks to one seeded tie neighbour.
4. Nothing is deleted. Every record carries its provenance: actors and ties
   are ``synthesized``, events are ``simulated``.

Two rule variants exist for a simple counterfactual: ``open`` (only
``lab_oversight`` is opposed to ``market_ai``) and ``polarized`` (every
distinct demand is opposed to every other). The variant is a modelling choice
and is recorded in the run record.

Run::

    PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12
    PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12 --json out.json
    PYTHONPATH=src python -m social_sim.discourse_ai --seed 7 --steps 12 --variant polarized
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .kernel import (
    Actor,
    ActorKind,
    CommunicationEdge,
    Event,
    EventKind,
    KernelError,
    Origin,
    Simulation,
    SocialEdge,
    build,
)

__all__ = [
    "SCENARIO",
    "SCENARIO_VERSION",
    "SIGNIFIER",
    "DEMANDS",
    "VARIANTS",
    "demand_keys",
    "scenario_population",
    "run_scenario",
    "main",
]

SCENARIO = "discourse-ai-1348"
SCENARIO_VERSION = 1
SIGNIFIER = "safe AI"
VARIANTS = ("open", "polarized")

#: Every demand a synthetic actor may link to the signifier. ``label`` is the
#: actor's sentence, not a quotation from any observed speaker.
DEMANDS: tuple[tuple[str, str], ...] = (
    ("jobs", "safe AI means grid jobs"),
    ("neighbourhood_power", "safe AI means the lights stay on"),
    ("lab_oversight", "safe AI means democratic oversight of the labs"),
    ("market_ai", "safe AI means Finland's AI exports"),
)

#: Which demand each invented actor holds. Organisations first, then the two
#: individual brokers that carry a link between two camps.
_ACTOR_DEMANDS: tuple[tuple[str, str, ActorKind, str, str], ...] = (
    # id, demand, kind, affiliation, role
    ("org.union", "jobs", ActorKind.ORGANIZATION, "", "grid workers' cooperative"),
    ("org.mesh", "neighbourhood_power", ActorKind.ORGANIZATION, "", "Kallio neighbourhood mesh"),
    ("org.city", "lab_oversight", ActorKind.ORGANIZATION, "", "Helsinki city executive board"),
    ("org.lab", "market_ai", ActorKind.ORGANIZATION, "", "incumbent AI lab"),
    ("a.broker", "lab_oversight", ActorKind.INDIVIDUAL, "org.city", "union-city broker"),
    ("a.journalist", "neighbourhood_power", ActorKind.INDIVIDUAL, "org.mesh", "independent reporter"),
)

#: Initial communication ties — invented, and deliberately not a clique.
_INITIAL_TIES: tuple[tuple[str, str, str], ...] = (
    ("org.union", "org.mesh", "contact"),
    ("org.mesh", "org.city", "contact"),
    ("org.city", "org.lab", "contact"),
    ("a.journalist", "org.union", "source"),
    ("a.journalist", "org.lab", "source"),
)

#: Demands that are *defined* as opposed. In ``open`` only the oversight/export
#: pair is antagonistic; in ``polarized`` every distinct demand opposes every
#: other. This is a modelled assumption, never an empirical finding.
_OPPOSED_OPEN: tuple[tuple[str, str], ...] = (("lab_oversight", "market_ai"),)


def demand_keys() -> tuple[str, ...]:
    """The demand keys, in a stable order."""
    return tuple(key for key, _ in DEMANDS)


def _opposed(a: str, b: str, variant: str) -> bool:
    """True when demand ``a`` and demand ``b`` are defined as opposed."""
    if a == b:
        return False
    if variant == "open":
        return (a, b) in _OPPOSED_OPEN or (b, a) in _OPPOSED_OPEN
    if variant == "polarized":
        return True
    raise KernelError(f"unknown variant {variant!r}; known variants: {list(VARIANTS)}")


def _actor_demand(actor_id: str) -> str:
    for key, demand, _kind, _aff, _role in _ACTOR_DEMANDS:
        if key == actor_id:
            return demand
    raise KernelError(f"unknown actor {actor_id!r}")


def scenario_population(seed: int = 7) -> Simulation:
    """Build the synthetic population and its initial ties on the kernel."""
    simulation = build(
        [
            Actor(actor_id, kind, affiliation=affiliation, role=role)
            for actor_id, _demand, kind, affiliation, role in _ACTOR_DEMANDS
        ],
        [SocialEdge(source, target, relation) for source, target, relation in _INITIAL_TIES],
        seed=seed,
    )
    # Synthetic-by-construction: every actor and tie is invented.
    if any(item.provenance.origin is not Origin.SYNTHESIZED for item in [*simulation.actors.values(), *simulation.social]):
        raise KernelError("the discourse scenario requires synthesized actors and ties")
    return simulation


def _link_events(simulation: Simulation, step: int, actor: str, demand: str) -> list[Event]:
    """The link and the ties it creates for one act of articulation."""
    events: list[Event] = []
    events.append(Event(
        step=step, sequence=len(simulation.events), kind=EventKind.LINK_DEMANDS,
        actor=actor, target=SIGNIFIER, rule="articulate",
        inputs=(f"demand:{demand}",), payload=(("demand", demand),),
    ))
    return events


def run_scenario(*, seed: int = 7, steps: int = 12, variant: str = "open") -> dict[str, Any]:
    """Run the discourse scenario and return a JSON-safe run record."""
    if variant not in VARIANTS:
        raise KernelError(f"unknown variant {variant!r}; known variants: {list(VARIANTS)}")
    simulation = scenario_population(seed)
    links: dict[str, list[str]] = {}  # actor -> demands linked so far

    for step in range(1, steps + 1):
        rng = random.Random(f"{seed}:{step}:articulate:{variant}")
        candidates = sorted(key for key, _demand, _kind, _aff, _role in _ACTOR_DEMANDS)
        actor = candidates[rng.randrange(len(candidates))]
        demand = _actor_demand(actor)
        if demand not in links.get(actor, []):
            links.setdefault(actor, []).append(demand)

        for event in _link_events(simulation, step, actor, demand):
            simulation.events.append(event)

        # Equivalence and antagonism ties created by this link.
        for other in sorted(links):
            if other == actor:
                continue
            for other_demand in links[other]:
                if other_demand == demand:
                    pair = (actor, other, "equivalence")
                    if not any((e.source, e.target, e.relation) == pair for e in simulation.social):
                        simulation.social.append(SocialEdge(actor, other, "equivalence", since_step=step))
                        simulation.events.append(Event(
                            step=step, sequence=len(simulation.events), kind=EventKind.SUPPORT,
                            actor=actor, target=other, rule="equivalence",
                            inputs=(f"demand:{demand}",), payload=(("demand", demand),),
                        ))
                elif _opposed(demand, other_demand, variant):
                    pair = (actor, other, "antagonism")
                    if not any((e.source, e.target, e.relation) == pair for e in simulation.social):
                        simulation.social.append(SocialEdge(actor, other, "antagonism", since_step=step))
                        simulation.events.append(Event(
                            step=step, sequence=len(simulation.events), kind=EventKind.CONTEST,
                            actor=actor, target=other, rule="antagonism",
                            inputs=(f"demand:{demand}", f"demand:{other_demand}"),
                            payload=(("demand", demand), ("against", other_demand)),
                        ))

        # One communication: the linking actor speaks along a seeded tie neighbour.
        neighbours = sorted(edge.target for edge in simulation.social if edge.source == actor)
        if neighbours:
            listener = neighbours[rng.randrange(len(neighbours))]
            simulation.communication.append(CommunicationEdge(source=actor, target=listener, at_step=step))
            simulation.events.append(Event(
                step=step, sequence=len(simulation.events), kind=EventKind.COMMUNICATE,
                actor=actor, target=listener, rule="articulate",
                inputs=(f"tie:{actor}->{listener}",), payload=(("channel", "social_tie"),),
            ))
        simulation.step = step

    return _record(simulation, seed=seed, steps=steps, variant=variant)


def _record(simulation: Simulation, *, seed: int, steps: int, variant: str) -> dict[str, Any]:
    links: dict[str, list[str]] = {}
    salience: dict[str, int] = {key: 0 for key, _label in DEMANDS}
    for event in simulation.events:
        if event.kind is EventKind.LINK_DEMANDS:
            demand = dict(event.payload)["demand"]
            if demand not in links.get(event.actor, []):
                links.setdefault(event.actor, []).append(demand)
            salience[demand] = salience.get(demand, 0) + 1
    equivalence = sorted((e.source, e.target) for e in simulation.social if e.relation == "equivalence")
    antagonism = sorted((e.source, e.target) for e in simulation.social if e.relation == "antagonism")
    return {
        "scenario": SCENARIO,
        "scenario_version": SCENARIO_VERSION,
        "seed": seed,
        "steps": steps,
        "variant": variant,
        "signifier": SIGNIFIER,
        "assumptions": {
            "articulate": (
                "one actor per step links its demand to the signifier, chosen uniformly "
                "among the six actors; a repeated link restates (salience) and adds no tie"
            ),
            "equivalence": "actors that linked the same demand get an equivalence tie",
            "antagonism": "actors that linked demands defined as opposed get an antagonism tie",
            "variant": variant,
            "time": "one integer step; no duration or wall-clock claim",
            "population": "synthetic actors and ties; no observed person or corpus record",
        },
        "population": [simulation.actors[key].to_dict() for key in sorted(simulation.actors)],
        "actor_demands": {key: demand for key, demand, _kind, _aff, _role in _ACTOR_DEMANDS},
        "demands": [{"key": key, "label": label} for key, label in DEMANDS],
        "links": {actor: sorted(items) for actor, items in sorted(links.items())},
        "salience": salience,
        "equivalence_ties": [list(pair) for pair in equivalence],
        "antagonism_ties": [list(pair) for pair in antagonism],
        "social_ties": [edge.to_dict() for edge in simulation.social],
        "events": [event.to_dict() for event in simulation.events],
        "digest": simulation.digest(),
        "boundary": {
            "observed": "not used",
            "inferred": "not used",
            "synthesized": "actors, demands and ties",
            "simulated": "links, equivalence and antagonism ties",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--steps", type=int, default=12)
    parser.add_argument("--variant", choices=VARIANTS, default="open")
    parser.add_argument("--output", type=Path, help="write the run record to this JSON file")
    args = parser.parse_args(argv)

    record = run_scenario(seed=args.seed, steps=args.steps, variant=args.variant)
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(f"wrote {args.output} ({len(record['events'])} events, digest {record['digest']})")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
