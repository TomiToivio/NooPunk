"""The Discourse-Theoretical Knot as a small cyberpunk strategy game (#1358).

*Who owns the night shift?* — Helsinki, 2045. A blackout is coming. The player is the
Grid Workers' Cooperative. Each turn the player makes one **public move** (links a demand
to the meaning of "safe AI": jobs, neighbourhood power or lab oversight) and one
**infrastructure move** (bargain for the locked substation, reroute the compute cluster, or
cut a deal with a lab). An automated dispatcher sheds residential load to protect a
hospital; alliances form and split; after six turns a city vote and a grid report say who
won the mandate, who actually controls the cluster and whose lights stayed on.

Theoretical mapping (the rules are our *experimental interpretation*, not a claim about
the world — see `docs/simulator/KNOT_GAME_1358.md`):

* **Laclau** — `safety_chain` is the chain of equivalence: demands linked to one signifier
  ("safe AI"). Allies are the coalition; a blackout tests whether the chain kept its
  promises (a missing demand = an ally walking out).
* **DeLanda** — a mandate alone does not transfer control: `reroute_compute` needs the east
  substation (access rights) *and* an ally (operators/power). A blocked action is recorded,
  not silently dropped.
* **Deleuze & Guattari** — `reroute_compute` is deterritorialisation from the incumbent lab
  and reterritorialisation onto the cooperative's grid; a deal with a lab stabilises
  another dependency instead.
* **Carpentier** — the same `safety_chain` is tested against the material grid: the
  meaning of safety and the substation state shape each other (the Knot works both ways).

The game is deterministic: the event stream is a function of `(seed, rules_version,
script, coop_veto)`.  Every event is `simulated`; every actor and resource is synthetic.

Run it::

    python -m social_sim.knot_game --seed 7 --script "jobs+bargain,neighbourhood_power+reroute,lab_oversight+reroute,neighbourhood_power+reroute,neighbourhood_power+reroute,lab_oversight+reroute"
    python -m social_sim.knot_game --seed 7 --script "..." --json knot-run.json
    python -m social_sim.knot_game --seed 7 --script "..." --no-veto   # counterfactual
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from dataclasses import dataclass, field

RULES_VERSION = "knot-game-v1"
TURNS = 6

DEMANDS = ("jobs", "neighbourhood_power", "lab_oversight")
INFRA_ACTIONS = ("bargain_substation", "reroute_compute", "deal_with_lab")
LABS = ("lab_north", "lab_south")

#: How much trust a *new* demand link adds to each faction.
DEMAND_TRUST = {
    "jobs": {"mesh": 20, "city": 5},
    "neighbourhood_power": {"mesh": 20, "city": 15},
    "lab_oversight": {"city": 30, "mesh": 5},
}
#: The demand each ally expects to see in the chain once a blackout makes the stakes real.
SIGNATURE_DEMAND = {"mesh": "neighbourhood_power", "city": "lab_oversight"}
JOIN_THRESHOLD = 50
LEAVE_THRESHOLD = 25

#: Residential load the dispatcher sheds on a surge turn (it protects the hospital first).
SURGE_TURNS = (3, 5)
SURGE_SHED = 30

#: The vote: the cooperative's own bloc plus whichever factions are in the coalition.
VOTE_WEIGHTS = {"coop": 30, "mesh": 25, "city": 30}
LABS_BLOC = 15


def _event(state: "GameState", *, actor: str, action: str, rule: str, demand: str = "",
           resource: str = "", before: dict | None = None, after: dict | None = None,
           detail: str = "") -> dict:
    """Append one event in the shared event format (see docs) and return it."""
    payload = {
        "seq": len(state.events),
        "seed": state.seed,
        "rules_version": state.rules_version,
        "turn": state.turn,
        "actor": actor,
        "action": action,
        "demand": demand,
        "resource": resource,
        "before": before or {},
        "after": after or {},
        "rule": rule,
        "detail": detail,
    }
    blob = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    payload["event_id"] = "knot-" + hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]
    state.events.append(payload)
    return payload


@dataclass
class GameState:
    """Everything the game remembers. JSON-safe through to_dict/from_dict."""

    seed: int = 7
    rules_version: str = RULES_VERSION
    turn: int = 0
    safety_chain: list[str] = field(default_factory=list)
    salience: dict[str, int] = field(default_factory=dict)
    trust: dict[str, int] = field(default_factory=lambda: {"mesh": 30, "city": 20})
    allies: list[str] = field(default_factory=lambda: ["coop"])
    substations: dict[str, str] = field(
        default_factory=lambda: {"south": "coop", "north": "lab_north", "east": "locked"}
    )
    cluster_control: str = "lab_north"
    power: dict[str, int] = field(default_factory=lambda: {"residential": 100, "hospital": 100})
    outages: list[dict] = field(default_factory=list)
    deals: list[str] = field(default_factory=list)
    coop_veto: bool = True
    events: list[dict] = field(default_factory=list)

    def to_dict(self, *, events: bool = True) -> dict:
        out = {
            "seed": self.seed,
            "rules_version": self.rules_version,
            "turn": self.turn,
            "safety_chain": list(self.safety_chain),
            "salience": dict(self.salience),
            "trust": dict(self.trust),
            "allies": list(self.allies),
            "substations": dict(self.substations),
            "cluster_control": self.cluster_control,
            "power": dict(self.power),
            "outages": copy.deepcopy(self.outages),
            "deals": list(self.deals),
            "coop_veto": self.coop_veto,
        }
        if events:
            out["events"] = copy.deepcopy(self.events)
        return out

    @classmethod
    def from_dict(cls, payload: dict) -> "GameState":
        return cls(
            seed=int(payload.get("seed", 7)),
            rules_version=str(payload.get("rules_version", RULES_VERSION)),
            turn=int(payload.get("turn", 0)),
            safety_chain=list(payload.get("safety_chain", [])),
            salience={k: int(v) for k, v in (payload.get("salience") or {}).items()},
            trust={k: int(v) for k, v in (payload.get("trust") or {}).items()},
            allies=list(payload.get("allies", ["coop"])),
            substations=dict(payload.get("substations") or {}),
            cluster_control=str(payload.get("cluster_control", "lab_north")),
            power={k: int(v) for k, v in (payload.get("power") or {}).items()},
            outages=list(payload.get("outages") or []),
            deals=list(payload.get("deals") or []),
            coop_veto=bool(payload.get("coop_veto", True)),
            events=list(payload.get("events") or []),
        )


# --------------------------------------------------------------------------- #
# Coalition membership
# --------------------------------------------------------------------------- #

def _change_trust(state: GameState, faction: str, delta: int) -> None:
    state.trust[faction] = max(0, min(100, state.trust.get(faction, 0) + delta))


def _update_membership(state: GameState, cause: str) -> None:
    """Join at JOIN_THRESHOLD, walk out below LEAVE_THRESHOLD; both emit events."""
    for faction in ("mesh", "city"):
        value = state.trust.get(faction, 0)
        if value >= JOIN_THRESHOLD and faction not in state.allies:
            state.allies.append(faction)
            state.allies.sort(key=["coop", "mesh", "city"].index)
            _event(state, actor=faction, action="join_coalition", rule="coalition.join",
                   demand="", resource="coalition",
                   before={"allies": [a for a in state.allies if a != faction]},
                   after={"allies": list(state.allies)},
                   detail=f"{faction} joins the coalition ({cause}); trust={value}")
        elif value < LEAVE_THRESHOLD and faction in state.allies:
            state.allies.remove(faction)
            _event(state, actor=faction, action="walk_out", rule="coalition.walkout",
                   demand="", resource="coalition",
                   before={"allies": list(state.allies) + [faction]},
                   after={"allies": list(state.allies)},
                   detail=f"{faction} walks out ({cause}); trust={value}")


# --------------------------------------------------------------------------- #
# The three move types
# --------------------------------------------------------------------------- #

def public_move(state: GameState, demand: str) -> None:
    """Link one demand to the meaning of "safe AI" (Laclau: articulation)."""
    if demand not in DEMANDS:
        raise ValueError(f"unknown demand {demand!r}; known: {DEMANDS}")
    before = {"safety_chain": list(state.safety_chain), "trust": dict(state.trust)}
    fresh = demand not in state.safety_chain
    if fresh:
        state.safety_chain.append(demand)
    # A new link is the full trust block; a repeated link only adds salience (it restates
    # the chain without buying new trust — which is what lets a blackout test the alliance).
    state.salience[demand] = state.salience.get(demand, 0) + 1
    if fresh:
        for faction, delta in DEMAND_TRUST[demand].items():
            _change_trust(state, faction, delta)
    _event(
        state, actor="coop", action="link_demand", rule="articulation.link_demand",
        demand=demand, resource="safety_chain",
        before=before,
        after={"safety_chain": list(state.safety_chain), "trust": dict(state.trust),
               "salience": dict(state.salience)},
        detail=("new link: " if fresh else "reinforced link: ")
        + f'"safe AI" now = {", ".join(state.safety_chain)}',
    )
    _update_membership(state, "link_demand")


def infra_move(state: GameState, action: str, lab: str = "lab_north") -> None:
    """One infrastructure move: bargain, reroute, or cut a deal with a lab."""
    if action not in INFRA_ACTIONS:
        raise ValueError(f"unknown infrastructure move {action!r}; known: {INFRA_ACTIONS}")
    if lab not in LABS:
        raise ValueError(f"unknown lab {lab!r}; known: {LABS}")

    if action == "bargain_substation":
        if state.substations.get("east") != "locked":
            _event(state, actor="coop", action="bargain_substation", rule="capacity.already_owned",
                   resource="substation.east", before={"substation.east": state.substations.get("east")},
                   after={"substation.east": state.substations.get("east")},
                   detail="blocked: the east substation is no longer locked")
        elif not any(a in ("mesh", "city") for a in state.allies):
            _event(state, actor="coop", action="bargain_substation", rule="capacity.requires_ally",
                   resource="substation.east", before={"substation.east": "locked"},
                   after={"substation.east": "locked"},
                   detail="blocked: no ally stands behind the bargain")
        else:
            state.substations["east"] = "coop"
            _event(state, actor="coop", action="bargain_substation", rule="capacity.ally_opens_substation",
                   resource="substation.east", before={"substation.east": "locked"},
                   after={"substation.east": "coop"},
                   detail="the coalition opens the locked east substation")

    elif action == "reroute_compute":
        if state.cluster_control == "coop":
            _event(state, actor="coop", action="reroute_compute", rule="capacity.already_controlled",
                   resource="cluster", before={"cluster_control": "coop"},
                   after={"cluster_control": "coop"}, detail="the cluster is already rerouted")
        elif state.substations.get("east") != "coop":
            _event(state, actor="coop", action="reroute_compute", rule="capacity.requires_access",
                   resource="cluster", before={"cluster_control": state.cluster_control},
                   after={"cluster_control": state.cluster_control},
                   detail="blocked: the cooperative has no access right to the east feeder")
        elif not any(a in ("mesh", "city") for a in state.allies):
            _event(state, actor="coop", action="reroute_compute", rule="capacity.requires_ally",
                   resource="cluster", before={"cluster_control": state.cluster_control},
                   after={"cluster_control": state.cluster_control},
                   detail="blocked: nobody is behind the reroute")
        else:
            before = state.cluster_control
            state.cluster_control = "coop"
            _event(state, actor="coop", action="reroute_compute", rule="deterritorialisation.reroute",
                   resource="cluster", before={"cluster_control": before},
                   after={"cluster_control": "coop"},
                   detail="compute is rerouted onto the cooperative's grid (new dependency)")

    elif action == "deal_with_lab":
        state.deals.append(lab)
        _event(state, actor="coop", action="deal_with_lab", rule="deal.cut_with_lab",
               resource="cluster", before={"deals": state.deals[:-1]}, after={"deals": list(state.deals)},
               detail=f"the cooperative cuts a deal with {lab}")
        if "lab_oversight" in state.safety_chain:
            _change_trust(state, "city", -30)
            _event(state, actor="city", action="trust_change", rule="coalition.betrayal",
                   demand="lab_oversight", resource="trust.city",
                   before={"trust.city": state.trust["city"] + 30},
                   after={"trust.city": state.trust["city"]},
                   detail="the city calls the deal a betrayal of the oversight demand")
            _update_membership(state, "deal_with_lab")


# --------------------------------------------------------------------------- #
# Automated players: the dispatcher rule and the lab transfer request
# --------------------------------------------------------------------------- #

def dispatcher_phase(state: GameState) -> None:
    """The dispatcher's own rule: on a surge turn, shed residential load; protect the hospital."""
    if state.turn not in SURGE_TURNS:
        return
    before = state.power["residential"]
    state.power["residential"] = max(0, before - SURGE_SHED)
    state.outages.append({"turn": state.turn, "shed": "residential",
                          "units": before - state.power["residential"], "protected": "hospital"})
    _event(
        state, actor="dispatcher", action="shed_load", rule="dispatcher.protect_hospital",
        resource="power.residential",
        before={"power.residential": before}, after={"power.residential": state.power["residential"]},
        detail="the dispatcher sheds residential load to protect the hospital",
    )
    # The blackout tests the chain: an ally whose own demand is not in it walks out.
    for faction in ("mesh", "city"):
        if faction in state.allies and SIGNATURE_DEMAND[faction] not in state.safety_chain:
            _change_trust(state, faction, -SURGE_SHED)
            _event(state, actor=faction, action="trust_change", rule="coalition.blackout_test",
                   demand=SIGNATURE_DEMAND[faction], resource=f"trust.{faction}",
                   before={"trust." + faction: state.trust[faction] + SURGE_SHED},
                   after={"trust." + faction: state.trust[faction]},
                   detail=f'"safe AI" did not promise {SIGNATURE_DEMAND[faction]}; '
                          f"the lights went out and {faction} holds it against the coalition")
    _update_membership(state, "blackout")


