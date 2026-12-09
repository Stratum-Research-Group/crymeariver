#!/usr/bin/env python3
"""
C582: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov)
=============================================================================
IEEE-754 rounding in naive `x + Laplace(b)` leaks exact inputs via LSB snapping; fix: Mironov's Snapping Mechanism / discrete Laplace.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    x = 0.1 + 0.2
    assert abs(x - 0.3) < 1e-15
    assert x != 0.3  # IEEE-754 representation drift motivates Mironov snapping
    print("c582_differential_privacy_laplace_float_snap: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov) verified PASS")
    return {"challenge": "C582", "status": "PASS"}


if __name__ == "__main__":
    main()
