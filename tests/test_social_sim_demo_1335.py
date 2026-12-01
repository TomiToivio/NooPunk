"""#1335: the scenario-neutral demo is reproducible and honest about origins."""
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from social_sim.demo import demo_population, run_demo
from social_sim.kernel import Simulation


class DemoReproducibilityTests(unittest.TestCase):
    def test_same_seed_produces_the_same_digest(self):
        self.assertEqual(run_demo(seed=7, steps=8)["digest"], run_demo(seed=7, steps=8)["digest"])

    def test_different_seed_produces_a_different_digest(self):
        self.assertNotEqual(run_demo(seed=7, steps=8)["digest"], run_demo(seed=8, steps=8)["digest"])

    def test_snapshot_resume_matches_uninterrupted_demo(self):
        paused = demo_population(7)
        paused.run(3)
        resumed = Simulation.from_snapshot(json.loads(json.dumps(paused.snapshot())))
        resumed.run(5)
        self.assertEqual(resumed.digest(), run_demo(seed=7, steps=8)["digest"])

    def test_no_steps_produces_no_events(self):
        record = run_demo(seed=7, steps=0)
        self.assertEqual(record["events"], [])
        self.assertEqual(record["steps"], 0)


class DemoBoundaryTests(unittest.TestCase):
    def test_actors_are_synthesized_and_events_are_simulated(self):
        record = run_demo()
        self.assertEqual({actor["provenance"]["origin"] for actor in record["population"]}, {"synthesized"})
        self.assertEqual({event["provenance"]["origin"] for event in record["events"]}, {"simulated"})

    def test_demo_imports_only_standard_library_and_kernel(self):
        tree = ast.parse((ROOT / "src/social_sim/demo.py").read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    self.assertIn(alias.name.split(".")[0], sys.stdlib_module_names)
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    self.assertEqual((node.level, node.module), (1, "kernel"))
                else:
                    self.assertIn(node.module.split(".")[0], sys.stdlib_module_names)

    def test_events_use_only_synthetic_ties(self):
        record = run_demo()
        ties = {(edge["source"], edge["target"]) for edge in record["social_ties"]}
        self.assertEqual({edge["provenance"]["origin"] for edge in record["social_ties"]}, {"synthesized"})
        for event in record["events"]:
            self.assertIn((event["actor"], event["target"]), ties)
            self.assertEqual(event["rule"], "broadcast")
            self.assertTrue(event["inputs"])

    def test_observed_and_inferred_material_are_absent(self):
        record = run_demo()
        self.assertEqual(record["boundary"]["observed"], "not used")
        self.assertEqual(record["boundary"]["inferred"], "not used")

    def test_cli_writes_the_same_record(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "demo.json"
            completed = subprocess.run(
                [sys.executable, "-m", "social_sim.demo", "--seed", "7", "--steps", "8", "--output", str(output)],
                cwd=ROOT,
                env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(json.loads(output.read_text())["digest"], run_demo(seed=7, steps=8)["digest"])


if __name__ == "__main__":
    unittest.main()
