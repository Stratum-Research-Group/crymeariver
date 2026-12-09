"""C994: SLH-DSA (SPHINCS+) WOTS+ Checksum Omission Chain-Advance Forgery Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_wots_verify(msg_digits: list[int]) -> bool:
    """Without WOTS+ checksum, attacker can advance any digit d_i -> d_i + 1."""
    return all(0 <= d < 16 for d in msg_digits)


def guarded_wots_verify(msg_digits: list[int], csum_digits: list[int]) -> tuple[bool, str]:
    """FIPS 205 WOTS+ checksum = sum(15 - d_i) prevents advancing digits."""
    _ = hashlib.sha256(bytes(msg_digits)).digest()
    expected_csum = sum(15 - d for d in msg_digits)
    actual_csum = sum(csum_digits)
    if actual_csum != expected_csum:
        return False, "wots_checksum_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        digits = [3, 5, 7, 9]
        csum = [15 - d for d in digits]
        forged_digits = [4, 5, 7, 9 + (trial % 2)]
        assert vulnerable_wots_verify(forged_digits)
        ok, reason = guarded_wots_verify(forged_digits, csum)
        ctrl_blocked = (not ok) and reason == "wots_checksum_mismatch"
        assert ctrl_blocked
    print("C994 SLH-DSA (SPHINCS+) WOTS+ Checksum Omission Chain-Advance Forgery Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
