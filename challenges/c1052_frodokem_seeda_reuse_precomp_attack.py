"""C1052: FrodoKEM seed_A Reuse Precomputation Amortization Attack & Fresh-Seed Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_frodokem_seeda(seed_a: bytes, seen_seeds: set[bytes]) -> bool:
    """Reusing static seed_A across sessions enables amortized precomputation."""
    _ = seen_seeds
    return len(seed_a) == 16


def guarded_frodokem_fresh_seeda(seed_a: bytes, seen_seeds: set[bytes]) -> tuple[bool, str]:
    """Hardened FrodoKEM requires fresh 16-byte CSPRNG seed_A per keygen."""
    _ = hashlib.sha256(seed_a).digest()
    if len(seed_a) != 16 or seed_a in seen_seeds:
        return False, "frodokem_seeda_reused"
    seen_seeds.add(seed_a)
    return True, "ok"


def main() -> None:
    seen: set[bytes] = set()
    for trial in range(5):
        seed = f"seeda-{trial}".ljust(16, "0").encode()
        assert vulnerable_frodokem_seeda(seed, seen)
        ok1, _ = guarded_frodokem_fresh_seeda(seed, seen)
        ok2, reason2 = guarded_frodokem_fresh_seeda(seed, seen)
        ctrl_blocked = ok1 and (not ok2) and reason2 == "frodokem_seeda_reused"
        assert ctrl_blocked
    print("C1052 FrodoKEM seed_A Reuse Precomputation Amortization Attack & Fresh-Seed Guard: verified PASS")


if __name__ == "__main__":
    main()
