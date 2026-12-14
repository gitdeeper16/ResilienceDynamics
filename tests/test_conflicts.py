"""
Test that conflicting events at the same time step are rejected.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from resilience_dynamics.loader import ScenarioConflictError, load_scenario


def _write_fixture(path: Path, events: list[dict]) -> None:
    doc = {
        "name": "TEST",
        "description": "conflict test",
        "components": ["c1"],
        "dependencies": {"d1": ["f1"]},
        "requirements": {
            "r1": {"kind": "atom", "component": "c1", "functions": ["f1"]}
        },
        "mandatory": {"c1": [["d1", "f1"]]},
        "events": events,
    }
    path.write_text(json.dumps(doc), encoding="utf-8")


def test_fail_and_return_same_dependency_conflict(tmp_path: Path) -> None:
    path = tmp_path / "conflict.json"
    _write_fixture(path, [
        {"t": 0, "op": "noop"},
        {"t": 1, "op": "fail_dependency", "target": "d1"},
        {"t": 1, "op": "return_dependency", "target": "d1"},
    ])
    with pytest.raises(ScenarioConflictError, match="d1"):
        load_scenario(path)


def test_duplicate_reinit_conflict(tmp_path: Path) -> None:
    path = tmp_path / "conflict.json"
    _write_fixture(path, [
        {"t": 0, "op": "noop"},
        {"t": 1, "op": "reinit", "target": "c1"},
        {"t": 1, "op": "reinit", "target": "c1"},
    ])
    with pytest.raises(ScenarioConflictError, match="reinit"):
        load_scenario(path)


def test_two_failures_on_different_resources_ok(tmp_path: Path) -> None:
    path = tmp_path / "ok.json"
    _write_fixture(path, [
        {"t": 0, "op": "noop"},
        {"t": 1, "op": "fail_dependency", "target": "d1"},
        {"t": 1, "op": "reinit", "target": "c1"},
    ])
    model, events_by_step, _ = load_scenario(path)
    assert len(events_by_step[1]) == 2
