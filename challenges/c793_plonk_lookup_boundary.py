#!/usr/bin/env python3
"""C548 [MODEL]: PlonK / Halo2 Lookup-Table Boundary & Selector Omission."""

KIND = "model"


def verify_gate_vulnerable(selector: int, val: int, table: set[int]) -> bool:
    """Buggy gate: forgets to check `val in table` when selector == 0 vs 1."""
    if selector == 0:
        return True
    return val in table


def verify_gate_sound(selector: int, val: int, table: set[int]) -> bool:
    """Sound gate: selector must be boolean and active rows must be in table."""
    if selector not in (0, 1):
        return False
    return True if selector == 0 else (val in table)


def main():
    table = set(range(256))
    assert verify_gate_vulnerable(0, 9999, table)
    assert not verify_gate_sound(2, 9999, table)
    assert not verify_gate_sound(1, 9999, table)
    assert verify_gate_sound(1, 42, table)
    print("C548 PlonK/Halo2 Lookup Boundary: non-boolean selector rejected PASS")


if __name__ == "__main__":
    main()
