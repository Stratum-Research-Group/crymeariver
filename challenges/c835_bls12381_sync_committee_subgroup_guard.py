#!/usr/bin/env python3
"""
C835 [MODEL]: BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard.
Verifies non-infinity G1 point and prime-order subgroup membership flag.
"""

KIND = "model"


def verify_bls_pubkey(is_infinity: bool, in_subgroup: bool, compressed_len: int) -> bool:
    return (not is_infinity) and in_subgroup and compressed_len == 48


def main() -> None:
    assert verify_bls_pubkey(False, True, 48)
    assert not verify_bls_pubkey(True, True, 48)
    assert not verify_bls_pubkey(False, False, 48)
    print("C835 BLS12-381 Sync-Committee Subgroup Guard: verified PASS")


if __name__ == "__main__":
    main()
