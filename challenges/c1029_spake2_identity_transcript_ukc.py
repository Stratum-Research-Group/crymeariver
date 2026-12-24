#!/usr/bin/env python3
"""
C1029: SPAKE2 Identity-Omitted Transcript Unknown Key-Share (UKS) Attack
========================================================================
Models RFC 9382 (SPAKE2): the key-confirmation transcript TT MUST include
both party identities (`idA`, `idB`) alongside `pA`, `pB`, `K`, and `w`.
If `idA`/`idB` are omitted from TT, an active MITM can relay messages between
Alice and Bob while claiming to be Carol, causing Alice to believe she shares
a session key with Carol when she actually shares it with Bob (UKS).

Primitive : spake2 identity transcript ukc
Technique : C1029: SPAKE2 Identity-Omitted Transcript Unknown Key-Share (UKS) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1029_spake2_identity_transcript_ukc.py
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


def derive_key_vuln(p_a: bytes, p_b: bytes, k_shared: bytes) -> bytes:
    return hashlib.sha256(p_a + p_b + k_shared).digest()


def derive_key_strict(id_a: bytes, id_b: bytes, p_a: bytes, p_b: bytes, k_shared: bytes) -> bytes:
    return hashlib.sha256(id_a + b"|" + id_b + b"|" + p_a + p_b + k_shared).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(1029)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        p_a = rng.randbytes(32)
        p_b = rng.randbytes(32)
        k_shared = rng.randbytes(32)

        # Vulnerable: Alice thinks peer is Carol, Bob thinks peer is Alice, yet keys match!
        k_a_vuln = derive_key_vuln(p_a, p_b, k_shared)
        k_b_vuln = derive_key_vuln(p_a, p_b, k_shared)
        if k_a_vuln == k_b_vuln:
            recovered += 1

        # Guarded: transcript binds identities (Alice, Carol) vs (Alice, Bob)
        k_alice_carol = derive_key_strict(b"alice", b"carol", p_a, p_b, k_shared)
        k_bob_alice = derive_key_strict(b"alice", b"bob", p_a, p_b, k_shared)
        if k_alice_carol == k_bob_alice:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1029 SPAKE2 Identity Transcript UKS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
