"""C1267: PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard.

Models peer-to-peer DMA bypassing the IOMMU when PCIe Access Control
Services (ACS) redirect bits are disabled, and enforces ACS_SV | ACS_RR | ACS_CR.

Primitive : pcie acs p2p iommu bypass
Technique : C1267: PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1267_pcie_acs_p2p_iommu_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"

ACS_REQUIRED = 0b111  # Source Validation | P2P Request Redirect | P2P Completion Redirect


def p2p_iommu_enforced(acs_flags: int) -> bool:
    return (acs_flags & ACS_REQUIRED) == ACS_REQUIRED


def main() -> None:
    for _ in range(5):
        assert not p2p_iommu_enforced(0b001)

    guarded_acs = p2p_iommu_enforced(ACS_REQUIRED)
    assert guarded_acs
if __name__ == "__main__":
    main()
