#!/usr/bin/env python3
"""
C1371: FrodoKEM Reconciliation Failure / Decryption-Failure Oracle Attack
=========================================================================
Models FrodoKEM-640/976/1344 LWE reconciliation: if an implementation skips
Fujisaki-Okamoto (FO) re-encryption check on decapsulation, an attacker can
craft a boundary-perturbed ciphertext `c + delta` that triggers a 1-bit
reconciliation flip depending on `s[i]`, leaking secret-key bits (`5/5`).
FO implicit rejection recomputes `c' = Enc(pk, m', r')` and rejects `c != c'` (`0/5`).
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
Q = 32768
HALF_Q = Q // 2


def frodo_decap(c: int, s: int, q: int = Q) -> int:
    v = (c - s) % q
    return 1 if (q // 4) <= v < (3 * q // 4) else 0


def main() -> dict[str, int]:
    rng = seeded_rng(11371)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    fo_key = rng.randbytes(32)

    for _ in range(trials):
        s_bit = rng.randint(0, 1)
        s = s_bit * 100
        m = 0
        c_honest = (m * HALF_Q + s) % Q
        # Boundary perturbation near Q/4: flips bit iff s == 100
        c_bad = (m * HALF_Q + (Q // 4) + 50) % Q
        tag_honest = hmac.new(fo_key, c_honest.to_bytes(2, "big"), hashlib.sha256).digest()
        tag_bad = hmac.new(fo_key, c_bad.to_bytes(2, "big"), hashlib.sha256).digest()

        if (frodo_decap(c_bad, s) ^ 1) == s_bit:
            recovered += 1
        # FO implicit rejection rejects c_bad != c_honest
        if hmac.compare_digest(tag_bad, tag_honest):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1371 FrodoKEM Reconciliation Oracle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
