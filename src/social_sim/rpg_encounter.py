"""#1349 — minimum tabletop rules and a digital encounter that consumes the #1348 contract.

The tabletop core is the minimum playable slice of the RPG, stated with the existing author
decisions (#22 skills, #25 2d6 checks, the 6/8/10/12/14 difficulty ladder):

* six attributes ``FIT REF INT CHA CYB PSY`` on 3..18 with a human modifier band −3..+3;
* a trained skill is level 0..4 (+0..+4); an untrained permitted attempt is −1; a
  trained-only attempt is BLOCKED (#22);
* a check is ``2d6 + attribute modifier + skill level`` against a difficulty.

The digital encounter does **not** start a second ABSS engine: it takes a #1348 experiment
record (``discourse-and-network-1348`` v1) as its world state and resolves the player's
actions with the same check above. It is deterministic for a seed and can be saved/loaded.
All characters and the scene are **synthetic and noncanonical**.

Run::

    python -m social_sim.discourse_experiment --seed 7 --steps 4 --output /tmp/abss.json
    python -m social_sim.rpg_encounter --record /tmp/abss.json --seed 7 \
        --script "talk:jobs,talk:rights,talk:security,talk:growth" --log
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping, Sequence

from .discourse_experiment import ANTAGONISMS, DEMANDS, EXPERIMENT, EXPERIMENT_VERSION, SIGNIFIER

__all__ = [
    "ATTRIBUTES",
    "DIFFICULTIES",
    "ENCOUNTER",
    "ENCOUNTER_VERSION",
    "SAMPLE_CHARACTERS",
    "Character",
    "CheckResult",
    "EncounterState",
    "attribute_modifier",
    "skill_modifier",
    "resolve_check",
    "totals_by_roll",
    "start_encounter",
    "play_turn",
    "play_encounter",
    "save_state",
    "load_state",
    "render_log",
    "main",
]

ENCOUNTER = "night-shift-committee-1349"
ENCOUNTER_VERSION = 1

ATTRIBUTES: tuple[str, ...] = ("FIT", "REF", "INT", "CHA", "CYB", "PSY")

#: The #25 / WN-core ladder.
DIFFICULTIES: dict[str, int] = {"easy": 6, "everyday": 8, "tough": 10, "hard": 12, "extreme": 14}

#: The difficulty of the encounter's Talk check (one stated choice for the sample scene).
TALK_DIFFICULTY = DIFFICULTIES["tough"]


def attribute_modifier(score: int) -> int:
    """Human modifier band for an attribute on 3..18 — bounded to −3..+3."""
    if not 3 <= score <= 18:
        raise ValueError(f"attribute score must be in 3..18, got {score!r}")
    if score <= 4:
        return -3
    if score <= 6:
        return -2
    if score <= 8:
        return -1
    if score <= 12:
        return 0
    if score <= 14:
        return 1
    if score <= 16:
        return 2
    return 3


@dataclass
class Character:
    """A sample character sheet (synthetic, noncanonical)."""

    name: str
    abilities: dict[str, int]
    skills: dict[str, int] = field(default_factory=dict)
    trained_only: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        missing = set(ATTRIBUTES) - set(self.abilities)
        if missing:
            raise ValueError(f"character needs all six attributes; missing {sorted(missing)}")
        for key in ATTRIBUTES:
            value = self.abilities[key]
            if not isinstance(value, int) or not 3 <= value <= 18:
                raise ValueError(f"attribute {key} must be an int on 3..18, got {value!r}")
        for skill, level in self.skills.items():
            if not isinstance(level, int) or not 0 <= level <= 4:
                raise ValueError(f"skill {skill!r} level must be 0..4, got {level!r}")
            if skill in self.trained_only:
                raise ValueError(f"skill {skill!r} is trained-only but has a level")

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "abilities": dict(self.abilities),
                "skills": dict(self.skills), "trained_only": list(self.trained_only)}

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> "Character":
        return cls(str(payload["name"]), dict(payload["abilities"]), dict(payload.get("skills") or {}),
                   tuple(payload.get("trained_only") or ()))


#: Three sample characters (noncanonical, synthetic): a detective, a vendor, a researcher.
SAMPLE_CHARACTERS: dict[str, Character] = {
    "detective": Character(
        "detective (sample, noncanonical)",
        {"FIT": 10, "REF": 11, "INT": 13, "CHA": 12, "CYB": 8, "PSY": 12},
        {"Talk": 2, "Notice": 2, "Connect": 1},
    ),
    "vendor": Character(
        "vendor (sample, noncanonical)",
        {"FIT": 9, "REF": 10, "INT": 11, "CHA": 14, "CYB": 7, "PSY": 11},
        {"Talk": 3, "Trade": 2, "Notice": 1},
    ),
    "researcher": Character(
        "researcher (sample, noncanonical)",
        {"FIT": 8, "REF": 9, "INT": 14, "CHA": 10, "CYB": 10, "PSY": 13},
        {"Science": 3, "Notice": 2, "Talk": 1},
    ),
}


def skill_modifier(character: Character, skill: str) -> int | None:
    """Skill level, −1 when untrained and permitted, or ``None`` when blocked (#22)."""
    if skill in character.skills:
        return character.skills[skill]
    if skill in character.trained_only:
        return None
    return -1


@dataclass(frozen=True)
class CheckResult:
    ability: str
    skill: str
    difficulty: int
    roll: int
    attribute_modifier: int
    skill_modifier: int
    total: int
    success: bool
    blocked: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "ability": self.ability, "skill": self.skill, "difficulty": self.difficulty,
            "roll": self.roll, "attribute_modifier": self.attribute_modifier,
            "skill_modifier": self.skill_modifier, "total": self.total,
            "success": self.success, "blocked": self.blocked,
        }


