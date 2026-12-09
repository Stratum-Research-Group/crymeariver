#!/usr/bin/env python3
"""
C563: IBC Light Client Missing Trust-Period Expiry Check
========================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`AGE=1000000>604800`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `AGE=3600<604800`.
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
    rng = seeded_rng(563)
    ibc_key = rng.randbytes(32)
    good = b'AGE=3600<604800'
    bad = b'AGE=1000000>604800'

    sig_good = sign_envelope(ibc_key, good)
    sig_bad = sign_envelope(ibc_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(ibc_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(ibc_key, good, bad, sig_bad)
    assert verify_fixed(ibc_key, good, good, sig_good)

    print("c563_cosmos_ibc_light_client_untrusted_header: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
