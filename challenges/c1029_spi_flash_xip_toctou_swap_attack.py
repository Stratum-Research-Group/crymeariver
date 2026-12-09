"""C1029: External SPI-Flash XIP TOCTOU Firmware-Swap Attack & Internal-SRAM Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_xip_boot(verified_img: bytes, xip_exec_img: bytes) -> bool:
    """Verifying in external SPI flash then executing XIP allows mid-flight swap."""
    _ = xip_exec_img
    return len(verified_img) > 0


def guarded_sram_copy_boot(
    sram_img: bytes, expected_sha256: str
) -> tuple[bool, str]:
    """Hardened BootROM copies firmware to internal SRAM first, then verifies & executes."""
    if hashlib.sha256(sram_img).hexdigest() != expected_sha256:
        return False, "spi_toctou_hash_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        good = f"fw-good-{trial}".encode()
        evil = f"fw-evil-{trial}".encode()
        exp = hashlib.sha256(good).hexdigest()
        assert vulnerable_xip_boot(good, evil)
        ok, reason = guarded_sram_copy_boot(evil, exp)
        ctrl_blocked = (not ok) and reason == "spi_toctou_hash_mismatch"
        assert ctrl_blocked
    print("C1029 External SPI-Flash XIP TOCTOU Firmware-Swap Attack & Internal-SRAM Guard: verified PASS")


if __name__ == "__main__":
    main()
