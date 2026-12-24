#!/usr/bin/env python3
"""
C1225 [MODEL]: AWS Nitro Enclave PCR0 / PCR8 Attestation Pinning Guard.
Verifies Nitro Enclave COSE attestation PCR0 (image) and PCR8 (signing cert)
against pinned golden measurements.

Primitive : aws nitro enclave pcr guard
Technique : C1225 [MODEL]: AWS Nitro Enclave PCR0 / PCR8 Attestation Pinning Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1225_aws_nitro_enclave_pcr_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_nitro_pcrs(pcr0: bytes, exp_pcr0: bytes, pcr8: bytes, exp_pcr8: bytes) -> bool:
    return hmac.compare_digest(pcr0, exp_pcr0) and hmac.compare_digest(pcr8, exp_pcr8)


def main() -> None:
    p0 = b"\x11" * 48
    p8 = b"\x22" * 48
    assert verify_nitro_pcrs(p0, p0, p8, p8)
    assert not verify_nitro_pcrs(b"\x00" * 48, p0, p8, p8)
    assert not verify_nitro_pcrs(p0, p0, b"\x00" * 48, p8)
    print("C1225 AWS Nitro Enclave PCR0/PCR8 Guard: verified PASS")


if __name__ == "__main__":
    main()
