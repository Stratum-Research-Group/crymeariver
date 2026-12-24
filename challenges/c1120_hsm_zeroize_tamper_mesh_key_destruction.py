#!/usr/bin/env python3
"""
C1120: FIPS 140-3 HSM Physical Tamper Zeroization Invariant
==========================================================
On physical tamper-mesh trigger, FIPS 140-3 Level 3/4 HSMs must immediately
overwrite all Critical Security Parameters (CSPs) using anti-DSE zeroization
(`c_ct_secure_zeroize`).

Primitive : hsm zeroize tamper mesh key destruction
Technique : C1120: FIPS 140-3 HSM Physical Tamper Zeroization Invariant
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1120_hsm_zeroize_tamper_mesh_key_destruction.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import kernels_ctypes


def main():
    csp = bytearray(b"\xa5" * 64)
    assert any(b != 0 for b in csp)
    kernels_ctypes.ct_secure_zeroize(csp)
    assert all(b == 0 for b in csp)
    print("c1120_hsm_zeroize_tamper_mesh_key_destruction: C++20 c_ct_secure_zeroize wiped 64-byte CSP to all-zero PASS")
    return {"challenge": "C814", "status": "PASS"}


if __name__ == "__main__":
    main()
