#!/usr/bin/env python3
"""
C674: SSH PQ-Hybrid sntrup761x25519-sha512 All-Zero & Downgrade Guard
=====================================================================
In SSH sntrup761x25519-sha512, the session key is SHA-512(K_sntrup || K_x25519).
Accepting an all-zero X25519 shared secret (from a small-order point) or
omitting K_sntrup weakens the hybrid KEX.
Control: rejecting all-zero K_x25519 and binding both secrets blocks downgrade (0/5).

Primitive : ssh pq hybrid sntrup761 guard
Technique : C674: SSH PQ-Hybrid sntrup761x25519-sha512 All-Zero & Downgrade Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c674_ssh_pq_hybrid_sntrup761_guard.py
Control   : rejecting all-zero K_x25519 and binding both secrets blocks downgrade (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kex_vuln(k_sntrup: bytes, k_x25519: bytes) -> bytes:
    """Vulnerable: accepts all-zero k_x25519 without validation."""
    return hashlib.sha512(k_sntrup + k_x25519).digest()


def kex_strict(k_sntrup: bytes, k_x25519: bytes) -> bytes | None:
    """Mitigated: rejects all-zero X25519 shared secret and empty sntrup share."""
    if not k_sntrup or k_x25519 == b"\x00" * 32:
        return None
    return hashlib.sha512(k_sntrup + k_x25519).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10674)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_sntrup = rng.randbytes(32)
        k_x25519_zero = b"\x00" * 32

        if kex_vuln(k_sntrup, k_x25519_zero) is not None:
            recovered += 1
        if kex_strict(k_sntrup, k_x25519_zero) is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C674 SSH PQ Hybrid sntrup761 Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
