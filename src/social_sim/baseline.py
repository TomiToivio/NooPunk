"""A scenario-neutral ABSS baseline: the smallest honest social simulation (#1335).

NoöPunk's active direction is agent-based social simulation for LaclauGPT, and the first thing that needs
to exist is a simulation that is *not* about any particular scenario. This module is that baseline: a
synthetic population, explicit ties, one stated behaviour rule, a seed, an event log and a digest.

It is deliberately not a model of anything. It demonstrates that the kernel (`kernel.py`) can produce a
reproducible run, and it gives a new contributor a file to open, change and re-run before any scenario, any
research input or any RPG layer is involved.

Four properties, each asserted in `tests/test_issue_1335_abss_baseline.py`:

* **scenario-neutral** — nothing here imports the AI26 adapter, the RPG, or any research data. The agents
  are invented; the rule is one sentence of prose in `broadcast`;
* **seeded** — the same seed and the same step count produce the same event stream, and therefore the same
  digest;
* **resumable** — a snapshot plus `Simulation.run` continues the same stream, so a long run can be paused;
* **honest about provenance** — every actor, tie and event is `synthesized` or `simulated`; nothing in this
  file may claim an observation.

Run it:

    python -m social_sim.baseline --seed 7 --steps 10            # readable summary
    python -m social_sim.baseline --seed 7 --steps 10 --json     # the full report
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Any

from .demo import run_population
from .kernel import Actor, ActorKind, Simulation, SocialEdge, build

#: How many synthetic individuals the baseline population holds, and how densely they are tied.
DEFAULT_ACTORS = 12
DEFAULT_TIES = 18
DEFAULT_STEPS = 10

#: The rule name the kernel resolves. `broadcast` is the kernel's own one-line behaviour: an actor speaks
#: to a neighbour over a social tie. It is stated in the model, not tuned here.
DEFAULT_RULE = "broadcast"


@dataclass(frozen=True)
class BaselineReport:
    """What a run produced, in the shape a reader (or an exporter) can check."""

    seed: int
    steps: int
    rule: str
    actors: int
    ties: int
    events: int
    digest: str
    event_log: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "seed": self.seed,
            "steps": self.steps,
            "rule": self.rule,
            "kinds": {"actors": self.actors, "ties": self.ties, "events": self.events},
            "digest": self.digest,
            "events": list(self.event_log),
        }


def build_baseline_world(
    *, seed: int = 0, actors: int = DEFAULT_ACTORS, ties: int = DEFAULT_TIES
) -> Simulation:
    """A synthetic population with a stated tie structure, ready to run.

    Two organisations and the rest individuals, affiliated so that the tie graph has communities: a
    broadcast that has to cross a boundary is a more interesting baseline than a fully connected one, and
    `isolated()` still reports the actors that nobody talks to — the kernel keeps them rather than
    deleting them.
    """
    if actors < 3:
        raise ValueError("a baseline population needs at least three actors")
    simulation = build([], (), seed=seed)
    organisations = [
        Actor(
            id="org_a",
            kind=ActorKind.ORGANIZATION,
            role="civic association",
            provenance=_synthesized("baseline:organisation"),
        ),
        Actor(
            id="org_b",
            kind=ActorKind.ORGANIZATION,
            role="industry body",
            provenance=_synthesized("baseline:organisation"),
        ),
    ]
    for organisation in organisations:
        simulation.add_actor(organisation)
    for index in range(actors):
        simulation.add_actor(
            Actor(
                id=f"a{index:02d}",
                kind=ActorKind.INDIVIDUAL,
                affiliation=organisations[index % 2].id,
                role="member",
                resources=float(1 + index % 5),
                provenance=_synthesized("baseline:individual"),
            )
        )

    members = [
        actor.id
        for actor in simulation.actors.values()
        if actor.kind is ActorKind.INDIVIDUAL
    ]
    # A ring of ties plus a few chords: deterministic, no RNG, so the tie structure is part of the stated
    # scenario rather than a hidden draw.
    for index, member in enumerate(members):
        simulation.add_social_edge(
            SocialEdge(
                source=member,
                target=members[(index + 1) % len(members)],
                relation="colleague",
                provenance=_synthesized("baseline:tie:ring"),
            )
        )
    for step in range(max(0, ties - len(members))):
        source = members[step % len(members)]
        target = members[(step * 5 + 3) % len(members)]
        if source != target:
            simulation.add_social_edge(
                SocialEdge(
                    source=source,
                    target=target,
                    relation="acquaintance",
                    provenance=_synthesized("baseline:tie:chord"),
                )
            )
    return simulation


def run_baseline(
    *,
    seed: int = 0,
    steps: int = DEFAULT_STEPS,
    rule: str = DEFAULT_RULE,
    actors: int = DEFAULT_ACTORS,
    ties: int = DEFAULT_TIES,
) -> BaselineReport:
    """Run the baseline and return its report. Two calls with the same arguments are identical."""
    simulation = build_baseline_world(seed=seed, actors=actors, ties=ties)
    record = run_population(simulation, steps=steps, rule=rule)
    return BaselineReport(
        seed=seed,
        steps=steps,
        rule=rule,
        actors=len(simulation.actors),
        ties=len(simulation.social),
        events=len(simulation.events),
        digest=record["digest"],
        event_log=tuple(record["events"]),
    )


def _synthesized(method: str):
    from .kernel import Origin, Provenance

    return Provenance(origin=Origin.SYNTHESIZED, method=method)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Scenario-neutral ABSS baseline (#1335)"
    )
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    parser.add_argument("--actors", type=int, default=DEFAULT_ACTORS)
    parser.add_argument("--ties", type=int, default=DEFAULT_TIES)
    parser.add_argument("--rule", default=DEFAULT_RULE)
    parser.add_argument(
        "--json", action="store_true", help="print the full report instead of a summary"
    )
    args = parser.parse_args(argv)

    report = run_baseline(
        seed=args.seed,
        steps=args.steps,
        rule=args.rule,
        actors=args.actors,
        ties=args.ties,
    )
    if args.json:
        print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
        return 0
    first = report.event_log[0]["actor"] if report.event_log else "-"
    print(
        f"ABSS baseline — seed {report.seed}, {report.steps} steps, rule {report.rule!r}"
    )
    print(f"  population : {report.actors} actors, {report.ties} social ties")
    print(f"  events     : {report.events} (first speaker: {first})")
    print(f"  digest     : {report.digest}")
    print(
        "  every actor, tie and event is synthesized or simulated; nothing here is an observation"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
