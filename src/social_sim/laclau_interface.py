"""Optional read-only, versioned interface to LaclauGPT public-safe aggregates (#1348).

This is the *narrow* contract the #1348 issue asks for: an exported LaclauGPT analysis
aggregate, already reviewed as public-safe, may be read (never written) by the simulation.
What is allowed here is only what a public, permission-reviewed LaclauGPT output could
contain: an actor label, a signifier label, a demand label and a count. No EP24 record, no
identifier, no transcript, no prompt, no credential and no per-document text may appear.

The contract is versioned (``contract``/``contract_version``). A payload that does not match
the contract, that is not marked ``permission.public_safe: true``, or that carries a
forbidden field anywhere, is refused (`InterfaceError`) rather than repaired.

No cross-repository permission inheritance: this module does not read LaclauGPT storage,
does not call the network and does not know any LaclauGPT path. The caller supplies a JSON
file on purpose.

Example::

    python -c "from social_sim.laclau_interface import load_aggregate; print(load_aggregate('data/social_sim/laclau_public_aggregate_synthetic.json')['signifier'])"
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

__all__ = ["CONTRACT", "CONTRACT_VERSION", "FORBIDDEN_KEYS", "InterfaceError", "load_aggregate", "validate_aggregate"]

CONTRACT = "laclau-public-aggregate"
CONTRACT_VERSION = 1

#: Field names that may never appear anywhere in a public-safe aggregate.
FORBIDDEN_KEYS = frozenset({
    "records", "record", "video_id", "video_ids", "transcript", "transcripts", "text",
    "post_text", "prompt", "prompts", "credentials", "credential", "password", "token",
    "private", "private_data", "ep24", "ai26",
})


class InterfaceError(ValueError):
    """The aggregate does not satisfy the public-safe contract; it is refused, not repaired."""


def _all_keys(value: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(value, Mapping):
        for key, inner in value.items():
            keys.add(str(key))
            keys |= _all_keys(inner)
    elif isinstance(value, list):
        for item in value:
            keys |= _all_keys(item)
    return keys


def _require_str(obj: Mapping[str, Any], key: str, where: str) -> str:
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise InterfaceError(f"{where}: {key!r} must be a non-empty string")
    return value.strip()


def validate_aggregate(payload: Mapping[str, Any]) -> dict[str, Any]:
    """Validate one public-safe aggregate and return a normalised copy (read-only)."""
    if not isinstance(payload, Mapping):
        raise InterfaceError("aggregate must be a JSON object")

    if payload.get("contract") != CONTRACT:
        raise InterfaceError(f"contract must be {CONTRACT!r}")
    if payload.get("contract_version") != CONTRACT_VERSION:
        raise InterfaceError(f"contract_version must be {CONTRACT_VERSION}")

    permission = payload.get("permission")
    if not isinstance(permission, Mapping) or permission.get("public_safe") is not True:
        raise InterfaceError("permission.public_safe must be true (public-safe aggregates only)")

    scope = payload.get("scope")
    if not isinstance(scope, Mapping):
        raise InterfaceError("scope must be an object naming the aggregate's dataset/cohort")

    bad = sorted(_all_keys(payload) & FORBIDDEN_KEYS)
    if bad:
        raise InterfaceError(f"forbidden field(s) in a public-safe aggregate: {bad}")

    signifier = payload.get("signifier")
    if not isinstance(signifier, Mapping):
        raise InterfaceError("signifier must be an object {id, label}")
    signifier_id = _require_str(signifier, "id", "signifier")
    signifier_label = _require_str(signifier, "label", "signifier")

    actors_raw = payload.get("actors")
    if not isinstance(actors_raw, list) or not actors_raw:
        raise InterfaceError("actors must be a non-empty list")
    actors: list[dict[str, str]] = []
    seen_actors: set[str] = set()
    for i, raw in enumerate(actors_raw):
        if not isinstance(raw, Mapping):
            raise InterfaceError(f"actors[{i}] must be an object")
        actor_id = _require_str(raw, "id", f"actors[{i}]")
        label = _require_str(raw, "label", f"actors[{i}]")
        kind = raw.get("kind")
        if kind not in ("individual", "organization"):
            raise InterfaceError(f"actors[{i}].kind must be 'individual' or 'organization'")
        if actor_id in seen_actors:
            raise InterfaceError(f"duplicate actor id {actor_id!r}")
        seen_actors.add(actor_id)
        actors.append({"id": actor_id, "label": label, "kind": kind})

    demands_raw = payload.get("demands")
    if not isinstance(demands_raw, list) or not demands_raw:
        raise InterfaceError("demands must be a non-empty list")
    demands: list[dict[str, str]] = []
    seen_demands: set[str] = set()
    for i, raw in enumerate(demands_raw):
        if not isinstance(raw, Mapping):
            raise InterfaceError(f"demands[{i}] must be an object")
        demand_id = _require_str(raw, "id", f"demands[{i}]")
        label = _require_str(raw, "label", f"demands[{i}]")
        if demand_id in seen_demands:
            raise InterfaceError(f"duplicate demand id {demand_id!r}")
        seen_demands.add(demand_id)
        demands.append({"id": demand_id, "label": label})

    links_raw = payload.get("links")
    if not isinstance(links_raw, list):
        raise InterfaceError("links must be a list")
    links: list[dict[str, Any]] = []
    for i, raw in enumerate(links_raw):
        if not isinstance(raw, Mapping):
            raise InterfaceError(f"links[{i}] must be an object")
        actor_id = _require_str(raw, "actor", f"links[{i}]")
        sign = _require_str(raw, "signifier", f"links[{i}]")
        demand_id = _require_str(raw, "demand", f"links[{i}]")
        count = raw.get("count")
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise InterfaceError(f"links[{i}].count must be a non-negative integer")
        if actor_id not in seen_actors:
            raise InterfaceError(f"links[{i}] names an unknown actor {actor_id!r}")
        if demand_id not in seen_demands:
            raise InterfaceError(f"links[{i}] names an unknown demand {demand_id!r}")
        if sign != signifier_id:
            raise InterfaceError(f"links[{i}] names an unknown signifier {sign!r}")
        links.append({"actor": actor_id, "signifier": sign, "demand": demand_id, "count": count})

    return {
        "contract": CONTRACT,
        "contract_version": CONTRACT_VERSION,
        "scope": dict(scope),
        "permission": {"public_safe": True},
        "signifier": {"id": signifier_id, "label": signifier_label},
        "actors": actors,
        "demands": demands,
        "links": links,
    }


def load_aggregate(path: str | Path) -> dict[str, Any]:
    """Load and validate a public-safe aggregate JSON file (read-only)."""
    text = Path(path).read_text(encoding="utf-8")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise InterfaceError(f"not valid JSON: {exc}") from exc
    return validate_aggregate(payload)
