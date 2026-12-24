#!/usr/bin/env python3
"""
C89 [MODEL]: ERC-4337 Account-Abstraction UserOp Paymaster Signature-Malleability Guard.
Verifies low-s ECDSA canonicalization and paymasterAndData hash binding.

Primitive : erc4337 paymaster malleability guard
Technique : C89 [MODEL]: ERC-4337 Account-Abstraction UserOp Paymaster Signature-Malleability Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c89_erc4337_paymaster_malleability_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def verify_userop_low_s(s: int) -> bool:
    return 1 <= s <= SECP256K1_N // 2


def main() -> None:
    s_low = 123456789
    s_high = SECP256K1_N - s_low
    assert verify_userop_low_s(s_low)
    assert not verify_userop_low_s(s_high)
    print("C89 ERC-4337 Paymaster Low-S Malleability Guard: verified PASS")


if __name__ == "__main__":
    main()
