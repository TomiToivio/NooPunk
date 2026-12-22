"""The first LaclauGPT-compatible ABSS scenario must be reproducible and honest (#1348).

The scenario (`social_sim.discourse_ai`) is the first one built on the existing
kernel that models a discourse-theoretical process: synthetic actors link
demands to one signifier, and equivalence / antagonism ties form from those
links.

Pinned here:

* it reuses the kernel's data model and provenance (no new kernel);
* the same seed and variant produce the same event stream and digest;
* every event cites a rule and is labelled ``simulated``;
* equivalence and antagonism ties follow the stated demand map;
* the counterfactual variant (`open` vs `polarized`) changes the run;
* no ``observed`` or ``inferred`` material appears in the record.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from social_sim.discourse_ai import (
    DEMANDS,
    SCENARIO,
    SIGNIFIER,
    VARIANTS,
    demand_keys,
    main,
    run_scenario,
    scenario_population,
)
from social_sim.kernel import ActorKind, EventKind, KernelError, Origin, Simulation

RULES = {"articulate", "equivalence", "antagonism"}


def test_scenario_builds_the_kernel_simulation() -> None:
    simulation = scenario_population(seed=7)
    assert isinstance(simulation, Simulation)
    assert len(simulation.actors) == 6
    assert {actor.kind for actor in simulation.actors.values()} == {
        ActorKind.ORGANIZATION, ActorKind.INDIVIDUAL,
    }
    assert all(actor.provenance.origin is Origin.SYNTHESIZED for actor in simulation.actors.values())
    assert all(edge.provenance.origin is Origin.SYNTHESIZED for edge in simulation.social)


def test_same_seed_reproduces_the_identical_stream_and_digest() -> None:
    first = run_scenario(seed=7, steps=12)
    again = run_scenario(seed=7, steps=12)
    assert first["digest"] == again["digest"]
    assert first["events"] == again["events"]


def test_a_different_seed_explores_a_different_run() -> None:
    assert run_scenario(seed=7, steps=12)["digest"] != run_scenario(seed=11, steps=12)["digest"]


def test_every_event_cites_a_rule_and_is_simulated() -> None:
    record = run_scenario(seed=7, steps=12)
    assert record["events"], "a 12-step run must produce events"
    for event in record["events"]:
        assert event["rule"] in RULES
        assert event["provenance"]["origin"] == "simulated"
        assert event["kind"] in {
            EventKind.LINK_DEMANDS.value,
            EventKind.SUPPORT.value,
            EventKind.CONTEST.value,
            EventKind.COMMUNICATE.value,
        }


def test_equivalence_and_antagonism_ties_follow_the_demand_map() -> None:
    record = run_scenario(seed=7, steps=12, variant="open")
    demands = record["actor_demands"]
    for source, target in record["equivalence_ties"]:
        assert demands[source] == demands[target]
    for source, target in record["antagonism_ties"]:
        pair = {demands[source], demands[target]}
        assert pair == {"lab_oversight", "market_ai"}


def test_the_polarized_variant_is_a_real_counterfactual() -> None:
    open_run = run_scenario(seed=7, steps=12, variant="open")
    polarized = run_scenario(seed=7, steps=12, variant="polarized")
    assert open_run["digest"] != polarized["digest"]
    assert len(polarized["antagonism_ties"]) >= len(open_run["antagonism_ties"])


def test_unknown_variant_is_refused() -> None:
    with pytest.raises(KernelError):
        run_scenario(seed=7, steps=2, variant="whatever")


def test_boundary_labels_never_claim_observation() -> None:
    record = run_scenario(seed=7, steps=12)
    boundary = record["boundary"]
    assert boundary["observed"] == "not used"
    assert boundary["inferred"] == "not used"
    assert boundary["synthesized"] and boundary["simulated"]
    assert record["scenario"] == SCENARIO
    assert record["signifier"] == SIGNIFIER
    assert record["demands"][0]["key"] == demand_keys()[0]
    assert len(record["demands"]) == len(DEMANDS)


def test_links_are_unique_per_actor_and_salience_counts_links() -> None:
    record = run_scenario(seed=7, steps=20)
    for actor, demands in record["links"].items():
        assert len(demands) == len(set(demands)), actor
    linked_events = [e for e in record["events"] if e["kind"] == EventKind.LINK_DEMANDS.value]
    assert sum(record["salience"].values()) == len(linked_events)


def test_cli_writes_a_json_record(tmp_path: Path) -> None:
    out = tmp_path / "discourse.json"
    assert main(["--seed", "7", "--steps", "12", "--output", str(out)]) == 0
    payload = json.loads(out.read_text(encoding="utf-8"))
    assert payload["digest"] == run_scenario(seed=7, steps=12)["digest"]
    assert payload["variant"] in VARIANTS
