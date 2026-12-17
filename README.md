<div align="center">

# Resilience Dynamics

### Functional Capability and Recovery Dynamics under Function-Level Dependency Failure

*Beyond component-level analysis: measuring how capability evolves when dependencies fail inside the functions they expose.*

[![Version](https://img.shields.io/badge/Version-0.3.0--pilot-orange)](CHANGELOG.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://python.org)
[![PyPI](https://img.shields.io/badge/PyPI-resilience--dynamics-blue?logo=pypi&logoColor=white)](https://pypi.org/project/resilience-dynamics/)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25125811-orange)](https://doi.org/10.5281/zenodo.25125811)
[![Figshare](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35306992-blue)](https://doi.org/10.6084/m9.figshare.35306992)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2F63DPB-purple)](https://doi.org/10.17605/OSF.IO/63DPB)
[![Tests](https://img.shields.io/badge/tests-39%20passed-brightgreen)](#testing-and-verification)
[![Coverage](https://img.shields.io/badge/coverage-97%25-brightgreen)](#testing-and-verification)
[![Scenarios](https://img.shields.io/badge/scenarios-8%20distinct-blue)](#key-results)
[![Pages](https://img.shields.io/badge/paper-43%20pages-blueviolet)](papers/02-full-paper/ResilienceDynamics_Paper.pdf)
[![References](https://img.shields.io/badge/references-24-blue)](#citation)
[![Figures](https://img.shields.io/badge/figures-6-blue)](#figures)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Status](https://img.shields.io/badge/Status-v0.3.0%20pilot-brightgreen)](CHANGELOG.md)

</div>

---

> [!IMPORTANT]
> **Status (v0.3.0, pilot).** v0.3.0 adds the first experiment on top of the v0.2.0 formal model: eight scenarios (S1–S8) covering shared dependency failure, function-level propagation, availability-vs-recovery, reordering, simultaneous failure, partial function recovery, a scaled model (5 components / 6 requirements), and sequential failure. The model is generalized to arbitrary component/dependency/requirement sets loaded from JSON. **39 automated tests pass** (97% coverage), with **8 distinct capability paths**. A **full research paper** (43 pages, 24 references, 6 figures) is included in `papers/02-full-paper/`.
>
> **What does not exist yet:** real institutional data, probabilities, partial satisfaction semantics, discovery of dependency structure (only declared), multi-resource parallelism, deadline-constrained scheduling, graded capability, and scaling beyond the 5-component pilot. These are open research opportunities, not commitments.
>
> **Scope:** all conclusions apply to the synthetic scenarios defined in this repository and do not generalize beyond them. See [`reports/01-pilot-summary.md`](reports/01-pilot-summary.md) for scope, results, and limits, and `papers/02-full-paper/` for the full paper.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Formal model](#formal-model)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key results](#key-results)
- [Figures](#figures)
- [Methodological choices](#methodological-choices)
- [Experimental programme](#experimental-programme)
- [Full paper](#full-paper)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [Repository structure](#repository-structure)
- [Testing and verification](#testing-and-verification)
- [What this repository does not claim](#what-this-repository-does-not-claim)
- [Threats to validity](#threats-to-validity)
- [Related work](#related-work)
- [Citation](#citation)
- [Author](#author)
- [Repositories](#repositories)
- [License](#license)

---

## Overview

**Resilience Dynamics** studies how *functional capability* evolves when dependencies fail at the **function level** rather than at the **component level**, and how the **order** of recovery events modulates the resulting capability trajectory.

It provides a research framework for answering one precise question:

> Does measuring component-level availability capture how capability actually evolves when a single function inside a shared dependency fails — and does recovery order matter?

The framework separates four levels that are usually conflated:

- **Function availability:** a single function inside a dependency is available or not.
- **Component readiness:** a component is ready iff all its mandatory functions are available and it has been re-initialized after its last loss.
- **Requirement satisfaction:** a boolean predicate over component readiness and function availability, with declared AND and OR structures.
- **Capability:** the fraction of satisfied requirements.

The project began as a v0.2.0 pre-experiment note and now includes a generalized model, eight scenarios, a first pilot experiment, and a full research paper.

## Central question

> Under function-level dependency failure, does component-level availability alone capture how functional capability evolves, and how does recovery order modulate the resulting trajectory?

**Core contribution:** *Function-level capability measurement with re-initialization-aware recovery dynamics.*

- A static analysis asks: *which component is down?*
- **Resilience Dynamics** asks: *which functions are available, which components are ready, which requirements are satisfied, and how does the capability trajectory depend on the recovery order?*

## Version history

| Version | Adds | Experiment | DOI |
|---|---|---|---|
| **v0.1** | Initial hand-derived specification (internal only, rejected) | — | n/a |
| **v0.2.0** | Formal model, event tables S1–S4, metrics, non-claims, open questions | S1–S4 | [10.5281/zenodo.25125811](https://doi.org/10.5281/zenodo.25125811) (reserved) |
| **v0.3.0** | Generalized model (JSON-loaded), S5–S8, pilot experiment, results, report, figures, full research paper (43 pages, 24 references, 6 figures), 39 tests | S1–S8 | same DOI (registered at publish) |

## Formal model

The model is defined over discrete time `t ∈ {0, 1, …, T}`.

**Primitive sets (all loaded from JSON, no fixed counts):**

- Components `C = {c1, c2, …}`
- Dependencies `D = {d1, d2, …}`, each exposing a set of functions `F(d)`
- Requirements `R = {r1, r2, …}`, each an atom or an OR-predicate over functions

**Mandatory function dependencies:**

Each component declares

```

M(c_i) ⊆ { (d, f) : d ∈ D, f ∈ F(d) }

```

**Component readiness:**

```

u(c_i, t) = 1  iff  ∀ (d,f) ∈ M(c_i): A(f,t)=1  ∧  c_i re-initialized since its last loss

```

**Requirement satisfaction:**

```

Atom:  s(r, t) = ⋀ u(c, t)  ∧  ⋀ A(f, t)
OR:    s(r, t) = u(c, t)  ∧  ( ⋁ ⋀ A(f, t) )

```

**Capability:**

```

Capability(t) = |{ r ∈ R : s(r,t)=1 }| / |R|

```

**Metrics:** capability path, max capability loss, cumulative loss, recovery time, recovery completeness. Recovery Path Efficiency is explicitly deferred (see §3 of the note).

## Scope

**In scope**

- A function-level model of component readiness and requirement satisfaction.
- Eight scenarios (S1–S8) covering shared failure, function-level propagation, availability vs recovery, reordering, simultaneity, partial function recovery, scaling, and sequential failure.
- Five metrics (capability path, max loss, cumulative loss, recovery time, recovery completeness).
- A Python package (`resilience_dynamics` 0.3.0 semantics, generalized to arbitrary sizes) with 39 tests.
- A pilot experiment with fixtures, results, a summary report.
- A full research paper (43 pages, 24 references, 6 figures) in PDF.

**Out of scope**

- Real institutional data.
- Probabilistic or graded capability.
- Implicit alternatives (only declared OR is supported).
- Discovery of dependency structure (only declared).
- Multi-resource parallelism or deadline-constrained scheduling.
- Scaling beyond the 5-component pilot.

**Deferred to a future version**

- Partial satisfaction (graded capability).
- `M(c_i)` completeness (optional vs mandatory function dependencies).
- Recovery Path Efficiency as a primary metric.

## What is measured vs. what is claimed

**Measured in v0.3.0**

- Eight scenarios S1–S8.
- Capability paths for all eight.
- Σ Loss, Max Loss, Recovery Time, Recovery Completeness for all eight.
- 39 automated tests pass.
- 43-page research paper with 24 references.

**Analytical (computed, not measured)**

- Requirement satisfaction per step.
- Component readiness per step.
- Capability per step.
- Aggregate metrics.

**Not claimed**

- Real-world validation.
- That function-level failure is the only relevant level.
- That the five metrics capture all forms of resilience.
- That any specific trajectory is "good" or "bad" in a deployed system.
- That the eight scenarios exhaust the failure/recovery space.
- That the recovery schedule is feasible in a real system.
- That Recovery Path Efficiency is computed (it is not).

## Key results

Across the eight scenarios, all starting at `Capability(0) = 1.00` and ending at `Capability(T) = 1.00`:

| Scenario | Capability path | Σ Loss | Max Loss | Recovery | Completeness |
|----------|-----------------|:------:|:--------:|:--------:|:------------:|
| S1 Shared dep. failure | 1.00, 0.50, 0.50, 0.75, 1.00, 1.00 | 1.25 | 0.50 | 3 | 1.00 |
| S2 Single-function failure | 1.00, 0.75, 0.75, 0.75, 1.00, 1.00 | 0.75 | 0.25 | 3 | 1.00 |
| S3 Dep-first recovery | 1.00, 0.25, 0.25, 0.25, 1.00, 1.00 | 2.25 | 0.75 | 3 | 1.00 |
| S4 Recovery reordering | 1.00, 0.50, 0.50, 0.50, 1.00, 1.00 | 1.50 | 0.50 | 3 | 1.00 |
| S5 Simultaneous failure | 1.00, 0.00, 0.00, 0.00, 0.25, 1.00 | 3.75 | 1.00 | 4 | 1.00 |
| S6 Partial function recovery | 1.00, 0.25, 0.25, 0.25, 0.25, 1.00 | 3.00 | 0.75 | 4 | 1.00 |
| S7 Scaled (5×6) | 1.00, 2/6, 2/6, 2/6, 1.00, 1.00 | 2.00 | 0.67 | 3 | 1.00 |
| S8 Sequential failure | 1.00, 0.50, 0.50, 0.00, 0.00, 1.00 | 3.00 | 1.00 | 4 | 1.00 |

**Eight distinct capability paths.** The automated verification in `scripts/run_experiment.py` asserts this.

### Key observations

| # | Observation | Evidence |
|---|---|---|
| O1 | Availability ≠ recovery | S1, S3, S4, S8: capability stays low after dependency returns until re-initialization |
| O2 | Function-level failure propagates through AND, not OR | S2, S6: r2 falls, r4 holds |
| O3 | Reordering changes cumulative loss | S1 vs S4: ΔΣ Loss = 0.25 with identical events |
| O4 | Simultaneous ≠ sequential | S5 vs S8: Σ Loss 3.75 vs 3.00, different trajectory shapes |
| O5 | The model scales without semantic change | S7: 5 components, 6 requirements, same rules |

## Figures

All figures are stored in `figures/`. The repository contains **6 figures** from the full research paper, generated by `scripts/figs.py`.

### Figure 1: System model

<p align="center">
  <img src="figures/Figure_01_System_Model.png" alt="Figure 1: System model" width="900">
</p>

> **Figure 1.** The framework's four levels: function availability, component readiness, requirement satisfaction, capability.

### Figure 2: Capability trajectories

<p align="center">
  <img src="figures/Figure_02_Capability_Trajectories.png" alt="Figure 2: Capability trajectories" width="900">
</p>

> **Figure 2.** Capability trajectories S1–S8. All eight paths start and end at 1.00, but differ in shape.

### Figure 3: Loss comparison

<p align="center">
  <img src="figures/Figure_03_Loss_Comparison.png" alt="Figure 3: Loss comparison" width="900">
</p>

> **Figure 3.** Cumulative and maximum loss per scenario. S5 has the largest cumulative loss (3.75); S2 the smallest (0.75).

### Figure 4: Recovery comparison

<p align="center">
  <img src="figures/Figure_04_Recovery_Comparison.png" alt="Figure 4: Recovery comparison" width="900">
</p>

> **Figure 4.** Recovery time and recovery completeness per scenario.

### Figure 5: Availability vs recovery

<p align="center">
  <img src="figures/Figure_05_Availability_vs_Recovery.png" alt="Figure 5: Availability vs recovery" width="900">
</p>

> **Figure 5.** The central distinction: availability of a dependency does not imply recovery of capability.

### Figure 6: Paired comparisons

<p align="center">
  <img src="figures/Figure_06_Paired_Comparisons.png" alt="Figure 6: Paired comparisons" width="900">
</p>

> **Figure 6.** Direct comparisons between scenarios that isolate specific structural features (e.g. S1 vs S4 for reordering, S5 vs S8 for simultaneity).

## Mobile reports view

<p align="center">
  <a href="figures/site-desktop-v3.png">
    <img src="figures/site-preview-v3-opt.png" alt="Resilience Dynamics v0.3.0: mobile view" width="320">
  </a>
</p>

<p align="center">
  <em>Resilience Dynamics v0.3.0: pilot experiment reports on mobile. Select the image to open the full desktop page.</em>
</p>

## Methodological choices

**Model**

| Parameter | Value |
|---|---|
| Time | Discrete, `t ∈ {0, …, T}` |
| Satisfaction | Boolean |
| Aggregation | Fraction of satisfied requirements |
| Alternatives | Declared OR only |
| Recovery | Re-initialization required; availability alone is not recovery |

**Evaluation protocol**

| Step | Method |
|---|---|
| Comparison | Exact (deterministic) |
| Fixtures | JSON, one per scenario |
| Events | `noop`, `fail_function`, `fail_dependency`, `return_function`, `return_dependency`, `reinit`, `reinit_multiple` |
| Multiple events per step | Supported; conflicts rejected with `ScenarioConflictError` |
| Reproducibility | JSON records, 39 tests, 97% coverage |

## Experimental programme

| Experiment | Focus | Sample | Status |
|:-:|---|---|:-:|
| **S1–S4** | Baseline (v0.2.0): shared failure, function-level, availability vs recovery, reordering | 4 scenarios | ✅ Hand-derived + verified |
| **S5** | Simultaneous failure of two dependencies | 1 scenario | ✅ Hand-derived + verified |
| **S6** | Partial function-level recovery | 1 scenario | ✅ Hand-derived + verified |
| **S7** | Scaled model (5 components, 6 requirements) | 1 scenario | ✅ Hand-derived + verified |
| **S8** | Sequential failure across two dependencies | 1 scenario | ✅ Hand-derived + verified |

**Reproducibility snapshot**

| Check | Result |
|---|---|
| Test suite | `39 / 39 passed` |
| Coverage | 97% |
| Figure scripts | Deterministic (JSON records) |
| Hand-derived values | Match automated output row-by-row |

## Full paper

A complete research paper is included in `papers/02-full-paper/`:

| File | Description | Size |
|---|---|---|
| `ResilienceDynamics_Paper.pdf` | Compiled PDF (43 pages, 24 references, 6 figures) | 1.6 MB |
| `sections/r1.md` … `r12.md` | Section sources (12 files) | ~100 KB |
| `sections/appendix.md` | Appendix source | 10.6 KB |
| `header.tex`, `before.tex` | LaTeX preamble | ~4 KB |
| `build.sh` | Build script | 902 B |
| `bg.png` | Background image | 58 KB |

The paper covers:

- Introduction and motivation
- Related work (resilience engineering, interdependent infrastructures, cascading failures, recovery-oriented computing)
- Formal model (readiness, requirement satisfaction, capability, metrics)
- Eight scenarios S1–S8
- Cross-scenario analysis (five observations)
- Discussion
- Threats to validity
- Reproducibility
- Conclusion
- 24 references (APA with DOI)
- Appendices A–D

## Installation

Requires Python 3.10+.

**From PyPI**

```bash
pip install resilience-dynamics
```

From source (development)

```bash
git clone https://github.com/gitdeeper16/ResilienceDynamics.git
cd ResilienceDynamics
pip install -e ".[dev]"
```

Quickstart

Reading the pre-experiment note (no install required)

```bash
cat papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md
```

Reading the full paper

```bash
termux-open papers/02-full-paper/ResilienceDynamics_Paper.pdf
```

Verify the baseline (S1–S4)

```bash
PYTHONPATH=src python3 scripts/verify_s1_s4.py
```

Run the full experiment (S1–S8)

```bash
PYTHONPATH=src python3 scripts/run_experiment.py
```

Generate the figures

```bash
PYTHONPATH=src python3 scripts/figs.py
```

Run the test suite

```bash
PYTHONPATH=src python3 -m pytest tests/ -v
```

Repository structure

```text
ResilienceDynamics/
├── README.md
├── CHANGELOG.md
├── CITATION.cff
├── LICENSE
├── AUTHORS.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── INSTALL.md
├── SECURITY.md
├── DEPLOY.md
├── INVENTORY.md
├── pyproject.toml
├── docker-compose.yml
├── .gitlab-ci.yml
├── .readthedocs.yaml
├── .pre-commit-config.yaml
│
├── papers/
│   ├── 01-pre-experiment-note/
│   │   ├── README.md
│   │   └── ResilienceDynamics-pre-experiment-v0.2.md
│   └── 02-full-paper/
│       ├── ResilienceDynamics_Paper.pdf   (43 pages, 1.6 MB)
│       ├── sections/
│       │   ├── r1.md … r12.md
│       │   └── appendix.md
│       ├── header.tex
│       ├── before.tex
│       ├── build.sh
│       └── bg.png
│
├── experiments/
│   └── 01-pilot/
│       ├── README.md
│       ├── fixtures/
│       │   ├── s1.json … s8.json
│       └── results/
│           ├── s1.json … s8.json
│
├── reports/
│   └── 01-pilot-summary.md
│
├── figures/
│   ├── Figure_01_System_Model.png
│   ├── Figure_02_Capability_Trajectories.png
│   ├── Figure_03_Loss_Comparison.png
│   ├── Figure_04_Recovery_Comparison.png
│   ├── Figure_05_Availability_vs_Recovery.png
│   └── Figure_06_Paired_Comparisons.png
│
├── src/resilience_dynamics/
│   ├── __init__.py
│   ├── model.py
│   ├── scenarios.py
│   ├── loader.py
│   └── derive.py
│
├── scripts/
│   ├── verify_s1_s4.py
│   ├── run_experiment.py
│   ├── plot_results.py
│   ├── resdyn.py
│   ├── figs.py
│   ├── autowidth.py
│   └── bg.py
│
├── tests/
│   ├── test_against_paper.py
│   ├── test_conflicts.py
│   ├── test_s5.py
│   ├── test_s6.py
│   ├── test_s7.py
│   └── test_s8.py
│
└── docs/                  ← empty, mirror documentation deferred
```

Testing and verification

Element Status
Formal model (§2 of the note) ✅ Complete
Event tables S1–S4 (§4 of the note) ✅ Hand-derived + verified
S5–S8 (pilot) ✅ Hand-derived + verified
Generalized model (JSON-loaded) ✅ Complete
Conflict detection ✅ 3 tests
Capability, Max Loss, Σ Loss, Recovery Time, Completeness ✅ Complete
verify_s1_s4.py ✅ PASS
run_experiment.py ✅ 8 scenarios, 8 distinct paths
figs.py ✅ 6 figures
Automated tests ✅ 39 / 39 passed
Coverage ✅ 97%
Full paper ✅ 43 pages, 24 references, 6 figures
PyPI ✅ resilience-dynamics
DOI ⏳ reserved: 10.5281/zenodo.25125811

```bash
PYTHONPATH=src python3 -m pytest tests/ -q
# 39 passed, 97% coverage
```

What this repository does not claim

· ✖ That real-world validation has been done.
· ✖ That function-level failure is the only relevant level.
· ✖ That the five metrics capture all forms of resilience.
· ✖ That any specific configuration is "more resilient" than another in a deployed system.
· ✖ That Recovery Path Efficiency is computed (it is not; it is deferred).
· ✖ That partial satisfaction is supported (only boolean).
· ✖ That implicit alternatives are inferred (only declared OR).
· ✖ That the eight scenarios exhaust the failure/recovery space.
· ✖ That a recovery order is feasible in a real system.
· ✖ That the model scales beyond the 5-component pilot.
· ✖ Production deployment or operational readiness.

Threats to validity

# Threat Description
T1 Synthetic scenarios Eight scenarios designed to isolate specific properties.
T2 Boolean satisfaction Partial satisfaction is not modelled.
T3 Declared alternatives only Only explicit OR is supported; implicit alternatives are deferred.
T4 Declared dependency structure M(c_i) is declared, not discovered.
T5 No real deployment data All scenarios are synthetic.
T6 Single implementation resilience_dynamics 0.3.0 semantics only.
T7 No probability The model is deterministic; no probabilities are estimated.
T8 Declared recovery schedule Re-initialization order is declared, not optimized.
T9 Small-scale Largest scenario has 5 components and 6 requirements.
T10 No multi-resource parallelism No scheduling or capacity constraints modelled.
T11 No deadline constraints Recovery order is fixed, not optimized under deadlines.
T12 No cost model No cost of recovery or downtime is modelled.

Related work

Area References Role
Dependency-structure measurement CryptoDiversity (Baladi, 2026, DOI 10.5281/zenodo.25034665) The question this project does not re-ask
Static measurement and scheduling QuantGuard, ChronoCert, Q-Migrate Static or deterministic properties
Resilience engineering Hollnagel et al.; Woods (2015) Conceptual background
Recovery dynamics Herroelen & Leus (2005) (SGS family) Scheduling reference
Boolean requirement logic Classical propositional logic AND/OR semantics

Resilience Dynamics is the first of the author's projects to treat behavioral time as a first-class dimension of capability measurement.

Citation

Machine-readable metadata is in CITATION.cff.

APA

Baladi, S. (2026). Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure (Version 0.3.0-pilot). Zenodo. https://doi.org/10.5281/zenodo.25125811

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@misc{baladi2026resilience,
  author    = {Baladi, Samir},
  title     = {Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure},
  year      = {2026},
  version   = {0.3.0-pilot},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25125811},
  url       = {https://doi.org/10.5281/zenodo.25125811}
}
```

</details>

Related identifiers

Resource Identifier Type
Zenodo (v0.3.0) 10.5281/zenodo.25125811 DOI
Zenodo (all versions) 10.5281/zenodo.25125810 Concept DOI
Figshare 10.6084/m9.figshare.35306992 DOI
OSF Preregistration 10.17605/OSF.IO/63DPB DOI
PyPI resilience-dynamics Package
Website (primary) https://gitdeeper16.github.io/ResilienceDynamics/
Website (backup)  https://resiliencedynamics.netlify.app/
ORCID 0009-0003-8903-0029 ORCID
Related: CryptoDiversity 10.5281/zenodo.25034665 Related DOI

Author

Samir Baladi, Principal Investigator and Lead Developer, Ronin Institute / Rite of Renaissance

 
Email gitdeeper@gmail.com
ORCID 0009-0003-8903-0029
Zenodo (this project) 10.5281/zenodo.25125811
PyPI resilience-dynamics
GitHub gitdeeper16/ResilienceDynamics

Repositories

The project is mirrored on the following platforms. All mirrors track the same history.

Platform URL
GitHub github.com/gitdeeper16/ResilienceDynamics
GitLab gitlab.com/gitdeeper16/ResilienceDynamics
Gitea gitea.com/gitdeeper16/ResilienceDynamics
Codeberg codeberg.org/gitdeeper16/ResilienceDynamics
Bitbucket bitbucket.org/gitdeeper16/ResilienceDynamics
PyPI pypi.org/project/resilience-dynamics

License

Documentation and paper: CC BY 4.0. Code: MIT (see LICENSE).

---

<div align="center">

Resilience Dynamics v0.3.0-pilot

Functional Capability and Recovery Dynamics under Function-Level Dependency Failure

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

DOI: 10.5281/zenodo.25125811 · ORCID: 0009-0003-8903-0029

Pre-experiment + first pilot experiment + full research paper.

</div>
