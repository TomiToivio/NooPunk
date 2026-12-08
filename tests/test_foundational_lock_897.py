"""Foundational boundary guards (#897).

The lock is only real if something fails when it is broken. These tests enforce the parts a machine can
check: the core does not reach into overlays, the overlays exist and are documented, the instruction
surface carries the decision, and the art tokens are machine-readable rather than copied into code.

`unittest.TestCase`, not module-level functions: CI runs `python -m unittest discover`, which collects
nothing from bare `def test_*()`. As functions these eight guards passed under pytest and were inert in
the pipeline that gates the merge.
"""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "godot" / "core"
MODS = ROOT / "mods" / "noopunk"


class FoundationalLockTests(unittest.TestCase):
    def test_core_never_imports_mods(self) -> None:
        offenders = []
        for path in CORE.glob("*.gd"):
            text = path.read_text(encoding="utf-8")
            if re.search(r"\bmods/|mods\\|NoopunkPsyche|noopunk/psyche", text):
                offenders.append(path.name)
        self.assertEqual(offenders, [], f"core modules reference overlays: {offenders}")

    def test_overlays_do_not_compute_core_resolution(self) -> None:
        """A mod may not roll dice or compute CWN arithmetic itself."""
        # Check for real coupling — an import or a call — not for the words in a comment that explains
        # the boundary. A guard that fails on prose teaches people to delete the explanation.
        forbidden = ('preload("res://godot/core/', 'load("res://godot/core/', "RulesAdapter.new",
                     "RulesAdapter.", "attack_roll(", "skill_check(", "save_target(")
        offenders = []
        for path in MODS.glob("*.gd"):
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                if token in text:
                    offenders.append(f"{path.name}:{token}")
        self.assertEqual(offenders, [], f"overlay computes core resolution: {offenders}")

    def test_overlay_folder_is_documented(self) -> None:
        self.assertTrue((MODS / "README.md").exists())
        readme = (MODS / "README.md").read_text(encoding="utf-8")
        self.assertIn("overlay", readme.lower())
        # the three rules must be stated, not implied
        self.assertIn("godot/core", readme)
        self.assertIn("optional", readme.lower())

    def test_lock_document_exists_and_states_the_engine(self) -> None:
        lock = (ROOT / "docs" / "design" / "FOUNDATIONAL_LOCK_897.md").read_text(encoding="utf-8")
        self.assertIn("Cities Without Number", lock)
        self.assertIn("locked", lock.lower())
        self.assertIn("approved", lock)
        self.assertIn("foundational decision", lock)

    def test_matrix_is_the_single_inventory(self) -> None:
        matrix = ROOT / "docs" / "design" / "CORE_VS_MOD_MATRIX_897.md"
        self.assertTrue(matrix.exists(), "the core/mod matrix must exist; the lock defers to it")
        text = matrix.read_text(encoding="utf-8")
        self.assertIn("Verbatim", text)
        self.assertIn("Mod", text)

    @staticmethod
    def _top_sections(text: str, count: int) -> str:
        """The first ``count`` top-level sections of AGENTS.md, however long they are.

        A byte window is the wrong unit. #990 added a binding design-workflow section at the top and thereby
        pushed #897 past 4000 characters, failing this guard for a reason that had nothing to do with the rule
        it protects. Agents read sections, so the guard reads sections.
        """
        parts = re.split(r"(?m)^# ", text)
        return "\n".join("# " + part for part in parts[:count + 1] if part.strip())

    def test_agents_carries_the_current_directive(self) -> None:
        """The head of AGENTS.md must carry the scope gate agents are expected to obey.

        On 2026-11-07 the author superseded the #897 wording with a #1286 simulator-first directive. The guard keeps its
        purpose — a gate must be in the sections agents actually read — and accepts either directive by name rather than
        pinning a phrase the author has replaced.
        """
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        head = self._top_sections(agents, 4)
        self.assertTrue(
            "#897" in head or "#1286" in head or "#1335" in head,
            "a scope gate (#897, its superseding #1286 directive, or the ABSS-first #1335 directive) "
            "must be in the top of AGENTS.md",
        )
        # Wording may change; the prohibition may not. The 2026-11-07 directive keeps the RPG frozen ("HARD FREEZE")
        # rather than locked, which is the same decision stated for a different phase.
        self.assertTrue(
            "Never replace the rules engine" in head
            or "Do **not** propose or introduce a replacement core" in head
            or "HARD FREEZE" in head
            or "anti-duplication gate" in head,
            "AGENTS.md must prohibit replacing or developing the core without authorisation")
        self.assertTrue("mods/noopunk" in head or "Do not change game canon" in head
                        or "frozen-path restriction" in head)

    def test_art_tokens_are_machine_readable_and_valid(self) -> None:
        tokens_path = ROOT / "docs" / "art" / "design_tokens.json"
        self.assertTrue(tokens_path.exists(), "art tokens must be a file, not a paragraph")
        tokens = json.loads(tokens_path.read_text(encoding="utf-8"))
        self.assertEqual(tokens.get("issue"), "#897")
        palette = tokens.get("palette")
        self.assertIsInstance(palette, dict)
        self.assertTrue(palette, "palette must be a non-empty mapping")

        def walk(node):
            if isinstance(node, dict):
                for value in node.values():
                    yield from walk(value)
            elif isinstance(node, str):
                yield node

        hexes = [value for value in walk(palette) if isinstance(value, str) and value.startswith("#")]
        self.assertGreaterEqual(len(hexes), 6, f"expected a real palette, found {hexes}")
        for value in hexes:
            self.assertRegex(value, r"^#[0-9A-Fa-f]{6}$", f"not a 6-digit hex colour: {value}")

    def test_art_tokens_name_what_to_avoid(self) -> None:
        tokens = json.loads((ROOT / "docs" / "art" / "design_tokens.json").read_text(encoding="utf-8"))
        avoid = json.dumps(tokens).lower()
        self.assertTrue("neon" in avoid or "1980" in avoid,
                        "the 1974-not-1984 rule must be stated in the tokens")


if __name__ == "__main__":
    unittest.main()
