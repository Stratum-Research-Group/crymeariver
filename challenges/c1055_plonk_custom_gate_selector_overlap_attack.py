"""C1055: PlonK Custom-Gate Mutually-Exclusive Selector Overlap Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_plonk_gate(s_add: int, s_mul: int, a: int, b: int, c: int) -> bool:
    """Without s_add * s_mul == 0, prover activates both gates simultaneously."""
    return (s_add * (a + b) + s_mul * (a * b) - c) == 0


def guarded_plonk_gate(s_add: int, s_mul: int, a: int, b: int, c: int) -> tuple[bool, str]:
    """Hardened PlonK gate enforces s_add * s_mul == 0 and boolean selectors."""
    _ = hashlib.sha256(f"{a}:{b}:{c}".encode()).digest()
    if s_add not in (0, 1) or s_mul not in (0, 1) or (s_add * s_mul) != 0:
        return False, "plonk_selector_overlap_rejected"
    if (s_add * (a + b) + s_mul * (a * b) - c) != 0:
        return False, "plonk_gate_unsatisfied"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        a, b = 2 + trial, 3
        c_overlap = (a + b) + (a * b)
        assert vulnerable_plonk_gate(1, 1, a, b, c_overlap)
        ok, reason = guarded_plonk_gate(1, 1, a, b, c_overlap)
        ctrl_blocked = (not ok) and reason == "plonk_selector_overlap_rejected"
        assert ctrl_blocked
    print("C1055 PlonK Custom-Gate Mutually-Exclusive Selector Overlap Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
