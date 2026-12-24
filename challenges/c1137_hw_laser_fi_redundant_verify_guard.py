#!/usr/bin/env python3
"""
C1137 [MODEL]: Hardware Laser Fault-Injection Redundant-Execution Guard.
Verifies that duplicated AES/ECC computations produce identical outputs.

Primitive : hw laser fi redundant verify guard
Technique : C1137 [MODEL]: Hardware Laser Fault-Injection Redundant-Execution Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1137_hw_laser_fi_redundant_verify_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_redundant_exec(out_primary: bytes, out_shadow: bytes) -> bool:
    return hmac.compare_digest(out_primary, out_shadow)


def main() -> None:
    ok = b"\x11" * 16
    assert verify_redundant_exec(ok, ok)
    assert not verify_redundant_exec(ok, b"\x12" + ok[1:])
    print("C1137 Hardware Laser FI Redundant-Execution Guard: verified PASS")


if __name__ == "__main__":
    main()
