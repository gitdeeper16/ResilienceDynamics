# Resilience Dynamics — Pre-experiment Note (0.2.0)

**Status:** pre-experiment specification · **Scope:** hand derivation prior to any software implementation of the full experiment

---

## 1. Research Question

How does **functional capability** evolve when dependencies fail at the **function level** rather than at the **component level**, and how does the **order** of recovery events modulate the resulting capability trajectory?

The question is deliberately narrow. It is not about measuring dependency structure (that is the subject of *CryptoDiversity*); it is about the **behavioral dynamics** that arise once structure exists and changes over time.

---

## 2. Formal Model

### 2.1 Primitive sets

We fix a discrete-time deterministic model on `t ∈ {0, 1, 2, 3, 4, 5}` (T = 5).

- **Components** `C = {c₁, c₂, c₃}` — units of re-initialization.
- **Dependencies** `D = {d₁, d₂, d₃}` — shared resources, each exposing a set of internal functions:
  - `d₁ = {f1}`
  - `d₂ = {f2a, f2b}`
  - `d₃ = {f3}`
- **Functional requirements** `R = {r₁, r₂, r₃, r₄}` — the unit at which capability is measured.

### 2.2 Component readiness

The readiness of a component is declared **at the function level**, not at the dependency level. A component's mandatory function dependencies form a set of pairs:

```

M(c_i) ⊆ { (d, f) : d ∈ D, f ∈ F(d) }

```

For the pilot:

| Component | Mandatory function dependencies M(c_i) |
|---|---|
| c₁ | {(d₁, f1)} |
| c₂ | {(d₁, f1), (d₂, f2a), (d₂, f2b)} |
| c₃ | {(d₂, f2a)} |

The readiness of a component is then:

```

u(c_i, t) = 1  ⟺
(i)  ∀ (d,f) ∈ M(c_i): A(f, t) = 1,  and
(ii) c_i has been re-initialized since its last readiness loss.

```

**Constraint adopted.** Failure of a single mandatory function lowers the readiness of the component that declares it, but does **not** disable other functions of the same dependency, and does **not** make the dependency itself unavailable. This is the level at which Resilience Dynamics operates: function-level propagation, not dependency-level collapse. A model that treats a shared dependency as a monolith cannot express this distinction.

### 2.3 Requirement satisfaction

Each requirement is expressed as a boolean predicate over `u(·,t)` and `A(·,t)`:

```

s(r₁,t) = u(c₁,t) ∧ A(f1,t)
s(r₂,t) = u(c₁,t) ∧ u(c₂,t) ∧ A(f1,t) ∧ A(f2a,t) ∧ A(f2b,t)
s(r₃,t) = u(c₃,t) ∧ A(f2a,t)
s(r₄,t) = u(c₃,t) ∧ ( A(f3,t) ∨ A(f2b,t) )

```

`r₂` is the **only requirement spanning two components**; `r₄` is the **only requirement with a declared alternative**; `r₃` depends on a **single function inside a shared dependency**, and is therefore the requirement that cannot be represented at the component level alone.

### 2.4 Capability

```

Capability(t) = (1/M) · Σ_{j=1..M} s(r_j, t),    M = 4,    Capability(0) = 1.0

```

Satisfaction is **binary**: a requirement is either fully met or not met. Partial satisfaction is intentionally excluded from v0.2 (see §7).

---

## 3. Metrics

| Metric | Definition |
|---|---|
| **Capability path** | the sequence Capability(0..5) |
| **Max capability loss** | max_t (Capability(0) − Capability(t)) |
| **Cumulative loss** | Σ Loss = Σ_{t=1}^{5} (1 − Capability(t)) |
| **Recovery time** | number of steps from first loss to Capability(t) = Capability(0) |
| **Recovery completeness** | Capability(5) / Capability(0) |

A fifth metric, **Recovery Path Efficiency** (ΔCapability / Δt along the recovery interval), is a candidate derived measure. It is not computed or reported in v0.2 and remains deferred pending characterization of its relationship to cumulative and maximum capability loss.

