#!/usr/bin/env python3
"""
C90 [MODEL]: ERC-4337 EntryPoint `validAfter` / `validUntil` Time-Range Guard.
Verifies block.timestamp falls within [validAfter, validUntil] (0 = unbounded).

Primitive : erc4337 valid until after guard
Technique : C90 [MODEL]: ERC-4337 EntryPoint `validAfter` / `validUntil` Time-Range Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c90_erc4337_valid_until_after_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_userop_time_range(now_ts: int, valid_after: int, valid_until: int) -> bool:
    if now_ts < valid_after:
        return False
    return valid_until == 0 or now_ts <= valid_until


def main() -> None:
    assert verify_userop_time_range(1000, valid_after=900, valid_until=1100)
    assert not verify_userop_time_range(800, valid_after=900, valid_until=1100)
    assert not verify_userop_time_range(1200, valid_after=900, valid_until=1100)
    print("C90 ERC-4337 EntryPoint Time-Range Guard: verified PASS")


if __name__ == "__main__":
    main()
