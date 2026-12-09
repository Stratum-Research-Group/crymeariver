#!/usr/bin/env python3
"""
C865 [MODEL]: STARK AIR Transition-Constraint Degree & Blowup Guard.
Verifies `blowup_factor >= constraint_degree` so FRI low-degree testing holds.
"""

KIND = "model"


def verify_stark_blowup(constraint_deg: int, blowup_factor: int) -> bool:
    return constraint_deg >= 1 and blowup_factor >= constraint_deg and (blowup_factor & (blowup_factor - 1)) == 0


def main() -> None:
    assert verify_stark_blowup(constraint_deg=4, blowup_factor=8)
    assert not verify_stark_blowup(constraint_deg=16, blowup_factor=8)
    print("C865 STARK AIR Degree & Blowup Guard: verified PASS")


if __name__ == "__main__":
    main()
