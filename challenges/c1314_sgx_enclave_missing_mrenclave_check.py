#!/usr/bin/env python3
"""
C1314: TEE / SGX Remote Attestation Missing MRENCLAVE Pinning
============================================================
End-to-end signed-envelope simulation demonstrating acceptance of an
unvalidated claim (`MRENCLAVE=attacker_enclave_hash`) when only the outer cryptographic
signature is checked, vs. strict policy + signature verification accepting
only `MRENCLAVE=expected_prod_hash`.

Primitive : sgx enclave missing mrenclave check
Technique : C1314: TEE / SGX Remote Attestation Missing MRENCLAVE Pinning
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1314_sgx_enclave_missing_mrenclave_check.py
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
    rng = seeded_rng(546)
    ias_key = rng.randbytes(32)
    good = b'MRENCLAVE=expected_prod_hash'
    bad = b'MRENCLAVE=attacker_enclave_hash'

    sig_good = sign_envelope(ias_key, good)
    sig_bad = sign_envelope(ias_key, bad)

    # Vulnerable verifier accepts validly-signed bad claim
    assert verify_vulnerable(ias_key, bad, sig_bad)
    # Fixed verifier rejects bad claim and accepts only expected policy-bound claim
    assert not verify_fixed(ias_key, good, bad, sig_bad)
    assert verify_fixed(ias_key, good, good, sig_good)

    print("c1314_sgx_enclave_missing_mrenclave_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
