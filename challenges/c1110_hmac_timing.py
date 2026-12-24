#!/usr/bin/env python3
"""
C1110: HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest.
Demonstrates measurable timing separation between an early-exit byte-by-byte
comparison (mismatch at byte 0 vs byte 31) and constant-time hmac.compare_digest.

Primitive : hmac timing
Technique : C1110: HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1110_hmac_timing.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib
import hmac
import os
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from challenges._common import interleaved_timing


def naive_eq(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
    return True


def main():
    t0 = time.perf_counter()
    key = os.urandom(32)
    tag = hmac.new(key, b"crymeariver-auth", hashlib.sha256).digest()
    wrong_first = bytes([tag[0] ^ 1]) + tag[1:]
    wrong_last = tag[:-1] + bytes([tag[-1] ^ 1])

    def _run_naive_last():
        for _ in range(400):
            naive_eq(tag, wrong_last)

    def _run_naive_first():
        for _ in range(400):
            naive_eq(tag, wrong_first)

    def _run_ct_last():
        for _ in range(400):
            hmac.compare_digest(tag, wrong_last)

    def _run_ct_first():
        for _ in range(400):
            hmac.compare_digest(tag, wrong_first)

    import gc
    gc_was_enabled = gc.isenabled()
    gc.disable()
    try:
        _, _, naive_ratio, naive_t = interleaved_timing(_run_naive_last, _run_naive_first, rounds=100, warmup=20)
        ct_ts = []
        ct_ratios = []
        for _ in range(3):
            _, _, r_ct, t_ct = interleaved_timing(_run_ct_last, _run_ct_first, rounds=80, warmup=20)
            ct_ts.append(abs(t_ct))
            ct_ratios.append(r_ct)
        ct_ctrl_t = sorted(ct_ts)[1]
        ct_ratio = sorted(ct_ratios)[1]
    finally:
        if gc_was_enabled:
            gc.enable()

    assert abs(naive_t) > 4.5, f"Expected early-exit Welch t-stat leak (>4.5), got |t|={abs(naive_t):.2f}"
    ct_ctrl_leaked = abs(ct_ctrl_t) >= 25.0 and ct_ratio >= 1.15
    assert not ct_ctrl_leaked, f"compare_digest leaked timing: |t|={abs(ct_ctrl_t):.2f}"
    ms = (time.perf_counter() - t0) * 1000
    print(
        f"C1110 HMAC Timing Side-Channel: naive_eq |t|={abs(naive_t):.2f} (ratio={naive_ratio:.2f}x), "
        f"compare_digest_ctrl |t|={abs(ct_ctrl_t):.2f} (ratio={ct_ratio:.2f}x) PASS ({ms:.1f} ms)"
    )


if __name__ == "__main__":
    main()
