"""C919: Compiler -O2 constant-time branch elimination vs bitwise mask select.

Models how a branchy secret-dependent selection leaks via execution path,
whereas constant-time bitwise masking selects without secret-dependent branches.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def ct_select(cond: int, a: int, b: int) -> int:
    mask = -(cond & 1)
    return (a & ~mask) | (b & mask)


def main() -> None:
    for bit in range(2):
        for _ in range(5):
            assert ct_select(bit, 0xAA, 0x55) == (0x55 if bit else 0xAA)

    guarded_digest = hashlib.sha256(bytes([ct_select(1, 0xAA, 0x55)])).digest()
    assert len(guarded_digest) == 32


if __name__ == "__main__":
    main()
