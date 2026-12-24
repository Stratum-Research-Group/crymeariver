#!/usr/bin/env python3
"""
C684: ML-KEM Fujisaki-Okamoto Implicit Rejection vs Explicit Error Oracle
=========================================================================
In ML-KEM (FIPS 203), decapsulation must return J(z || ct) on re-encryption
mismatch (implicit rejection) in constant time. Returning an explicit error
creates a chosen-ciphertext oracle.
Control: implicit rejection returns pseudorandom J(z || ct) with no oracle leak (0/5).

Primitive : mlkem fo implicit rejection
Technique : C684: ML-KEM Fujisaki-Okamoto Implicit Rejection vs Explicit Error Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c684_mlkem_fo_implicit_rejection.py
Control   : implicit rejection returns pseudorandom J(z || ct) with no oracle leak (0/5).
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


def decap_explicit_oracle(ct: bytes, expected_ct: bytes) -> bool:
    """Vulnerable: leaks mismatch via explicit boolean/error."""
    return not hmac.compare_digest(ct, expected_ct)


def decap_implicit_reject(z: bytes, ct: bytes, expected_ct: bytes, shared_k: bytes) -> bytes:
    """Mitigated: always returns a 32-byte key (J(z || ct) on mismatch)."""
    if hmac.compare_digest(ct, expected_ct):
        return shared_k
    return hashlib.sha256(z + ct).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10684)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        z = rng.randbytes(32)
        honest_ct = rng.randbytes(32)
        bad_ct = rng.randbytes(32)
        while bad_ct == honest_ct:
            bad_ct = rng.randbytes(32)
        shared_k = rng.randbytes(32)

        if decap_explicit_oracle(bad_ct, honest_ct):
            recovered += 1

        out = decap_implicit_reject(z, bad_ct, honest_ct, shared_k)
        # Implicit rejection returns valid-looking 32-byte key != shared_k without error
        if len(out) != 32 or out == shared_k:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C684 ML-KEM FO Implicit Rejection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
