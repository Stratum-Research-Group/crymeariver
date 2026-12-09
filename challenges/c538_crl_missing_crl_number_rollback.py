#!/usr/bin/env python3
"""
C538: X.509 CRL Rollback Attack via Ignored cRLNumber
=====================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`CRL_NUM=39|REVOKED=none`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `CRL_NUM=42|REVOKED=cert7`.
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
    rng = seeded_rng(538)
    crl_key = rng.randbytes(32)
    good = b'CRL_NUM=42|REVOKED=cert7'
    bad = b'CRL_NUM=39|REVOKED=none'

    sig_good = sign_envelope(crl_key, good)
    sig_bad = sign_envelope(crl_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(crl_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(crl_key, good, bad, sig_bad)
    assert verify_fixed(crl_key, good, good, sig_good)

    print("c538_crl_missing_crl_number_rollback: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
