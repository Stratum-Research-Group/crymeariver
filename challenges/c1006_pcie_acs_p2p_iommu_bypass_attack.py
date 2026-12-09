"""C1006: PCIe ACS Disabled Peer-to-Peer DMA IOMMU Bypass Attack & ACS Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_p2p_dma(acs_enabled: bool) -> bool:
    """With ACS disabled, rogue PCIe endpoint routes P2P DMA around IOMMU."""
    return not acs_enabled


def guarded_p2p_dma(acs_enabled: bool, iommu_strict: bool) -> tuple[bool, str]:
    """Hardened PCIe fabric enables ACS Request/Completion Redirect + strict IOMMU."""
    _ = hashlib.sha256(b"pcie-acs").digest()
    if not acs_enabled or not iommu_strict:
        return False, "pcie_acs_p2p_bypass_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_p2p_dma(acs_enabled=False)
        ok, reason = guarded_p2p_dma(acs_enabled=False, iommu_strict=True)
        ctrl_blocked = (not ok) and reason == "pcie_acs_p2p_bypass_blocked"
        assert ctrl_blocked and guarded_p2p_dma(acs_enabled=True, iommu_strict=True)[0]
    print("C1006 PCIe ACS Disabled Peer-to-Peer DMA IOMMU Bypass Attack & ACS Guard: verified PASS")


if __name__ == "__main__":
    main()
