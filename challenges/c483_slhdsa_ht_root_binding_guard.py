#!/usr/bin/env python3
"""
C483 [MODEL]: SLH-DSA (FIPS 205) Hypertree Root-Binding Verification Guard.
Verifies that the top-layer XMSS root matches `PK.root` before accepting.
"""

import hmac

KIND = "model"


def verify_slhdsa_ht_root(computed_root: bytes, pk_root: bytes) -> bool:
    return len(computed_root) == len(pk_root) and hmac.compare_digest(computed_root, pk_root)


def main() -> None:
    pk_root = b"\xaa" * 16
    assert verify_slhdsa_ht_root(b"\xaa" * 16, pk_root)
    assert not verify_slhdsa_ht_root(b"\xbb" * 16, pk_root)
    print("C483 SLH-DSA Hypertree Root-Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
