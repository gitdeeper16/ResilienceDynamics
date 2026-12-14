"""
Derive the capability trajectory from a Model and a sequence of event groups.

Each element of events_by_step is a list of Event callables, all applied
in order at that time step. The resulting state is what gets recorded.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .model import Model, State, capability, describe
from .scenarios import Event, initial_state


@dataclass
class Trajectory:
    scenario: str
    capability: list[float] = field(default_factory=list)
    rows: list[dict] = field(default_factory=list)

    @property
    def sum_loss(self) -> float:
        return sum(1.0 - self.capability[t] for t in range(1, len(self.capability)))

    @property
    def max_loss(self) -> float:
        base = self.capability[0]
        return max(base - c for c in self.capability)

    @property
    def recovery_time(self) -> int:
        first_loss = next(
            (t for t, c in enumerate(self.capability) if c < 1.0), None
        )
        if first_loss is None:
            return 0
        for t in range(first_loss + 1, len(self.capability)):
            if all(c == 1.0 for c in self.capability[t:]):
                return t - first_loss
        return -1

    @property
    def recovery_completeness(self) -> float:
        return self.capability[-1] / self.capability[0]


def apply_events(
    model: Model,
    events_by_step: list[list[Event]],
    scenario_name: str = "",
) -> Trajectory:
    """
    Apply events_by_step sequentially. All events at step t are applied
    in order before the state is recorded for t.

    Step 0 is the initial state and typically contains only a noop.
    """
    state: State = initial_state(model)
    traj = Trajectory(scenario=scenario_name)

    # t = 0 is the initial state, unless the user supplies explicit events at t=0.
    if events_by_step and events_by_step[0]:
        for event in events_by_step[0]:
            state = event(state)
    traj.capability.append(capability(model, state))
    traj.rows.append({"t": 0, **describe(model, state)})

    for t in range(1, len(events_by_step)):
        for event in events_by_step[t]:
            state = event(state)
        traj.capability.append(capability(model, state))
        traj.rows.append({"t": t, **describe(model, state)})

    return traj
