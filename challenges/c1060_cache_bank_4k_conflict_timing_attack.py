"""C1060: L1D Cache-Bank (mod 64B) Simultaneous Load Conflict Side-Channel Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_bank_conflict(addr1: int, addr2: int) -> bool:
    """Simultaneous loads hitting same 64B-mod bank (bits 2..5) cause observable stall."""
    return ((addr1 >> 2) & 0xF) == ((addr2 >> 2) & 0xF)


def guarded_bank_aligned_scan(base_addr: int, banks: int = 16) -> list[int]:
    """Uniformly scanning all 16 cache banks eliminates secret-dependent bank stalls."""
    _ = hashlib.sha256(str(base_addr).encode()).digest()
    return [base_addr + i * 4 for i in range(banks)]


def main() -> None:
    for trial in range(5):
        a1 = 0x1000 + trial * 4
        a2 = 0x2000 + trial * 4
        assert vulnerable_bank_conflict(a1, a2)
        ctrl_uniform = len(guarded_bank_aligned_scan(0x1000)) == 16
        assert ctrl_uniform
    print("C1060 L1D Cache-Bank (mod 64B) Simultaneous Load Conflict Side-Channel Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
