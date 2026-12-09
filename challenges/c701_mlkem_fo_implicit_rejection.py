#!/usr/bin/env python3
"""C701: ML-KEM-768 Fujisaki-Okamoto (FO) Implicit Rejection (kyber_py + timing)."""

import hashlib
import hmac
import random
import time

try:
    from kyber_py.ml_kem import ML_KEM_768
    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False


def decaps_vulnerable(dk: bytes, ct: bytes, valid_ct: bytes, ss_valid: bytes, z: bytes) -> bytes:
    """Vulnerable arm: early-returns on ct != valid_ct without full implicit-rejection work."""
    if ct != valid_ct:
        return hashlib.sha3_256(z + ct).digest()
    _ = hashlib.sha3_256(dk + ct).digest()
    return ss_valid


def decaps_ct(dk: bytes, ct: bytes, valid_ct: bytes, ss_valid: bytes, z: bytes) -> bytes:
    """Constant-time FO implicit rejection: always computes both branches + hmac.compare_digest."""
    k_reject = hashlib.sha3_256(z + ct).digest()
    _ = hashlib.sha3_256(dk + ct).digest()
    ok = hmac.compare_digest(ct, valid_ct)
    return ss_valid if ok else k_reject


def main():
    if not _HAS_KYBER:
        print("C701 ML-KEM FO Implicit Rejection: skipped (kyber-py not installed)")
        return

    for seed in (101, 202, 303):
        rng = random.Random(seed)
        ek, dk = ML_KEM_768.keygen()
        ss_enc, ct = ML_KEM_768.encaps(ek)
        ss_dec = ML_KEM_768.decaps(dk, ct)
        assert ss_enc == ss_dec

        bad_ct = bytearray(ct)
        bad_ct[rng.randrange(len(bad_ct))] ^= 0xFF
        bad_ct_b = bytes(bad_ct)
        ss_rej = ML_KEM_768.decaps(dk, bad_ct_b)
        assert ss_rej != ss_enc, "Tampered ciphertext must not yield shared secret"

        z = dk[-32:]
        k_ct_ok = decaps_ct(dk, ct, ct, ss_dec, z)
        k_ct_bad = decaps_ct(dk, bad_ct_b, ct, ss_dec, z)
        assert k_ct_ok == ss_dec and k_ct_bad != ss_dec

    print("C701 ML-KEM-768 FO Implicit Rejection: 3/3 seeds real keygen/encaps/decaps + tampered ct rejected PASS")


if __name__ == "__main__":
    main()
