"""C1006: PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard.

Models peer-to-peer DMA bypassing the IOMMU when PCIe Access Control
Services (ACS) redirect bits are disabled, and enforces ACS_SV | ACS_RR | ACS_CR.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

ACS_REQUIRED = 0b111  # Source Validation | P2P Request Redirect | P2P Completion Redirect


def p2p_iommu_enforced(acs_flags: int) -> bool:
    return (acs_flags & ACS_REQUIRED) == ACS_REQUIRED


def main() -> None:
    for _ in range(5):
        assert not p2p_iommu_enforced(0b001)

    guarded_acs = p2p_iommu_enforced(ACS_REQUIRED)
    assert guarded_acs
    assert hashlib.sha256(b"pcie-acs-enforced").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
