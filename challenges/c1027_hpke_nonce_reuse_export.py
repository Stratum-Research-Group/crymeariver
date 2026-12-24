#!/usr/bin/env python3
"""
C1027: HPKE Sequence-Number Nonce Reuse Attack
===============================================
Models RFC 9180 Sec. 5.2: HPKE `Context.Seal(aad, pt)` computes
`nonce = base_nonce XOR seq` and increments `seq`. If a sender resets `seq = 0`
(or clones an HPKE context without advancing `seq`), two distinct plaintexts
are encrypted under the same `(key, nonce)` pair, leaking `P1 XOR P2 = C1 XOR C2`.
Monotonic `seq` advancement produces distinct nonces and blocks keystream reuse.

Primitive : hpke nonce reuse export
Technique : C1027: HPKE Sequence-Number Nonce Reuse Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1027_hpke_nonce_reuse_export.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def seal_stream(key: bytes, base_nonce: bytes, seq: int, pt: bytes) -> bytes:
    nonce = bytes(b ^ s for b, s in zip(base_nonce, seq.to_bytes(len(base_nonce), "big")))
    ks = hmac.new(key, nonce, hashlib.sha256).digest()[: len(pt)]
    return bytes(p ^ k for p, k in zip(pt, ks))


def main() -> dict[str, int]:
    rng = seeded_rng(1027)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        base_nonce = rng.randbytes(12)
        p1 = rng.randbytes(16)
        p2 = rng.randbytes(16)
        expected_xor = bytes(a ^ b for a, b in zip(p1, p2))

        # Vulnerable: seq reset to 0 on both Seal calls
        c1_vuln = seal_stream(key, base_nonce, 0, p1)
        c2_vuln = seal_stream(key, base_nonce, 0, p2)
        if bytes(a ^ b for a, b in zip(c1_vuln, c2_vuln)) == expected_xor:
            recovered += 1

        # Guarded: monotonic seq = 0, 1
        c1_ok = seal_stream(key, base_nonce, 0, p1)
        c2_ok = seal_stream(key, base_nonce, 1, p2)
        if bytes(a ^ b for a, b in zip(c1_ok, c2_ok)) == expected_xor:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1027 HPKE Nonce Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
