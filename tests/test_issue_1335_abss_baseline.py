"""The scenario-neutral ABSS baseline must be reproducible and must stay neutral (#1335).

Issue #1335 asks for "a minimal reproducible scenario-neutral ABSS demonstration before adding optional
layers". Four properties are pinned here, and each of them is a way a baseline stops being a baseline:

* it drifts into a scenario (imports AI26, the RPG, or research data);
* it stops being reproducible (a seed that does not fully determine the run);
* it cannot resume (a snapshot that loses the stream);
* it starts claiming observations it never made.
"""

from __future__ import annotations

import ast
import json
import sys
import unittest
from pathlib import Path

try:
    import pytest
except ImportError:  # the repository's CI discovers tests with unittest; skip rather than break it
    raise unittest.SkipTest("these tests use pytest fixtures") from None

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from social_sim.baseline import (
    build_baseline_world,
    main,
    run_baseline,
)
from social_sim.kernel import ActorKind, Origin, Simulation

# ------------------------------------------------------------------------------------ reproducibility


def test_the_same_seed_and_steps_produce_the_same_digest() -> None:
    first = run_baseline(seed=7, steps=6)
    again = run_baseline(seed=7, steps=6)

    assert first.digest == again.digest
    assert first.event_log == again.event_log


def test_a_different_seed_produces_a_different_run() -> None:
    assert run_baseline(seed=7, steps=6).digest != run_baseline(seed=8, steps=6).digest


def test_a_paused_run_resumes_to_the_same_stream() -> None:
    """A snapshot plus more steps must equal one uninterrupted run — that is what 'reproducible' buys."""
    continuous = build_baseline_world(seed=11)
    continuous.run(8)
    continuous_digest = continuous.digest()

    paused = build_baseline_world(seed=11)
    paused.run(3)
    resumed = Simulation.from_snapshot(paused.snapshot())
    resumed.run(5)

    assert resumed.digest() == continuous_digest


# ----------------------------------------------------------------------------------------- neutrality


def test_the_baseline_imports_no_scenario_and_no_research_data() -> None:
    """A baseline that imports the AI26 adapter is a scenario with a modest name."""
    source = (ROOT / "src/social_sim/baseline.py").read_text(encoding="utf-8")
    imported: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.ImportFrom):
            imported.append(node.module or "")
        elif isinstance(node, ast.Import):
            imported.extend(alias.name for alias in node.names)

    forbidden = ("ai26", "noopunk", "rpg", "godot", "laclaugpt")
    offending = [name for name in imported if any(word in name for word in forbidden)]

    assert not offending, (
        f"the baseline must stay scenario-neutral; it imports {offending}"
    )


# ----------------------------------------------------------------------------------------- provenance


def test_every_actor_is_synthesized() -> None:
    population = build_baseline_world(seed=1)

    assert population.actors
    assert all(
        actor.provenance.origin is Origin.SYNTHESIZED
        for actor in population.actors.values()
    )


def test_every_tie_is_synthesized_and_typed() -> None:
    population = build_baseline_world(seed=1)

    assert all(
        edge.provenance.origin is Origin.SYNTHESIZED for edge in population.social
    )
    assert {edge.relation for edge in population.social} <= {
        "colleague",
        "acquaintance",
    }


def test_events_are_simulated_and_cite_their_rule() -> None:
    report = run_baseline(seed=3, steps=4)

    assert report.event_log
    for event in report.event_log:
        assert event["provenance"]["origin"] == Origin.SIMULATED.value
        assert event["rule"] == "broadcast"
        assert event["inputs"], "an event must name the tie it came from"


# ------------------------------------------------------------------------------------------ structure


def test_the_population_has_two_organisations_and_affiliated_individuals() -> None:
    population = build_baseline_world(seed=1, actors=6)

    kinds = [actor.kind for actor in population.actors.values()]
    assert kinds.count(ActorKind.ORGANIZATION) == 2
    assert kinds.count(ActorKind.INDIVIDUAL) == 6
    assert all(
        actor.affiliation
        for actor in population.actors.values()
        if actor.kind is ActorKind.INDIVIDUAL
    )


def test_a_too_small_population_is_refused() -> None:
    with pytest.raises(ValueError, match="at least three actors"):
        build_baseline_world(actors=2)


# ---------------------------------------------------------------------------------------------- the CLI


def test_the_cli_prints_a_json_report(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(
        ["--seed", "5", "--steps", "3", "--actors", "5", "--ties", "6", "--json"]
    )

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["seed"] == 5
    assert payload["kinds"]["actors"] == 7  # five individuals plus two organisations
    assert payload["digest"]
    assert payload["events"]


def test_the_human_summary_says_nothing_is_observed(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The one sentence a reader must not miss: a synthetic run is not evidence."""
    main(["--seed", "5", "--steps", "2"])

    assert "nothing here is an observation" in capsys.readouterr().out
