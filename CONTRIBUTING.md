# Contributing to Resilience Dynamics

**Resilience Dynamics: Functional Capability and Recovery Dynamics under Function-Level Dependency Failure**

---

## Code of Conduct

By participating, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

---

## Project Status

Resilience Dynamics is currently a **pre-experiment** project (v0.2).
No software implementation exists yet. Contributions at this stage are
most useful in the form of:

- review of the pre-experiment note (`papers/01-pre-experiment-note/`),
- independent hand-verification of the event tables S1–S4,
- proposals for the automated derivation script (see `README.md`).

Once an implementation exists, the development workflow below will apply.

---

## Getting Started

1. Fork the repository:
   ```bash
   git clone https://github.com/gitdeeper16/ResilienceDynamics.git
   cd ResilienceDynamics
```

2. (Once code exists) Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```
3. (Once code exists) Run the test suite:
   ```bash
   PYTHONPATH=src pytest tests/ -q
   ```

---

How to contribute

Reporting issues

Open an issue at:
https://github.com/gitdeeper16/ResilienceDynamics/issues

Include:

· Python version (once code exists),
· a precise reference to the section of the pre-experiment note involved
  (e.g. "§4.2, S2, t=3"),
· expected vs. actual behavior,
· the event table you believe is incorrect, if applicable.

Suggesting features or model extensions

Open an issue with the enhancement label. Model extensions (e.g. partial
satisfaction, alternative semantics, additional scenarios) are welcome, but
should be discussed before any code is written.

Pull requests

1. Create a feature branch from main.
2. Add tests for new functionality.
3. Ensure PYTHONPATH=src pytest tests/ -q passes (once code exists).
4. Update CHANGELOG.md under [Unreleased].
5. Submit a PR with a clear description, referencing the relevant section
   of the pre-experiment note if the change concerns the model.

---

Development setup (once code exists)

```bash
git clone https://github.com/gitdeeper16/ResilienceDynamics.git
cd ResilienceDynamics
pip install -e ".[dev]"
```

Running the verification

The first automated step will be an independent derivation of the S1–S4
event tables, compared row-by-row against the hand-derived tables in
papers/01-pre-experiment-note/ResilienceDynamics-pre-experiment-v0.2.md.

```bash
PYTHONPATH=src python3 scripts/verify_s1_s4.py
```

Running the tests

```bash
PYTHONPATH=src pytest tests/ -v
```

Code style

· Black (line-length 100).
· Ruff for linting.
· Type hints where practical.

---

License

By contributing, you agree that your contributions will be licensed under
CC BY 4.0 (documentation and paper) and MIT (code, once implemented).

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
