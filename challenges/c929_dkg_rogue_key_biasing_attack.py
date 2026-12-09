"""C929: DKG Last-Mover Rogue-Key Biasing Attack & Commit-Reveal PoP Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dkg_aggregate(pks: list[int], mod: int) -> int:
    """Without commit-then-reveal, last mover sets PK_last = target - sum(others)."""
    return sum(pks) % mod


def guarded_dkg_aggregate(
    commits: list[bytes], pks: list[int], pops_valid: list[bool]
) -> tuple[bool, str]:
    """Hardened DKG requires H(PK_i) == commit_i and valid Proof-of-Possession."""
    for c, pk, pop_ok in zip(commits, pks, pops_valid, strict=True):
        if not pop_ok or hashlib.sha256(str(pk).encode()).digest() != c:
            return False, "dkg_rogue_key_rejected"
    return True, "ok"


def main() -> None:
    mod = 1000003
    for trial in range(5):
        pk1 = 100 + trial
        target = 42
        rogue_pk2 = (target - pk1) % mod
        assert vulnerable_dkg_aggregate([pk1, rogue_pk2], mod) == target
        c1 = hashlib.sha256(str(pk1).encode()).digest()
        c2 = hashlib.sha256(b"other").digest()
        ok, reason = guarded_dkg_aggregate([c1, c2], [pk1, rogue_pk2], [True, False])
        ctrl_blocked = (not ok) and reason == "dkg_rogue_key_rejected"
        assert ctrl_blocked
    print("C929 DKG Last-Mover Rogue-Key Biasing Attack & Commit-Reveal PoP Guard: verified PASS")


if __name__ == "__main__":
    main()
