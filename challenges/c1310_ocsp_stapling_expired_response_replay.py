#!/usr/bin/env python3
"""
C1310: OCSP Stapling Expired nextUpdate Revoked-Cert Replay
==========================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`STATUS=GOOD|NEXT=1765100000`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `STATUS=GOOD|NEXT=1765200000`.

Primitive : ocsp stapling expired response replay
Technique : C1310: OCSP Stapling Expired nextUpdate Revoked-Cert Replay
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1310_ocsp_stapling_expired_response_replay.py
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
    rng = seeded_rng(537)
    ocsp_key = rng.randbytes(32)
    good = b'STATUS=GOOD|NEXT=1765200000'
    bad = b'STATUS=GOOD|NEXT=1765100000'

    sig_good = sign_envelope(ocsp_key, good)
    sig_bad = sign_envelope(ocsp_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(ocsp_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(ocsp_key, good, bad, sig_bad)
    assert verify_fixed(ocsp_key, good, good, sig_good)

    print("c1310_ocsp_stapling_expired_response_replay: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
