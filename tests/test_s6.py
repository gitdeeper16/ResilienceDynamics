"""
S6 — Partial function-level recovery.

Hand-derived trajectory:
    Capability: [1.00, 0.25, 0.25, 0.25, 0.25, 1.00]
    Σ Loss = 3.00
    Max Loss = 0.75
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
        (1, "100", "1000", 0.25),
        (2, "100", "1000", 0.25),
        (3, "100", "1000", 0.25),
        (4, "100", "1000", 0.25),
        (5, "111", "1111", 1.00),
    ],
    "sum_loss": 3.00,
    "max_loss": 0.75,
    "recovery_time": 4,
    "recovery_completeness": 1.00,
}


@pytest.fixture(scope="module")
def s6():
    model, events_by_step, _ = load_scenario(FIXTURES / "s6.json")
    return apply_events(model, events_by_step, scenario_name="S6")


def test_s6_capability_path(s6):
    for t, (got, (_t, _u, _s, e_cap)) in enumerate(zip(s6.capability, EXPECTED["rows"])):
        assert abs(got - e_cap) < 1e-9, f"S6 t={t}: {got:.2f} != {e_cap:.2f}"


def test_s6_component_readiness(s6):
    for row, (_t, e_u, _s, _c) in zip(s6.rows, EXPECTED["rows"]):
        assert "".join(row["u"]) == e_u, f"S6 t={row['t']}"


def test_s6_requirement_satisfaction(s6):
    for row, (_t, _u, e_s, _c) in zip(s6.rows, EXPECTED["rows"]):
        assert "".join(row["s"]) == e_s, f"S6 t={row['t']}"


def test_s6_aggregate_metrics(s6):
    assert abs(s6.sum_loss - EXPECTED["sum_loss"]) < 1e-9
    assert abs(s6.max_loss - EXPECTED["max_loss"]) < 1e-9
    assert s6.recovery_time == EXPECTED["recovery_time"]
    assert abs(s6.recovery_completeness - EXPECTED["recovery_completeness"]) < 1e-9
