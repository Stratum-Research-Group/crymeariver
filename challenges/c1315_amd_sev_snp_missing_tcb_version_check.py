#!/usr/bin/env python3
"""
C1315: AMD SEV-SNP Attestation Missing Minimum TCB_VERSION Check
===============================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`TCB=2.0.100.50`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `TCB=3.0.151.115`.

Primitive : amd sev snp missing tcb version check
Technique : C1315: AMD SEV-SNP Attestation Missing Minimum TCB_VERSION Check
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1315_amd_sev_snp_missing_tcb_version_check.py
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
    rng = seeded_rng(547)
    vcek_key = rng.randbytes(32)
    good = b'TCB=3.0.151.115'
    bad = b'TCB=2.0.100.50'

    sig_good = sign_envelope(vcek_key, good)
    sig_bad = sign_envelope(vcek_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(vcek_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(vcek_key, good, bad, sig_bad)
    assert verify_fixed(vcek_key, good, good, sig_good)

    print("c1315_amd_sev_snp_missing_tcb_version_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
