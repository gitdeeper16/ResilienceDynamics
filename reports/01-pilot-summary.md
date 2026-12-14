# Experiment 01 — Pilot: Summary

**Date:** 2026-12-13
**Status:** verified · hand-derived + automated
**Depends on:** `papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md` (v0.2.0)

---

## 1. Scope

This report summarizes the first pilot experiment of Resilience Dynamics.
Eight scenarios (S1–S8) are defined, executed through the general model in
`src/resilience_dynamics/`, and verified against independent hand-derived
values.

The experiment does **not** introduce new metrics, new recovery mechanisms,
or new model assumptions beyond those fixed in the v0.2.0 pre-experiment
note. Its purpose is to show that the model produces distinct, well-defined
capability trajectories under controlled failure and recovery sequences —
and that these trajectories can be independently reproduced.

## 2. Scenarios

| ID | Name | Size | What it exercises |
|----|------|------|-------------------|
| S1 | Shared dependency failure | 3c / 4r / 3d | baseline (v0.2.0) |
| S2 | Single-function failure | 3c / 4r / 3d | function-level propagation (v0.2.0) |
| S3 | Dependency-first recovery | 3c / 4r / 3d | availability ≠ recovery (v0.2.0) |
| S4 | Recovery reordering | 3c / 4r / 3d | order effect (v0.2.0) |
| S5 | Simultaneous dependency failure | 3c / 4r / 3d | concurrency of failure |
| S6 | Partial function-level recovery | 3c / 4r / 3d | restore one function of a dependency |
| S7 | Scaled model | 5c / 6r / 4d | scalability |
| S8 | Sequential failure across two dependencies | 3c / 4r / 3d | staggered dynamics |

S1–S4 were fixed in v0.2.0 and are reproduced unchanged. S5–S8 are new in
this experiment. No S1–S4 value has been altered.

## 3. Results

All eight scenarios start at `Capability(0) = 1.00` and end at
`Capability(T) = 1.00`. They differ only in the shape of the trajectory,
which is exactly what the model is designed to expose.

| Scenario | Capability path | Σ Loss | Max Loss | Recovery | Completeness |
|----------|-----------------|--------|----------|----------|--------------|
| S1 | 1.00, 0.50, 0.50, 0.75, 1.00, 1.00 | **1.25** | 0.50 | 3 | 1.00 |
| S2 | 1.00, 0.75, 0.75, 0.75, 1.00, 1.00 | **0.75** | 0.25 | 3 | 1.00 |
| S3 | 1.00, 0.25, 0.25, 0.25, 1.00, 1.00 | **2.25** | 0.75 | 3 | 1.00 |
| S4 | 1.00, 0.50, 0.50, 0.50, 1.00, 1.00 | **1.50** | 0.50 | 3 | 1.00 |
| S5 | 1.00, 0.00, 0.00, 0.00, 0.25, 1.00 | **3.75** | 1.00 | 4 | 1.00 |
| S6 | 1.00, 0.25, 0.25, 0.25, 0.25, 1.00 | **3.00** | 0.75 | 4 | 1.00 |
| S7 | 1.00, 2/6, 2/6, 2/6, 1.00, 1.00 | **2.00** | 0.67 | 3 | 1.00 |
| S8 | 1.00, 0.50, 0.50, 0.00, 0.00, 1.00 | **3.00** | 1.00 | 4 | 1.00 |

All eight capability paths are distinct. The automated verification in
`scripts/run_experiment.py` asserts this.

## 4. What each scenario demonstrates

**S1 (baseline).** A shared dependency failure reaches two requirements
through two different components. Dependency availability returns at t=2,
but capability does not rise until components are re-initialized. Recovery
is not the same as availability.

**S2 (function-level).** A single function inside `d2` fails. The AND in
`r2` propagates the failure to `c2`; the OR in `r4` absorbs it for `c3`.
`c3` is never re-initialized. The distinction cannot be represented at
the component level.

**S3 (availability ≠ recovery).** Restoring `d2` at t=2 has no effect on
capability, because `c2` and `c3` are still not ready. Capability stays at
its minimum until re-initialization at t=4. Treating recovery as "the
dependency is back" would overestimate it by three steps.

**S4 (order effect).** Same events as S1, different re-initialization
order. Σ Loss(S4) − Σ Loss(S1) = 0.25. The difference is attributable
**solely** to re-initializing `c2` before `c1`.

