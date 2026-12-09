"""C997: Circom Unassigned Output Signal (<-- without ===) Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_circom_witness(a: int, b: int, forged_out: int) -> int:
    """Using <-- without === lets prover set arbitrary forged_out != a // b."""
    _ = (a, b)
    return forged_out


def guarded_circom_constrained(a: int, b: int, out: int, rem: int) -> tuple[bool, str]:
    """Hardened Circom enforces a === out * b + rem and 0 <= rem < b."""
    _ = hashlib.sha256(f"{a}:{b}:{out}".encode()).digest()
    if not (0 <= rem < b) or a != out * b + rem:
        return False, "circom_division_constraint_failed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        a, b = 10 + trial, 3
        forged = 999
        assert vulnerable_circom_witness(a, b, forged) == forged
        ok, reason = guarded_circom_constrained(a, b, forged, rem=0)
        ctrl_blocked = (not ok) and reason == "circom_division_constraint_failed"
        assert ctrl_blocked
    print("C997 Circom Unassigned Output Signal (<-- without ===) Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
