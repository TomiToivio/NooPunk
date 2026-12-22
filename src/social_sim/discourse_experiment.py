"""First LaclauGPT-compatible ABSS experiment (#1348): discourse and social-network dynamics.

A small synthetic scenario over the *existing* scenario-neutral kernel (``social_sim.kernel``):

* a contested signifier (``"AI"``) and four demands (``jobs``, ``growth``, ``rights``, ``security``);
* eight invented actors — four organizations and four affiliated individuals — each with one
  primary demand;
* a synthetic population, synthetic ties, seeded steps and a readable event stream.

The model is a **specification of assumptions, not a finding**. Laclau and Mouffe's terms
(articulation, equivalence, antagonism) are the analyst's vocabulary; what the code does is
stated in ``ASSUMPTIONS`` and the parameter table, and every event names the rule that
produced it. No AI26 record, no EP24 record, no LLM, no network service and no private data
are read. The four origin classes of the kernel are kept apart: all actors and ties here are
``synthesized``; every event is ``simulated``.

Run::

    python -m social_sim.discourse_experiment --seed 7 --steps 12
    python -m social_sim.discourse_experiment --seed 7 --steps 12 --variant no_antagonism
    python -m social_sim.discourse_experiment --seed 7 --steps 12 --output run.json
    python -m social_sim.discourse_experiment --counterfactual      # all variants, side by side
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
from pathlib import Path
from typing import Any, Mapping

from .kernel import (
    Actor,
    ActorKind,
    Event,
    EventKind,
    KernelError,
    Origin,
    Provenance,
    Simulation,
    SocialEdge,
    build,
)

__all__ = [
    "EXPERIMENT",
    "EXPERIMENT_VERSION",
    "SIGNIFIER",
    "DEMANDS",
    "ANTAGONISMS",
    "ASSUMPTIONS",
    "VARIANTS",
    "VARIANTS",
    "default_population",
    "run_experiment",
    "render_log",
    "summarize",
    "main",
]

EXPERIMENT = "discourse-and-network-1348"
EXPERIMENT_VERSION = 1

SIGNIFIER = "AI"

#: Demand labels are analytic categories (synthetic): no corpus code is claimed here.
DEMANDS: tuple[str, ...] = ("jobs", "growth", "rights", "security")

#: Antagonistic pairs — a stated modelling choice, not a claim that these demands are
#: essentially opposed in any real discourse.
ANTAGONISMS: tuple[tuple[str, str], ...] = (("rights", "security"), ("jobs", "growth"))

#: actor id -> (label, kind, affiliation, demand, resources)
_POPULATION: tuple[tuple[str, str, ActorKind, str, str, float], ...] = (
    ("org.labour", "Tram Workers' Union", ActorKind.ORGANIZATION, "", "jobs", 5.0),
    ("org.chamber", "Harbour Chamber", ActorKind.ORGANIZATION, "", "growth", 6.0),
    ("org.rights", "Digital Rights Collective", ActorKind.ORGANIZATION, "", "rights", 4.0),
    ("org.civic", "Civic Safety Office", ActorKind.ORGANIZATION, "", "security", 5.0),
    ("a.driver", "night tram driver", ActorKind.INDIVIDUAL, "org.labour", "jobs", 1.0),
    ("a.founder", "startup founder", ActorKind.INDIVIDUAL, "org.chamber", "growth", 1.5),
    ("a.advocate", "rights advocate", ActorKind.INDIVIDUAL, "org.rights", "rights", 1.0),
    ("a.inspector", "safety inspector", ActorKind.INDIVIDUAL, "org.civic", "security", 1.0),
)

DEMAND_OF: dict[str, str] = {row[0]: row[4] for row in _POPULATION}

#: One place for every modelling assumption. `parameters` names the knob; the text says what
#: it is taken to mean and what it does not mean.
ASSUMPTIONS: dict[str, str] = {
    "signifier": "one contested signifier; actors can link a demand to it but cannot change it",
    "demands": "each actor has exactly one primary demand; the demand list is fixed",
    "articulation": "a not-yet-linked actor links its demand to the signifier with probability p_articulate per step",
    "equivalence": "actors whose demand is in the chain are recorded as an equivalence group; each new group pair gets one 'equivalence' tie",
    "antagonism": "when both demands of a listed antagonistic pair are in the chain, one 'contest' event and one 'opposition' tie are recorded",
    "ties": "no existing tie is removed; the network changes only by adding equivalence/opposition ties",
    "time": "one integer step; no duration or wall-clock claim",
    "population": "eight synthetic actors; no observed person, party or corpus record",
}

#: Counterfactual parameter variants (sensitivity / alternative-rule analysis, #1348 item 5).
VARIANTS: dict[str, dict[str, Any]] = {
    "baseline": {"p_articulate": 0.2, "antagonism": True},
    "slow": {"p_articulate": 0.1, "antagonism": True},
    "no_antagonism": {"p_articulate": 0.2, "antagonism": False},
}


def default_population(seed: int = 7) -> Simulation:
    """Build the synthetic population and (initially empty) tie set in the kernel."""
    actors = [
        Actor(
            actor_id,
            kind=kind,
            affiliation=affiliation,
            role=demand,
            resources=resources,
            attributes=(("demand", float(i)),),
            provenance=Provenance(Origin.SYNTHESIZED, source="synthetic-population-1348", method="synthetic scenario (#1348)"),
        )
        for i, (actor_id, _label, kind, affiliation, demand, resources) in enumerate(_POPULATION)
    ]
    return build(actors, (), seed=seed)


def _provenance(source: str) -> "Provenance":
    return Provenance(origin=Origin.SYNTHESIZED, source=source, method="synthetic scenario (#1348)")


def _demand_label(demand: str) -> str:
    return demand


def _seed(label: str) -> str:
    return f"{label}:{SIGNIFIER}"


def run_experiment(
    *,
    seed: int = 7,
    steps: int = 12,
    variant: str = "baseline",
    aggregate: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run the seeded discourse/network experiment and return a JSON-safe record.

    ``aggregate`` is an optional validated LaclauGPT public-safe aggregate (contract
    ``laclau-public-aggregate`` v1): it is recorded, never read as data about people.
    """
    if variant not in VARIANTS:
        raise KernelError(f"unknown variant {variant!r}; known: {sorted(VARIANTS)}")
    parameters = dict(VARIANTS[variant])
    p_articulate = float(parameters["p_articulate"])
    antagonism_on = bool(parameters["antagonism"])

    simulation = default_population(seed)

    chain: list[str] = []                     # demands linked to the signifier, in step order
    linked: dict[str, str] = {}               # actor id -> the demand it articulated
    first_linker: dict[str, str] = {}         # demand -> first actor to articulate it
    group_pairs_done: set[tuple[str, str]] = set()
    contest_pairs_done: set[tuple[str, str]] = set()
    ties_added: list[tuple[str, str, str]] = []
    chain_by_step: list[list[str]] = []
    events: list[Event] = []

    def emit(kind: EventKind, actor: str, target: str, rule: str, inputs: tuple[str, ...], payload: tuple[tuple[str, str], ...]) -> None:
        events.append(Event(
            step=step, sequence=len(events), kind=kind, actor=actor, target=target,
            rule=rule, inputs=inputs, payload=payload,
        ))

    for step in range(1, steps + 1):
        rng = random.Random(f"{seed}:{step}:{variant}")

        # -- 1. articulation: a not-yet-linked actor links its demand to the signifier ------
        for actor_id in sorted(simulation.actors):
            if actor_id in linked:
                continue
            if rng.random() >= p_articulate:
                continue
            demand = DEMAND_OF[actor_id]
            linked[actor_id] = demand
            if demand not in chain:
                chain.append(demand)
                first_linker[demand] = actor_id
            emit(EventKind.LINK_DEMANDS, actor_id, "", "articulate",
                 (f"demand:{demand}",), (("signifier", SIGNIFIER), ("demand", demand)))

        # -- 2. equivalence: actors sharing a linked demand get one tie per pair ------------
        for demand in sorted(chain):
            members = sorted(a for a, d in linked.items() if d == demand)
            for i, left in enumerate(members):
                for right in members[i + 1:]:
                    pair = (left, right)
                    if pair in group_pairs_done:
                        continue
                    group_pairs_done.add(pair)
                    simulation.social.append(SocialEdge(
                        source=left, target=right, relation="equivalence", since_step=step,
                        provenance=_provenance("equivalence-rule"),
                    ))
                    ties_added.append((left, right, "equivalence"))
                    emit(EventKind.SUPPORT, left, right, "equivalence",
                         (f"demand:{demand}",), (("demand", demand),))

        # -- 3. antagonism: both demands of an antagonistic pair in the chain ---------------
        if antagonism_on:
            for demand_a, demand_b in ANTAGONISMS:
                if demand_a not in chain or demand_b not in chain:
                    continue
                left_actor, right_actor = first_linker[demand_a], first_linker[demand_b]
                key = (demand_a, demand_b)
                if key in contest_pairs_done:
                    continue
                contest_pairs_done.add(key)
                simulation.social.append(SocialEdge(
                    source=left_actor, target=right_actor, relation="opposition", since_step=step,
                    provenance=_provenance("antagonism-rule"),
                ))
                ties_added.append((left_actor, right_actor, "opposition"))
                emit(EventKind.CONTEST, left_actor, right_actor, "contest",
                     (f"demand:{demand_a}", f"demand:{demand_b}"),
                     (("demand_a", demand_a), ("demand_b", demand_b)))

        chain_by_step.append(list(chain))

    summary = summarize(events, chain, chain_by_step, ties_added)
    digest = hashlib.sha256(
        json.dumps([event.to_dict() for event in events], sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()

    record: dict[str, Any] = {
        "experiment": EXPERIMENT,
        "experiment_version": EXPERIMENT_VERSION,
        "seed": seed,
        "steps": steps,
        "variant": variant,
        "parameters": parameters,
        "assumptions": dict(ASSUMPTIONS),
        "population": [simulation.actors[key].to_dict() for key in sorted(simulation.actors)],
        "social_ties": [edge.to_dict() for edge in simulation.social],
        "events": [event.to_dict() for event in events],
        "summary": summary,
        "digest": digest,
        "boundary": {
            "observed": "not used",
            "inferred": "not used",
            "synthesized": "actors, demands, demand list, antagonism list",
            "simulated": "articulation, equivalence, contest events and ties",
            "note": "simulation outcomes are not empirical evidence",
        },
    }
    if aggregate is not None:
        record["aggregate_contract"] = {
            "contract": aggregate.get("contract"),
            "contract_version": aggregate.get("contract_version"),
            "scope": aggregate.get("scope"),
            "sha256": hashlib.sha256(
                json.dumps(aggregate, sort_keys=True, ensure_ascii=False).encode("utf-8")
            ).hexdigest(),
        }
    return record


def summarize(events: list[Event], chain: list[str], chain_by_step: list[list[str]],
              ties_added: list[tuple[str, str, str]]) -> dict[str, Any]:
    """Small tables a reader can check against the event log."""
    counts: dict[str, int] = {}
    for event in events:
        counts[event.kind.value] = counts.get(event.kind.value, 0) + 1
    return {
        "signifier": SIGNIFIER,
        "demands_in_chain": list(chain),
        "chain_by_step": [list(step_chain) for step_chain in chain_by_step],
        "event_counts": counts,
        "equivalence_ties": sum(1 for _, _, rel in ties_added if rel == "equivalence"),
        "opposition_ties": sum(1 for _, _, rel in ties_added if rel == "opposition"),
    }


def render_log(record: Mapping[str, Any]) -> str:
    """A readable one-line-per-event log (the 'readable synthetic event log' of #1348)."""
    lines = [
        f"# {record['experiment']} v{record['experiment_version']} seed={record['seed']} "
        f"steps={record['steps']} variant={record['variant']} digest={record['digest'][:12]}"
    ]
    for event in record["events"]:
        payload = ", ".join(f"{key}={value}" for key, value in sorted(dict(event.get("payload") or {}).items()))
        target = f" -> {event['target']}" if event.get("target") else ""
        lines.append(
            f"step {event['step']:>2}  {event['kind']:<14} {event['actor']}{target}"
            f"  [{event['rule']}] {payload}"
        )
    summary = record.get("summary", {})
    lines.append(
        "chain: " + " → ".join(summary.get("demands_in_chain", []))
        + f" | events: {summary.get('event_counts', {})}"
    )
    return "\n".join(lines)


def compare_variants(seed: int = 7, steps: int = 12) -> dict[str, dict[str, Any]]:
    """Counterfactual parameter variants: one knob changes, everything else is the same."""
    out: dict[str, dict[str, Any]] = {}
    for variant in sorted(VARIANTS):
        record = run_experiment(seed=seed, steps=steps, variant=variant)
        out[variant] = {
            "digest": record["digest"],
            "demands_in_chain": record["summary"]["demands_in_chain"],
            "event_counts": record["summary"]["event_counts"],
            "equivalence_ties": record["summary"]["equivalence_ties"],
            "opposition_ties": record["summary"]["opposition_ties"],
        }
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--steps", type=int, default=12)
    parser.add_argument("--variant", choices=sorted(VARIANTS), default="baseline")
    parser.add_argument("--output", type=Path, help="write the JSON record to this file")
    parser.add_argument("--log", action="store_true", help="print the readable event log instead of JSON")
    parser.add_argument("--counterfactual", action="store_true",
                        help="run every variant on the same seed and print the comparison")
    parser.add_argument("--aggregate", type=Path,
                        help="optional public-safe LaclauGPT aggregate (validated, not read as data about people)")
    args = parser.parse_args(argv)

    if args.counterfactual:
        sys.stdout.write(json.dumps(compare_variants(seed=args.seed, steps=args.steps), indent=2, sort_keys=True) + "\n")
        return 0

    aggregate = None
    if args.aggregate is not None:
        from .laclau_interface import load_aggregate

        aggregate = load_aggregate(args.aggregate)

    record = run_experiment(seed=args.seed, steps=args.steps, variant=args.variant, aggregate=aggregate)

    if args.output:
        args.output.write_text(json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {args.output} ({len(record['events'])} events, digest {record['digest']})")
    elif args.log:
        sys.stdout.write(render_log(record) + "\n")
    else:
        sys.stdout.write(json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
