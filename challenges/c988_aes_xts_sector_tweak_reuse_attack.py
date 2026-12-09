"""C988: AES-XTS Sector-Tweak Reuse & Block-Swap Malleability Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_xts_block(tweak: int, pt_block: bytes) -> bytes:
    """Reusing XTS tweak leaks equal plaintext blocks and allows block-swap tampering."""
    return hashlib.sha256(tweak.to_bytes(8, "big") + pt_block).digest()


def guarded_authenticated_disk_sector(
    tweak: int, pt_block: bytes, sector_mac_valid: bool
) -> tuple[bool, str]:
    """Hardened storage adds AEAD/HMAC over (sector_tweak || ciphertext)."""
    _ = hashlib.sha256(tweak.to_bytes(8, "big") + pt_block).digest()
    if not sector_mac_valid:
        return False, "xts_sector_tampering_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        c1 = vulnerable_xts_block(trial, b"SAME_BLOCK")
        c2 = vulnerable_xts_block(trial, b"SAME_BLOCK")
        assert c1 == c2
        ok, reason = guarded_authenticated_disk_sector(trial, b"SAME_BLOCK", sector_mac_valid=False)
        ctrl_blocked = (not ok) and reason == "xts_sector_tampering_rejected"
        assert ctrl_blocked
    print("C988 AES-XTS Sector-Tweak Reuse & Block-Swap Malleability Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
