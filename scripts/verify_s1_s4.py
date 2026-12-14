#!/usr/bin/env python3
"""
Verify S1–S4 against the v0.2.0 note.
"""

from __future__ import annotations

import sys
from pathlib import Path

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


def check(scenario: str) -> list[str]:
    model, events_by_step, _ = load_scenario(FIXTURES / f"{scenario.lower()}.json")
    traj = apply_events(model, events_by_step, scenario_name=scenario)
    exp = EXPECTED[scenario]
    errors: list[str] = []

    if len(traj.rows) != len(exp["rows"]):
        errors.append(f"{scenario}: row count {len(traj.rows)} != {len(exp['rows'])}")
        return errors

    for row, (t, e_u, e_s, e_cap) in zip(traj.rows, exp["rows"]):
        if row["t"] != t:
            errors.append(f"{scenario} t={t}: time mismatch")
        if "".join(row["u"]) != e_u:
            errors.append(f"{scenario} t={t}: u={''.join(row['u'])} != {e_u}")
        if "".join(row["s"]) != e_s:
            errors.append(f"{scenario} t={t}: s={''.join(row['s'])} != {e_s}")
        if abs(row["capability"] - e_cap) > 1e-9:
            errors.append(f"{scenario} t={t}: cap={row['capability']:.2f} != {e_cap:.2f}")

    for name in ("sum_loss", "max_loss"):
        if abs(getattr(traj, name) - exp[name]) > 1e-9:
            errors.append(f"{scenario}: {name}={getattr(traj, name):.2f} != {exp[name]:.2f}")

    if traj.recovery_time != exp["recovery_time"]:
        errors.append(f"{scenario}: recovery_time={traj.recovery_time} != {exp['recovery_time']}")
    if abs(traj.recovery_completeness - exp["recovery_completeness"]) > 1e-9:
        errors.append(
            f"{scenario}: completeness={traj.recovery_completeness:.2f} != "
            f"{exp['recovery_completeness']:.2f}"
        )

    return errors


def main() -> int:
    total = 0
    for name in ("S1", "S2", "S3", "S4"):
        errs = check(name)
        if errs:
            print(f"[MISMATCH] {name}")
            for e in errs:
                print(" ", e)
            total += len(errs)
        else:
            print(f"[OK]       {name}")
    print()
    if total:
        print(f"FAIL: {total} mismatch(es).")
        return 1
    print("PASS: S1–S4 match the v0.2.0 note.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
