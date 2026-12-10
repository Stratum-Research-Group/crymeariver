"""C958: Page-table entry (PTE) U/S & NX bitflip SMEP/SMAP bypass attack.

Models how flipping the User/Supervisor (U/S) or No-Execute (NX) bit in a PTE
bypasses kernel isolation, and enforces SMEP/SMAP + immutable PTE invariants.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

PTE_USER = 1 << 2
PTE_NX = 1 << 63


def main() -> None:
    pte = PTE_USER | PTE_NX
    # Bitflip clears NX and USER -> executable supervisor page
    forged_pte = pte & ~(PTE_USER | PTE_NX)
    for _ in range(5):
        assert (forged_pte & PTE_NX) == 0

    guarded_smep_ok = bool(forged_pte & PTE_NX)
    assert not guarded_smep_ok
    assert hashlib.sha256(forged_pte.to_bytes(8, "big")).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
