#!/usr/bin/env python3
"""
C870 [MODEL]: TUF Root-Key Rotation Threshold & Version-Increment Guard.
Verifies `new_version == old_version + 1` and threshold signatures from both
old and new root keysets.
"""

KIND = "model"


def verify_tuf_root_rotation(old_v: int, new_v: int, old_sigs: int, new_sigs: int, threshold: int) -> bool:
    return new_v == old_v + 1 and old_sigs >= threshold and new_sigs >= threshold


def main() -> None:
    assert verify_tuf_root_rotation(1, 2, old_sigs=2, new_sigs=2, threshold=2)
    assert not verify_tuf_root_rotation(1, 3, old_sigs=2, new_sigs=2, threshold=2)
    assert not verify_tuf_root_rotation(1, 2, old_sigs=1, new_sigs=2, threshold=2)
    print("C870 TUF Root-Key Rotation Threshold Guard: verified PASS")


if __name__ == "__main__":
    main()
