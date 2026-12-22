"""Tests for the #1358 "Who owns the night shift?" knot game.

The game is deterministic: the event stream is a function of (seed, rules_version, script,
coop_veto). These tests pin the pieces the issue's "Done when" list asks for: a playable
six-turn run, two viable strategies with different outcomes, a seeded event log, a readable
recap, blocked actions that resolve explicitly, the blackout split and the veto counterfactual.
"""

from __future__ import annotations

import pytest

from social_sim.knot_game import (
    DEMANDS,
    INFRA_ACTIONS,
    RULES_VERSION,
    TURNS,
    GameState,
    diff_reports,
    event_digest,
    grid_report,
    parse_script,
    public_move,
    recap_text,
    replay_from,
    run_game,
    vote,
)

# A broad coalition: every demand linked, the substation bargained and the cluster rerouted.
BROAD = (
    "jobs+bargain_substation,"
    "neighbourhood_power+reroute_compute,"
    "lab_oversight+reroute_compute,"
    "neighbourhood_power+reroute_compute,"
    "neighbourhood_power+reroute_compute,"
    "lab_oversight+reroute_compute"
)
# A narrow jobs-only line: the coalition never promises neighbourhood power.
JOBS_ONLY = (
    "jobs+bargain_substation,"
    "jobs+reroute_compute,"
    "jobs+reroute_compute,"
    "jobs+reroute_compute,"
    "jobs+reroute_compute,"
    "jobs+reroute_compute"
)
# The veto experiment script: turn 1 leaves the east substation locked, then bargains for it.
VETO_SCRIPT = (
    "lab_oversight+reroute_compute,"
    "jobs+bargain_substation,"
    "neighbourhood_power+reroute_compute,"
    "neighbourhood_power+reroute_compute,"
    "neighbourhood_power+reroute_compute,"
    "neighbourhood_power+reroute_compute"
)


def test_playable_six_turn_run_and_recap():
    record = run_game(7, BROAD)
    assert record["rules_version"] == RULES_VERSION
    assert len(record["turns"]) == TURNS == 6
    assert record["events"]
    assert "coop won the mandate" in record["recap"]
    assert "cluster control: coop" in record["recap"]
    assert "lights:" in record["recap"]


def test_event_format_is_the_shared_format():
    record = run_game(7, BROAD)
    for i, e in enumerate(record["events"]):
        assert e["seq"] == i
        assert e["seed"] == 7
        assert e["rules_version"] == RULES_VERSION
        assert 1 <= e["turn"] <= TURNS
        for key in ("actor", "action", "demand", "resource", "before", "after", "rule"):
            assert key in e
        assert e["rule"], "every event names the rule that fired"
        assert e["event_id"].startswith("knot-")


def test_deterministic_same_seed_same_digest():
    a = run_game(7, BROAD)
    b = run_game(7, BROAD)
    assert a["event_digest"] == b["event_digest"] == event_digest(a["events"])
    assert a["events"] == b["events"]
    # the seed is part of the record, so a different seed is a different log
    c = run_game(8, BROAD)
    assert c["event_digest"] != a["event_digest"]


def test_two_viable_strategies_differ():
    broad = run_game(7, BROAD)
    jobs = run_game(7, JOBS_ONLY)
    ra, rb = broad["report"], jobs["report"]
    assert ra["mandate_winner"] == "coop" and rb["mandate_winner"] == "lab_north"
    assert ra["allies"] == ["coop", "mesh", "city"] and rb["allies"] == ["coop"]
    assert ra["vote"]["coalition_votes"] == 85 and rb["vote"]["coalition_votes"] == 30
    # the blackout split the jobs-only coalition: mesh walks out on turn 3
    walkouts = [e for e in jobs["events"] if e["action"] == "walk_out"]
    assert len(walkouts) == 1 and walkouts[0]["actor"] == "mesh" and walkouts[0]["turn"] == 3
    assert broad["report"]["cluster_control"] == "coop"


