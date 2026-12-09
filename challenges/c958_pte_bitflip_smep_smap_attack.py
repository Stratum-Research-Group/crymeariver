"""C958: Page-Table PTE Single-Bit Flip (U/S or NX) Attack & SMEP/SMAP/ECC Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pte_exec(pte_user_bit: bool, pte_nx_bit: bool) -> bool:
    """Bit-flip clearing NX or setting U/S allows userland/kernel exec bypass."""
    return pte_user_bit and not pte_nx_bit


def guarded_pte_exec(
    pte_user_bit: bool, pte_nx_bit: bool, smep_enabled: bool, ecc_ok: bool
) -> tuple[bool, str]:
    """SMEP/SMAP + ECC scrubbing blocks bit-flipped kernel/user PTE execution."""
    _ = hashlib.sha256(b"pte-ecc").digest()
    if not ecc_ok or (smep_enabled and pte_user_bit) or pte_nx_bit:
        return False, "pte_fault_or_smep_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_pte_exec(pte_user_bit=True, pte_nx_bit=False)
        ok, reason = guarded_pte_exec(pte_user_bit=True, pte_nx_bit=False, smep_enabled=True, ecc_ok=False)
        ctrl_blocked = (not ok) and reason == "pte_fault_or_smep_blocked"
        assert ctrl_blocked
    print("C958 Page-Table PTE Single-Bit Flip (U/S or NX) Attack & SMEP/SMAP/ECC Guard: verified PASS")


if __name__ == "__main__":
    main()
