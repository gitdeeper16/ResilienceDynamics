"""
S5 — Simultaneous failure of d1 and d2 at t=1, simultaneous return at t=3.

Hand-derived trajectory (before any execution):
    Capability: [1.00, 0.00, 0.00, 0.00, 0.25, 1.00]
    Σ Loss = 3.75
    Max Loss = 1.00
    Recovery Time = 4
    Recovery Completeness = 1.00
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
        (1, "000", "0000", 0.00),
        (2, "000", "0000", 0.00),
        (3, "000", "0000", 0.00),
        (4, "100", "1000", 0.25),
        (5, "111", "1111", 1.00),
    ],
    "sum_loss": 3.75,
    "max_loss": 1.00,
    "recovery_time": 4,
    "recovery_completeness": 1.00,
}


@pytest.fixture(scope="module")
def s5():
    model, events_by_step, _ = load_scenario(FIXTURES / "s5.json")
    return apply_events(model, events_by_step, scenario_name="S5")


def test_s5_capability_path(s5):
    for t, (got, (_t, _u, _s, e_cap)) in enumerate(zip(s5.capability, EXPECTED["rows"])):
        assert abs(got - e_cap) < 1e-9, f"S5 t={t}: {got:.2f} != {e_cap:.2f}"


def test_s5_component_readiness(s5):
    for row, (_t, e_u, _s, _c) in zip(s5.rows, EXPECTED["rows"]):
        assert "".join(row["u"]) == e_u, f"S5 t={row['t']}"


def test_s5_requirement_satisfaction(s5):
    for row, (_t, _u, e_s, _c) in zip(s5.rows, EXPECTED["rows"]):
        assert "".join(row["s"]) == e_s, f"S5 t={row['t']}"


def test_s5_aggregate_metrics(s5):
    assert abs(s5.sum_loss - EXPECTED["sum_loss"]) < 1e-9
    assert abs(s5.max_loss - EXPECTED["max_loss"]) < 1e-9
    assert s5.recovery_time == EXPECTED["recovery_time"]
    assert abs(s5.recovery_completeness - EXPECTED["recovery_completeness"]) < 1e-9
