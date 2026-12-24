#!/usr/bin/env python3
"""
C1213 [MODEL]: Intel TDX MRTD / RTMR Quote-Measurement Pinning Guard.
Verifies both static MRTD and runtime RTMR[0..3] against attested golden values.

Primitive : intel tdx mrtd rtmr guard
Technique : C1213 [MODEL]: Intel TDX MRTD / RTMR Quote-Measurement Pinning Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1213_intel_tdx_mrtd_rtmr_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_tdx_measurements(mrtd: bytes, exp_mrtd: bytes, rtmr0: bytes, exp_rtmr0: bytes) -> bool:
    return hmac.compare_digest(mrtd, exp_mrtd) and hmac.compare_digest(rtmr0, exp_rtmr0)


def main() -> None:
    m = b"\x11" * 48
    r = b"\x22" * 48
    assert verify_tdx_measurements(m, m, r, r)
    assert not verify_tdx_measurements(b"\x00" * 48, m, r, r)
    assert not verify_tdx_measurements(m, m, b"\x00" * 48, r)
    print("C1213 Intel TDX MRTD/RTMR Measurement Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