def resolve_check(character: Character, ability: str, skill: str, difficulty: int, rng: random.Random) -> CheckResult:
    """2d6 + attribute modifier + skill level against a difficulty (#25 / WN core)."""
    if ability not in ATTRIBUTES:
        raise ValueError(f"unknown ability {ability!r}")
    modifier = attribute_modifier(character.abilities[ability])
    skill_mod = skill_modifier(character, skill)
    if skill_mod is None:
        return CheckResult(ability, skill, difficulty, 0, modifier, 0, 0, False, blocked=True)
    roll = rng.randint(1, 6) + rng.randint(1, 6)
    total = roll + modifier + skill_mod
    return CheckResult(ability, skill, difficulty, roll, modifier, skill_mod, total, total >= difficulty)


def totals_by_roll(character: Character, ability: str, skill: str) -> dict[int, int]:
    """The tabletop reference: what each 2d6 face gives for this character and check.

    A test compares every value to :func:`resolve_check`, which is the tabletop↔digital
    agreement check for the resolution rule.
    """
    modifier = attribute_modifier(character.abilities[ability])
    skill_mod = skill_modifier(character, skill)
    if skill_mod is None:
        raise ValueError("a blocked check has no totals")
    return {roll: roll + modifier + skill_mod for roll in range(2, 13)}


@dataclass
class EncounterState:
    seed: int = 7
    round: int = 0
    chain: list[str] = field(default_factory=list)
    log: list[dict[str, Any]] = field(default_factory=list)
    finished: bool = False
    outcome: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {"seed": self.seed, "round": self.round, "chain": list(self.chain),
                "log": list(self.log), "finished": self.finished, "outcome": self.outcome}

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> "EncounterState":
        return cls(seed=int(payload["seed"]), round=int(payload["round"]),
                   chain=list(payload["chain"]), log=list(payload["log"]),
                   finished=bool(payload["finished"]), outcome=str(payload["outcome"]))


def start_encounter(record: Mapping[str, Any], seed: int = 7) -> EncounterState:
    """Take the world state from a #1348 experiment record (the documented contract)."""
    if record.get("experiment") != EXPERIMENT or record.get("experiment_version") != EXPERIMENT_VERSION:
        raise ValueError("not a discourse-and-network-1348 v1 experiment record")
    summary = record.get("summary") or {}
    if "demands_in_chain" not in summary:
        raise ValueError("the #1348 record has no summary.demands_in_chain")
    return EncounterState(seed=seed, chain=list(summary["demands_in_chain"]))


