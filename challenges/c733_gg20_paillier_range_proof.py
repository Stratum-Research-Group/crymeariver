#!/usr/bin/env python3
"""C733 [MODEL]: GG20/CGGMP Paillier Range-Proof Omission Guard."""

KIND = "model"


def verify_paillier_range_proof(has_proof: bool, share_bits: int, max_bits: int = 256) -> bool:
    return has_proof and 0 < share_bits <= max_bits


def main():
    assert verify_paillier_range_proof(True, 256)
    assert not verify_paillier_range_proof(False, 256)
    assert not verify_paillier_range_proof(True, 512)
    print("C733 GG20 Paillier Range Proof: missing/oversized proof rejected PASS")


if __name__ == "__main__":
    main()
