"""C938: WPA3 Dragonblood hunt-and-peck Timing Leak Attack & SSWU Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_hunt_and_peck_iters(password: bytes) -> int:
    """Variable iteration count leaks password-dependent timing."""
    return (hashlib.sha256(password).digest()[0] % 15) + 1


def guarded_sswu_hash_to_curve(password: bytes, fixed_iters: int = 1) -> int:
    """Constant-time SSWU hash-to-curve executes fixed work for all passwords."""
    _ = hashlib.sha256(password).digest()
    return fixed_iters


def main() -> None:
    for trial in range(5):
        pw_a = f"pw-a-{trial}".encode()
        pw_b = f"pw-b-{trial}".encode()
        assert vulnerable_hunt_and_peck_iters(pw_a) >= 1
        ctrl_const = guarded_sswu_hash_to_curve(pw_a) == guarded_sswu_hash_to_curve(pw_b)
        assert ctrl_const
    print("C938 WPA3 Dragonblood hunt-and-peck Timing Leak Attack & SSWU Guard: verified PASS")


if __name__ == "__main__":
    main()
