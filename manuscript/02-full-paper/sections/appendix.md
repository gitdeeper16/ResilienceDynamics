# Appendix A — System Definitions {-}

## A.1 Base system (S1–S6, S8) {-}

Table: Dependencies and the functions they expose, base system.

| Dependency | Functions | Function atoms |
|---|---|---|
| $d_1$ | $a$, $b$ | $(d_1, a)$, $(d_1, b)$ |
| $d_2$ | $c$, $d$ | $(d_2, c)$, $(d_2, d)$ |
| $d_3$ | $e$ | $(d_3, e)$ |

Table: Mandatory function dependencies $M(c)$, base system.

| Component | $M(c)$ |
|---|---|
| $c_1$ | $\{(d_1, a)\}$ |
| $c_2$ | $\{(d_1, b), (d_2, c)\}$ |
| $c_3$ | $\{(d_2, d)\}$ |

Table: Requirements, base system.

| Requirement | Kind | Components $K(r)$ | Function atoms $A(r)$ | Alternatives |
|---|---|---|---|---|
| $r_1$ | atomic | $c_1$ | none | none |
| $r_2$ | atomic | $c_1, c_2$ | none | none |
| $r_3$ | atomic | $c_3$ | none | none |
| $r_4$ | alternative | $c_3$ | none | $\{(d_2, c)\}$ or $\{(d_3, e)\}$ |

## A.2 Scaled system (S7) {-}

Table: Additions of the scaled system. Everything in A.1 is retained.

| Item | Definition |
|---|---|
| Dependency $d_4$ | functions $g$, $h$; atoms $(d_4, g)$, $(d_4, h)$ |
| Component $c_4$ | $M(c_4) = \{(d_4, g)\}$ |
| Component $c_5$ | $M(c_5) = \{(d_4, h)\}$ |
| Requirement $r_5$ | atomic; $K = \{c_3, c_4\}$ |
| Requirement $r_6$ | alternative; $K = \{c_5\}$; alternatives $\{(d_4, g)\}$ or $\{(d_3, e)\}$ |

Totals: five components, six requirements, four dependencies.

\clearpage

# Appendix B — Event Schedules {-}

Each table lists the events of one scenario at steps 1 to 5. A dependency symbol stands for all of its functions. Within a step the phases of Section 4.2 apply: fail, loss detection, restore, reinit.

## S1: Shared dependency failure {-}

Table: Event schedule of S1.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_1$ |  |  |
| 2 |  | $d_1$ |  |
| 3 |  |  | $c_1$ |
| 4 |  |  | $c_2$ |
| 5 |  |  |  |

## S2: Single-function failure {-}

Table: Event schedule of S2.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $(d_2, c)$ |  |  |
| 2 |  |  |  |
| 3 |  | $(d_2, c)$ |  |
| 4 |  |  | $c_2$ |
| 5 |  |  |  |

## S3: Dependency-first recovery {-}

Table: Event schedule of S3.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_2$ |  |  |
| 2 |  | $(d_2, c)$ |  |
| 3 |  | $(d_2, d)$ |  |
| 4 |  |  | $c_2$, $c_3$ |
| 5 |  |  |  |

## S4: Recovery reordering {-}

Table: Event schedule of S4.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_1$ |  |  |
| 2 |  | $d_1$ |  |
| 3 |  |  | $c_2$ |
| 4 |  |  | $c_1$ |
| 5 |  |  |  |

## S5: Simultaneous dependency failure {-}

Table: Event schedule of S5.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_1$, $d_2$ |  |  |
| 2 |  | $d_1$ |  |
| 3 |  | $d_2$ |  |
| 4 |  |  | $c_1$ |
| 5 |  |  | $c_2$, $c_3$ |

## S6: Partial function-level recovery {-}

Table: Event schedule of S6.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_2$ |  |  |
| 2 |  | $(d_2, c)$ |  |
| 3 |  |  |  |
| 4 |  | $(d_2, d)$ |  |
| 5 |  |  | $c_2$, $c_3$ |

## S7: Scaled model {-}

Table: Event schedule of S7.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_2$ |  |  |
| 2 |  | $(d_2, c)$ |  |
| 3 |  | $(d_2, d)$ |  |
| 4 |  |  | $c_2$, $c_3$ |
| 5 |  |  |  |

## S8: Sequential failure across two dependencies {-}

Table: Event schedule of S8.

| t | fail | restore | reinit |
|---|---|---|---|
| 1 | $d_1$ |  |  |
| 2 |  |  |  |
| 3 | $d_2$ |  |  |
| 4 |  | $d_1$, $d_2$ |  |
| 5 |  |  | $c_1$, $c_2$, $c_3$ |

\clearpage

# Appendix C — Capability Tables {-}

For each scenario the tables give the availability of the system as a whole, the readiness $u(c, t)$ of each component, the satisfaction $s(r, t)$ of each requirement, the capability and the loss at each step $t = 0, \ldots, 5$. Entries are $1$ (true) and $0$ (false). "All avail." is $1$ when every function atom is available.

## S1: Shared dependency failure {-}

Table: Readiness, satisfaction, capability and loss for S1.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 1 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_1, t)$ | 1 | 0 | 0 | 1 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_4, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| Capability | 1.00 | 0.50 | 0.50 | 0.75 | 1.00 | 1.00 |
| Loss | 0.00 | 0.50 | 0.50 | 0.25 | 0.00 | 0.00 |

Metrics of S1: $\Sigma\mathrm{Loss} = 0.50 + 0.50 + 0.25 = 1.25$; $\mathrm{MaxLoss} = 0.50$; $\mathrm{RecoveryTime} = 3$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S2: Single-function failure {-}

