"""
Formal model — section 2 of the v0.2.0 pre-experiment note, generalized
to arbitrary component / dependency / requirement sets.

The model does not assume fixed counts. All three sets, and the
mandatory-function map M(c_i), are supplied at construction time.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping


# ---------------------------------------------------------------------------
# Requirement predicates
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class AtomRequirement:
    """Requirement satisfied iff every component is ready and every function available."""
    name: str
    components: tuple[str, ...]
    functions: tuple[str, ...]


@dataclass(frozen=True)
class OrRequirement:
    """Requirement satisfied iff the component is ready and at least one
    alternative (a set of functions) is fully available."""
    name: str
    component: str
    alternatives: tuple[tuple[str, ...], ...]


Requirement = AtomRequirement | OrRequirement


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Model:
    components: tuple[str, ...]
    dependencies: Mapping[str, tuple[str, ...]]
    requirements: Mapping[str, Requirement]
    mandatory: Mapping[str, frozenset[tuple[str, str]]]


# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------

@dataclass
class State:
    """Availability of functions and readiness of components at a time step."""
    availability: set[str] = field(default_factory=set)
    reinit: set[str] = field(default_factory=set)

    def has(self, function: str) -> bool:
        return function in self.availability


# ---------------------------------------------------------------------------
# Readiness, satisfaction, capability
# ---------------------------------------------------------------------------

def is_ready(model: Model, component: str, state: State) -> bool:
    """u(c_i, t) = 1 iff all mandatory functions are available AND c_i re-initialized."""
    pairs = model.mandatory[component]
    all_available = all(state.has(f) for (_d, f) in pairs)
    return all_available and component in state.reinit


def _satisfied_atom(req: AtomRequirement, model: Model, state: State) -> bool:
    if not all(is_ready(model, c, state) for c in req.components):
        return False
    return all(state.has(f) for f in req.functions)


def _satisfied_or(req: OrRequirement, model: Model, state: State) -> bool:
    if not is_ready(model, req.component, state):
        return False
    return any(all(state.has(f) for f in alt) for alt in req.alternatives)


def requirement_satisfied(model: Model, name: str, state: State) -> bool:
    req = model.requirements[name]
    if isinstance(req, AtomRequirement):
        return _satisfied_atom(req, model, state)
    if isinstance(req, OrRequirement):
        return _satisfied_or(req, model, state)
    raise TypeError(f"unknown requirement type: {type(req).__name__}")


def capability(model: Model, state: State) -> float:
    satisfied = sum(
        1 for name in model.requirements if requirement_satisfied(model, name, state)
    )
    return satisfied / len(model.requirements)


def describe(model: Model, state: State) -> dict:
    """Snapshot in the exact form used by the v0.2.0 tables."""
    return {
        "available": sorted(state.availability),
        "u": tuple("1" if is_ready(model, c, state) else "0" for c in model.components),
        "s": tuple(
            "1" if requirement_satisfied(model, r, state) else "0"
            for r in model.requirements
        ),
        "capability": capability(model, state),
    }
