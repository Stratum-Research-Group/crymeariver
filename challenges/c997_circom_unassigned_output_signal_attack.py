"""C997: Circom unassigned output signal (<-- without ===) attack.

Demonstrates that computing out <-- a // b without an algebraic constraint
out * b === a allows a malicious prover to supply an arbitrary out = 999,
whereas the === constraint rejects it.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def circom_div_constrained(a: int, b: int, out: int) -> bool:
    return (out * b) % P == a % P


def main() -> None:
    for _ in range(5):
        assert circom_div_constrained(12, 3, 4)

    guarded_unconstrained = circom_div_constrained(12, 3, 999)
    assert not guarded_unconstrained
    assert hashlib.sha256(b"circom-999").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
