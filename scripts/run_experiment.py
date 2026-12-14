#!/usr/bin/env python3
"""
run_experiment.py

Run every scenario in experiments/01-pilot/fixtures/ through the general
model, write one result JSON per scenario to experiments/01-pilot/results/,
and print a summary table.

This script does NOT compare against the hand-derived values. That check
is performed by tests/test_s*.py and scripts/verify_s1_s4.py. The purpose
of run_experiment.py is to produce the result artifacts that the report
and figures will consume.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from resilience_dynamics.derive import apply_events
from resilience_dynamics.loader import load_scenario


ROOT = Path(__file__).resolve().parent.parent
FIXTURES_DIR = ROOT / "experiments" / "01-pilot" / "fixtures"
RESULTS_DIR = ROOT / "experiments" / "01-pilot" / "results"


def run_scenario(fixture_path: Path) -> dict:
    """Run one scenario and return a JSON-serializable result dict."""
    model, events_by_step, raw = load_scenario(fixture_path)
    traj = apply_events(model, events_by_step, scenario_name=raw.get("name", "?"))

    return {
        "name": traj.scenario,
        "description": raw.get("description", ""),
        "components": list(model.components),
        "requirements": list(model.requirements.keys()),
        "dependencies": {d: list(f) for d, f in model.dependencies.items()},
        "T": len(traj.capability) - 1,
        "capability": traj.capability,
        "rows": traj.rows,
        "metrics": {
            "sum_loss": traj.sum_loss,
            "max_loss": traj.max_loss,
            "recovery_time": traj.recovery_time,
            "recovery_completeness": traj.recovery_completeness,
        },
    }


def run_all(fixtures_dir: Path, results_dir: Path) -> dict[str, dict]:
    """Run every scenario in fixtures_dir, write per-scenario JSON, return summary."""
    results_dir.mkdir(parents=True, exist_ok=True)

    fixture_paths = sorted(fixtures_dir.glob("s*.json"))
    if not fixture_paths:
        raise FileNotFoundError(f"no scenario fixtures found in {fixtures_dir}")

    summary: dict[str, dict] = {}
    for path in fixture_paths:
        result = run_scenario(path)
        name = result["name"]

        out_path = results_dir / f"{name.lower()}.json"
        out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

        summary[name] = result["metrics"]
        summary[name]["path"] = str(out_path.relative_to(ROOT))

    return summary


def print_summary(summary: dict[str, dict]) -> None:
    print()
    header = f"{'Scenario':<6} {'Σ Loss':>8} {'Max Loss':>10} {'Recovery':>10} {'Completeness':>14}"
    print(header)
    print("-" * len(header))
    for name in sorted(summary.keys()):
        m = summary[name]
        print(
            f"{name:<6} "
            f"{m['sum_loss']:>8.2f} "
            f"{m['max_loss']:>10.2f} "
            f"{m['recovery_time']:>10d} "
            f"{m['recovery_completeness']:>14.2f}"
        )
    print()


def main() -> int:
    print(f"Fixtures: {FIXTURES_DIR.relative_to(ROOT)}")
    print(f"Results:  {RESULTS_DIR.relative_to(ROOT)}")
    print()

    summary = run_all(FIXTURES_DIR, RESULTS_DIR)
    print_summary(summary)

    # Sanity check: all eight scenarios must have distinct capability paths.
    caps = {
        name: tuple(round(c, 6) for c in _read_capability(RESULTS_DIR / f"{name.lower()}.json"))
        for name in summary
    }
    unique = set(caps.values())
    if len(unique) != len(caps):
        print(f"WARNING: only {len(unique)} distinct capability paths among {len(caps)} scenarios.")
        return 1

    print(f"OK: {len(summary)} scenarios, {len(unique)} distinct capability paths.")
    return 0


def _read_capability(path: Path) -> list[float]:
    return json.loads(path.read_text(encoding="utf-8"))["capability"]


if __name__ == "__main__":
    sys.exit(main())
