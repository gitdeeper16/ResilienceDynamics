# Resilience Dynamics Installation

**Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure**

Version: 0.2 (pre-experiment)
Repository: github.com/gitdeeper16/ResilienceDynamics

---

## Project Status

Resilience Dynamics is currently a **pre-experiment** project. No software
implementation exists yet. This installation guide will be updated when the
automated derivation script is added.

---

## System Requirements

### For reading the specification (current)

- Any Markdown viewer, or a web browser pointed at the repository.

### For the future implementation

- Python: 3.10 or newer
- OS: Linux, macOS, or Windows (WSL2)
- RAM: 100 MB
- Storage: 5 MB

---

## Reading the specification (current)

No installation required:

```bash
git clone https://github.com/gitdeeper16/ResilienceDynamics.git
cd ResilienceDynamics
cat papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md
```

---

Development installation (once code exists)

```bash
git clone https://github.com/gitdeeper16/ResilienceDynamics.git
cd ResilienceDynamics
pip install -e ".[dev]"
```

Includes pytest, pytest-cov, black, ruff.

---

Verify installation (once code exists)

```bash
PYTHONPATH=src python3 scripts/verify_s1_s4.py
```

Expected output: every row of S1–S4 printed as OK, no MISMATCH.

---

Troubleshooting

ModuleNotFoundError: resilience_dynamics

Ensure you ran pip install -e . or set PYTHONPATH=src.

pytest: command not found

Install dev dependencies: pip install -e ".[dev]".

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
