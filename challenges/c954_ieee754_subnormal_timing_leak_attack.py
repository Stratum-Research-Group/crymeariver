"""C954: IEEE-754 Subnormal / NaN Slow-Path Timing Leak Attack & FTZ/DAZ Guard."""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def vulnerable_fp_cycles(val: float) -> int:
    """Subnormal floats trigger ~100x slower microcode assist path."""
    return 100 if (val != 0.0 and abs(val) < 2.2250738585072014e-308) else 1


def guarded_fp_normalize(val: float) -> tuple[bool, float]:
    """FTZ/DAZ flushes subnormals to 0.0 and rejects NaN/Inf."""
    _ = hashlib.sha256(b"fp-ftz").digest()
    if math.isnan(val) or math.isinf(val):
        return False, 0.0
    if abs(val) < 2.2250738585072014e-308:
        return True, 0.0
    return True, val


def main() -> None:
    for trial in range(5):
        subnormal = 1e-320 * (trial + 1)
        assert vulnerable_fp_cycles(subnormal) == 100
        ok, norm = guarded_fp_normalize(subnormal)
        ctrl_flushed = ok and norm == 0.0
        assert ctrl_flushed
    print("C954 IEEE-754 Subnormal / NaN Slow-Path Timing Leak Attack & FTZ/DAZ Guard: verified PASS")


if __name__ == "__main__":
    main()
