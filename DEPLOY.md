# Resilience Dynamics Deployment Guide

**Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure**

Version: 0.2 (pre-experiment)
Repository: github.com/gitdeeper16/ResilienceDynamics
DOI (reserved): 10.5281/zenodo.25125811

---

## Overview

Resilience Dynamics is a **pre-experiment research project**, not a
production service. There is nothing to deploy at this stage.

This document records the deployment policy that will apply once an
implementation is added. It exists so that the repository has no dangling
references and so that future contributors know what to expect.

---

## Current state

- No server.
- No API.
- No package on PyPI.
- No Docker image.
- No CI/CD pipeline beyond a specification-presence check.

The only artifact is a hand-derived specification (v0.2), available as
Markdown in `papers/01-pre-experiment-note/`.

---

## Reading the specification (current)

```bash
git clone https://github.com/gitdeeper16/ResilienceDynamics.git
cd ResilienceDynamics
cat papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md
```

No build. No install. No run.

---

Future deployment policy

When code is added:

· It will be installable as a Python package: pip install -e .
· It will expose a single verification entry point:
  PYTHONPATH=src python3 scripts/verify_s1_s4.py
· It will not require any external service, database, or network access.
· It will not be published to PyPI until the automated verification of
  S1–S4 against the hand-derived tables passes.

---

What this deployment is NOT

· A production-ready resilience tool.
· A real-time system.
· A network service.
· A multi-tenant application.

It is a research project at the pre-experiment stage.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