def lab_transfer_phase(state: GameState) -> None:
    """The incumbent lab asks for the locked east foster. The cooperative may veto the transfer."""
    if state.substations.get("east") != "locked" or state.cluster_control != "lab_north":
        return
    if state.coop_veto:
        _event(state, actor="lab_north", action="transfer_request", rule="veto.operator",
               resource="substation.east", before={"substation.east": "locked"},
               after={"substation.east": "locked"},
               detail="blocked: the cooperative's operator vetoes the transfer of the east feeder")
    else:
        state.substations["east"] = "lab_north"
        _event(state, actor="lab_north", action="transfer", rule="transfer.executes",
               resource="substation.east", before={"substation.east": "locked"},
               after={"substation.east": "lab_north"},
               detail="the east feeder transfers to the incumbent lab (no veto rule)")


# --------------------------------------------------------------------------- #
# Turns, vote, report
# --------------------------------------------------------------------------- #

def play_turn(state: GameState, public: str, infra: str, lab: str = "lab_north") -> None:
    """One turn = public move → infrastructure move → dispatcher → lab transfer request."""
    if state.turn >= TURNS:
        raise ValueError(f"the run already has {TURNS} turns")
    state.turn += 1
    public_move(state, public)
    infra_move(state, infra, lab)
    dispatcher_phase(state)
    lab_transfer_phase(state)


