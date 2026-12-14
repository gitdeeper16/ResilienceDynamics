#!/usr/bin/env python3
"""
plot_results.py

Generate three figures from experiments/01-pilot/results/:

    figures/fig01_capability_paths.png    — capability trajectories S1–S8
    figures/fig02_loss_comparison.png     — Σ Loss and Max Loss across scenarios
    figures/fig03_recovery_comparison.png — Recovery time and completeness

Requires matplotlib. Reads results only; no scenario execution.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless backend, no display required
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "experiments" / "01-pilot" / "results"
FIGURES_DIR = ROOT / "figures"

# Consistent visual identity across figures
COLORS = {
    "S1": "#1f77b4",
    "S2": "#ff7f0e",
    "S3": "#2ca02c",
    "S4": "#d62728",
    "S5": "#9467bd",
    "S6": "#8c564b",
    "S7": "#e377c2",
    "S8": "#7f7f7f",
}
LINESTYLES = {
    "S1": "-", "S2": "-", "S3": "-", "S4": "-",
    "S5": "--", "S6": "--", "S7": "--", "S8": "--",
}
MARKERS = {
    "S1": "o", "S2": "s", "S3": "^", "S4": "D",
    "S5": "o", "S6": "s", "S7": "^", "S8": "D",
}


def load_results(results_dir: Path) -> dict[str, dict]:
    """Read s1.json … s8.json and return a dict keyed by scenario name."""
    out = {}
    for path in sorted(results_dir.glob("s*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        out[data["name"]] = data
    if not out:
        raise FileNotFoundError(f"no result files found in {results_dir}")
    return out


# ---------------------------------------------------------------------------
# Figure 1 — Capability paths
# ---------------------------------------------------------------------------

def plot_capability_paths(results: dict[str, dict], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))

    for name in sorted(results.keys()):
        data = results[name]
        t = list(range(len(data["capability"])))
        ax.plot(
            t,
            data["capability"],
            label=name,
            color=COLORS[name],
            linestyle=LINESTYLES[name],
            marker=MARKERS[name],
            linewidth=1.8,
            markersize=6,
        )

    ax.set_xlabel("Time step t", fontsize=12)
    ax.set_ylabel("Capability(t)", fontsize=12)
    ax.set_title("Capability trajectories — S1 to S8", fontsize=13)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xticks(range(6))
    ax.grid(True, alpha=0.3)
    ax.legend(loc="lower right", fontsize=9, ncol=2, framealpha=0.9)

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  {out_path.relative_to(ROOT)}")


# ---------------------------------------------------------------------------
# Figure 2 — Σ Loss and Max Loss
# ---------------------------------------------------------------------------

def plot_loss_comparison(results: dict[str, dict], out_path: Path) -> None:
    names = sorted(results.keys())
    sum_losses = [results[n]["metrics"]["sum_loss"] for n in names]
    max_losses = [results[n]["metrics"]["max_loss"] for n in names]

    fig, ax = plt.subplots(figsize=(10, 6))
    x = range(len(names))
    width = 0.38

    bars1 = ax.bar([i - width / 2 for i in x], sum_losses, width, label="Σ Loss", color="#4472c4")
    bars2 = ax.bar([i + width / 2 for i in x], max_losses, width, label="Max Loss", color="#ed7d31")

    for bars in (bars1, bars2):
        for bar in bars:
            height = bar.get_height()
            ax.annotate(
                f"{height:.2f}",
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    ax.set_xticks(list(x))
    ax.set_xticklabels(names)
    ax.set_xlabel("Scenario", fontsize=12)
    ax.set_ylabel("Loss", fontsize=12)
    ax.set_title("Cumulative and maximum capability loss", fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3, axis="y")

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  {out_path.relative_to(ROOT)}")


# ---------------------------------------------------------------------------
# Figure 3 — Recovery time and completeness
# ---------------------------------------------------------------------------

def plot_recovery_comparison(results: dict[str, dict], out_path: Path) -> None:
    names = sorted(results.keys())
    recovery_times = [results[n]["metrics"]["recovery_time"] for n in names]
    completeness = [results[n]["metrics"]["recovery_completeness"] for n in names]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Left: recovery time
    bars = ax1.bar(names, recovery_times, color="#70ad47")
    for bar, val in zip(bars, recovery_times):
        ax1.annotate(
            f"{val}",
            xy=(bar.get_x() + bar.get_width() / 2, val),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )
    ax1.set_xlabel("Scenario", fontsize=12)
    ax1.set_ylabel("Steps", fontsize=12)
    ax1.set_title("Recovery time", fontsize=13)
    ax1.set_ylim(0, max(recovery_times) + 1)
    ax1.grid(True, alpha=0.3, axis="y")

    # Right: recovery completeness
    bars = ax2.bar(names, completeness, color="#7030a0")
    for bar, val in zip(bars, completeness):
        ax2.annotate(
            f"{val:.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, val),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )
    ax2.set_xlabel("Scenario", fontsize=12)
    ax2.set_ylabel("Completeness", fontsize=12)
    ax2.set_title("Recovery completeness", fontsize=13)
    ax2.set_ylim(0, 1.1)
    ax2.grid(True, alpha=0.3, axis="y")

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  {out_path.relative_to(ROOT)}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Results: {RESULTS_DIR.relative_to(ROOT)}")
    print(f"Figures: {FIGURES_DIR.relative_to(ROOT)}")
    print()

    results = load_results(RESULTS_DIR)
    print(f"Loaded {len(results)} scenarios: {sorted(results.keys())}")
    print()

    print("Writing figures:")
    plot_capability_paths(results, FIGURES_DIR / "fig01_capability_paths.png")
    plot_loss_comparison(results, FIGURES_DIR / "fig02_loss_comparison.png")
    plot_recovery_comparison(results, FIGURES_DIR / "fig03_recovery_comparison.png")

    print()
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
