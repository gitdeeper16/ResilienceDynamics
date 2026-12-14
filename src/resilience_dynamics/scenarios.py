"""
Scenario events — generalized to operate on an arbitrary Model.

Each event is a function State -> State. Scenarios are lists of events,
one per time step. Events manipulate availability and reinit only; they
know nothing about requirements or capability.
"""

from __future__ import annotations

from typing import Callable

from .model import Model, State


Event = Callable[[State], State]


# ---------------------------------------------------------------------------
# Construction
# ---------------------------------------------------------------------------

def initial_state(model: Model) -> State:
    """All functions available, all components ready."""
    available: set[str] = set()
    for functions in model.dependencies.values():
        available.update(functions)
    return State(availability=available, reinit=set(model.components))


# ---------------------------------------------------------------------------
# Helper: components declaring a function or a dependency
# ---------------------------------------------------------------------------

def _components_with_function(model: Model, function: str) -> set[str]:
    return {
        comp for comp, pairs in model.mandatory.items()
        if any(f == function for (_d, f) in pairs)
    }


def _components_with_dependency(model: Model, dep: str) -> set[str]:
    return {
        comp for comp, pairs in model.mandatory.items()
        if any(d == dep for (d, _f) in pairs)
    }


# ---------------------------------------------------------------------------
# Atomic event factories
# ---------------------------------------------------------------------------

def noop() -> Event:
    def apply(state: State) -> State:
        return State(set(state.availability), set(state.reinit))
    return apply


def fail_function(model: Model, function: str) -> Event:
    affected = _components_with_function(model, function)
    def apply(state: State) -> State:
        return State(
            availability=set(state.availability) - {function},
            reinit=set(state.reinit) - affected,
        )
    return apply


def fail_dependency(model: Model, dep: str) -> Event:
    functions = set(model.dependencies[dep])
    affected = _components_with_dependency(model, dep)
    def apply(state: State) -> State:
        return State(
            availability=set(state.availability) - functions,
            reinit=set(state.reinit) - affected,
        )
    return apply


def return_function(function: str) -> Event:
    def apply(state: State) -> State:
        return State(set(state.availability) | {function}, set(state.reinit))
    return apply


def return_dependency(model: Model, dep: str) -> Event:
    functions = set(model.dependencies[dep])
    def apply(state: State) -> State:
        return State(set(state.availability) | functions, set(state.reinit))
    return apply


def reinit(component: str) -> Event:
    def apply(state: State) -> State:
        return State(set(state.availability), set(state.reinit) | {component})
    return apply


def reinit_multiple(*components: str) -> Event:
    def apply(state: State) -> State:
        return State(set(state.availability), set(state.reinit) | set(components))
    return apply


# ---------------------------------------------------------------------------
# Build an event from a JSON record
# ---------------------------------------------------------------------------

def build_event(model: Model, record: dict) -> Event:
    op = record["op"]
    if op == "noop":
        return noop()
    if op == "fail_function":
        return fail_function(model, record["target"])
    if op == "fail_dependency":
        return fail_dependency(model, record["target"])
    if op == "return_function":
        return return_function(record["target"])
    if op == "return_dependency":
        return return_dependency(model, record["target"])
    if op == "reinit":
        return reinit(record["target"])
    if op == "reinit_multiple":
        return reinit_multiple(*record["targets"])
    raise ValueError(f"unknown op: {op!r}")
