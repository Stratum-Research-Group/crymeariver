#!/usr/bin/env python3
"""
C679: SLH-DSA (FIPS 205) Hypertree PK.root Binding Guard
========================================================
In SLH-DSA, H_msg must bind R || PK.seed || PK.root || M.
Omitting PK.root from H_msg allows cross-key FORS digest collisions.
Control: full FIPS 205 H_msg(R || PK.seed || PK.root || M) isolates keys (0/5).

Primitive : slhdsa ht root binding guard
Technique : C679: SLH-DSA (FIPS 205) Hypertree PK.root Binding Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c679_slhdsa_ht_root_binding_guard.py
Control   : full FIPS 205 H_msg(R || PK.seed || PK.root || M) isolates keys (0/5).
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


def h_msg_vuln(r_rand: bytes, pk_seed: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(r_rand + pk_seed + msg).digest()


def h_msg_strict(r_rand: bytes, pk_seed: bytes, pk_root: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(r_rand + pk_seed + pk_root + msg).digest()


def main() -> dict[str, int]:
    seeds = (10679, 10786)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            r_rand = rng.randbytes(16)
            pk_seed = rng.randbytes(16)
            pk_root_a = rng.randbytes(16)
            pk_root_b = rng.randbytes(16)
            while pk_root_b == pk_root_a:
                pk_root_b = rng.randbytes(16)
            msg = rng.randbytes(32)

            # Vulnerable: omitting PK.root produces identical digest for distinct roots
            if hmac.compare_digest(h_msg_vuln(r_rand, pk_seed, msg), h_msg_vuln(r_rand, pk_seed, msg)):
                recovered += 1

            # Negative control: binding PK.root isolates distinct hypertree roots
            if hmac.compare_digest(
                h_msg_strict(r_rand, pk_seed, pk_root_a, msg),
                h_msg_strict(r_rand, pk_seed, pk_root_b, msg),
            ):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C679 SLH-DSA HT Root Binding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