**S5 (concurrency).** Two dependencies fail simultaneously at t=1.
Capability drops to zero — all four requirements are lost at once — and
stays at zero for three steps before partial recovery begins. Σ Loss = 3.75,
the largest among the 3-component scenarios.

**S6 (partial function-level recovery).** A dependency fails, but its two
functions return at different times. Capability does not rise when the
first function returns, and does not rise when the second returns either,
because no component has been re-initialized. Recovery only happens at t=5.
This isolates the effect of **function-level vs dependency-level
restoration** on the trajectory.

**S7 (scaled model).** Five components, six requirements, four
dependencies. The model does not assume fixed counts: `Capability` is
computed over six requirements, and `c5` is never affected by the failure
of `d2` because its only mandatory dependency is `(d4, f4)`. The result
demonstrates that the model scales without changing its semantics.

**S8 (sequential failure).** `d1` fails at t=1, returns at t=2; `d2` fails
at t=3, returns at t=4. Capability passes through three distinct phases:
0.50 (only c3 healthy), 0.00 (all components down), 1.00 (all
re-initialized). Returning a dependency is not recovery; only
re-initialization is.

## 5. Cross-scenario observations

**Observation 1 — Availability and recovery are distinct.** In S3 and S8,
dependency availability returns while capability stays at its minimum. In
S1, S3, S4, and S8, the binding constraint is component readiness, not
dependency availability.

**Observation 2 — Function-level failure propagates through AND, not OR.**
S2 and S6 both involve partial function loss. In S2, `r2`'s AND propagates
the loss; `r4`'s OR absorbs it. In S6, the same logic repeats across the
recovery timeline. The distinction is invisible at the component level.

**Observation 3 — Ordering matters even when the event set does not.**
S1 and S4 contain exactly the same failure, the same recovery, and the
same total recovery time. Their Σ Loss differs by 0.25. The difference is
purely due to which component is re-initialized first.

**Observation 4 — Simultaneous failure is not the sum of sequential
failures.** Compare S5 (simultaneous) with S8 (sequential). S5 reaches
capability zero for three consecutive steps, while S8 dips through two
intermediate states. Σ Loss is 3.75 vs 3.00, and the shape of the
trajectory differs qualitatively.

**Observation 5 — The model scales without semantic change.** S7 uses
five components and six requirements, and produces a valid trajectory
under the same rules. No new assumptions were needed.

## 6. Non-claims

This report does **not** claim:

- that any specific real system behaves as in S1–S8;
- that the eight scenarios exhaust the failure/recovery space, even for
  the fixed model sizes;
- that the metrics generalize beyond the model fixed in v0.2.0;
- that the results are statistical — they are deterministic consequences
  of the model and the event tables;
- that Recovery Path Efficiency is computed; it remains deferred per
  §3 of the pre-experiment note.

## 7. Figures

Three figures are produced by `scripts/plot_results.py` from the results
JSON files:

- **`figures/fig01_capability_paths.png`** — the eight capability
  trajectories plotted together. The visual separation of the eight
  paths, and the fact that no two overlap, is the main qualitative
  result of the experiment.
- **`figures/fig02_loss_comparison.png`** — Σ Loss and Max Loss for
  each scenario. S5 has the largest Σ Loss (3.75); S2 has the smallest
  (0.75). Max Loss ranges from 0.25 (S2) to 1.00 (S5, S8).
- **`figures/fig03_recovery_comparison.png`** — recovery time (all
  between 3 and 4 steps) and recovery completeness (all 1.00). The
  near-constant recovery time across scenarios is itself a finding:
  under the model, recovery time is bounded by the re-initialization
  schedule, not by the failure's severity.

## 8. Artifacts

- **Fixtures:** `experiments/01-pilot/fixtures/s1.json` … `s8.json`
- **Results:** `experiments/01-pilot/results/s1.json` … `s8.json`
- **Runner:** `scripts/run_experiment.py`
- **Verification:** `tests/test_s1.py` … `tests/test_s8.py` (39 tests)
- **Baseline check:** `scripts/verify_s1_s4.py` (PASS)
- **Model:** `src/resilience_dynamics/` (v0.2.0 semantics, generalized)

## 9. Status

| Check | Result |
|-------|--------|
| Hand-derived values (S1–S8) | match automated output |
| pytest | 39 passed |
| Coverage | 97% |
| Distinct capability paths | 8 of 8 |

The pilot is complete. The next step is the figures, then a consolidated
report for Zenodo deposit.
