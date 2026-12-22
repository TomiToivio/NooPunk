"""#1349: the minimum tabletop rules and the digital encounter stay consistent and replayable."""
from __future__ import annotations

import json
import random
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from social_sim.discourse_experiment import run_experiment  # noqa: E402
from social_sim.rpg_encounter import (  # noqa: E402
    ATTRIBUTES,
    DIFFICULTIES,
    SAMPLE_CHARACTERS,
    Character,
    attribute_modifier,
    load_state,
    play_encounter,
    play_turn,
    resolve_check,
    save_state,
    skill_modifier,
    start_encounter,
    totals_by_roll,
)


class _FixedRng:
    """A tiny rng that hands out the two d6 faces in order."""

    def __init__(self, first: int, second: int) -> None:
        self._values = [first, second]

    def randint(self, low: int, high: int) -> int:
        value = self._values.pop(0)
        assert low <= value <= high
        return value


class TabletopRuleTests(unittest.TestCase):
    def test_attribute_modifier_bands_are_bounded(self):
        expected = {3: -3, 4: -3, 5: -2, 6: -2, 7: -1, 8: -1, 9: 0, 12: 0,
                    13: 1, 14: 1, 15: 2, 16: 2, 17: 3, 18: 3}
        for score, modifier in expected.items():
            self.assertEqual(attribute_modifier(score), modifier, score)
        self.assertTrue(all(-3 <= attribute_modifier(s) <= 3 for s in range(3, 19)))
        for bad in (2, 19, 0):
            with self.assertRaises(ValueError):
                attribute_modifier(bad)

    def test_character_requires_six_attributes_and_valid_values(self):
        with self.assertRaises(ValueError):
            Character("x", {"FIT": 10})
        with self.assertRaises(ValueError):
            Character("x", {key: 19 for key in ATTRIBUTES})
        with self.assertRaises(ValueError):
            Character("x", {key: 10 for key in ATTRIBUTES}, {"Talk": 5})
        with self.assertRaises(ValueError):
            Character("x", {key: 10 for key in ATTRIBUTES}, {"Talk": 1}, trained_only=("Talk",))

    def test_skill_modifier(self):
        character = Character("x", {key: 10 for key in ATTRIBUTES}, {"Talk": 3}, trained_only=("Program",))
        self.assertEqual(skill_modifier(character, "Talk"), 3)
        self.assertEqual(skill_modifier(character, "Notice"), -1)
        self.assertIsNone(skill_modifier(character, "Program"))

    def test_resolve_check_adds_modifier_and_skill_to_2d6(self):
        character = SAMPLE_CHARACTERS["detective"]
        result = resolve_check(character, "CHA", "Talk", 10, _FixedRng(5, 4))
        self.assertEqual(result.roll, 9)
        self.assertEqual(result.attribute_modifier, attribute_modifier(character.abilities["CHA"]))
        self.assertEqual(result.skill_modifier, 2)
        self.assertEqual(result.total, 9 + result.attribute_modifier + 2)
        self.assertEqual(result.success, result.total >= 10)

    def test_boundary_is_success_at_equal_difficulty(self):
        character = Character("x", {key: 12 for key in ATTRIBUTES}, {"Talk": 0})  # CHA 0, skill 0
        at = resolve_check(character, "CHA", "Talk", 7, _FixedRng(4, 3))  # 7 == difficulty
        below = resolve_check(character, "CHA", "Talk", 7, _FixedRng(3, 3))  # 6 < difficulty
        self.assertTrue(at.success)
        self.assertFalse(below.success)

    def test_trained_only_skill_is_blocked_not_rolled(self):
        character = Character("x", {key: 10 for key in ATTRIBUTES}, {}, trained_only=("Program",))
        result = resolve_check(character, "INT", "Program", 10, _FixedRng(6, 6))
        self.assertTrue(result.blocked)
        self.assertFalse(result.success)
        self.assertEqual(result.total, 0)

    def test_tabletop_reference_table_agrees_with_resolve_check(self):
        for character in SAMPLE_CHARACTERS.values():
            table = totals_by_roll(character, "CHA", "Talk")
            self.assertEqual(set(table), set(range(2, 13)))
            for roll, total in table.items():
                first = max(1, roll - 6)
                second = roll - first
                self.assertEqual(resolve_check(character, "CHA", "Talk", 10, _FixedRng(first, second)).total, total)

    def test_unknown_ability_is_refused(self):
        with self.assertRaises(ValueError):
            resolve_check(SAMPLE_CHARACTERS["detective"], "STR", "Talk", 10, _FixedRng(3, 3))


