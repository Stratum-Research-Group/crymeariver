#!/usr/bin/env python3
"""
C1245 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard.
Verifies exact 48-byte SHA-384 launch-measurement digest match.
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
