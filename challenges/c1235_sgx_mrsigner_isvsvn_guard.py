#!/usr/bin/env python3
"""
C1235 [MODEL]: Intel SGX `MRSIGNER` & `ISVSVN` Minimum-Version Guard.
Verifies exact MRSIGNER fingerprint match and monotonic ISVSVN >= min_svn.

Primitive : sgx mrsigner isvsvn guard
Technique : C1235 [MODEL]: Intel SGX `MRSIGNER` & `ISVSVN` Minimum-Version Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1235_sgx_mrsigner_isvsvn_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_sgx_quote(mrsigner: bytes, expected_mrsigner: bytes, isv_svn: int, min_svn: int) -> bool:
    return hmac.compare_digest(mrsigner, expected_mrsigner) and isv_svn >= min_svn


def main() -> None:
    ms = b"\x33" * 32
    assert verify_sgx_quote(ms, ms, isv_svn=4, min_svn=3)
    assert not verify_sgx_quote(b"\x00" * 32, ms, isv_svn=4, min_svn=3)
    assert not verify_sgx_quote(ms, ms, isv_svn=2, min_svn=3)
    print("C1235 Intel SGX MRSIGNER & ISVSVN Guard: verified PASS")


if __name__ == "__main__":
    main()
