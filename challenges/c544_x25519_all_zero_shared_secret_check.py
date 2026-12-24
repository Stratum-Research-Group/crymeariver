#!/usr/bin/env python3
"""
C544: X25519 All-Zero Shared Secret Low-Order Point Check
=========================================================
Models RFC 7748 Sec. 6.1: if an X25519 peer sends a low-order public key
(e.g., `0x00 * 32`), `X25519(sk, peer_pub)` outputs `0x00 * 32`. Without
checking `not hmac.compare_digest(shared, b"\\x00" * 32)`, both parties
derive a known key. Enforcing the all-zero check rejects low-order points.

Primitive : x25519 all zero shared secret check
Technique : C544: X25519 All-Zero Shared Secret Low-Order Point Check
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c544_x25519_all_zero_shared_secret_check.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
P25519 = (1 << 255) - 19
A24 = 121665
ZERO_32 = b"\x00" * 32


def x25519_raw(k_bytes: bytes, u_bytes: bytes) -> bytes:
    k = int.from_bytes(k_bytes, "little") & ((1 << 254) - 8) | (1 << 254)
    u = int.from_bytes(u_bytes, "little") & ((1 << 255) - 1)
    x1, x2, z2, x3, z3 = u, 1, 0, u, 1
    swap = 0
    for t in range(254, -1, -1):
        kt = (k >> t) & 1
        swap ^= kt
        if swap:
            x2, x3 = x3, x2
            z2, z3 = z3, z2
        swap = kt
        a = (x2 + z2) % P25519
        aa = (a * a) % P25519
        b = (x2 - z2) % P25519
        bb = (b * b) % P25519
        e = (aa - bb) % P25519
        c = (x3 + z3) % P25519
        d = (x3 - z3) % P25519
        da = (d * a) % P25519
        cb = (c * b) % P25519
        x3 = pow(da + cb, 2, P25519)
        z3 = (x1 * pow(da - cb, 2, P25519)) % P25519
        x2 = (aa * bb) % P25519
        z2 = (e * (aa + A24 * e)) % P25519
    if swap:
        x2, x3 = x3, x2
        z2, z3 = z3, z2
    return ((x2 * pow(z2, P25519 - 2, P25519)) % P25519).to_bytes(32, "little")


def main() -> dict[str, int]:
    rng = seeded_rng(10544)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randbytes(32)
        shared = x25519_raw(sk, ZERO_32)
        if shared == ZERO_32:
            recovered += 1
        if not hmac.compare_digest(shared, ZERO_32):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C544 X25519 All-Zero Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
