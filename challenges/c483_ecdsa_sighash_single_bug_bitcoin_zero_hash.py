#!/usr/bin/env python3
"""
C483: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug
==========================================================
When a transaction input index exceeds output count under SIGHASH_SINGLE,
legacy Bitcoin signs the constant hash `0x00...01`, letting anyone reuse
that signature on any tx; fix: reject out-of-range SIGHASH_SINGLE.

Primitive : ecdsa sighash single bug bitcoin zero hash
Technique : C483: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c483_ecdsa_sighash_single_bug_bitcoin_zero_hash.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def sighash_vuln(idx: int, n_out: int) -> int:
    return 1 if idx >= n_out else 0xABCDEF


def sighash_fix(idx: int, n_out: int) -> int:
    if idx >= n_out:
        raise ValueError("SIGHASH_SINGLE input index out of range")
    return 0xABCDEF


def main():
    assert sighash_vuln(3, 1) == 1
    rejected = False
    try:
        sighash_fix(3, 1)
    except ValueError:
        rejected = True
    assert rejected
    print("c483_ecdsa_sighash_single_bug_bitcoin_zero_hash: verified SIGHASH_SINGLE hash=1 bug and bounds-check fix PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