def vote(state: GameState) -> dict:
    """Who won the city mandate: the cooperative bloc (its allies) against the labs' bloc."""
    coalition_votes = sum(VOTE_WEIGHTS[f] for f in state.allies if f in VOTE_WEIGHTS)
    winner = "coop" if coalition_votes > 50 else "lab_north"
    return {
        "coalition_votes": coalition_votes,
        "labs_bloc": 100 - coalition_votes,
        "winner": winner,
        "allies": list(state.allies),
    }


def grid_report(state: GameState, vote_result: dict | None = None) -> dict:
    """The outcome: mandate winner, effective cluster control, neighbourhood outages."""
    v = vote_result or vote(state)
    return {
        "vote": v,
        "mandate_winner": v["winner"],
        "cluster_control": state.cluster_control,
        "mandate_without_machines": v["winner"] == "coop" and state.cluster_control != "coop",
        "outages": copy.deepcopy(state.outages),
        "residential_power": state.power["residential"],
        "hospital_power": state.power["hospital"],
        "safety_chain": list(state.safety_chain),
        "allies": list(state.allies),
        "deals": list(state.deals),
    }


def recap_text(state: GameState) -> str:
    """A readable recap: who won the mandate, who controls the cluster, whose lights stayed on."""
    report = grid_report(state)
    lines = [
        f"WHO OWNS THE NIGHT SHIFT? — seed {state.seed}, {RULES_VERSION}",
        f"safe AI = {', '.join(state.safety_chain) or '(nothing linked yet)'}",
        f"coalition: {', '.join(state.allies)} "
        f"({report['vote']['coalition_votes']} / 100 votes)",
        f"vote: {report['mandate_winner']} won the mandate "
        f"({report['vote']['coalition_votes']}–{report['vote']['labs_bloc']})",
        f"cluster control: {report['cluster_control']}",
    ]
    if report["outages"]:
        turns = ", ".join(str(o["turn"]) for o in report["outages"])
        lines.append(
            f"lights: residential load was shed on turn(s) {turns}; "
            f"the hospital stayed on (residential {report['residential_power']} %)"
        )
    else:
        lines.append("lights: nobody lost power")
    if report["mandate_without_machines"]:
        lines.append("the cooperative won the vote — and the machines refused to switch over.")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Scripts, records and replay