---

## 4. Experiment 1 — Event Tables and Hand Derivation

The four scenarios share the same component set, the same declared mandatory-dependency map M(c_i), the same requirement predicates, and the same initial capability. They differ in **four orthogonal axes**: failure granularity (component-level vs function-level), which component readiness is affected, whether dependency restoration precedes re-initialization, and the order of re-initialization. No scenario isolates a single axis; the pairing is deliberate, and the resulting Σ Loss values are the observable.

The event tables below are part of the model, not an appendix: they are the definition of the transition sequence that produces the Capability path.

### 4.1 S1 — Shared dependency failure

`d₁` fails at t=1, returns at t=2; `c₁` re-initializes at t=3, `c₂` at t=4.

| t | Event | Available functions | u(c₁,c₂,c₃) | s(r₁,r₂,r₃,r₄) | Capability | Loss |
|---|---|---|---|---|---|---|
| 0 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 1 | d₁ fails | f2a, f2b, f3 | 0,0,1 | 0,0,1,1 | 0.50 | 0.50 |
| 2 | d₁ returns | f1, f2a, f2b, f3 | 0,0,1 | 0,0,1,1 | 0.50 | 0.50 |
| 3 | c₁ re-init | f1, f2a, f2b, f3 | 1,0,1 | 1,0,1,1 | 0.75 | 0.25 |
| 4 | c₂ re-init | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 5 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |

**Σ Loss = 1.25 · Max loss = 0.50 · Recovery = 3 steps · Completeness = 1.00**

*Reading:* dependency availability is restored at t=2, but r₁ and r₂ do not recover until their components re-initialize. Component readiness is the binding constraint, not dependency availability.

### 4.2 S2 — Single-function failure inside a dependency

`f2b` fails at t=1, returns at t=3. `c₂` re-initializes at t=4. No re-initialization of `c₃` occurs because u(c₃,t) remains 1 throughout: `f2a` stays available and the alternative `f3` in r₄ is unaffected.

| t | Event | Available functions | u(c₁,c₂,c₃) | s(r₁,r₂,r₃,r₄) | Capability | Loss |
|---|---|---|---|---|---|---|
| 0 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 1 | f2b fails | f1, f2a, f3 | 1,0,1 | 1,0,1,1 | 0.75 | 0.25 |
| 2 | — | f1, f2a, f3 | 1,0,1 | 1,0,1,1 | 0.75 | 0.25 |
| 3 | f2b returns | f1, f2a, f2b, f3 | 1,0,1 | 1,0,1,1 | 0.75 | 0.25 |
| 4 | c₂ re-init | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 5 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |

**Σ Loss = 0.75 · Max loss = 0.25 · Recovery = 3 steps · Completeness = 1.00**

*Reading:* the failure of a single function inside d₂ propagates through the **AND** in r₂ (which declares f2b mandatory for c₂) but is absorbed by the **OR** in r₄ (where f3 continues to satisfy the alternative for c₃). c₃ is **not** forced to re-initialize; only c₂ is. This is the case that cannot be represented at component level: d₂ is neither fully available nor fully unavailable, and c₃ remains fully ready while c₂ degrades.

### 4.3 S3 — Dependency restored before dependent components

`d₂` fails at t=1, returns at t=2. Re-initialization of `c₂` and `c₃` is delayed until t=4.

| t | Event | Available functions | u(c₁,c₂,c₃) | s(r₁,r₂,r₃,r₄) | Capability | Loss |
|---|---|---|---|---|---|---|
| 0 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 1 | d₂ fails | f1, f3 | 1,0,0 | 1,0,0,0 | 0.25 | 0.75 |
| 2 | d₂ returns | f1, f2a, f2b, f3 | 1,0,0 | 1,0,0,0 | 0.25 | 0.75 |
| 3 | — | f1, f2a, f2b, f3 | 1,0,0 | 1,0,0,0 | 0.25 | 0.75 |
| 4 | c₂, c₃ re-init | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 5 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |

