"""Scenario-neutral ABSS demonstration (#1335).

Run a tiny synthetic population through the existing kernel, print a JSON
run record, and prove that the same seed produces the same digest.

    python -m social_sim.demo
    python -m social_sim.demo --seed 11 --steps 12 --output demo.json

This is a *demonstration*, not a claim about any observed population. Every
actor and social tie is synthesized; every event is simulated. No AI26 record,
LLM, network service or RPG module is read.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .kernel import Actor, ActorKind, KernelError, Origin, Simulation, SocialEdge, build

__all__ = ["DEMO_VERSION", "demo_population", "main", "run_demo"]

DEMO_VERSION = 1


def demo_population(seed: int = 7):
    """A small synthetic scene with one organization and four individuals."""
    return build(
        [
            Actor("org.civic", ActorKind.ORGANIZATION, role="civic organization"),
            Actor("a.organizer", affiliation="org.civic", role="organizer"),
            Actor("a.member", affiliation="org.civic", role="member"),
            Actor("a.journalist", role="journalist"),
            Actor("a.newcomer", role="newcomer"),
        ],
        [
            SocialEdge("a.organizer", "a.member", "colleague"),
            SocialEdge("a.organizer", "a.journalist", "contact"),
            SocialEdge("a.journalist", "a.member", "source"),
        ],
        seed=seed,
    )


def run_demo(*, seed: int = 7, steps: int = 8) -> dict[str, Any]:
    """Run the scenario-neutral demonstration and return a JSON-safe record."""
    simulation = demo_population(seed)
    return run_population(simulation, steps=steps)


def run_population(simulation: Simulation, *, steps: int, rule: str = "broadcast") -> dict[str, Any]:
    """Run a synthetic fixture through the canonical kernel and serialize its results."""
    if any(item.provenance.origin is not Origin.SYNTHESIZED for item in [*simulation.actors.values(), *simulation.social]):
        raise KernelError("demo requires synthesized actors and ties")
    simulation.run(steps, rule=rule)
    return {
        "demo": "scenario-neutral-abss",
        "demo_version": DEMO_VERSION,
        "seed": simulation.seed,
        "steps": steps,
        "assumptions": {
            "rule": rule,
            "rule_description": (
                "one speaker per step, chosen uniformly among actors with an outgoing social tie; "
                "the listener is chosen uniformly among that speaker's outgoing ties"
                if rule == "broadcast" else "no communication events" if rule == "noop" else "see registered rule"
            ),
            "time": "one integer step; no duration or wall-clock claim",
            "population": "synthetic actors and ties; no observed person or corpus record",
        },
        "population": [simulation.actors[key].to_dict() for key in sorted(simulation.actors)],
        "social_ties": [edge.to_dict() for edge in simulation.social],
        "events": [event.to_dict() for event in simulation.events],
        "digest": simulation.digest(),
        "boundary": {
            "observed": "not used",
            "inferred": "not used",
            "synthesized": "actors and social ties",
            "simulated": "events and communication",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--steps", type=int, default=8)
    parser.add_argument("--output", type=Path, help="write the run record to this JSON file")
    args = parser.parse_args(argv)

    record = run_demo(seed=args.seed, steps=args.steps)
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(f"wrote {args.output} ({len(record['events'])} events, digest {record['digest']})")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
