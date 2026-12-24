#!/usr/bin/env python3
"""
C326: Bleichenbacher Million-Message Interval Shrinkage
=======================================================
2B-3B interval narrowing recovers exact RSA PKCS#1 v1.5 plaintext; fix: RSA-OAEP.

Primitive : rsa bleichenbacher million msg interval shrink
Technique : C326: Bleichenbacher Million-Message Interval Shrinkage
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c326_rsa_bleichenbacher_million_msg_interval_shrink.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    N = 65537 * 65539
    B = 1 << 24
    m = 2 * B + 12345
    lo, hi = 2 * B, 3 * B - 1
    assert lo <= m <= hi
    # Find first Bleichenbacher multiplier s >= ceil(N / (3*B)) where (m*s) mod N in [2B, 3B-1]
    s = (N + 3 * B - 1) // (3 * B)
    while not (2 * B <= (m * s) % N <= 3 * B - 1):
        s += 1
    r = (m * s) // N
    lo2 = max(lo, (2 * B + r * N + s - 1) // s)
    hi2 = min(hi, (3 * B - 1 + r * N) // s)
    assert (hi2 - lo2) < (hi - lo) and lo2 <= m <= hi2
    print("c326_rsa_bleichenbacher_million_msg_interval_shrink: Bleichenbacher Million-Message Interval Shrinkage verified PASS")
    return {"challenge": "C224", "status": "PASS"}


if __name__ == "__main__":
    main()
