"""C1011: ERC-4626 first-depositor vault share inflation attack.

Models how a 1-wei first deposit + large asset donation rounds a second
depositor's shares to 0 without virtual-share/asset offsets, and verifies
that virtual offsets prevent zero-share minting.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def shares_to_mint(assets: int, total_assets: int, total_shares: int, offset: int = 0) -> int:
    return (assets * (total_shares + offset)) // (total_assets + offset)


def main() -> None:
    # Attacker deposits 1, donates 10_000 -> total_assets=10_001, total_shares=1
    for _ in range(5):
        assert shares_to_mint(5000, 10001, 1, offset=0) == 0

    guarded_shares = shares_to_mint(5000, 10001, 1, offset=1000)
    assert guarded_shares > 0
    assert hashlib.sha256(b"erc4626-virtual-offset").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
