#!/usr/bin/env python3
"""
C1229 [MODEL]: TPM 2.0 `NV_WriteLock` Monotonic Rollback-Counter Guard.
Verifies strict monotonic NV counter increments and rejects counter rollback.

Primitive : tpm2 nv monotonic counter guard
Technique : C1229 [MODEL]: TPM 2.0 `NV_WriteLock` Monotonic Rollback-Counter Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1229_tpm2_nv_monotonic_counter_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class TPMNVCounter:
    def __init__(self, initial: int = 0) -> None:
        self.value = initial

    def increment(self, new_val: int) -> bool:
        if new_val <= self.value:
            return False
        self.value = new_val
        return True


def main() -> None:
    nv = TPMNVCounter(10)
    assert nv.increment(11)
    assert not nv.increment(11)
    assert not nv.increment(9)
    print("C1229 TPM 2.0 NV Monotonic Counter Guard: verified PASS")


if __name__ == "__main__":
    main()
