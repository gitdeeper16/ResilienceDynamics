# Resilience Dynamics Repository Inventory

**Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure**

Version: 0.3.0-pilot
Date: 2026-12-13
DOI (reserved): [10.5281/zenodo.25125811](https://doi.org/10.5281/zenodo.25125811)

---

## Root documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview, version history, formal model, results, figures, citation |
| `AUTHORS.md` | Author and affiliation |
| `CONTRIBUTING.md` | Contribution guidelines |
| `CODE_OF_CONDUCT.md` | Community standards |
| `CHANGELOG.md` | Version history |
| `CITATION.cff` | Citation metadata (CFF) |
| `LICENSE` | Split license (CC BY 4.0 + MIT) |
| `SECURITY.md` | Security policy |
| `INSTALL.md` | Installation guide |
| `DEPLOY.md` | Deployment policy |
| `INVENTORY.md` | This file |
| `pyproject.toml` | Package definition |
| `docker-compose.yml` | Placeholder for verification service |
| `.gitlab-ci.yml` | CI (spec presence check) |
| `.pre-commit-config.yaml` | Formatting and linting hooks |
| `.readthedocs.yaml` | Read the Docs placeholder |

---

## Papers

### Pre-experiment note

| File | Purpose | Lines |
|------|---------|-------|
| `papers/01-pre-experiment-note/README.md` | Folder description | — |
| `papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md` | Full specification (v0.2.0) | 253 |

### Full research paper

| File | Purpose | Size |
|------|---------|------|
| `papers/02-full-paper/ResilienceDynamics_Paper.pdf` | Compiled PDF (43 pages, 24 references, 6 figures) | 1.6 MB |
| `papers/02-full-paper/sections/r1.md` … `r12.md` | Section sources (12 files) | ~100 KB total |
| `papers/02-full-paper/sections/appendix.md` | Appendix source | 10.6 KB |
| `papers/02-full-paper/header.tex` | LaTeX header | 1.4 KB |
| `papers/02-full-paper/before.tex` | LaTeX preamble | 2.5 KB |
| `papers/02-full-paper/build.sh` | Build script | 902 B |
| `papers/02-full-paper/bg.png` | Background image | 58 KB |

---

## Source code

| File | Purpose |
|------|---------|
| `src/resilience_dynamics/__init__.py` | Package entry point |
| `src/resilience_dynamics/model.py` | Formal model (generalized, JSON-loaded) |
| `src/resilience_dynamics/scenarios.py` | Event factories |
| `src/resilience_dynamics/loader.py` | JSON loader with conflict detection |
| `src/resilience_dynamics/derive.py` | Trajectory derivation |

---

## Scripts

### Experiment scripts

| File | Purpose |
|------|---------|
| `scripts/verify_s1_s4.py` | Row-by-row check of S1–S4 vs. v0.2.0 note |
| `scripts/run_experiment.py` | Runs all fixtures, writes results |
| `scripts/plot_results.py` | Generates three figures |

### Paper-build scripts (from sources)

| File | Purpose |
|------|---------|
| `scripts/resdyn.py` | Paper model / analysis |
| `scripts/figs.py` | Figure generation |
| `scripts/autowidth.py` | Layout adjustment |
| `scripts/bg.py` | Background image generator |

---

## Tests

| File | Tests | Purpose |
|------|:-----:|---------|
| `tests/test_against_paper.py` | 4 | S1–S4 vs. v0.2.0 note |
| `tests/test_conflicts.py` | 3 | Conflict detection in simultaneous events |
| `tests/test_s5.py` | 4 | S5 — simultaneous failure |
| `tests/test_s6.py` | 4 | S6 — partial function recovery |
| `tests/test_s7.py` | 5 | S7 — scaled model |
| `tests/test_s8.py` | 6 | S8 — sequential failure |
| **Total** | **39** | Coverage: 97% |

---

## Experiments

| File | Purpose |
|------|---------|
| `experiments/01-pilot/README.md` | Experiment description and schema |
| `experiments/01-pilot/fixtures/s1.json` … `s8.json` | Scenario definitions |
| `experiments/01-pilot/results/s1.json` … `s8.json` | Derived trajectories and metrics |

---

## Reports

| File | Purpose | Lines |
|------|---------|-------|
| `reports/01-pilot-summary.md` | Experiment 01 summary | 180 |

---

## Figures

### From Experiment 01 (v0.3.0)

| File | Dimensions | Size |
|------|------------|------|
| `figures/fig01_capability_paths.png` | 1500 × 900 | ~140 KB |
| `figures/fig02_loss_comparison.png` | 1500 × 900 | ~52 KB |
| `figures/fig03_recovery_comparison.png` | 1800 × 750 | ~56 KB |

### From the full paper

| File | Size |
|------|------|
| `figures/Figure_01_System_Model.png` | 275 KB |
| `figures/Figure_02_Capability_Trajectories.png` | 440 KB |
| `figures/Figure_03_Loss_Comparison.png` | 148 KB |
| `figures/Figure_04_Recovery_Comparison.png` | 142 KB |
| `figures/Figure_05_Availability_vs_Recovery.png` | 309 KB |
| `figures/Figure_06_Paired_Comparisons.png` | 253 KB |

---

## Empty directories (intentional)

| Directory | Reason |
|-----------|--------|
| `docs/` | Mirror documentation not yet created |

---

## Verification summary

| Check | Result |
|-------|--------|
| `verify_s1_s4.py` | PASS |
| `run_experiment.py` | 8 scenarios, 8 distinct paths |
| `pytest tests/` | 39 passed |
| Coverage | 97% (219 statements, 6 missed) |
| Hand-derived vs. automated | Match row-by-row for S1–S8 |

---

## Identifiers

| Resource | Identifier |
|----------|------------|
| Zenodo (v0.3.0, reserved) | [10.5281/zenodo.25125811](https://doi.org/10.5281/zenodo.25125811) |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |
| GitHub | [gitdeeper16/ResilienceDynamics](https://github.com/gitdeeper16/ResilienceDynamics) |
| GitLab | [gitdeeper16/ResilienceDynamics](https://gitlab.com/gitdeeper16/ResilienceDynamics) |
| Gitea | [gitdeeper16/ResilienceDynamics](https://gitea.com/gitdeeper16/ResilienceDynamics) |
| Codeberg | [gitdeeper16/ResilienceDynamics](https://codeberg.org/gitdeeper16/ResilienceDynamics) |
| Bitbucket | [gitdeeper16/ResilienceDynamics](https://bitbucket.org/gitdeeper16/ResilienceDynamics) |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
