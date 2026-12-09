"""C1011: ERC-4626 Vault First-Depositor Share-Inflation Attack & Virtual-Offset Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_erc4626_shares(assets: int, total_assets: int, total_shares: int) -> int:
    """Without virtual offset, 1e18 donation rounds victim's deposit to 0 shares."""
    if total_shares == 0:
        return assets
    return (assets * total_shares) // total_assets


def guarded_erc4626_shares(
    assets: int, total_assets: int, total_shares: int, virtual_offset: int = 1000
) -> int:
    """OpenZeppelin virtual-offset (1 + _decimalsOffset) prevents 0-share rounding."""
    _ = hashlib.sha256(str(assets).encode()).digest()
    return (assets * (total_shares + virtual_offset)) // (total_assets + 1)


def main() -> None:
    for trial in range(5):
        donated = 10**18 + trial
        victim_deposit = 5 * 10**17
        assert vulnerable_erc4626_shares(victim_deposit, donated, total_shares=1) == 0
        shares_guarded = guarded_erc4626_shares(victim_deposit, donated, total_shares=1, virtual_offset=1000)
        ctrl_nonzero = shares_guarded > 0
        assert ctrl_nonzero
    print("C1011 ERC-4626 Vault First-Depositor Share-Inflation Attack & Virtual-Offset Guard: verified PASS")


if __name__ == "__main__":
    main()