def _parse_action(action: str) -> tuple[str, str]:
    if action == "wait":
        return "wait", ""
    if action.startswith("talk:"):
        demand = action[len("talk:"):].strip()
        if demand not in DEMANDS:
            raise ValueError(f"unknown demand {demand!r}; known: {DEMANDS}")
        return "talk", demand
    raise ValueError(f"unknown action {action!r}; use talk:<demand> or wait")


def play_turn(state: EncounterState, character: Character, action: str) -> dict[str, Any]:
    """Resolve one action of the digital encounter (a tabletop check when it is a Talk action)."""
    kind, demand = _parse_action(action)
    state.round += 1
    entry: dict[str, Any] = {"round": state.round, "action": action}
    if kind == "talk":
        rng = random.Random(f"{state.seed}:{state.round}:{action}")
        result = resolve_check(character, "CHA", "Talk", TALK_DIFFICULTY, rng)
        entry["check"] = result.to_dict()
        if result.success and demand not in state.chain:
            state.chain.append(demand)
            entry["effect"] = f"linked:{demand}"
        elif result.success:
            entry["effect"] = "already_linked"
        else:
            entry["effect"] = "no_change"
    else:
        entry["effect"] = "wait"

    if set(DEMANDS) <= set(state.chain):
        state.finished = True
        state.outcome = "shared-meaning"
    state.log.append(entry)
    return entry


def play_encounter(record: Mapping[str, Any], character: Character, script: Sequence[str],
                   seed: int = 7) -> dict[str, Any]:
    """Play the scripted encounter on a #1348 record and return a JSON-safe transcript."""
    state = start_encounter(record, seed=seed)
    for action in script:
        if state.finished:
            break
        play_turn(state, character, action)
    if not state.finished:
        state.outcome = "partial" if len(state.chain) >= 2 else "split"
    transcript = {
        "encounter": ENCOUNTER,
        "encounter_version": ENCOUNTER_VERSION,
        "seed": seed,
        "character": character.to_dict(),
        "starting_chain": list((record.get("summary") or {}).get("demands_in_chain") or []),
        "chain": list(state.chain),
        "rounds": list(state.log),
        "outcome": state.outcome,
        "antagonism_pairs": [list(pair) for pair in ANTAGONISMS],
    }
    transcript["digest"] = hashlib.sha256(
        json.dumps(transcript, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    return transcript


def save_state(state: EncounterState, path: str | Path) -> None:
    Path(path).write_text(json.dumps(state.to_dict(), indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_state(path: str | Path) -> EncounterState:
    return EncounterState.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def render_log(transcript: Mapping[str, Any]) -> str:
    lines = [f"# {transcript['encounter']} v{transcript['encounter_version']} seed={transcript['seed']} "
             f"character={transcript['character']['name']} outcome={transcript['outcome']}"]
    for entry in transcript["rounds"]:
        check = entry.get("check")
        detail = ""
        if check:
            detail = (f" 2d6={check['roll']} +{check['attribute_modifier']}+{check['skill_modifier']}"
                      f" = {check['total']} vs {check['difficulty']} -> {'OK' if check['success'] else 'FAIL'}")
        lines.append(f"round {entry['round']:>2} {entry['action']}{detail}  [{entry.get('effect', '')}]")
    lines.append("chain: " + " → ".join(transcript["chain"]))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, help="#1348 experiment record JSON")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--character", choices=sorted(SAMPLE_CHARACTERS), default="detective")
    parser.add_argument("--script", default="talk:jobs,wait,talk:rights,talk:security",
                        help="comma-separated actions: talk:<demand> or wait")
    parser.add_argument("--log", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)

    if args.record is not None:
        record = json.loads(args.record.read_text(encoding="utf-8"))
    else:
        from .discourse_experiment import run_experiment

        record = run_experiment(seed=args.seed, steps=4)

    character = SAMPLE_CHARACTERS[args.character]
    script = [item.strip() for item in args.script.split(",") if item.strip()]
    transcript = play_encounter(record, character, script, seed=args.seed)

    if args.output:
        args.output.write_text(json.dumps(transcript, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                               encoding="utf-8")
        print(f"wrote {args.output} (outcome {transcript['outcome']}, digest {transcript['digest'][:12]})")
    elif args.log:
        print(render_log(transcript))
    else:
        print(json.dumps(transcript, indent=2, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
