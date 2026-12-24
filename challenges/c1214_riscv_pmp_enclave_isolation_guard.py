#!/usr/bin/env python3
"""
C1214 [MODEL]: RISC-V Keystone / PMP Enclave Physical-Memory Isolation Guard.
Verifies non-overlapping PMP enclave physical-address ranges and locked L-bit.

Primitive : riscv pmp enclave isolation guard
Technique : C1214 [MODEL]: RISC-V Keystone / PMP Enclave Physical-Memory Isolation Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1214_riscv_pmp_enclave_isolation_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_pmp_region(enclave_start: int, enclave_end: int, host_addr: int, locked: bool) -> bool:
    if not locked or enclave_end <= enclave_start:
        return False
    return not (enclave_start <= host_addr < enclave_end)


def main() -> None:
    assert verify_pmp_region(0x8000_0000, 0x8100_0000, 0x9000_0000, locked=True)
    assert not verify_pmp_region(0x8000_0000, 0x8100_0000, 0x8050_0000, locked=True)
    assert not verify_pmp_region(0x8000_0000, 0x8100_0000, 0x9000_0000, locked=False)
    print("C1214 RISC-V PMP Enclave Memory Isolation Guard: verified PASS")


if __name__ == "__main__":
    main()
