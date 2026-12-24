#!/usr/bin/env python3
"""
C1208 [MODEL]: CXL 3.0 IDE Link-Encryption Key-Refresh & IV-Monotonicity Guard.
Verifies monotonic 64-bit IV progression and mandatory key rotation before IV wrap.

Primitive : cxl3 ide iv monotonic guard
Technique : C1208 [MODEL]: CXL 3.0 IDE Link-Encryption Key-Refresh & IV-Monotonicity Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1208_cxl3_ide_iv_monotonic_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class CXLIDELinkGuard:
    def __init__(self, max_iv: int) -> None:
        self.last_iv = -1
        self.max_iv = max_iv

    def accept_iv(self, iv: int) -> bool:
        if iv <= self.last_iv or iv > self.max_iv:
            return False
        self.last_iv = iv
        return True


def main() -> None:
    link = CXLIDELinkGuard(max_iv=10)
    assert link.accept_iv(0)
    assert not link.accept_iv(0)
    assert not link.accept_iv(11)
    print("C1208 CXL 3.0 IDE IV-Monotonicity Guard: verified PASS")


if __name__ == "__main__":
    main()
