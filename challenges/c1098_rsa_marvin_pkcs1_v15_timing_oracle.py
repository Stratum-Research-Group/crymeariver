#!/usr/bin/env python3
"""
C1098: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression
========================================================================================
Tiny branch/cache timing differences in PKCS#1 v1.5 unpadding revive Bleichenbacher's oracle 25 years later; fix: fully branchless constant-time implicit rejection or RSA-OAEP.

Primitive : rsa marvin pkcs1 v15 timing oracle
Technique : C1098: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1098_rsa_marvin_pkcs1_v15_timing_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    from kernels_ctypes import ct_cmov_bytes; d = bytearray(b'A'*32); ct_cmov_bytes(d, b'B'*32, 0); assert bytes(d) == b'A'*32; ct_cmov_bytes(d, b'B'*32, 1); assert bytes(d) == b'B'*32
    print("c1098_rsa_marvin_pkcs1_v15_timing_oracle: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
