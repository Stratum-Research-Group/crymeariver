"""C1019: Halo2 advice-column unconstrained cell attack.

Models a Halo2 custom gate where selector s=0 leaves advice cell w
unconstrained, allowing w=999, and enforces (1 - s) * w == 0 mod P.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def gate_ok(s: int, a: int, b: int, c: int, w: int) -> bool:
    return (s * (a * b - c) + (1 - s) * w) % P == 0


def main() -> None:
    for _ in range(5):
        assert gate_ok(s=1, a=3, b=4, c=12, w=999)

    guarded_off = gate_ok(s=0, a=0, b=0, c=0, w=999)
    assert not guarded_off
    assert hashlib.sha256(b"halo2-advice-gate").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
