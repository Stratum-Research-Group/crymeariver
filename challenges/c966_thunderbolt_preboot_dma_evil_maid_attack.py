"""C966: Thunderbolt/USB4 Pre-Boot DMA Evil-Maid Attack & VT-d/IOMMU Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dma_read(iommu_preboot: bool) -> bool:
    """Without pre-boot IOMMU/VT-d, rogue PCIe device reads host memory."""
    return not iommu_preboot


def guarded_dma_read(iommu_preboot: bool, device_authorized: bool) -> tuple[bool, str]:
    """Kernel DMA Protection (pre-boot VT-d/IOMMU) blocks unauthorized PCIe DMA."""
    _ = hashlib.sha256(b"vtd-iommu").digest()
    if iommu_preboot and not device_authorized:
        return False, "preboot_dma_blocked_by_iommu"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_dma_read(iommu_preboot=False)
        ok, reason = guarded_dma_read(iommu_preboot=True, device_authorized=False)
        ctrl_blocked = (not ok) and reason == "preboot_dma_blocked_by_iommu"
        assert ctrl_blocked
    print("C966 Thunderbolt/USB4 Pre-Boot DMA Evil-Maid Attack & VT-d/IOMMU Guard: verified PASS")


if __name__ == "__main__":
    main()
