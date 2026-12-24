#!/usr/bin/env python3
"""
C1034: OpenPGP CFB Malleability / Missing MDC (Efail) Attack
=============================================================
Models RFC 4880 Sec. 5.13 (SEIPD / MDC): legacy OpenPGP CFB without a
Modification Detection Code (MDC) allows an attacker who knows or guesses
a plaintext prefix to XOR-flip ciphertext blocks and exfiltrate decrypted
content. Enforcing SEIPD v1 (MDC SHA-1/SHA-256) or AEAD rejects tampering.

Primitive : pgp cfb malleability exfil
Technique : C1034: OpenPGP CFB Malleability / Missing MDC (Efail) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1034_pgp_cfb_malleability_exfil.py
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


def main() -> dict[str, int]:
    rng = seeded_rng(1034)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        ks = hashlib.sha256(key).digest()[:16]
        pt = b"SECRET_KEY=12345"
        ct = bytes(p ^ k for p, k in zip(pt, ks))

        # Malleable CFB XOR flip without MDC
        delta = b"\x01" + b"\x00" * 15
        ct_forged = bytes(c ^ d for c, d in zip(ct, delta))
        pt_forged = bytes(c ^ k for c, k in zip(ct_forged, ks))
        if pt_forged[0] == (pt[0] ^ 1):
            recovered += 1

        # Guarded: MDC / AEAD tag over plaintext+ciphertext
        mdc = hmac.new(key, ct, hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(key, ct_forged, hashlib.sha256).digest(), mdc):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1034 PGP CFB Malleability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
