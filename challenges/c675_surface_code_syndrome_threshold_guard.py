#!/usr/bin/env python3
"""
C479 [MODEL]: Surface-Code Syndrome-Decoding Physical Error Threshold Guard.
Verifies that physical qubit error rate p stays below the surface-code
fault-tolerance threshold (~1%) and code distance d >= 3.
"""

KIND = "model"


def verify_surface_code_regime(p_phys: float, distance: int, threshold: float = 0.01) -> bool:
    return distance >= 3 and (distance % 2 == 1) and 0.0 <= p_phys < threshold


def main() -> None:
    assert verify_surface_code_regime(0.001, distance=5)
    assert not verify_surface_code_regime(0.02, distance=5)
    assert not verify_surface_code_regime(0.001, distance=4)
    print("C479 Surface-Code Threshold & Distance Guard: verified PASS")


if __name__ == "__main__":
    main()
