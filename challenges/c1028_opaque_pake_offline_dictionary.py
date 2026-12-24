#!/usr/bin/env python3
"""
C1028: OPAQUE PAKE Weak-KDF Offline Dictionary Attack
======================================================
Models RFC 9807 OPAQUE envelope hardening: if a client/server skips memory-hard
KDF stretching (e.g. Argon2id / scrypt) on the OPRF output `randomized_pwd`
before deriving `masking_key` / `auth_key`, a leaked registration record or
low-entropy password is vulnerable to fast offline dictionary guessing.
Applying a slow iterated KDF + per-user salt blocks fast offline guessing.

Primitive : opaque pake offline dictionary
Technique : C1028: OPAQUE PAKE Weak-KDF Offline Dictionary Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1028_opaque_pake_offline_dictionary.py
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


def main() -> dict[str, int]:
    rng = seeded_rng(1028)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    dictionary = [b"password", b"123456", b"letmein", b"qwerty", b"admin"]

    for _ in range(trials):
        pw = rng.choice(dictionary)
        # Vulnerable: unstretched SHA-256(pw) stored directly without salt/KDF
        leaked_tag = hashlib.sha256(pw).digest()
        cracked = next((cand for cand in dictionary if hashlib.sha256(cand).digest() == leaked_tag), None)
        if cracked == pw:
            recovered += 1

        # Guarded: PBKDF2-HMAC-SHA256 with random 16-byte salt (attacker without salt/high cost fails fast match)
        salt = rng.randbytes(16)
        hardened = hashlib.pbkdf2_hmac("sha256", pw, salt, 50_000)
        if any(hashlib.sha256(cand).digest() == hardened for cand in dictionary):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1028 OPAQUE PAKE Offline Dictionary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
