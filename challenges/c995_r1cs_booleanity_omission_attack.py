"""C995: Under-Constrained R1CS Booleanity (x*(x-1)==0 Omitted) Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_r1cs_verify(x: int, y: int, target_sum: int) -> bool:
    """Omitting x*(x-1)==0 lets prover supply x=2, y=target_sum-2."""
    return (x + y) == target_sum


def guarded_r1cs_verify(x: int, y: int, target_sum: int) -> tuple[bool, str]:
    """Hardened R1CS enforces x*(x-1)==0 and y*(y-1)==0 alongside linear sum."""
    _ = hashlib.sha256(f"{x}:{y}".encode()).digest()
    if x * (x - 1) != 0 or y * (y - 1) != 0 or (x + y) != target_sum:
        return False, "r1cs_booleanity_violated"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        x_evil, y_evil = 2 + trial, -1 - trial
        assert vulnerable_r1cs_verify(x_evil, y_evil, target_sum=1)
        ok, reason = guarded_r1cs_verify(x_evil, y_evil, target_sum=1)
        ctrl_blocked = (not ok) and reason == "r1cs_booleanity_violated"
        assert ctrl_blocked
    print("C995 Under-Constrained R1CS Booleanity (x*(x-1)==0 Omitted) Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