class EncounterTests(unittest.TestCase):
    def _record(self, steps: int = 2) -> dict:
        return run_experiment(seed=7, steps=steps)

    def test_start_encounter_uses_the_1348_contract(self):
        record = self._record()
        state = start_encounter(record, seed=7)
        self.assertEqual(state.chain, record["summary"]["demands_in_chain"])
        self.assertEqual(state.round, 0)
        with self.assertRaises(ValueError):
            start_encounter({"experiment": "something-else", "experiment_version": 1})

    def test_play_turn_links_a_demand_on_success(self):
        record = self._record()
        state = start_encounter(record, seed=7)
        # a natural-20 is impossible: 6+6 = 12; detective CHA +0, Talk +2 => 14 >= 10
        entry = play_turn(state, SAMPLE_CHARACTERS["detective"], "talk:security")
        self.assertEqual(entry["effect"], "linked:security" if "security" not in record["summary"]["demands_in_chain"] else "already_linked")

    def test_play_encounter_is_deterministic_and_marks_the_record(self):
        record = self._record()
        script = ["talk:jobs", "talk:rights", "talk:security", "talk:growth"]
        first = play_encounter(record, SAMPLE_CHARACTERS["detective"], script, seed=7)
        second = play_encounter(record, SAMPLE_CHARACTERS["detective"], script, seed=7)
        self.assertEqual(first["digest"], second["digest"])
        self.assertIn(first["outcome"], {"shared-meaning", "partial", "split"})
        self.assertEqual(first["encounter"], "night-shift-committee-1349")

    def test_encounter_does_not_mutate_the_record(self):
        record = self._record()
        before = json.dumps(record, sort_keys=True)
        play_encounter(record, SAMPLE_CHARACTERS["vendor"], ["talk:security"], seed=7)
        self.assertEqual(before, json.dumps(record, sort_keys=True))

    def test_save_and_load_roundtrip(self):
        record = self._record()
        state = start_encounter(record, seed=7)
        play_turn(state, SAMPLE_CHARACTERS["detective"], "talk:security")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "encounter.json"
            save_state(state, path)
            loaded = load_state(path)
        self.assertEqual(loaded, state)

    def test_difficulty_ladder_is_the_authoritative_one(self):
        self.assertEqual(DIFFICULTIES, {"easy": 6, "everyday": 8, "tough": 10, "hard": 12, "extreme": 14})

    def test_cli_writes_a_transcript(self):
        from social_sim.rpg_encounter import main

        record = self._record()
        with tempfile.TemporaryDirectory() as tmp:
            record_path = Path(tmp) / "record.json"
            out = Path(tmp) / "transcript.json"
            record_path.write_text(json.dumps(record), encoding="utf-8")
            self.assertEqual(main(["--record", str(record_path), "--seed", "7", "--output", str(out)]), 0)
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(data["encounter"], "night-shift-committee-1349")
            self.assertIn("rounds", data)


    def test_completed_world_needs_no_roll(self):
        record = self._record(4)
        state = start_encounter(record)
        self.assertTrue(state.finished)
        with self.assertRaises(ValueError):
            play_turn(state, SAMPLE_CHARACTERS["detective"], "wait")
        self.assertEqual(state.round, 0)
        self.assertEqual(play_encounter(record, SAMPLE_CHARACTERS["detective"], [])["outcome"],
                         "shared-meaning")

    def test_reject_invalid_world(self):
        record = self._record()
        for invalid in (["jobs", "jobs"], ["unknown"], "jobs"):
            record["summary"]["demands_in_chain"] = invalid
            with self.assertRaises(ValueError):
                start_encounter(record)
        record = self._record()
        record["social_ties"][0]["source"] = "unknown"
        with self.assertRaises(ValueError):
            start_encounter(record)

    def test_investigation_reads_synthetic_tie_without_linking(self):
        state = start_encounter(self._record())
        entry = play_turn(state, SAMPLE_CHARACTERS["detective"], "investigate")
        self.assertEqual(entry["check"]["total"], 6 + 1 + 2)
        self.assertEqual(entry["check"]["difficulty"], 8)
        self.assertEqual(state.clues, ["org.labour (jobs) opposition a.founder (growth)"])
        self.assertEqual(state.chain, state.starting_chain)

    def test_interactive_resume_matches_full_replay(self):
        from unittest.mock import patch
        from social_sim.rpg_encounter import main

        with tempfile.TemporaryDirectory() as tmp:
            save, out = Path(tmp) / "save.json", Path(tmp) / "out.json"
            with patch("builtins.input", side_effect=["oops", "investigate", "done"]):
                main(["--interactive", "--character", "researcher", "--save", str(save)])
            self.assertEqual(load_state(save).round, 1)
            main(["--resume", str(save), "--script", "wait,talk:security", "--output", str(out)])
            expected = play_encounter(self._record(), SAMPLE_CHARACTERS["researcher"],
                                      ["investigate", "wait", "talk:security"])
            self.assertEqual(json.loads(out.read_text()), expected)
            payload = json.loads(save.read_text())
            payload["encounter_version"] = 999
            save.write_text(json.dumps(payload))
            with self.assertRaises(ValueError):
                load_state(save)


if __name__ == "__main__":
    unittest.main()