# --------------------------------------------------------------------------- #

def parse_script(script: str) -> list[tuple[str, str]]:
    """Parse ``"jobs+bargain_substation,lab_oversight+reroute_compute,..."`` into turns."""
    turns: list[tuple[str, str]] = []
    for raw in script.split(","):
        raw = raw.strip()
        if not raw:
            continue
        if "+" not in raw:
            raise ValueError(f"bad turn {raw!r}: expected <demand>+<infra>")
        public, infra = (part.strip() for part in raw.split("+", 1))
        turns.append((public, infra))
    return turns


def run_game(seed: int = 7, script: str | list[tuple[str, str]] | tuple[tuple[str, str], ...] = (),
             *, coop_veto: bool = True, lab: str = "lab_north") -> dict:
    """Run a full game from a scripted list of turns; return a JSON-safe record."""
    turns = parse_script(script) if isinstance(script, str) else list(script)
    if len(turns) != TURNS:
        raise ValueError(f"a game needs exactly {TURNS} turns; got {len(turns)}")
    state = GameState(seed=seed, coop_veto=coop_veto)
    snapshots: list[dict] = []
    for public, infra in turns:
        snapshots.append(state.to_dict(events=False))  # state *before* this turn's moves
        play_turn(state, public, infra, lab)
    report = grid_report(state)
    return {
        "game": "who-owns-the-night-shift",
        "rules_version": RULES_VERSION,
        "seed": seed,
        "coop_veto": coop_veto,
        "script": [[p, i] for p, i in turns],
        "turns": snapshots,
        "events": [dict(e) for e in state.events],
        "final_state": state.to_dict(events=False),
        "report": report,
        "recap": recap_text(state),
        "event_digest": event_digest(state.events),
    }


