#!/usr/bin/env python3
"""
C1245 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard.
Verifies exact 48-byte SHA-384 launch-measurement digest match.

Primitive : sev snp guest vmsa digest guard
Technique : C1245 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1245_sev_snp_guest_vmsa_digest_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_snp_launch_digest(measurement: bytes, expected: bytes) -> bool:
    return len(measurement) == 48 and hmac.compare_digest(measurement, expected)


def main() -> None:
    m = b"\x44" * 48
    assert verify_snp_launch_digest(m, m)
    assert not verify_snp_launch_digest(b"\x00" * 48, m)
    print("C1245 AMD SEV-SNP Launch-Digest Guard: verified PASS")


if __name__ == "__main__":
    main()
