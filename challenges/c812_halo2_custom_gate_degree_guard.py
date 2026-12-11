#!/usr/bin/env python3
"""
C567 [MODEL]: Halo2 / PlonK Custom-Gate Degree-Bound & Selector Guard.
Verifies custom-gate polynomial degree <= max_degree and boolean selector s in {0, 1}.
"""

KIND = "model"


def verify_custom_gate(selector: int, gate_degree: int, max_degree: int = 5) -> bool:
    return selector in (0, 1) and 1 <= gate_degree <= max_degree


def main() -> None:
    assert verify_custom_gate(1, 3)
    assert not verify_custom_gate(2, 3)
    assert not verify_custom_gate(1, 7)
    print("C567 Halo2 Custom-Gate Degree & Selector Guard: verified PASS")


if __name__ == "__main__":
    main()
