# Experiment 01 — Pilot

Baseline scenarios S1–S4 and new scenarios S5–S8, expressed as JSON
fixtures and executed by the same general model that produced v0.2.0.

## Scope

- Components, dependencies, requirements, and M(c) are **loaded from JSON**.
- The model evaluates readiness, requirement satisfaction, and capability
  without assuming a fixed number of components or requirements.
- Events operate at the dependency level and the function level.
- No composite or probabilistic metrics. No recovery mechanisms not
  defined in the v0.2.0 model.

## Baseline invariants

S1–S4 must reproduce the v0.2.0 capability paths and aggregate metrics
exactly. Any drift is a regression, not a refinement.

## Scenario schema

```json
{
  "name": "S1",
  "description": "Shared dependency failure",
  "components": ["c1", "c2", "c3"],
  "dependencies": {
    "d1": ["f1"],
    "d2": ["f2a", "f2b"],
    "d3": ["f3"]
  },
  "requirements": {
    "r1": {"kind": "atom", "component": "c1", "functions": ["f1"]},
    "r2": {"kind": "atom", "components": ["c1", "c2"],
           "functions": ["f1", "f2a", "f2b"]},
    "r3": {"kind": "atom", "component": "c3", "functions": ["f2a"]},
    "r4": {"kind": "or", "component": "c3",
           "alternatives": [["f3"], ["f2b"]]}
  },
  "mandatory": {
    "c1": [["d1", "f1"]],
    "c2": [["d1", "f1"], ["d2", "f2a"], ["d2", "f2b"]],
    "c3": [["d2", "f2a"]]
  },
  "events": [
    {"t": 0, "op": "noop"},
    {"t": 1, "op": "fail_dependency", "target": "d1"},
    {"t": 2, "op": "return_dependency", "target": "d1"},
    {"t": 3, "op": "reinit", "target": "c1"},
    {"t": 4, "op": "reinit", "target": "c2"},
    {"t": 5, "op": "noop"}
  ]
}
```

Operations

op target semantics
noop — no change
fail_function function name remove function from availability; drop declaring components from ready
fail_dependency dependency name remove all its functions; drop declaring components from ready
return_function function name add function back to availability (does not restore readiness)
return_dependency dependency name add all its functions back (does not restore readiness)
reinit component name add component to ready set (only effective if its mandatory functions are available)
reinit_multiple list of components add all listed components to ready set

Scenarios

ID Description What it exercises
S1 Shared dependency failure baseline (v0.2.0)
S2 Single-function failure function-level propagation (v0.2.0)
S3 Dependency restored before dependent components availability ≠ recovery (v0.2.0)
S4 Recovery reordering order effect (v0.2.0)
S5 Two dependencies fail simultaneously concurrency of failure
S6 Partial function-level recovery restore one function of a dependency
S7 Five components, six requirements, four dependencies scalability
S8 Sequential failure and recovery across two dependencies staggered dynamics