def test_blocked_actions_resolve_explicitly():
    # VETO_SCRIPT opens with a reroute_compute before the cooperative holds the east feeder
    record = run_game(7, VETO_SCRIPT)
    blocked = [e for e in record["events"] if "blocked" in e["detail"]]
    assert blocked, "a scripted action that cannot fire must leave a blocked event"
    assert blocked[0]["rule"] == "capacity.requires_access"
    assert all(e["before"] == e["after"] for e in blocked), "a blocked action changes nothing"


def test_blackout_dispatcher_protects_hospital():
    record = run_game(7, BROAD)
    sheds = [e for e in record["events"] if e["action"] == "shed_load"]
    assert [e["turn"] for e in sheds] == [3, 5]
    assert all(e["rule"] == "dispatcher.protect_hospital" for e in sheds)
    report = record["report"]
    assert report["hospital_power"] == 100
    assert report["residential_power"] == 40
    assert [o["turn"] for o in report["outages"]] == [3, 5]


def test_deal_with_lab_betrays_the_oversight_demand():
    state = GameState(seed=7)
    public_move(state, "lab_oversight")
    assert "city" in state.allies
    from social_sim.knot_game import infra_move

    infra_move(state, "deal_with_lab")
    assert "city" not in state.allies
    assert any(e["rule"] == "coalition.betrayal" for e in state.events)
    assert any(e["action"] == "walk_out" and e["actor"] == "city" for e in state.events)


def test_veto_counterfactual_same_seed_script():
    with_veto = run_game(7, VETO_SCRIPT, coop_veto=True)
    without = run_game(7, VETO_SCRIPT, coop_veto=False)
    diff = diff_reports(with_veto, without)
    # the runs diverge at turn 1: the transfer is vetoed / executes
    assert diff["first_divergent_turn"] == 1
    assert diff["mandate_winner"] == ["coop", "coop"]
    assert diff["cluster_control"] == ["coop", "lab_north"]
    assert diff["allies"] == [["coop", "mesh", "city"], ["coop", "mesh", "city"]]
    assert diff["outages"] == [2, 2]
    # how the blocked action resolves is recorded
    veto_ev = [e for e in with_veto["events"] if e["rule"] == "veto.operator"]
    assert veto_ev and "blocked" in veto_ev[0]["detail"]
    assert with_veto["final_state"]["substations"]["east"] == "coop"
    assert without["final_state"]["substations"]["east"] == "lab_north"
    assert with_veto["report"]["mandate_without_machines"] is False
    assert without["report"]["mandate_without_machines"] is True
    assert "refused to switch over" in without["recap"]


def test_replay_from_turn_is_deterministic_and_explicit():
    record = run_game(7, BROAD)
    alt = replay_from(record, 3, "lab_oversight", "deal_with_lab")
    assert alt["from_turn"] == 3
    assert alt["events"]
    assert alt["event_digest"] == replay_from(record, 3, "lab_oversight", "deal_with_lab")["event_digest"]
    assert alt["event_digest"] != record["event_digest"]


def test_script_parser_and_validation():
    assert parse_script("jobs+bargain_substation,lab_oversight+reroute_compute") == [
        ("jobs", "bargain_substation"),
        ("lab_oversight", "reroute_compute"),
    ]
    with pytest.raises(ValueError):
        parse_script("jobs")
    with pytest.raises(ValueError):
        run_game(7, "jobs+bargain_substation")
    with pytest.raises(ValueError):
        public_move(GameState(), "safety")
    with pytest.raises(ValueError):
        from social_sim.knot_game import infra_move

        infra_move(GameState(), "seize_cluster")


def test_vote_and_report_shapes():
    record = run_game(7, BROAD)
    report = record["report"]
    assert set(report) >= {
        "vote", "mandate_winner", "cluster_control", "mandate_without_machines",
        "outages", "residential_power", "hospital_power", "safety_chain", "allies", "deals",
    }
    last = record["turns"][-1]
    assert last["turn"] == 5
    v = vote(GameState(seed=7))
    assert v["winner"] == "lab_north" and v["coalition_votes"] == 30


def test_board_demands_and_infra_are_the_three_declared():
    assert DEMANDS == ("jobs", "neighbourhood_power", "lab_oversight")
    assert INFRA_ACTIONS == ("bargain_substation", "reroute_compute", "deal_with_lab")
    assert "safe AI" in recap_text(GameState())
