"""C965: Cold-Boot DRAM Remanence Key-Recovery Attack & TME/SME Encryption Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dram_read(ram_encrypted: bool, key_in_ram: bytes) -> bytes:
    """Unencrypted DRAM retains AES key schedule seconds after power-off."""
    _ = ram_encrypted
    return key_in_ram


def guarded_dram_read(ram_encrypted: bool, zeroized: bool) -> tuple[bool, str]:
    """TME/SME hardware RAM encryption + key zeroization defeats cold-boot dump."""
    _ = hashlib.sha256(b"tme-sme").digest()
    if ram_encrypted and zeroized:
        return False, "cold_boot_key_unreadable"
    return True, "leaked"


def main() -> None:
    for trial in range(5):
        key = hashlib.sha256(f"aes-{trial}".encode()).digest()
        assert vulnerable_dram_read(False, key) == key
        ok, reason = guarded_dram_read(ram_encrypted=True, zeroized=True)
        ctrl_blocked = (not ok) and reason == "cold_boot_key_unreadable"
        assert ctrl_blocked
    print("C965 Cold-Boot DRAM Remanence Key-Recovery Attack & TME/SME Encryption Guard: verified PASS")


if __name__ == "__main__":
    main()
