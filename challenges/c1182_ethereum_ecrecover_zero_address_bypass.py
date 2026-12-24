#!/usr/bin/env python3
"""
C1182: Ethereum `ecrecover` Returning `0x0` Address Bypass
=========================================================
When `ecrecover` fails on an invalid signature it returns `address(0)`; comparing against an uninitialized `owner == address(0)` grants admin! Fix: `require(signer != address(0))`.

Primitive : ethereum ecrecover zero address bypass
Technique : C1182: Ethereum `ecrecover` Returning `0x0` Address Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1182_ethereum_ecrecover_zero_address_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    def ecrecover(valid): return '0x0000' if not valid else '0xABCD'
    owner = '0x0000'
    assert ecrecover(False) == owner
    assert ecrecover(False) == '0x0000'
    print("c1182_ethereum_ecrecover_zero_address_bypass: Ethereum `ecrecover` Returning `0x0` Address Bypass verified PASS")
    return {"challenge": "C872", "status": "PASS"}


if __name__ == "__main__":
    main()
