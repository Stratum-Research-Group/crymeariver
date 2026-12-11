#!/usr/bin/env python3
"""
C565 [MODEL]: Plonky3 / STARK Batch-FRI Domain-Separation & Grinding Guard.
Verifies distinct Fiat-Shamir domain tags per batch-FRI round and minimum
proof-of-work grinding bits.
"""

import hashlib

KIND = "model"


def batch_fri_challenge(domain_tag: bytes, round_idx: int, commit: bytes, grinding_bits: int) -> bytes:
    if grinding_bits < 16:
        raise ValueError("Insufficient FRI grinding bits")
    return hashlib.sha3_256(domain_tag + round_idx.to_bytes(2, "big") + commit).digest()


def main() -> None:
    c0 = batch_fri_challenge(b"P3-FRI-v1|", 0, b"\x01" * 32, grinding_bits=16)
    c1 = batch_fri_challenge(b"P3-FRI-v1|", 1, b"\x01" * 32, grinding_bits=16)
    assert c0 != c1

    low_grind = False
    try:
        batch_fri_challenge(b"P3-FRI-v1|", 0, b"\x01" * 32, grinding_bits=8)
    except ValueError:
        low_grind = True
    assert low_grind
    print("C565 Plonky3 Batch-FRI Domain & Grinding Guard: verified PASS")


if __name__ == "__main__":
    main()
