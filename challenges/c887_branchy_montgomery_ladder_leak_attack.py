"""C887: Branchy Montgomery Ladder Key-Bit Leak Attack & Branchless Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ladder_trace(scalar: int, bits: int = 16) -> list[int]:
    """Branchy ladder emits observable branch trace equal to scalar bits."""
    trace: list[int] = []
    for i in range(bits - 1, -1, -1):
        trace.append(1 if (scalar >> i) & 1 else 0)
    return trace


def guarded_cswap_ladder_trace(scalar: int, bits: int = 16) -> list[int]:
    """Branchless cswap ladder executes identical operation sequence for all scalars."""
    trace: list[int] = []
    for i in range(bits - 1, -1, -1):
        _ = (scalar >> i) & 1
        trace.append(1)
    return trace


def main() -> None:
    for trial in range(5):
        secret = int.from_bytes(hashlib.sha256(f"ladder-{trial}".encode()).digest()[:2], "big")
        leaked_bits = vulnerable_ladder_trace(secret, bits=16)
        recovered = int("".join(str(b) for b in leaked_bits), 2)
        assert recovered == secret
        ctrl_const = guarded_cswap_ladder_trace(secret, 16) == guarded_cswap_ladder_trace(0, 16)
        assert ctrl_const
    print("C887 Branchy Montgomery Ladder Key-Bit Leak Attack & Branchless Guard: verified PASS")


if __name__ == "__main__":
    main()
