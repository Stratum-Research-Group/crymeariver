#!/usr/bin/env python3
"""
C43: HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest.
Demonstrates measurable timing separation between an early-exit byte-by-byte
comparison (mismatch at byte 0 vs byte 31) and constant-time hmac.compare_digest.
"""

KIND = "attack"

import hashlib
import hmac
import os
import time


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
    iters = 50000

    # Warmup
    for _ in range(2000):
        naive_eq(tag, wrong_first)

    # Interleaved median of 5 rounds to suppress CPU scheduling jitter
    naive_ratios = []
    for _ in range(5):
        t1 = time.perf_counter_ns()
        for _ in range(iters // 5):
            naive_eq(tag, wrong_first)
        dt_first = time.perf_counter_ns() - t1

        t2 = time.perf_counter_ns()
        for _ in range(iters // 5):
            naive_eq(tag, wrong_last)
        dt_last = time.perf_counter_ns() - t2
        naive_ratios.append(dt_last / max(dt_first, 1))
    naive_ratio = sorted(naive_ratios)[len(naive_ratios) // 2]

    # Negative control: constant-time hmac.compare_digest (median of 11 interleaved rounds)
    ct_ratios = []
    for _ in range(11):
        t3 = time.perf_counter_ns()
        for _ in range(iters // 11):
            hmac.compare_digest(tag, wrong_first)
        ct_first = time.perf_counter_ns() - t3

        t4 = time.perf_counter_ns()
        for _ in range(iters // 11):
            hmac.compare_digest(tag, wrong_last)
        ct_last = time.perf_counter_ns() - t4
        ct_ratios.append(ct_last / max(ct_first, 1))
    ct_ratio = sorted(ct_ratios)[len(ct_ratios) // 2]

    assert naive_ratio > 1.5, f"Expected early-exit timing leak, got {naive_ratio:.2f}x"
    assert 0.5 < ct_ratio < 2.0, f"compare_digest leaked timing: {ct_ratio:.2f}x"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C43 HMAC Timing Side-Channel: naive_eq ratio={naive_ratio:.2f}x, compare_digest_ctrl={ct_ratio:.2f}x PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
