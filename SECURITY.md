# Security Policy — Resilience Dynamics

**Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure**

---

## Project Status

Resilience Dynamics is currently a **pre-experiment** project (v0.2).
No software implementation exists yet. The current deposit is a hand-derived
specification. This policy will be revised when code is added.

---

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.2 (pre-experiment) | Documentation only |
| 0.1 | Superseded |

---

## Scope

This project does **not**:

- handle real cryptographic keys,
- perform encryption, key exchange, or authentication,
- run a network service,
- store or transmit sensitive data.

The current deposit contains documentation only. Security concerns at this
stage relate primarily to:

- clarity and correctness of the formal model (section 2),
- consistency of the event tables (section 4),
- absence of misleading claims (section 6, Non-claims).

---

## Reporting a Vulnerability

If you find a security issue in Resilience Dynamics (documentation, model,
or — once implemented — code), please:

1. **Do not** open a public issue.
2. Email the project lead at **gitdeeper@gmail.com**.
3. Include:
   - a description of the issue,
   - the file or section affected (e.g. "section 4.2, S2"),
   - any suggested mitigation.

You can expect an acknowledgment within 7 days.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
