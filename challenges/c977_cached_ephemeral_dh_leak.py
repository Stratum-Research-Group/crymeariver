#!/usr/bin/env python3
"""
C977: Cached Ephemeral DH Key Compromise Attack
===============================================
Models RFC 8446 / TLS-DHE ephemeral key reuse: if a server caches an
ephemeral DH keypair `(x, g^x mod Q)` across two handshakes, compromising
`x` from session 1 allows an attacker to compute `g^(x*y2) mod Q` and
decrypt session 2. Generating a fresh ephemeral `x2` per handshake blocks it.

Primitive : cached ephemeral dh leak
Technique : C977: Cached Ephemeral DH Key Compromise Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c977_cached_ephemeral_dh_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
Q = (1 << 61) - 1
G = 5


def main() -> dict[str, int]:
    rng = seeded_rng(10977)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x1 = rng.randrange(2, Q - 1)
        pub_s1 = pow(G, x1, Q)
        y2 = rng.randrange(2, Q - 1)
        pub_c2 = pow(G, y2, Q)

        # Vulnerable: server reuses cached (x1, pub_s1) for session 2
        k_session2 = hashlib.sha256(str(pow(pub_s1, y2, Q)).encode()).digest()
        k_atk_compromised = hashlib.sha256(str(pow(pub_c2, x1, Q)).encode()).digest()
        if k_atk_compromised == k_session2:
            recovered += 1

        # Control: server generates a fresh ephemeral x2 != x1 for session 2
        x2 = rng.randrange(2, Q - 1)
        while x2 == x1:
            x2 = rng.randrange(2, Q - 1)
        pub_s2 = pow(G, x2, Q)
        k_fresh_session2 = hashlib.sha256(str(pow(pub_s2, y2, Q)).encode()).digest()
        if k_atk_compromised == k_fresh_session2:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C977 Cached Ephemeral DH Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