Table: Readiness, satisfaction, capability and loss for S2.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_4, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| Capability | 1.00 | 0.75 | 0.75 | 0.75 | 1.00 | 1.00 |
| Loss | 0.00 | 0.25 | 0.25 | 0.25 | 0.00 | 0.00 |

Metrics of S2: $\Sigma\mathrm{Loss} = 0.25 + 0.25 + 0.25 = 0.75$; $\mathrm{MaxLoss} = 0.25$; $\mathrm{RecoveryTime} = 3$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S3: Dependency-first recovery {-}

Table: Readiness, satisfaction, capability and loss for S3.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_3, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_3, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_4, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| Capability | 1.00 | 0.25 | 0.25 | 0.25 | 1.00 | 1.00 |
| Loss | 0.00 | 0.75 | 0.75 | 0.75 | 0.00 | 0.00 |

Metrics of S3: $\Sigma\mathrm{Loss} = 0.75 + 0.75 + 0.75 = 2.25$; $\mathrm{MaxLoss} = 0.75$; $\mathrm{RecoveryTime} = 3$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S4: Recovery reordering {-}

Table: Readiness, satisfaction, capability and loss for S4.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 1 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_1, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_3, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_4, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| Capability | 1.00 | 0.50 | 0.50 | 0.50 | 1.00 | 1.00 |
| Loss | 0.00 | 0.50 | 0.50 | 0.50 | 0.00 | 0.00 |

Metrics of S4: $\Sigma\mathrm{Loss} = 0.50 + 0.50 + 0.50 = 1.50$; $\mathrm{MaxLoss} = 0.50$; $\mathrm{RecoveryTime} = 3$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S5: Simultaneous dependency failure {-}

Table: Readiness, satisfaction, capability and loss for S5.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $u(c_3, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_1, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_3, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_4, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| Capability | 1.00 | 0.00 | 0.00 | 0.00 | 0.25 | 1.00 |
| Loss | 0.00 | 1.00 | 1.00 | 1.00 | 0.75 | 0.00 |

Metrics of S5: $\Sigma\mathrm{Loss} = 1.00 + 1.00 + 1.00 + 0.75 = 3.75$; $\mathrm{MaxLoss} = 1.00$; $\mathrm{RecoveryTime} = 4$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S6: Partial function-level recovery {-}

Table: Readiness, satisfaction, capability and loss for S6.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $u(c_3, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_3, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_4, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| Capability | 1.00 | 0.25 | 0.25 | 0.25 | 0.25 | 1.00 |
| Loss | 0.00 | 0.75 | 0.75 | 0.75 | 0.75 | 0.00 |

Metrics of S6: $\Sigma\mathrm{Loss} = 0.75 + 0.75 + 0.75 + 0.75 = 3.00$; $\mathrm{MaxLoss} = 0.75$; $\mathrm{RecoveryTime} = 4$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S7: Scaled model {-}

Table: Readiness, satisfaction, capability and loss for S7.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 1 | 1 | 1 |
| $u(c_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_3, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_4, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $u(c_5, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_1, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_3, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_4, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_5, t)$ | 1 | 0 | 0 | 0 | 1 | 1 |
| $s(r_6, t)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| Capability | 6/6 = 1.00 | 2/6 = 0.33 | 2/6 = 0.33 | 2/6 = 0.33 | 6/6 = 1.00 | 6/6 = 1.00 |
| Loss | 0/6 = 0.00 | 4/6 = 0.67 | 4/6 = 0.67 | 4/6 = 0.67 | 0/6 = 0.00 | 0/6 = 0.00 |

Metrics of S7: $\Sigma\mathrm{Loss} = 0.67 + 0.67 + 0.67 = 2.00$; $\mathrm{MaxLoss} = 0.67$; $\mathrm{RecoveryTime} = 3$; $\mathrm{RecoveryCompleteness} = 1.00$.

## S8: Sequential failure across two dependencies {-}

Table: Readiness, satisfaction, capability and loss for S8.

| | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 |
|---|---|---|---|---|---|---|
| All avail. | 1 | 0 | 0 | 0 | 1 | 1 |
| $u(c_1, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $u(c_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $u(c_3, t)$ | 1 | 1 | 1 | 0 | 0 | 1 |
| $s(r_1, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_2, t)$ | 1 | 0 | 0 | 0 | 0 | 1 |
| $s(r_3, t)$ | 1 | 1 | 1 | 0 | 0 | 1 |
| $s(r_4, t)$ | 1 | 1 | 1 | 0 | 0 | 1 |
| Capability | 1.00 | 0.50 | 0.50 | 0.00 | 0.00 | 1.00 |
| Loss | 0.00 | 0.50 | 0.50 | 1.00 | 1.00 | 0.00 |

Metrics of S8: $\Sigma\mathrm{Loss} = 0.50 + 0.50 + 1.00 + 1.00 = 3.00$; $\mathrm{MaxLoss} = 1.00$; $\mathrm{RecoveryTime} = 4$; $\mathrm{RecoveryCompleteness} = 1.00$.

## Summary of metrics {-}

Table: Metrics of the eight scenarios (all computed; Recovery Path Efficiency is deferred and not computed).

| ID | $\Sigma$ Loss | Max Loss | Recovery time | Recovery completeness |
|---|---|---|---|---|
| S1 | 1.25 | 0.50 | 3 | 1.00 |
| S2 | 0.75 | 0.25 | 3 | 1.00 |
| S3 | 2.25 | 0.75 | 3 | 1.00 |
| S4 | 1.50 | 0.50 | 3 | 1.00 |
| S5 | 3.75 | 1.00 | 4 | 1.00 |
| S6 | 3.00 | 0.75 | 4 | 1.00 |
| S7 | 2.00 | 0.67 | 3 | 1.00 |
| S8 | 3.00 | 1.00 | 4 | 1.00 |
