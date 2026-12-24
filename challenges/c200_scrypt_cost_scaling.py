#!/usr/bin/env python3
"""
C200: RFC 7914 Scrypt Cost-Parameter Scaling (n=2^12 vs n=2^14)
===============================================================
Verifies deterministic `hashlib.scrypt` derivation and compares latency between
a lower cost (`n=2^12`) and a 4x higher memory-hard cost (`n=2^14`).

Primitive : scrypt cost scaling
Technique : C200: RFC 7914 Scrypt Cost-Parameter Scaling (n=2^12 vs n=2^14)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c200_scrypt_cost_scaling.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import os
import time


def main():
    pw = b"crymeariver-scrypt-pw"
    salt = os.urandom(16)

    # Warmup OpenSSL scrypt allocator + take median of 5 interleaved pairs
    hashlib.scrypt(pw, salt=salt, n=1 << 12, r=8, p=1, dklen=32)
    lows: list[float] = []
    highs: list[float] = []
    dk_low = b""
    dk_high = b""
    for _ in range(5):
        t0 = time.perf_counter()
        dk_low = hashlib.scrypt(pw, salt=salt, n=1 << 12, r=8, p=1, dklen=32)
        lows.append((time.perf_counter() - t0) * 1000.0)

        t1 = time.perf_counter()
        dk_high = hashlib.scrypt(pw, salt=salt, n=1 << 14, r=8, p=1, dklen=32)
        highs.append((time.perf_counter() - t1) * 1000.0)

    ms_low = sorted(lows)[2]
    ms_high = sorted(highs)[2]

    dk_high2 = hashlib.scrypt(pw, salt=salt, n=1 << 14, r=8, p=1, dklen=32)
    assert dk_high == dk_high2
    assert dk_low != dk_high

    ratio = ms_high / max(ms_low, 0.01)
    print(
        f"c200_scrypt_cost_scaling: n4096={ms_low:.1f}ms, n16384={ms_high:.1f}ms "
        f"(ratio={ratio:.2f}x), deterministic=1/1"
    )
    assert ratio > 1.5
    return {"ms_low": ms_low, "ms_high": ms_high, "ratio": ratio}


if __name__ == "__main__":
    main()
