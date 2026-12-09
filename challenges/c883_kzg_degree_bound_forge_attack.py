"""C883: KZG Degree-Bound Omission Forgery Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_kzg_verify(claimed_eval: int, target_eval: int) -> bool:
    """Naive verifier checks only evaluation equality, ignoring degree bound."""
    return claimed_eval == target_eval


def guarded_kzg_verify(claimed_eval: int, target_eval: int, poly_degree: int, max_degree: int) -> bool:
    """Hardened verifier enforces degree bound alongside evaluation equality."""
    return poly_degree <= max_degree and claimed_eval == target_eval


def main() -> None:
    max_deg = 8
    for trial in range(5):
        challenge = int.from_bytes(hashlib.sha256(f"kzg-{trial}".encode()).digest()[:4], "big")
        forged_deg = max_deg + 1 + trial
        assert vulnerable_kzg_verify(claimed_eval=challenge, target_eval=challenge)
        ctrl_blocked = not guarded_kzg_verify(
            claimed_eval=challenge, target_eval=challenge, poly_degree=forged_deg, max_degree=max_deg
        )
        assert ctrl_blocked
    print("C883 KZG Degree-Bound Omission Forgery Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
