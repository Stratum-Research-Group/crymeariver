#!/usr/bin/env python3
"""
C864 [MODEL]: Nova IVC Step-Counter Monotonicity & Initial-State Guard.
Verifies `z_0` initial state binding and strict `step_i == i` progression.
"""

KIND = "model"


def verify_nova_steps(steps: list[int], z0: int, expected_z0: int) -> bool:
    return z0 == expected_z0 and steps == list(range(len(steps)))


def main() -> None:
    assert verify_nova_steps([0, 1, 2, 3], z0=100, expected_z0=100)
    assert not verify_nova_steps([0, 1, 1, 3], z0=100, expected_z0=100)
    assert not verify_nova_steps([0, 1, 2], z0=99, expected_z0=100)
    print("C864 Nova IVC Step-Counter Guard: verified PASS")


if __name__ == "__main__":
    main()
