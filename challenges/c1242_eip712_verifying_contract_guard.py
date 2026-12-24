#!/usr/bin/env python3
"""
C1242 [MODEL]: EIP-712 `verifyingContract` Domain-Separator Binding Guard.
Verifies exact verifyingContract address match to prevent cross-contract replay.

Primitive : eip712 verifying contract guard
Technique : C1242 [MODEL]: EIP-712 `verifyingContract` Domain-Separator Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1242_eip712_verifying_contract_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_eip712_contract(contract_addr: str, expected_addr: str) -> bool:
    return contract_addr.startswith("0x") and hmac.compare_digest(contract_addr.lower(), expected_addr.lower())


def main() -> None:
    c_ok = "0x1111111111111111111111111111111111111111"
    assert verify_eip712_contract(c_ok, c_ok)
    assert not verify_eip712_contract("0x2222222222222222222222222222222222222222", c_ok)
    print("C1242 EIP-712 verifyingContract Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
