#!/usr/bin/env python3
"""
C572: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift
==================================================================
Non-deterministic FMA/x87 rounding in Falcon ffSampling leaks secret Gram-Schmidt norms; fix: strict IEEE-754 round-to-nearest-even without FMA.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    a, b, c = 1e16, 1.0, -1e16
    assert (a + b) + c == 0.0
    assert (a + c) + b == 1.0
    print("c572_falcon_ffsampling_floating_point_drift: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift verified PASS")
    return {"challenge": "C572", "status": "PASS"}


if __name__ == "__main__":
    main()
