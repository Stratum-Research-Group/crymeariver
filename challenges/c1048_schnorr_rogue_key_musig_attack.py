"""C1048: Naive Schnorr MuSig Rogue-Key Cancellation Attack & MuSig2 KeyAgg Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_musig_sum(pk_honest: int, pk_rogue: int, mod: int) -> int:
    """Plain key addition allows pk_rogue = target - pk_honest."""
    return (pk_honest + pk_rogue) % mod


def guarded_musig2_keyagg(pk1: int, pk2: int, mod: int) -> int:
    """MuSig2 KeyAgg weights each key by a_i = H(L || pk_i) to prevent cancellation."""
    l_hash = hashlib.sha256(f"{pk1}:{pk2}".encode()).digest()
    a1 = int.from_bytes(hashlib.sha256(l_hash + str(pk1).encode()).digest()[:4], "big")
    a2 = int.from_bytes(hashlib.sha256(l_hash + str(pk2).encode()).digest()[:4], "big")
    return (a1 * pk1 + a2 * pk2) % mod


def main() -> None:
    mod = 1000003
    for trial in range(5):
        pk_h = 500 + trial
        target = 77
        pk_r = (target - pk_h) % mod
        assert vulnerable_musig_sum(pk_h, pk_r, mod) == target
        agg = guarded_musig2_keyagg(pk_h, pk_r, mod)
        ctrl_uncanceled = agg != target
        assert ctrl_uncanceled
    print("C1048 Naive Schnorr MuSig Rogue-Key Cancellation Attack & MuSig2 KeyAgg Guard: verified PASS")


if __name__ == "__main__":
    main()
