# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] — 2026-12-13

### Published
- **Figshare** — full deposit published.
  DOI: [10.6084/m9.figshare.35306992](https://doi.org/10.6084/m9.figshare.35306992)
- **OSF Preregistration** — registered.
  DOI: [10.17605/OSF.IO/63DPB](https://doi.org/10.17605/OSF.IO/63DPB)
- **Zenodo** — published (v0.3.0).
  DOI: [10.5281/zenodo.25125811](https://doi.org/10.5281/zenodo.25125811)
  All versions: [10.5281/zenodo.25125810](https://doi.org/10.5281/zenodo.25125810)

### Contents of the Figshare deposit (20 files)
- Full research paper (PDF, 43 pages)
- Full research paper (Markdown, 42.5 KB)
- Pre-experiment note (Markdown, 15.2 KB)
- README, AUTHORS, CHANGELOG, CITATION, CODE_OF_CONDUCT,
  CONTRIBUTING, DEPLOY, INSTALL, INVENTORY, LICENSE, SECURITY
- 6 figures (Figure_01 through Figure_06)

### OSF Preregistration contents
- Research questions (H1–H5)
- Research design (deterministic simulation)
- Sampling (8 scenarios × 6 time steps = 48 observations)
- Variables (A, u, s, Capability + 5 aggregate metrics)
- Analysis plan (deterministic, exact-match comparison)
- Context (relation to CryptoDiversity, scope, non-claims)



### Published
- **Figshare** — full deposit published.
  DOI: [10.6084/m9.figshare.35306992](https://doi.org/10.6084/m9.figshare.35306992)
- **Zenodo** — DOI reserved: 10.5281/zenodo.25125811 (pending publication).

### Contents of the Figshare deposit (20 files)
- Full research paper (PDF, 43 pages)
- Full research paper (Markdown, 42.5 KB)
- Pre-experiment note (Markdown, 15.2 KB)
- README, AUTHORS, CHANGELOG, CITATION, CODE_OF_CONDUCT,
  CONTRIBUTING, DEPLOY, INSTALL, INVENTORY, LICENSE, SECURITY
- 6 figures (Figure_01 through Figure_06)


### Added — Full research paper
- `papers/02-full-paper/ResilienceDynamics_Paper.pdf` — compiled PDF
  (43 pages, 24 references, 6 figures).
- `papers/02-full-paper/sections/r1.md` … `r12.md` + `appendix.md`
  — section sources.
- `papers/02-full-paper/header.tex`, `before.tex`, `build.sh` — LaTeX
  build infrastructure.
- `papers/02-full-paper/bg.png` — background image.
- Six additional figures in `figures/` (`Figure_01_System_Model.png`
  through `Figure_06_Paired_Comparisons.png`).
- Four additional scripts in `scripts/`: `resdyn.py`, `figs.py`,
  `autowidth.py`, `bg.py`.

### Cleanup
- Removed `upload_cryptodiversity.py` (from a different project).
- Removed `requirements.txt` (empty).
- Removed `__pycache__/`, `.pytest_cache/`, `.coverage` artifacts.
- Updated `.gitignore` with cache, environment, and secret patterns.

### Verified
- pytest: 39 passed.
- `verify_s1_s4.py`: PASS.
- `run_experiment.py`: 8 scenarios, 8 distinct capability paths.


### Added — Experiment 01 (Pilot)
- Four new scenarios beyond the v0.2.0 baseline:
  - S5: simultaneous dependency failure
  - S6: partial function-level recovery
  - S7: scaled model (5 components, 6 requirements, 4 dependencies)
  - S8: sequential failure across two dependencies
- `experiments/01-pilot/fixtures/s1.json` … `s8.json` — scenario definitions
- `experiments/01-pilot/results/s1.json` … `s8.json` — derived trajectories
  and metrics for all eight scenarios
- `src/resilience_dynamics/loader.py` — JSON scenario loader with conflict
  detection for simultaneous events
- `scripts/run_experiment.py` — executes all fixtures, writes results
- `scripts/plot_results.py` — generates three figures
- `reports/01-pilot-summary.md` — experiment summary
- `figures/fig01_capability_paths.png`,
  `figures/fig02_loss_comparison.png`,
  `figures/fig03_recovery_comparison.png`
- `tests/test_s5.py`, `test_s6.py`, `test_s7.py`, `test_s8.py` —
  19 additional tests
- `tests/test_conflicts.py` — 3 conflict-detection tests

### Changed — Experiment 01
- `model.py`, `scenarios.py`, `derive.py` — generalized to arbitrary
  component/dependency/requirement sets loaded from JSON. The fixed
  3-component model used in v0.2.0 is now one valid input among many.
- `scripts/verify_s1_s4.py` and `tests/test_against_paper.py` now load
  scenarios from `experiments/01-pilot/fixtures/` rather than building
  them inline. S1–S4 results are unchanged.

### Verified — Experiment 01
- S1–S4: unchanged from v0.2.0 (Σ Loss, Max Loss, Recovery Time,
  Completeness all match).
- S5–S8: hand-derived values match automated output row-by-row.
- Total: 39 tests pass. Coverage: 97%.
- Eight distinct capability paths among eight scenarios.


### Added
- `src/resilience_dynamics/` package: formal model, S1–S4 scenarios,
  and independent derivation of the capability trajectory.
- `scripts/verify_s1_s4.py`: row-by-row comparison against the
  hand-derived tables in `papers/01-pre-experiment-note/`.
- `tests/test_against_paper.py`: 17 tests (capability path, component
  readiness, requirement satisfaction, aggregate metrics, and a sanity
  check that the four paths are distinct).

### Verified
- All rows and aggregate metrics of S1–S4 match the v0.2 note exactly.
- `PYTHONPATH=src python3 scripts/verify_s1_s4.py` → PASS.
- `PYTHONPATH=src python3 -m pytest tests/ -v` → 17 passed.

### Fixed
- `scenarios.py`: S3 re-initialization of `c2` and `c3` now happens in a
  single time step (`reinit_multiple`), matching the note's §4.3 table.
  This was detected by the automated verification, not by manual review.



### Planned
- Independent automated derivation of the S1–S4 event tables, compared
  row-by-row against the hand-derived tables in the v0.2 pre-experiment note.
- Repository `README.md` at root (currently only present inside
  `papers/01-pre-experiment-note/`).

## [0.2.0] — 2026-12-12

### Added
- `papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md`:
  formal model, metrics, event tables S1–S4, expected outcomes, non-claims,
  open questions, derivation invariants, and change log.
- `AUTHORS.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `LICENSE`,
  `CHANGELOG.md` (this file).

### Changed
- Component readiness (§2.2) now defined over
  `M(c_i) ⊆ {(d, f) : d ∈ D, f ∈ F(d)}` — a set of (dependency, function)
  pairs — rather than over whole dependencies. This closes a definitional
  gap that contradicted the event tables in S2 and S3.
- §5 rewritten: the erroneous claim that "all four scenarios contain exactly
  one component failure event and one dependency failure event" has been
  removed and replaced by a description of the four orthogonal axes
  (failure granularity, affected component readiness, dependency restoration
  vs. re-initialization, re-initialization order).
- §5 addition: the identity `Σ Loss(S4) − Σ Loss(S1) = 0.25` is now stated
  explicitly as the re-initialization-order effect.
- §7 addition: open question on `M(c_i)` completeness.

### Unchanged
- All numerical results. Capability paths, Σ Loss, max loss, recovery time,
  and recovery completeness for S1–S4 are identical to v0.1.

## [0.1] — 2026-12-12

### Added
- Initial pre-experiment specification (rejected after internal review,
  superseded by 0.2).
- Formal model on `t ∈ {0, 1, 2, 3, 4, 5}`.
- Event tables S1–S4.
- Metrics: capability path, max capability loss, cumulative loss,
  recovery time, recovery completeness.

### Known issues (resolved in 0.2)
- §2.2 readiness definition inconsistent with the event tables in S2 and S3.
- §5 contained an incorrect claim about the event composition of the scenarios.