**Σ Loss = 2.25 · Max loss = 0.75 · Recovery = 3 steps · Completeness = 1.00**

*Reading:* restoring dependency availability at t=2 has **no effect** on Capability because no dependent component has been re-initialized. r₄ is lost at t=1 not because `f3 ∨ f2b` fails (both are restored by t=2) but because u(c₃,t)=0, which blocks s(r₄,t) from the left. Availability ≠ recovery; a dynamic account must distinguish them.

### 4.4 S4 — Same events, different re-initialization order

Identical to S1, except `c₂` re-initializes at t=3 and `c₁` at t=4.

| t | Event | Available functions | u(c₁,c₂,c₃) | s(r₁,r₂,r₃,r₄) | Capability | Loss |
|---|---|---|---|---|---|---|
| 0 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 1 | d₁ fails | f2a, f2b, f3 | 0,0,1 | 0,0,1,1 | 0.50 | 0.50 |
| 2 | d₁ returns | f1, f2a, f2b, f3 | 0,0,1 | 0,0,1,1 | 0.50 | 0.50 |
| 3 | c₂ re-init | f1, f2a, f2b, f3 | 0,1,1 | 0,0,1,1 | 0.50 | 0.50 |
| 4 | c₁ re-init | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |
| 5 | — | f1, f2a, f2b, f3 | 1,1,1 | 1,1,1,1 | 1.00 | 0.00 |

**Σ Loss = 1.50 · Max loss = 0.50 · Recovery = 3 steps · Completeness = 1.00**

*Reading:* initializing c₂ before c₁ produces **no Capability gain** at t=3, because r₂ conjoins both. The order S4 (c₂ → c₁) is strictly dominated by S1 (c₁ → c₂) under this dependency structure. Same events, same recovery time, different cumulative loss: 1.50 vs 1.25.

### 4.5 Summary of hand-derived paths

| Scenario | Capability(0..5) | Σ Loss | Max loss | Recovery time | Completeness |
|---|---|---|---|---|---|
| S1 Shared dep. failure | 1.00, 0.50, 0.50, 0.75, 1.00, 1.00 | **1.25** | 0.50 | 3 | 1.00 |
| S2 Single-function failure | 1.00, 0.75, 0.75, 0.75, 1.00, 1.00 | **0.75** | 0.25 | 3 | 1.00 |
| S3 Dep-first recovery | 1.00, 0.25, 0.25, 0.25, 1.00, 1.00 | **2.25** | 0.75 | 3 | 1.00 |
| S4 Recovery reordering | 1.00, 0.50, 0.50, 0.50, 1.00, 1.00 | **1.50** | 0.50 | 3 | 1.00 |

All four paths share Capability(0) = 1.00, identical total recovery time (3 steps), and identical final completeness (1.00). They differ **only in the shape of Capability(t)** — that is, in the cumulative loss.

Two specific discriminators emerge:

- **Function-level vs component-level.** In S2, c₃ never loses readiness because the OR in r₄ is satisfied by f3; only c₂ is forced into re-initialization. A model that treats d₂ as a monolith cannot produce this distinction.
- **Availability vs recovery.** In S3, dependency availability is restored at t=2 while Capability remains at its minimum until t=4. Treating recovery as "the dependency is back" systematically overestimates recovery; treating it as "the component is ready" systematically underestimates the role of the dependency. Both clauses are required.

---

## 5. Expected Outcomes (of the hand derivation)

The derivation above demonstrates, on paper, that the hypothesis

> *Two systems with identical initial functional capability can exhibit different capability-loss and recovery trajectories under different failure and recovery sequences*

holds within the chosen model, and that this differentiation is **invisible to a static, component-level analysis**. In particular, S1 and S4 share the same structure, the same failure event, and the same total recovery time, yet differ in cumulative loss by exactly:

```

Σ Loss(S4) − Σ Loss(S1) = 0.25

```

