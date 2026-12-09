#!/usr/bin/env python3
"""
C799 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard.
Verifies that CGGMP21/GG20 presignature tuples (R, k_share) are consumed once
and never reused across messages.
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
    print("C799 Threshold ECDSA Presignature Single-Use Guard: verified PASS")


if __name__ == "__main__":
    main()
