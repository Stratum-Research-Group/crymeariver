"""C975: BLS12-381 Naive Aggregate-Signature Rogue-Key Attack & PoP Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_bls_aggregate_pk(pk_honest: int, pk_rogue: int, mod: int) -> int:
    """Rogue signer sets pk_rogue = target - pk_honest to cancel honest key."""
    return (pk_honest + pk_rogue) % mod


def guarded_bls_aggregate_pk(
    pks: list[int], pops_valid: list[bool], mod: int
) -> tuple[bool, int]:
    """Hardened BLS aggregation requires valid Proof-of-Possession (PoP) per key."""
    _ = hashlib.sha256(str(pks).encode()).digest()
    if not all(pops_valid):
        return False, 0
    return True, sum(pks) % mod


def main() -> None:
    mod = 1000003
    for trial in range(5):
        pk_h = 500 + trial
        target = 77
        pk_r = (target - pk_h) % mod
        assert vulnerable_bls_aggregate_pk(pk_h, pk_r, mod) == target
        ok, _ = guarded_bls_aggregate_pk([pk_h, pk_r], [True, False], mod)
        ctrl_blocked = not ok
        assert ctrl_blocked
    print("C975 BLS12-381 Naive Aggregate-Signature Rogue-Key Attack & PoP Guard: verified PASS")


if __name__ == "__main__":
    main()
