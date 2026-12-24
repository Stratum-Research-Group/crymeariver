#!/usr/bin/env python3
"""
C199: RFC 5869 HKDFExpand Equivalence vs Full HKDF
==================================================
Verifies RFC 5869 two-stage Extract-then-Expand equivalence:
- Computing `PRK = HMAC-SHA256(salt, IKM)` followed by `HKDFExpand(PRK, info)`
  matches full `HKDF(salt, info).derive(IKM)` byte-for-byte (`20/20`).
- Changing `salt` yields completely distinct output (`0/20` matches).

Primitive : hkdf expand equivalence
Technique : C199: RFC 5869 HKDFExpand Equivalence vs Full HKDF
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c199_hkdf_expand_equivalence.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import hashlib
import hmac
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF, HKDFExpand


def main():
    trials = 20
    equiv_ok = 0
    salt_diff_eq = 0

    for i in range(trials):
        ikm = os.urandom(32)
        salt1 = os.urandom(16)
        salt2 = os.urandom(16)
        info = f"c130-ctx-{i:02d}".encode()

        full_okm = HKDF(algorithm=hashes.SHA256(), length=64, salt=salt1, info=info).derive(ikm)
        prk = hmac.new(salt1, ikm, hashlib.sha256).digest()
        exp_okm = HKDFExpand(algorithm=hashes.SHA256(), length=64, info=info).derive(prk)

        if hmac.compare_digest(full_okm, exp_okm):
            equiv_ok += 1

        other_okm = HKDF(algorithm=hashes.SHA256(), length=64, salt=salt2, info=info).derive(ikm)
        if hmac.compare_digest(full_okm, other_okm):
            salt_diff_eq += 1

    print(
        f"c199_hkdf_expand_equivalence: exact_match={equiv_ok}/{trials}, "
        f"diff_salt_collision={salt_diff_eq}/{trials}"
    )
    assert equiv_ok == trials
    assert salt_diff_eq == 0


if __name__ == "__main__":
    main()
