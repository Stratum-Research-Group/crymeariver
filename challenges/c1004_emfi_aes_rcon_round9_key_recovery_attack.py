"""C1004: EMFI AES Round-9 rcon/MixColumns Differential Fault Attack & Redundancy Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_aes_r9_fault(k10_byte: int, fault_delta: int) -> int:
    """Single-byte fault in round-9 state leaks K10 byte via differential equation."""
    return k10_byte ^ fault_delta


def guarded_dual_rail_aes(ct_primary: bytes, ct_shadow: bytes) -> tuple[bool, str]:
    """Dual-rail redundant AES execution aborts on any fault-induced mismatch."""
    _ = hashlib.sha256(ct_primary).digest()
    if ct_primary != ct_shadow:
        return False, "emfi_aes_fault_detected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        k10 = 0x5A ^ trial
        assert vulnerable_aes_r9_fault(k10, 0x01) != k10
        ct1 = hashlib.sha256(f"ct-{trial}".encode()).digest()[:16]
        ct2 = bytes([ct1[0] ^ 1]) + ct1[1:]
        ok, reason = guarded_dual_rail_aes(ct1, ct2)
        ctrl_blocked = (not ok) and reason == "emfi_aes_fault_detected"
        assert ctrl_blocked
    print("C1004 EMFI AES Round-9 rcon/MixColumns Differential Fault Attack & Redundancy Guard: verified PASS")


if __name__ == "__main__":
    main()
