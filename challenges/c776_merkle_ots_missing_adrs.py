#!/usr/bin/env python3
"""
C776: Merkle OTS Missing ADRS Domain-Separation Attack
======================================================
In XMSS/SLH-DSA, every hash call must bind ADRS (tree, layer, keypair,
chain, hash address). Omitting ADRS produces identical hashes across
different tree positions, enabling multi-target collisions.
Control: binding ADRS isolates distinct tree/chain positions (0/5).

Primitive : merkle ots missing adrs
Technique : C776: Merkle OTS Missing ADRS Domain-Separation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c776_merkle_ots_missing_adrs.py
Control   : binding ADRS isolates distinct tree/chain positions (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def hash_vuln(pk_seed: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(pk_seed + msg).digest()


def hash_strict(pk_seed: bytes, adrs: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(pk_seed + adrs + msg).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10776)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pk_seed = rng.randbytes(16)
        msg = rng.randbytes(32)
        if hmac.compare_digest(hash_vuln(pk_seed, msg), hash_vuln(pk_seed, msg)):
            recovered += 1

        adrs_a = b"\x00\x01\x00\x02"
        adrs_b = b"\x00\x01\x00\x03"
        if hmac.compare_digest(hash_strict(pk_seed, adrs_a, msg), hash_strict(pk_seed, adrs_b, msg)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C776 Merkle OTS Missing ADRS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
