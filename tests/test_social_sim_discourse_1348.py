"""#1348: the first LaclauGPT-compatible ABSS experiment is seeded, bounded and honest.

These tests pin the acceptance items: runnable simulation over the existing kernel,
deterministic seeded run, readable event log, provenance boundary, counterfactual
variants, and the optional public-safe LaclauGPT interface contract.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from social_sim.discourse_experiment import (  # noqa: E402
    DEMANDS,
    VARIANTS,
    compare_variants,
    render_log,
    run_experiment,
)
from social_sim.laclau_interface import (  # noqa: E402
    CONTRACT,
    CONTRACT_VERSION,
    InterfaceError,
    load_aggregate,
    validate_aggregate,
)

EXAMPLE_AGGREGATE = ROOT / "data" / "social_sim" / "laclau_public_aggregate_synthetic.json"


class DiscourseExperimentTests(unittest.TestCase):
    def test_same_seed_is_deterministic(self):
        first = run_experiment(seed=7, steps=12)
        second = run_experiment(seed=7, steps=12)
        self.assertEqual(first["digest"], second["digest"])
        self.assertEqual(first["events"], second["events"])

    def test_different_seed_differs(self):
        self.assertNotEqual(run_experiment(seed=7, steps=12)["digest"], run_experiment(seed=8, steps=12)["digest"])

    def test_events_are_simulated_and_cite_their_rule(self):
        record = run_experiment(seed=7, steps=12)
        events = record["events"]
        self.assertTrue(events)
        allowed_rules = {"articulate", "equivalence", "contest"}
        allowed_kinds = {"link_demands", "support", "contest"}
        for i, event in enumerate(events):
            self.assertEqual(event["sequence"], i)
            self.assertIn(event["rule"], allowed_rules)
            self.assertIn(event["kind"], allowed_kinds)
            self.assertEqual(event["provenance"]["origin"], "simulated")
        self.assertEqual(len({e["event_id"] for e in events}), len(events))

    def test_population_is_synthesized(self):
        record = run_experiment(seed=7, steps=4)
        for actor in record["population"]:
            self.assertEqual(actor["provenance"]["origin"], "synthesized")
        self.assertEqual(record["boundary"]["observed"], "not used")
        self.assertEqual(record["boundary"]["inferred"], "not used")
        self.assertEqual(record["boundary"]["synthesized"], "actors, demands, demand list, antagonism list")

    def test_chain_grows_monotonically_and_matches_articulations(self):
        record = run_experiment(seed=7, steps=12)
        by_step = record["summary"]["chain_by_step"]
        self.assertEqual(len(by_step), 12)
        for earlier, later in zip(by_step, by_step[1:]):
            self.assertTrue(set(earlier) <= set(later))
        articulated = [dict(e["payload"])["demand"] for e in record["events"] if e["rule"] == "articulate"]
        self.assertEqual(record["summary"]["demands_in_chain"], list(dict.fromkeys(articulated)))
        self.assertTrue(set(record["summary"]["demands_in_chain"]) <= set(DEMANDS))

    def test_no_antagonism_variant_has_no_contest_events(self):
        record = run_experiment(seed=7, steps=12, variant="no_antagonism")
        self.assertNotIn("contest", record["summary"]["event_counts"])
        self.assertEqual(record["summary"]["opposition_ties"], 0)
        baseline = run_experiment(seed=7, steps=12, variant="baseline")
        self.assertIn("contest", baseline["summary"]["event_counts"])

    def test_equivalence_ties_are_in_the_social_graph(self):
        record = run_experiment(seed=7, steps=12)
        relations = [tie["relation"] for tie in record["social_ties"]]
        self.assertEqual(relations.count("equivalence"), record["summary"]["equivalence_ties"])
        self.assertEqual(relations.count("opposition"), record["summary"]["opposition_ties"])
        for tie in record["social_ties"]:
            self.assertEqual(tie["provenance"]["origin"], "synthesized")

    def test_counterfactual_covers_every_variant(self):
        comparison = compare_variants(seed=7, steps=12)
        self.assertEqual(set(comparison), set(VARIANTS))
        self.assertNotEqual(comparison["baseline"]["digest"], comparison["no_antagonism"]["digest"])
        self.assertNotEqual(comparison["baseline"]["digest"], comparison["slow"]["digest"])

    def test_unknown_variant_is_refused(self):
        with self.assertRaises(Exception):
            run_experiment(seed=7, steps=2, variant="nonsense")

    def test_render_log_is_readable(self):
        record = run_experiment(seed=7, steps=6)
        log = render_log(record)
        self.assertIn("digest=", log.splitlines()[0])
        self.assertIn("[articulate]", log)
        self.assertIn("chain:", log)

    def test_cli_output_file(self):
        from social_sim.discourse_experiment import main

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run.json"
            self.assertEqual(main(["--seed", "7", "--steps", "6", "--output", str(out)]), 0)
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(data["experiment"], "discourse-and-network-1348")
            self.assertEqual(data["digest"], run_experiment(seed=7, steps=6)["digest"])


class LaclauInterfaceTests(unittest.TestCase):
    def test_example_aggregate_validate(self):
        aggregate = load_aggregate(EXAMPLE_AGGREGATE)
        self.assertEqual(aggregate["contract"], CONTRACT)
        self.assertEqual(aggregate["contract_version"], CONTRACT_VERSION)
        self.assertEqual(aggregate["signifier"]["label"], "AI")

    def test_aggregate_required_for_permission(self):
        raw = json.loads(EXAMPLE_AGGREGATE.read_text(encoding="utf-8"))
        raw["permission"]["public_safe"] = False
        with self.assertRaises(InterfaceError):
            validate_aggregate(raw)

    def test_aggregate_forbidden_field_is_refused(self):
        raw = json.loads(EXAMPLE_AGGREGATE.read_text(encoding="utf-8"))
        raw["links"][0]["records"] = ["x"]
        with self.assertRaises(InterfaceError):
            validate_aggregate(raw)

    def test_aggregate_unknown_references_are_refused(self):
        raw = json.loads(EXAMPLE_AGGREGATE.read_text(encoding="utf-8"))
        raw["links"][0]["actor"] = "actor.unknown"
        with self.assertRaises(InterfaceError):
            validate_aggregate(raw)
        raw = json.loads(EXAMPLE_AGGREGATE.read_text(encoding="utf-8"))
        raw["contract_version"] = 99
        with self.assertRaises(InterfaceError):
            validate_aggregate(raw)

    def test_experiment_records_the_contract_but_does_not_use_it_as_data(self):
        aggregate = load_aggregate(EXAMPLE_AGGREGATE)
        with_aggregate = run_experiment(seed=7, steps=6, aggregate=aggregate)
        without = run_experiment(seed=7, steps=6)
        self.assertEqual(with_aggregate["digest"], without["digest"])
        self.assertEqual(with_aggregate["aggregate_contract"]["contract"], CONTRACT)
        self.assertEqual(len(with_aggregate["aggregate_contract"]["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
