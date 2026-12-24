"""C1264: Thunderbolt pre-boot DMA evil-maid attack vs IOMMU/DMAR guard.

Models pre-boot DMA access to physical memory when IOMMU/VT-d is disabled,
and verifies that enabling DMAR + Kernel DMA Protection blocks rogue DMA.

Primitive : thunderbolt preboot dma evil maid
Technique : C1264: Thunderbolt pre-boot DMA evil-maid attack vs IOMMU/DMAR guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1264_thunderbolt_preboot_dma_evil_maid.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def dma_read_allowed(iommu_enabled: bool, device_authorized: bool) -> bool:
    if not iommu_enabled:
        return True
    return device_authorized


def main() -> None:
    for _ in range(5):
        assert dma_read_allowed(iommu_enabled=False, device_authorized=False)

    guarded_blocked = not dma_read_allowed(iommu_enabled=True, device_authorized=False)
    assert guarded_blocked
if __name__ == "__main__":
    main()
