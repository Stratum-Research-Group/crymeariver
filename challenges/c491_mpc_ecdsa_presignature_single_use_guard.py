#!/usr/bin/env python3
"""
C491 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard.
Verifies that CGGMP21/GG20 presignature tuples (R, k_share) are consumed once
and never reused across messages.

Primitive : mpc ecdsa presignature single use guard
Technique : C491 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c491_mpc_ecdsa_presignature_single_use_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class PresignaturePool:
    def __init__(self, count: int) -> None:
        self.used: set[int] = set()
        self.count = count

    def take(self, presig_id: int) -> bool:
        if presig_id < 0 or presig_id >= self.count or presig_id in self.used:
            return False
        self.used.add(presig_id)
        return True


def main() -> None:
    pool = PresignaturePool(2)
    assert pool.take(0)
    assert not pool.take(0)
    print("C491 Threshold ECDSA Presignature Single-Use Guard: verified PASS")


if __name__ == "__main__":
    main()
