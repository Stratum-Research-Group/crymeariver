"""C884: HyperNova/ProtoStar Cross-Term Omission Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_fold_verify(u1: int, u2: int, r: int, folded_u: int) -> bool:
    """Naive folding verifier checks u' == u1 + r*u2 without cross-term T."""
    return folded_u == u1 + r * u2


def guarded_fold_verify(u1: int, u2: int, r: int, cross_term_t: int, expected_t: int, folded_u: int) -> bool:
    """Hardened folding verifier binds cross-term T into folded instance."""
    return cross_term_t == expected_t and folded_u == u1 + r * u2 + r * cross_term_t


def main() -> None:
    for trial in range(5):
        r = int.from_bytes(hashlib.sha256(f"fold-{trial}".encode()).digest()[:2], "big") | 1
        u1, u2, expected_t = 3 + trial, 5 + trial, 11 + trial
        bogus_u = u1 + r * u2
        assert vulnerable_fold_verify(u1, u2, r, bogus_u)
        ctrl_blocked = not guarded_fold_verify(
            u1, u2, r, cross_term_t=0, expected_t=expected_t, folded_u=bogus_u
        )
        assert ctrl_blocked
    print("C884 HyperNova/ProtoStar Cross-Term Omission Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
