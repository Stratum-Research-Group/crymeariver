#!/usr/bin/env python3
"""
C378: PKCS#11 HSM CKA_WRAP + CKA_DECRYPT Key-Extraction Conflict
================================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`USAGE=WRAP+DECRYPT`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `USAGE=WRAP_ONLY`.

Primitive : hsm pkcs11 cka extractable wrap leak
Technique : C378: PKCS#11 HSM CKA_WRAP + CKA_DECRYPT Key-Extraction Conflict
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c378_hsm_pkcs11_cka_extractable_wrap_leak.py
Control   : see negative-control assertion in main()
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
    rng = seeded_rng(545)
    hsm_key = rng.randbytes(32)
    good = b'USAGE=WRAP_ONLY'
    bad = b'USAGE=WRAP+DECRYPT'

    sig_good = sign_envelope(hsm_key, good)
    sig_bad = sign_envelope(hsm_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(hsm_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(hsm_key, good, bad, sig_bad)
    assert verify_fixed(hsm_key, good, good, sig_good)

    print("c378_hsm_pkcs11_cka_extractable_wrap_leak: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