def event_digest(events: list[dict]) -> str:
    """Stable digest of an event stream (same seed + rules + script → same digest)."""
    blob = json.dumps(events, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def replay_from(record: dict, turn: int, public: str, infra: str, *, lab: str = "lab_north") -> dict:
    """Replay one turn differently: start from the state before ``turn`` (1-indexed),
    play the alternative move there, then continue the original script."""
    if not 1 <= turn <= TURNS:
        raise ValueError(f"turn must be 1..{TURNS}")
    state = GameState.from_dict(record["turns"][turn - 1])
    script = [tuple(x) for x in record["script"]]
    alt = [list(t) for t in script]
    alt[turn - 1] = [public, infra]
    for i, (p, a) in enumerate(alt):
        if i < turn - 1:
            continue
        play_turn(state, p, a, lab)
    return {
        "replay_of": record.get("seed"),
        "from_turn": turn,
        "changed_to": [public, infra],
        "script": alt,
        "events": [dict(e) for e in state.events],
        "report": grid_report(state),
        "recap": recap_text(state),
        "final_state": state.to_dict(events=False),
        "event_digest": event_digest(state.events),
    }


def diff_reports(a: dict, b: dict) -> dict:
    """First turn where two runs (same seed) diverge and the outcome differences."""
    ea = [e for e in a["events"]]
    eb = [e for e in b["events"]]
    first = None
    for x, y in zip(ea, eb):
        if x != y:
            first = x["turn"]
            break
    ra, rb = a["report"], b["report"]
    return {
        "first_divergent_turn": first,
        "vote_differs": (ra["vote"]["coalition_votes"] != rb["vote"]["coalition_votes"]),
        "mandate_winner": [ra["mandate_winner"], rb["mandate_winner"]],
        "cluster_control": [ra["cluster_control"], rb["cluster_control"]],
        "outages": [len(ra["outages"]), len(rb["outages"])],
        "allies": [ra["allies"], rb["allies"]],
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def _interactive(seed: int, coop_veto: bool) -> dict:
    state = GameState(seed=seed, coop_veto=coop_veto)
    turns: list[tuple[str, str]] = []
    for t in range(1, TURNS + 1):
        print(f"\n— turn {t}/{TURNS} — safe AI = {', '.join(state.safety_chain) or '(nothing yet)'}; "
              f"coalition: {', '.join(state.allies)}; cluster: {state.cluster_control}")
        print("public move: 1=jobs 2=neighbourhood_power 3=lab_oversight")
        public = DEMANDS[max(0, int(input("public move [1-3]: ").strip() or "1") - 1)]
        print("infra move: 1=bargain_substation 2=reroute_compute 3=deal_with_lab")
        infra = INFRA_ACTIONS[max(0, int(input("infra move [1-3]: ").strip() or "1") - 1)]
        turns.append((public, infra))
        play_turn(state, public, infra)
        for e in state.events[-6:]:
            print(f"  [{e['turn']}] {e['actor']} · {e['action']} · {e['rule']} — {e['detail']}")
    print("\n" + recap_text(state))
    return {"script": [[p, i] for p, i in turns], "report": grid_report(state)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--script", default="",
                        help="comma-separated '<demand>+<infra>' for six turns; omit for interactive play")
    parser.add_argument("--no-veto", action="store_true", help="counterfactual: no cooperative veto rule")
    parser.add_argument("--json", dest="json_path", default="", help="write the full run record here")
    parser.add_argument("--replay-turn", type=int, default=0,
                        help="replay the given turn with --replay-public/--replay-infra")
    parser.add_argument("--replay-public", default="")
    parser.add_argument("--replay-infra", default="")
    args = parser.parse_args(argv)

    if args.script:
        record = run_game(args.seed, args.script, coop_veto=not args.no_veto)
    elif args.json_path:
        record = None
    else:
        _interactive(args.seed, coop_veto=not args.no_veto)
        return 0

    if record is not None and args.replay_turn:
        alt = replay_from(record, args.replay_turn, args.replay_public, args.replay_infra)
        print(alt["recap"])
        if args.json_path:
            with open(args.json_path, "w", encoding="utf-8") as fh:
                json.dump({"record": record, "replay": alt}, fh, indent=2, ensure_ascii=False)
            print(f"wrote {args.json_path}")
        return 0

    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as fh:
            json.dump(record, fh, indent=2, ensure_ascii=False)
    if record is not None:
        print(record["recap"])
        print(f"\n{len(record['events'])} events · digest {record['event_digest'][:16]}…")
        if args.json_path:
            print(f"wrote {args.json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
