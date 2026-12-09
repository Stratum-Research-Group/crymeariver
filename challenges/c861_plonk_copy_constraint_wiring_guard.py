#!/usr/bin/env python3
"""
C861 [MODEL]: PlonK Copy-Constraint Permutation Wiring Guard.
Verifies that all copy-constrained wire pairs hold equal field values.
"""

KIND = "model"


def verify_plonk_wiring(wires: list[int], copy_pairs: list[tuple[int, int]]) -> bool:
    return all(wires[a] == wires[b] for a, b in copy_pairs)


def main() -> None:
    assert verify_plonk_wiring([5, 9, 5, 9], [(0, 2), (1, 3)])
    assert not verify_plonk_wiring([5, 9, 6, 9], [(0, 2), (1, 3)])
    print("C861 PlonK Copy-Constraint Wiring Guard: verified PASS")


if __name__ == "__main__":
    main()
