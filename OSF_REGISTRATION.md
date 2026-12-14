# OSF Preregistration — Resilience Dynamics

**Title:** Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure

**Author:** Samir Baladi  
Ronin Institute / Rite of Renaissance  
gitdeeper@gmail.com  
ORCID: 0009-0003-8903-0029

**OSF DOI:** [10.17605/OSF.IO/63DPB](https://doi.org/10.17605/OSF.IO/63DPB)  
**Registration type:** OSF Preregistration  
**Date registered:** 2026-12-13  
**Status:** Registered

---

## Overview

This document records the OSF preregistration for the Resilience Dynamics
project. The preregistration fixes the research questions, the research
design, the sampling strategy, the variables, the analysis plan, and the
context of the study before the automated verification is presented as
evidence.

The preregistration is one of three deposits:

| Platform | Identifier | Status |
|----------|------------|--------|
| Zenodo | [10.5281/zenodo.25125811](https://doi.org/10.5281/zenodo.25125811) | Reserved |
| Figshare | [10.6084/m9.figshare.35306992](https://doi.org/10.6084/m9.figshare.35306992) | Registered |
| OSF | [10.17605/OSF.IO/63DPB](https://doi.org/10.17605/OSF.IO/63DPB) | Registered |

---

## Registration Contents

### 1. Research Questions and Hypotheses

**Primary research question:**
Under function-level dependency failure, does component-level availability
alone capture how functional capability evolves, and how does the order of
recovery events modulate the resulting capability trajectory?

**Secondary questions:**
1. Does function-level failure propagate differently through AND-connected
   requirements than through OR-connected requirements?
2. Does recovery reordering change cumulative capability loss when the
   event multiset is held constant?
3. Does simultaneous failure of two dependencies differ from sequential
   failure of the same two dependencies in both cumulative loss and
   trajectory shape?
4. Does the model scale to larger component and requirement sets without
   changing its semantics?

**Hypotheses:**
- **H1:** Availability of a dependency is not sufficient for capability
  recovery; re-initialization of affected components is required.
- **H2:** Function-level failure propagates through AND-connected
  requirements but is absorbed by OR-connected requirements.
- **H3:** Reordering recovery events changes cumulative loss even when the
  event multiset is identical.
- **H4:** Simultaneous failure produces a different trajectory from
  sequential failure.
- **H5:** The model scales to 5 components and 6 requirements without
  changing the semantics of readiness or satisfaction.

All hypotheses are tested against constructed scenarios with
deterministic, hand-derived values.

### 2. Foreknowledge of Data or Evidence

**Selection:** Data does not yet exist. No part of the data that will be
used for this analysis plan exists, and no part will be generated until
after this plan is registered.

**Explanation:** The project uses synthetic scenarios constructed from a
formal model, not empirical data. The hand-derived values in the
pre-experiment note (v0.2.0) are a design specification, not observations:
they are the deterministic consequence of the model and the event tables,
computed before any code existed.

Actions taken to reduce unintended influence:

1. The hand-derived values were fixed in the pre-experiment note (v0.2.0)
   before the automated implementation was written. The note is deposited
   on Zenodo (DOI 10.5281/zenodo.25125811, reserved) as a frozen artifact.
2. The automated implementation is a separate module
   (`src/resilience_dynamics/`) that loads scenarios from JSON fixtures and
   derives capability trajectories without reference to the hand-derived
   values. It does not read the expected values.
3. The comparison between hand-derived and automated values is performed by
   an independent script (`scripts/verify_s1_s4.py` and `tests/test_*.py`)
   that loads the expected values from a source separate from the
   implementation.
4. Any mismatch between hand-derived and automated values is treated as a
   signal, not as a bug to paper over. The one mismatch that occurred
   (S3 re-initialization at t=4) was resolved by correcting the scenario
   definition, not by adjusting the expected values.
5. The order of operations is documented in Appendix B of the pre-experiment
   note: hand derivation first, automated verification second. The automated
   verification confirms the hand derivation; it does not replace it.

### 3. Research Design

**Study type:** Simulation study

**Intention for causal interpretation:** No causal relationship inferred

**Blinding:** No blinding is involved.

**Study design:**

The study is a deterministic simulation of eight constructed scenarios.
Each scenario is defined by:

- A set of components (3 or 5)
- A set of dependencies (3 or 4), each exposing a set of functions
- A set of requirements (4 or 6), each an atom or an OR-predicate over
  functions
- A mandatory function map `M(c_i)` that declares which (dependency,
  function) pairs each component requires
- A sequence of events at discrete time steps t = 0..5

The eight scenarios:

| Scenario | Description | Size |
|----------|-------------|------|
| S1 | Shared dependency failure | 3c / 4r / 3d |
| S2 | Single-function failure | 3c / 4r / 3d |
| S3 | Dependency-first recovery | 3c / 4r / 3d |
| S4 | Recovery reordering | 3c / 4r / 3d |
| S5 | Simultaneous dependency failure | 3c / 4r / 3d |
| S6 | Partial function-level recovery | 3c / 4r / 3d |
| S7 | Scaled model | 5c / 6r / 4d |
| S8 | Sequential failure across two dependencies | 3c / 4r / 3d |

**Design parameters:**
- Between-scenario comparison: each scenario is independent.
- Within-scenario time series: repeated measures over t = 0..5.
- No counterbalancing: the events are declared, not randomized.

**Outcomes at each time step:**
- `u(c_i, t)`: component readiness (0 or 1)
- `s(r, t)`: requirement satisfaction (0 or 1)
- `Capability(t)`: fraction of satisfied requirements

**Aggregate metrics per scenario:**
- Capability path: `Capability(0..5)`
- Max capability loss: `max_t (Capability(0) − Capability(t))`
- Cumulative loss: `Σ_{t=1}^{5} (1 − Capability(t))`
- Recovery time: `t' − t0`
- Recovery completeness: `Capability(5) / Capability(0)`

**Randomization:** Not applicable. The study is deterministic.

### 4. Sampling

**Data collection procedures:**

This study does not collect empirical data from human subjects,
institutions, or real systems. Instead, it constructs a set of eight
synthetic scenarios from a formal model.

The procedure:

1. Define the eight scenarios in JSON fixtures.
2. Derive capability trajectories by hand from the formal model, before any
   code is written.
3. Implement a general-purpose model that loads scenarios from JSON and
   derives capability trajectories independently of the hand-derived values.
4. Compare the automated output against the hand-derived values row by row.
5. Report any mismatch as a signal, not as a bug to paper over.

**Sample size:**

| Scenario | Components | Requirements | Dependencies | Time steps |
|----------|------------|--------------|--------------|------------|
| S1–S6, S8 | 3 | 4 | 3 | 6 |
| S7 | 5 | 6 | 4 | 6 |

Total: 8 scenarios × 6 time steps = **48 capability observations**.

**Sample size rationale:** Fixed by design, not by statistical power. The
eight scenarios isolate distinct structural features. Adding more scenarios
would not increase statistical power (there is no probability model);
removing a scenario would eliminate a feature.

**Starting and stopping rules:**
- Starting: hand-derived values are fixed before implementation.
- Stopping: automated implementation reproduces every hand-derived value
  row by row, with no mismatch.

### 5. Variables

**Manipulated variables:**

- **Model size:** 3c/4r/3d (S1–S6, S8) vs. 5c/6r/4d (S7)
- **Event type:** `fail_dependency`, `fail_function`, `return_dependency`,
  `return_function`, `reinit`, `reinit_multiple`, `noop`
- **Event sequence and timing:** seven distinct sequences (S1–S8)

**Measured variables:**

Primitive:
- `A(f, t)`: function availability (binary)
- `u(c_i, t)`: component readiness (binary)
- `s(r, t)`: requirement satisfaction (binary)

Derived:
- `Capability(t)`: fraction of satisfied requirements (real in [0, 1])
- Capability path
- Max capability loss
- Cumulative loss
- Recovery time
- Recovery completeness

**Covariates:** None.

**Variables used for subsetting:** None.

**Indices:** Defined in §7 of the pre-experiment note and §3 of the full
paper.

### 6. Analysis Plan

**Statistical models:** None. The model is deterministic and the
comparisons are exact.

The analysis plan is a set of deterministic checks, organized in three
layers:

- **Layer 1 — Model computation:** Each scenario's trajectory and metrics
  are computed by the general-purpose implementation.
- **Layer 2 — Hand-derived vs automated comparison:** Each row and each
  aggregate metric is compared exactly (no tolerance).
- **Layer 3 — Cross-scenario checks:** The eight capability paths must be
  distinct.

**Controls:**
- Positive control: S1 is a reference scenario whose values are fixed.
- Negative control: two scenarios must not produce the same path.
- Manipulation check: S7 must produce Capability values in multiples of
  1/6, not 1/4.

**Inference criteria:** Binary. All checks pass, or at least one fails. No
p-value, no Bayes factor, no model fit index.

**Data inclusion and exclusion:** All 48 observations are included. No
exclusions.

**Missing data:** None. If a computation fails, it is reported as an error,
not as a missing value.

**Other planned analysis:**
- JSON result serialization
- Figure generation (6 figures)
- Cross-scenario observation summary (5 observations)
- Full research paper (43 pages)

### 7. Context and Additional Information

**Pre-registration status:**

This registration is prospective. The pre-experiment note (v0.2.0) and the
full research paper (43 pages) already exist and are deposited on Zenodo
(DOI 10.5281/zenodo.25125811, reserved) and Figshare
(DOI 10.6084/m9.figshare.35306992, registered). The hand-derived values are
fixed in the pre-experiment note. The automated implementation is described
in the paper.

**Relationship to CryptoDiversity:**

This project is the second in a series. The first, CryptoDiversity
(Baladi, 2026, DOI 10.5281/zenodo.25034665), measures the *static* structure
of dependencies. Resilience Dynamics answers a different question: "given
that graph, how does capability evolve when a function fails and recovers?".
The distinction is between structure (static) and behavior (dynamic).

**What this registration does not cover:**
- Real institutional data (none is used).
- Probabilistic or graded capability (not modelled).
- Implicit alternatives (only declared OR is supported).
- Discovery of dependency structure (only declared).
- Multi-resource parallelism or deadline-constrained scheduling.
- Scaling beyond the 5-component pilot.

These are open research opportunities, not commitments.

**What this registration supports:**
1. Fix the model and the hand-derived values before automated verification.
2. Make the comparison between hand-derived and automated values auditable.
3. Provide a clear record of what the study does and does not claim.
4. Serve as the basis for a future v1.0.0 release if the model is extended.

**Note on the word "pilot":**

The eight scenarios are described as a "pilot" because they are the first
experiment on the model. The word is not used to suggest that the study is
preliminary. The results are deterministic consequences of the model and
the event tables. The word "pilot" indicates that the scope is limited to
the eight constructed scenarios and does not extend to empirical validation.

---

## Citation

**APA:**

> Baladi, S. (2026, December 13). *Resilience Dynamics: Functional Capability
> and Recovery Dynamics under Function-Level Dependency Failure*. OSF.
> https://doi.org/10.17605/OSF.IO/63DPB

**MLA:**

> Baladi, Samir. "Resilience Dynamics: Functional Capability and Recovery
> Dynamics Under Function-level Dependency Failure." OSF, 13 Dec. 2026.
> Web.

**Chicago:**

> Baladi, Samir. 2026. "Resilience Dynamics: Functional Capability and
> Recovery Dynamics Under Function-level Dependency Failure." OSF.
> December 13. doi:10.17605/OSF.IO/63DPB.

---

## Metadata

| Field | Value |
|-------|-------|
| Resource type | OSF Preregistration |
| Registry | OSF Registries |
| Date created | 2026-12-13 |
| Date registered | 2026-12-13 |
| Subjects | Engineering; Risk Analysis; Software Engineering; Computer Sciences; Physical Sciences and Mathematics; Systems and Communications |
| Tags | Capability Dynamics; Capability Loss; Component Reinitialization; Computational Verification; Dependency Failure; Deterministic Modeling; Event-Driven Simulation; Failure and Recovery Sequences; Functional Capability; Functional Resilience; Function-Level Recovery; Partial Degradation; Recovery Completeness; Recovery Dynamics; Recovery Time; Reliability Engineering; Resilience Dynamics; Resilience Measurement; Scalability; Sequential Failures; Simultaneous Failures; Structured Failure; System Resilience |
| License | CC BY 4.0 |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
