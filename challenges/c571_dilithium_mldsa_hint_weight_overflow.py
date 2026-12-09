#!/usr/bin/env python3
"""
C571: ML-DSA (FIPS 204) Signature Hint-Vector Weight Overflow Forgery
=====================================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`HINT_W=95>80`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `HINT_W=42<=80`.
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def sign_envelope(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()


def verify_vulnerable(key: bytes, payload: bytes, sig: bytes) -> bool:
    # Bug: verifies outer MAC/signature only, skips semantic/policy binding!
    return hmac.compare_digest(sign_envelope(key, payload), sig)


def verify_fixed(key: bytes, expected_claim: bytes, payload: bytes, sig: bytes) -> bool:
    if not hmac.compare_digest(sign_envelope(key, payload), sig):
        return False
    return hmac.compare_digest(payload, expected_claim)


def main():
    rng = seeded_rng(571)
    mldsa_key = rng.randbytes(32)
    good = b'HINT_W=42<=80'
    bad = b'HINT_W=95>80'

    sig_good = sign_envelope(mldsa_key, good)
    sig_bad = sign_envelope(mldsa_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(mldsa_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(mldsa_key, good, bad, sig_bad)
    assert verify_fixed(mldsa_key, good, good, sig_good)

    print("c571_dilithium_mldsa_hint_weight_overflow: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
