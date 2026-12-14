"""
S7 — Scaled model: 5 components, 6 requirements, 4 dependencies.

Hand-derived trajectory:
    Capability: [1, 2/6, 2/6, 2/6, 1, 1]
    Σ Loss = 2.00
    Max Loss = 4/6 ≈ 0.6667
    Recovery Time = 3
    Recovery Completeness = 1.00

Key observation: c5 is never affected by the failure of d2, because its
only mandatory dependency is (d4, f4). r6 stays satisfied via f4.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from resilience_dynamics.derive import apply_events
from resilience_dynamics.loader import load_scenario


FIXTURES = Path(__file__).resolve().parent.parent / "experiments" / "01-pilot" / "fixtures"

TWO_SIXTHS = 2.0 / 6.0
FOUR_SIXTHS = 4.0 / 6.0

EXPECTED = {
    "rows": [
        (0, "11111", "111111", 1.00),
        (1, "10001", "100001", TWO_SIXTHS),
        (2, "10001", "100001", TWO_SIXTHS),
        (3, "10001", "100001", TWO_SIXTHS),
        (4, "11111", "111111", 1.00),
        (5, "11111", "111111", 1.00),
    ],
    "sum_loss": 2.00,
    "max_loss": FOUR_SIXTHS,
    "recovery_time": 3,
    "recovery_completeness": 1.00,
}


@pytest.fixture(scope="module")
def s7():
    model, events_by_step, _ = load_scenario(FIXTURES / "s7.json")
    return apply_events(model, events_by_step, scenario_name="S7")


def test_s7_capability_path(s7):
    for t, (got, (_t, _u, _s, e_cap)) in enumerate(zip(s7.capability, EXPECTED["rows"])):
        assert abs(got - e_cap) < 1e-9, f"S7 t={t}: {got} != {e_cap}"


def test_s7_component_readiness(s7):
    for row, (_t, e_u, _s, _c) in zip(s7.rows, EXPECTED["rows"]):
        assert "".join(row["u"]) == e_u, f"S7 t={row['t']}: u={''.join(row['u'])}"


def test_s7_requirement_satisfaction(s7):
    for row, (_t, _u, e_s, _c) in zip(s7.rows, EXPECTED["rows"]):
        assert "".join(row["s"]) == e_s, f"S7 t={row['t']}: s={''.join(row['s'])}"


def test_s7_aggregate_metrics(s7):
    assert abs(s7.sum_loss - EXPECTED["sum_loss"]) < 1e-9
    assert abs(s7.max_loss - EXPECTED["max_loss"]) < 1e-9
    assert s7.recovery_time == EXPECTED["recovery_time"]
    assert abs(s7.recovery_completeness - EXPECTED["recovery_completeness"]) < 1e-9


def test_s7_c5_unaffected_by_d2_failure(s7):
    """c5 must remain ready through t=1..3, because only d4 is mandatory for it."""
    for t in (1, 2, 3):
        assert s7.rows[t]["u"][4] == "1", f"c5 should stay ready at t={t}"
        assert s7.rows[t]["s"][5] == "1", f"r6 should stay satisfied at t={t}"
