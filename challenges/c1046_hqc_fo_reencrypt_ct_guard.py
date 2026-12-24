#!/usr/bin/env python3
"""
C1046 [MODEL]: HQC Fujisaki-Okamoto Constant-Time Re-Encryption & Implicit Rejection Guard.
Verifies that HQC decapsulation uses constant-time ciphertext comparison
(hmac.compare_digest) and deterministic implicit rejection on mismatch.

Primitive : hqc fo reencrypt ct guard
Technique : C1046 [MODEL]: HQC Fujisaki-Okamoto Constant-Time Re-Encryption & Implicit Rejection Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1046_hqc_fo_reencrypt_ct_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib
import hmac

KIND = "model"


def hqc_fo_decaps(sk_z: bytes, ct: bytes, expected_ct: bytes, ss_valid: bytes) -> bytes:
    k_reject = hashlib.sha3_256(b"HQC-REJ|" + sk_z + ct).digest()
    ok = hmac.compare_digest(ct, expected_ct)
    return ss_valid if ok else k_reject


def main() -> None:
    z = b"\x55" * 32
    ct = b"\xaa" * 64
    ss = b"\x11" * 32
    assert hqc_fo_decaps(z, ct, ct, ss) == ss
    assert hqc_fo_decaps(z, b"\xab" + ct[1:], ct, ss) != ss
    print("C1046 HQC FO Constant-Time Implicit Rejection Guard: verified PASS")


if __name__ == "__main__":
    main()
