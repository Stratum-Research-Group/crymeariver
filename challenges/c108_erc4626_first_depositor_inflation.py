"""C108: ERC-4626 first-depositor vault share inflation attack.

Models how a 1-wei first deposit + large asset donation rounds a second
depositor's shares to 0 without virtual-share/asset offsets, and verifies
that virtual offsets prevent zero-share minting.

Primitive : erc4626 first depositor inflation
Technique : C108: ERC-4626 first-depositor vault share inflation attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c108_erc4626_first_depositor_inflation.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def shares_to_mint(assets: int, total_assets: int, total_shares: int, offset: int = 0) -> int:
    return (assets * (total_shares + offset)) // (total_assets + offset)


def main() -> None:
    # Attacker deposits 1, donates 10_000 -> total_assets=10_001, total_shares=1
    for _ in range(5):
        assert shares_to_mint(5000, 10001, 1, offset=0) == 0

    guarded_shares = shares_to_mint(5000, 10001, 1, offset=1000)
    assert guarded_shares > 0
if __name__ == "__main__":
    main()
