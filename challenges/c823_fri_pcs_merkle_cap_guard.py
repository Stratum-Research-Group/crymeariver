#!/usr/bin/env python3
"""
C823 [MODEL]: FRI-PCS Merkle-Cap Opening & Path-Length Guard.
Verifies Merkle-cap index bounds and exact authentication-path depth.
"""

KIND = "model"


def verify_merkle_cap_opening(leaf_idx: int, num_leaves: int, path_len: int, cap_height: int) -> bool:
    if not (0 <= leaf_idx < num_leaves) or num_leaves <= 0:
        return False
    expected_len = num_leaves.bit_length() - 1 - cap_height
    return path_len == expected_len and expected_len >= 0


def main() -> None:
    assert verify_merkle_cap_opening(3, num_leaves=64, path_len=4, cap_height=2)
    assert not verify_merkle_cap_opening(64, num_leaves=64, path_len=4, cap_height=2)
    assert not verify_merkle_cap_opening(3, num_leaves=64, path_len=2, cap_height=2)
    print("C823 FRI-PCS Merkle-Cap Opening Guard: verified PASS")


if __name__ == "__main__":
    main()