This difference is attributable **solely to the re-initialization order**. Likewise, S2 shows that failure of a single function does not imply loss of all requirements associated with the same dependency: r₄ continues to hold through the alternative f3, while r₂ falls because f2b is declared mandatory for c₂. The distinction is invisible to a model that treats the dependency as the atomic unit.

These results are the **deterministic consequence** of the model and event tables in §2 and §4, computed by hand. They are not execution results; they are the specification against which an independent implementation has been checked.

## 6. Non-claims

This note does **not** claim:

- that the metrics generalize beyond the four-requirement, three-component model fixed here;
- that binary satisfaction is the correct abstraction for all classes of systems (see §7);
- that the four scenarios exhaust the failure/recovery space;
- that the hand-derived values constitute *execution results* — they are the **deterministic consequence** of the model and event tables, computed by hand before any code existed; the code that now exists merely re-derives these same values;
- that the four paths demonstrate a *statistical* distinction; they demonstrate an *analytic* one.

## 7. Open Questions

- **Partial satisfaction.** Replacing binary s(r,t) with a graded measure requires an aggregation function; candidates (min, mean, weighted) each carry an assumption that v0.2 avoids.
- **Alternative structures.** r₄ uses a declared OR; whether *implicit* alternatives should be inferred (e.g. two components jointly satisfying a requirement) is deferred.
- **Recovery Path Efficiency.** The ΔCapability/Δt measure is deferred: it is not computed or reported in v0.2. Its relationship to cumulative and maximum capability loss must be characterized before it can be promoted to a metric.
- **Scaling.** With |C| = 3, |R| = 4, |D| = 3, hand derivation is tractable and auditable. The scaling boundary at which hand derivation ceases to be a meaningful check is unknown.
- **M(c_i) completeness.** The current map declares only the function dependencies that are *necessary* for readiness; whether a function dependency can be declared *optional* for a component without contradicting the AND semantics of §2.2 is open.

---

## Appendix A — Derivation invariants

For auditors: the following invariants were enforced while computing each table.

1. u(c_i,t) drops to 0 at the first t where any (d,f) ∈ M(c_i) becomes unavailable.
2. u(c_i,t) returns to 1 only on a re-initialization event for c_i that occurs **after** the failure that caused the loss.
3. s(r_j,t) = 1 requires **all** conjuncts to be simultaneously true at t.
4. Σ Loss = Σ_{t=1}^{5} (1 − Capability(t)); the t=0 term is excluded because Capability(0)=1 by construction.
5. Recovery time is measured from the first t with Capability(t) < 1.0 to the first t' with Capability(t') = 1.0 and Capability(t'') = 1.0 for all subsequent t''.

---

## Appendix B — Change log from v0.1

- **§2.2 rewritten.** Component readiness now defined over M(c_i) ⊆ {(d,f)} rather than over whole dependencies. This closes a definitional gap in v0.1, where the written definition of readiness contradicted the event tables in S2 and S3.
- **§2.2 constraint added.** Failure of a single mandatory function does not disable the dependency nor its other functions; propagation is function-level by design.
- **§5 rewritten.** The erroneous claim that "all four scenarios contain exactly one component failure event and one dependency failure event" has been removed and replaced by a description of the four orthogonal axes.
- **§5 addition.** The identity Σ Loss(S4) − Σ Loss(S1) = 0.25 is now stated explicitly as the reordering effect.
- **§7 addition.** Open question on M(c_i) completeness added.
- **No numerical result has changed.** The Capability paths, Σ Loss values, max losses, recovery times, and completeness values of S1–S4 are identical to v0.1.
- **Automated verification performed.** The model and event tables have been independently implemented in `src/resilience_dynamics/` and checked row-by-row against the hand-derived tables. All 17 tests pass; coverage 98%. See `scripts/verify_s1_s4.py` and `tests/test_against_paper.py`.

---

**Note on framing.** This document is a **pre-experiment note**: the numerical tables are the deterministic consequence of the model and event tables in §2 and §4, obtained by hand. They are the specification against which the independent implementation in `src/resilience_dynamics/` has been checked — not a substitute for that implementation.
