"""
S1–S4 must reproduce the v0.2.0 note, using the general model.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from resilience_dynamics.derive import apply_events
from resilience_dynamics.loader import load_scenario


FIXTURES = Path(__file__).resolve().parent.parent / "experiments" / "01-pilot" / "fixtures"

EXPECTED = {
    "S1": {
        "rows": [
            (0, "111", "1111", 1.00), (1, "001", "0011", 0.50),
            (2, "001", "0011", 0.50), (3, "101", "1011", 0.75),
            (4, "111", "1111", 1.00), (5, "111", "1111", 1.00),
        ],
        "sum_loss": 1.25, "max_loss": 0.50,
        "recovery_time": 3, "recovery_completeness": 1.00,
    },
    "S2": {
        "rows": [
            (0, "111", "1111", 1.00), (1, "101", "1011", 0.75),
            (2, "101", "1011", 0.75), (3, "101", "1011", 0.75),
            (4, "111", "1111", 1.00), (5, "111", "1111", 1.00),
        ],
        "sum_loss": 0.75, "max_loss": 0.25,
        "recovery_time": 3, "recovery_completeness": 1.00,
    },
    "S3": {
        "rows": [
            (0, "111", "1111", 1.00), (1, "100", "1000", 0.25),
            (2, "100", "1000", 0.25), (3, "100", "1000", 0.25),
            (4, "111", "1111", 1.00), (5, "111", "1111", 1.00),
        ],
        "sum_loss": 2.25, "max_loss": 0.75,
        "recovery_time": 3, "recovery_completeness": 1.00,
    },
    "S4": {
        "rows": [
            (0, "111", "1111", 1.00), (1, "001", "0011", 0.50),
            (2, "001", "0011", 0.50), (3, "011", "0011", 0.50),
            (4, "111", "1111", 1.00), (5, "111", "1111", 1.00),
        ],
        "sum_loss": 1.50, "max_loss": 0.50,
        "recovery_time": 3, "recovery_completeness": 1.00,
    },
}


@pytest.fixture(scope="module")
def trajectories():
    result = {}
    for name in ("S1", "S2", "S3", "S4"):
        model, events_by_step, _ = load_scenario(FIXTURES / f"{name.lower()}.json")
        result[name] = apply_events(model, events_by_step, scenario_name=name)
    return result


@pytest.mark.parametrize("scenario", ["S1", "S2", "S3", "S4"])
def test_capability_path(scenario, trajectories):
    traj = trajectories[scenario]
    for t, (got, (_t, _u, _s, e_cap)) in enumerate(zip(traj.capability, EXPECTED[scenario]["rows"])):
        assert abs(got - e_cap) < 1e-9, f"{scenario} t={t}: {got:.2f} != {e_cap:.2f}"


@pytest.mark.parametrize("scenario", ["S1", "S2", "S3", "S4"])
def test_component_readiness(scenario, trajectories):
    for row, (_t, e_u, _s, _c) in zip(trajectories[scenario].rows, EXPECTED[scenario]["rows"]):
        assert "".join(row["u"]) == e_u


@pytest.mark.parametrize("scenario", ["S1", "S2", "S3", "S4"])
def test_requirement_satisfaction(scenario, trajectories):
    for row, (_t, _u, e_s, _c) in zip(trajectories[scenario].rows, EXPECTED[scenario]["rows"]):
        assert "".join(row["s"]) == e_s


@pytest.mark.parametrize("scenario", ["S1", "S2", "S3", "S4"])
def test_aggregate_metrics(scenario, trajectories):
    traj = trajectories[scenario]
    exp = EXPECTED[scenario]
    assert abs(traj.sum_loss - exp["sum_loss"]) < 1e-9
    assert abs(traj.max_loss - exp["max_loss"]) < 1e-9
    assert traj.recovery_time == exp["recovery_time"]
    assert abs(traj.recovery_completeness - exp["recovery_completeness"]) < 1e-9


def test_no_scenario_matches_another(trajectories):
    paths = {tuple(trajectories[s].capability) for s in ("S1", "S2", "S3", "S4")}
    assert len(paths) == 4
