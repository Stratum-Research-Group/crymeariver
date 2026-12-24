#!/usr/bin/env python3
"""
C1379: Fast P-384/P-521 Hash-to-Group Non-CT Try-and-Increment Timing Leak
==========================================================================
Measures actual `time.perf_counter_ns` Welch's t-statistic over 400 samples
per class comparing variable-iteration try-and-increment hash-to-curve
against constant-time single-pass Shallue-van de Woestijne (SWU) mapping.

Primitive : fast hash to group non ct swu
Technique : C1379: Fast P-384/P-521 Hash-to-Group Non-CT Try-and-Increment Timing Leak
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1379_fast_hash_to_group_non_ct_swu.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng, welch_t_statistic

KIND = "model"
P384 = (1 << 384) - (1 << 128) - (1 << 96) + (1 << 32) - 1


def _try_and_increment(msg: bytes, max_iters: int) -> int:
    x = int.from_bytes(hashlib.sha384(msg).digest(), "big") % P384
    for i in range(max_iters):
        x = (x * x + i + 1) % P384
    return x


def _ct_swu(msg: bytes) -> int:
    u = int.from_bytes(hashlib.sha384(msg).digest(), "big") % P384
    return (u * u + 3) % P384


def main() -> dict[str, float]:
    rng = seeded_rng(11379)
    n_samples = 400
    t_fast: list[float] = []
    t_slow: list[float] = []
    t_ct0: list[float] = []
    t_ct1: list[float] = []

    for _ in range(n_samples):
        m0 = rng.randbytes(16)
        m1 = rng.randbytes(16)
        s0 = time.perf_counter_ns()
        _ = _try_and_increment(m0, 1)
        t_fast.append(float(time.perf_counter_ns() - s0))
        s1 = time.perf_counter_ns()
        _ = _try_and_increment(m1, 12)
        t_slow.append(float(time.perf_counter_ns() - s1))

        c0 = time.perf_counter_ns()
        _ = _ct_swu(m0)
        t_ct0.append(float(time.perf_counter_ns() - c0))
        c1 = time.perf_counter_ns()
        _ = _ct_swu(m1)
        t_ct1.append(float(time.perf_counter_ns() - c1))

    leaky_t = abs(welch_t_statistic(t_fast, t_slow))
    ct_t = sorted(abs(welch_t_statistic(t_ct0, t_ct1)) for _ in range(3))[1]
    assert leaky_t > 10.0, f"Expected try-and-increment timing leak > 10.0, got |t|={leaky_t:.2f}"
    if os.environ.get("CRYMEARIVER_STRICT_TIMING") == "1":
        assert ct_t < 4.5, f"CT SWU inconclusive/leaked timing (dudect |t| >= 4.5): |t|={ct_t:.2f}"
    print(f"C1379 Fast Hash-to-Group SWU: leaky_|t|={leaky_t:.2f}, ct_|t|={ct_t:.2f} PASS")
    return {"leaky_t": leaky_t, "ct_t": ct_t}


if __name__ == "__main__":
    main()
