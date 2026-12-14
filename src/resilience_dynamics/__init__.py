"""
Resilience Dynamics — functional capability and recovery dynamics
under function-level dependency failure.

This package contains the formal model (section 2 of the v0.2
pre-experiment note), the S1–S4 scenarios (section 4), and an
independent derivation of the capability trajectory from those two.

The derivation is intentionally separated from the expected values:
derive.py knows only the model and the events; verify_s1_s4.py knows
only the expected values (from the hand-derived tables in the note).
"""

__version__ = "0.2.0"
__author__ = "Samir Baladi"
__license__ = "MIT"
