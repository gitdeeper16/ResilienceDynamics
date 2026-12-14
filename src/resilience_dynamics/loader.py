"""
Load a scenario from a JSON file into a Model and a list of Events.

Supports multiple events at the same time step. All events at a given t
are applied in order; the resulting state is what gets recorded for that t.

Conflicting events on the same resource at the same t are rejected.
"""

from __future__ import annotations

import json
from pathlib import Path

from .model import AtomRequirement, Model, OrRequirement
from .scenarios import Event, build_event


class ScenarioConflictError(ValueError):
    """Raised when two events at the same time step conflict on the same resource."""


# ---------------------------------------------------------------------------
# Conflict detection
# ---------------------------------------------------------------------------

def _check_conflicts(events_at_t: list[dict], t: int) -> None:
    """
    Reject conflicting events on the same resource within the same time step.

    A conflict is defined as:
      - fail_function(f) and return_function(f) in the same step
      - fail_dependency(d) and return_dependency(d) in the same step
      - two fail_* on the same resource
      - two return_* on the same resource
    """
    seen: dict[tuple[str, str], str] = {}
    for rec in events_at_t:
        op = rec["op"]
        target = rec.get("target")

        if op == "noop":
            continue
        if op == "reinit":
            key = ("reinit", target)
            if key in seen:
                raise ScenarioConflictError(
                    f"t={t}: duplicate reinit on {target!r}"
                )
            seen[key] = op
            continue
        if op == "reinit_multiple":
            for comp in rec["targets"]:
                key = ("reinit", comp)
                if key in seen:
                    raise ScenarioConflictError(
                        f"t={t}: duplicate reinit on {comp!r}"
                    )
                seen[key] = op
            continue

        # fail_* and return_* on the same target conflict
        resource_kind = "function" if op in ("fail_function", "return_function") else "dependency"
        key_fail = (resource_kind, target)
        if key_fail in seen:
            raise ScenarioConflictError(
                f"t={t}: conflicting events on {resource_kind} {target!r} "
                f"({seen[key_fail]} and {op})"
            )
        seen[key_fail] = op


# ---------------------------------------------------------------------------
# Group events by time
# ---------------------------------------------------------------------------

def _group_by_time(records: list[dict]) -> dict[int, list[dict]]:
    """Group raw event records by their 't' field, preserving order within a group."""
    groups: dict[int, list[dict]] = {}
    for rec in records:
        t = rec["t"]
        groups.setdefault(t, []).append(rec)
    return dict(sorted(groups.items()))


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def load_scenario(path: Path) -> tuple[Model, list[Event], dict]:
    """
    Read a JSON scenario file, return (model, events_per_step, raw_document).

    events_per_step is a list indexed by t=0..T, where each entry is a list
    of Event callables that are applied in order at that time step.
    """
    data = json.loads(path.read_text(encoding="utf-8"))

    components = tuple(data["components"])

    dependencies = {
        dep: tuple(funcs) for dep, funcs in data["dependencies"].items()
    }

    requirements: dict[str, AtomRequirement | OrRequirement] = {}
    for name, spec in data["requirements"].items():
        if spec["kind"] == "atom":
            comps = spec.get("components")
            if comps is None:
                comps = [spec["component"]]
            requirements[name] = AtomRequirement(
                name=name,
                components=tuple(comps),
                functions=tuple(spec["functions"]),
            )
        elif spec["kind"] == "or":
            alternatives = tuple(tuple(alt) for alt in spec["alternatives"])
            requirements[name] = OrRequirement(
                name=name,
                component=spec["component"],
                alternatives=alternatives,
            )
        else:
            raise ValueError(f"unknown requirement kind: {spec['kind']!r}")

    mandatory = {
        comp: frozenset((d, f) for d, f in pairs)
        for comp, pairs in data["mandatory"].items()
    }

    model = Model(
        components=components,
        dependencies=dependencies,
        requirements=requirements,
        mandatory=mandatory,
    )

    grouped = _group_by_time(data["events"])
    events_by_step: list[list[Event]] = []
    max_t = max(grouped.keys()) if grouped else 0
    for t in range(max_t + 1):
        records_at_t = grouped.get(t, [{"t": t, "op": "noop"}])
        _check_conflicts(records_at_t, t)
        events_by_step.append([build_event(model, rec) for rec in records_at_t])

    return model, events_by_step, data
