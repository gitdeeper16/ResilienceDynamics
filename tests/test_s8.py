"""
S8 — Sequential failure across two dependencies.

Hand-derived trajectory:
    Capability: [1.00, 0.50, 0.50, 0.00, 0.00, 1.00]
    Σ Loss = 3.00
    Max Loss = 1.00
    Recovery Time = 4
    Recovery Completeness = 1.00

Three distinct phases:
    t=1: d1 fails; c1 and c2 lose readiness, c3 stays ready.
    t=2: d1 returns; f1 available again, but no re-initialization.
    t=3: d2 fails; c3 also loses readiness; capability reaches zero.
    t=4: d2 returns; functions available, but no re-initialization.
    t=5: all components re-initialized; capability restored.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from resilience_dynamics.derive import apply_events
from resilience_dynamics.loader import load_scenario


FIXTURES = Path(__file__).resolve().parent.parent / "experiments" / "01-pilot" / "fixtures"

EXPECTED = {
    "rows": [
        (0, "111", "1111", 1.00),
        (1, "001", "0011", 0.50),
        (2, "001", "0011", 0.50),
        (3, "000", "0000", 0.00),
        (4, "000", "0000", 0.00),
        (5, "111", "1111", 1.00),
    ],
    "sum_loss": 3.00,
    "max_loss": 1.00,
    "recovery_time": 4,
    "recovery_completeness": 1.00,
}


@pytest.fixture(scope="module")
def s8():
    model, events_by_step, _ = load_scenario(FIXTURES / "s8.json")
    return apply_events(model, events_by_step, scenario_name="S8")


def test_s8_capability_path(s8):
    for t, (got, (_t, _u, _s, e_cap)) in enumerate(zip(s8.capability, EXPECTED["rows"])):
        assert abs(got - e_cap) < 1e-9, f"S8 t={t}: {got:.2f} != {e_cap:.2f}"


def test_s8_component_readiness(s8):
    for row, (_t, e_u, _s, _c) in zip(s8.rows, EXPECTED["rows"]):
        assert "".join(row["u"]) == e_u, f"S8 t={row['t']}: u={''.join(row['u'])}"


def test_s8_requirement_satisfaction(s8):
    for row, (_t, _u, e_s, _c) in zip(s8.rows, EXPECTED["rows"]):
        assert "".join(row["s"]) == e_s, f"S8 t={row['t']}: s={''.join(row['s'])}"


def test_s8_aggregate_metrics(s8):
    assert abs(s8.sum_loss - EXPECTED["sum_loss"]) < 1e-9
    assert abs(s8.max_loss - EXPECTED["max_loss"]) < 1e-9
    assert s8.recovery_time == EXPECTED["recovery_time"]
    assert abs(s8.recovery_completeness - EXPECTED["recovery_completeness"]) < 1e-9


def test_s8_three_phases(s8):
    """c3 stays ready at t=1 and t=2, then falls at t=3."""
    assert s8.rows[1]["u"][2] == "1", "c3 should stay ready after d1 fails"
    assert s8.rows[2]["u"][2] == "1", "c3 should still be ready after d1 returns"
    assert s8.rows[3]["u"][2] == "0", "c3 should fall when d2 fails"
    assert s8.capability[3] == 0.0, "capability should reach zero at t=3"


def test_s8_return_is_not_recovery(s8):
    """d1 returns at t=2, d2 returns at t=4, but capability does not rise until t=5."""
    assert s8.rows[2]["available"] == sorted(["f1", "f2a", "f2b", "f3"])
    assert s8.capability[2] == 0.5, "returning d1 does not re-initialize c1 or c2"
    assert s8.rows[4]["available"] == sorted(["f1", "f2a", "f2b", "f3"])
    assert s8.capability[4] == 0.0, "returning d2 does not re-initialize c2 or c3"
